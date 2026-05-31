import { extractText } from "./sanitizer.js";

export type JiraIssue = {
  id: string;
  key: string;
  fields: Record<string, unknown>;
};

function requiredEnv(name: string): string {
  const value = process.env[name];
  if (!value) throw new Error(`Missing required environment variable: ${name}`);
  return value;
}

function authHeader(): string {
  const email = requiredEnv("JIRA_EMAIL");
  const token = requiredEnv("JIRA_API_TOKEN");
  return "Basic " + Buffer.from(`${email}:${token}`).toString("base64");
}

function jiraBase(): string {
  return requiredEnv("JIRA_BASE_URL").replace(/\/+$/, "");
}

async function jiraFetch(path: string, options: RequestInit = {}): Promise<unknown> {
  const response = await fetch(`${jiraBase()}${path}`, {
    ...options,
    headers: {
      "Accept": "application/json",
      "Content-Type": "application/json",
      "Authorization": authHeader(),
      ...(options.headers ?? {}),
    },
  });

  const text = await response.text();
  let payload: unknown = text;
  try {
    payload = text ? JSON.parse(text) : {};
  } catch {
    payload = { raw: text };
  }

  if (!response.ok) {
    throw new Error(`Jira API error ${response.status}: ${JSON.stringify(payload).slice(0, 1000)}`);
  }

  return payload;
}

export async function getIssue(issueKey: string, includeComments = false): Promise<JiraIssue> {
  const fields = process.env.JIRA_FIELDS || "summary,description,issuetype,status,priority,labels,components,fixVersions,assignee,reporter,created,updated,comment";
  const expand = includeComments ? "&expand=renderedFields" : "";
  return await jiraFetch(`/rest/api/3/issue/${encodeURIComponent(issueKey)}?fields=${encodeURIComponent(fields)}${expand}`) as JiraIssue;
}

export async function searchIssues(jql: string, maxResults = 10): Promise<JiraIssue[]> {
  const fields = process.env.JIRA_FIELDS || "summary,description,issuetype,status,priority,labels,components,fixVersions,assignee,reporter,created,updated";
  const payload = await jiraFetch(`/rest/api/3/search`, {
    method: "POST",
    body: JSON.stringify({ jql, maxResults, fields: fields.split(",").map((f) => f.trim()).filter(Boolean) }),
  }) as { issues?: JiraIssue[] };

  return payload.issues ?? [];
}

export async function updateIssue(issueKey: string, fields: Record<string, unknown>): Promise<unknown> {
  return await jiraFetch(`/rest/api/3/issue/${encodeURIComponent(issueKey)}`, {
    method: "PUT",
    body: JSON.stringify({ fields }),
  });
}

export function issueToText(issue: JiraIssue, includeComments = false): string {
  const f = issue.fields ?? {};
  const chunks: string[] = [
    `Issue: ${issue.key}`,
    `Summary: ${extractText(f.summary)}`,
    `Status: ${extractText((f.status as Record<string, unknown> | undefined)?.name)}`,
    `Issue Type: ${extractText((f.issuetype as Record<string, unknown> | undefined)?.name)}`,
    `Description:\n${extractText(f.description)}`,
  ];

  if (includeComments && f.comment && typeof f.comment === "object") {
    const comments = (f.comment as { comments?: unknown[] }).comments ?? [];
    chunks.push("Comments:");
    chunks.push(extractText(comments));
  }

  return chunks.filter(Boolean).join("\n\n");
}
