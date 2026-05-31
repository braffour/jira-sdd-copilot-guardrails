#!/usr/bin/env python3
"""Audit a JSON list of normalized Jira issues for consistency."""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

from validate_jira_issue import validate_issue


def normalize_terms(text: str) -> set[str]:
    words = re.findall(r"[A-Za-z][A-Za-z0-9-]{3,}", text.lower())
    stop = {"story", "issue", "feature", "requirement", "should", "given", "when", "then", "user", "admin"}
    return {w for w in words if w not in stop}


def audit(issues: list[dict[str, Any]]) -> dict[str, Any]:
    not_ready = []
    unsafe = []
    duplicate_candidates = []
    terminology = defaultdict(list)

    signatures: list[tuple[str, set[str], str]] = []
    for issue in issues:
        key = issue.get("issue_key", "UNKNOWN")
        gate = validate_issue(issue)
        if not gate["safe_for_sdd_context"]:
            not_ready.append({"issue_key": key, "status": gate["status"], "blocking": gate["blocking_issues"]})
        if gate["status"] == "REJECTED_UNSAFE_CONTEXT":
            unsafe.append(key)

        text = " ".join([
            str(issue.get("summary", "")),
            str(issue.get("business_objective", "")),
            " ".join(map(str, issue.get("functional_requirements", []) or [])),
        ])
        terms = normalize_terms(text)
        signatures.append((key, terms, text))

        actor = str(issue.get("actor", "")).lower().strip()
        if actor:
            terminology[actor].append(key)

    for i, (key_a, terms_a, _) in enumerate(signatures):
        for key_b, terms_b, _ in signatures[i + 1:]:
            if not terms_a or not terms_b:
                continue
            overlap = len(terms_a & terms_b) / max(1, min(len(terms_a), len(terms_b)))
            if overlap >= 0.65:
                duplicate_candidates.append({"issues": [key_a, key_b], "overlap": round(overlap, 2)})

    return {
        "summary": {
            "issue_count": len(issues),
            "not_ready_count": len(not_ready),
            "unsafe_count": len(unsafe),
            "duplicate_candidate_count": len(duplicate_candidates),
        },
        "not_ready": not_ready,
        "unsafe": unsafe,
        "duplicate_candidates": duplicate_candidates,
        "actor_index": dict(terminology),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("json_path", help="JSON array of normalized issues")
    args = parser.parse_args()

    issues = json.loads(Path(args.json_path).read_text(encoding="utf-8"))
    print(json.dumps(audit(issues), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
