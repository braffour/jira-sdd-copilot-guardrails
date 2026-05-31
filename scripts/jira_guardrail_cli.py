#!/usr/bin/env python3
"""Small CLI wrapper for local guardrail scripts."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from sanitize_text import sanitize_text
from validate_jira_issue import validate_issue
from build_sdd_context_pack import build_pack


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sanitize = sub.add_parser("sanitize")
    p_sanitize.add_argument("path")

    p_validate = sub.add_parser("validate")
    p_validate.add_argument("path")

    p_pack = sub.add_parser("pack")
    p_pack.add_argument("path")
    p_pack.add_argument("--out")

    args = parser.parse_args()

    if args.cmd == "sanitize":
        print(json.dumps(sanitize_text(Path(args.path).read_text(encoding="utf-8")), indent=2))
    elif args.cmd == "validate":
        print(json.dumps(validate_issue(json.loads(Path(args.path).read_text(encoding="utf-8"))), indent=2))
    elif args.cmd == "pack":
        issue = json.loads(Path(args.path).read_text(encoding="utf-8"))
        markdown = build_pack(issue)
        if args.out:
            out = Path(args.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(markdown, encoding="utf-8")
            print(str(out))
        else:
            print(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
