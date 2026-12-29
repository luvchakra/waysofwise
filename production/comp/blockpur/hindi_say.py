"""Spoken text for ElevenLabs: Hindi words written in Devanagari so the voices say them the Hindi way
(the founder 2026-12-19: "identify all the Hindi words and correct the pronunciation every place").
Captions keep the Latin spelling from lines_cmp01.py; only the audio prompt changes.
Words come from production/hindi/lexicon.json (shared by every series) plus EXTRA below."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, '..', '..', 'hindi', 'lexicon.json')
# compound forms first; plain English words (Jee, Jeebo, Pixel) stay as they are
EXTRA = {'mausa-ji': 'मौसा-जी', 'computer-ji': 'कंप्यूटर-जी', 'bhaiyaaa': 'भैयाआआ', 'gulab jamun': 'गुलाब जामुन',
         'nimbu pani': 'नींबू पानी', 'ret ghati': 'रेत घाटी', 'oont': 'ऊँट', 'oonts': 'ऊँट', 'chalte hain': 'चलते हैं',
         'chai patti': 'चाय पत्ती', 'shabash': 'शाबाश', 'beta': 'बेटा', 'samosas': 'समोसे',
         'sandooks': 'संदूक'}


def table():
    d = json.load(open(LEX))['words']
    t = {k: v['hi'] for k, v in d.items() if not k.startswith('_') and isinstance(v, dict) and 'hi' in v}
    for k in json.load(open(LEX)).get('only_next_to_hindi', []):
        t.pop(k, None)
    t.update(EXTRA)
    return t


def spoken(text, t=None):
    t = t or table()
    keys = sorted(t, key=len, reverse=True)
    pat = re.compile(r"(?<![\w-])(" + '|'.join(re.escape(k) for k in keys) + r")(?![\w-])", re.I)
    return pat.sub(lambda m: t[m.group(1).lower()], text)


if __name__ == '__main__':
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location('l', os.path.join(HERE, f'lines_{sys.argv[1]}.py'))
    L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
    t = table()
    out = [(lid, who, spoken(text, t)) for lid, who, text in L.LINES if spoken(text, t) != text]
    json.dump(out, open('/tmp/hindi_todo.json', 'w'), ensure_ascii=False)
    for o in out: print(*o)
    print(len(out), 'lines', sum(len(o[2]) for o in out), 'chars')
