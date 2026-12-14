import sys, io, math, random
sys.path.insert(0, '/root/w/af') if False else None
import os; sys.path.insert(0, os.path.expanduser('~/w/af'))
from bbanim import characters as C
import cairosvg
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S=1080
def sprite(who, expr, scale, prop=None):
    svg=C.CHARS[who](expr, prop=prop)
    png=cairosvg.svg2png(bytestring=svg.encode(), output_width=int(440*scale), output_height=int(620*scale))
    return Image.open(io.BytesIO(png)).convert("RGBA")
def bg(variant):
    im=Image.new("RGB",(S,S))
    d=ImageDraw.Draw(im)
    top,bot={"night":((32,24,74),(120,40,80)),"saffron":((255,190,70),(232,110,40))}[variant]
    for y in range(S):
        t=y/S; d.line([(0,y),(S,y)],fill=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
    im=im.convert("RGBA")
    ov=Image.new("RGBA",(S,S),(0,0,0,0)); o=ImageDraw.Draw(ov)
    cx,cy=S//2,430
    # rays
    for k in range(24):
        a0=k*2*math.pi/24; a1=a0+math.pi/24
        o.polygon([(cx,cy),(cx+900*math.cos(a0),cy+900*math.sin(a0)),(cx+900*math.cos(a1),cy+900*math.sin(a1))],fill=(255,220,120,38 if variant=="night" else 50))
    if variant=="night":
        r=random.Random(3)
        for _ in range(70):
            x,y=r.uniform(0,S),r.uniform(0,520); rr=r.uniform(1.5,4)
            o.ellipse([x-rr,y-rr,x+rr,y+rr],fill=(255,246,210,r.randint(120,230)))
    # sun disc
    R=380
    glow=Image.new("RGBA",(S,S),(0,0,0,0)); g=ImageDraw.Draw(glow)
    g.ellipse([cx-R-60,cy-R-60,cx+R+60,cy+R+60],fill=(255,200,90,140))
    glow=glow.filter(ImageFilter.GaussianBlur(50))
    im=Image.alpha_composite(im,ov); im=Image.alpha_composite(im,glow)
    d=ImageDraw.Draw(im)
    d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(255,206,92) if variant=="night" else (255,236,170),outline=(43,31,36),width=10)
    d.ellipse([cx-R+30,cy-R+30,cx+R-30,cy+R-30],outline=(240,160,50) if variant=="night" else (245,180,80),width=8)
    return im
def make(variant, path, text=False):
    im=bg(variant)
    sc=1.5
    baba=sprite("baba","happy",sc*1.04)
    baby=sprite("baby","grin",sc)
    # bottom-anchored busts
    by=S-baba.height+120 if not text else S-baba.height+120
    im.alpha_composite(baba,(int(S*0.69-baba.width/2), 120))
    im.alpha_composite(baby,(int(S*0.32-baby.width/2), 175))
    if text:
        d=ImageDraw.Draw(im)
        f=ImageFont.truetype(os.path.expanduser('~/w/af/assets/fonts/YatraOne.ttf'),92)
        msg="Baba & Baby"
        w=d.textlength(msg,font=f)
        d.text(((S-w)/2,60),msg,font=f,fill=(255,246,216),stroke_width=10,stroke_fill=(43,31,36))
    im.convert("RGB").save(path)
make("night",os.path.expanduser("~/w/out/a.png"))
make("saffron",os.path.expanduser("~/w/out/b.png"))
