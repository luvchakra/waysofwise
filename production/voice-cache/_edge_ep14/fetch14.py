import asyncio, base64, hashlib, os, edge_tts
NEED = [{"key": "35fd6a8e271d7bbe", "text": "Chah-chah... the duh-hee, the chee-nee, or the studying?", "voice": "en-US-AnaNeural", "rate": "-8%", "pitch": "-4Hz", "volume": "-5%"}, {"key": "d24838d30c4f0f25", "text": "How do we know which part works?", "voice": "en-US-AnaNeural", "rate": "-4%", "pitch": "-4Hz", "volume": "+0%"}, {"key": "aa294315bde318cc", "text": "Just one spoon, Dah-dee!", "voice": "en-US-AnaNeural", "rate": "+6%", "pitch": "+6Hz", "volume": "+6%"}, {"key": "090a8e351a1ba151", "text": "Bye!", "voice": "en-US-AnaNeural", "rate": "+6%", "pitch": "+2Hz", "volume": "+0%"}, {"key": "3f332cf576acadc5", "text": "Gold medal!", "voice": "en-US-AnaNeural", "rate": "+6%", "pitch": "+2Hz", "volume": "+0%"}, {"key": "59ed500302b42dcf", "text": "Thank you, practice papers!", "voice": "en-US-AnaNeural", "rate": "+6%", "pitch": "+6Hz", "volume": "+6%"}]
HERE = os.path.dirname(os.path.abspath(__file__))
async def go():
    for r in NEED:
        out = os.path.join(HERE, r['key'] + '.mp3')
        if not (os.path.exists(out) and os.path.getsize(out) > 0):
            await edge_tts.Communicate(r['text'], r['voice'], rate=r['rate'], pitch=r['pitch'], volume=r['volume']).save(out)
asyncio.run(go())
for r in NEED:
    b = open(os.path.join(HERE, r['key'] + '.mp3'), 'rb').read()
    print('=====', r['key'], len(b), hashlib.md5(b).hexdigest())
    print(base64.b64encode(b).decode())
