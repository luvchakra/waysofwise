"""Writes NARRATION.md: each episode's full script with the narration woven in."""
import glob, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from narration import N, TEASE_AFTER
ST = os.path.join(os.path.dirname(__file__), '..', 'framework', 'stories')
NAME = {'mili': 'Mili', 'gappu': 'Gappu', 'chipku': 'Chipku', 'dabba': 'Dabba', 'aai': 'Aai', 'narrator': 'Narrator'}
TITLES = {}
for row in open(os.path.join(ST, '..', '..', 'SEASON1.md')):
    m = re.match(r'\| (\d\d) \| (.+?) \|', row)
    if m: TITLES['sci' + m.group(1)] = m.group(2)
tag = lambda t: re.sub(r'\[[a-z ]+\]', '', t).replace('\\"', '"').strip()

def parse(path):
    src = open(path).read()
    lines = {m.group(1): (m.group(2), m.group(4)) for m in
             re.finditer(r"\('([a-z0-9]+)', '(mili|gappu|chipku|dabba|aai|narrator)', (\"|')(.*?)\3\)", src)}
    shots = []
    for m in re.finditer(r"^(?:EP\.shot\('(\w+)'(?:, lines=\[([^\]]*)\])?|diary\('(\w+)', '(\w+)'|screen\('(\w+)', \[([^\]]*)\]|words\('(\w+)'|end\('(\w+)')", src, re.M):
        g = m.groups()
        if g[0]: shots.append((g[0], re.findall(r"'(\w+)'", g[1] or '')))
        elif g[2]: shots.append((g[2], [g[3]]))
        elif g[4]: shots.append((g[4], re.findall(r"'(\w+)'", g[5])))
        elif g[6]: shots.append(('words', [g[6]]))
        elif g[7]: shots.append(('end', [g[7]]))
    return lines, shots

out = ["# The Ways of Science · Season 1 storybook narration", "",
       "Scripts only: nothing here is voiced or rendered yet (Episode 2's first ten narrator lines are already voiced on its trial branch).",
       "The narrator tells each episode like a bedtime story and talks to the child watching. Each episode has:", "",
       "- an opening line that invites the child into the story,",
       "- a cold-open cliffhanger from Chipku, still hidden, just before the series intro,",
       "- short story bridges between scenes, with a few questions to the child (\"What do you think?\"),",
       "- one heart-to-heart line at sunset, just before Chipku's last line,",
       "- an invitation into Try it at home.", "",
       "**Bold italic** lines are the new narration. Plain lines are the existing script, for context.", ""]
total = 0
for ep in sorted(N):
    f = glob.glob(os.path.join(ST, ep + '_*.py'))[0]
    lines, shots = parse(f)
    add = {}
    for (i, role, text, shot, before) in N[ep]:
        add.setdefault(shot, []).append((i, role, text, before))
    seq = []
    for name, ids in shots:
        if name == 'tease': continue
        if name not in add and not ids: continue
        ins = add.pop(name, [])
        cur = list(ids)
        for (i, role, text, before) in ins:
            pos = cur.index(before) if before else 0
            if not before: pos = sum(1 for x in cur if x.startswith('NEW:'))
            cur.insert(pos, 'NEW:' + i)
        new = {i: (r, t) for (i, r, t, b) in ins}
        for x in cur:
            if x.startswith('NEW:'):
                r, t = new[x[4:]]; seq.append((True, r, t))
            elif x in lines:
                seq.append((False,) + lines[x])
        if name == TEASE_AFTER[ep]:
            for (i, r, t, b) in add.pop('tease', []):
                seq.append((True, r, t + '  *(cliffhanger, then the series intro)*'))
    assert not add, (ep, add)
    out += ['', '## %s. %s' % (ep[3:], TITLES.get(ep, ep)), '']
    for new, r, t in seq:
        if new: total += 1
        out.append(('***%s:*** ***%s***' if new else '%s: %s') % (NAME[r], tag(t)) + '  ')
        if new and '*(cliff' in t:
            out[-1] = '***Chipku (unseen):*** ***%s*** *(cliffhanger, then the series intro)*  ' % tag(t.split('  *(')[0])
open(os.path.join(os.path.dirname(__file__), 'NARRATION.md'), 'w').write('\n'.join(out) + '\n')
print('narration lines:', total)
