"""Character sprites for Baba & Baby. Flat vector, thick outline (Whisker look).
Each character is a waist-up bust on a 440x620 canvas. Expressions = (eyes, brows, mouth)."""
INK = "#2b1f24"
SW = 5

EXPR = {
    "neutral":  ("open", "flat", "smile"),
    "happy":    ("happy", "raised", "open_smile"),
    "smile":    ("open", "flat", "smile"),
    "laugh":    ("happy", "raised", "laugh"),
    "surprised":("wide", "high", "o"),
    "shock":    ("wide", "high", "scream"),
    "wail":     ("closed_tight", "sad", "scream"),
    "sad":      ("open", "sad", "sad"),
    "think":    ("side", "one", "flat"),
    "confused": ("open", "worried", "wavy"),
    "smug":     ("half", "one", "smirk"),
    "grin":     ("open", "raised", "grin"),
    "soft":     ("half", "flat", "smile"),
    "scared":   ("wide", "worried", "wavy"),
    "sleepy":   ("closed", "flat", "smile"),
}

def _eyes(kind, lx, rx, y, big=1.0, look=0):
    out = []
    for x in (lx, rx):
        if kind in ("open", "side", "wide", "half"):
            rx_, ry_ = (17*big, 21*big)
            if kind == "wide": rx_, ry_ = 20*big, 25*big
            out.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx_+5}" ry="{ry_+5}" fill="#fff" stroke="{INK}" stroke-width="3"/>' if kind=="wide" else "")
            px = x + (8 if kind == "side" else look)
            pr = 0.62 if kind=="wide" else 1
            out.append(f'<ellipse cx="{px}" cy="{y}" rx="{rx_*pr}" ry="{ry_*pr}" fill="{INK}"/>')
            out.append(f'<circle cx="{px+5*big}" cy="{y-7*big}" r="{5.5*big}" fill="#fff"/>')
            out.append(f'<circle cx="{px-5*big}" cy="{y+7*big}" r="{2.5*big}" fill="#fff"/>')
            if kind == "half":
                out.append(f'<path d="M{x-24*big} {y-4} L{x+24*big} {y-4} L{x+24*big} {y-30} L{x-24*big} {y-30} Z" fill="var(--skin)"/>')
                out.append(f'<path d="M{x-21*big} {y-4} Q{x} {y-8} {x+21*big} {y-4}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        elif kind == "happy":
            out.append(f'<path d="M{x-17*big} {y+5} Q{x} {y-18*big} {x+17*big} {y+5}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
        elif kind == "closed":
            out.append(f'<path d="M{x-17*big} {y} Q{x} {y+12*big} {x+17*big} {y}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        elif kind == "closed_tight":
            out.append(f'<path d="M{x-18} {y-8} L{x+6 if x<220 else x-6} {y} L{x-18 if x<220 else x+18} {y+8}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' if x < 220 else
                       f'<path d="M{x+18} {y-8} L{x-6} {y} L{x+18} {y+8}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out)

def _brows(kind, lx, rx, y, col):
    w = 22
    d = {"flat": (0, 0), "raised": (-10, -10), "high": (-16, -16), "sad": (8, -8), "worried": (6, -10), "one": (0, -14), "angry": (-8, 8)}
    a, b = d.get(kind, (0, 0))
    l = f'<path d="M{lx-w} {y+(a if kind not in ("sad","worried") else -a)} Q{lx} {y+min(a,b)-6} {lx+w} {y+(b if kind not in ("sad","worried") else -b)}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
    if kind in ("sad", "worried"):
        l = f'<path d="M{lx-w} {y+6} Q{lx} {y} {lx+w} {y-10}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
        r = f'<path d="M{rx-w} {y-10} Q{rx} {y} {rx+w} {y+6}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
    elif kind == "one":
        r = f'<path d="M{rx-w} {y-12} Q{rx} {y-22} {rx+w} {y-10}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
        l = f'<path d="M{lx-w} {y} Q{lx} {y-6} {lx+w} {y}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
    else:
        r = f'<path d="M{rx-w} {y+b} Q{rx} {y+min(a,b)-6} {rx+w} {y+a}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
    return l + r

def _mouth(kind, cx, cy, s=1.0):
    k = kind
    if k == "smile":
        return f'<path d="M{cx-26*s} {cy} Q{cx} {cy+20*s} {cx+26*s} {cy}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if k == "smirk":
        return f'<path d="M{cx-20*s} {cy+4} Q{cx+5} {cy+14*s} {cx+28*s} {cy-6}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if k in ("open_smile", "grin", "laugh"):
        h = {"open_smile": 30, "grin": 22, "laugh": 42}[k] * s
        w = 32 * s
        teeth = f'<path d="M{cx-w+6} {cy+2} Q{cx} {cy+9} {cx+w-6} {cy+2} L{cx+w-8} {cy} Z" fill="#fff"/>' if k == "grin" else ""
        return (f'<path d="M{cx-w} {cy} Q{cx} {cy+h*1.6} {cx+w} {cy} Z" fill="#6b1f2a" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
                f'<path d="M{cx-w*0.5} {cy+h*0.62} Q{cx} {cy+h*0.4} {cx+w*0.5} {cy+h*0.62} Q{cx} {cy+h*0.85} {cx-w*0.5} {cy+h*0.62}" fill="#e4707a"/>' + teeth)
    if k == "o":
        return f'<ellipse cx="{cx}" cy="{cy+6}" rx="{11*s}" ry="{15*s}" fill="#6b1f2a" stroke="{INK}" stroke-width="4.5"/>'
    if k == "scream":
        return (f'<ellipse cx="{cx}" cy="{cy+12}" rx="{26*s}" ry="{32*s}" fill="#6b1f2a" stroke="{INK}" stroke-width="5"/>'
                f'<ellipse cx="{cx}" cy="{cy+30*s}" rx="{14*s}" ry="{8*s}" fill="#e4707a"/>')
    if k == "talk":
        return (f'<ellipse cx="{cx}" cy="{cy+6}" rx="{19*s}" ry="{14*s}" fill="#6b1f2a" stroke="{INK}" stroke-width="4.5"/>'
                f'<ellipse cx="{cx}" cy="{cy+13*s}" rx="{10*s}" ry="{5*s}" fill="#e4707a"/>')
    if k == "flat":
        return f'<path d="M{cx-18*s} {cy+6} L{cx+18*s} {cy+6}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if k == "sad":
        return f'<path d="M{cx-22*s} {cy+14} Q{cx} {cy-4} {cx+22*s} {cy+14}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if k == "wavy":
        return f'<path d="M{cx-24*s} {cy+8} q8 -8 16 0 t16 0 t16 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    return ""

def _svg(body, w=440, h=620, skin="#c68b5e"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="--skin:{skin}">{body}</svg>'.replace("var(--skin)", skin)

# ---------------- BABY ----------------
def baby(expr="neutral", talk=False, blink=False, prop=None):
    eyes, brows, mouth = EXPR[expr]
    P = set((prop or "").split("+"))   # several props: "santa+bowl"
    if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
    if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else ("smile" if mouth != "scream" else "o")
    skin, hair, hood = "#c98d60", "#2a1b1e", "#9d8de4"
    p = []
    # hood + body
    p.append(f'<path d="M62 620 C60 488 120 432 220 430 C320 432 380 488 378 620 Z" fill="{hood}" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<path d="M140 440 C150 480 290 480 300 440" fill="#8676d4" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<path d="M196 470 L190 540 M244 470 L250 540" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
    p.append(f'<circle cx="190" cy="546" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="250" cy="546" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    p.append(f'<path d="M300 520 l9 18 20 3 -14 14 3 20 -18 -9 -18 9 3 -20 -14 -14 20 -3 Z" fill="#ffd34d" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    # neck
    p.append(f'<path d="M196 360 L196 440 Q220 452 244 440 L244 360 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    # pigtails
    for cx, tie in ((84, 138), (356, 302)):
        p.append(f'<ellipse cx="{cx}" cy="215" rx="52" ry="66" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        p.append(f'<path d="M{cx-20} 180 Q{cx} 200 {cx-10} 250" stroke="#4a3236" stroke-width="5" fill="none" stroke-linecap="round"/>')
        p.append(f'<rect x="{tie-14}" y="168" width="28" height="36" rx="10" fill="#e8465a" stroke="{INK}" stroke-width="4"/>')
    # head back hair
    p.append(f'<ellipse cx="220" cy="232" rx="128" ry="128" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
    # ears
    p.append(f'<ellipse cx="100" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="340" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    # face
    p.append(f'<path d="M104 230 C104 330 160 372 220 372 C280 372 336 330 336 230 C336 190 300 160 220 160 C140 160 104 190 104 230 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
    # bangs
    p.append(f'<path d="M98 236 C92 130 160 100 220 100 C286 100 350 130 342 236 C330 206 316 186 296 176 C290 196 262 206 238 196 C230 188 226 176 222 168 C208 192 170 204 140 196 C128 208 110 222 98 236 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    p.append(f'<path d="M150 130 Q200 110 250 120" stroke="#4a3236" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # blush
    p.append('<ellipse cx="148" cy="308" rx="22" ry="12" fill="#f07a8a" opacity=".45"/><ellipse cx="292" cy="308" rx="22" ry="12" fill="#f07a8a" opacity=".45"/>')
    p.append(_brows(brows, 170, 270, 222, hair))
    p.append(_eyes(eyes, 170, 270, 262))
    p.append(f'<path d="M214 292 Q220 300 228 292" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    p.append(_mouth(mouth, 220, 322, 0.9))
    if "tablet" in P:
        p.append(f'<g transform="rotate(-8 220 540)"><rect x="120" y="470" width="200" height="140" rx="16" fill="#30343f" stroke="{INK}" stroke-width="{SW}"/>'
                 f'<rect x="134" y="484" width="172" height="112" rx="8" fill="#7fd1ff"/>'
                 f'<rect x="240" y="492" width="50" height="22" rx="4" fill="#fff" stroke="#c0182c" stroke-width="3"/><rect x="243" y="495" width="6" height="16" fill="#e8243a"/>'
                 f'<text x="196" y="560" font-family="Baloo 2" font-weight="800" font-size="34" fill="#e8243a" text-anchor="middle">4%</text></g>'
                 f'<ellipse cx="118" cy="560" rx="26" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="322" cy="545" rx="26" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    if "glass" in P:
        p.append(_glass(300, 500, skin))
    if "spoon" in P: p.append(_spoon(skin))
    if "garland" in P: p.append(_garland(skin))
    if "tiffin" in P: p.append(_tiffin(skin))
    if "notebook" in P: p.append(_notebook(skin))
    if "letter" in P: p.append(_letter(skin))
    if "bundle" in P: p.append(_bundle(skin))
    for ph in [x for x in P if x.startswith("phone")]:
        p.append(_phone(ph.split("_", 1)[1] if "_" in ph else "spin", skin))
    p.append(_hats(P, skin))
    return _svg("".join(p), skin=skin)

def _glass(x, y, skin):
    return (f'<path d="M{x} {y} L{x+56} {y} L{x+48} {y+86} L{x+8} {y+86} Z" fill="#cfd6dd" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x+6} {y+12} L{x+50} {y+12}" stroke="#a5722f" stroke-width="10"/>'
            f'<path d="M{x+14} {y+20} L{x+18} {y+76}" stroke="#fff" stroke-width="5" opacity=".8" stroke-linecap="round"/>'
            f'<path d="M{x+18} {y-12} q-8 -14 0 -26 M{x+36} {y-12} q-8 -14 0 -26" stroke="#fff" stroke-width="4" fill="none" opacity=".7" stroke-linecap="round"/>'
            f'<ellipse cx="{x-4}" cy="{y+50}" rx="22" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')


def _phone(screen, skin):
    """Phone held in both hands. screen: spin | cabbage | settings"""
    scr = {
        "spin": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#3b1d6e"/><text x="220" y="505" font-family="Baloo 2" font-weight="800" font-size="20" fill="#ffd34d" text-anchor="middle">MEGA CRATE</text>'
                '<rect x="168" y="514" width="104" height="14" rx="7" fill="#2a1450" stroke="#ffd34d" stroke-width="2"/><rect x="170" y="516" width="92" height="10" rx="5" fill="#ff4f8b"/>'
                '<rect x="172" y="538" width="96" height="30" rx="10" fill="#ff4f8b" stroke="#fff" stroke-width="3"/><text x="220" y="560" font-family="Baloo 2" font-weight="800" font-size="18" fill="#fff" text-anchor="middle">SPIN!</text>',
        "cabbage": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#2a3b5c"/><ellipse cx="220" cy="526" rx="44" ry="28" fill="#9ed36a" stroke="#4d7a2a" stroke-width="4"/>'
                   '<path d="M186 522 Q220 500 254 522 M200 512 Q220 534 240 512" stroke="#4d7a2a" stroke-width="3" fill="none"/><text x="220" y="572" font-family="Baloo 2" font-weight="800" font-size="16" fill="#fff" text-anchor="middle">CABBAGE HAT</text>',
        "chat": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#ece5dd"/><rect x="148" y="470" width="144" height="18" fill="#2e7d6b"/>'
                '<text x="220" y="484" font-family="Baloo 2" font-weight="800" font-size="12" fill="#fff" text-anchor="middle">Class 5B Squad</text>'
                '<rect x="156" y="496" width="90" height="20" rx="6" fill="#fff"/><text x="162" y="510" font-size="11" fill="#333">fake!! fake!!</text>'
                '<rect x="190" y="524" width="94" height="24" rx="6" fill="#d9fdd3"/><text x="196" y="540" font-size="10" fill="#333">RV 1.164.46</text>'
                '<rect x="156" y="554" width="80" height="18" rx="6" fill="#fff"/><text x="162" y="567" font-size="10" fill="#333">you ATE!!</text>',
        "map": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#e8e2c8"/><path d="M160 500 Q190 520 215 515 T285 560" stroke="#3a8fd0" stroke-width="5" fill="none"/>'
               '<path d="M165 478 L178 540 M188 476 L196 530" stroke="#3a8fd0" stroke-width="3" fill="none"/><path d="M200 484 L214 545" stroke="#e8243a" stroke-width="3" stroke-dasharray="5 4" fill="none"/>'
               '<circle cx="262" cy="548" r="6" fill="#e8243a"/><text x="250" y="492" font-family="Baloo 2" font-weight="800" font-size="13" fill="#333" text-anchor="middle">10 RIVERS</text>',
        "rec": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#40304a"/><circle cx="166" cy="488" r="7" fill="#e8243a"/><text x="200" y="494" font-family="Baloo 2" font-weight="800" font-size="14" fill="#fff" text-anchor="middle">REC</text>'
               '<path d="M200 512 l0 50 40 -25 Z" fill="#fff" opacity=".8"/>',
        "web": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#fbf6e6"/><rect x="148" y="470" width="144" height="16" fill="#a8322e"/><text x="220" y="483" font-family="Baloo 2" font-weight="800" font-size="11" fill="#fff" text-anchor="middle">RIG VEDA  1.1.1</text>'
               '<text x="184" y="508" font-family="Tiro Devanagari Sanskrit" font-size="13" fill="#333" text-anchor="middle">अग्निमीळे</text><text x="256" y="508" font-family="Baloo 2" font-size="11" fill="#333" text-anchor="middle">I praise Agni</text>'
               + "".join(f'<path d="M156 {522+i*12} L210 {522+i*12} M230 {522+i*12} L284 {522+i*12}" stroke="#999" stroke-width="4"/>' for i in range(4)),
        "pin": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#fff6d8"/><text x="220" y="500" font-family="Baloo 2" font-weight="800" font-size="14" fill="#a8322e" text-anchor="middle">PIN CODE</text>'
               '<text x="220" y="540" font-family="Baloo 2" font-weight="800" font-size="30" fill="#2b1f24" text-anchor="middle">731235</text><text x="220" y="565" font-family="Baloo 2" font-size="12" fill="#555" text-anchor="middle">Shantiniketan</text>',
        "settings": '<rect x="148" y="470" width="144" height="108" rx="6" fill="#f4f6f8"/><text x="200" y="505" font-family="Baloo 2" font-weight="800" font-size="15" fill="#333" text-anchor="middle">In-app buys</text>'
                    '<rect x="238" y="490" width="42" height="22" rx="11" fill="#c4c9ce"/><circle cx="250" cy="501" r="9" fill="#fff" stroke="#999" stroke-width="2"/>'
                    '<text x="220" y="555" font-family="Baloo 2" font-weight="800" font-size="20" fill="#2e7d32" text-anchor="middle">OFF</text>',
    }[screen]
    return (f'<g transform="rotate(-6 220 525)"><rect x="136" y="456" width="168" height="136" rx="18" fill="#1f2229" stroke="{INK}" stroke-width="{SW}"/>{scr}</g>'
            f'<ellipse cx="134" cy="560" rx="26" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="306" cy="548" rx="26" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _bag(x, y, skin):
    """Jute grocery bag with vegetables (gourd, greens)."""
    return (f'<path d="M{x+20} {y-10} Q{x+60} {y-70} {x+100} {y-10}" stroke="#8a6a3a" stroke-width="8" fill="none"/>'
            f'<path d="M{x+34} {y-20} C{x+30} {y-70} {x+48} {y-90} {x+56} {y-40}" fill="#6fae4a" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x+64} {y-10} C{x+70} {y-80} {x+92} {y-84} {x+86} {y-10}" fill="#9ccf5a" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x} {y} L{x+120} {y} L{x+110} {y+110} L{x+10} {y+110} Z" fill="#d6b27a" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x+10} {y+30} L{x+112} {y+30} M{x+12} {y+60} L{x+110} {y+60}" stroke="#b8925a" stroke-width="3"/>'
            f'<ellipse cx="{x+60}" cy="{y-6}" rx="26" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _spoon(skin):
    return (f'<path d="M318 330 L300 520" stroke="#a8743f" stroke-width="14" stroke-linecap="round"/><ellipse cx="322" cy="312" rx="26" ry="38" fill="#c48a4f" stroke="{INK}" stroke-width="4"/>'
            f'<ellipse cx="300" cy="530" rx="26" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _tiffin(skin):
    """Open steel tiffin box with fish fry."""
    return (f'<rect x="130" y="490" width="180" height="90" rx="14" fill="#c9d0d8" stroke="{INK}" stroke-width="{SW}"/><ellipse cx="220" cy="492" rx="90" ry="20" fill="#e6ebef" stroke="{INK}" stroke-width="4"/>'
            f'<ellipse cx="190" cy="488" rx="34" ry="14" fill="#d98a3a" stroke="#8a4a1a" stroke-width="3"/><ellipse cx="248" cy="486" rx="30" ry="13" fill="#e09a44" stroke="#8a4a1a" stroke-width="3"/>'
            f'<path d="M170 484 l6 4 M186 482 l6 4 M202 484 l6 4 M236 482 l6 4 M252 482 l6 4" stroke="#8a4a1a" stroke-width="3"/>'
            f'<ellipse cx="126" cy="548" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="314" cy="548" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _onion(skin):
    """Onion and knife, with onion tears on the face."""
    return (f'<path d="M150 300 q-6 24 -2 40 M290 300 q6 24 2 40" stroke="#7fc8ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<circle cx="150" cy="346" r="6" fill="#7fc8ff"/><circle cx="292" cy="346" r="6" fill="#7fc8ff"/>'
            f'<ellipse cx="300" cy="520" rx="44" ry="40" fill="#c77bb0" stroke="{INK}" stroke-width="4"/><path d="M300 482 q-4 -16 4 -26" stroke="#7a9a3a" stroke-width="5" fill="none"/>'
            f'<path d="M285 500 Q300 520 286 548 M314 498 Q300 522 316 550" stroke="#9a4f87" stroke-width="3" fill="none"/>'
            f'<path d="M110 470 L190 540" stroke="#c9d0d8" stroke-width="16" stroke-linecap="round"/><path d="M80 446 L112 474" stroke="#5a3b2a" stroke-width="16" stroke-linecap="round"/>'
            f'<ellipse cx="96" cy="462" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="270" cy="548" rx="22" ry="18" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _newspaper(skin):
    return (f'<g transform="rotate(-4 220 530)"><rect x="90" y="450" width="260" height="170" fill="#f4f1e8" stroke="{INK}" stroke-width="{SW}"/>'
            f'<text x="220" y="488" font-family="Baloo 2" font-weight="800" font-size="24" fill="#333" text-anchor="middle">THE KOLKATA DAILY</text>'
            f'<path d="M110 504 L330 504" stroke="#333" stroke-width="3"/><rect x="110" y="516" width="90" height="60" fill="#c9c2b7"/>'
            + "".join(f'<path d="M214 {522+i*14} L330 {522+i*14}" stroke="#999" stroke-width="5"/>' for i in range(5)) +
            f'</g><ellipse cx="92" cy="540" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="348" cy="530" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _book(skin):
    return (f'<path d="M120 500 L220 520 L320 500 L320 600 L220 620 L120 600 Z" fill="#4aa3df" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M220 520 L220 620" stroke="{INK}" stroke-width="4"/><path d="M140 530 L200 540 M140 550 L200 560 M240 540 L300 530 M240 560 L300 550" stroke="#dff1ff" stroke-width="4"/>'
            f'<ellipse cx="118" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="322" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

# ---------------- ROHAN (Baby's classmate) ----------------
def rohan(expr="neutral", talk=False, blink=False, prop=None):
    eyes, brows, mouth = EXPR[expr]
    P = set((prop or "").split("+"))   # several props: "santa+bowl"
    if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
    if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else ("smile" if mouth != "scream" else "o")
    skin, hair = "#a8714a", "#1b1214"
    p = []
    p.append(f'<path d="M66 620 C64 492 124 436 220 434 C316 436 376 492 374 620 Z" fill="#f7f7f2" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<path d="M180 440 L220 480 L260 440" fill="none" stroke="{INK}" stroke-width="4"/><path d="M210 478 L230 478 L240 600 L220 620 L200 600 Z" fill="#23376b" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M206 520 L236 500 M204 560 L238 540" stroke="#d8524b" stroke-width="5"/>')
    p.append(f'<path d="M198 360 L198 440 Q220 452 242 440 L242 360 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<ellipse cx="102" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="338" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<path d="M106 232 C106 332 160 372 220 372 C280 372 334 332 334 232 C334 186 296 158 220 158 C144 158 106 186 106 232 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
    # short spiky hair
    p.append(f'<path d="M100 236 C96 150 140 108 220 106 C300 108 344 150 340 236 C328 200 312 186 300 180 L290 150 L270 176 L252 140 L236 172 L214 136 L198 172 L176 142 L164 180 C136 190 112 206 100 236 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    p.append(_brows(brows, 172, 268, 220, hair))
    p.append(_eyes(eyes, 172, 268, 260))
    p.append(f'<path d="M214 290 Q220 298 228 290" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    p.append(_mouth(mouth, 220, 322, 0.9))
    if "book" in P: p.append(_book(skin))
    p.append(_hats(P, skin))
    return _svg("".join(p), skin=skin)

# ---------------- BABA ----------------
def baba(expr="neutral", talk=False, blink=False, prop=None):
    eyes, brows, mouth = EXPR[expr]
    P = set((prop or "").split("+"))   # several props: "santa+bowl"
    if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
    if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else ("smile" if mouth != "scream" else "o")
    skin, hair, kurta = "#b97c54", "#1f1719", "#d99a35"
    p = []
    p.append(f'<path d="M40 620 C40 480 110 428 220 426 C330 428 400 480 400 620 Z" fill="{kurta}" stroke="{INK}" stroke-width="{SW}"/>')
    # shawl over left shoulder
    p.append(f'<path d="M44 620 C46 520 80 462 150 440 C170 470 150 560 140 620 Z" fill="#8a2f3b" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<path d="M60 600 C70 530 96 486 140 462" stroke="#e7b84a" stroke-width="5" fill="none" stroke-dasharray="10 8"/>')
    p.append(f'<path d="M220 440 L220 560" stroke="{INK}" stroke-width="4"/><circle cx="232" cy="474" r="5" fill="#fff6d8" stroke="{INK}" stroke-width="2"/><circle cx="232" cy="506" r="5" fill="#fff6d8" stroke="{INK}" stroke-width="2"/><circle cx="232" cy="538" r="5" fill="#fff6d8" stroke="{INK}" stroke-width="2"/>')
    p.append(f'<path d="M190 364 L190 438 Q220 456 250 438 L250 364 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<path d="M172 430 L220 468 L268 430" fill="none" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<ellipse cx="104" cy="250" rx="20" ry="28" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="336" cy="250" rx="20" ry="28" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<path d="M108 220 C106 330 150 384 220 384 C290 384 334 330 332 220 C330 160 290 128 220 128 C150 128 110 160 108 220 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
    # hair: side part, grey temples
    p.append(f'<path d="M104 236 C96 140 150 96 222 96 C296 96 348 140 336 236 C330 196 322 176 300 164 C260 170 196 150 170 134 C150 160 120 190 104 236 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    p.append(f'<path d="M110 222 C110 206 114 196 120 188" stroke="#bdb6b0" stroke-width="7" fill="none"/><path d="M330 222 C330 206 326 196 320 188" stroke="#bdb6b0" stroke-width="7" fill="none"/>')
    p.append(_brows(brows, 172, 268, 214, hair))
    p.append(_eyes(eyes, 172, 268, 252, 0.85))
    # glasses
    p.append(f'<circle cx="172" cy="252" r="36" fill="#cfeaff" fill-opacity=".18" stroke="{INK}" stroke-width="5"/><circle cx="268" cy="252" r="36" fill="#cfeaff" fill-opacity=".18" stroke="{INK}" stroke-width="5"/><path d="M208 248 Q220 240 232 248" stroke="{INK}" stroke-width="5" fill="none"/>')
    p.append(f'<path d="M212 268 Q206 296 216 300 Q224 304 230 298" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    # mouth then moustache
    p.append(_mouth(mouth, 220, 336, 0.95))
    p.append(f'<path d="M170 322 C186 304 208 306 220 316 C232 306 254 304 270 322 C252 324 236 326 220 322 C204 326 188 324 170 322 Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>')
    if "torch" in P:
        p.append(f'<defs><linearGradient id="tl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff6b0" stop-opacity=".75"/><stop offset="1" stop-color="#fff6b0" stop-opacity="0"/></linearGradient></defs>'
                 f'<path d="M200 410 L120 150 L320 150 L240 410 Z" fill="url(#tl)"/>'
                 f'<rect x="196" y="410" width="48" height="110" rx="10" fill="#5a6270" stroke="{INK}" stroke-width="{SW}"/><rect x="190" y="400" width="60" height="22" rx="6" fill="#c9ced6" stroke="{INK}" stroke-width="4"/>'
                 f'<ellipse cx="220" cy="520" rx="34" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    if "glass" in P:
        p.append(_glass(90, 500, skin))
    if "bag" in P:
        p.append(_bag(290, 490, skin))
    if "onion" in P: p.append(_onion(skin))
    if "newspaper" in P: p.append(_newspaper(skin))
    if "laptop" in P: p.append(_laptop(skin))
    if "book" in P: p.append(_book(skin))
    if "redbook" in P: p.append(_redbook(skin))
    if "bundle" in P: p.append(_bundle(skin))
    for ph in [x for x in P if x.startswith("phone")]:
        p.append(_phone(ph.split("_", 1)[1] if "_" in ph else "web", skin))
    p.append(_hats(P, skin))
    return _svg("".join(p), skin=skin)

# ---------------- MA ----------------
def ma(expr="neutral", talk=False, blink=False, prop=None):
    eyes, brows, mouth = EXPR[expr]
    P = set((prop or "").split("+"))   # several props: "santa+bowl"
    if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
    if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else "smile"
    skin, hair = "#c4865a", "#22171a"
    p = []
    p.append(f'<path d="M56 620 C56 486 120 432 220 430 C320 432 384 486 384 620 Z" fill="#fbf4e6" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<path d="M300 440 C250 500 200 560 150 620 L210 620 C250 560 300 500 340 456 Z" fill="#c81e32" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<path d="M196 362 L196 436 Q220 450 244 436 L244 362 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<circle cx="220" cy="98" r="48" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<ellipse cx="104" cy="256" rx="18" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="336" cy="256" rx="18" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    p.append('<circle cx="104" cy="290" r="9" fill="#f2c14e" stroke="#2b1f24" stroke-width="2"/><circle cx="336" cy="290" r="9" fill="#f2c14e" stroke="#2b1f24" stroke-width="2"/>')
    p.append(f'<path d="M106 226 C106 330 158 376 220 376 C282 376 334 330 334 226 C334 170 292 140 220 140 C148 140 106 170 106 226 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<path d="M100 240 C96 150 150 116 220 116 C290 116 344 150 340 240 C326 196 290 166 226 162 L220 172 L214 162 C150 166 114 196 100 240 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
    p.append('<path d="M220 162 L220 176" stroke="#c81e32" stroke-width="6"/>')
    p.append(_brows(brows, 172, 268, 222, hair))
    p.append(_eyes(eyes, 172, 268, 262, 0.9))
    p.append('<circle cx="220" cy="214" r="9" fill="#d3172e"/>')
    p.append(f'<path d="M214 292 Q220 300 228 292" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    p.append('<ellipse cx="150" cy="308" rx="20" ry="10" fill="#f07a8a" opacity=".35"/><ellipse cx="290" cy="308" rx="20" ry="10" fill="#f07a8a" opacity=".35"/>')
    p.append(_mouth(mouth, 220, 326, 0.85))
    for ph in [x for x in P if x.startswith("phone")]:
        p.append(_phone(ph.split("_", 1)[1] if "_" in ph else "rec", skin))
    if "bundle" in P: p.append(_bundle(skin))
    if "tea" in P: p.append(_glass(300, 500, skin) if False else _tea(skin))
    if "lantern" in P:
        p.append(f'<circle cx="330" cy="520" r="90" fill="#ffd27a" opacity=".25"/><path d="M306 470 L354 470 L362 570 L298 570 Z" fill="#ffcf5c" stroke="{INK}" stroke-width="4"/><path d="M310 462 Q330 430 350 462" fill="none" stroke="{INK}" stroke-width="4"/><ellipse cx="330" cy="525" rx="10" ry="18" fill="#ff8a1f"/>')
    p.append(_hats(P, skin))
    return _svg("".join(p), skin=skin)

def _hats(P, skin):
    out = []
    if "santa" in P:
        out.append(f'<path d="M92 196 C110 90 250 40 330 120 C370 150 380 200 400 250 L370 260 C350 210 330 180 300 170 C260 150 160 160 120 200 Z" fill="#d8283a" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
                   f'<circle cx="392" cy="262" r="26" fill="#fff" stroke="{INK}" stroke-width="4"/>'
                   f'<path d="M80 200 C140 160 300 150 352 196 L350 232 C300 190 140 196 84 238 Z" fill="#fff" stroke="{INK}" stroke-width="4"/>')
    if "bowl" in P:   # leaf bowl of phuchka
        out.append(f'<path d="M140 520 C150 600 290 600 300 520 Z" fill="#6f9a3c" stroke="{INK}" stroke-width="4"/><path d="M150 524 L290 524" stroke="#4d7a2a" stroke-width="5"/>'
                   + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#e0b36a" stroke="#8a5a20" stroke-width="3"/><circle cx="{x-6}" cy="{y-6}" r="6" fill="#f3d8a0"/>' for (x, y) in ((180, 510), (222, 500), (262, 510)))
                   + f'<ellipse cx="136" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="304" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    return "".join(out)

# ---------------- RHEA (Baby's best friend) ----------------
def rhea(expr="neutral", talk=False, blink=False, prop=None):
    eyes, brows, mouth = EXPR[expr]
    P = set((prop or "").split("+"))
    if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
    if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else ("smile" if mouth != "scream" else "o")
    skin, hair = "#d9a37a", "#3a2420"
    p = []
    p.append(f'<path d="M62 620 C60 488 120 432 220 430 C320 432 380 488 378 620 Z" fill="#2e8b6e" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<path d="M150 440 C170 470 270 470 290 440" fill="none" stroke="#f4f1e8" stroke-width="10"/>'
             f'<path d="M260 520 l8 16 18 3 -13 12 3 18 -16 -8 -16 8 3 -18 -13 -12 18 -3 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="3"/>')
    p.append(f'<path d="M196 360 L196 440 Q220 452 244 440 L244 360 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    # long braid over right shoulder
    p.append(f'<path d="M300 250 C360 300 350 400 330 470 C320 510 330 540 320 560" stroke="{hair}" stroke-width="44" fill="none" stroke-linecap="round"/>'
             f'<path d="M330 300 l-20 20 M340 350 l-22 18 M338 400 l-22 18 M332 450 l-22 16" stroke="#5a3a30" stroke-width="5"/>'
             f'<rect x="304" y="548" width="34" height="20" rx="8" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>')
    p.append(f'<ellipse cx="220" cy="230" rx="126" ry="124" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<ellipse cx="100" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="340" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
    p.append(f'<path d="M104 230 C104 330 160 372 220 372 C280 372 336 330 336 230 C336 190 300 160 220 160 C140 160 104 190 104 230 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
    p.append(f'<path d="M100 240 C92 140 160 104 220 104 C290 104 350 140 340 240 C320 190 270 170 220 176 C200 200 150 214 100 240 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
    p.append('<ellipse cx="148" cy="308" rx="22" ry="12" fill="#f07a8a" opacity=".45"/><ellipse cx="292" cy="308" rx="22" ry="12" fill="#f07a8a" opacity=".45"/>')
    p.append(_brows(brows, 170, 270, 222, hair)); p.append(_eyes(eyes, 170, 270, 262))
    p.append(f'<path d="M214 292 Q220 300 228 292" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    p.append(_mouth(mouth, 220, 322, 0.9))
    p.append(_hats(P, skin))
    return _svg("".join(p), skin=skin)

def _laptop(skin):
    return (f'<path d="M110 470 L330 470 L320 580 L120 580 Z" fill="#9aa4ae" stroke="{INK}" stroke-width="{SW}"/><path d="M124 482 L316 482 L308 568 L132 568 Z" fill="#cfeaff"/>'
            f'<path d="M80 580 L360 580 L376 610 L64 610 Z" fill="#c9d0d8" stroke="{INK}" stroke-width="5"/>')

def _garland(skin):
    return ("".join(f'<circle cx="{120+i*25}" cy="{500+abs(i-4)*-8+40}" r="16" fill="{("#ff9f1c","#ffbf3c")[i%2]}" stroke="#b5651d" stroke-width="3"/>' for i in range(9))
            + f'<ellipse cx="110" cy="540" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="330" cy="540" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def make_kid(skin, hair, top, style, extra=""):
    """A generic child bust (friends and building kids). style: spiky | bob | curly | ponytail"""
    def kid(expr="neutral", talk=False, blink=False, prop=None):
        eyes, brows, mouth = EXPR[expr]
        P = set((prop or "").split("+"))
        if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
        if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else ("smile" if mouth != "scream" else "o")
        p = [f'<path d="M66 620 C64 492 124 436 220 434 C316 436 376 492 374 620 Z" fill="{top}" stroke="{INK}" stroke-width="{SW}"/>',
             f'<path d="M198 360 L198 440 Q220 452 242 440 L242 360 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>']
        if style == "ponytail":
            p.append(f'<path d="M300 170 C380 160 390 260 350 330" stroke="{hair}" stroke-width="46" fill="none" stroke-linecap="round"/>')
        if style == "curly":
            for (x, y) in ((110, 200), (150, 140), (220, 118), (290, 140), (330, 200), (100, 260), (340, 260)):
                p.append(f'<circle cx="{x}" cy="{y}" r="54" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        if style == "bob":
            p.append(f'<path d="M92 330 C70 200 120 112 220 110 C320 112 370 200 348 330 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        p.append(f'<ellipse cx="102" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="338" cy="262" rx="20" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
        p.append(f'<path d="M106 232 C106 332 160 372 220 372 C280 372 334 332 334 232 C334 186 296 158 220 158 C144 158 106 186 106 232 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
        if style == "spiky":
            p.append(f'<path d="M100 236 C96 150 140 108 220 106 C300 108 344 150 340 236 C328 200 312 186 300 180 L290 150 L270 176 L252 140 L236 172 L214 136 L198 172 L176 142 L164 180 C136 190 112 206 100 236 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
        elif style == "curly":
            p.append(f'<path d="M110 220 C130 160 180 150 220 168 C260 150 310 160 330 220 C300 196 260 196 220 206 C180 196 140 196 110 220 Z" fill="{hair}"/>')
        else:
            p.append(f'<path d="M100 240 C92 140 160 104 220 104 C290 104 350 140 340 240 C320 190 270 172 220 176 C170 172 120 190 100 240 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        p.append('<ellipse cx="148" cy="308" rx="20" ry="11" fill="#f07a8a" opacity=".35"/><ellipse cx="292" cy="308" rx="20" ry="11" fill="#f07a8a" opacity=".35"/>')
        p.append(_brows(brows, 172, 268, 220, hair)); p.append(_eyes(eyes, 172, 268, 260))
        p.append(f'<path d="M214 290 Q220 298 228 290" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        p.append(_mouth(mouth, 220, 322, 0.9))
        p.append(extra)
        if "garland" in P: p.append(_garland(skin))
        if "book" in P: p.append(_book(skin))
        p.append(_hats(P, skin))
        return _svg("".join(p), skin=skin)
    return kid

tublu = make_kid("#b57a50", "#1b1214", "#3d6fd1", "spiky",
                 f'<circle cx="172" cy="260" r="34" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="268" cy="260" r="34" fill="none" stroke="{INK}" stroke-width="5"/><path d="M206 258 L234 258" stroke="{INK}" stroke-width="5"/>'
                 '<circle cx="220" cy="540" r="40" fill="#f2c14e" stroke="#2b1f24" stroke-width="4"/><ellipse cx="220" cy="540" rx="62" ry="14" fill="none" stroke="#2b1f24" stroke-width="4"/>')
mishti = make_kid("#d9a37a", "#2a1b1e", "#e9d3b8", "bob",
                  '<path d="M300 150 l14 -14 10 18 -20 6 Z" fill="#e8465a" stroke="#2b1f24" stroke-width="3"/><path d="M150 470 Q220 520 290 470" stroke="#c9a27a" stroke-width="6" fill="none"/>')
bonny = make_kid("#8d5a3b", "#1b1214", "#ffd34d", "curly",
                 '<path d="M96 250 C96 120 344 120 344 250" stroke="#e8465a" stroke-width="14" fill="none"/><rect x="74" y="236" width="40" height="64" rx="16" fill="#e8465a" stroke="#2b1f24" stroke-width="4"/><rect x="326" y="236" width="40" height="64" rx="16" fill="#e8465a" stroke="#2b1f24" stroke-width="4"/>'
                 '<path d="M190 520 l20 -30 0 50 M210 490 l26 8" stroke="#2b1f24" stroke-width="6" fill="none"/>')

def _notebook(skin):
    """Baby's detective notebook, open, with a pen."""
    return (f'<g transform="rotate(-5 220 540)"><rect x="120" y="480" width="200" height="130" rx="6" fill="#fbf6e6" stroke="{INK}" stroke-width="{SW}"/><path d="M220 480 L220 610" stroke="{INK}" stroke-width="3"/>'
            + "".join(f'<path d="M134 {504+i*18} L208 {504+i*18} M232 {504+i*18} L306 {504+i*18}" stroke="#a8c8e8" stroke-width="3"/>' for i in range(5)) +
            '<text x="170" y="500" font-family="Kalam" font-weight="700" font-size="14" fill="#a8322e" text-anchor="middle">CASE FILE</text></g>'
            f'<path d="M300 470 L330 560" stroke="#2e5a8a" stroke-width="8" stroke-linecap="round"/>'
            f'<ellipse cx="118" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="326" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _letter(skin):
    """A New Year envelope with a stamp."""
    return (f'<g transform="rotate(-6 220 530)"><rect x="120" y="470" width="200" height="120" rx="6" fill="#fff6d8" stroke="{INK}" stroke-width="{SW}"/><path d="M120 470 L220 540 L320 470" fill="none" stroke="{INK}" stroke-width="4"/>'
            '<rect x="278" y="480" width="32" height="38" fill="#e8465a" stroke="#2b1f24" stroke-width="2"/><path d="M140 560 L250 560 M140 575 L220 575" stroke="#555" stroke-width="4"/></g>'
            f'<ellipse cx="118" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="322" cy="548" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _bundle(skin):
    """Grandpa's palm-leaf bundle in red cloth, held in both hands."""
    return (f'<rect x="110" y="500" width="220" height="70" rx="10" fill="#a8322e" stroke="{INK}" stroke-width="{SW}"/>'
            f'<rect x="120" y="486" width="200" height="22" rx="6" fill="#6a4426" stroke="{INK}" stroke-width="4"/><rect x="124" y="508" width="192" height="12" rx="4" fill="#d8b878" stroke="#8a6a3a" stroke-width="2"/>'
            f'<path d="M220 486 L220 570" stroke="#e8d8a8" stroke-width="5"/>'
            f'<ellipse cx="108" cy="548" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="332" cy="548" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _redbook(skin):
    """Grandpa's red Rig Veda volume."""
    return (f'<rect x="140" y="470" width="160" height="130" rx="8" fill="#a8322e" stroke="{INK}" stroke-width="{SW}"/><path d="M152 470 L152 600" stroke="#7a1f1c" stroke-width="8"/>'
            '<text x="226" y="525" font-family="Baloo 2" font-weight="800" font-size="20" fill="#f2c14e" text-anchor="middle">RIG VEDA</text><text x="226" y="560" font-family="Baloo 2" font-weight="800" font-size="26" fill="#f2c14e" text-anchor="middle">X</text>'
            f'<ellipse cx="136" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="304" cy="560" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _tea(skin):
    return (f'<path d="M286 500 L340 500 L334 560 L292 560 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="4"/><path d="M290 512 L336 512" stroke="#b5651d" stroke-width="8"/>'
            f'<path d="M300 490 q-6 -14 0 -26 M320 490 q-6 -14 0 -26" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/><ellipse cx="312" cy="566" rx="26" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def _magnifier(skin):
    return (f'<path d="M300 560 L250 500" stroke="#6a4426" stroke-width="16" stroke-linecap="round"/><circle cx="232" cy="478" r="42" fill="#cfeaff" fill-opacity=".45" stroke="#c9a227" stroke-width="10"/>'
            f'<ellipse cx="306" cy="566" rx="26" ry="22" fill="{skin}" stroke="{INK}" stroke-width="4"/>')

def make_adult(skin, hair, top, style):
    """Adult side characters. style: elder (grey bun, spectacles, cardigan) | clerk (moustache, spectacles, khaki shirt)"""
    def adult(expr="neutral", talk=False, blink=False, prop=None):
        eyes, brows, mouth = EXPR[expr]
        P = set((prop or "").split("+"))
        if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
        if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else ("smile" if mouth != "scream" else "o")
        p = [f'<path d="M48 620 C48 484 116 430 220 428 C324 430 392 484 392 620 Z" fill="{top}" stroke="{INK}" stroke-width="{SW}"/>']
        if style == "elder":
            p.append(f'<path d="M160 440 L220 620 L280 440" fill="#f4ead2" stroke="{INK}" stroke-width="4"/>'
                     f'<path d="M150 450 L200 620 M290 450 L240 620" stroke="{INK}" stroke-width="3"/><circle cx="196" cy="520" r="6" fill="#c9a227"/><circle cx="192" cy="570" r="6" fill="#c9a227"/>'
                     f'<path d="M180 450 Q220 500 260 450" stroke="#c9a227" stroke-width="3" fill="none"/>')
        else:
            p.append(f'<path d="M172 432 L220 480 L268 432" fill="#d8c8a0" stroke="{INK}" stroke-width="4"/><path d="M220 480 L220 620" stroke="{INK}" stroke-width="3"/>'
                     f'<rect x="270" y="500" width="60" height="50" rx="4" fill="none" stroke="{INK}" stroke-width="3"/><path d="M290 490 L290 520" stroke="#2e5a8a" stroke-width="6"/>')
        p.append(f'<path d="M194 362 L194 438 Q220 452 246 438 L246 362 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
        if style == "elder": p.append(f'<circle cx="220" cy="104" r="44" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        p.append(f'<ellipse cx="104" cy="254" rx="18" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="336" cy="254" rx="18" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
        p.append(f'<path d="M108 226 C108 330 158 378 220 378 C282 378 332 330 332 226 C332 168 292 134 220 134 C148 134 108 168 108 226 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
        if style == "elder":
            p.append(f'<path d="M100 240 C96 150 150 116 220 116 C290 116 344 150 340 240 C326 196 290 166 226 162 L220 172 L214 162 C150 166 114 196 100 240 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
            p.append('<path d="M150 330 q10 6 20 0 M270 330 q10 6 20 0" stroke="#8a5a3a" stroke-width="3" fill="none"/>')
        else:
            p.append(f'<path d="M104 228 C98 150 150 104 222 104 C294 104 346 150 336 228 C326 190 300 168 260 160 C220 170 170 166 140 176 C120 190 108 206 104 228 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        p.append(_brows(brows, 172, 268, 216, "#9a9a9a" if style == "elder" else hair))
        p.append(_eyes(eyes, 172, 268, 254, 0.8))
        sc = "#c0c0c8" if style == "elder" else INK
        p.append(f'<rect x="134" y="226" width="76" height="56" rx="16" fill="#cfeaff" fill-opacity=".18" stroke="{sc}" stroke-width="5"/><rect x="230" y="226" width="76" height="56" rx="16" fill="#cfeaff" fill-opacity=".18" stroke="{sc}" stroke-width="5"/><path d="M210 246 L230 246" stroke="{sc}" stroke-width="5"/>')
        if style == "elder": p.append('<path d="M134 270 Q100 330 140 420 M306 270 Q340 330 300 420" stroke="#c0c0c8" stroke-width="2" fill="none"/>')
        p.append(f'<path d="M214 290 Q220 300 228 290" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        p.append(_mouth(mouth, 220, 330, 0.85))
        if style == "clerk":
            p.append(f'<path d="M174 316 C190 300 210 302 220 312 C230 302 250 300 266 316 C250 318 236 320 220 316 C204 320 190 318 174 316 Z" fill="{hair}" stroke="{INK}" stroke-width="3"/>')
        if "magnifier" in P: p.append(_magnifier(skin))
        if "book" in P: p.append(_book(skin))
        if "letter" in P: p.append(_letter(skin))
        p.append(_hats(P, skin))
        return _svg("".join(p), skin=skin)
    return adult

mrssen = make_adult("#d4a07a", "#d8d4d0", "#3f6b4a", "elder")   # librarian at the Asiatic Society
clerk = make_adult("#a8724c", "#1f1719", "#c9b27a", "clerk")    # post office clerk

CHARS = {"mrssen": mrssen, "clerk": clerk, "baby": baby, "baba": baba, "ma": ma, "rohan": rohan, "rhea": rhea, "tublu": tublu, "mishti": mishti, "bonny": bonny}

# ================= Season 3 + 4 additions (2026-12-12) =================
# New generic props (any character, combine with "+"): cucumber, steelbowl, ladle, rope, box, cups, shoebox, toffee,
# poster, feeder, milk, mic, harmonium, ball, bat. New cast: bhulu (dog), twins (Ghosh twins), arjun, maitra, bumba,
# shuktara (music teacher), banerjee (class teacher), priest, dutta (Mr Dutta), haru (Haru-da the liftman).
def _hand(x, y, skin): return f'<ellipse cx="{x}" cy="{y}" rx="24" ry="20" fill="{skin}" stroke="{INK}" stroke-width="4"/>'

def _props_s3(P, skin):
    o = []
    if "cucumber" in P:
        o.append(f'<g transform="rotate(-20 290 520)"><ellipse cx="290" cy="520" rx="26" ry="72" fill="#4f8a3a" stroke="{INK}" stroke-width="4"/>'
                 + "".join(f'<circle cx="{280+(i%2)*18}" cy="{470+i*16}" r="3" fill="#cfe8a0"/>' for i in range(7)) +
                 f'<path d="M290 448 q6 -20 20 -24" stroke="#6a5a2a" stroke-width="5" fill="none"/></g>' + _hand(300, 566, skin))
    if "steelbowl" in P:
        o.append(f'<path d="M130 500 C140 590 300 590 310 500 Z" fill="#c9d0d8" stroke="{INK}" stroke-width="{SW}"/><ellipse cx="220" cy="500" rx="90" ry="16" fill="#e6ebef" stroke="{INK}" stroke-width="4"/>'
                 f'<ellipse cx="200" cy="494" rx="40" ry="12" fill="#4f8a3a" stroke="{INK}" stroke-width="3"/>' + _hand(126, 548, skin) + _hand(314, 548, skin))
    if "ladle" in P:
        o.append(f'<path d="M320 320 L300 520" stroke="#9aa4ae" stroke-width="10" stroke-linecap="round"/><ellipse cx="324" cy="306" rx="30" ry="22" fill="#c9d0d8" stroke="{INK}" stroke-width="4"/>' + _hand(300, 530, skin))
    if "rope" in P:
        o.append(f'<path d="M0 540 C120 520 320 560 440 530" stroke="#c9a46a" stroke-width="22" fill="none"/><path d="M0 540 C120 520 320 560 440 530" stroke="#8a6a3a" stroke-width="22" fill="none" stroke-dasharray="6 14"/>'
                 + _hand(150, 538, skin) + _hand(290, 546, skin))
    if "box" in P:
        o.append(f'<path d="M100 470 L340 470 L340 620 L100 620 Z" fill="#c9965a" stroke="{INK}" stroke-width="{SW}"/><path d="M100 470 L150 430 L390 430 L340 470 M340 470 L390 430 L390 580 L340 620" fill="#b07f48" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M140 520 L300 520" stroke="#8a6a3a" stroke-width="4" stroke-dasharray="10 8"/>')
    if "cups" in P:
        for i, x in enumerate((130, 190, 250, 310)):
            o.append(f'<path d="M{x-24} 500 L{x+24} 500 L{x+16} 560 L{x-16} 560 Z" fill="#d9a441" stroke="{INK}" stroke-width="4"/><ellipse cx="{x}" cy="500" rx="24" ry="7" fill="#f2c14e" stroke="{INK}" stroke-width="3"/>')
        o.append(_hand(100, 560, skin) + _hand(340, 560, skin))
    if "shoebox" in P:
        o.append(f'<rect x="120" y="480" width="200" height="100" rx="6" fill="#e8465a" stroke="{INK}" stroke-width="{SW}"/><rect x="112" y="470" width="216" height="26" rx="6" fill="#c0182c" stroke="{INK}" stroke-width="4"/>'
                 + "".join(f'<rect x="{140+i*36}" y="448" width="30" height="24" rx="5" fill="{c}" stroke="{INK}" stroke-width="3" transform="rotate({(-1)**i*12} {155+i*36} 460)"/>' for i, c in enumerate(("#6a3a1a", "#f2c14e", "#7a4a2a", "#e8a0c0", "#5a3a1a"))) + _hand(116, 548, skin) + _hand(324, 548, skin))
    if "toffee" in P:
        o.append(f'<path d="M270 470 l-20 -14 0 28 Z M330 470 l20 -14 0 28 Z" fill="#e8465a" stroke="{INK}" stroke-width="3"/><ellipse cx="300" cy="470" rx="30" ry="18" fill="#e8465a" stroke="{INK}" stroke-width="4"/>' + _hand(300, 500, skin))
    if "poster" in P:
        o.append(f'<rect x="96" y="440" width="248" height="180" rx="6" fill="#fbf6e6" stroke="{INK}" stroke-width="{SW}"/>'
                 + "".join(f'<circle cx="{140+i*40}" cy="500" r="17" fill="{c}" stroke="{INK}" stroke-width="3"/>' for i, c in enumerate(("#e8a0c0", "#9fd0ff", "#ffd34d", "#a0e0a0", "#e0b0ff")))
                 + f'<text x="220" y="570" font-family="Baloo 2" font-weight="800" font-size="20" fill="#a8322e" text-anchor="middle">RISHIKAS</text>' + _hand(96, 600, skin) + _hand(344, 600, skin))
    if "feeder" in P:
        o.append(f'<path d="M160 470 L220 430 L280 470 Z" fill="#a8322e" stroke="{INK}" stroke-width="4"/><rect x="170" y="470" width="100" height="90" fill="#c9965a" stroke="{INK}" stroke-width="4"/><circle cx="220" cy="508" r="18" fill="#3a2a1a"/>'
                 f'<path d="M190 540 L250 540" stroke="#f2c14e" stroke-width="7"/>' + _hand(150, 560, skin) + _hand(290, 560, skin))
    if "milk" in P:
        o.append(f'<path d="M280 480 L340 480 L344 560 L276 560 Z" fill="#eaf4ff" stroke="{INK}" stroke-width="4"/><path d="M280 500 L340 500" stroke="#2e5a8a" stroke-width="10"/>' + _hand(310, 570, skin))
    if "mic" in P:
        o.append(f'<path d="M300 460 L280 560" stroke="#2b2b30" stroke-width="12" stroke-linecap="round"/><ellipse cx="302" cy="440" rx="22" ry="28" fill="#5a5a60" stroke="{INK}" stroke-width="4"/>' + _hand(282, 560, skin))
    if "harmonium" in P:
        o.append(f'<rect x="90" y="500" width="260" height="110" rx="8" fill="#7a4b2e" stroke="{INK}" stroke-width="{SW}"/><rect x="104" y="510" width="232" height="30" fill="#fbf6e6" stroke="{INK}" stroke-width="3"/>'
                 + "".join(f'<rect x="{110+i*16}" y="510" width="8" height="18" fill="#2b1f24"/>' for i in range(14) if i % 7 not in (2, 6)) + _hand(150, 520, skin) + _hand(290, 520, skin))
    if "ball" in P:
        o.append(f'<circle cx="300" cy="500" r="28" fill="#c0182c" stroke="{INK}" stroke-width="4"/><path d="M276 492 Q300 506 324 492" stroke="#fff" stroke-width="3" fill="none"/>' + _hand(300, 534, skin))
    if "bat" in P:
        o.append(f'<path d="M300 300 L320 330 L270 560 L236 552 Z" fill="#e0c080" stroke="{INK}" stroke-width="4"/>' + _hand(296, 330, skin))
    return "".join(o)

_hats_s2 = _hats
def _hats(P, skin): return _hats_s2(P, skin) + _props_s3(P, skin)

def bhulu(expr="neutral", talk=False, blink=False, prop=None):
    """Bhulu, the building's brown stray: sitting, one ear up and one ear down."""
    fur, dark = "#b07a44", "#7a4f2a"
    happy = expr in ("happy", "laugh", "grin", "smile")
    p = [f'<path d="M110 620 C100 480 150 400 220 396 C300 400 340 480 330 620 Z" fill="{fur}" stroke="{INK}" stroke-width="{SW}"/>',
         f'<path d="M170 470 C190 520 250 520 270 470 C260 560 180 560 170 470 Z" fill="#e8c9a0"/>',
         f'<path d="M150 620 L150 560 M290 620 L290 560" stroke="{INK}" stroke-width="4"/>',
         f'<path d="M300 560 C360 540 380 500 400 470" stroke="{fur}" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M300 560 C360 540 380 500 400 470" stroke="{INK}" stroke-width="4" fill="none" stroke-dasharray="0" opacity=".25"/>',
         f'<path d="M120 300 C120 210 170 170 220 170 C270 170 320 210 320 300 C320 360 280 410 220 410 C160 410 120 360 120 300 Z" fill="{fur}" stroke="{INK}" stroke-width="{SW}"/>',
         f'<path d="M140 210 L150 110 L200 180 Z" fill="{dark}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>',   # ear up
         f'<path d="M280 190 C320 170 360 210 350 290 C330 270 310 240 290 230 Z" fill="{dark}" stroke="{INK}" stroke-width="4"/>',   # ear down
         f'<ellipse cx="220" cy="350" rx="64" ry="46" fill="#e8c9a0" stroke="{INK}" stroke-width="4"/><ellipse cx="220" cy="326" rx="20" ry="14" fill="{INK}"/>']
    ey = 280
    if blink or expr == "sleepy": p.append(f'<path d="M168 {ey} q14 8 28 0 M244 {ey} q14 8 28 0" stroke="{INK}" stroke-width="5" fill="none"/>')
    else: p.append(f'<circle cx="182" cy="{ey}" r="11" fill="{INK}"/><circle cx="258" cy="{ey}" r="11" fill="{INK}"/><circle cx="186" cy="{ey-4}" r="4" fill="#fff"/><circle cx="262" cy="{ey-4}" r="4" fill="#fff"/>')
    if happy or talk: p.append(f'<path d="M196 362 Q220 380 244 362" stroke="{INK}" stroke-width="4" fill="none"/><path d="M208 372 Q220 410 232 372 Z" fill="#e8465a" stroke="{INK}" stroke-width="3"/>')
    else: p.append(f'<path d="M200 364 Q220 374 240 364" stroke="{INK}" stroke-width="4" fill="none"/>')
    p.append('<path d="M150 420 Q220 450 290 420" stroke="#e8465a" stroke-width="12" fill="none"/>')   # red collar the building gave him
    return _svg("".join(p), skin=fur)

def _inner(svg): return svg[svg.index(">") + 1: svg.rindex("</svg>")]

_twin_a = make_kid("#c98d60", "#1b1214", "#7ac47a", "spiky")
_twin_b = make_kid("#c98d60", "#1b1214", "#f29a4a", "bob")
def twins(expr="neutral", talk=False, blink=False, prop=None):
    """The Ghosh twins (6), side by side, smaller than the other kids."""
    a = _inner(_twin_a(expr, talk, blink, prop)); b = _inner(_twin_b(expr, False, blink, None))
    return _svg(f'<g transform="translate(-10 150) scale(.75)">{a}</g><g transform="translate(150 150) scale(.75)">{b}</g>')

arjun = make_kid("#c08a60", "#1b1214", "#2b2b3a", "spiky", '<path d="M140 470 L300 470" stroke="#e8465a" stroke-width="6"/>')   # Class 9, black tee
maitra = make_kid("#a8724c", "#1b1214", "#2e7d6b", "spiky")                                                             # Class 8, green jersey
_bumba = make_kid("#c98d60", "#b07a52", "#f2c14e", "bob")
def bumba(expr="neutral", talk=False, blink=False, prop=None):
    """Baby's cousin Bumba (12) on his thread-ceremony day: shaved head, yellow cloth, sacred thread."""
    s = _bumba(expr, talk, blink, prop)
    return s.replace("</svg>", '<path d="M140 450 L300 600" stroke="#fff6d8" stroke-width="6"/></svg>')

def make_adult2(skin, hair, top, hairstyle="short", glasses=False, moustache=False, tilak=False, sari=None):
    """More adults: hairstyle short | bun | bald | grey. sari = border colour (drapes over the shoulder)."""
    def adult(expr="neutral", talk=False, blink=False, prop=None):
        eyes, brows, mouth = EXPR[expr]
        P = set((prop or "").split("+"))
        if blink and eyes in ("open", "side", "wide", "half"): eyes = "closed"
        if talk: mouth = "talk" if mouth not in ("open_smile", "laugh", "scream") else ("smile" if mouth != "scream" else "o")
        p = [f'<path d="M48 620 C48 484 116 430 220 428 C324 430 392 484 392 620 Z" fill="{top}" stroke="{INK}" stroke-width="{SW}"/>']
        if sari: p.append(f'<path d="M300 440 C250 500 200 560 150 620 L210 620 C260 560 300 500 340 452 Z" fill="{sari}" stroke="{INK}" stroke-width="4"/>')
        if hairstyle == "bald": p.append(f'<path d="M120 460 L330 620" stroke="#fff6d8" stroke-width="6"/>')   # sacred thread
        p.append(f'<path d="M194 362 L194 438 Q220 452 246 438 L246 362 Z" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
        if hairstyle == "bun": p.append(f'<circle cx="220" cy="110" r="46" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        p.append(f'<ellipse cx="104" cy="254" rx="18" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/><ellipse cx="336" cy="254" rx="18" ry="26" fill="{skin}" stroke="{INK}" stroke-width="4"/>')
        p.append(f'<path d="M108 226 C108 330 158 378 220 378 C282 378 332 330 332 226 C332 168 292 134 220 134 C148 134 108 168 108 226 Z" fill="{skin}" stroke="{INK}" stroke-width="{SW}"/>')
        if hairstyle in ("bun", "grey"):
            p.append(f'<path d="M100 240 C96 150 150 116 220 116 C290 116 344 150 340 240 C326 196 290 166 226 162 L220 172 L214 162 C150 166 114 196 100 240 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        elif hairstyle == "short":
            p.append(f'<path d="M104 228 C98 150 150 104 222 104 C294 104 346 150 336 228 C326 190 300 168 260 160 C220 170 170 166 140 176 C120 190 108 206 104 228 Z" fill="{hair}" stroke="{INK}" stroke-width="{SW}"/>')
        else:   # bald with a small tuft at the back
            p.append(f'<path d="M210 136 q10 -30 26 -26 q-6 14 -14 28" fill="{hair}" stroke="{INK}" stroke-width="3"/>')
        bc = "#9a9a9a" if hairstyle == "grey" else hair if hairstyle != "bald" else "#3a2a2a"
        p.append(_brows(brows, 172, 268, 216, bc)); p.append(_eyes(eyes, 172, 268, 254, 0.8))
        if glasses:
            p.append(f'<circle cx="172" cy="254" r="40" fill="#cfeaff" fill-opacity=".16" stroke="{INK}" stroke-width="6"/><circle cx="268" cy="254" r="40" fill="#cfeaff" fill-opacity=".16" stroke="{INK}" stroke-width="6"/><path d="M212 250 L228 250" stroke="{INK}" stroke-width="6"/>')
        if tilak: p.append('<path d="M212 150 L212 196 M228 150 L228 196" stroke="#fff6d8" stroke-width="5"/><path d="M220 160 L220 200" stroke="#e8465a" stroke-width="5"/>')
        p.append(f'<path d="M214 290 Q220 300 228 290" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        p.append(_mouth(mouth, 220, 330, 0.85))
        if moustache: p.append(f'<path d="M174 316 C190 300 210 302 220 312 C230 302 250 300 266 316 C250 318 236 320 220 316 C204 320 190 318 174 316 Z" fill="{bc}" stroke="{INK}" stroke-width="3"/>')
        if hairstyle == "grey" and not sari: p.append('<path d="M150 360 q70 50 140 0" stroke="#c0c0c8" stroke-width="2" fill="none"/>')
        if "book" in P: p.append(_book(skin))
        p.append(_hats(P, skin))
        return _svg("".join(p), skin=skin)
    return adult

shuktara = make_adult2("#d4a07a", "#d8d4d0", "#f4ead2", "bun", glasses=True, sari="#2e5a8a")   # music teacher, ~60, music-note sari
banerjee = make_adult2("#c8926a", "#2a1b1e", "#a8322e", "bun", glasses=True, sari="#f2c14e")   # class teacher
priest = make_adult2("#b5794e", "#2a1b1e", "#f4ead2", "bald", tilak=True)                      # thread-ceremony priest
dutta = make_adult2("#b97c54", "#d8d4d0", "#f4f1e8", "grey", moustache=True)                  # Mr Dutta, ground floor, ~65
haru = make_adult2("#8d5a3b", "#1f1719", "#5a7aa8", "short", moustache=True)                  # Haru-da, liftman

CHARS.update({"bhulu": bhulu, "twins": twins, "arjun": arjun, "maitra": maitra, "bumba": bumba, "shuktara": shuktara,
              "banerjee": banerjee, "priest": priest, "dutta": dutta, "haru": haru})
