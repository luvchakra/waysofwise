import asyncio, edge_tts, base64, hashlib
R = [("be92d538bf1d3de5", "Three rules.", "-8%", "-4Hz", "-5%"),
     ("480c507bae146ef9", "How do we know any of them?", "-4%", "-4Hz", "+0%")]
async def go():
    for key, text, rate, pitch, vol in R:
        out = key + ".mp3"
        await edge_tts.Communicate(text, "en-US-AnaNeural", rate=rate, pitch=pitch, volume=vol).save(out)
        b = open(out, "rb").read()
        print("FILE", key, len(b), hashlib.md5(b).hexdigest())
        print(base64.b64encode(b).decode())
        print("END", key)
asyncio.run(go())
