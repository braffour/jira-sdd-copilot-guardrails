export type SanitizerFinding = {
  ruleId: string;
  severity: "high" | "critical";
  match: string;
  start: number;
  end: number;
};

export type SanitizerResult = {
  riskLevel: "LOW" | "HIGH" | "CRITICAL";
  decision: "SAFE_FOR_SDD" | "SAFE_FOR_ANALYSIS_ONLY" | "NEEDS_FA_REVIEW" | "REJECTED_UNSAFE_CONTEXT";
  sanitizedText: string;
  findings: SanitizerFinding[];
  quarantinedSnippets: string[];
};

export type NormalizedIssue = {
  issue_key: string;
  summary: string;
  business_objective: string;
  actor: string;
  business_context?: string;
  functional_requirements: string[];
  non_functional_requirements: string[];
  acceptance_criteria: string[];
  dependencies: string[];
  out_of_scope: string[];
  open_questions: string[];
  risks: string[];
  trusted_facts: string[];
  sanitization_status: "Sanitized" | "Needs FA Review" | "Rejected Unsafe Context";
  sdd_safe_context: "No" | "Analysis Only" | "Yes";
  quality_score?: number;
};

export type QualityGateResult = {
  quality_score: number;
  status: "NOT_READY" | "READY_WITH_GAPS" | "READY" | "READY_FOR_SDD" | "REJECTED_UNSAFE_CONTEXT";
  safe_for_sdd_context: boolean;
  blocking_issues: string[];
  warnings: string[];
  required_fixes: string[];
};
