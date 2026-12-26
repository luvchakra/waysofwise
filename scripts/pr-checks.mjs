/* Waits for a pull request's other checks and writes their results as NEEDS, the way `release.mjs checks finished` reads
   them (docs/releases.md). The longer checks are separate workflows, each run only when its files change, so one job can't
   simply "need" the others. QUICK is the result of the quick checks, which ran before this in the same job. */
import { appendFileSync, readFileSync } from "node:fs";

const env = process.env;
const { pull_request: pr } = JSON.parse(readFileSync(env.GITHUB_EVENT_PATH, "utf8"));
const wait = (s) => new Promise((r) => setTimeout(r, s * 1000));

async function runs() {
  const res = await fetch(`${env.GITHUB_API_URL}/repos/${env.GITHUB_REPOSITORY}/actions/runs?event=pull_request&head_sha=${pr.head.sha}&per_page=100`, { headers: { Authorization: `Bearer ${env.GITHUB_TOKEN}`, Accept: "application/vnd.github+json" } });
  if (!res.ok) throw new Error(`GitHub answered ${res.status}`);
  return (await res.json()).workflow_runs.filter((r) => !/^Release/.test(r.name)); // newest first
}

let list = [];
for (let s = 0; s < 45 * 60; s += 5) {
  const now = await runs().catch((e) => console.log(e.message));
  if (now) list = now;
  if (now?.every((r) => r.status === "completed")) break; // none is fine: a change of the docs needs no long check
  await wait(5);
}
const needs = { "Quick checks": { result: env.QUICK } };
for (const r of list) needs[r.name] ??= { result: r.status === "completed" ? r.conclusion : "not finished" };
console.log(needs);
appendFileSync(env.GITHUB_ENV, `NEEDS=${JSON.stringify(needs)}\n`);
