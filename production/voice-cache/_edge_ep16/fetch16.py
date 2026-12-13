import asyncio, json, os, base64, hashlib, edge_tts
need = [{"key": "ee0179edf0936734", "text": "Like undo?", "voice": "en-US-AnaNeural", "rate": "-8%", "pitch": "-4Hz", "volume": "-5%"}, {"key": "a81d77d4c0d70fdd", "text": "Chah-chah, how do we know?", "voice": "en-US-AnaNeural", "rate": "-4%", "pitch": "-4Hz", "volume": "+0%"}, {"key": "22205a9ee43fb85b", "text": "Look at the chart, Chah-chah!", "voice": "en-US-AnaNeural", "rate": "+6%", "pitch": "+2Hz", "volume": "+0%"}, {"key": "3f41843fde0c0172", "text": "A new line every Dee-vaa-lee.", "voice": "en-US-AnaNeural", "rate": "-6%", "pitch": "-12Hz", "volume": "+0%"}, {"key": "914629601b6983bc", "text": "One whole centimetre!", "voice": "en-US-AnaNeural", "rate": "+6%", "pitch": "+6Hz", "volume": "+6%"}]
async def main():
    for r in need:
        out = r["key"] + ".mp3"
        await edge_tts.Communicate(r["text"], r["voice"], rate=r["rate"], pitch=r["pitch"], volume=r["volume"]).save(out)
asyncio.run(main())
for r in need:
    b = open(r["key"] + ".mp3", "rb").read()
    print("=== " + r["key"] + " " + hashlib.md5(b).hexdigest() + " " + str(len(b)))
    print(base64.b64encode(b).decode())
    print("=== end")
