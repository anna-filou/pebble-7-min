# Every exercise in motion on the watch screen, in the chosen look (P2).
# python3 tools/mockup/moves.py design/mockups    (figures: body.py, exercises.py)
from plain import *
import body
from exercises import M,CLASSIC,ADV
def place(n,side,y0,y1=205,x0=25,x1=175,sx=136,sy=175):
    """Scale and origin for the figure: as large as fits between the name (y0) and the
    bar, without touching the seconds (right of sx, below sy) at any moment."""
    m=M[n];P=[b for i in range(60) for b in body.bounds(m.shapes(m.period*i/60,side=='right'))]
    L=min(b[0] for b in P);T=min(b[1] for b in P);R=max(b[2] for b in P);B=max(b[3] for b in P)
    for z in range(135,60,-1):
        k=z/100
        if (R-L)*k>x1-x0 or (B-T)*k>y1-y0:continue
        for bottom in(y1-2,sy-1):  # standing on the bar, or above the seconds
            if (B-T)*k>bottom-y0:continue
            if bottom<y1-2:bottom-=(bottom-y0-(B-T)*k)/3
            oy=bottom-B*k;ox=100-(L+R)/2*k
            ox-=max([b[2]*k+ox-sx for b in P if b[3]*k+oy>sy]+[0])
            if L*k+ox>=x0:return ox,oy,k
    raise SystemExit('no room for '+n)
NOW={};_pl={}
def fig(s,n,cx,cy,size,fr=0,side=None,**o):  # Z calls this where the old figure was drawn
    y0=2*(cy-1)-206+3
    if (n,side,y0) not in _pl:_pl[n,side,y0]=place(n,side,y0)
    sh=M[n].shapes(NOW.get('t',0),side=='right');s.vec(lambda d:body.draw(d,sh,*_pl[n,side,y0],S))
Scr.fig=fig
N,MS=250,60                       # 15 s of film; every exercise fits a whole number of times
def screen(n,i,side=None,secs=30):
    m=M[n];loops=max(1,round(N*MS/1000/m.period));NOW['t']=(i*loops%N)/N*m.period;left=1-i/N
    return Z(n,left,max(1,math.ceil(left*secs)),side=side,line=0,cols=DEEP)
def frame(a):
    items,cols,k,i=a;cw,ch=200*k+16*k,228*k+16*k
    im=Image.new('RGB',(cols*cw,-(-len(items)//cols)*ch),(60,60,64))
    for j,(n,side,secs) in enumerate(items):
        im.paste(screen(n,i,side,secs).im.resize((200*k,228*k),0),((j%cols)*cw+8*k,(j//cols)*ch+8*k))
    return im
def film(pool,items,cols,path,k=2):
    fs=pool.map(frame,[(items,cols,k,i) for i in range(N)],chunksize=8);pal=fs[N//2].quantize(16)
    fs=[f.quantize(palette=pal,dither=0) for f in fs]
    fs[0].save(path,save_all=True,append_images=fs[1:],duration=MS,loop=0)
CL=[(n,None,30) for n in CLASSIC];AD=[(a[0],a[2] if len(a)>2 else None,a[1]) for a in ADV]
if __name__=='__main__':
    from multiprocessing import Pool
    for n in M:print('%-24s %4.1f s'%(n,M[n].period))
    with Pool() as pool:
        if len(sys.argv)>2:      # only some: moves.py out four.gif "Side plank" Squats ...
            film(pool,[(n,None,30) for n in sys.argv[3:]],2,sys.argv[2],3);sys.exit()
        film(pool,CL,3,O+'24-classic-moves.gif');film(pool,AD,3,O+'25-advanced-moves.gif')
