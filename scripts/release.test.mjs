/* node --test scripts/release.test.mjs   (what this repository relies on in release.mjs, a copy of wonder-apps' file) */
import assert from "node:assert/strict";
import { test } from "node:test";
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
