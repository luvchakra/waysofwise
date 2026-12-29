#!/usr/bin/env python3
"""Rules gate for Claude sessions in this repo (Claude Code, Claude Duet, project threads).

The founder, 2026-12-19: "before any new video is created or existing video updated, those rules are called upon first".

- PostToolUse (Read, or a Bash cat/sed/head of a docs/rules file): remembers which rule files this session read.
- PreToolUse (Bash, Edit, Write, MultiEdit, NotebookEdit): when the call makes, renders, re-renders or publishes a
  video, or edits a production/story file, it is blocked until the session has read docs/rules/episodes.md and the
  series file(s) it touches. The block message names the files; read them and retry.

Never breaks a session: any error lets the call through.
"""
import json
import os
import re
import sys
import tempfile

SERIES = {
    # series file: patterns that point at that series (paths, branch names, ids, list files)
    'whisker': [r'production/whisker', r'(render|publish|review)/whisker', r'\bepisodes\.json', r'whisker-'],
    'vedas': [r'production/vedas', r'(render|publish)/vedas', r'\bvedas\.json', r'bbanim'],
    'superstitions': [r'production/science\b', r'production/science/', r'(render|publish|check)/superstitions',
                      r'\bscience\.json', r'\bwos\d', r'superstitions-'],
    'science': [r'production/sci\b', r'production/sci/', r'(render|publish|review)/sci-', r'\bsci\.json', r'\bsci\d\d',
                r'sci-(publish|intro)'],
    'english': [r'production/eng\b', r'production/eng/', r'(render|publish)/eng-', r'\beng\.json', r'\beng\d\d'],
    'computers': [r'production/comp\b', r'production/comp/', r'(render|publish)/comp-', r'\bcomp\.json', r'\bcmp\d\d',
                  r'blockpur'],
    'numbers': [r'production/num\b', r'production/num/', r'(render|publish)/num-', r'\bnum\.json', r'\bnum\d\d'],
    'money': [r'production/mon\b', r'production/mon/', r'(render|publish)/mon-', r'\bmon\.json', r'\bmon\d\d'],
}

# Bash commands that make or change a video.
VIDEO_CMD = re.compile(
    r'(make\.py|render\.py|splice(_intro)?\.py|rerender|batch_r2\.py|eleven_manifest\.py|voices_make\.py|'
    r'revoice\.py|fulltext(_batch)?\.py|intro\.py|'
    r'git\s+push\b[^\n;&|]*\b(render|publish|review|media)/|'
    r'actions/workflows/[^\s]+/dispatches)')

# Files whose edit changes an episode (stories, scripts, narration, voices, engines, episode JSONs in production/).
PROD_FILE = re.compile(r'(^|/)production/')

REQUIRED = 'episodes.md'


def state_path(sid):
    d = os.path.join(tempfile.gettempdir(), 'wotw-rules')
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, re.sub(r'[^A-Za-z0-9_.-]', '_', sid or 'nosession') + '.json')


def load(sid):
    try:
        with open(state_path(sid)) as f:
            return set(json.load(f))
    except Exception:
        return set()


def save(sid, seen):
    with open(state_path(sid), 'w') as f:
        json.dump(sorted(seen), f)


def rule_files_in(text):
    return set(re.findall(r'docs/rules/(?:series/)?([a-z]+\.md)', text or ''))


def series_in(text):
    found = []
    for name, pats in SERIES.items():
        if any(re.search(p, text or '') for p in pats):
            found.append(name)
    return found


def main():
    data = json.load(sys.stdin)
    norm = lambda t: re.sub(r'[\\/]+', '/', t or '')
    event = data.get('hook_event_name', '')
    tool = data.get('tool_name', '')
    inp = data.get('tool_input') or {}
    sid = data.get('session_id', '')

    if event == 'PostToolUse':
        text = inp.get('file_path', '') if tool == 'Read' else (inp.get('command', '') if tool == 'Bash' else '')
        if tool == 'Bash' and not re.search(r'\b(cat|sed|head|less|more|bat|type)\b', text):
            return
        got = rule_files_in(text)
        if got:
            save(sid, load(sid) | got)
        return

    if event != 'PreToolUse':
        return

    if tool == 'Bash':
        text = inp.get('command', '')
        if not VIDEO_CMD.search(text):
            return
    elif tool in ('Edit', 'Write', 'MultiEdit', 'NotebookEdit'):
        text = inp.get('file_path', '') or inp.get('notebook_path', '')
        if not PROD_FILE.search(norm(text)):
            return
    else:
        return

    need = [REQUIRED] + [s + '.md' for s in series_in(norm(text))]
    seen = load(sid)
    missing = [n for n in need if n not in seen]
    if not missing:
        return
    paths = ['docs/rules/' + (n if n == REQUIRED else 'series/' + n) for n in missing]
    reason = ("The founder's rule: read the production rules before any video is made or updated. "
              'Read these files with the Read tool first, follow them, then retry: ' + ', '.join(paths) +
              '. (CLAUDE.md lists all rule files.)')
    print(json.dumps({'hookSpecificOutput': {
        'hookEventName': 'PreToolUse',
        'permissionDecision': 'deny',
        'permissionDecisionReason': reason,
    }}))


if __name__ == '__main__':
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
