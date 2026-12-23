# Round 6: the countdown as a thick bar at the bottom only.
# python3 tools/mockup/bar.py design/mockups
from square import *
def U(n,frac,sec,rest=False,side=None,fr=0,t=40,line=2,style='plain',secs='panel',cols=(ORG,BLU)):
    """t = thickness of the bar. It starts full and empties towards the left."""
    s=Scr(Wd,H);col=cols[1] if rest else cols[0];nm=label(n,side);d=ImageDraw.Draw(s.im);y=H-t
    def rc(b,f):
        if b[2]>b[0] and b[3]>b[1]:d.rectangle([b[0],b[1],b[2]-1,b[3]-1],fill=f)
    if style in('plain','name'):
        w=round(Wd*frac);rc((0,y,w,H),col);rc((0,y-line,Wd,y),K)
        # no edge line where it would run through the name or the seconds
        if 0<w<Wd and style!='name' and not(secs=='bar' and w>190-font('L42').width(str(sec))):rc((w,y,w+line,H),K)
    elif style=='inset':
        a,b,c,e=6,y,Wd-6,H-6;rc((a,b,c,e),K);rc((a+3,b+3,c-3,e-3),W_);w=round((c-a-10)*frac);rc((a+5,b+5,a+5+w,e-5),col)
        if frac<1:rc((a+5+w,b+3,a+7+w,e-3),K)
    else:  # blocks in columns: the right column goes first, from the top
        rows=3 if style=='30' else 1;left=math.ceil(frac*10*rows-1e-6);h=(t-2)/rows
        for i in range(left):
            c=i//rows;r=rows-1-i%rows;b=(c*20,round(y+r*h),c*20+20,round(y+(r+1)*h))
            rc((b[0]+1,b[1]+1,b[2]-1,b[3]-1),K);rc((b[0]+3,b[1]+3,b[2]-3,b[3]-3),col)
    k='28b' if font('28b').width(nm)<=194 else '24b'
    if style=='name':
        if rest:s.text('Get ready for','24',100,y-2,'c');s.text(nm,k,100,y+22+(k=='24b')*2,'c')
        else:s.text(nm,k,100,y+13,'c')
        y0,y1=4,y-line
    else:
        if rest:s.text('Get ready for','24',100,-2,'c')
        s.text(nm,k,100,(22 if rest else 6)+(k=='24b')*2,'c');y0,y1=(56 if rest else 42),y-line
    s.fig(n,100,(y0+y1)/2+1,min((y1-y0)*1.04,150),fr,side)
    if secs=='bar':
        f='L42' if t>50 else 'L36';hh=int(f[1:]);s.text(str(sec),f,194,y+(t-hh)//2-2,'r')
    else:s.text(str(sec),'L26',196,(4 if style=='name' else y-line-31),'r')
    return s
def row(name,**o):
    return [(U('Push-ups',.7,21,**o),name),(U('Lunges',.4,12,fr=1,**o),'work'),(U('Side plank',.6,6,True,'left',**o),'rest'),(U('Deadlift, curl, press',.8,8,True,'left',1,**o),'rest, longest name')]
if __name__=='__main__':
    sub='Starts full and empties towards the left. All corners square.'
    sheet([row('T1 Plain bar'),row('T2 Extra thick, big seconds in the bar',t=54,secs='bar'),row('T3 Framed bar',style='inset',t=44)],O+'18-bottom-bar-1.png','Bar at the bottom, 1 of 2 (Pebble Time 2)',sub=sub)
    sheet([row('T4 10 blocks: one every 3 seconds\n(one a second while resting)',style='10'),row('T5 30 blocks: one every second\n(3 a second while resting)',style='30',t=50),row('T6 The bar holds the name',style='name',t=62)],O+'19-bottom-bar-2.png','Bar at the bottom, 2 of 2 (Pebble Time 2)',sub=sub)
    for nm,o in(('20-bottom-bar.gif',dict(t=54,secs='bar')),('21-bottom-blocks.gif',dict(style='30',t=50))):
        fs=[];du=[]
        def add(s,ms):fs.append(s.out(2).convert('RGB').quantize(64));du.append(ms)
        for t in range(30,0,-1):add(U('Push-ups',t/30,t,fr=t%2,**o),200)
        for t in range(20,0,-1):add(U('Lunges',t/20,(t+1)//2,True,fr=(t//2)%2,**o),250)
        for t in range(30,22,-1):add(U('Lunges',t/30,t,fr=t%2,**o),400)
        fs[0].save(O+nm,save_all=True,append_images=fs[1:],duration=du,loop=0)
