import json, subprocess, sys, os, numpy as np
sys.path.insert(0,'/home/claude/af')
from bbanim import voice as V, audio as A
OUT='/mnt/user-data/outputs/casting'; os.makedirs(OUT+'/audio',exist_ok=True)
EQF="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=1.5"; EQM="highpass=f=60,equalizer=f=150:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2"
EQK="highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000"; EQB="highpass=f=100,equalizer=f=250:t=q:w=1:g=1.5,lowpass=f=11000"
def E(v,hz=0,rate=0,eq=EQF,g=0): return dict(engine="edge",voice=v,hz=hz,rate=rate,eq=eq,gain_db=g)
def K(v,speed=1.0,pitch=1.0,eq=EQF,g=0,indian=False): return dict(voice=v,speed=speed,pitch=pitch,eq=eq,gain_db=g,_ind=indian)
BABA_K=V.KOKORO_ADULTS["baba"]
C=[
 ("baba","Baba","Bengali father, about 40. Calm, funny, knows the Vedas.",
  ["[warm]Baby, a poet asked the very same question... [mystery]about three thousand years ago. It's in the Rig Veda.","[tease]No cap. [proud]Plus one thousand aura."],
  [("Kokoro bm_lewis, Whisker's voice settings + Indian accent", dict(BABA_K,_ind=True), "current"),
   ("Edge en-IN Prabhat (real Indian-English man)", E("en-IN-PrabhatNeural",-8,-6,EQM,1), ""),
   ("Edge en-IN Prabhat, deeper and slower", E("en-IN-PrabhatNeural",-18,-10,EQM,1), ""),
   ("Edge hi-IN Madhur (Hindi voice speaking English)", E("hi-IN-MadhurNeural",-6,-6,EQM,1), ""),
   ("Edge bn-IN Bashkar (Bengali voice speaking English)", E("bn-IN-BashkarNeural",-6,-6,EQM,1), ""),
   ("Kokoro hm_omega (Hindi male) + Indian accent", K("hm_omega",0.9,0.97,EQM,1,True), "")]),
 ("ma","Ma","Mother, late 30s. Warm, knows the scriptures as well as Baba.",
  ["[tease]I heard that. [warm]And your Baba skipped the best part. Verse 4.","[wonder]The poets searched inside their own hearts... [warm]and found how 'is' is connected to 'isn't'."],
  [("Kokoro hf_alpha + Indian accent", dict(V.KOKORO_ADULTS["ma"],_ind=True), "current"),
   ("Edge en-IN Neerja Expressive (real Indian-English woman, livelier)", E("en-IN-NeerjaExpressiveNeural",-2,-6), ""),
   ("Edge en-IN Neerja (calmer)", E("en-IN-NeerjaNeural",-4,-8), ""),
   ("Edge hi-IN Swara (Hindi voice speaking English)", E("hi-IN-SwaraNeural",0,-6), ""),
   ("Edge bn-IN Tanishaa (Bengali voice speaking English)", E("bn-IN-TanishaaNeural",0,-6), ""),
   ("Kokoro af_heart + Indian accent", K("af_heart",0.92,0.97,EQF,0,True), ""),
   ("Kokoro bf_emma + Indian accent", K("bf_emma",0.92,1.0,EQF,0,True), "")]),
 ("baby","Baby","Daughter, 10, Class 5. Gen Alpha slang, dramatic, curious.",
  ["[wail]NOOOO! [upset]My tablet is on four percent!","[thinking]Wait. [excited]The Rig Veda has a Big Bang episode?!"],
  [("Edge Ana (real child, US)", E("en-US-AnaNeural",4,0,EQK,0.5), "current"),
   ("Edge Ana, a little higher and quicker", E("en-US-AnaNeural",16,4,EQK,0.5), ""),
   ("Edge Maisie (real child, UK)", E("en-GB-MaisieNeural",0,0,EQK,0), ""),
   ("Edge Maisie, a little higher", E("en-GB-MaisieNeural",14,2,EQK,0), ""),
   ("Old way: Kokoro af_bella pitched up 1.24x", K("af_bella",1.0,1.24,EQK,0), "")]),
 ("narr","Narrator","Storyteller, sets the scene.",
  ["[mystery]Kolkata. Nine fourteen at night. [wonder]And above them... the sky had switched on."],
  [("Kokoro bm_fable (Whisker's narrator)", V.VOICES["narr"], "current"),
   ("Kokoro bm_george", K("bm_george",0.92,1.0,"highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2"), ""),
   ("Kokoro bm_daniel", K("bm_daniel",0.92,1.0,"highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2"), ""),
   ("Edge en-IN Prabhat, slow storyteller", E("en-IN-PrabhatNeural",-12,-12,EQM,0), ""),
   ("Edge en-IN Neerja, female storyteller", E("en-IN-NeerjaNeural",-6,-10), "")]),
 ("rohan","Rohan","Baby's classmate, a boy of 10.",
  ["[small]I don't bring tiffin. [sure]It's fine. I'm not hungry."],
  [("Edge Ana, much lower (boy)", V.VOICES["rohan"], "current"),
   ("Edge Maisie, much lower (boy)", E("en-GB-MaisieNeural",-40,0,EQB,1.5), ""),
   ("Old way: Kokoro am_echo pitched up 1.2x", K("am_echo",1.0,1.2,EQB,0), "")]),
 ("rhea","Rhea","Baby's best friend, 10.",
  ["[excited]Baby! Park Street looks so pretty tonight! [tease]The group chat is fighting again."],
  [("Edge Maisie, slightly higher", V.VOICES["rhea"], "current"),
   ("Edge Ana, higher", E("en-US-AnaNeural",20,4,EQK,0), ""),
   ("Old way: Kokoro af_sky pitched up 1.18x", K("af_sky",1.0,1.18,EQK,0), "")]),
 ("tublu","Tublu","Building kid, a boy of 12.",
  ["[sure]I'm the oldest, so I decide the decorations. [upset]That's not fair!"],
  [("Edge Maisie, much lower (boy)", V.VOICES["tublu"], "current"),
   ("Edge Ana, much lower (boy)", E("en-US-AnaNeural",-50,-4,EQB,1.5), "")]),
 ("mishti","Mishti","Building kid, a girl of 11.",
  ["[excited]I made the rangoli! [curious]Do you like it?"],
  [("Edge Ana, higher", V.VOICES["mishti"], "current"),
   ("Edge Maisie", E("en-GB-MaisieNeural",4,0,EQK,0), "")]),
 ("bonny","Bonny","Building kid, the youngest, 9.",
  ["[whine]Can I hold the balloons too? [excited]Please, please, please!"],
  [("Edge Maisie, highest and quickest", V.VOICES["bonny"], "current"),
   ("Edge Ana, highest", E("en-US-AnaNeural",30,8,EQK,0), "")]),
 ("mrssen","Mrs Sen","Librarian, about 65. Gentle, knowing.",
  ["[warm]Ten books, child. [wonder]The whole Rig Veda, on one shelf."],
  [("Kokoro hf_beta + Indian accent", dict(V.KOKORO_ADULTS["mrssen"],_ind=True), "current"),
   ("Edge en-IN Neerja, lower and slower", E("en-IN-NeerjaNeural",-22,-12), ""),
   ("Edge hi-IN Swara, lower and slower", E("hi-IN-SwaraNeural",-20,-12), "")]),
 ("clerk","Post office clerk","Middle-aged man behind the counter.",
  ["[sure]Next, please. [thinking]Which PIN code, madam?"],
  [("Kokoro hm_psi + Indian accent", dict(V.KOKORO_ADULTS["clerk"],_ind=True), "current"),
   ("Edge en-IN Prabhat, brisk", E("en-IN-PrabhatNeural",10,4,EQM,0), ""),
   ("Edge hi-IN Madhur", E("hi-IN-MadhurNeural",0,0,EQM,0), "")]),
]
data=[]
for key,name,desc,lines,opts in C:
    items=[]
    for i,(label,v,tag) in enumerate(opts,1):
        v=dict(v); ind=v.pop("_ind",False); vk=f"{key}__{i}"
        V.VOICES[vk]=v
        (V.INDIAN.add if ind else V.INDIAN.discard)(vk)
        parts=[]
        for l in lines: parts+=[V.line(vk,l),np.zeros(int(0.6*A.SR),np.float32)]
        x=np.concatenate(parts).astype(np.float32)
        fn=f"audio/{key}-{i}.mp3"
        subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(A.SR),"-ac","1","-i","-","-b:a","96k",f"{OUT}/{fn}"],input=x.tobytes(),check=True)
        eng="edge-tts" if v.get("engine")=="edge" else "Kokoro"
        if eng=="Kokoro": st=f"{v['voice']} · speed {v.get('speed',1)} · pitch {v.get('pitch',1)}"+(" · Indian accent" if ind else "")
        else: st=f"{v['voice']} · pitch {v.get('hz',0):+d} Hz · pace {v.get('rate',0):+d}%"
        items.append(dict(n=i,label=label,settings=st,engine=eng,file=fn,current=tag=="current"))
        print(key,i,round(len(x)/A.SR,1),flush=True)
    data.append(dict(key=key,name=name,desc=desc,line=" / ".join(V.strip_moods(l) for l in lines),options=items))
json.dump(data,open(f"{OUT}/cast.json","w"),indent=1)
