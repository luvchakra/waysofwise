import asyncio, edge_tts, base64, hashlib, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
J = [("6df8de8b22babd47", "Wait, Aunty.", "-8%", "-4Hz", "-5%"),
     ("15536c23ea4ac6e2", "What's inside it? How do we know it's safe?", "-4%", "-4Hz", "+0%")]
async def main():
    for k, t, r, p, v in J:
        await edge_tts.Communicate(t, "en-US-AnaNeural", rate=r, pitch=p, volume=v).save(k + ".mp3")
        b = open(k + ".mp3", "rb").read()
        print("FILE", k, len(b), hashlib.md5(b).hexdigest())
        print(base64.b64encode(b).decode())
        print("END", k)
asyncio.run(main())
