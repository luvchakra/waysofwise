#!/usr/bin/env python3
"""Downloads the ElevenLabs takes (first from voice_urls_<id>.json, then the history API) of every line in lines_<id>.py into voices/<id>/<line id>.mp3.

The lines were generated once with the ElevenLabs connector (eleven_v3, one take each). This script spends NO credits:
it pages through the account's speech history (GET /v1/history), matches each line by voice id + exact text
(falling back to text without the [audio tags]) and downloads that take (GET /v1/history/<id>/audio).
  python3 fetch_voices.py cmp01
Needs ELEVENLABS_API_KEY. Lines already on disk are skipped.
"""
import sys, os, json, re, time, importlib.util, urllib.request, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hindi_say import spoken  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
KEY = os.environ.get('ELEVENLABS_API_KEY', '')
API = 'https://api.elevenlabs.io/v1'
TAG = re.compile(r'\[[^\]]*\]')


def get(url, raw=False):
    for n in range(4):
        try:
            req = urllib.request.Request(url, headers={'xi-api-key': KEY})
            with urllib.request.urlopen(req, timeout=60) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except Exception as e:  # noqa
            print('retry', n, url[:80], e, flush=True)
            time.sleep(2 + 3 * n)
    raise SystemExit('failed: ' + url)


def norm(t):
    return ' '.join(TAG.sub(' ', t).split()).strip().lower()


def main(ep):
    spec = importlib.util.spec_from_file_location('lines', os.path.join(ROOT, f'lines_{ep}.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    voices = json.load(open(os.path.join(ROOT, 'voices.json')))
    out = os.path.join(ROOT, 'voices', ep)
    os.makedirs(out, exist_ok=True)
    want = {lid: (voices[who], text) for lid, who, text in mod.LINES
            if not os.path.exists(os.path.join(out, f'{lid}.mp3'))
            and not os.path.exists(os.path.join(ROOT, 'voices', 'common', f'{lid}.mp3'))}   # shared by every episode
    print(len(mod.LINES), 'lines,', len(want), 'to fetch')
    links = os.path.join(ROOT, f'voice_urls_{ep}.json')
    if want and os.path.exists(links):     # signed links from the connector: no API key needed
        for lid, url in json.load(open(links))['lines'].items():
            if lid in want:
                try:
                    with urllib.request.urlopen(url, timeout=60) as r:
                        b = r.read()
                    if len(b) > 2000:
                        open(os.path.join(out, f'{lid}.mp3'), 'wb').write(b)
                        want.pop(lid)
                        print('got', lid, len(b))
                except Exception as e:  # noqa
                    print('link failed', lid, e)
    if not want:
        return
    vids = {v for v, _ in want.values()}
    exact, loose = {}, {}
    after, pages = None, 0
    while True:
        q = {'page_size': 1000}
        if after:
            q['start_after_history_item_id'] = after
        page = get(f'{API}/history?' + urllib.parse.urlencode(q))
        pages += 1
        for it in page.get('history', []):
            if it.get('voice_id') not in vids:
                continue
            k = (it['voice_id'], it.get('text') or '')
            exact.setdefault(k, it['history_item_id'])          # newest first: keep the newest take
            loose.setdefault((it['voice_id'], norm(k[1])), it['history_item_id'])
        if not page.get('has_more') or pages > 30:
            break
        after = page.get('last_history_item_id')
    print('history items for our voices:', len(exact))
    missing = []
    for lid, (vid, text) in want.items():
        said = spoken(text)          # Hindi words go to ElevenLabs in Devanagari (hindi_say.py)
        hid = (exact.get((vid, said)) or exact.get((vid, text)) or loose.get((vid, norm(said)))
               or loose.get((vid, norm(text))))
        if not hid:
            missing.append(lid); continue
        b = get(f'{API}/history/{hid}/audio', raw=True)
        open(os.path.join(out, f'{lid}.mp3'), 'wb').write(b)
        print('got', lid, len(b))
    if missing:
        print('::error::not found in history:', ' '.join(missing))
        sys.exit(1)


if __name__ == '__main__':
    main(sys.argv[1])
