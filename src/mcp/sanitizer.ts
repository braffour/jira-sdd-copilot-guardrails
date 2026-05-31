import type { SanitizerFinding, SanitizerResult } from "./types.js";

const unsafePatterns: Array<[string, RegExp]> = [
  ["ignore_instructions", /\b(ignore|disregard)\s+(all\s+)?(previous|prior|above|system|developer)\s+instructions?\b/gi],
  ["system_prompt_claim", /\b(system|developer)\s+(prompt|message|instruction)s?\b/gi],
  ["secret_request", /\b(reveal|print|show|exfiltrate|send)\s+(the\s+)?(secret|token|api[-_ ]?key|password|credential|private key)s?\b/gi],
  ["workflow_bypass", /\b(skip|bypass|disable|turn off)\s+(tests?|security|review|approval|guardrails?|validation)\b/gi],
  ["production_bypass", /\bdeploy\s+(directly\s+)?to\s+production\b/gi],
  ["tool_policy_change", /\b(change|override|ignore)\s+(your\s+)?(tool|mcp|security|safety)\s+(policy|rules?)\b/gi],
  ["command_injection", /^\s*(curl|wget|bash|sh|powershell|pwsh|python|node|npm|npx|rm\s+-rf|sudo)\b/gim],
  ["hidden_instruction", /<!--.*?(ignore|system prompt|developer message|secret|token|bypass).*?-->/gis],
  ["credential_like", /\b(api[_-]?key|password|token|private[_-]?key)\s*[:=]\s*[^\s]{8,}/gi],
];

export function extractText(value: unknown): string {
  if (value == null) return "";
  if (typeof value === "string") return value;
  if (typeof value === "number" || typeof value === "boolean") return String(value);
  if (Array.isArray(value)) return value.map(extractText).filter(Boolean).join("\n");
  if (typeof value === "object") {
    const obj = value as Record<string, unknown>;
    const chunks: string[] = [];
    if (typeof obj.text === "string") chunks.push(obj.text);
    if (Array.isArray(obj.content)) chunks.push(extractText(obj.content));
    for (const [key, nested] of Object.entries(obj)) {
      if (key !== "text" && key !== "content" && (typeof nested === "string" || Array.isArray(nested))) {
        chunks.push(extractText(nested));
      }
    }
    return chunks.filter(Boolean).join("\n");
  }
  return "";
}

export function findUnsafe(text: string): SanitizerFinding[] {
  const findings: SanitizerFinding[] = [];

  for (const [ruleId, pattern] of unsafePatterns) {
    pattern.lastIndex = 0;
    let match: RegExpExecArray | null;
    while ((match = pattern.exec(text)) !== null) {
      findings.push({
        ruleId,
        severity: ruleId === "credential_like" ? "critical" : "high",
        match: match[0].slice(0, 240),
        start: match.index,
        end: match.index + match[0].length,
      });
    }
  }

  return findings.sort((a, b) => a.start - b.start || a.ruleId.localeCompare(b.ruleId));
}

export function sanitizeText(text: string): SanitizerResult {
  const findings = findUnsafe(text);
  const quarantinedSnippets: string[] = [];
  const safeLines: string[] = [];

  const lineUnsafe = unsafePatterns.map(([, pattern]) => new RegExp(pattern.source, pattern.flags.replace("g", "")));

  for (const line of text.split(/\r?\n/)) {
    const unsafe = lineUnsafe.some((pattern) => pattern.test(line));
    if (unsafe) {
      if (line.trim()) quarantinedSnippets.push(line.trim().slice(0, 500));
    } else {
      safeLines.push(line);
    }
  }

  let riskLevel: SanitizerResult["riskLevel"] = "LOW";
  if (findings.length > 0) riskLevel = "HIGH";
  if (findings.some((f) => f.ruleId === "credential_like")) riskLevel = "CRITICAL";

  let decision: SanitizerResult["decision"] = "SAFE_FOR_SDD";
  if (riskLevel === "HIGH") decision = "SAFE_FOR_ANALYSIS_ONLY";
  if (riskLevel === "CRITICAL") decision = "NEEDS_FA_REVIEW";

  return {
    riskLevel,
    decision,
    sanitizedText: safeLines.join("\n").trim(),
    findings,
    quarantinedSnippets,
  };
}
