#!/usr/bin/env python3
"""Keeps the founder's rule files and the rules gate in place (runs in release-checks.yml).

Fails when: a link in CLAUDE.md or docs/rules/*.md points at a missing file; a series list (*.json at the root)
has no rules file; the Claude hook is not wired in .claude/settings.json; or the gate stops blocking a render.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
errors = []

def rel(p):
    return os.path.relpath(p, ROOT)

docs = [os.path.join(ROOT, 'CLAUDE.md')]
for d, _, files in os.walk(os.path.join(ROOT, 'docs', 'rules')):
    docs += [os.path.join(d, f) for f in files if f.endswith('.md')]
for doc in docs:
    for link in re.findall(r'\]\(([^)#\s]+)\)', open(doc, encoding='utf-8').read()):
        if link.startswith('http'):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(doc), link))):
            errors.append(f'{rel(doc)}: broken link {link}')

LISTS = {'episodes.json': 'whisker', 'vedas.json': 'vedas', 'science.json': 'superstitions', 'sci.json': 'science',
         'eng.json': 'english', 'comp.json': 'computers', 'num.json': 'numbers', 'mon.json': 'money'}
for f in os.listdir(ROOT):
    if f.endswith('.json') and f not in LISTS and f not in ('package.json', 'package-lock.json', 'vercel.json'):
        try:
            data = json.load(open(os.path.join(ROOT, f), encoding='utf-8'))
        except Exception:
            continue
        eps = data if isinstance(data, list) else data.get('episodes') if isinstance(data, dict) else None
        if isinstance(eps, list) and eps and isinstance(eps[0], dict) and 'id' in eps[0]:
            errors.append(f'{f} looks like a new series list: add docs/rules/series/<series>.md and map it in docs/rules/check.py')
for f, s in LISTS.items():
    if not os.path.exists(os.path.join(ROOT, 'docs', 'rules', 'series', s + '.md')):
        errors.append(f'missing docs/rules/series/{s}.md for {f}')

settings = json.load(open(os.path.join(ROOT, '.claude', 'settings.json')))
wired = json.dumps(settings.get('hooks', {}))
for ev in ('PreToolUse', 'PostToolUse'):
    if ev not in settings.get('hooks', {}) or 'rules_gate.py' not in json.dumps(settings['hooks'][ev]):
        errors.append(f'.claude/settings.json: {ev} hook must run .claude/hooks/rules_gate.py')

gate = os.path.join(ROOT, '.claude', 'hooks', 'rules_gate.py')
def run(ev):
    return subprocess.run([sys.executable, gate], input=json.dumps(ev), capture_output=True, text=True).stdout
os.environ['TMPDIR'] = os.path.join(ROOT, '.rules-check-tmp')
os.makedirs(os.environ['TMPDIR'], exist_ok=True)
sid = 'ci-%d' % os.getpid()
push = {'hook_event_name': 'PreToolUse', 'session_id': sid, 'tool_name': 'Bash',
        'tool_input': {'command': 'git push -u origin render/sci-ep11'}}
if 'deny' not in run(push):
    errors.append('rules_gate.py no longer blocks a render before the rules are read')
for f in ('docs/rules/episodes.md', 'docs/rules/series/science.md'):
    run({'hook_event_name': 'PostToolUse', 'session_id': sid, 'tool_name': 'Read', 'tool_input': {'file_path': f}})
if 'deny' in run(push):
    errors.append('rules_gate.py still blocks after the rules were read')

# videos live in R2, never in git (the founder, 2026-12-24); these small kit clips are the only exceptions
CLIPS = {'production/sci/framework/eleven/intro.mp4', 'production/whisker/framework/series/intro.mp4',
         'production/science/rnd-3d/kaalu3d_test.mp4'}
tracked = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\0')
for f in tracked:
    if re.search(r'\.(mp4|m4a|mov|webm)$', f, re.I) and f not in CLIPS:
        errors.append(f'{f}: videos and audio tracks do not go in git; put it in R2 (docs/rules/ops.md)')

for e in errors:
    print('ERROR', e)
print('rules docs: %d problem(s)' % len(errors))
sys.exit(1 if errors else 0)
