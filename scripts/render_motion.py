#!/usr/bin/env python3
"""Offline source for the original profile motion banner. Requires Pillow."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random
ROOT=Path(__file__).resolve().parents[1]
W,H=1000,310
FONT=Path('/usr/share/fonts/truetype/dejavu')
def font(name,size):
    try: return ImageFont.truetype(str(FONT/name),size)
    except OSError: return ImageFont.truetype(name,size)
mono=lambda n:font('DejaVuSansMono.ttf',n)
bold=lambda n:font('DejaVuSans-Bold.ttf',n)
random.seed(17)
particles=[(random.randrange(690,985),random.randrange(25,285),random.randrange(1,3),random.random()*6.28) for _ in range(50)]
frames=[]
for i in range(72):
    t=i/72*math.tau
    im=Image.new('RGB',(W,H),'#080e18'); d=ImageDraw.Draw(im)
    for y in range(H):
        a=(1-y/H); d.line((0,y,W,y),fill=(8+int(a*4),14+int(a*7),24+int(a*13)))
    for x in range(0,W,32): d.line((x,0,x,H),fill='#142233')
    for y in range(0,H,32): d.line((0,y,W,y),fill='#142233')
    d.rounded_rectangle((13,13,W-14,H-14),radius=18,outline='#2b4355',width=2)
    d.line((32,65,968,65),fill='#294456')
    d.ellipse((36,35,45,44),fill='#b8fb6d')
    d.text((57,29),'SUMIT-TECH01 / DEVELOPER PROFILE',font=mono(15),fill='#b8fb6d')
    d.text((774,29),'PUNE / INDIA',font=mono(15),fill='#92adbd')
    cx,cy=823,162
    for j,r in enumerate([48,73,96,118]):
        d.ellipse((cx-r,cy-r,cx+r,cy+r),outline='#244251',width=1)
        s=int((t*180/math.pi)*(1 if j%2==0 else -1)+j*70)
        d.arc((cx-r,cy-r,cx+r,cy+r),s,s+67,fill=['#b8fb6d','#53e0d4','#5687c1','#4f6e89'][j],width=3)
    for x,y,r,p in particles:
        a=(math.sin(t+p)+1)/2
        d.ellipse((x-r,y-r,x+r,y+r),fill=(int(30+40*a),int(69+85*a),int(86+60*a)))
    for j in range(6):
        a=t+j*math.tau/6; x=cx+int(74*math.cos(a));y=cy+int(74*math.sin(a));d.line((cx,cy,x,y),fill='#365563');d.ellipse((x-4,y-4,x+4,y+4),fill='#53e0d4')
    d.ellipse((cx-24,cy-24,cx+24,cy+24),fill='#142e33',outline='#b8fb6d',width=2)
    d.text((cx,cy),'AI',font=bold(17),anchor='mm',fill='#d7ffe5')
    d.text((34,82),'SUMIT',font=bold(66),fill='#f0f6ff')
    d.text((34,145),'JAGTAP',font=bold(66),fill='#b8fb6d')
    d.text((38,222),'AI PRODUCTS  /  FULL-STACK  /  OPEN SOURCE',font=mono(16),fill='#a9c5d2')
    phase=i//24; label=['BUILDING APPLIED AI','DESIGNING RELIABLE SYSTEMS','LEARNING IN THE OPEN'][phase]
    n=min(len(label),max(1,(i%24)*2)); d.text((38,261),'> '+label[:n]+('▌' if i%8<4 else ''),font=mono(15),fill='#53e0d4')
    d.line((650,276,968,276),fill='#244251',width=2);d.line((650,276,650+int(318*(i+1)/72),276),fill='#53e0d4',width=3)
    frames.append(im.quantize(colors=96,method=Image.Quantize.MEDIANCUT))
frames[0].save(ROOT/'assets'/'hero.gif',save_all=True,append_images=frames[1:],duration=85,loop=0,optimize=True,disposal=2)
frames[23].convert('RGB').save(ROOT/'assets'/'hero-static.png')
