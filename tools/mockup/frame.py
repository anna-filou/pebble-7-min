# Round 4: the countdown as a square frame around the name and the figure.
# python3 tools/mockup/frame.py design/mockups
from variations import *
Wd,H=200,228
def band(frac,t):
    """The part of the frame that is left, clockwise from 12 o'clock, so the empty
    part grows counterclockwise at an even speed. Each outer point has its partner
    on the inner edge, corner to corner, so the cut turns neatly at the corners.
    Returns the shape and the cut line at its moving end."""
    o=[(100,0),(Wd,0),(Wd,H),(0,H),(0,0),(100,0)];n=[(100,t),(Wd-t,t),(Wd-t,H-t),(t,H-t),(t,t),(100,t)]
    left=frac*2*(Wd+H);A=[o[0]];B=[n[0]]
    for a,b,c,d in zip(o,o[1:],n,n[1:]):
        L=abs(a[0]-b[0])+abs(a[1]-b[1]);f=min(1,left/L)
        A.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f));B.append((c[0]+(d[0]-c[0])*f,c[1]+(d[1]-c[1])*f))
        left-=L
        if left<=0:break
    return A+B[::-1],A[-1]+B[-1]
def Q(n,frac,sec,rest=False,side=None,fr=0,t=14,rad=8,circle=False,shapes=False,line=2,cols=(ORG,BLU)):
    s=Scr(Wd,H);col=cols[1] if rest else cols[0];nm=label(n,side);mw=Wd-2*t-12
    big=font('28b').width(nm)<=mw;k='28b' if big or not rest else '24b';lh=28 if k=='28b' else 25
    L=1 if font(k).width(nm)<=mw else 2
    y=t+2;top=y+(25 if rest else 0);oneline=not rest and L==1
    if oneline:top+=8
    ybot=top+L*lh+(16 if oneline else 10)          # where the figure's area starts
    cy=(ybot+H-t)/2;r=min((H-t-ybot)/2-3,64)
    X=lambda b:[b[0]*S,b[1]*S,b[2]*S-1,b[3]*S-1]
    def fn(d):
        poly,cut=band(frac,t+rad/2)
        if shapes:
            a=-90+360*frac;c=(100,114)
            d.pieslice([(c[0]-300)*S,(c[1]-300)*S,(c[0]+300)*S,(c[1]+300)*S],-90,a,fill=col)
            for g in(-90,a):d.line([c[0]*S,c[1]*S,(c[0]+300*math.cos(math.radians(g)))*S,(c[1]+300*math.sin(math.radians(g)))*S],fill=K,width=line*S)
            for z,f in((line,K),(0,W_)):
                d.rounded_rectangle(X((8-z,8-z,192+z,ybot-4+z)),radius=(8+z)*S,fill=f)
                d.ellipse([(100-r-z)*S,(cy+3-r-z)*S,(100+r+z)*S,(cy+3+r+z)*S],fill=f)
            return
        d.polygon([(x*S,y*S) for x,y in poly],fill=col)
        if frac<1:
            for c in(cut,(100,0,100,t+1)):d.line([v*S for v in c],fill=K,width=line*S)
        d.rounded_rectangle(X((t-line,t-line,Wd-t+line,H-t+line)),radius=(rad+line)*S,fill=K)
        d.rounded_rectangle(X((t,t,Wd-t,H-t)),radius=rad*S,fill=W_)
        if circle:
            for z,f in((line,K),(0,W_)):d.ellipse([(100-r-z)*S,(cy-r-z)*S,(100+r+z)*S,(cy+r+z)*S],fill=f)
    s.vec(fn)
    s.fig(n,100,cy+(4 if shapes else 0),r*(1.72 if circle or shapes else (2.15 if t<20 else 1.95)),fr,side)
    if rest:s.text('Get ready for','24',100,y-4,'c')
    s.wrap(nm,k,100,top-5,mw,lh)
    s.text(str(sec),'L26',Wd-t-6 if not shapes else 196,H-(t if not shapes else 0)-31,'r')
    return s
if __name__=='__main__':
    def row(name,**o):
        return [(Q('Push-ups',.7,21,**o),name),(Q('Lunges',.4,12,fr=1,**o),'work'),(Q('Side plank',.6,6,True,'left',**o),'rest'),(Q('Deadlift, curl, press',.85,8,True,'left',1,**o),'rest, longest name')]
    sheet([row('S1 Frame, figure free inside'),row('S2 Thicker frame',t=22),row('S3 Frame, circle kept',circle=True),row('S4 Colour behind everything,\nname and figure on white shapes',shapes=True)],
      O+'12-square-frame.png','The colour goes round everything, text included (Pebble Time 2)',sub='Starts full, empties counterclockwise from the top. In S1 to S3 it moves along the frame at an even speed.')
    out=[];du=[]
    def add(s,ms):
        i=s.out(2);b=Image.new('RGB',i.size,(236,236,232));b.paste(i,(0,0),i);out.append(b.quantize(64));du.append(ms)
    for t in range(30,0,-1):add(Q('Push-ups',t/30,t,fr=t%2),200)
    for t in range(20,0,-1):add(Q('Lunges',t/20,(t+1)//2,True,fr=(t//2)%2),250)
    for t in range(30,22,-1):add(Q('Lunges',t/30,t,fr=t%2),400)
    out[0].save(O+'13-square-countdown.gif',save_all=True,append_images=out[1:],duration=du,loop=0)
