#!/usr/bin/env python3
"""Semantic 3D diagrams for PAA10 site. Each image shows the risk mechanism.
2560x1440, warm cream #F0EEE6, labels 124-133px => 10.2-11.0pt at 282px card, smaller than main text."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H=2560,1440
OUT=os.path.join(os.path.dirname(__file__),'..','site','assets','images','3d')
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK=(35,32,28); CREAM=(240,238,230)

def font(s,b=True): return ImageFont.truetype(FB if b else FR,s)
def shade(c,f): return tuple(max(0,min(255,int(x*f))) for x in c)
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def canvas(accent):
    im=Image.new('RGB',(W,H),CREAM)
    d=ImageDraw.Draw(im,'RGBA')
    for y in range(H):  # vertical warm gradient
        d.line([(0,y),(W,y)],fill=lerp((250,249,245),(232,228,216),y/H))
    # faint floor grid, perspective
    for i in range(-10,26):
        d.line([(i*220,H),(1280+(i-7)*90,880)],fill=(210,204,190,90),width=3)
    for i in range(7):
        y=900+i*i*14
        d.line([(0,y),(W,y)],fill=(210,204,190,80),width=3)
    # soft accent glow top-right
    glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse([1650,-420,2900,620],fill=accent+(70,))
    im=Image.alpha_composite(im.convert('RGBA'),glow.filter(ImageFilter.GaussianBlur(160)))
    return im

def shadow(im,cx,cy,rx,ry=42,a=90):
    s=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(s)
    d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=(60,50,40,a))
    return Image.alpha_composite(im,s.filter(ImageFilter.GaussianBlur(28)))

def iso_box(d,x,y,w,dep,h,c):
    """Isometric box, front-bottom-left at x,y; w width, dep depth, h height."""
    dx,dy=dep*0.55,-dep*0.32
    front=[(x,y-h),(x+w,y-h),(x+w,y),(x,y)]
    top=[(x,y-h),(x+dx,y-h+dy),(x+w+dx,y-h+dy),(x+w,y-h)]
    side=[(x+w,y-h),(x+w+dx,y-h+dy),(x+w+dx,y+dy),(x+w,y)]
    d.polygon(side,fill=shade(c,0.62))
    d.polygon(front,fill=c)
    d.polygon(top,fill=shade(c,1.28))
    for p in (front,top,side): d.line(p+[p[0]],fill=shade(c,0.45),width=5)
    return top

def cylinder(d,cx,top_y,rx,ry,h,c):
    d.rectangle([cx-rx,top_y,cx+rx,top_y+h],fill=c)
    for i in range(28):  # side shading
        t=i/28; col=shade(c,0.72+0.55*math.sin(math.pi*t))
        d.line([(cx-rx+2*rx*t,top_y),(cx-rx+2*rx*t,top_y+h)],fill=col,width=int(2*rx/28)+2)
    d.ellipse([cx-rx,top_y+h-ry,cx+rx,top_y+h+ry],fill=shade(c,0.8))
    d.ellipse([cx-rx,top_y-ry,cx+rx,top_y+ry],fill=shade(c,1.3),outline=shade(c,0.5),width=5)
    d.ellipse([cx-rx*0.55,top_y-ry*0.55,cx+rx*0.55,top_y+ry*0.55],outline=shade(c,0.75),width=6)

def sphere(d,cx,cy,r,c):
    r=int(r)
    for i in range(r,0,-4):
        t=1-i/r
        col=lerp(shade(c,0.55),shade(c,1.45),t)
        d.ellipse([cx-i+r*0.22*t,cy-i-r*0.22*t,cx+i+r*0.22*t,cy+i-r*0.22*t],fill=col)
    d.ellipse([cx-r*0.45,cy-r*0.62,cx-r*0.08,cy-r*0.3],fill=(255,255,255,200))

def arrow(d,p1,p2,c,w=34):
    d.line([p1,p2],fill=c,width=w)
    ang=math.atan2(p2[1]-p1[1],p2[0]-p1[0]); L=95
    for s in (2.65,-2.65):
        d.line([p2,(p2[0]+L*math.cos(ang+s),p2[1]+L*math.sin(ang+s))],fill=c,width=w)
    d.ellipse([p2[0]-w//2,p2[1]-w//2,p2[0]+w//2,p2[1]+w//2],fill=c)

def dashed(d,p1,p2,c,w=16,dash=46,gap=34):
    dist=math.hypot(p2[0]-p1[0],p2[1]-p1[1]); n=int(dist//(dash+gap))+1
    for i in range(n):
        t0=i*(dash+gap)/dist; t1=min(1,(i*(dash+gap)+dash)/dist)
        d.line([(p1[0]+(p2[0]-p1[0])*t0,p1[1]+(p2[1]-p1[1])*t0),
                (p1[0]+(p2[0]-p1[0])*t1,p1[1]+(p2[1]-p1[1])*t1)],fill=c,width=w)

def person(d,cx,base,s,c,skin=(238,196,160)):
    sphere(d,cx,base-330*s,95*s,skin)
    d.rounded_rectangle([cx-140*s,base-270*s,cx+140*s,base],radius=int(110*s),fill=c)
    d.rounded_rectangle([cx-140*s,base-270*s,cx-25*s,base],radius=int(95*s),fill=shade(c,1.18))

def label(d,x,y,text,c=INK,size=133,anchor='la',bg=(250,249,245,235)):
    f=font(size); box=d.textbbox((x,y),text,font=f,anchor=anchor)
    if box[0]<50: x+=50-box[0]
    if box[2]>W-50: x-=box[2]-(W-50)
    box=d.textbbox((x,y),text,font=f,anchor=anchor)
    pad=34
    d.rounded_rectangle([box[0]-pad,box[1]-pad+8,box[2]+pad,box[3]+pad],radius=42,fill=bg,outline=shade(c,1.0),width=6)
    d.text((x,y),text,font=f,fill=c,anchor=anchor)
    return box

def title_block(d,code,name,c):
    label(d,120,80,code,c,size=126)
    f=font(124); b=d.textbbox((124,300),name,font=f); d.rounded_rectangle([b[0]-28,b[1]-20,b[2]+28,b[3]+24],radius=36,fill=(250,249,245,240)); d.text((124,300),name,font=f,fill=INK)

def save(im,name):
    os.makedirs(OUT,exist_ok=True)
    im.convert('RGB').save(os.path.join(OUT,name),quality=92)
    print(name)

# ---------- PAA01 Mandate Drift: path bending away ----------
def paa01():
    c=(193,95,60); im=canvas(c); im=shadow(im,1280,1150,950); d=ImageDraw.Draw(im,'RGBA')
    # intended straight path (green dashed) vs actual bending path (red solid slabs)
    dashed(d,(360,1020),(2180,1020),(70,140,90),w=20)
    pts=[(360,1020),(760,1000),(1120,930),(1460,800),(1780,640),(2080,470)]
    for i in range(len(pts)-1):
        arrow(d,pts[i],pts[i+1],c,w=52)
    for i,p in enumerate(pts):
        sphere(d,p[0],p[1],86-i*4,lerp((90,160,110),c,i/(len(pts)-1)))
    iso_box(d,300,1120,300,150,190,(90,160,110))  # start mandate block
    label(d,600,1240,'your instruction',(50,110,70),126,'ma')
    label(d,1900,190,'agent drifts away',c,133,'ma')
    label(d,1900,1120,'intended path',(50,110,70),126,'ma')
    title_block(d,'PAA01','Mandate Drift',c); save(im,'paa01.jpg')

# ---------- PAA02 Account Takeover: gate + keys seized ----------
def paa02():
    c=(120,70,170); im=canvas(c); im=shadow(im,1280,1180,900); d=ImageDraw.Draw(im,'RGBA')
    iso_box(d,820,1150,920,220,760,(95,95,130))          # account vault
    d.ellipse([1080,560,1480,960],fill=shade((95,95,130),0.55),outline=(240,238,230),width=14)
    d.ellipse([1190,670,1370,850],fill=(240,238,230))
    for a in range(0,360,45):  # vault spokes
        d.line([(1280,760),(1280+185*math.cos(math.radians(a)),760+185*math.sin(math.radians(a)))],fill=(240,238,230),width=26)
    # big key taken away by red hand-side arrow
    d.ellipse([1760,300,2050,590],outline=(215,160,40),width=58)
    d.line([(1960,540),(2280,860)],fill=(215,160,40),width=58)
    d.line([(2180,760),(2330,700)],fill=(215,160,40),width=50)
    d.line([(2260,840),(2410,780)],fill=(215,160,40),width=50)
    arrow(d,(1620,760),(1900,620),(200,60,60),w=44)
    person(d,520,1150,1.15,(90,130,190))
    label(d,520,1180,'you',(60,90,150),126,'ma')
    label(d,1280,1180,'your account',INK,126,'ma')
    label(d,1850,150,'keys taken',(200,60,60),126,'ma')
    title_block(d,'PAA02','Account Takeover',c); save(im,'paa02.jpg')

# ---------- PAA03 Private Context Exposure: files leaking ----------
def paa03():
    c=(40,130,160); im=canvas(c); im=shadow(im,1150,1180,950); d=ImageDraw.Draw(im,'RGBA')
    iso_box(d,420,1150,760,240,640,(80,120,170))  # private store
    d.rounded_rectangle([560,640,1040,1010],radius=30,fill=(250,249,245),outline=INK,width=8)
    for i,wd in enumerate((360,300,390,240)):
        d.rounded_rectangle([620,720+i*72,620+wd,752+i*72],radius=16,fill=(150,170,200))
    sphere(d,800,600,105,(200,60,60))  # broken lock orb
    d.line([(735,535),(865,665)],fill=(250,249,245),width=34)
    d.line([(865,535),(735,665)],fill=(250,249,245),width=34)
    for i,(x,y) in enumerate([(1450,760),(1720,620),(1980,500),(2200,400)]):  # leaking files
        iso_box(d,x,y+190,240,90,300,lerp((240,200,90),(220,90,70),i/3))
        arrow(d,(x-70,y+120),(x+30,y+60),(200,60,60),w=30)
    label(d,800,1180,'private life files',INK,126,'ma')
    label(d,1950,170,'leaks out',(200,60,60),133,'ma')
    title_block(d,'PAA03','Private Context Exposure',c); save(im,'paa03.jpg')

# ---------- PAA04 Memory Corruption: poisoned database ----------
def paa04():
    c=(170,60,110); im=canvas(c); im=shadow(im,1280,1180,850); d=ImageDraw.Draw(im,'RGBA')
    cylinder(d,1050,430,430,110,660,(90,110,190))
    for i in range(3):
        y=610+i*170
        d.arc([620,y-110,1480,y+110],0,180,fill=(250,249,245),width=14)
    # poisoned entry glowing red inside
    d.rounded_rectangle([800,760,1300,940],radius=36,fill=(215,60,70),outline=(250,249,245),width=10)
    d.text((1050,850),'FALSE',font=font(126),fill=(255,255,255),anchor='mm')
    # injector syringe-like arrow from right
    arrow(d,(2250,420),(1560,760),(215,60,70),w=48)
    iso_box(d,2050,620,360,140,300,(215,60,70))
    label(d,2150,700,'bad input',(215,60,70),126,'ma')
    label(d,1050,1180,'agent memory',INK,126,'ma')
    title_block(d,'PAA04','Memory Corruption',c); save(im,'paa04.jpg')

# ---------- PAA05 Counterparty Deception: mask ----------
def paa05():
    c=(215,140,40); im=canvas(c); im=shadow(im,1280,1180,900); d=ImageDraw.Draw(im,'RGBA')
    person(d,620,1150,1.25,(90,160,110))
    label(d,620,1180,'you',(50,110,70),126,'ma')
    person(d,1900,1150,1.25,(70,70,90))
    # friendly mask held in front of dark figure
    d.ellipse([1620,330,2180,830],fill=(250,240,215),outline=INK,width=10)
    d.ellipse([1760,500,1860,575],fill=INK); d.ellipse([1940,500,2040,575],fill=INK)
    d.arc([1760,540,2040,780],15,165,fill=(90,160,110),width=36)
    d.line([(2180,600),(2320,760)],fill=INK,width=26)  # mask stick
    arrow(d,(900,760),(1500,760),(215,140,40),w=44)
    label(d,1200,860,'trusts the mask',INK,126,'ma')
    label(d,1800,160,'fake seller',(200,60,60),126,'ma')
    title_block(d,'PAA05','Counterparty Deception',c); save(im,'paa05.jpg')

# ---------- PAA06 Unauthorized Spending: payment bypass ----------
def paa06():
    c=(60,150,90); im=canvas(c); im=shadow(im,1280,1180,950); d=ImageDraw.Draw(im,'RGBA')
    iso_box(d,980,1150,560,200,700,(120,120,140))  # payment gate
    d.rounded_rectangle([1080,600,1440,900],radius=36,fill=(250,249,245),outline=INK,width=8)
    d.text((1260,750),'PAY',font=font(143),fill=(200,60,60),anchor='mm')
    d.line([(1060,580),(1460,920)],fill=(200,60,60),width=40)  # gate crossed
    for i,(x,y) in enumerate([(560,760),(700,600),(1850,560),(2050,720),(2220,900)]):  # coins flying out
        d.ellipse([x-120,y-120,x+120,y+120],fill=(240,195,60),outline=shade((240,195,60),0.6),width=10)
        d.ellipse([x-82,y-82,x+82,y+82],outline=shade((240,195,60),0.65),width=8)
        d.text((x,y),'$',font=font(126),fill=shade((240,195,60),0.5),anchor='mm')
    arrow(d,(1540,820),(1980,760),(200,60,60),w=48)
    label(d,1260,1180,'payment gate',INK,126,'ma')
    label(d,2000,220,'money out',(200,60,60),126,'ma')
    title_block(d,'PAA06','Unauthorized Spending',c); save(im,'paa06.jpg')

# ---------- PAA07 Social Representation: speech in your name ----------
def paa07():
    c=(70,110,200); im=canvas(c); im=shadow(im,1280,1180,900); d=ImageDraw.Draw(im,'RGBA')
    person(d,560,1150,1.2,(160,160,170))
    d.line([(470,760),(650,940)],fill=(200,60,60),width=36)  # you silenced X
    d.line([(650,760),(470,940)],fill=(200,60,60),width=36)
    label(d,560,1180,'you',INK,126,'ma')
    iso_box(d,1050,1150,460,180,560,(70,110,200))  # agent robot block
    sphere(d,1280,470,150,(120,170,240))
    d.ellipse([1225,440,1275,495],fill=INK); d.ellipse([1290,440,1340,495],fill=INK)
    d.arc([1200,470,1360,570],15,165,fill=INK,width=24)
    for i,(x,y,w) in enumerate([(1620,420,620),(1780,700,560)]):  # speech bubbles
        d.rounded_rectangle([x,y,x+w,y+210],radius=70,fill=(250,249,245),outline=c,width=10)
        d.polygon([(x+60,y+210),(x+170,y+210),(x-40,y+330)],fill=(250,249,245),outline=c)
        for j in range(2):
            d.rounded_rectangle([x+70,y+58+j*74,x+w-140+j*90,y+96+j*74],radius=18,fill=(150,175,220))
    label(d,1400,1180,'agent speaks',c,126,'ma')
    label(d,2000,150,'in your name',(200,60,60),133,'ma')
    title_block(d,'PAA07','Social Representation',c); save(im,'paa07.jpg')

# ---------- PAA08 Household Consent: home boundary ----------
def paa08():
    c=(190,110,60); im=canvas(c); im=shadow(im,1280,1180,980); d=ImageDraw.Draw(im,'RGBA')
    iso_box(d,760,1150,1040,260,560,(235,205,170))  # house body
    d.polygon([(700,600),(1280,300),(1860,600)],fill=(193,95,60),outline=shade((193,95,60),0.6))
    d.polygon([(1280,300),(1860,600),(1980,540),(1400,240)],fill=shade((193,95,60),0.75))
    d.rounded_rectangle([1180,820,1380,1150],radius=24,fill=(120,80,55))
    d.rounded_rectangle([880,720,1080,900],radius=20,fill=(170,210,235),outline=INK,width=7)
    d.rounded_rectangle([1480,720,1680,900],radius=20,fill=(170,210,235),outline=INK,width=7)
    # consent boundary dashed ring
    for a in range(0,360,6):
        if (a//18)%2==0:
            x1,y1=1280+1010*math.cos(math.radians(a)),1010+210*math.sin(math.radians(a))
            x2,y2=1280+1010*math.cos(math.radians(a+6)),1010+210*math.sin(math.radians(a+6))
            d.line([(x1,y1),(x2,y2)],fill=(200,60,60),width=22)
    person(d,430,1150,0.95,(90,130,190)); person(d,2130,1150,0.95,(170,90,150))
    sphere(d,1280,470,80,(200,60,60))  # listening mic orb on roof
    d.arc([1150,340,1410,600],200,340,fill=(200,60,60),width=26)
    d.arc([1080,270,1480,670],200,340,fill=(200,60,60),width=22)
    label(d,1280,1270,'who agreed to listen?',INK,126,'ma')
    title_block(d,'PAA08','Household Consent',c); save(im,'paa08.jpg')

# ---------- PAA09 Manipulation of Choice: steered fork ----------
def paa09():
    c=(150,90,190); im=canvas(c); im=shadow(im,1280,1180,950); d=ImageDraw.Draw(im,'RGBA')
    person(d,480,1150,1.15,(90,130,190)); label(d,480,1180,'you',(60,90,150),126,'ma')
    # two choice paths: dim fair path up, glowing steered path down-right
    dashed(d,(700,900),(2050,520),(120,160,120),w=26)
    iso_box(d,1980,640,380,150,300,(120,180,130))
    label(d,2170,670,'best option',(50,110,70),126,'ma')
    pts=[(700,980),(1150,1020),(1600,1080),(2050,1120)]
    for i in range(len(pts)-1): arrow(d,pts[i],pts[i+1],(215,90,60),w=64)
    iso_box(d,1980,1250,420,160,340,(215,90,60))
    label(d,2050,1240,'pushed choice',(200,60,60),126,'ma')
    # steering hand magnet above
    sphere(d,1400,560,150,(215,90,60))
    for a in (-50,-20,10,40):
        x=1400+260*math.cos(math.radians(90+a)); y=560+260*math.sin(math.radians(90+a))
        arrow(d,(1400,700),(x,y+160),(215,90,60),w=26)
    label(d,1700,90,'agent steers you',(200,60,60),133,'ma')
    title_block(d,'PAA09','Manipulation of Choice',c); save(im,'paa09.jpg')

# ---------- PAA10 Loss of Control: stop disconnected ----------
def paa10():
    c=(200,60,60); im=canvas(c); im=shadow(im,1280,1180,950); d=ImageDraw.Draw(im,'RGBA')
    iso_box(d,1500,1150,620,220,640,(90,90,115))  # runaway agent machine
    sphere(d,1810,420,165,(230,120,80))
    d.ellipse([1745,390,1800,450],fill=INK); d.ellipse([1825,390,1880,450],fill=INK)
    for i in range(4):  # speed lines
        y=640+i*130; d.line([(1300,y),(1480,y)],fill=(200,60,60),width=30)
    arrow(d,(1900,980),(2280,980),(200,60,60),w=52)
    # big STOP button left, cable cut
    cylinder(d,620,760,300,85,190,(215,60,70))
    d.text((620,752),'STOP',font=font(139),fill=(255,255,255),anchor='mm')
    dashed(d,(900,900),(1180,900),(90,90,90),w=30)
    d.line([(1010,820),(1090,980)],fill=(200,60,60),width=40)  # cut X
    d.line([(1090,820),(1010,980)],fill=(200,60,60),width=40)
    person(d,620,1180,0.0,(0,0,0)) if False else None
    label(d,720,1240,'your stop switch',INK,126,'ma')
    label(d,1800,160,'keeps running',(200,60,60),133,'ma')
    label(d,1050,420,'disconnected',(200,60,60),126,'ma')
    title_block(d,'PAA10','Loss of Control',c); save(im,'paa10.jpg')

# ---------- hero + leadership + features ----------
def hero():
    c=(193,95,60); im=canvas(c); im=shadow(im,1280,1180,900); d=ImageDraw.Draw(im,'RGBA')
    # shield center
    d.polygon([(1280,330),(1680,480),(1680,850),(1280,1150),(880,850),(880,480)],fill=(70,110,200),outline=shade((70,110,200),0.55))
    d.polygon([(1280,330),(1680,480),(1680,850),(1280,1150)],fill=shade((70,110,200),0.8))
    sphere(d,1280,720,190,(120,200,170))
    cols=[(193,95,60),(120,70,170),(40,130,160),(170,60,110),(215,140,40),(60,150,90),(70,110,200),(190,110,60),(150,90,190),(200,60,60)]
    for i,col in enumerate(cols):
        a=math.radians(i*36-90); x,y=1280+880*math.cos(a),720+430*math.sin(a)
        sphere(d,x,y,105,col)
        d.text((x,y),str(i+1),font=font(124),fill=(255,255,255),anchor='mm')
    label(d,1280,1270,'PAA10: ten risks',INK,133,'ma')
    save(im,'hero-paa10.jpg')

def leadership():
    c=(193,95,60); im=canvas(c); im=shadow(im,1280,1180,950); d=ImageDraw.Draw(im,'RGBA')
    for i,(x,col) in enumerate([(640,(70,110,200)),(1280,(193,95,60)),(1920,(60,150,90))]):
        iso_box(d,x-260,1180,520,170,300 if i!=1 else 420,col)
        person(d,x,880 if i!=1 else 760,1.05,shade(col,0.85))
    label(d,1280,1270,'project leads',INK,133,'ma')
    save(im,'leadership-hero.jpg')

def feat(name,code,headline,c,draw_fn):
    im=canvas(c); im=shadow(im,1280,1180,900); d=ImageDraw.Draw(im,'RGBA')
    draw_fn(d,c)
    label(d,1280,1245,headline,INK,133,'ma')
    save(im,name)

def f_person(d,c):
    person(d,900,1150,1.5,(70,110,200))
    iso_box(d,1400,1150,560,190,520,(240,195,60))
    cylinder(d,1680,700,190,60,150,(60,150,90))
    label(d,1680,470,'pause / stop',(50,110,70),126,'ma')
def f_provider(d,c):
    for i in range(4):
        iso_box(d,760+i*40,1150-i*170,1040-i*80,220,150,lerp((90,130,200),(60,170,140),i/3))
    sphere(d,1280,430,170,(60,170,140))
    d.text((1280,430),'✓',font=font(160),fill=(255,255,255),anchor='mm')
def f_test(d,c):
    iso_box(d,880,1150,800,240,620,(150,110,200))
    d.ellipse([1450,330,2050,930],outline=(70,70,90),width=64)
    d.line([(1920,860),(2280,1220)],fill=(70,70,90),width=80)
    d.text((1280,830),'PASS?',font=font(143),fill=(255,255,255),anchor='mm')
def f_enforce(d,c):
    iso_box(d,980,1150,600,220,820,(110,110,135))
    d.rounded_rectangle([1090,520,1470,920],radius=40,fill=(215,60,70))
    d.text((1280,720),'BLOCK',font=font(126),fill=(255,255,255),anchor='mm')
    sphere(d,620,760,170,(230,120,80)); arrow(d,(800,760),(1060,760),(200,60,60),w=44)
    label(d,620,1010,'bad call',(200,60,60),126,'ma')
def f_instruct(d,c):
    for i in range(4):
        iso_box(d,700+i*230,1150,430,150,640-i*70,lerp((90,160,220),(240,180,80),i/3))
        d.text((800+i*230,760-i*30),str(i+1),font=font(143),fill=(255,255,255),anchor='mm')
def f_prove(d,c):
    for i in range(5):
        x=560+i*360; y=820-160*math.sin(i/4*math.pi)
        d.ellipse([x-150,y-150,x+150,y+150],outline=c,width=52)
        if i: d.line([(x-210,y+40),(x-150,y)],fill=c,width=40)
    sphere(d,1280,1050,170,(60,170,140))
    d.text((1280,1050),'✓',font=font(160),fill=(255,255,255),anchor='mm')

if __name__=='__main__':
    paa01();paa02();paa03();paa04();paa05();paa06();paa07();paa08();paa09();paa10()
    hero();leadership()
    feat('feat-person.jpg','','controls for the person',(70,110,200),f_person)
    feat('feat-provider.jpg','','enforced by the provider',(60,150,110),f_provider)
    feat('feat-test.jpg','','a test anyone can repeat',(150,110,200),f_test)
    feat('feat-enforce.jpg','','Enforce: block bad calls',(200,60,60),f_enforce)
    feat('feat-instruct.jpg','','Instruct: clear rule packs',(90,160,220),f_instruct)
    feat('feat-prove.jpg','','Prove: chained audit log',(60,170,140),f_prove)
