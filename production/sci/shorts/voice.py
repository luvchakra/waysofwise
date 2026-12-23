"""The storyteller's voice: Kokoro (free, on this machine) with moods.

Kokoro has no "excited" or "curious" switch. It does predict the tune of a sentence before it makes the sound, so we
ask for that tune, make its ups and downs bigger (and lift the end of a question), and let the model speak the new
tune itself. Nothing is filtered or stretched afterwards, so the sound stays clean."""
import os
import numpy as np

MODELS = os.environ.get('KOKORO', os.path.expanduser('~/models'))
#            ups and downs, higher by (semitones), lift at the end (semitones), speed
MOODS = {'excited': (1.7, 1.6, 0.0, 1.0),
         'curious': (1.55, 0.9, 4.5, 0.93),
         'warm': (1.3, 0.3, 0.0, 0.9),
         'hush': (1.35, -0.6, 2.5, 0.86),
         'plain': (1.0, 0.0, 0.0, 0.96)}
HOP = 600 / 2 / 24000             # seconds per step of the tune
PRED, USED = '/encoder/Reshape_output_0', '/decoder/decoder/Unsqueeze'


def _model():
    """The usual model file with one more input (what to add to the tune) and one more output (the tune)."""
    src, dst = f'{MODELS}/kokoro-v1.0.onnx', f'{MODELS}/kokoro-v1.0-tune.onnx'
    if not os.path.exists(dst):
        import onnx
        from onnx import helper, TensorProto
        m = onnx.load(src)
        g = m.graph
        i, node = next((i, n) for i, n in enumerate(g.node) if n.name == USED)
        assert node.input[0] == PRED
        node.input[0] = 'tune_used'
        g.node.insert(i, helper.make_node('Add', [PRED, 'tune_add'], ['tune_used'], name='tune_add_node'))
        g.input.append(helper.make_tensor_value_info('tune_add', TensorProto.FLOAT, ['a', 'b']))
        g.output.append(helper.make_tensor_value_info(PRED, TensorProto.FLOAT, None))
        onnx.save(m, dst)
    return dst


def shape_tune(f, mood, a):
    """The new tune (Hz) for a predicted one; a = the plain take, to know where she is speaking."""
    wide, up, lift, _ = MOODS[mood]
    n = int(HOP * 24000)
    loud = np.sqrt(np.mean(np.resize(a, (len(f), n)) ** 2, 1)) > 0.025
    v = (f > 70) & loud                                 # steps where she is singing the tune
    if v.sum() < 4:
        return f
    mid = np.median(f[v])
    st = 12 * np.log2(np.maximum(f, 1) / mid)
    new = st * wide + up
    last = np.where(v)[0][-1]
    n = int(0.42 / HOP)
    k = np.clip((np.arange(len(f)) - (last - n)) / n, 0, 1)
    new = new + lift * k * k * (3 - 2 * k)
    new = np.where(new > 0, 9.5, 8.0) * np.tanh(new / np.where(new > 0, 9.5, 8.0))      # never a squeak, never a growl
    return np.where(f > 70, mid * 2 ** (new / 12), f).astype(np.float32)


class Teller:
    def __init__(self, voice, lang):
        import onnxruntime as ort
        from kokoro_onnx import Kokoro
        self.k = Kokoro(f'{MODELS}/kokoro-v1.0.onnx', f'{MODELS}/voices-v1.0.bin')
        self.s = ort.InferenceSession(_model(), providers=['CPUExecutionProvider'])
        self.style, self.lang = self.k.voices[voice], lang

    def say(self, text, mood='plain', speed=1.0):
        """(samples, rate, tune before, tune after)"""
        ids = self.k.tokenizer.tokenize(self.k.tokenizer.phonemize(text, self.lang))
        feed = dict(tokens=np.array([[0, *ids, 0]], np.int64), style=self.style[len(ids)].astype(np.float32),
                    speed=np.array([MOODS[mood][3] * speed], np.float32), tune_add=np.zeros((1, 1), np.float32))
        a, f = self.s.run(['audio', PRED], feed)
        f0 = f.reshape(-1)
        new = shape_tune(f0, mood, np.asarray(a).reshape(-1))
        if mood != 'plain':
            feed['tune_add'] = (new - f0).reshape(f.shape).astype(np.float32)
            a = self.s.run(['audio'], feed)[0]
        return np.asarray(a).reshape(-1), 24000, f0, new
