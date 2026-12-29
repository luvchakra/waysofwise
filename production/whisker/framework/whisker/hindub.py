"""The Hindi dub of a remade episode (the founder, 2026-12-23: "re-record the Hindi narration and Hindi voiceovers only for season
one ... no need to change the actual fonts or the text on the screen. It can remain English").

WHISKER_LANG=hi makes the same episode with Hindi voices: only what is SAID changes. Captions, title and cards stay
English, and every shot is timed to the Hindi lines, so mouths, cuts and captions fit the voices.
Script: hi/season1.txt ("== ep01", then "line id | Hindi"). Cast: eleven/voices-hi.json. Files go to R2 hi/<id>.mp4.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def on():
    return os.environ.get('WHISKER_LANG') == 'hi'


def script(eid):
    lines, cur = {}, None
    with open(os.path.join(ROOT, 'hi', 'season1.txt'), encoding='utf-8') as f:
        for row in f:
            row = row.strip()
            if row.startswith('=='):
                cur = row.split()[1]
            elif cur == eid and '|' in row and not row.startswith('#'):
                i, text = row.split('|', 1)
                lines[i.strip()] = text.strip()
    return lines


def apply(ep):
    """Every line says its Hindi text; a line without one stops the build."""
    hi = script(ep.id)
    if set(hi) != set(ep.L):
        raise ValueError(f'{ep.id}: hi/season1.txt and the story differ in lines {sorted(set(hi) ^ set(ep.L))}')
    for i, l in ep.L.items():
        l['say'] = hi[i]
