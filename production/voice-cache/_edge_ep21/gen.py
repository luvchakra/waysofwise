import asyncio, edge_tts, hashlib, os
rows=[("121d191d5368df5b","Hmm. Two different reasons.","-8%","-4Hz","-5%"),
("256ba6ffbc2c8432","How do we know either one?","-4%","-4Hz","+0%"),
("f2240841bed2b347","Found it! And one bat.","+6%","+6Hz","+6%"),
("d5e6a3ea00287c1a","Hi, bat.","-10%","-10Hz","-5%")]
async def main():
    for k,t,r,p,v in rows:
        await edge_tts.Communicate(t,"en-US-AnaNeural",rate=r,pitch=p,volume=v).save(k+".mp3")
asyncio.run(main())
for k,*_ in rows:
    b=open(k+".mp3","rb").read(); print(k,len(b),hashlib.md5(b).hexdigest())
