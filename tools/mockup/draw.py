# Draws the watch screens for the mockups: text, circle, figures, layouts A, B and C.
import sys,math
from pfont import *; from poses import *
from PIL import Image,ImageDraw,ImageFont
R={}
for pl,body in(('emery',0x300c),('basalt',0x200c)):
    for b,res in pack(pl):
        if b==body: R[pl]=dict(res)
IDS={'9':44,'14':45,'14b':47,'18':48,'18b':6,'24':50,'24b':51,'28':53,'28b':54,'36b':57,'L20':68,'L26':69,'L32':70,'L36':71,'L42':73,'L60b':76}
_f={}
def font(k):
    if k not in _f:_f[k]=Font(R['emery'][IDS[k]])
    return _f[k]
W_=(255,255,255);K=(0,0,0);ORG=(255,170,0);BLU=(85,170,255);GRN=(85,255,85);LG=(170,170,170);DG=(85,85,85)
S=8
class Scr:
    def __init__(s,w,h,bg=W_,bw=False,round_=False): s.im=Image.new('RGB',(w,h),bg);s.w,s.h=w,h;s.bw=bw;s.round=round_
    def vec(s,fn):  # antialiased like the watch: 4 levels per channel (or 1-bit)
        b=s.im.resize((s.w*S,s.h*S),0);fn(ImageDraw.Draw(b));b=b.resize((s.w,s.h),Image.BOX)
        s.im=b.point(lambda v:(255 if v>127 else 0) if s.bw else round(v/85)*85)
    def text(s,t,k,x,y,al='l',c=K):
        f=font(k);w=f.width(t);x={'l':x,'c':x-w//2,'r':x-w}[al];px=s.im.load()
        for ch in t:
            gw,h,l,tp,a,bits=f.glyph(ch)
            for i,v in enumerate(bits):
                X,Y=x+l+i%gw,y+tp+i//gw
                if v and 0<=X<s.w and 0<=Y<s.h: px[X,Y]=c
            x+=a
        return w
    def wrap(s,t,k,cx,y,mw,lh,al='c',c=K,maxl=2):
        f=font(k);L=[''];
        for w in t.split():
            n=(L[-1]+' '+w).strip()
            if f.width(n)<=mw:L[-1]=n
            else:L.append(w)
        for i,l in enumerate(L):s.text(l,k,cx,y+i*lh,al,c)
        return len(L)
    def ring(s,cx,cy,r,th,frac,col):
        def fn(d):
            B=lambda q:[(cx-q)*S,(cy-q)*S,(cx+q)*S,(cy+q)*S]
            d.ellipse(B(r),fill=K);d.ellipse(B(r-2),fill=W_)
            if frac>0:
                a=-90+360*(1-frac)
                d.pieslice(B(r),a,270,fill=K)
                e=math.degrees(2/(r-th/2)); 
                d.pieslice(B(r-2),a+(e if frac<1 else 0),270-(e if frac<1 else 0),fill=col)
            
            if frac>0:d.pieslice(B(r-th+2),-90+360*(1-frac),270,fill=K)
            else:d.ellipse(B(r-th+2),fill=W_)
            d.ellipse(B(r-th),fill=W_)
        s.vec(fn)
        if s.bw and col!=K: # rest on black and white: checkerboard
            px=s.im.load()
            for y in range(s.h):
                for x in range(s.w):
                    D=math.hypot(x+.5-cx,y+.5-cy);a=(math.degrees(math.atan2(y+.5-cy,x+.5-cx))+90)%360
                    if r-th+2<D<r-2 and a>360*(1-frac): px[x,y]=K if (x+y)&1 else W_
    def fig(s,name,cx,cy,size,fr=0,side=None,lw=None,c=K,bg=W_):
        q=dict(F[name][fr],front=True)
        if side=='right': q=mir(q)
        lw=(lw or size*.075);k=size/100
        T=lambda t:((cx+(t[0]-50)*k)*S,(cy+(t[1]-50)*k)*S)
        def fn(d):
            def ln(pts,w,c=c):
                P=[T(t) for t in pts];d.line(P,fill=c,width=int(w*S))
                for a,b in P:d.ellipse([a-w*S/2,b-w*S/2,a+w*S/2,b+w*S/2],fill=c)
            for kind,pts in q['props']:
                if kind=='line':ln(pts,lw*.5)
                else:
                    d.polygon([T(t) for t in pts],fill=(c if s.bw else LG));ln(pts+pts[:1],lw*.3)
            ln([q['neck'],q['hip']],lw*1.15)
            for a in('l1','l2'):ln((q['hip'],)+q[a],lw)
            for a in('a2','a1'):  # white edge, so an arm in front of the body stays visible
                ln(q[a],lw+3.2,bg);ln((q['neck'],)+q[a],lw)
            ln([q['neck'],q['hip']],lw*.9) if not q['front'] else None
            if q['hands']:
                for a in('a1','a2'):
                    x,y=T(q[a][1]);u=lw*S
                    d.rectangle([x-1.6*u,y-.35*u,x+1.6*u,y+.35*u],fill=c)
                    for sx in(-1,1):d.rectangle([x+sx*1.5*u-.4*u,y-.95*u,x+sx*1.5*u+.4*u,y+.95*u],fill=c)
            x,y=T(q['head']);h=size*.095*S;g=h+1.6*S;d.ellipse([x-g,y-g,x+g,y+g],fill=bg);d.ellipse([x-h,y-h,x+h,y+h],fill=c)
        s.vec(fn)
    def bar(s,icons):
        w=34 if s.w==200 else 30;X=s.w-w;d=ImageDraw.Draw(s.im);d.rectangle([X,0,s.w,s.h],fill=K)
        for ic,y in zip(icons,(s.h//6+4,s.h//2,s.h*5//6-4)):
            c=X+w//2+1
            tri=lambda x,f:d.polygon([(x,y-7),(x,y+6),(x+f*9,y)],fill=W_)
            if ic=='play':tri(c-4,1)
            if ic=='next':tri(c-7,1);d.rectangle([c+4,y-7,c+6,y+6],fill=W_)
            if ic=='prev':tri(c+6,-1);d.rectangle([c-7,y-7,c-5,y+6],fill=W_)
    def out(s,k,corner=True):
        im=s.im.resize((s.w*k,s.h*k),0);m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
        if s.round:d.ellipse([0,0,im.width-1,im.height-1],fill=255)
        else:d.rounded_rectangle([0,0,im.width-1,im.height-1],radius=6*k,fill=255)
        o=Image.new('RGBA',(im.width+8*k,im.height+8*k));dd=ImageDraw.Draw(o)
        if s.round:dd.ellipse([0,0,o.width-1,o.height-1],fill=(60,60,64,255))
        else:dd.rounded_rectangle([0,0,o.width-1,o.height-1],radius=10*k,fill=(60,60,64,255))
        o.paste(im,(4*k,4*k),m);return o
def label(n,side): return n+(', '+side if side else '')
# --- layouts (Pebble Time 2)
def A(n,frac,sec,rest=False,side=None,fr=0,pause=False):
    s=Scr(200,228);cx=83 if pause else 100;r=76
    s.ring(cx,80,r,14,frac,BLU if rest else ORG);s.fig(n,cx,81,114,fr,side)
    if rest:
        s.text('Next',"24",cx,155,'c');s.wrap(label(n,side),'28b',cx,178,196,28)
    else:
        t=label(n,side);mw=160 if pause else 196;two=font('28b').width(t)>mw
        s.wrap(t,'28b',cx,158 if two else 172,mw,30)
    if not pause:s.text(str(sec),'L26',197,2,'r')
    else:s.bar(['prev','play','next'])
    return s
def B(n,frac,sec,rest=False,side=None,fr=0):
    s=Scr(200,228);col=BLU if rest else ORG;h=160
    def fn(d):
        a=-90+360*(1-frac);d.pieslice([(100-200)*S,(h/2-200)*S,300*S,(h/2+200)*S],a,270,fill=col)
        for q in(a,270):
            t=math.radians(q);d.line([100*S,h/2*S,(100+200*math.cos(t))*S,(h/2+200*math.sin(t))*S],fill=K,width=2*S)
        d.ellipse([(100-73)*S,(h/2-73)*S,173*S,(h/2+73)*S],fill=K);d.ellipse([(100-71)*S,(h/2-71)*S,171*S,(h/2+71)*S],fill=W_)
        d.rectangle([0,h*S,200*S,228*S],fill=W_);d.rectangle([0,h*S,200*S,(h+2)*S],fill=K)
    s.vec(fn);s.fig(n,100,h/2+1,122,fr,side);s.text(str(sec),'L26',197,2,'r')
    t=label(n,side)
    if rest:s.text('Next','18',100,160,'c');s.wrap(t,'28b',100,177,196,28)
    else:
        two=font('28b').width(t)>196;s.wrap(t,'28b',100,160 if two else 174,196,30)
    return s
def C(n,frac,sec,rest=False,side=None,fr=0):
    s=Scr(200,228);t=label(n,side)
    if rest:s.text('Next','24',10,0);y=24
    else:y=4
    s.wrap(t,'28b',10,y,186,29,'l')
    s.ring(62,164,54,12,frac,BLU if rest else ORG);s.text(str(sec),'L42',62,138,'c')
    s.fig(n,154,164,84,fr,side,lw=6);return s
fnt=lambda z,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),z)
def sheet(rows,path,title,k=2,pad=28,sub=''):
    cells=[[ (s.out(k) if isinstance(s,Scr) else s,cap) for s,cap in r] for r in rows]
    W=max(sum(i.width+pad for i,_ in r) for r in cells)+pad;H=84+sum(max(i.height for i,_ in r)+58 for r in cells)
    im=Image.new('RGB',(W,H),(236,236,232));d=ImageDraw.Draw(im);d.text((pad,18),title,font=fnt(24,1),fill=K);d.text((pad,50),sub,font=fnt(15),fill=(70,70,70));y=84
    for r in cells:
        x=pad;mh=max(i.height for i,_ in r)
        for i,c in r:
            im.paste(i,(x,y),i);d.multiline_text((x,y+mh+6),c,font=fnt(15),fill=K);x+=i.width+pad
        y+=mh+58
    im.save(path);print(path,im.size)
