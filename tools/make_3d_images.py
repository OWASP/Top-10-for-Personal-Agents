#!/usr/bin/env python3
"""Regenerate all PAA10 site 3D images: warm cream Anthropic-style background,
3D blocks/shapes, different motif + color per image, huge few-word labels.
2560x1440 JPEGs. Smallest label text >=175px: at the smallest card display
width (~276 CSS px) that is ~20 CSS px = ~15pt, above the 9.5pt floor."""
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W,H=2560,1440
OUT=os.path.join(os.path.dirname(__file__),"..","site","assets","images","3d")
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(sz,bold=True): return ImageFont.truetype(FB if bold else FR,sz)
def shade(c,f): return tuple(max(0,min(255,int(v*f))) for v in c)
def mix(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def canvas(tint):
    im=Image.new("RGB",(W,H),(250,249,245)); d=ImageDraw.Draw(im,"RGBA")
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=mix((250,249,245),mix(tint,(240,238,230),.86),t))
    # soft floor grid
    for i in range(-8,20):
        d.line([(i*220,H),(i*220+700,880)],fill=(148,163,184,46),width=3)
    for y in range(900,H,90): d.line([(0,y),(W,y)],fill=(148,163,184,40),width=3)
    return im

def shadow(im,cx,cy,rx,ry,a=90):
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
    d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=(15,23,42,a))
    im.paste(Image.alpha_composite(im.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(38))).convert("RGB"),(0,0))

def iso(d,x,y,w,h,dep,c):
    """3D block: front face x,y,w,h; depth up-right."""
    dx,dy=dep,-dep*0.55
    d.polygon([(x,y),(x+dx,y+dy),(x+w+dx,y+dy),(x+w,y)],fill=shade(c,1.28))          # top
    d.polygon([(x+w,y),(x+w+dx,y+dy),(x+w+dx,y+h+dy),(x+w,y+h)],fill=shade(c,.68))  # side
    d.rounded_rectangle([x,y,x+w,y+h],radius=26,fill=c)
    d.rounded_rectangle([x,y,x+w,y+int(h*.32)],radius=26,fill=shade(c,1.14))

def sphere(d,cx,cy,r,c):
    for i in range(r,0,-6):
        t=i/r; d.ellipse([cx-i,cy-i,cx+i,cy+i],fill=mix(shade(c,.55),shade(c,1.35),1-t))
    d.ellipse([cx-r*.55,cy-r*.62,cx-r*.05,cy-r*.18],fill=(255,255,255))

def ring(d,cx,cy,r,w,c,arc=None):
    box=[cx-r,cy-r*.82,cx+r,cy+r*.82]
    if arc: d.arc(box,arc[0],arc[1],fill=c,width=w)
    else: d.ellipse(box,outline=c,width=w)

def fit(text,maxw,start):
    sz=start; d0=ImageDraw.Draw(Image.new("RGB",(8,8)))
    while sz>175 and d0.textlength(text,font=font(sz))>maxw: sz-=5
    assert d0.textlength(text,font=font(sz))<=maxw,(text,sz,d0.textlength(text,font=font(sz)),maxw)
    return font(sz)

def label(d,text,sub,c):
    # opaque cream caption band; code/title left, short phrase right, huge type
    d.rounded_rectangle([70,895,W-70,H-50],radius=42,fill=(250,249,245),outline=mix(c,(250,249,245),.4),width=5)
    d.rounded_rectangle([70,895,112,H-50],radius=20,fill=c)
    d.text((160,1010),text,font=fit(text,860,290),fill=(31,30,29))
    lines=sub.split("\n"); y=930 if len(lines)>1 else 1065
    for ln in lines:
        d.text((1060,y),ln,font=fit(ln,1360,210),fill=(68,66,62)); y+=210

def save(im,name): im.save(os.path.join(OUT,name),quality=92); print(name)

INDIGO=(79,70,229); RED=(190,18,60); EMER=(4,120,87); AMBER=(217,119,6); ORANGE=(234,88,12)
TEAL=(13,148,136); BLUE=(29,78,216); MAG=(162,28,175); SLATE=(51,65,85); GREEN=(77,124,15)

# hero: shield + orbit nodes (orbit diagram)
im=canvas(INDIGO); d=ImageDraw.Draw(im,"RGBA"); shadow(im,1280,1150,720,90)
ring(d,1280,640,760,26,mix(INDIGO,(255,255,255),.35)); ring(d,1280,640,560,18,mix(BLUE,(255,255,255),.45))
for i in range(10):
    a=i/10*2*math.pi; sphere(d,1280+760*math.cos(a),640+623*math.sin(a),64,[INDIGO,RED,EMER,AMBER,TEAL,MAG,BLUE,ORANGE,GREEN,SLATE][i])
d.polygon([(1280,300),(1620,430),(1620,760),(1280,1040),(940,760),(940,430)],fill=INDIGO)
d.polygon([(1280,300),(1620,430),(1620,760),(1280,1040)],fill=shade(INDIGO,.78))
sphere(d,1280,640,170,(255,255,255)); sphere(d,1280,640,120,TEAL)
label(d,"PAA10","Ten risks",INDIGO); save(im,"hero-paa10.jpg")

# leadership: four pillars (column chart)
im=canvas(BLUE); d=ImageDraw.Draw(im,"RGBA"); shadow(im,1280,1180,820,90)
for i,(c,h) in enumerate([(INDIGO,760),(TEAL,560),(AMBER,640),(MAG,480)]):
    iso(d,420+i*470,1080-h,300,h,90,c); sphere(d,570+i*470+45,1080-h-150,105,c)
label(d,"Leads","One team",BLUE); save(im,"leadership-hero.jpg")

def paa(name,c,title,sub,draw):
    im=canvas(c); d=ImageDraw.Draw(im,"RGBA"); shadow(im,1280,1160,760,90); draw(d,c)
    label(d,title,sub,c); save(im,name)

paa("paa01.jpg",INDIGO,"PAA01","Mandate\ndrift",lambda d,c:(ring(d,1150,620,430,54,c),sphere(d,1150,620,90,c),
    d.line([(1150,620),(1150,330)],fill=SLATE,width=34),d.line([(1150,620),(1400,740)],fill=SLATE,width=34),
    sphere(d,1980,330,120,RED),d.line([(1520,470),(1880,360)],fill=RED,width=16)))
paa("paa02.jpg",RED,"PAA02","Account\ntakeover",lambda d,c:(ring(d,900,560,260,70,AMBER),
    d.line([(1080,730),(1850,1050)],fill=AMBER,width=84),d.line([(1660,960),(1660,1180)],fill=AMBER,width=64),
    d.line([(1850,1050),(1850,1240)],fill=AMBER,width=64),ring(d,1280,640,640,22,mix(c,(255,255,255),.5),arc=(20,300))))
paa("paa03.jpg",EMER,"PAA03","Private\ncontext",lambda d,c:(iso(d,380,300,420,760,80,mix(c,(255,255,255),.35)),
    iso(d,1760,300,420,760,80,mix(c,(255,255,255),.35)),d.ellipse([830,380,1730,900],fill=(255,255,255),outline=c,width=18),
    sphere(d,1280,640,210,c),sphere(d,1280,640,95,SLATE)))
paa("paa04.jpg",MAG,"PAA04","Memory\ncorruption",lambda d,c:[iso(d,760,860-i*190,1040,150,110,[c,BLUE,TEAL,AMBER][i]) for i in range(4)]+
    [d.polygon([(1500,180),(1620,620),(1400,560),(1560,1080),(1280,600),(1460,640)],fill=RED)])
paa("paa05.jpg",ORANGE,"PAA05","Scam\ndeception",lambda d,c:(iso(d,430,320,760,720,90,TEAL),
    iso(d,1400,320,760,720,90,c),sphere(d,810,560,130,(255,255,255)),sphere(d,1780,560,130,(255,255,255)),
    d.line([(810,820),(1010,820)],fill=(255,255,255),width=36),d.line([(1580,820),(1980,820)],fill=(255,255,255),width=36)))
paa("paa06.jpg",AMBER,"PAA06","Unauthorized\nspending",lambda d,c:(iso(d,430,480,1100,640,90,BLUE),
    d.rounded_rectangle([520,600,900,700],radius=24,fill=(255,255,255)),
    [sphere(d,1750+int(230*math.cos(i*.9)),980-i*150,105,(245,197,66)) for i in range(5)]))
paa("paa07.jpg",BLUE,"PAA07","Speaking\nfor you",lambda d,c:(iso(d,760,300,760,620,100,c),
    d.polygon([(980,920),(1180,920),(980,1140)],fill=c),
    [ring(d,1140,610,r,20,mix(c,(255,255,255),.35),arc=(-50,50)) for r in (260,380,500)],
    sphere(d,2050,420,95,TEAL),sphere(d,2150,760,95,MAG)))
paa("paa08.jpg",TEAL,"PAA08","Bystander\nconsent",lambda d,c:(d.polygon([(1280,240),(1960,720),(600,720)],fill=c),
    iso(d,760,720,1040,420,90,mix(c,(255,255,255),.3)),d.rounded_rectangle([1150,860,1410,1140],radius=20,fill=SLATE),
    sphere(d,420,980,95,MAG),sphere(d,2180,980,95,AMBER)))
paa("paa09.jpg",AMBER,"PAA09","Steered\nchoice",lambda d,c:(d.line([(1280,300),(1280,1080)],fill=SLATE,width=44),
    d.line([(560,470),(2000,350)],fill=SLATE,width=36),sphere(d,1280,280,90,c),
    d.polygon([(380,760),(740,760),(560,560)],fill=TEAL),d.polygon([(1820,640),(2180,640),(2000,440)],fill=RED),
    iso(d,1030,1080,500,90,60,SLATE)))
paa("paa10.jpg",SLATE,"PAA10","Loss of\ncontrol",lambda d,c:(ring(d,1280,620,400,64,RED),
    d.line([(1280,300),(1280,620)],fill=RED,width=64),
    [iso(d,420+i*430,1020,330,90,60,SLATE) for i in range(4)]))

def feat(name,c,title,sub,draw):
    im=canvas(c); d=ImageDraw.Draw(im,"RGBA"); shadow(im,1280,1160,760,90); draw(d,c)
    label(d,title,sub,c); save(im,name)

feat("feat-person.jpg",TEAL,"Person","In control",lambda d,c:(sphere(d,900,430,170,c),
    iso(d,720,640,360,460,80,c),iso(d,1400,560,760,300,90,mix(c,(255,255,255),.25)),
    sphere(d,1900,710,105,(255,255,255))))
feat("feat-instruct.jpg",INDIGO,"Rules","Must follow",lambda d,c:[
    iso(d,620+i*260,760-i*170,820,560,80,[c,BLUE,TEAL,MAG][i]) for i in range(4)])
feat("feat-enforce.jpg",RED,"Enforce","Blocked first",lambda d,c:(iso(d,560,300,240,800,80,SLATE),
    iso(d,1760,300,240,800,80,SLATE),iso(d,560,300,1440,200,80,c),sphere(d,1280,820,180,c),
    d.line([(1080,660),(1480,980)],fill=(255,255,255),width=54),d.line([(1480,660),(1080,980)],fill=(255,255,255),width=54)))
feat("feat-test.jpg",BLUE,"Testing","Every case",lambda d,c:(iso(d,760,360,760,640,110,c),
    ring(d,1420,560,300,54,SLATE),d.line([(1630,790),(2050,1150)],fill=SLATE,width=84),
    d.line([(980,700),(1120,840),(1400,540)],fill=(255,255,255),width=54)))
feat("feat-prove.jpg",EMER,"Proof","Every action",lambda d,c:(
    [ring(d,620+i*330,640,230,58,[c,TEAL,BLUE,INDIGO][i]) for i in range(4)],
    sphere(d,1980,360,150,AMBER),d.line([(1900,360),(1960,430),(2080,290)],fill=(255,255,255),width=44)))
feat("feat-provider.jpg",GREEN,"Provider","Defense\nlayers",lambda d,c:[
    iso(d,560+i*130,900-i*190,1440-i*260,150,100,[c,TEAL,BLUE,INDIGO][i]) for i in range(4)]+
    [d.polygon([(1280,120),(1460,200),(1460,420),(1280,560),(1100,420),(1100,200)],fill=EMER)])
print("done")
