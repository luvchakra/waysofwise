"""Turn scripts.txt (new storybook narration for Whisker eps 1-48) into epNN.json files and a phone page.
Run from the repo root:  python3 production/whisker/narration/build.py
scripts.txt format, one block per episode:
  ## epNN
  cold: [mood]text      a new narrator line in the cold open (before the title)
  cold: =t1             re-use an existing line from the story (no new audio)
  after <id>: [mood]text  a new narrator line spoken right after story line <id>
"""
import ast, glob, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STORIES = os.path.join(HERE, '..', 'framework', 'stories')
MOODS = {'neutral', 'excited', 'upset', 'angry', 'whine', 'small', 'sad', 'wonder', 'thinking', 'sure'}
TAG = re.compile(r'\[(\w+)\]')


def story(ep):
    f = glob.glob(os.path.join(STORIES, ep + '_*.py'))[0]
    t = ast.parse(open(f).read())
    meta, lines = {}, []
    for n in ast.walk(t):
        if isinstance(n, ast.Call) and getattr(n.func, 'id', None) == 'Episode':
            for k in n.keywords:
                try: meta[k.arg] = ast.literal_eval(k.value)
                except Exception: pass
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'lines' and n.args:
            try: lines += ast.literal_eval(n.args[0])
            except Exception: pass
        if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'LINES':
            lines += ast.literal_eval(n.value)
    return os.path.basename(f), meta, lines


def parse():
    eps, cur = {}, None
    for raw in open(os.path.join(HERE, 'scripts.txt')):
        s = raw.strip()
        if not s: continue
        if s.startswith('## '):
            cur = eps.setdefault(s[3:].strip(), {'cold': [], 'after': []}); continue
        key, _, text = s.partition(': ')
        if key == 'cold': cur['cold'].append(text)
        elif key.startswith('after '): cur['after'].append((key[6:], text))
        else: sys.exit('bad line: ' + s)
    return eps


def main():
    eps, errs, pages = parse(), [], []
    for ep, d in sorted(eps.items()):
        fname, meta, lines = story(ep)
        ids = {l[0]: l for l in lines}
        out = {'episode': ep, 'title': meta.get('title'), 'story_file': 'framework/stories/' + fname,
               'cold_open': [], 'narration': []}
        for i, c in enumerate(d['cold'], 1):
            if c.startswith('='):
                rid = c[1:]
                if rid not in ids: errs.append(f'{ep}: cold reuse {rid} missing')
                else: out['cold_open'].append({'reuse': rid, 'role': ids[rid][1], 'text': ids[rid][2]})
            else:
                out['cold_open'].append({'id': f'co{i}', 'role': 'narrator', 'text': c})
        for j, (aid, text) in enumerate(d['after'], 1):
            if aid not in ids: errs.append(f'{ep}: anchor {aid} missing')
            out['narration'].append({'id': f'sn{j}', 'role': 'narrator', 'after': aid, 'text': text})
        for x in out['cold_open'] + out['narration']:
            if x.get('reuse'): continue
            for m in TAG.findall(x['text']):
                if m not in MOODS: errs.append(f"{ep}: unknown mood {m}")
            x['words'] = len(TAG.sub(' ', x['text']).split())
        json.dump(out, open(os.path.join(HERE, ep + '.json'), 'w'), indent=1, ensure_ascii=False)
        pages.append((out, meta, lines))
    if errs: sys.exit('\n'.join(errs))
    print(len(pages), 'episodes ok')
    page(pages)


def clean(t): return html.escape(' '.join(TAG.sub(' ', t).split()))


def page(pages):
    who = {'narrator': 'Narrator'}
    parts = []
    for out, meta, lines in pages:
        n = int(out['episode'][2:])
        after = {}
        for x in out['narration']: after.setdefault(x['after'], []).append(x)
        rows = ['<div class="sec">Cold open</div>']
        for x in out['cold_open']:
            if x.get('reuse'):
                rows.append(f'<p class="ln old"><b>{x["role"].title()}</b> {clean(x["text"])} <i>(line from the story)</i></p>')
            else:
                rows.append(f'<p class="ln new"><b>Narrator</b> {clean(x["text"])}</p>')
        rows.append('<div class="sec">Intro, then the title card</div>')
        for lid, role, text in lines:
            cls = 'old nar' if role == 'narrator' else 'old'
            rows.append(f'<p class="ln {cls}"><b>{html.escape(who.get(role, role.title()))}</b> {clean(text)}</p>')
            for x in after.get(lid, []):
                rows.append(f'<p class="ln new"><b>Narrator</b> {clean(x["text"])}</p>')
        nnew = len([x for x in out['cold_open'] if not x.get('reuse')]) + len(out['narration'])
        parts.append(f'<details id="ep{n:02d}"><summary><span class="no">{n}</span> {html.escape(out["title"])}'
                     f'<span class="ct">{nnew} new</span></summary>'
                     f'<p class="nug">{html.escape(meta.get("nugget", ""))}</p>{"".join(rows)}</details>')
    doc = TEMPLATE.replace('{{EPS}}', '\n'.join(parts))
    open(os.path.join(HERE, 'whisker-narration.html'), 'w').write(doc)


TEMPLATE = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Whisker and Tiger: storybook narration</title>
<meta name="claude:search" content="A read-through of all 48 Whisker and Tiger episode scripts with new storybook narration highlighted. Each episode folds open to show a cold open with a cliffhanger, the existing dialogue, and warm narrator lines that speak to the child. Also lists ideas for a short series intro.">
<style>
:root{--bg:#fbf7ef;--ink:#2b2622;--mute:#7a7066;--new:#fff1c9;--newb:#e0a526;--line:#e8dfd0}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#1c1a17;--ink:#eee6da;--mute:#a89d90;--new:#3a2f14;--newb:#d99b1c;--line:#38332c}}

:root[data-theme=dark]{--bg:#1c1a17;--ink:#eee6da;--mute:#a89d90;--new:#3a2f14;--newb:#d99b1c;--line:#38332c}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Georgia,serif}
main{max-width:680px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:1.5em;margin:.2em 0}
.intro{color:var(--mute);font-size:.95em}
.key span{display:inline-block;padding:1px 8px;border-radius:6px;margin-right:6px}
.key .k1{background:var(--new);border-left:4px solid var(--newb)}
details{border-top:1px solid var(--line);padding:6px 0}
summary{cursor:pointer;font-weight:bold;padding:8px 0;list-style:none;display:flex;gap:10px;align-items:baseline}
summary::-webkit-details-marker{display:none}
.no{color:var(--mute);min-width:1.6em;text-align:right;font-weight:normal}
.ct{margin-left:auto;font:12px system-ui,sans-serif;color:var(--mute);white-space:nowrap}
.nug{font-style:italic;color:var(--mute);margin:0 0 8px 2.4em}
.sec{font:600 12px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mute);margin:14px 0 4px}
.ln{margin:4px 0;padding:6px 10px;border-radius:8px}
.ln b{font:600 12px system-ui,sans-serif;text-transform:uppercase;letter-spacing:.04em;color:var(--mute);display:block}
.old{opacity:.72}
.nar{font-style:italic}
.new{background:var(--new);border-left:4px solid var(--newb);opacity:1}
.ln i{color:var(--mute);font-size:.85em}
</style></head><body><main>
<h1>Whisker and Tiger: storybook narration</h1>
<p class="intro">All 48 episodes, with a warm storyteller who talks heart to heart with the child watching. Each episode now opens
with a short cold open that ends on a small cliffhanger, before the series intro and the title card. New narration is woven
between the existing lines and closes every story with a gentle word to the child. Tap an episode to read it.</p>
<p class="key"><span class="k1">Highlighted</span> new narration. Faded lines are the story as it is today, unchanged.</p>
<details open id="intro"><summary><span class="no">✦</span> Ideas for a 5-second series intro<span class="ct">ideas only</span></summary>
<p>Same frame as the Science opener: about 5.5 seconds, drawn in code with the real cast, with a short catchy instrumental, ending on the series name. It would sit between the cold open's cliffhanger and the episode title.</p>
<p><b>1. The puddle moon (my pick).</b> Night alley after rain. One drop falls into a puddle, plink, the ripples settle, and the puddle shows the moon, then Whisker's calm face, then Tiger popping in beside him. "Whisker and Tiger" fades up on the water. Music: a four-note santoor or sitar hook over a soft tabla pat, ending on a warm bell.</p>
<p><b>2. Paw prints on the blue drum.</b> Small striped paw prints scamper across the screen, big slow ones follow. Tiger bounces onto the old blue drum and Whisker opens one eye. The title is painted on the drum like an alley sign. Music: a playful flute riff that slows into a sleepy purr chord.</p>
<p><b>3. Storybook page.</b> A worn cloth book opens on the cardboard box. Its pages are the alley; Tiger runs out of the page while Whisker stays curled in the fold. Gold hand-lettered title. Music: a music-box tune over a soft dholak. The closest match to the new storyteller voice.</p>
<p><b>4. The neem leaf.</b> One neem leaf drifts down past the wires, the washing and the tea stall, lands on Whisker's nose, Tiger bats it, and it spins into the title. Music: a bansuri glide with wind chimes. Very calm.</p>
<p>Optional tagline on the last beat: "Little lessons from an old cat."</p></details>
{{EPS}}
</main></body></html>'''

if __name__ == '__main__':
    main()
