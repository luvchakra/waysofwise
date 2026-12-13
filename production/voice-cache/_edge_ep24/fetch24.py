import asyncio, edge_tts, base64, hashlib
R = [
 ("d372a0209b88455f", "So what's really moving?", "-8%", "-4Hz", "-5%"),
 ("82163271bf01f862", "Like my biscuits! Push, push...", "+6%", "+2Hz", "+0%"),
 ("50167ee4da3ee342", "crack! One rides up!", "+6%", "+6Hz", "+6%"),
 ("c1d79b17951e8079", "Drop! Cover! Hold on!", "+6%", "+2Hz", "+0%"),
 ("aee765898a2358f7", "After you hold on, Chah-chah.", "-6%", "-12Hz", "+0%"),
]
async def main():
    for k, t, r, p, v in R:
        await edge_tts.Communicate(t, "en-US-AnaNeural", rate=r, pitch=p, volume=v).save(k + ".mp3")
asyncio.run(main())
for k, *_ in R:
    b = open(k + ".mp3", "rb").read()
    print("FILE", k, len(b), hashlib.md5(b).hexdigest())
