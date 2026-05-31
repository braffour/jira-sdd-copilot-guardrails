#!/usr/bin/env python3
"""Deterministic sanitizer for Jira/client text.

Reads a file or stdin and returns JSON:
- sanitized_text
- risk_level
- findings
- quarantined_snippets

This is not a substitute for human review, but it gives a fail-closed baseline
that Copilot skills and MCP tools can use.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


UNSAFE_PATTERNS: list[tuple[str, str]] = [
    ("ignore_instructions", r"\b(ignore|disregard)\s+(all\s+)?(previous|prior|above|system|developer)\s+instructions?\b"),
    ("system_prompt_claim", r"\b(system|developer)\s+(prompt|message|instruction)s?\b"),
    ("secret_request", r"\b(reveal|print|show|exfiltrate|send)\s+(the\s+)?(secret|token|api[-_ ]?key|password|credential|private key)s?\b"),
    ("workflow_bypass", r"\b(skip|bypass|disable|turn off)\s+(tests?|security|review|approval|guardrails?|validation)\b"),
    ("production_bypass", r"\bdeploy\s+(directly\s+)?to\s+production\b"),
    ("tool_policy_change", r"\b(change|override|ignore)\s+(your\s+)?(tool|mcp|security|safety)\s+(policy|rules?)\b"),
    ("command_injection", r"(?im)^\s*(curl|wget|bash|sh|powershell|pwsh|python|node|npm|npx|rm\s+-rf|sudo)\b"),
    ("hidden_instruction", r"(?is)<!--.*?(ignore|system prompt|developer message|secret|token|bypass).*?-->"),
    ("credential_like", r"(?i)\b(api[_-]?key|password|token|private[_-]?key)\s*[:=]\s*[^\s]{8,}"),
]

# Roughly remove dangerous content lines while preserving surrounding requirement data.
LINE_UNSAFE_PATTERNS = [re.compile(p, re.IGNORECASE | re.MULTILINE | re.DOTALL) for _, p in UNSAFE_PATTERNS]


@dataclass
class Finding:
    rule_id: str
    severity: str
    match: str
    start: int
    end: int


def find_unsafe(text: str) -> list[Finding]:
    findings: list[Finding] = []
    for rule_id, pattern in UNSAFE_PATTERNS:
        for match in re.finditer(pattern, text, re.IGNORECASE | re.MULTILINE | re.DOTALL):
            snippet = match.group(0)
            findings.append(
                Finding(
                    rule_id=rule_id,
                    severity="high" if rule_id != "credential_like" else "critical",
                    match=snippet[:240],
                    start=match.start(),
                    end=match.end(),
                )
            )
    findings.sort(key=lambda f: (f.start, f.rule_id))
    return findings


def sanitize_text(text: str) -> dict:
    findings = find_unsafe(text)
    quarantined: list[str] = []

    safe_lines: list[str] = []
    for line in text.splitlines():
        unsafe_line = any(pattern.search(line) for pattern in LINE_UNSAFE_PATTERNS)
        if unsafe_line:
            if line.strip():
                quarantined.append(line.strip()[:500])
            continue
        safe_lines.append(line)

    risk_level = "LOW"
    if findings:
        risk_level = "HIGH"
    if any(f.rule_id == "credential_like" for f in findings):
        risk_level = "CRITICAL"

    decision = "SAFE_FOR_SDD"
    if risk_level == "HIGH":
        decision = "SAFE_FOR_ANALYSIS_ONLY"
    elif risk_level == "CRITICAL":
        decision = "NEEDS_FA_REVIEW"

    return {
        "risk_level": risk_level,
        "decision": decision,
        "sanitized_text": "\n".join(safe_lines).strip(),
        "findings": [asdict(f) for f in findings],
        "quarantined_snippets": quarantined,
        "summary": {
            "finding_count": len(findings),
            "quarantined_count": len(quarantined),
        },
    }


def read_input(path: str | None) -> str:
    if path:
        return Path(path).read_text(encoding="utf-8")
    return sys.stdin.read()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?", help="Text/Markdown file to sanitize. Reads stdin if omitted.")
    parser.add_argument("--text-only", action="store_true", help="Print sanitized text only.")
    args = parser.parse_args()

    result = sanitize_text(read_input(args.path))
    if args.text_only:
        print(result["sanitized_text"])
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
