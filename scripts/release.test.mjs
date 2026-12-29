/* node --test scripts/release.test.mjs   (what this repository relies on in release.mjs, a copy of wonder-apps' file) */
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { test } from "node:test";
import { whyBuild as branding } from "./branding-changed.mjs";
import { siteFiles, whyBuild } from "./site-changed.mjs";
import { buildState, dataChange, founderCheck, jobSuite, pullsIn, readSuite, ticketsIn } from "./release.mjs";

test("pull requests are found whether they were squashed or merged", () => {
  assert.deepEqual(pullsIn("Merge pull request #353 from luvchakra/claude/a\nEmail subjects (HUB-35)\nStart videos with sound (#345)\nMerge pull request #353 from luvchakra/claude/a\nMerge branch 'main' into claude/b\nSee #12"), [353, 345]);
});

test("tickets and founder checks in a pull request", () => {
  assert.deepEqual(ticketsIn("Fixes WISE-12 and WISE-13. Refs WISE-20."), { tickets: ["wise-12", "wise-13", "wise-20"], fixes: ["wise-12", "wise-13"] });
  assert.equal(founderCheck("Founder check:\n1. Open /parents\n\nMore"), "1. Open /parents");
  assert.equal(founderCheck("Founder check: none"), "");
});

test("a database change that can lose data is found", () => {
  assert.equal(dataChange("alter table a add column if not exists b int;").length, 0);
  assert.equal(dataChange("alter table a drop column b;").length, 1);
  assert.equal(dataChange("update profiles set role = 'x';").length, 1);
  assert.equal(dataChange("insert into a (id, b) values (1, 2) on conflict (id) do update set b = excluded.b;").length, 1);
  assert.equal(dataChange("insert into a (id, b) values (1, 2) on conflict do nothing;").length, 0);
  assert.equal(dataChange("alter table a drop b;").length, 1);
  assert.equal(dataChange("do $$ begin delete from a; end $$;").length, 1);
  assert.equal(dataChange("revoke truncate on a from anon; create or replace function delete_mine() returns void as $$ delete from a $$ language sql;").length, 0);
});

test("only the wording of our emails may change without asking the founder", () => {
  const wording = JSON.parse(readFileSync(new URL("wording.json", import.meta.url), "utf8"));
  // A new entry needs the founder's yes.
  assert.deepEqual(wording, ["subject", "html", "default_subject", "default_html"].map((c) => `email_templates.${c}`));
  const asks = (sql) => dataChange(sql, wording).length > 0;
  for (const sql of [
    "update public.email_templates set html = replace(html, 'a', 'b'), default_html = replace(default_html, 'a', 'b') where kind = 'welcome';",
    "insert into public.email_templates as t (kind, name, subject) values ('welcome', 'W', 'Please update; delete from x') on conflict (kind) do update set subject = excluded.subject, html = excluded.html;",
  ]) assert.equal(asks(sql), false, sql);
  for (const sql of [
    "update public.email_templates set kind = 'x';",
    "update public.email_templates set html = '', updated_by = null;",
    "update public.email_settings set host = 'x';",
    "update public.profiles set html = 'x';",
    "delete from public.email_templates;",
    "alter table public.email_templates drop column html;",
    "update public.email_templates set html = ''; update public.profiles set role = 'x';",
    "with t as (update public.email_templates set html = '' returning 1) update public.profiles set role = 'x';",
    "with t as (delete from public.profiles returning 1) update public.email_templates set html = '';",
  ]) assert.equal(asks(sql), true, sql);
});

test("a build is noticed while the gate still holds it", () => {
  const s = (state, description) => [{ context: "Vercel", state, description }];
  assert.deepEqual([buildState(s("pending", "Waiting for checks to complete")), buildState(s("success", "Deployment has completed")), buildState(s("pending", "Vercel is deploying your app"))], ["built", "built", "building"]);
});

test("the main journeys' report is read, with the failures", () => {
  const r = readSuite("Main journeys", '<testsuites>\n<testcase name="he said &#34;hi&#34;"></testcase>\n<testcase name="b"><failure message="[1,&#34;x&#34;]"/></testcase>\n</testsuites>');
  assert.deepEqual([r.passed, r.failed, r.problems], [1, 1, [{ title: "b", error: '[1,"x"]' }]]);
});

test("the checks of a pull request become one result", () => {
  const s = jobSuite({ Database: { result: "success" }, "Main journeys": { result: "failure" }, "Search and ages": { result: "skipped" } });
  assert.deepEqual([s.passed, s.failed], [1, 1]);
});

const rule = JSON.parse(readFileSync(new URL("../vercel.json", import.meta.url), "utf8")).ignoreCommand;
const ours = rule.split("site-changed.mjs ")[1].split(" ");

test("a merge is built only when it changes the site", () => {
  assert.ok(rule.length <= 256 && rule.startsWith("node scripts/branding-changed.mjs && "));
  assert.deepEqual(siteFiles(["docs/rules/ops.md", "CLAUDE.md", "production/tools/x.py", "tv-app/a.kt", ".github/workflows/hls.yml", "scripts/smoke/pages.spec.js", "scripts/release.mjs"], ours), []);
  const site = ["index.html", "sci.json", "img/a.webp", "api/video.js", "lib/hls.js", "dubs/a.json", "captions/a.vtt", "supabase/042_x.sql", "vercel.json", ".vercelignore", "scripts/site-changed.mjs", "scripts/branding-changed.mjs", "new/a.txt"];
  assert.deepEqual(siteFiles(site, ours), site);
  // Vercel deletes these before it asks, so a script it needs must not be among them.
  assert.ok(!/^\/?scripts/m.test(readFileSync(new URL("../.vercelignore", import.meta.url), "utf8")));
});

test("it compares with the version built last, and any doubt builds", () => {
  const cwd = mkdtempSync(join(tmpdir(), "site-"));
  const git = (...a) => execFileSync("git", ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", ...a], { cwd, encoding: "utf8" }).trim();
  const commit = (file) => { mkdirSync(dirname(join(cwd, file)), { recursive: true }); writeFileSync(join(cwd, file), file); git("add", "-A"); git("commit", "-qm", file); return git("rev-parse", "HEAD"); };
  const why = (before, now) => whyBuild({ VERCEL_GIT_PREVIOUS_SHA: before }, ours, cwd, now);
  git("init", "-q");
  const built = commit("index.html"), docs = commit("docs/a.md");
  assert.equal(why(built), "");
  for (const doubt of ["", "f".repeat(40), docs]) assert.notEqual(why(doubt), "");
  assert.notEqual(why(built, Date.now() + 3600_000), "", "a deploy hook on an older commit");
  commit("sci.json"); commit("docs/b.md");
  assert.equal(why(built), "sci.json", "a site change whose build was dropped");
});

test("saved branding that isn't live yet is built, and so is any doubt about it", async () => {
  const config = readFileSync(new URL("../config.js", import.meta.url), "utf8");
  const asked = [];
  const answers = (saved, live) => async (url) => { asked.push(url); const v = url.endsWith("/brand.json") ? live : saved; if (v === "down") throw new Error("down"); return { ok: v !== 500, status: 200, json: async () => ({ version: v }) }; };
  assert.equal(await branding(config, answers(3, 3)), "");
  assert.match(asked[0], /^https:\/\/\w+\.supabase\.co\/rest\/v1\/rpc\/branding$/);
  for (const [saved, live] of [[4, 3], [3, 4], ["down", 3], [3, "down"], [500, 3], [3, undefined], [undefined, undefined]]) assert.notEqual(await branding(config, answers(saved, live)), "", `${saved} ${live}`);
});
