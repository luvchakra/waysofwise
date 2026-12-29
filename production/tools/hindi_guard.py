"""Hindi words guard (the founder, 2026-12-19: every Hindi word in every new episode must be pronounced right).

Every series voices Hindi words from one list, production/hindi/lexicon.json. A word that is not in it is read with
English rules ("gulab jamun", "tikki" and "-pur" names came out wrong). This check reads the story and narration
files of every series and fails when a word looks Hindi (rare as an English word) but is in no list:

  - production/hindi/lexicon.json   Hindi word: add it with its Devanagari ("hi"); see production/hindi/README.md
  - production/hindi/not_hindi.txt  an English (or code, or sound-effect) word: add it there, one per line
  - Vedas only: bbanim/voice.py INDIC or bbanim/ext/*.py INDIC (Sanskrit terms, verses)

Run: python3 production/tools/hindi_guard.py            (exit 1 on new words)
     python3 production/tools/hindi_guard.py --list     (every unknown word with its files, no failure)
Needs: pip install wordfreq
"""
import ast, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # production/
SERIES = {
    'whisker': ['whisker/framework/stories/*.py', 'whisker/narration/**/*.txt', 'whisker/narration/**/*.json'],
    'superstitions': ['science/framework/stories/*.py', 'science/framework/narration/**/*.py'],
    'vedas': ['vedas/animation-framework/episodes/*.json', 'vedas/narration/**/*.json'],
    'numbers': ['num/framework/stories/*.py', 'num/narration/**/*.json'],
    'money': ['mon/framework/stories/*.py', 'mon/narration/**/*.json'],
    'science': ['sci/framework/stories/*.py', 'sci/narration/**/*.json'],
    'english': ['eng/framework/stories/*.py', 'eng/framework/narration/**/*.py'],
    'computers': ['comp/framework/story/*.py', 'comp/framework/story/*.json'],
}
RARE = 3.0   # wordfreq Zipf: below this a word is rare in English (didi 2.95, roti 2.55, tikki 1.86, "pebble" 3.34)


def strings(path):
    """Text a story can speak: string literals with a space in them (not identifiers or file names)."""
    t = open(path, encoding='utf-8').read()
    if path.endswith('.py'):
        try:
            tree = ast.parse(t)
        except SyntaxError:
            yield t
            return
        for n in ast.walk(tree):
            if isinstance(n, ast.Constant) and isinstance(n.value, str) and ' ' in n.value.strip():
                yield n.value
    elif path.endswith('.json'):
        stack = [json.loads(t)]
        while stack:
            o = stack.pop()
            if isinstance(o, str):
                if ' ' in o.strip():
                    yield o
            elif isinstance(o, dict):
                stack.extend(o.values())
            elif isinstance(o, list):
                stack.extend(o)
    else:
        yield t


def known_words():
    lex = json.load(open(os.path.join(ROOT, 'hindi', 'lexicon.json'), encoding='utf-8'))
    words = {k for k in lex['words'] if not k.startswith('_')} | set(lex.get('only_next_to_hindi', []))
    ok = set()
    for line in open(os.path.join(ROOT, 'hindi', 'not_hindi.txt'), encoding='utf-8'):
        line = line.split('#')[0].strip().lower()
        if line:
            ok.add(line)
    vedas = set()
    for f in ['vedas/animation-framework/bbanim/voice.py'] + glob.glob(os.path.join(ROOT, 'vedas/animation-framework/bbanim/ext/*.py')):
        for k in re.findall(r'"([^"]+)"\s*:\s*"', open(os.path.join(ROOT, f), encoding='utf-8').read()):
            vedas.update(w.lower() for w in re.findall(r'[A-Za-z]+', k))
    return words, ok, vedas


def unknown():
    from wordfreq import zipf_frequency
    words, ok, vedas = known_words()
    found = {}
    for series, pats in SERIES.items():
        for pat in pats:
            for f in sorted(glob.glob(os.path.join(ROOT, pat), recursive=True)):
                for s in strings(f):
                    for w in re.findall(r"[A-Za-z]+", s):
                        lw = w.lower()
                        if len(lw) < 3 or lw in words or lw in ok or (series == 'vedas' and lw in vedas):
                            continue
                        if lw.endswith('s') and (lw[:-1] in words or lw[:-1] in ok):
                            continue
                        if zipf_frequency(lw, 'en') >= RARE:
                            continue
                        found.setdefault(lw, set()).add(os.path.relpath(f, ROOT))
    return found


def main():
    found = unknown()
    if '--list' in sys.argv:
        for w in sorted(found):
            print(w, ' '.join(sorted(found[w])[:3]))
        return 0
    if not found:
        print('Hindi words guard: every rare word is in production/hindi/lexicon.json or not_hindi.txt')
        return 0
    for w in sorted(found):
        print(f"::error::'{w}' is in no word list ({', '.join(sorted(found[w])[:3])}). If it is Hindi, add it to "
              f"production/hindi/lexicon.json with its Devanagari so every voice says it right; if it is English "
              f"(or a sound or code word), add it to production/hindi/not_hindi.txt.")
    print(f'{len(found)} word(s) need a decision. See production/hindi/README.md.')
    return 1


if __name__ == '__main__':
    sys.exit(main())
