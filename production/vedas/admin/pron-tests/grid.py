import sys, json, re, numpy as np
sys.path.insert(0,'/home/claude/af')
from bbanim import voice as V, audio as A
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
M=WhisperModel('small',compute_type='int8')
def asr(x,lang):
    y=resample_poly(x,16000,A.SR).astype(np.float32)
    segs,_=M.transcribe(y,language=lang,beam_size=5,without_timestamps=True); return ''.join(s.text for s in segs).strip()
W={"Rig Veda":(["ɾɪɡʋˈeːdə","ɹˈɪɡ vˈeɪdə","ɾˈɪɡ vˈeːdaː"],r"rig ?veda|रि?ग ?वेद|ऋग्?वेद"),
   "Veda":(["ʋˈeːdə","vˈeɪdə","vˈeːdaː","ʋˈeːd̪"],r"veda|वेद"),
   "Baba":(["bˈaːbaː","bˈɑːbə"],r"baba|बाबा"),
   "Kolkata":(["kˌoːlkˈaːtaː","kˈoʊlkɑːtɑː","kˈɔlkɑːtə"],r"kolkata|कोलकाता|कोल ?काता"),
   "Ma":(["mˈaː","mˈɑː","mˈɑːː"],r"\bma\b|\bmaa\b|माँ|मां|\bमा\b")}
HIN={"baba":"hm_omega","baby":"hf_alpha","narr":"hm_psi"}; BASE={"baba":"bm_lewis","baby":"af_bella","narr":"bm_fable"}
res=[]
for who in ["baba","baby","narr"]:
  for bw in [0,0.3,0.45]:
    V.VOICES[who]=dict(V.VOICES[who], blend=[[BASE[who],1-bw],[HIN[who],bw]] if bw else None)
    for w,(cands,rx) in W.items():
      for ph in cands:
        V.INDIC[w]="/"+ph+"/"; V.indic_ph.cache_clear()
        hits=0; outs=[]
        for carrier in [f"It's the {w}.", f"I said {w}, okay?"]:
          x=V.line(who,carrier)
          for lg in ('en','hi'):
            t=asr(x,lg); outs.append(t); hits+=bool(re.search(rx,t.lower().replace('-',' ')))
        res.append(dict(who=who,bw=bw,w=w,ph=ph,hits=hits,outs=outs)); print(who,bw,w,ph,hits,outs,flush=True)
json.dump(res,open('/home/claude/ph/grid.json','w'),ensure_ascii=False)
