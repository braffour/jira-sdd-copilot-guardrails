#!/usr/bin/env python3
"""Validate a normalized Jira issue for SDD readiness."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

# Import sibling sanitizer without requiring package install.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sanitize_text import find_unsafe  # noqa: E402


REQUIRED_FIELDS = [
    "issue_key",
    "summary",
    "business_objective",
    "actor",
    "functional_requirements",
    "acceptance_criteria",
    "out_of_scope",
    "open_questions",
]


def _non_empty(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, list):
        return len([v for v in value if str(v).strip()]) > 0
    return True


def _all_text(issue: dict[str, Any]) -> str:
    chunks: list[str] = []
    for key, value in issue.items():
        if isinstance(value, str):
            chunks.append(value)
        elif isinstance(value, list):
            chunks.extend(str(v) for v in value)
        elif isinstance(value, dict):
            chunks.append(json.dumps(value, ensure_ascii=False))
    return "\n".join(chunks)


def validate_issue(issue: dict[str, Any]) -> dict[str, Any]:
    blocking: list[str] = []
    warnings: list[str] = []
    required_fixes: list[str] = []

    for field in REQUIRED_FIELDS:
        if not _non_empty(issue.get(field)):
            blocking.append(f"Missing required field: {field}")

    ac = issue.get("acceptance_criteria") or []
    if isinstance(ac, str):
        ac = [ac]
    ac_text = "\n".join(str(x) for x in ac)
    if ac and not any(word.lower() in ac_text.lower() for word in ["given", "when", "then", "must", "should"]):
        warnings.append("Acceptance criteria may not be testable; prefer Given/When/Then or explicit must/should checks.")

    open_questions = issue.get("open_questions") or []
    if isinstance(open_questions, str):
        open_questions = [open_questions]
    if any("block" in str(q).lower() or "tbd" in str(q).lower() for q in open_questions):
        blocking.append("Open questions appear to contain blockers or TBD items.")

    unsafe_findings = find_unsafe(_all_text(issue))
    if unsafe_findings:
        blocking.append("Unsafe/instruction-like content found in normalized issue.")
        for finding in unsafe_findings[:10]:
            warnings.append(f"{finding.rule_id}: {finding.match}")

    score = 100
    score -= 12 * len([b for b in blocking if b.startswith("Missing required field")])
    score -= 8 * len([b for b in blocking if not b.startswith("Missing required field")])
    score -= 4 * len(warnings)
    score = max(0, min(100, score))

    status = "READY_FOR_SDD"
    if unsafe_findings:
        status = "REJECTED_UNSAFE_CONTEXT"
    elif score < 50:
        status = "NOT_READY"
    elif score < 70:
        status = "READY_WITH_GAPS"
    elif score < 85:
        status = "READY"

    safe_for_sdd = status == "READY_FOR_SDD" and not blocking

    if not safe_for_sdd:
        required_fixes.extend(blocking)
        if score < 85 and not blocking:
            required_fixes.append("Improve completeness/testability until quality score is at least 85.")

    return {
        "quality_score": score,
        "status": status,
        "safe_for_sdd_context": safe_for_sdd,
        "blocking_issues": blocking,
        "warnings": warnings,
        "required_fixes": required_fixes,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("json_path", help="Normalized Jira issue JSON")
    parser.add_argument("--fail-on-blocker", action="store_true")
    args = parser.parse_args()

    issue = json.loads(Path(args.json_path).read_text(encoding="utf-8"))
    result = validate_issue(issue)
    print(json.dumps(result, indent=2, ensure_ascii=False))

    if args.fail_on_blocker and result["blocking_issues"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
