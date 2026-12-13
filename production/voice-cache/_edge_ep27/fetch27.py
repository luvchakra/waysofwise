import asyncio, base64, hashlib, edge_tts
J = [("f383eda50884bdfb", "That's a real question.", "-8%", "-4Hz", "-5%"),
     ("4d167644ad66e79b", "Only the left hand...", "+6%", "+2Hz", "+0%"),
     ("a3b670792f48c802", "for sixty years.", "-6%", "-12Hz", "+0%")]
async def go():
    for k, t, r, p, v in J:
        await edge_tts.Communicate(t, "en-US-AnaNeural", rate=r, pitch=p, volume=v).save(k + ".mp3")
asyncio.run(go())
for k, *_ in J:
    b = open(k + ".mp3", "rb").read()
    open(k + ".b64.txt", "w").write(base64.b64encode(b).decode())
    print(k, len(b), hashlib.md5(b).hexdigest())
