"""Intermediate 1 "Who Is Blinking the Lights?": binary, bits and bytes. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, ending, swarm, bytes_rain
import stage

ID = 'cmp11'
TITLE = 'Who Is Blinking the Lights?'
SEASON_LINE = 'Intermediate \u00b7 Episode 1'
SOURCE = ['From the textbook', 'Class 6 to 8 Computer books, Binary Numbers', 'Bits, bytes and how computers store everything']
WORDS = [('Binary', 'counting with only two digits: 1 and 0'), ('Bit', 'one single 1 or 0'), ('Byte', 'eight bits together')]
NUGGET = 'Everything in a computer\nis just on and off.'


def blinking(img, t, u, c):
    k = int(t * (3 if u < 6 else 7))
    bits = ''.join('1' if (k * 7 + i * 5 + (k >> 1) * i) % 3 else '0' for i in range(5))
    stage.put(img, stage.draw(A('bulbs', bits, size=130)), 500, 760)


GANG = {'kabir': (1.0, 5.0), 'chutki': (5.0, 4.4), 'pixel': (10.4, 4.4)}
SHOTS = [
    shot('street_night', 'n1 c1 p1 cz wait:0.8', GANG, 'mystery', props=[
        P(A('bulbs', '00000', size=130), (500, 760), 'n1@blink', 'n1.end', then=[('n1@on.', A('bulbs', '10000', size=130)),
          ('n1@on.#2', A('bulbs', '10010', size=130)), ('n1@on.#3', A('bulbs', '10011', size=130))], out='none'),
        P(blinking, (0, 0), 'n1.end')], sfx=[('n1@on.', 'blip'), ('n1@off', 'thunk'), ('n1@off#2', 'thunk'), ('n1@on.#2', 'blip'), ('n1@on.#3', 'blip')],
        acts={'chutki': [('hop', 'c1')], 'kabir': [('shake', 'cz', 1.0)]}),
    *opening(),
    shot('meadow_night', 'n2 k1 p2 c2 k2 wait:0.6', GANG, 'tour', poster='c2.end-0.3', props=[
        P(A('bulbs', '10011', size=126), (500, 700), 'n2@five', then=[('p2@sixteen', A('bulbs', '10011', True, 126))]),
        P(A('card', '', ['ON  =  1', 'OFF  =  0'], size=54), (500, 960), 'k1', 'k1.end'),
        P(A('label', '16', 60), (280, 940), 'c2@sixteen'), P(A('label', '+ 2', 60), (440, 940), 'c2@two'),
        P(A('label', '+ 1', 60), (590, 940), 'c2@one'), P(A('label', '= 19', 60, (60, 40, 20), (255, 214, 80, 250)), (755, 940), 'c2@nineteen', sfx='ding'),
        P(A('card', '', ['1 = A    2 = B    3 = C', '19 = S !'], 'gold', 1, 48), (500, 1075), 'k2')]),
    shot('street_night', 'n3 c3', GANG, None, props=[
        P(A('label', ch, 92, (60, 40, 20), (255, 240, 200, 250), 'pix', (22, 22), 12), (190 + i * 125, 780), f'n3+{0.7 + i * 0.55}', anim='drop')
        for i, ch in enumerate('SNACKS')] + [P(blinking, (0, 0), 'start', 'n3+0.4')], acts={'chutki': [('hop', 'c3@snacks')]}),
    shot('sandy_night', 'n4 wait:0.9', {'oont': (7.0, 6.0)}, 'game', props=[
        P(A('mirror', 'torch', 'h'), (225, 860), 'n4@torch', sway=10),
        P(A('icon', 'samosa', 170), (520, 640), 'n4.end-1.6', bob=14), P(A('icon', 'heart', 90), (690, 600), 'n4.end-0.9', bob=10)]),
    shot('meadow', 'k3 p3 x1 x2 x3 x4 wait:1.2', {'kabir': (0.6, 5.0), 'chutki': (4.0, 4.4), 'jeebo': (7.6, 5.0), 'pixel': (12.4, 4.2)}, 'home', props=[
        P(A('tag', 'note', 'song'), (240, 720), 'k3@song', 'p3', bob=8), P(A('tag', 'camera', 'photo'), (500, 720), 'k3@photo', 'p3', bob=8),
        P(A('tag', 'tv', 'game'), (760, 720), 'k3@game', 'p3', bob=8), P(bytes_rain(box=(150, 540, 860, 1040)), (0, 0), 'p3', 'x1'),
        P(A('tag', 'bulb', '1 bit', 150), (500, 660), 'x1@each'),
        P(A('bulbs', '10110010', size=74), (500, 880), 'x1@eight', then=[('x2@eight', A('bulbs', '11111111', True, 74))]),
        P(A('label', '8 bits = 1 byte', 52), (500, 1010), 'x1@byte', 'x2@two hundred'),
        P(A('label', '255', 96, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 1030), 'x2@two hundred', 'x4', sfx='ding'),
        P(swarm(['samosa'], [(950, 1040), (500, 560), (-80, 1000)], 26, 90, 0.16, 1.9), (0, 0), 'x4', sfx='pop')],
        acts={'jeebo': [('hop', 'x4')]}),
    words(),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('bulbs', '00111', True, 120), (500, 760), 'nh@five fingers', 'end'),
        P(A('label', '4 + 2 + 1 = 7', 56), (500, 940), 'nh@up is', 'end')]),
]
