import sys, numpy as np, re, json
sys.path.insert(0,'/home/claude/af')
from bbanim import voice as V, audio as A
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
M=WhisperModel('small',compute_type='int8')
def asr(x):
    y=resample_poly(x,16000,A.SR).astype(np.float32)
    y=np.concatenate([np.zeros(8000,np.float32),y,np.zeros(8000,np.float32)])
    segs,_=M.transcribe(y,language='hi',beam_size=5,without_timestamps=True)
    return ''.join(s.text for s in segs).strip()
def kok(who, ph):
    v=V.VOICES[who]; pitch=v.get('pitch',1.0); spd=v.get('speed',1)*V.SPEED/pitch
    k=V._kokoro(); vo=v['voice'] if not BL.get(who) else sum(k.get_voice_style(n)*w for n,w in BL[who])
    s,sr=k.create(ph,voice=vo,speed=spd,is_phonemes=True)
    import subprocess
    pre=f"asetrate={int(round(sr*pitch))}," if abs(pitch-1)>1e-3 else ""
    p=subprocess.run(["ffmpeg","-v","error","-f","f32le","-ar",str(sr),"-ac","1","-i","-","-af",pre+f"aresample={A.SR}","-f","f32le","-ac","1","-"],input=np.asarray(s,np.float32).tobytes(),capture_output=True,check=True)
    return np.frombuffer(p.stdout,np.float32)
CANDS=json.loads(sys.argv[1]); BL={k:[tuple(x) for x in v] for k,v in CANDS.get('blend',{}).items()}
for who in CANDS['who']:
    for w,phs in CANDS['words'].items():
        for ph in phs:
            print(who,w,ph,'->',asr(kok(who,ph)),flush=True)
