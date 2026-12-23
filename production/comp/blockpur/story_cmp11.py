"""Intermediate 1 "Who Is Blinking the Lights?": binary, bits and bytes. Scenes are data for stage.py."""
from stage import A, P, shot, opening, words, now_you_try, ending, swarm, burst, bytes_rain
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
FOUR = {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.2, 5.6), 'pixel': (12.4, 4.2)}
TOWN = {'mausa': (0.6, 5.6), 'chutki': (4.6, 4.4), 'jeebo': (8.4, 5.0)}
S_SPOTS = [(190 + i * 125, 780) for i in range(6)]
SHOTS = [
    shot('street_night', 'n1 e01 c1 e02 e03 wait:0.5', TOWN, 'mystery', props=[
        P(A('bulbs', '00000', size=130), (500, 760), 'n1@blink', 'n1.end', then=[('n1@on.', A('bulbs', '10000', size=130)),
          ('n1@on.#2', A('bulbs', '10010', size=130)), ('n1@on.#3', A('bulbs', '10011', size=130))], out='none'),
        P(blinking, (0, 0), 'n1.end')], sfx=[('n1@on.', 'blip'), ('n1@off', 'thunk'), ('n1@off#2', 'thunk'), ('n1@on.#2', 'blip'), ('n1@on.#3', 'blip')],
        acts={'chutki': [('hop', 'c1')], 'jeebo': [('hop', 'e03'), ('shake', 'e03@night', 0.8)]}),
    shot('street_night', 'p1 e04 cz wait:0.8', GANG, None, props=[P(blinking, (0, 0), 'start')],
        acts={'chutki': [('hop', 'e04')], 'kabir': [('shake', 'cz', 1.0)]}),
    *opening(),
    shot('meadow_night', 'e05 e06', GANG, 'tour', props=[
        P(A('bulbs', '00000', size=130), (500, 760), 'start', then=[('e05@on.', A('bulbs', '10000', size=130)),
          ('e05@on.#2', A('bulbs', '10010', size=130)), ('e05@on.#3', A('bulbs', '10011', size=130))], anim='fade', sfx='')],
        sfx=[('e05@on.', 'blip'), ('e05@off', 'thunk'), ('e05@off#2', 'thunk'), ('e05@on.#2', 'blip'), ('e05@on.#3', 'blip')], acts={'chutki': [('hop', 'e06')]}),
    shot('meadow_night', 'n2 e07 k1 e08 e09 e10', FOUR, None, props=[
        P(A('bulbs', '10011', size=126), (500, 700), 'n2@five'),
        P(A('row', [A('label', q, 84, (60, 40, 20), (255, 240, 200, 250), 'pix', (20, 26), 12) for q in '10011'], 26), (500, 900), 'e07@on goes', 'k1'),
        P(A('card', '', ['ON  =  1', 'OFF  =  0'], size=54), (500, 960), 'k1', 'e08'),
        P(swarm([A('bulbs', '1', size=70), A('bulbs', '0', size=70)], [(960, 1050), (520, 900), (-60, 1040)], 30, 70, 0.3, 3.0, 40), (0, 0), 'e08@millions', 'e09'),
        P(A('row', [A('bulbs', '1', size=150), A('bulbs', '0', size=150)], 60), (500, 960), 'e08@on, or', None)],
        acts={'chutki': [('hop', 'e07')], 'pixel': [('hop', 'e10')]}),
    shot('meadow_night', 'p2 e11 e12 e13 c2', FOUR, None, poster='c2.end-0.3', props=[
        P(A('bulbs', '10011', size=126), (500, 680), 'start', anim='none', sfx='', then=[('p2@sixteen', A('bulbs', '10011', True, 126))]),
        *[P(A('label', q, 64), (190 + i * 155, 950), f'e12@{w}', 'e13') for i, (q, w) in enumerate((('1', 'one'), ('2', 'two'), ('4', 'four'), ('8', 'eight'), ('16', 'sixteen')))],
        *[P(A('row', [A('icon', 'laddoo', 62 if n < 8 else 52)] * n, 6), (500, 880 + i * 62), f'e13@{w}', 'c2') for i, (n, w) in enumerate(((1, 'one'), (2, 'two'), (4, 'four'), (8, 'eight')))],
        P(A('label', '16', 60), (280, 940), 'c2@sixteen'), P(A('label', '+ 2', 60), (440, 940), 'c2@two'),
        P(A('label', '+ 1', 60), (590, 940), 'c2@one'), P(A('label', '= 19', 60, (60, 40, 20), (255, 214, 80, 250)), (755, 940), 'c2@nineteen', sfx='ding')],
        acts={'mausa': [('hop', 'e13@eight')]}),
    shot('meadow_night', 'e14 e15 k2 wait:0.6', FOUR, 'quiz', props=[
        P(A('label', '19 ?', 110, (60, 40, 20), (255, 214, 80, 250), 'pix', (26, 34)), (500, 680), 'e14', bob=10),
        P(A('card', '', ['A = 1', 'B = 2', 'C = 3 ...'], 'paper', size=52), (500, 940), 'e15@a was', 'k2'),
        P(A('card', '', ['1 = A    2 = B    3 = C', '19 = S !'], 'gold', 1, 48), (500, 920), 'k2', sfx='ding')], acts={'kabir': [('hop', 'k2')]}),
    shot('street_night', 'e16 e17 e18 n3 c3 wait:0.4', {'kabir': (0.6, 5.0), 'chutki': (4.4, 4.4), 'jeebo': (8.6, 5.0)}, 'game', props=[
        P(blinking, (0, 0), 'start', 'e17'),
        P(A('label', '14 = N', 52, (60, 40, 20), (255, 240, 200, 250), 'pix', (22, 26), 12), (320, 760), 'e17@fourteen', 'n3'),
        P(A('label', '1 = A', 52, (60, 40, 20), (255, 240, 200, 250), 'pix', (22, 26), 12), (690, 760), 'e17@one', 'n3'),
        P(A('label', '3 = C', 52, (60, 40, 20), (255, 240, 200, 250), 'pix', (22, 26), 12), (320, 930), 'e18@three', 'n3'),
        P(A('label', '11 = K', 52, (60, 40, 20), (255, 240, 200, 250), 'pix', (22, 26), 12), (690, 930), 'e18@eleven', 'n3')] + [
        P(A('label', ch, 92, (60, 40, 20), (255, 240, 200, 250), 'pix', (22, 22), 12), S_SPOTS[i], f'n3+{0.7 + i * 0.55}', anim='drop')
        for i, ch in enumerate('SNACKS')], acts={'chutki': [('hop', 'e17'), ('hop', 'c3@snacks')], 'jeebo': [('hop', 'e16@painted')]}),
    shot('sandy_night', 'n4 wait:0.9', {'oont': (7.0, 6.0)}, 'game', props=[
        P(A('mirror', 'torch', 'h'), (225, 860), 'n4@torch', sway=10),
        P(A('icon', 'samosa', 170), (520, 640), 'n4.end-1.6', bob=14), P(A('icon', 'heart', 90), (690, 600), 'n4.end-0.9', bob=10)]),
    shot('meadow_night', 'e19 e20 e21 e22', {'kabir': (0.4, 5.0), 'chutki': (3.8, 4.4), 'mausa': (7.0, 5.6), 'jeebo': (10.6, 5.0)}, None, props=[
        P(A('icon', 'samosa', 210), (500, 740), 'e19@snack', 'e21', bob=12),
        P(A('label', 'YES ?', 90, (60, 40, 20), (255, 214, 80, 250), 'pix', (24, 30)), (500, 740), 'e21@how do', 'e22'),
        P(A('label', 'Y = 25', 80, (60, 40, 20), (255, 214, 80, 250), 'pix', (22, 28)), (500, 620), 'e22@y is'),
        P(A('bulbs', '00000', True, 126), (500, 860), 'e22@y is', then=[('e22@sixteen', A('bulbs', '10000', True, 126)), ('e22@eight', A('bulbs', '11000', True, 126)), ('e22@and one', A('bulbs', '11001', True, 126))])],
        acts={'mausa': [('hop', 'e20')], 'chutki': [('hop', 'e21')]}),
    shot('sandy_night', 'e23 wait:0.8', {'oont': (7.0, 6.0)}, None, props=[
        P(A('bulbs', '11001', size=110), (440, 640), 'start', bob=6), P(burst(('star', 'heart'), (440, 760)), (0, 0), 'e23@dance', sfx='sparkle')],
        acts={'oont': [('hop', 'e23@dance'), ('hop', 'e23@dance+0.9'), ('hop', 'wait')]}),
    shot('meadow', 'k3 p3 e24 e25', GANG, 'home', props=[
        P(A('tag', 'note', 'song'), (240, 720), 'k3@song', 'p3', bob=8), P(A('tag', 'camera', 'photo'), (500, 720), 'k3@photo', 'p3', bob=8),
        P(A('tag', 'tv', 'game'), (760, 720), 'k3@game', 'p3', bob=8), P(bytes_rain(box=(150, 540, 860, 1040)), (0, 0), 'p3', 'e24'),
        P(A('icon', 'peacock', 330), (500, 720), 'e24@peacock', None, move=[('e25@every', (300, 720), 0.6)]),
        P(A('label', '01001', 64, (220, 255, 240), (30, 60, 130, 250), 'pix'), (690, 640), 'e25@number'),
        P(A('label', '11010', 64, (220, 255, 240), (30, 60, 130, 250), 'pix'), (690, 760), 'e25@row'),
        P(A('label', '10110', 64, (220, 255, 240), (30, 60, 130, 250), 'pix'), (690, 880), 'e25@ones and')]),
    shot('meadow', 'x1 x2 x3 x4 e26', {'kabir': (0.4, 5.0), 'chutki': (3.6, 4.4), 'mausa': (6.6, 5.6), 'jeebo': (9.8, 5.0), 'pixel': (13.2, 4.0)}, None, props=[
        P(A('tag', 'bulb', '1 bit', 150), (500, 660), 'x1@each', 'x2'),
        P(A('bulbs', '10110010', size=74), (500, 880), 'x1@eight', 'x4', then=[('x2@eight', A('bulbs', '11111111', True, 74))]),
        P(A('label', '8 bits = 1 byte', 52), (500, 1010), 'x1@byte', 'x2@two hundred'),
        P(A('label', '255', 96, (60, 40, 20), (255, 214, 80, 250), 'pix'), (500, 1030), 'x2@two hundred', 'x4', sfx='ding'),
        P(swarm(['samosa'], [(950, 1040), (500, 560), (-80, 1000)], 40, 90, 0.16, 1.9), (0, 0), 'x4', sfx='pop')],
        acts={'jeebo': [('hop', 'x4')], 'mausa': [('shake', 'e26', 0.8)]}),
    shot('sandy_night', 'e27 wait:0.8', {'kabir': (0.4, 5.0), 'chutki': (3.4, 4.4), 'oont': (9.6, 6.0)}, 'home', props=[
        P(A('row', [A('icon', 'samosa', 120)] * 5), (440, 720), 'e27@samosa', bob=8),
        P(A('label', 'THANK YOU', 70, (60, 40, 20), (255, 240, 200, 250), 'pix', (22, 28)), (440, 900), 'e27@thank', sfx='sparkle')]),
    words('e28 e29 e30'),
    now_you_try('e31 e32 e33', 'kabir chutki mausa', [
        P(A('bulbs', '00000', True, 120), (500, 820), 'e31@hold up', then=[('e31@thumb', A('bulbs', '00001', True, 120)), ('e31@then two', A('bulbs', '00010', True, 120)),
          ('e31@then four', A('bulbs', '00100', True, 120)), ('e31@then eight', A('bulbs', '01000', True, 120)), ('e31@sixteen', A('bulbs', '10000', True, 120)), ('e32@nine', A('bulbs', '01001', True, 120))]),
        P(A('label', '8 + 1 = 9', 60), (500, 1000), 'e32@thumb', sfx='ding')], acts={'chutki': [('hop', 'e32')], 'mausa': [('shake', 'e33', 0.6)]}),
    ending({'chutki': (1.6, 5.4), 'mausa': (5.6, 6.4), 'pixel': (10.6, 5.0)}, [
        P(A('bulbs', '00111', True, 120), (500, 760), 'nh@five fingers', 'end'),
        P(A('label', '4 + 2 + 1 = 7', 56), (500, 940), 'nh@up is', 'end')]),
]
