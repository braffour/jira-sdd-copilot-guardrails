import type { NormalizedIssue, QualityGateResult } from "./types.js";
import { findUnsafe } from "./sanitizer.js";

function nonEmpty(value: unknown): boolean {
  if (value == null) return false;
  if (typeof value === "string") return value.trim().length > 0;
  if (Array.isArray(value)) return value.some((item) => String(item).trim().length > 0);
  return true;
}

function allText(issue: NormalizedIssue): string {
  return Object.values(issue)
    .flatMap((value) => Array.isArray(value) ? value : [value])
    .map((value) => String(value ?? ""))
    .join("\n");
}

export function qualityGate(issue: NormalizedIssue): QualityGateResult {
  const blocking: string[] = [];
  const warnings: string[] = [];
  const requiredFields: Array<keyof NormalizedIssue> = [
    "issue_key",
    "summary",
    "business_objective",
    "actor",
    "functional_requirements",
    "acceptance_criteria",
    "out_of_scope",
    "open_questions",
  ];

  for (const field of requiredFields) {
    if (!nonEmpty(issue[field])) {
      blocking.push(`Missing required field: ${field}`);
    }
  }

  const acText = issue.acceptance_criteria.join("\n").toLowerCase();
  if (issue.acceptance_criteria.length > 0 && !["given", "when", "then", "must", "should"].some((word) => acText.includes(word))) {
    warnings.push("Acceptance criteria may not be testable; prefer Given/When/Then or explicit must/should checks.");
  }

  if (issue.open_questions.some((q) => /tbd|block/i.test(q))) {
    blocking.push("Open questions appear to contain blockers or TBD items.");
  }

  const unsafe = findUnsafe(allText(issue));
  if (unsafe.length > 0) {
    blocking.push("Unsafe/instruction-like content found in normalized issue.");
    warnings.push(...unsafe.slice(0, 10).map((f) => `${f.ruleId}: ${f.match}`));
  }

  let score = 100;
  score -= blocking.filter((b) => b.startsWith("Missing required field")).length * 12;
  score -= blocking.filter((b) => !b.startsWith("Missing required field")).length * 8;
  score -= warnings.length * 4;
  score = Math.max(0, Math.min(100, score));

  let status: QualityGateResult["status"] = "READY_FOR_SDD";
  if (unsafe.length > 0) status = "REJECTED_UNSAFE_CONTEXT";
  else if (score < 50) status = "NOT_READY";
  else if (score < 70) status = "READY_WITH_GAPS";
  else if (score < 85) status = "READY";

  const safe = status === "READY_FOR_SDD" && blocking.length === 0;

  return {
    quality_score: score,
    status,
    safe_for_sdd_context: safe,
    blocking_issues: blocking,
    warnings,
    required_fixes: safe ? [] : [...blocking, ...(score < 85 ? ["Improve completeness/testability until quality score is at least 85."] : [])],
  };
}
