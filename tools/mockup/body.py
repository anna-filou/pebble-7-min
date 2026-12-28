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
def disc(p):
    """A dumbbell in the hand at p, seen from its end."""
    return [('dot',[p],13.6,1,1.5),('dot',[p],13.6,0,0),('dot',[p],4,1,0)]
def kettle(p,a=90):
    """A kettlebell with its handle in the hand at p. a: where the ball is, from there."""
    q=lambda x,y:(p[0]+y*cos(a)-x*sin(a),p[1]+y*sin(a)+x*cos(a))
    loop=('line',[q(-5.6,11),q(-4.6,2.6),q(4.6,2.6),q(5.6,11)],3.2);ball=('dot',[q(0,16)],16.4)
    return [(*loop,1,1.5),(*ball,1,1.5),(*loop,0,0),(*ball,0,0)]
def band(p,q,past=3.6,w=6.6):
    """An exercise band (a loop) around two legs or in two hands, at p and q: two strands. past: how far it goes on after them."""
    d=max(.1,math.dist(p,q));x,y=(q[0]-p[0])/d*past,(q[1]-p[1])/d*past
    s=[(p[0]-x,p[1]-y),(q[0]+x,q[1]+y)];return [('line',s,w,1,1.2),('line',s,w,0,0),('line',s,w-3.8,1,0)]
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
    in front of the body. extra(joints, seconds): more to draw, (shapes under, shapes on top), and maybe
    a third: shapes between the arms, from the side. through: from the side, the arms and what they
    hold (that third) go between the legs: the near leg is in front of them."""
    def __init__(s,keys,modes='aapp',elbow=1,knee=1,front=False,hands=None,props=(),plain=False,bent=False,behind=False,over=False,extra=None,through=False):
        s.modes,s.front,s.hands,s.props,s.plain=modes,front,hands,props,plain
        s.bent,s.behind,s.over,s.extra,s.through=bent,behind,over,extra,through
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
            if s.hands in('d','e'):o.extend(disc(p))
            if s.hands=='b':
                L(((p[0]-8,p[1]),(p[0]+8,p[1])),4.5)
                for d in(-9,9):o.append(('box',[(p[0]+d-2.2,p[1]-6),(p[0]+d+2.2,p[1]+6)],0,0,0))
        o+=[(k,list(p),w,c,0) for k,p,w,c in s.props]
        under,top,*between=s.extra(J,t%s.period) if s.extra else ((),())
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
            if s.through:
                L(J['fl'],WL);L(J['na'],WA,1,1.6);L(J['na'],WA)
                for q in between:o+=q
                L(J['nl'],WL,1,1.4)
            if not same('nl','fl'):L(J['fl'],WL);L(J['nl'],WL,1,1.4)
            o.append(('taper',J['back'],(WH,WT),0,0))
            if s.over:L(J['nl'],WL,1,1.4)
            L(J['nl'],WL)
            head=[('dot',[J['head']],2*HEAD,1,1.6),('dot',[J['head']],2*HEAD,0,0)]
            if s.behind:L(J['na'],WA,1,1.6);L(J['na'],WA)
            o+=head
            if s.through:               # the upper arm is still in front of the body
                a,b,c=J['na'];b2=(b[0]+(c[0]-b[0])*.3,b[1]+(c[1]-b[1])*.3)
                L((a,b),WA,1,1.6);L((a,b,b2),WA);return s.finish(o,top,mirror)
            for q in between:o+=q
            if not s.plain and not s.behind:L(J['na'],WA,1,1.6);L(J['na'],WA);bell(J['na'][2])
        return s.finish(o,top,mirror)
    def finish(s,o,top,mirror):
        o+=top
        if mirror:o=[(k,[(100-x,y) for x,y in p],w,c,e) for k,p,w,c,e in o]
        return o
class Traced(Move):
    """An exercise traced from photos of a person: bones seen from an angle look shorter.
    keys: dicts of points, all with the same names. Q head, N neck, H hip; S and s the near and
    the far shoulder, P and p the hips (if left out: N and H); E A, e a elbow and hand; K F X,
    k f x knee, ankle and toes (X left out: no foot). Then t and hold, as in K, and order: the
    parts from back to front (B body, Q head, A a arms, L l legs, or T t only the thigh and C c only
    the calf and foot; S the shoulders again, for an arm that comes from behind them), with ! for a white edge (a thigh's edge shows only when the knee bends). It
    lasts until the next key that has one. to: turns a point of the photo into one of the drawing.
    bells: a dumbbell in each hand; or, with a point Z in the keys, one kettlebell in both, its ball towards Z
    (or, with bells='ball', the hands on the ball and the handle on the other side). Without
    W or w, Z in order draws it.
    W or w in order: a body that turns, as wide as from the side: both arms, with the near or the far one in front, and one
    dumbbell in both hands; V or v before the body: the other arm, which is behind the body when that is seen from the side.
    top(points): more to draw, on top, or where G is in order.
    What is in front may change while the hips are side by side (8 apart): then no edges show it."""
    def __init__(s,keys,to=lambda x,y:(x,y),body=(WH,WT),foot=7,bells=False,top=None):
        s.names=[n for n in 'QNHSsPpEAeaKFXkfxZ' if n in keys[0]];s.to,s.body,s.foot,s.bells,s.top=to,body,foot,bells,top
        keys=[{'hold':0,**k} for k in keys];s.orders=[];now=0
        for k in keys:
            if 'order' in k:s.orders.append((now,k['order'].split()))
            now+=k['hold']+k['t']
        s.turns=any(n in 'Ww' for a,r in s.orders for n in r)
        Move.__init__(s,keys)
    def vec(s,k,prev):return [c for n in s.names for c in s.to(*k[n])]
    def shapes(s,t,mirror=False):
        t%=s.period;v=s.values(t);J={n:(v[2*i],v[2*i+1]) for i,n in enumerate(s.names)};o=[]
        def limb(pts,w,e):
            if e:o.append(('line',pts,w,1,1.4))
            o.append(('line',pts,w,0,0))
        N,H=J['N'],J['H'];g=J.get;S,s_,P,p=g('S',N),g('s',N),g('P',H),g('p',H)
        turn=round(3*max(0,1-math.dist(P,p)/8))*1.4/3      # for a body that turns (W, w): no edge while the hips are side by side
        both=((J['A'][0]+J['a'][0])/2,(J['A'][1]+J['a'][1])/2) if 'a' in J else None
        bell=lambda:kettle(add(both,ang(J['Z'],both),14*(s.bells=='ball')),ang(both,J['Z'])) if 'Z' in J else disc(both)
        for q in [r for a,r in s.orders if a<=t][-1]:
            e,n=q[0]=='!',q[-1]
            if n=='Z':o+=bell();continue
            if n=='G':o+=s.top(J);continue
            if n in 'WwVv':
                arms=[[J['S'],J['E'],J['A']],[J['s'],J['e'],J['a']]]          # the far one, the near one
                if n in 'WV':arms.reverse()
                if n in 'Vv':limb(arms[0],WA,True);continue
                if turn<1.4:o.append(('line',arms[0],WA,1,1.4-turn))
                o.append(('line',arms[1],WA,1,1.4))
                if turn<1.4:o.append(('line',arms[0],WA,0,0))
                if turn:o.append(('line',arms[1],WA,1,turn))
                o.append(('line',arms[1],WA,0,0))
                if s.bells:o+=bell()
                continue
            if n=='Q':
                if e:o.append(('dot',[J['Q']],2*HEAD,1,1.6))
                o.append(('dot',[J['Q']],2*HEAD,0,0))
            elif n=='B':
                if e:
                    o.append(('taper',[H,N],s.body,1,1.4))
                    if 'S' in J:o.append(('line',[S,s_],WA,1,1.4))
                o.append(('taper',[H,N],s.body,0,0))
                if 'P' in J and not s.turns:d=math.dist(P,p)/5.4;u=((p[0]-P[0])/d,(p[1]-P[1])/d);c=[(p[0]+u[0],p[1]+u[1]),(P[0]-u[0],P[1]-u[1])]
                if 'S' in J and not s.turns:o+=[('poly',[S,s_,*(c if 'P' in J else (p,P))],0,0,0),('line',[S,s_],WA,0,0)]
                if 'P' in J:o.append(('line',[P,p],WL,0,0))
            elif n=='S':
                c=[(x+.35*(H[0]-x),y+.35*(H[1]-y)) for x,y in (s_,S)]
                o+=[('dot',[N],s.body[1],0,0),('poly',[S,s_,*c],0,0,0),('line',[S,s_],WA,0,0)]
            elif n in 'Aa':
                limb([S if n=='A' else s_,*(J[i] for i in ('EA' if n=='A' else 'ea'))],WA,e)
                if s.bells and 'Z' not in J:o+=disc(J[n])
            else:
                near=n in 'LTC';a='KFX' if near else 'kfx';leg=[P if near else p,J[a[0]],J[a[1]]]
                leg=[('line',leg[1:] if n in 'Cc' else leg[:2] if n in 'Tt' else leg,WL)]
                if a[2] in J and n not in 'Tt':          # the foot starts a bit nearer to the sole, so the sole is flat
                    (kx,ky),(fx,fy),(tx,ty)=(J[i] for i in a);l=math.hypot(tx-fx,ty-fy);u,v=(ty-fy)/l,(fx-tx)/l
                    if u*(kx-fx)+v*(ky-fy)>0:u,v=-u,-v
                    g_=(WL-s.foot)/2;leg.insert(0,('line',[(fx+u*g_,fy+v*g_),(tx,ty)],s.foot))
                w=1.4
                if s.turns:w=turn
                if n in 'Tt':          # the thigh in front of a calf that is bent backwards: its edge grows with the bend
                    (x,y),(X,Y),(u,v)=(P if near else p,J[a[0]],J[a[1]]);w=round(3*max(0,min(1,(abs((ang((X,Y),(u,v))-ang((x,y),(X,Y))+180)%360-180)-15)/50)))*1.4/3
                if e and w:o+=[(*q,1,w) for q in leg]
                o+=[(*q,0,0) for q in leg]
        if s.top and 'G' not in [r for a,r in s.orders if a<=t][-1]:o+=s.top(J)
        return [(k,[(100-x,y) for x,y in q],w,c,e) for k,q,w,c,e in o] if mirror else o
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
