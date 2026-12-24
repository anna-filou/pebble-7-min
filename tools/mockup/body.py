# The figures: thick limbs, a real torso, and white lines where a limb crosses the body.
# A pose is a hip position, the torso's direction and four limbs. Bones keep their length:
# hands and feet that stand on the floor stay there, and knees and elbows follow.
# Units: a standing person is about 104 high, and the floor is y = 95.
# Angles in degrees: 0 right, 90 down, 180 left, 270 up.
import math
ARM,FORE,THIGH,SHIN,TORSO,NECK=15,14,20,20,29,19.5
HEAD=9.8;WA,WL,WT,WH=9.2,11.4,18,12.6     # head radius; widths of arm, leg, and torso at the
                                   # shoulders and at the hips (seen from the side)
UP4,NECKF=4,14.6                   # from the front, the shoulders are a line: higher, and closer to
                                   # the head, so the gap under the head is the same from every side
FL=89.7;HAND=90.7;DB=88.3          # y of a foot, a hand and a hand with a dumbbell on the floor
cos=lambda a:math.cos(math.radians(a));sin=lambda a:math.sin(math.radians(a))
ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
def add(p,a,l):return (p[0]+l*cos(a),p[1]+l*sin(a))
def reach(base,t,l1,l2,bend):
    """The middle joint for a limb from base to t. bend 1 or -1: which way it folds."""
    d=math.dist(base,t);m=l1+l2-.05
    if d>m:t=(base[0]+(t[0]-base[0])*m/d,base[1]+(t[1]-base[1])*m/d);d=m
    d=max(d,abs(l1-l2)+.5);c=(l1*l1+d*d-l2*l2)/(2*l1*d)
    j=add(base,ang(base,t)+bend*math.degrees(math.acos(max(-1,min(1,c)))),l1);return j,t
LIMBS=('na','fa','nl','fl')        # near arm, far arm, near leg, far leg (front view: left, right)
def K(hip,torso,na,fa,nl,fl,t=.5,hold=0,head=None,curl=0):
    """A key pose. A limb is (x, y): hand or foot there; or ('a', angle, angle) of its two
    bones; or ('v', x, y, x, y): elbow and hand as seen from the shoulder, any length.
    t: seconds to the next pose; hold: seconds it stays. curl: degrees the upper
    back turns from the lower back."""
    return dict(hip=hip,torso=torso,head=torso if head is None else head,na=na,fa=fa,nl=nl,fl=fl,t=t,hold=hold,curl=curl)
def spine(hip,torso,curl):
    """The points of the back, hip to shoulder: four bones that share the curl."""
    if abs(curl)<1:return [hip,add(hip,torso,TORSO)]
    P=[hip]
    for i in range(4):P.append(add(P[-1],torso+curl*i/3,TORSO/4))
    return P
def sides(p,torso,w,up=0):
    """The points w to the left and right of p for a body seen from the front."""
    p=add(p,torso,up);return add(p,torso-90,w),add(p,torso+90,w)
class Move:
    """modes: how a limb travels between poses. p: the hand or foot moves in a straight line,
    a: the bones turn, v: as seen when an arm sweeps towards the viewer.
    From the front: bent: the knees go out to the sides, instead of pointing at the viewer;
    behind: the arms are behind the head. over: a raised leg (from the side, the near leg) is
    in front of the body. extra(joints, seconds): more to draw, (shapes under, shapes on top)."""
    def __init__(s,keys,modes='aapp',elbow=1,knee=1,front=False,hands=None,props=(),plain=False,bent=False,behind=False,over=False,extra=None):
        s.modes,s.front,s.hands,s.props,s.plain=modes,front,hands,props,plain
        s.bent,s.behind,s.over,s.extra=bent,behind,over,extra
        s.bend=(elbow,-elbow if front else elbow,knee,-knee if front else knee)
        T=[];P=[];now=0
        for k in keys:
            v=s.vec(k,P[-1] if P else None);T.append(now);P.append(v)
            if k['hold']:now+=k['hold'];T.append(now);P.append(v)
            now+=k['t']
        s.period=now;T.append(now);P.append(s.vec(keys[0],P[-1]));s.T=T;s.P=P
        n=len(P);s.D=[]
        for i in range(n):     # speed at each pose: 0 where it turns or holds, else flowing through
            a,b=(i-1,i) if i else (n-2,n-1);c,d=(i,i+1) if i<n-1 else (0,1)
            h1=T[b]-T[a];h2=T[d]-T[c];o=[]
            for q in range(len(P[0])):
                u=(P[b][q]-P[a][q])/h1;w=(P[d][q]-P[c][q])/h2
                o.append(0 if u*w<=1e-9 else 3*(h1+h2)/((2*h2+h1)/u+(h2+2*h1)/w))
            s.D.append(o)
    def shoulder(s,p,torso):return add(p,torso,UP4) if s.front else p
    def bases(s,hip,sh,torso):
        if s.front:return (*sides(sh,torso,12,-1),(hip[0]-6.6,hip[1]),(hip[0]+6.6,hip[1]))
        return (sh,sh,hip,hip)
    def vec(s,k,prev):
        o=[*k['hip'],k['torso'],k['head'],k['curl']];sh=s.shoulder(spine(k['hip'],k['torso'],k['curl'])[-1],k['torso'])
        for i,(l,b) in enumerate(zip(LIMBS,s.bases(k['hip'],sh,k['torso']))):
            q=k[l];l1,l2=(ARM,FORE) if i<2 else (THIGH,SHIN)
            if q[0]=='a':j=add(b,q[1],l1);e=add(j,q[2],l2)
            elif q[0]=='v':j=(b[0]+q[1],b[1]+q[2]);e=(b[0]+q[3],b[1]+q[4])
            else:j,e=reach(b,q,l1,l2,s.bend[i])
            m=s.modes[i]
            if m=='p':o+=[*e]
            if m=='v':o+=[j[0]-b[0],j[1]-b[1],e[0]-b[0],e[1]-b[1]]
            if m=='a':
                for a in(ang(b,j),ang(j,e)):
                    if prev:a=prev[len(o)]+(a-prev[len(o)]+180)%360-180
                    o.append(a)
        return o
    def values(s,t):
        """The numbers of the pose at time t (seconds), in the order of vec."""
        t%=s.period;i=max(j for j in range(len(s.T)-1) if s.T[j]<=t);h=s.T[i+1]-s.T[i];u=(t-s.T[i])/h
        A,B,DA,DB_=s.P[i],s.P[i+1],s.D[i],s.D[i+1]
        return [a*(2*u**3-3*u*u+1)+da*h*(u**3-2*u*u+u)+b*(3*u*u-2*u**3)+db*h*(u**3-u*u) for a,b,da,db in zip(A,B,DA,DB_)]
    def at(s,t):
        """The joints at time t (seconds)."""
        v=s.values(t)
        hip=(v[0],v[1]);back=spine(hip,v[2],v[4]);sh=s.shoulder(back[-1],v[2]);J=dict(hip=hip,torso=v[2],sh=sh,back=back,head=add(sh,v[3],NECKF if s.front else NECK));q=5
        for i,(l,b) in enumerate(zip(LIMBS,s.bases(hip,sh,v[2]))):
            l1,l2=(ARM,FORE) if i<2 else (THIGH,SHIN);m=s.modes[i]
            if m=='p':j,e=reach(b,(v[q],v[q+1]),l1,l2,s.bend[i]);q+=2
            if m=='v':j=(b[0]+v[q],b[1]+v[q+1]);e=(b[0]+v[q+2],b[1]+v[q+3]);q+=4
            if m=='a':j=add(b,v[q],l1);e=add(j,v[q+1],l2);q+=2
            if s.front and i>1 and not s.bent:  # a leg seen from the front is straight; one that bends gets shorter
                d=math.dist(b,e);o=max(0,min(4,(34-d)*.4))*(1 if i==3 else -1);j=((b[0]+e[0])/2+o,(b[1]+e[1])/2)
            J[l]=(b,j,e)
        return J
    def shapes(s,t,mirror=False):
        """What to draw, back to front: (kind, points, width, colour 0 black 1 white 2 grey,
        extra pixels of white edge)."""
        J=s.at(t);o=[];L=lambda pts,w,c=0,e=0:o.append(('line',list(pts),w,c,e))
        def bell(p):
            if s.hands in('d','e'):o.append(('dot',[p],13.6,1,1.5));o.append(('dot',[p],13.6,0,0));o.append(('dot',[p],4,1,0))
            if s.hands=='b':
                L(((p[0]-8,p[1]),(p[0]+8,p[1])),4.5)
                for d in(-9,9):o.append(('box',[(p[0]+d-2.2,p[1]-6),(p[0]+d+2.2,p[1]+6)],0,0,0))
        o+=[(k,list(p),w,c,0) for k,p,w,c in s.props]
        under,top=s.extra(J,t%s.period) if s.extra else ((),())
        o+=under
        H,S=J['hip'],J['sh']
        if s.front:
            legs=['nl','fl']
            if s.bent and not s.over:legs.sort(key=lambda l:J[l][2][1])   # the lower foot is closer
            def arms():
                for l in('na','fa'):L(J[l],WA,1,1.5);L(J[l],WA)
            for l in legs:
                if s.bent and not s.over:L(J[l],WL,1,1.4)
                L(J[l],WL)
            (a,b),(d,c)=sides(S,J['torso'],10),((H[0]-12,H[1]+1),(H[0]+12,H[1]+1))
            o.append(('poly',[a,b,c,d],0,0,0))
            if s.behind:arms()
            o.append(('dot',[J['head']],2*HEAD,1,1.6));o.append(('dot',[J['head']],2*HEAD,0,0))
            if s.over:
                for l in legs:          # the edge grows as the knee comes up
                    e=max(0,min(1.4,(THIGH-1-J[l][1][1]+J[l][0][1])/5))
                    if e>.1:L(J[l],WL,1,e);L(J[l],WL)
            if not s.behind:arms()
            L(sides(S,J['torso'],12,-1),WA)
            bell(J['na'][2]);bell(J['fa'][2])
        else:
            same=lambda a,b:all(math.dist(p,q)<1 for p,q in zip(J[a],J[b]))
            if s.plain:                 # both arms behind the body: only their outline shows
                L(J['fa'],WA);L(J['na'],WA)
            elif not same('na','fa'):
                L(J['fa'],WA);bell(J['fa'][2]);o.append(('taper',J['back'],(WH,WT),1,1.4))
            if not same('nl','fl'):L(J['fl'],WL);L(J['nl'],WL,1,1.4)
            o.append(('taper',J['back'],(WH,WT),0,0))
            if s.over:L(J['nl'],WL,1,1.4)
            L(J['nl'],WL)
            head=[('dot',[J['head']],2*HEAD,1,1.6),('dot',[J['head']],2*HEAD,0,0)]
            if s.behind:L(J['na'],WA,1,1.6);L(J['na'],WA)
            o+=head
            if not s.plain and not s.behind:L(J['na'],WA,1,1.6);L(J['na'],WA);bell(J['na'][2])
        o+=top
        if mirror:o=[(k,[(100-x,y) for x,y in p],w,c,e) for k,p,w,c,e in o]
        return o
def K3(hip,lean,la,ra,ll,rl,side=0,turn=0,nod=0,tilt=0,t=.5,hold=0,poles={}):
    """A key pose in space: (forward, up, to the person's left) from a spot on the floor.
    hip: the middle of the hips. lean: degrees the torso leans forward (90: face down, -90: on
    the back); side: to the left; turn: the shoulders turn to the right. nod, tilt: the head,
    forward and to the left of the torso. la, ra, ll, rl: the hands and feet. poles: which way
    an elbow or knee points, if not back and down, or forward and up."""
    d=dict(la=(-1,-.6,.5),ra=(-1,-.6,-.5),ll=(1,1,0),rl=(1,1,0));d.update(poles)
    return dict(n=[*hip,lean,side,turn,nod,tilt,*la,*ra,*ll,*rl,*d['la'],*d['ra'],*d['ll'],*d['rl']],t=t,hold=hold)
def turned(lean,side,turn):
    """The torso's own forward, up and left."""
    f=(cos(lean),-sin(lean),0);u=(sin(lean),cos(lean),0);l=(0,0,1);mix=lambda a,p,b,q:tuple(p*x+q*y for x,y in zip(a,b))
    u,l=mix(u,cos(side),l,sin(side)),mix(l,cos(side),u,-sin(side))
    return mix(f,cos(turn),l,-sin(turn)),u,mix(l,cos(turn),f,sin(turn))
class Solid(Move):
    """An exercise seen from an angle. view: 0 is from the person's left, as in the side views; 90
    from the front, 180 from the right, -90 from behind. above: degrees the viewer looks down.
    x, y: where the spot on the floor is drawn. order: the parts from back to front, or None to
    work it out. lines: the limbs with a white edge where they cross the body. joined: no edge
    between the arms and the shoulders. props: grey posts, (forward, left, height, width)."""
    def __init__(s,keys,view,above=0,x=50,y=95,order=None,lines=('la','ra'),joined=False,props=()):
        s.view,s.above,s.x,s.y,s.order,s.lines,s.joined,s.bars=view,above,x,y,order,lines,joined,props
        Move.__init__(s,keys)
    def vec(s,k,prev):return k['n']
    def flat(s,p):
        """x and y on the screen, and how close to the viewer."""
        X,Y,Z=p;c=X*sin(s.view)+Z*cos(s.view)
        return s.x-X*cos(s.view)+Z*sin(s.view),s.y-Y*cos(s.above)+c*sin(s.above),c*cos(s.above)+Y*sin(s.above)
    def joints(s,t):
        v=s.values(t);hip=v[:3];f,u,l=turned(*v[3:6]);go=lambda p,*w:tuple(p[i]+sum(k*a[i] for k,a in w) for i in range(3))
        sh=go(hip,(TORSO+1,u));hf,hu,hl=turned(v[3]+v[6],v[4]+v[7],0);side=(0,0,1)
        J=dict(hip=hip,sh=sh,head=go(sh,(NECK-2,hu)));b=dict(la=go(sh,(12,l)),ra=go(sh,(-12,l)),ll=go(hip,(6.6,side)),rl=go(hip,(-6.6,side)))
        for i,n in enumerate(('la','ra','ll','rl')):
            e=tuple(v[8+3*i:11+3*i]);p=v[20+3*i:23+3*i];l1,l2=(ARM,FORE) if i<2 else (THIGH,SHIN)
            d=math.dist(b[n],e);w=[(x-y)/d for x,y in zip(e,b[n])];D=min(d,l1+l2-.05);D=max(D,abs(l1-l2)+.5);e=go(b[n],(D,w))
            q=sum(x*y for x,y in zip(p,w));p=[x-q*y for x,y in zip(p,w)];q=math.hypot(*p) or 1
            c=(l1*l1+D*D-l2*l2)/(2*l1*D);J[n]=(b[n],go(b[n],(l1*c,w),(l1*math.sqrt(max(0,1-c*c))/q,p)),e)
        return J
    def shapes(s,t,mirror=False):
        J=s.joints(t);F=lambda p:s.flat(p)[:2];z={}
        o=[('box',[(F((X,h,Z))[0]-w/2,F((X,h,Z))[1]),(F((X,h,Z))[0]+w/2,F((X,0,Z))[1])],0,2,0) for X,Z,h,w in s.bars]
        for n in('la','ra','ll','rl'):z[n]=s.flat(J[n][1])[2]
        mid=[(a+b)/2 for a,b in zip(J['hip'],J['sh'])];z['body']=s.flat(mid)[2];z['head']=s.flat(J['head'])[2]
        order=s.order or sorted(z,key=z.get);seen=set()
        for n in order:
            if n=='body':
                a,b,c,d=[F(p) for p in(J['la'][0],J['ra'][0],J['rl'][0],J['ll'][0])];S,H=F(J['sh']),F(J['hip'])
                sm=lambda p,q,k:tuple(x+(y-x)*k for x,y in zip(p,q));a_,b_=sm(S,a,.8),sm(S,b,.8)
                if seen&{'la','ra','head'}:o.append(('line',[H,S],WT-3,1,1.4));o.append(('line',[a,b],WA,1,1.4))
                o+=[('poly',[a_,b_,c,d],0,0,0),('line',[H,S],WH,0,0),('line',[a,b],WA,0,0),('line',[c,d],WL+1,0,0)]
            elif n=='head':o+=[('dot',[F(J['head'])],2*HEAD,1,1.6),('dot',[F(J['head'])],2*HEAD,0,0)]
            else:
                w=WA if n in('la','ra') else WL;P=[F(p) for p in J[n]]
                if n in s.lines or 'body' not in seen and seen:o.append(('line',P,w,1,1.4))
                o.append(('line',P,w,0,0))
                if s.joined and n in('la','ra') and 'body' in seen:o.append(('line',[P[0],F(J['sh'])],WA,0,0))
            seen.add(n)
        return [(k,[(100-x,y) for x,y in p],w,c,e) for k,p,w,c,e in o] if mirror else o
class Turned:
    """A move seen from the front, on its side on the floor, with the head to the right."""
    def __init__(s,move,x,y):s.move,s.x,s.y,s.period=move,x,y,move.period
    def shapes(s,t,mirror=False):
        o=[(k,[(s.x-(y-HIPY),s.y+x-50) for x,y in p],w,c,e) for k,p,w,c,e in s.move.shapes(t)]
        return [(k,[(100-x,y) for x,y in p],w,c,e) for k,p,w,c,e in o] if mirror else o
HIPY=FL-39.9
def draw(d,sh,ox,oy,k,S):
    """Draws shapes with a PIL ImageDraw at S times the watch's pixels: grid 0,0 at ox,oy, k px a unit."""
    col=((0,0,0),(255,255,255),(170,170,170))
    for kind,pts,w,c,e in sh:
        P=[((ox+x*k)*S,(oy+y*k)*S) for x,y in pts];f=col[c]
        if kind=='taper':          # a line that gets wider from its first to its last point
            R=[((w[0]+(w[1]-w[0])*i/(len(P)-1))*k/2+e)*S for i in range(len(P))]
            for (x,y),q in zip(P,R):d.ellipse([x-q,y-q,x+q,y+q],fill=f)
            for (x,y),(X,Y),q,Q in zip(P,P[1:],R,R[1:]):
                l=math.hypot(X-x,Y-y);u,v=(y-Y)/l,(X-x)/l
                d.polygon([(x+u*q,y+v*q),(X+u*Q,Y+v*Q),(X-u*Q,Y-v*Q),(x-u*q,y-v*q)],fill=f)
            continue
        r=(w*k/2+e)*S
        if kind in('line','dot'):
            if len(P)>1:d.line(P,fill=f,width=round(2*r))
            for x,y in P:d.ellipse([x-r,y-r,x+r,y+r],fill=f)
        elif kind=='poly':d.polygon(P,fill=f)
        else:
            (x0,y0),(x1,y1)=P;x0,x1=sorted((x0,x1));d.rectangle([x0,y0,x1,y1],fill=f)
def bounds(sh):
    """(left, top, right, bottom) of each black or grey shape."""
    for kind,pts,w,c,e in sh:
        if c==1:continue
        r=(max(w) if kind=='taper' else w)/2
        for x,y in pts:yield x-r,y-r,x+r,y+r
