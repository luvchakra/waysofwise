# Usage (from production/sci/framework): python3 tools/smoke.py stories/sci01_dabba.py
# Load the story with stand-ins for cairo/voices and evaluate every animated value, to catch Python errors cheaply.
import sys, types, importlib.util, itertools
from unittest import mock
sys.modules['cairo'] = mock.MagicMock()
for m in ('scipy', 'scipy.signal', 'soundfile', 'kokoro_onnx', 'edge_tts', 'parselmouth'):
    sys.modules[m] = mock.MagicMock()
sys.path.insert(0, '.')
from sci import voices, engine
import numpy as np
voices.synth = lambda text, v: ('x.wav', 0.6 + len(text) * 0.06)
voices.envelope = lambda path, fps: np.zeros(10)
spec = importlib.util.spec_from_file_location('story', sys.argv[1]); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
ep = mod.EP.build()
print(len(ep.shots), 'shots', round(ep.total, 1), 's')
bad = 0
for s in ep.shots:
    for k in (0.0, 0.3, 0.6, 0.99):
        tl = s.dur * k
        try:
            s.cam.at(tl, s.dur); engine.V(s.cam.shake, tl, s.dur)
            for kk, v in s.setkw.items():
                if kk != 'fx': engine.V(v, tl, s.dur)
            for a in s.actors:
                for kk, v in a.kw.items(): engine.V(v, tl, s.dur)
                engine.V(a.scale, tl, s.dur)
            for t, n in s.sfx:
                (t() if callable(t) else t)
        except Exception as e:
            bad += 1; print('ERR', s.name, k, repr(e))
    for t, n in s.sfx:
        from sci import score
for s in ep.shots: print(f'{s.start:6.1f} {s.dur:5.1f} {s.name}')
print('errors', bad)
