import asyncio, edge_tts, base64, hashlib
items = [
 ("4c2923529f770009", "Okay, Chah-chah.", "-8%", "-4Hz", "-5%"),
 ("458333916a4917bd", "Full marks!", "+6%", "+6Hz", "+6%"),
 ("721cf6c6f6a63f3b", "Shaking legs.", "-6%", "-12Hz", "+0%"),
]
async def main():
    for k, t, r, p, v in items:
        await edge_tts.Communicate(t, "en-US-AnaNeural", rate=r, pitch=p, volume=v).save(k + ".mp3")
asyncio.run(main())
for k, *_ in items:
    b = open(k + ".mp3", "rb").read()
    print("FILE", k, len(b), hashlib.md5(b).hexdigest())
    print(base64.b64encode(b).decode())
    print("END", k)
