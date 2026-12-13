#!/usr/bin/env python3
"""Fetch the child-voice (edge-tts) phrases a render needs, on any machine with internet.

  python3 make.py stories/ep01_cat.py voices    # lists missing phrases in edge_cache/needed.json
  python3 edge_fetch.py                          # (on a machine that can reach speech.platform.bing.com)
                                                 # saves edge_cache/<key>.mp3 for each one
Copy the edge_cache folder back next to make.py and render again. Needs only: pip install edge-tts
"""
import asyncio, json, os, sys
import edge_tts

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'edge_cache')


async def one(r):
    out = os.path.join(CACHE, r['key'] + '.mp3')
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return 'have'
    for n in range(3):
        try:
            await edge_tts.Communicate(r['text'], r['voice'], rate=r['rate'], pitch=r['pitch'], volume=r['volume']).save(out)
            return 'got'
        except Exception as e:
            err = e
    print('FAILED', r['text'][:50], err)
    return 'failed'


def main():
    need = json.load(open(os.path.join(CACHE, 'needed.json'), encoding='utf-8'))
    res = [asyncio.run(one(r)) for r in need]
    print({k: res.count(k) for k in set(res)})
    sys.exit(1 if 'failed' in res else 0)


if __name__ == '__main__':
    main()
