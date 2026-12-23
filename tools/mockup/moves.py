# The exercises in motion, in the chosen look (P2). Each exercise is a loop of key
# poses; the joints glide from one to the next, as they will on the watch.
# python3 tools/mockup/moves.py design/mockups
from plain import *
import copy
def near(q):  # arms that all but overlap become one, or a white sliver shows between them
    q=copy.deepcopy(q)
    if all(math.dist(a,b)<6 for a,b in zip(q['a1'],q['a2'])):q['a2']=q['a1']
    return q
def swap(q):q=dict(q);q['a1'],q['a2']=q['a2'],q['a1'];return q
f=copy.deepcopy(F);M={k:[near(q) for q in v] for k,v in f.items()}
up,down=M['Push-ups']
M['Push-up and rotation']=[up,down,up,M['Push-up and rotation'][1]]
pl,row1,crouch,jump=M['Push-up, row, burpee']
low=dict(down,hands='d',a1=((38,60),(24,73)),a2=((38,60),(24,73)))
M['Push-up, row, burpee']=[pl,low,pl,row1,crouch,jump]
st,hinge,curl,press=M['Deadlift, curl, press'];M['Deadlift, curl, press']=[st,hinge,st,curl,press,curl]
a,b,c=M['Lunge, triceps press'];M['Lunge, triceps press']=[a,b,a,c,a,mir(b),a,c]
h,r=M['Bent-over row'];M['Bent-over row']=[h,r,h,swap(r)]
l,p0=M['Plank with arm lift'];l=dict(l,a1=p0['a1'],a2=l['a2'],head=p0['head'],neck=p0['neck'],hip=p0['hip'],l1=p0['l1'],l2=p0['l2']);M['Plank with arm lift']=[p0,l,p0,swap(l)]
# Poses adjusted after seeing them move.
M['Crunches']=[dict(q,a1=a,a2=a) for q,a in zip(M['Crunches'],(((21,53),(10,56)),((42,43),(31,36))))]
g0,g1=M['Step-ups'];g1=dict(g1,a1=((80,30),(87,40)),a2=((64,30),(61,43)))
gm=dict(g1,head=(58,11),neck=(58,22),hip=(59,49),a1=((68,33),(75,41)),a2=((49,33),(46,45)),l1=((71,59),(66,73)),l2=((54,67),(44,78)))
M['Step-ups']=[g0,gm,g1,gm]
p0=M['Plank with arm lift'][0];l=dict(p0,a2=((17,29),(2,25)));M['Plank with arm lift']=[p0,l,p0,dict(p0,a1=l['a2'],a2=p0['a1'])]
def flip(q):  # mirrored, with left and right kept, for front views
    q=mir(q);q['a1'],q['a2'],q['l1'],q['l2']=q['a2'],q['a1'],q['l2'],q['l1'];return q
a=dict(a,a1=((36,41),(28,28)),a2=((64,41),(72,28)));b=dict(b,a1=((25,58),(17,45)),a2=((51,58),(59,45)));c=dict(c,a1=((35,27),(29,10)),a2=((65,27),(71,10)))
M['Lunge, triceps press']=[a,b,a,c,a,flip(b),a,c]
M['Push-up, row, burpee'][-1]=dict(jump,props=(('disc',((20,85),)),))
press=dict(press,a1=((40,24),(38,9)),a2=((40,24),(38,9)));M['Deadlift, curl, press'][4]=press
TW,HOLD=4,2  # in-between steps, steps held
def mix(p,q,t):
    t=t*t*(3-2*t);g=lambda a,b:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);o=dict(q if t>.5 else p)
    for k in('head','neck','hip'):o[k]=g(p[k],q[k])
    for k in('a1','a2','l1','l2'):o[k]=tuple(g(x,y) for x,y in zip(p[k],q[k]))
    return o
def at(n,i):
    ks=M[n];j,s=divmod(i%(len(ks)*(TW+HOLD)),TW+HOLD);p=ks[j];q=ks[(j+1)%len(ks)]
    return p if s<HOLD else mix(p,q,(s-HOLD+1)/(TW+1))
N=144;MS=90  # every loop length divides 144
def points(n,side):  # everything the exercise touches in its loop: x, y, radius (100-unit grid)
    for q in M[n]:
        if side=='right':q=mir(q)
        yield (*q['head'],11)
        for t in(q['neck'],q['hip'],*q['a1'],*q['a2'],*q['l1'],*q['l2']):yield (*t,4)
        for t in(q['a1'][1],q['a2'][1]):
            if q['hands']=='d':yield (*t,12)
            if q['hands']=='b':yield (t[0]-11,t[1],5);yield (t[0]+11,t[1],5)
        for k,ps in q['props']:
            for t in ps:yield (*t,10 if k=='disc' else 2)
def place(n,side,y0,y1=205,x0=25,x1=175,sx=136,sy=175):
    """Size and centre for the figure: as large as fits between the name (y0) and the
    bar, without touching the seconds (right of sx, below sy) at any moment."""
    P=list(points(n,side));L=min(x-r for x,y,r in P);R=max(x+r for x,y,r in P);T=min(y-r for x,y,r in P);B=max(y+r for x,y,r in P)
    best=None
    for z in range(140,60,-1):
        k=z/100
        if (R-L)*k>x1-x0 or (B-T)*k>y1-y0:continue
        for bottom in(y1-2,sy-1):  # standing on the bar, or above the seconds
            if (B-T)*k>bottom-y0:continue
            if bottom<y1-2:bottom-=(bottom-y0-(B-T)*k)/3
            oy=bottom-B*k;ox=100-(L+R)/2*k
            over=max([x*k+r*k+ox-sx for x,y,r in P if (y+r)*k+oy>sy] or [0]);ox-=max(0,over)
            if L*k+ox>=x0:return z,50*k+ox,50*k+oy
    raise SystemExit('no room for '+n)
_fig=Scr.fig
def placed(s,n,cx,cy,size,fr=0,side=None,**o):
    if s.w==Wd:size,cx,cy=place(n,side,2*(cy-1)-206)
    _fig(s,n,cx,cy,size,fr,side,**o)
Scr.fig=placed
def screen(n,i,side=None,secs=30):
    F[n]=[at(n,i)];left=1-i/N
    return Z(n,left,max(1,math.ceil(left*secs)),side=side,line=0,cols=DEEP)
def grid(items,cols,path,k=2,frames=range(N)):
    fs=[];cw,ch=200*k+16*k,228*k+16*k;rows=-(-len(items)//cols)
    pal=None
    for i in frames:
        im=Image.new('RGB',(cols*cw,rows*ch),(60,60,64))
        for j,(n,side,secs) in enumerate(items):
            im.paste(screen(n,i,side,secs).im.resize((200*k,228*k),0),((j%cols)*cw+8*k,(j//cols)*ch+8*k))
        pal=pal or im.quantize(32);fs.append(im.quantize(palette=pal,dither=0))
    if path:fs[0].save(path,save_all=True,append_images=fs[1:],duration=MS,loop=0)
    return fs
CL=[(n,None,30) for n in CLASSIC];AD=[(a[0],a[2] if len(a)>2 else None,a[1]) for a in ADV]
if __name__=='__main__':
    if len(sys.argv)>2:  # a check sheet: a few moments of every exercise
        for nm,it in(('c',CL),('a',AD)):
            W=Image.new('RGB',(9*150,len(it)*114),W_)
            for j,(n,side,_) in enumerate(it):
                L=len(M[n])*6
                for x in range(9):
                    F[n]=[at(n,round(x*L/9))];s=Scr(150,112);s.fig(n,75,56,106,0,side);W.paste(s.im,(x*150,j*114))
            W.save(sys.argv[2]+nm+'.png')
    else:
        from multiprocessing import Process
        for a in((CL,3,O+'24-classic-moves.gif'),(AD,3,O+'25-advanced-moves.gif')):Process(target=grid,args=a).start()
