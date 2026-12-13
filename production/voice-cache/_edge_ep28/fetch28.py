import asyncio, edge_tts, base64, hashlib, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
JOBS = [
 ("8c4fd63ea6e8f496", "I believe you feel better, Dah-dee.", "-2%", "-10Hz", "+0%"),
 ("e9b558782df4a580", "But is it the bracelet?", "-4%", "-4Hz", "+0%"),
]
async def main():
    for key, text, rate, pitch, vol in JOBS:
        c = edge_tts.Communicate(text, "en-US-AnaNeural", rate=rate, pitch=pitch, volume=vol)
        await c.save(key + ".mp3")
asyncio.run(main())
for key, *_ in JOBS:
    b = open(key + ".mp3", "rb").read()
    print("=====", key, len(b), hashlib.md5(b).hexdigest())
    print(base64.b64encode(b).decode())
