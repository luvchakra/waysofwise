import base64, hashlib
for name in ("6df8de8b22babd47.mp3", "15536c23ea4ac6e2.mp3"):
    b = open(name, "rb").read()
    print(name, len(b), hashlib.md5(b).hexdigest(), "head11088", hashlib.md5(b[:11088]).hexdigest())
b = open("15536c23ea4ac6e2.mp3", "rb").read()[11088:]
s = base64.b64encode(b).decode()
for i in range(0, len(s), 7000):
    p = s[i:i+7000]
    print("PART", i // 7000, len(p), hashlib.md5(p.encode()).hexdigest())
    print(p)
