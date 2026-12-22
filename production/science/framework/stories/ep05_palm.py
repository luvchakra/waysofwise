"""The Ways of Superstitions, Season 1, Episode 5: The Itchy Palm Lottery (itchy palm means money)."""
import math
from wos.engine import *
from wos import scisets, hindi
from wos.scisets import ctext, chalk_line, _rng, CHALK, _text
from wos.sets import PROPS

# New Hindi words for this episode (merge into wos/hindi.py WORDS when the shared framework is updated)
hindi.WORDS.update({'paisa': 'पैसा', 'aa': 'आ', 'raha': 'रहा', 'wah': 'वाह'})

EP = Episode(
    id='wos05', title='The Itchy Palm Lottery', subtitle='The Ways of Superstitions · Episode 5',
    nugget="Scratch, scratch! It's dry skin, not a jackpot.",
    nugget_sub="Kaalu's Rule #5. An itch is a nerve signal, not a bank statement.",
    source='', tod='morning', rain=False, seed=15,
    quotes=[("Dry winter air pulls water out of the skin's outer layer, and dry skin itches.",
             "American Academy of Dermatology: dry skin"),
            ("Nickel is one of the most common causes of skin allergy, and many coins contain it.",
             "Nestle et al., Nature 2002: nickel release from coins")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[excited]Arre! Right hand itching! [joy]Paisa aa raha hai! Money is coming!"),
    ('k1', 'kaalu', "[sarcastic]Ninety seconds later, Pappu Chacha owned a lottery ticket."),
    ('p2', 'pappu', "[joy]Arre wah! Crorepati, here I come!"),
    ('p3', 'pappu', "[shock]Arre baap re! Now the left one! [upset]Left hand means money going!"),
    ('p4', 'pappu', "[scared]Haaye... both hands?!"),
    ('k2', 'kaalu', "[sarcastic]Both hands. So the money is... coming and going? [sure]That's just a shop."),
    ('t1', 'tara', "[curious]Chacha? [question]How do we know it's money? [sure]It's December."),
    ('p5', 'pappu', "[sure]Arre, it's tested over generations!"),
    ('k3', 'kaalu', "Itching is a nerve signal. Your skin is filing a complaint."),
    ('k4', 'kaalu', "In winter, the air is dry. [disappointed]Your skin loses water, and cracks a little... [sure]and the nerves complain."),
    ('k5', 'kaalu', "Soap and detergent wash away the skin's oils. [sarcastic]That makes it worse."),
    ('k6', 'kaalu', "[surprised]And Pappu Chacha touches coins all day! Many coins contain nickel... and lots of people are allergic to nickel."),
    ('k7', 'kaalu', "[sarcastic]So yes, his palms itch because of money. [sure]Just not the way he thinks."),
    ('d1', 'dadi', "[kind]Arre beta, hands give money, and hands take money. [sure]So people linked hands with fortune."),
    ('d2', 'dadi', "Palm reading exists in many countries. [sarcastic]Not only in our gully."),
    ('k8', 'kaalu', "And when money did come after an itch, people remembered. [disappointed]When it didn't... they forgot."),
    ('k9', 'kaalu', "[sarcastic]By this science, Pappu Chacha should be a billionaire. He scratches every ten minutes."),
    ('k10', 'kaalu', "That evening... the lottery results."),
    ('p6', 'pappu', "[disappointed]Not even close. [upset]Hey Bhagwan..."),
    ('d3', 'dadi', "[kind]Rub this in. [sure]Save a hundred rupees a week."),
    ('p7', 'pappu', "[surprised]Arre... the itch is gone!"),
    ('t2', 'tara', "[joy]Writing it down, Chacha!"),
    ('k11', 'kaalu', "Kaalu's Rule number five. Your skin is talking about weather, not wealth."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)


def sa(k, a, b=None):
    return smooth(k * 6 - a) if b is None else smooth(k * b - a)


# ---------------------------------------------------------------- chalk boards for this episode
def _palm(ctx, cx, cy, sc, a, col=CHALK, w=7):
    """A chalk outline of an open palm."""
    pts = [(-70, 160), (-80, 40), (-150, -40), (-130, -70), (-70, -20), (-70, -150), (-45, -165), (-30, -40),
           (-25, -200), (0, -210), (10, -45), (25, -190), (52, -185), (45, -35), (70, -150), (95, -140), (80, 40), (70, 160)]
    chalk_line(ctx, [(cx + x * sc, cy + y * sc) for x, y in pts], a, w, col)


def board_skin(ctx, t, k):
    """Itch = nerve signal; dry winter air cracks the skin; soap strips oils."""
    ctext(ctx, 'ITCH = A NERVE SIGNAL', 540, 420, 62, sa(k, 0))
    a = sa(k, 0.4)
    # skin cross-section: top layer of tiles, below a wavy nerve ending
    for i in range(8):
        x0 = 150 + i * 95
        crack = sa(k, 2.6) * (6 + 10 * (i % 3))
        chalk_line(ctx, [(x0 + crack * 0.3, 900), (x0 + 88, 900 - crack * 0.4), (x0 + 88, 960), (x0 + crack * 0.3, 960),
                         (x0 + crack * 0.3, 900)], a, 5, (1, 0.85, 0.75))
    chalk_line(ctx, [(150, 1010), (930, 1010)], a, 5)
    ctext(ctx, 'skin', 120, 940, 40, a, anchor='r') if False else ctext(ctx, 'skin', 540, 1070, 40, a, col=(1, 0.85, 0.75))
    b = sa(k, 1.0)
    wob = math.sin(t * 9) * 8
    chalk_line(ctx, [(540, 1300), (530, 1220), (555, 1140), (535, 1060), (540, 980)], b, 7, GOLD)
    for dx in (-40, 40):
        chalk_line(ctx, [(540, 1000), (540 + dx + wob * (dx / 40), 930)], b, 6, GOLD)
    ctext(ctx, 'nerve: "ITCHY!"', 760, 1250, 46, b, col=GOLD)
    # winter wind from the left
    c = sa(k, 2.0)
    for j in range(3):
        y = 610 + j * 60
        chalk_line(ctx, [(120, y), (260, y - 15), (380, y), (460, y + 10)], c, 6, BLUE)
    ctext(ctx, 'dry winter air', 300, 800, 46, c, col=BLUE)
    ctext(ctx, 'water escapes', 300, 852, 42, c, col=BLUE)
    for j in range(4):   # droplets rising out of the cracks
        yy = 880 - 120 * ((t * 0.6 + j * 0.25) % 1)
        ellipse(ctx, 250 + j * 160, yy, 9, 13)
        setc(ctx, BLUE + (0.8 * c,))
        ctx.fill()
    # soap bottle on the right
    d = sa(k, 4.0)
    chalk_line(ctx, [(760, 560), (760, 800), (900, 800), (900, 560), (760, 560)], d, 6, (0.85, 0.75, 1.0))
    chalk_line(ctx, [(810, 560), (810, 510), (850, 510), (850, 560)], d, 6, (0.85, 0.75, 1.0))
    ctext(ctx, 'SOAP', 830, 690, 44, d, col=(0.85, 0.75, 1.0))
    for j in range(5):
        ellipse(ctx, 700 + j * 45, 520 - (j % 2) * 40, 14, 14)
        setc(ctx, (0.85, 0.75, 1.0, 0.7 * d))
        ctx.set_line_width(4)
        ctx.stroke()
    ctext(ctx, 'washes away the oils', 800, 860, 40, d, col=(0.85, 0.75, 1.0))
    ctext(ctx, 'dry + cracked = ITCHY', 540, 1450, 62, sa(k, 4.8), col=GREEN)


def _coin(ctx, x, y, r, a, label=None, glow=0.0):
    if glow > 0:
        ctx.set_source(rad_grad(x, y, r * 0.5, r * 2.2, [(0, (0.6, 0.95, 0.6, 0.35 * glow * a)), (1, (0.6, 0.95, 0.6, 0))]))
        ctx.paint()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    setc(ctx, GOLD + (0.9 * a,))
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.arc(x, y, r * 0.75, 0, 2 * math.pi)
    setc(ctx, GOLD + (0.5 * a,))
    ctx.set_line_width(3)
    ctx.stroke()
    if label:
        ctext(ctx, label, x, y + r * 0.3, r * 0.8, a, col=GREEN if glow else GOLD)


def board_nickel(ctx, t, k):
    """Coins contain nickel, a common allergy: the money really does make his palms itch."""
    ctext(ctx, 'COINS ALL DAY', 540, 420, 64, sa(k, 0))
    a = sa(k, 0.5)
    _palm(ctx, 300, 900, 1.4, a)
    pile = [(560, 1050), (660, 1030), (760, 1050), (610, 960), (710, 950), (660, 870), (860, 1040)]
    for i, (x, y) in enumerate(pile):
        b = sa(k, 0.8 + i * 0.25)
        g = sa(k, 2.6) * (0.6 + 0.4 * math.sin(t * 4 + i))
        _coin(ctx, x, y, 52, b, 'Ni' if i % 2 == 0 else '₹', g if i % 2 == 0 else 0)
    c = sa(k, 2.6)
    ctext(ctx, 'Ni = NICKEL', 720, 760, 58, c, col=GREEN)
    # histamine "flags" waving at the nerve
    d = sa(k, 3.6)
    for j in range(4):
        x, y = 210 + j * 70, 1180 + (j % 2) * 40
        chalk_line(ctx, [(x, y + 60), (x, y - 20)], d, 5, RED)
        fl = math.sin(t * 8 + j) * 12
        ctx.move_to(x, y - 20); ctx.line_to(x + 50, y - 10 + fl); ctx.line_to(x, y + 10); ctx.close_path()
        setc(ctx, RED + (0.85 * d,)); ctx.fill()
    ctext(ctx, 'allergy alarm (histamine)', 540, 1330, 46, d, col=RED)
    ctext(ctx, 'itchy BECAUSE of money!', 540, 1470, 64, sa(k, 4.6), col=GOLD)


def board_memory(ctx, t, k):
    """Remembered hits, forgotten misses; the billionaire gag."""
    ctext(ctx, 'WHAT WE REMEMBER', 540, 420, 64, sa(k, 0))
    a = sa(k, 0.6)
    chalk_line(ctx, [(540, 520), (540, 1180)], a, 5)
    ctext(ctx, 'itch + money', 300, 560, 48, a, col=GOLD)
    ctext(ctx, 'itch + nothing', 780, 560, 48, a, col=BLUE)
    # one bright memory on the left
    b = sa(k, 1.2)
    _coin(ctx, 300, 760, 80, b, '₹', 0.6)
    ctext(ctx, '"I KNEW IT!"', 300, 960, 54, b, col=GOLD)
    # many faded ones on the right
    r = _rng(55)
    for i in range(18):
        c = sa(k, 1.8 + i * 0.12)
        x, y = 650 + (i % 5) * 62, 680 + (i // 5) * 110
        _palm(ctx, x, y, 0.22, c, (0.85, 0.85, 0.8), 3)
        fade = sa(k, 3.2)
        ctx.rectangle(x - 34, y - 52, 68, 104)
        setc(ctx, (0.13, 0.25, 0.21, 0.75 * fade))
        ctx.fill()
    ctext(ctx, '(forgotten)', 780, 1180, 44, sa(k, 3.2), col=(0.85, 0.85, 0.8))
    d = sa(k, 4.2)
    ctext(ctx, 'Pappu: ~100 itches a day', 540, 1350, 52, d, col=RED)
    ctext(ctx, '= BILLIONAIRE?  No.', 540, 1460, 64, sa(k, 4.8), col=GREEN)


scisets.BOARDS.update(skin=board_skin, nickel=board_nickel, memory=board_memory)


# ---------------------------------------------------------------- props for this episode
def lottery_stall(ctx, x, y, sc=1.0, t=0.0):
    """A little roadside lottery kiosk with tickets on strings."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.rectangle(-170, -330, 340, 330)
    ctx.set_source(lin_grad(0, -330, 0, 0, [(0, '#e0463a'), (1, '#a8261e')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-190, -400, 380, 80)
    fill_stroke(ctx, '#f4d35e', 5, LINE)
    _text(ctx, 'LOTTERY', 0, -345, 54, '#a8261e')
    ctx.rectangle(-150, -310, 300, 160); setc(ctx, '#3a2a22'); ctx.fill()
    for j in range(6):   # tickets hanging
        tx = -130 + j * 50
        sw = math.sin(t * 2 + j) * 3
        ctx.rectangle(tx + sw, -300, 38, 70)
        fill_stroke(ctx, ['#ffe9a8', '#c8f0ff', '#ffd0e0'][j % 3], 2.5, LINE)
    ctx.rectangle(-170, -140, 340, 30); fill_stroke(ctx, '#c98e52', 4, LINE)
    _text(ctx, '₹ 1 CRORE!', 0, -40, 44, '#fff4d0', outline='#6b1610')
    ctx.restore()


def ticket(ctx, x, y, sc=1.0, t=0.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.rectangle(-55, -32, 110, 64)
    fill_stroke(ctx, '#ffe9a8', 3, LINE)
    ctx.rectangle(-48, -25, 96, 16); setc(ctx, '#e0463a'); ctx.fill()
    _text(ctx, '7 4 1 9 2', 0, 18, 22, '#3a2a22')
    ctx.restore()


def cream(ctx, x, y, sc=1.0, t=0.0):
    """A round tub of moisturiser."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.rectangle(-48, -40, 96, 50)
    ctx.set_source(lin_grad(-48, 0, 48, 0, [(0, '#3d7fd6'), (0.5, '#6fa8ee'), (1, '#2a5ea8')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, -40, 48, 14); fill_stroke(ctx, '#e8f1fb', 4, LINE)
    ellipse(ctx, 0, 10, 48, 14); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    _text(ctx, 'CREAM', 0, -5, 22, '#ffffff')
    ctx.restore()


PROPS['stall'] = lottery_stall
PROPS['ticket'] = ticket
PROPS['cream'] = cream


def calendar(ctx, x, y, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(-90, 0, 180, 210)
    fill_stroke(ctx, '#fffaf0', 4, LINE)
    ctx.rectangle(-90, 0, 180, 56); setc(ctx, '#d64535'); ctx.fill()
    _text(ctx, 'DECEMBER', 0, 40, 32, '#ffffff')
    for i in range(20):
        ctx.rectangle(-75 + (i % 5) * 31, 70 + (i // 5) * 33, 24, 24)
        setc(ctx, (0.2, 0.2, 0.2, 0.25)); ctx.fill()
    ellipse(ctx, 0, -12, 6, 6); setc(ctx, LINE); ctx.fill()
    ctx.restore()


def tv(ctx, x, y, t, k):
    """Old TV on the counter showing the lottery results; k reveals the winning number."""
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(-150, -220, 300, 220)
    fill_stroke(ctx, '#5a4434', 6, LINE)
    ctx.rectangle(-125, -200, 250, 170)
    ctx.set_source(lin_grad(0, -200, 0, -30, [(0, '#2d6fb0'), (1, '#173f6e')])); ctx.fill()
    _text(ctx, 'RESULT', 0, -160, 34, '#f4d35e')
    nums = '3 8 0 5 6'
    _text(ctx, nums[:max(0, int(k * len(nums) + 0.5))], 0, -80, 46, '#ffffff')
    chalk_line(ctx, [(-60, -260), (-10, -220)], 1, 4, (0.3, 0.3, 0.3))
    chalk_line(ctx, [(70, -270), (20, -220)], 1, 4, (0.3, 0.3, 0.3))
    ctx.restore()


def rupees(cx, cy, t0=0.0, t1=99.0, n=7):
    """Rupee signs popping out around a head while the eyes 'light up'."""
    def fx(ctx, tl, tg, d):
        if not (t0 < tl < t1):
            return
        for i in range(n):
            ph = ((tl - t0) * 0.7 + i / n) % 1
            ang = i / n * 2 * math.pi + 0.4
            r = 90 + 160 * ph
            a = math.sin(ph * math.pi) * smooth((tl - t0) / 0.4) * (1 - smooth((tl - t1 + 0.4) / 0.4))
            _text(ctx, '₹', cx + math.cos(ang) * r, cy + math.sin(ang) * r * 0.8, 70 + 30 * ph, '#ffd34a',
                  outline='#7a4e10', alpha=a)
    return fx


def itch_lines(pts, t0=0.0, t1=99.0):
    """Little red scratch marks next to the itchy hand(s)."""
    def fx(ctx, tl, tg, d):
        for (x, y, s0, s1) in pts:
            if not (max(t0, s0) < tl < min(t1, s1)):
                continue
            for j in range(3):
                ph = (tl * 3 + j / 3) % 1
                a = math.sin(ph * math.pi)
                ctx.move_to(x - 30 + j * 30, y - 20 - 20 * ph)
                ctx.line_to(x - 20 + j * 30, y - 45 - 20 * ph)
                setc(ctx, (0.95, 0.3, 0.25, 0.9 * a)); ctx.set_line_width(6); ctx.stroke()
    return fx


def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            f(ctx, tl, tg, d)
    return fx


SCRATCH = lambda tl, d: ((0.5, -1.55 + 0.12 * math.sin(tl * 22)), (0.75, -2.1))   # left fingers scratching right palm
SCRATCH_L = ((0.75, -2.1), (0.5, -1.55))
FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
PAPPU_SHOP = (560, 1700)
K_COUNTER = lambda **k: Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, **k)

# ---- title: the store in the morning, Kaalu on the counter
EP.shot('title', dur=6.6, set='store', cam=move((540, 1100, 1.0), (560, 1150, 1.1)), music='intro',
        sfx=[(0.3, 'birds'), (0.6, 'shutter')],
        actors=[K_COUNTER(eye=0.6, smile=0.3, look=(-0.4, -0.2))])

# ---- cold open: the right palm itches, rupee eyes
EP.shot('itch', lines=['p1'], pre=0.5, post=0.6, set='store', music='playful',
        cam=move((560, 1150, 1.2), (580, 1120, 1.4)), sfx=[(2.2, 'ting')],
        fx=both(rupees(560, 900, 2.0), itch_lines([(660, 1230, 0.2, 2.4)])),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms=lambda tl, d: SCRATCH(tl, d) if tl < 2.2 else 'cheer',
                      expr=lambda tl, d: 'curious' if tl < 2.0 else 'joy', look=(0, 0.3),
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 4)) if tl > 2.3 else 0),
                K_COUNTER(eye=0.5, smile=0.2, look=(-0.8, 0))])

# ---- the lottery stall, ninety seconds later
EP.shot('stall', lines=['k1', 'p2'], pre=0.3, post=0.6, set='lane', card='90 seconds later...', music='playful',
        cam=fixed(540, 1250, 1.05), sfx=[(0.2, 'birds'), (3.6, 'pop')],
        props_back=[('stall', 800, 1640, 1.0)],
        actors=[Actor('pappu', 'walk', at=(-150, 1830), to=(480, 1830), move=(0.0, 2.6), scale=1.0, look=(0.6, -0.2), turn=0.3,
                      arms=lambda tl, d: 'down' if tl < 3.4 else ((0.12, 0.08), (2.4, 0.4)),
                      hold=lambda tl, d: None if tl < 3.4 else 'files', expr=lambda tl, d: 'happy' if tl < 3.4 else 'joy'),
                Actor('kaalu', 'sit', at=(150, 1760), scale=0.7, eye=0.5, smile=0.3, look=(0.6, -0.3))])

# ---- left hand twist, then both
EP.shot('left', lines=['p3', 'p4', 'k2'], pre=0.4, post=0.8, set='store', music='tension',
        card='Money status: coming AND going',
        cam=move((560, 1150, 1.25), (560, 1120, 1.35), shake=lambda tl, d: 0.4 if 0.4 < tl < 1.0 else 0),
        fx=itch_lines([(460, 1230, 0.3, 99), (660, 1230, 4.0, 99)]),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0,
                      arms=lambda tl, d: SCRATCH_L if tl < 4.0 else 'up',
                      expr=lambda tl, d: 'shock' if tl < 4.0 else 'worried', sweat=1.0, look=(0, -0.2),
                      jump=lambda tl, d: 0.35 if 0.4 < tl < 0.8 else 0, shake=lambda tl, d: 1.0 if tl > 4.0 else 0),
                K_COUNTER(eye=0.55, smile=0.4, look=(-0.8, 0))])

# ---- Tara asks; the calendar says December
EP.shot('tara_asks', lines=['t1', 'p5'], pre=0.5, post=0.8, set='store', music='reveal',
        cam=move((420, 1150, 1.05), (360, 1200, 1.18)), sfx=[(0.2, 'pop')],
        fx=lambda ctx, tl, tg, d: calendar(ctx, 230, 420),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms='hips', expr=lambda tl, d: 'tense' if tl < 4.5 else 'proud',
                      look=(-0.8, 0.3), turn=-0.4),
                K_COUNTER(eye=0.8, smile=0.5, look=(-0.8, 0.2)),
                Actor('tara', 'stand', at=(250, 1960), scale=1.05, front=True, arms='book_point', book=True, expr='curious',
                      look=(-0.2, -0.7), turn=0.35, tilt=0.06)])

# ---- Kaalu's Lab
EP.shot('lab_skin', lines=['k3', 'k4', 'k5'], pre=1.0, post=1.2, board='skin', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_nickel', lines=['k6', 'k7'], pre=0.4, post=1.2, board='nickel', k=FILL, sfx=[(0.5, 'chalk'), (2.0, 'ting')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi and her palm chart
def palm_chart(ctx, tl, tg, d):
    x, y = 400, 1380
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.05)
    ctx.rectangle(-150, -170, 300, 240)
    fill_stroke(ctx, '#f3e2b8', 4, LINE)
    _palm(ctx, 0, -40, 0.55, 1.0, (0.55, 0.35, 0.2), 4)
    for j, (a0, a1) in enumerate(((-30, -60), (-10, -40), (10, -20))):
        ctx.move_to(-30, -40 + j * 22); ctx.curve_to(-5, -55 + j * 22, 15, -45 + j * 22, 35, -60 + j * 22)
        setc(ctx, (0.75, 0.2, 0.15)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


EP.shot('dadi', lines=['d1', 'd2'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (400, 1230, 1.3)),
        props_front=[('charpai', 400, 1500, 1.0)], fx=palm_chart,
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='grip', expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('lab_memory', lines=['k8', 'k9'], pre=0.5, post=1.2, board='memory', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: the results on TV, then Dadi's cream
EP.shot('results', lines=['k10', 'p6'], pre=0.5, post=0.8, set='store', card='That evening...', fade=True, music='tension',
        cam=move((560, 1150, 1.1), (600, 1180, 1.25)), sfx=[(3.0, 'boing')],
        fx=lambda ctx, tl, tg, d: tv(ctx, 820, 1325, tg, smooth((tl - 1.0) / 2.0)),
        actors=[Actor('pappu', 'stand', at=(500, 1700), scale=1.0, hold='files', arms=((0.12, 0.08), (0.9, -0.9)),
                      expr=lambda tl, d: 'tense' if tl < 3.0 else 'worried', look=(0.8, 0.0), turn=0.4,
                      squash=lambda tl, d: 0.25 if tl > 3.0 else 0)])
EP.shot('cream', lines=['d3', 'p7', 't2'], pre=0.4, post=1.0, set='courtyard', music='finale',
        cam=move((540, 1300, 1.05), (540, 1330, 1.15)), sfx=[(0.4, 'pop')],
        props_front=[('cream', lambda tl, d: 500 if tl < 2.0 else 660, 1280, 1.0)],
        actors=[Actor('dadi', 'stand', at=(400, 1880), scale=0.97, arms='give', expr='happy', look=(0.6, -0.1), turn=0.3),
                Actor('pappu', 'stand', at=(800, 1890), scale=1.0, look=(-0.6, 0.1), turn=-0.3,
                      arms=lambda tl, d: 'down' if tl < 2.0 else (((0.5, -1.55 + 0.15 * math.sin(tl * 6)), (0.6, -1.7)) if tl < 4.5 else 'cheer'),
                      expr=lambda tl, d: 'tense' if tl < 2.0 else ('curious' if tl < 3.4 else 'joy'),
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 4)) if tl > 4.5 else 0),
                Actor('tara', 'stand', at=(200, 1950), scale=0.95, front=True, arms='book', book=True, expr='joy', look=(0.7, -0.3), turn=0.3),
                Actor('kaalu', 'sit', at=(990, 1720), scale=0.7, eye=0.6, smile=0.4, look=(-0.4, -0.3))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
