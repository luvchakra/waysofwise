import sys, json, numpy as np
sys.path.insert(0,'/home/claude/af')
from bbanim import voice as V, audio as A
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
M=WhisperModel('small',compute_type='int8')
def asr(x,lang):
    y=resample_poly(x,16000,A.SR).astype(np.float32)
    segs,_=M.transcribe(y,language=lang,beam_size=5,without_timestamps=True); return ''.join(s.text for s in segs).strip()
T={"baba":"Baby, a poet asked the very same question. It's in the Rig Veda. Ask Baba.","baby":"Wait. The Rig Veda has a Big Bang episode? Baba said aura! I'm telling Ma!","narr":"Kolkata. Nine fourteen at night. Baba and Baby went to the rooftop."}
for who,base in [("baba","bm_lewis"),("baby","af_bella"),("narr","bm_fable")]:
    hin={"baba":"hm_omega","baby":"hf_alpha","narr":"hm_psi"}[who]
    for w in [0,0.25,0.35,0.5]:
        V.VOICES[who]=dict(V.VOICES[who], blend=[[base,1-w],[hin,w]] if w else None)
        x=V.line(who,T[who])
        print(who,w,'EN:',asr(x,'en'),'| HI:',asr(x,'hi'),flush=True)
