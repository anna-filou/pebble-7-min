# Round 3: variations on layout B with the white strip, and the "Get ready for" screens.
# The colour starts full and empties counterclockwise, as in the owner's current app.
# python3 tools/mockup/variations.py design/mockups
from draw import *
O=sys.argv[1]+'/'
PINK=(255,255,170);SKY=(170,255,255)
def fitname(s,n,side,cx,y,mw=194,c=K,al='c'):
    t=label(n,side);k='28b' if font('28b').width(t)<=mw else '24b';s.text(t,k,cx,y+(0 if k=='28b' else 2),al,c)
def N(n,frac,sec,rest=False,side=None,fr=0,top=0,bot=160,line=2,r=71,gone='white',strip=W_,ink=K,frame=False,dots=None,lw=None,whead=False,size=None,disc=True,num=None,text='strip',secpos='tr',cols=(ORG,BLU)):
    """One screen. The coloured area runs from top to bot; the rest is the strip."""
    s=Scr(200,228);col=cols[1] if rest else cols[0];cx=100;cy=(top+bot)/2;m=6 if frame else 0
    a0,a1=-90,-90+360*frac
    P=lambda t,q:((cx+q*math.cos(math.radians(t)))*S,(cy+q*math.sin(math.radians(t)))*S)
    def area(d,box,fill):
        (d.rounded_rectangle(box,radius=12*S,fill=fill) if frame else d.rectangle(box,fill=fill))
    def fn(d):
        b=[m*S,(top+m)*S,(200-m)*S-1,(bot-(0 if frame else 0))*S-1]
        lay=Image.new('RGB',(200*S,228*S),W_);L=ImageDraw.Draw(lay)
        if frac>0:L.pieslice([(cx-300)*S,(cy-300)*S,(cx+300)*S,(cy+300)*S],a0,a1,fill=col)
        if 0<frac<1:
            for t in(a0,a1):L.line([P(t,0),P(t,300)],fill=K,width=line*S)
        mask=Image.new('L',lay.size,0);area(ImageDraw.Draw(mask),b,255)
        d.rectangle([0,0,200*S,228*S],fill=strip)
        if frame:d.rounded_rectangle([b[0]-line*S,b[1]-line*S,b[2]+line*S,b[3]+line*S],radius=(12+line)*S,fill=K)
        d._image.paste(lay,(0,0),mask)
        if not frame:
            if bot<228:d.rectangle([0,(bot)*S,200*S,(bot+line)*S-1],fill=K)
            if top>0:d.rectangle([0,(top-line)*S,200*S,top*S-1],fill=K)
        if disc:
            for q,c in((r+line,K),(r,W_)):d.ellipse([(cx-q)*S,(cy-q)*S,(cx+q)*S,(cy+q)*S],fill=c)
    s.vec(fn)
    if gone=='dots': # halftone over the time gone
        px=s.im.load()
        for y in range(top+m,bot-1):
            for x in range(m,200-m):
                if (x-cx)**2+(y-cy)**2>(r+line+2)**2 and (math.degrees(math.atan2(y-cy,x-cx))+90)%360>360*frac+2 and x%4==(y//2%2)*2 and y%2==0 and px[x,y]==W_ and not(x>150 and y<34):px[x,y]=K
    if num:s.text(str(sec),'L60b',100,int(cy)-36,'c')
    else:
        s.fig(n,cx,cy+1,size or r*1.72,fr,side,lw=lw,whead=whead)
        X=197-m;s.text(str(sec),'L26',X-(2 if frame else 0),{'tr':top+m+2,'br':bot-31}[secpos],'r')
    if text=='strip':
        if dots:
            i,tot=dots;w=188//tot
            d=ImageDraw.Draw(s.im)
            for k in range(tot):
                x=6+k*w+(188-w*tot)//2;d.rectangle([x,218,x+w-3,223],outline=ink,fill=ink if k<i else strip)
        o=-5 if dots else 0
        if rest:s.text('Get ready for','24',100,bot-2+o,'c',ink);fitname(s,n,side,100,bot+23+o,c=ink)
        else:fitname(s,n,side,100,bot+14+o,c=ink)
    elif text=='top':
        if rest:s.text('Get ready for','24',100,-3,'c',ink);fitname(s,n,side,100,22,c=ink)
        else:fitname(s,n,side,100,9,c=ink)
    return s
def trio(name,rk={},**o):
    q=dict(o);q.update(rk)
    if 'dots' in o:q['dots']=(5,12);o['dots']=(4,12)
    return [(N('Push-ups',.7,21,**o),name),(N('Lunges',.4,12,fr=1,**o),'work'),(N('Side plank',.6,6,True,'left',**q),'rest')]
T=[trio('V1 As in your screenshot'),trio('V2 Bold outlines',line=4,r=68,bot=158),
 trio('V3 Halftone dots for the time gone',gone='dots'),trio('V4 Name on top',top=68,bot=228,text='top',secpos='br'),
 trio('V5 Rounded frame',frame=True,bot=162,r=66),trio('V6 With a bar for the 12 exercises',dots=1),
 trio('V7 White head, thinner lines',lw=6.5,whead=True),trio('V8 Black strip only while resting',rk=dict(strip=K,ink=W_))]
if __name__=='__main__':
    sheet([T[i]+T[i+1] for i in range(0,8,2)],O+'9-white-strip-variations.png','Eight variations on the white-strip layout (Pebble Time 2)',sub='The colour starts full and empties counterclockwise. Left to right in each: work, work, rest.')
    n='Lunges';f=.6
    def r3(n,sd=None,fr=1): # text above, figure, name below
        s=N(n,f,6,True,sd,fr,top=30,bot=184,r=69,text='');s.text('Get ready for','28',100,-5,'c');fitname(s,n,sd,100,188);return s
    def r4(n,sd=None,fr=1): # big seconds, figure beside the name
        s=N(n,f,6,True,sd,fr,bot=126,r=54,num=True,text='')
        s.fig(n,46,178,86,fr,sd);s.text('Get ready for','18',92,128)
        s.wrap(label(n,sd),'28b' if max(font('28b').width(w) for w in n.split())<104 else '24b',92,146,106,26,'l');return s
    def r5(n,sd=None,fr=1): # taller strip, two-line names in full size
        s=N(n,f,6,True,sd,fr,bot=138,r=62,text='');s.text('Get ready for','24',100,136,'c')
        t=label(n,sd);two=font('28b').width(t)>194;s.wrap(t,'28b',100,160 if two else 172,194,29);return s
    R=[(lambda n,sd=None,fr=1:N(n,f,6,True,sd,fr),'R1 Same layout as work'),(lambda n,sd=None,fr=1:N(n,f,6,True,sd,fr,strip=K,ink=W_),'R2 Black strip'),
       (r3,'R3 “Get ready for” on top,\nname below'),(r4,'R4 Big seconds,\nfigure beside the name'),(r5,'R5 Taller strip')]
    sheet([[(g(n),c) for g,c in R],[(g('Deadlift, curl, press','left',1),'long name') for g,c in R]],O+'10-get-ready.png','Five ways to show the next exercise while resting',sub='Top: a short name. Bottom: the longest kind, with a side.')
    fr=[];du=[]
    def add(s,ms):fr.append(s.out(2).convert('RGBA'));du.append(ms)
    for t in range(30,0,-1):add(N('Push-ups',t/30,t,fr=t%2),200)
    for t in range(20,0,-1):add(N('Lunges',t/20,(t+1)//2,True,fr=(t//2)%2),250)
    for t in range(30,22,-1):add(N('Lunges',t/30,t,fr=t%2),400)
    out=[]
    for i in fr:
        b=Image.new('RGB',i.size,(236,236,232));b.paste(i,(0,0),i);out.append(b.quantize(64))
    out[0].save(O+'11-countdown.gif',save_all=True,append_images=out[1:],duration=du,loop=0)
