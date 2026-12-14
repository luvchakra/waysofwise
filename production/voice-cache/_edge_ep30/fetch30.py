import asyncio, edge_tts, os, base64, hashlib
need = [
 {"key": "63f1dface8506711", "text": "Okay. Let's test exactly.", "rate": "-8%", "pitch": "-4Hz", "volume": "-5%"},
 {"key": "be1e2b47b4c51009", "text": "Everyone got the same letter!", "rate": "+6%", "pitch": "+6Hz", "volume": "+6%"},
 {"key": "4af77d809674f04f", "text": "And we can check it!", "rate": "+6%", "pitch": "+6Hz", "volume": "+6%"},
]
here = os.path.dirname(os.path.abspath(__file__))
for r in need:
    out = os.path.join(here, r["key"] + ".mp3")
    asyncio.run(edge_tts.Communicate(r["text"], "en-US-AnaNeural", rate=r["rate"], pitch=r["pitch"], volume=r["volume"]).save(out))
    b = open(out, "rb").read()
    print(r["key"], len(b), hashlib.md5(b).hexdigest())
    open(os.path.join(here, r["key"] + ".b64.txt"), "w").write(base64.b64encode(b).decode())
