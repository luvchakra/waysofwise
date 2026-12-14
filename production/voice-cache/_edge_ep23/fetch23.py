import asyncio, edge_tts, base64, hashlib
R = [("3fcc646fad9f2aff","Wait.","-8%","-4Hz","-5%"),
     ("f9d4c518c17fb781","When did they say the rain would come?","-4%","-4Hz","+0%"),
     ("56497051fccde94e","How do we know?","-8%","-4Hz","-5%"),
     ("aa3cad9515c18c0e","App says it stops in two days anyway, Chah-chah.","-10%","-14Hz","+0%")]
async def go():
    for k,t,r,p,v in R:
        await edge_tts.Communicate(t,"en-US-AnaNeural",rate=r,pitch=p,volume=v).save(k+".mp3")
asyncio.run(go())
for k,*_ in R:
    b=open(k+".mp3","rb").read()
    print("=====",k,len(b),hashlib.md5(b).hexdigest())
    print(base64.b64encode(b).decode())
