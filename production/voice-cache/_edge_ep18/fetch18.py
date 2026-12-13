import asyncio, edge_tts, hashlib, base64, os
R = [
 ("92f47486a056a468", "Okay, but how do we know?", "-8%", "-4Hz", "-5%"),
 ("a7bbc608ce81bfe0", "How would a snake even hear it?", "-4%", "-4Hz", "+0%"),
 ("31a0273963e1be7d", "See? Nothing came.", "+6%", "+6Hz", "+6%"),
 ("2fb1830ed68d2dbf", "It's TV, Chah-chah.", "-10%", "-14Hz", "+0%"),
]
async def go():
    for k, t, r, p, v in R:
        await edge_tts.Communicate(t, "en-US-AnaNeural", rate=r, pitch=p, volume=v).save(k + ".mp3")
asyncio.run(go())
for k, *_ in R:
    b = open(k + ".mp3", "rb").read()
    print("FILE", k, len(b), hashlib.md5(b).hexdigest())
    print(base64.b64encode(b).decode())
    print("END", k)
