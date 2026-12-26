#!/usr/bin/env bash
# Puts this checkout on the test site: writes its test copy to the branch "test-site" (Vercel builds waysofwise-test from
# it) and waits until the test site answers with this version. GitHub holds no Vercel key, so it can't deploy directly.
# The branch is machine-made: never edit it, never merge it. Run by .github/workflows/release.yml. Needs GITHUB_TOKEN.
set -euo pipefail
branch=test-site sha=$(git rev-parse HEAD) dir=$(mktemp -d) url=https://waysofwise-test.vercel.app
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=http.https://github.com/.extraheader
GIT_CONFIG_VALUE_0="Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_TOKEN" | base64 -w0)"; export GIT_CONFIG_VALUE_0

if git ls-remote --exit-code --heads origin "$branch" >/dev/null; then
  git fetch -q --depth=1 origin "$branch" && git worktree add -q --detach "$dir" FETCH_HEAD
else
  git worktree add -q --detach "$dir" && git -C "$dir" checkout -q --orphan "$branch-first"
fi
python3 production/tools/test_site.py copy "$dir"
git -C "$dir" add -A -f .
# a commit even when the files are the same: the test site may hold another session's try-out
git -C "$dir" -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
  commit -q --allow-empty -m "Test copy of ${sha:0:12}"
git -C "$dir" push -q origin "HEAD:refs/heads/$branch"
git worktree remove --force "$dir"

for ((s = 0; s < 600; s += 10)); do
  if curl -fsS -m 10 "$url/api/version?$s" 2>/dev/null | grep -q "\"${sha:0:12}\""; then echo "$url shows ${sha:0:12} after $s seconds"; exit 0; fi
  sleep 10
done
echo "::error::$url did not switch to ${sha:0:12} within 10 minutes"; exit 1
