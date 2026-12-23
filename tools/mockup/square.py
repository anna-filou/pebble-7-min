# Round 5: the thick frame with square corners only.
# python3 tools/mockup/square.py design/mockups
from variations import *
Wd,H=200,228
def out(s,k,corner=True):  # square screen corners in these sheets, too
    im=s.im.resize((s.w*k,s.h*k),0);o=Image.new('RGBA',(im.width+8*k,im.height+8*k),(60,60,64,255));o.paste(im,(4*k,4*k));return o
Scr.out=out
def band(frac,t):
    """What is left of the frame as rectangles, clockwise from 12 o'clock, each side
    owning one corner, so the cut is always straight. Also the line at the moving end."""
    sides=((Wd/2,lambda d:((100,0,100+d,t),(100+d,0,100+d,t))),(H-t,lambda d:((Wd-t,t,Wd,t+d),(Wd-t,t+d,Wd,t+d))),
      (Wd-t,lambda d:((Wd-t-d,H-t,Wd-t,H),(Wd-t-d,H-t,Wd-t-d,H))),(H-t,lambda d:((0,H-t-d,t,H-t),(0,H-t-d,t,H-t-d))),
      (Wd/2-t,lambda d:((t,0,t+d,t),(t+d,0,t+d,t))))
    left=round(frac*sum(a for a,_ in sides));R=[];cut=None
    for L,f in sides:
        d=min(left,L)
        if d<=0:break
        r,cut=f(d);R.append(r);left-=L
    return R,cut
def blocks():  # 30 blocks, clockwise from 12 o'clock: 8 across, 9 down
    xs=[round(i*Wd/8) for i in range(9)];ys=[round(i*H/9) for i in range(10)]
    c=[(i,0) for i in range(4,8)]+[(7,j) for j in range(1,9)]+[(i,8) for i in range(6,-1,-1)]+[(0,j) for j in range(7,-1,-1)]+[(i,0) for i in range(1,4)]
    return [(xs[i],ys[j],xs[i+1],ys[j+1]) for i,j in c]
def Z(n,frac,sec,rest=False,side=None,fr=0,t=22,line=2,gone='white',style='',secs='panel',cols=(ORG,BLU)):
    s=Scr(Wd,H);col=cols[1] if rest else cols[0];nm=label(n,side)
    if style=='blocks':t=25
    d=ImageDraw.Draw(s.im)          # no antialiasing: everything is straight
    def rc(b,f):
        if b[2]>b[0] and b[3]>b[1]:d.rectangle([b[0],b[1],b[2]-1,b[3]-1],fill=f)
    if gone=='tint':rc((0,0,Wd,H),PASTEL[col])
    if gone=='dots':
        for y in range(0,H,2):
            for x in range((y//2%2)*2,Wd,4):s.im.putpixel((x,y),K)
    if style=='blocks':
        B=blocks()
        for b in B[:math.ceil(frac*30-1e-6)]:rc((b[0]+1,b[1]+1,b[2]-1,b[3]-1),K);rc((b[0]+3,b[1]+3,b[2]-3,b[3]-3),col)
        rc((t,t,Wd-t,H-t),W_)
    else:
        R,cut=band(frac,t);h=line/2
        for b in R:rc(b,col)
        if line and frac<1:
            for c in(cut,(100,0,100,t)):
                if c:rc((c[0]-h,c[1],c[2]+h,c[3]) if c[0]==c[2] else (c[0],c[1]-h,c[2],c[3]+h),K)
        rc((t-line,t-line,Wd-t+line,H-t+line),K);rc((t,t,Wd-t,H-t),W_)
    mw=Wd-2*t-6;f1=font('28b').width(nm)<=mw;k='28b' if f1 or not rest else '24b';L=1 if font(k).width(nm)<=mw else 2;lh=28 if k=='28b' else 24
    if style=='bar':                # a bar for the name, like V4
        yb=t+(58 if L==1 else 78 if rest else 66)
        rc((t,yb,Wd-t,yb+line),K)
        if rest:s.text('Get ready for','24',100,t-3,'c');s.wrap(nm,k,100,t+(22 if L==1 else 23),mw,lh)
        else:s.wrap(nm,k,100,t+(10 if L==1 else 0),mw,lh)
        y0=yb+line
    else:
        y=t+(22 if rest else 5)
        if rest:s.text('Get ready for','24',100,t-3,'c')
        s.wrap(nm,k,100,y,mw,lh);y0=y+L*lh+8
    y1=H-t;size=min((y1-y0)*1.02,(Wd-2*t)*1.0,136);s.fig(n,100,(y0+y1)/2+1,size,fr,side)
    if secs=='panel':s.text(str(sec),'L26',Wd-t-5,H-t-31,'r')
    else:                           # in the frame, bottom middle, on a white box
        w=font('L20').width(str(sec));s.text(str(sec),'L20',100,H-t+(t-20)//2-1,'c')
    return s
def row(name,**o):
    return [(Z('Push-ups',.7,21,**o),name),(Z('Lunges',.4,12,fr=1,**o),'work'),(Z('Side plank',.6,6,True,'left',**o),'rest'),(Z('Deadlift, curl, press',.8,8,True,'left',1,**o),'rest, longest name')]
if __name__=='__main__':
    sub='All corners square. Starts full, empties counterclockwise from the top.'
    sheet([row('Q1 Your pick, square'),row('Q2 Bold lines',line=4),row('Q3 Slimmer frame, more room',t=16),row('Q4 Name in its own bar',style='bar')],O+'14-square-1.png','Square corners, 1 of 2: shape and lines (Pebble Time 2)',sub=sub)
    sheet([row('Q5 30 blocks: one goes every second\n(3 a second while resting)',style='blocks'),row('Q6 Dots for the time gone',gone='dots'),row('Q7 No lines, pale tint for the time gone',gone='tint',line=0),row('Q8 Seconds in the frame',secs='frame')],O+'15-square-2.png','Square corners, 2 of 2: how the time shows (Pebble Time 2)',sub=sub)
    for nm,o in(('16-square-lines.gif',{}),('17-square-blocks.gif',dict(style='blocks'))):
        fs=[];du=[]
        def add(s,ms):fs.append(s.out(2).convert('RGB').quantize(64));du.append(ms)
        for t in range(30,0,-1):add(Z('Push-ups',t/30,t,fr=t%2,**o),200)
        for t in range(20,0,-1):add(Z('Lunges',t/20,(t+1)//2,True,fr=(t//2)%2,**o),250)
        for t in range(30,22,-1):add(Z('Lunges',t/30,t,fr=t%2,**o),400)
        fs[0].save(O+nm,save_all=True,append_images=fs[1:],duration=du,loop=0)
