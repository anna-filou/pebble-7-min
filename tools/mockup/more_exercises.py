# The exercises that only Work It's random workouts have, as key poses for body.py, in the order
# of design/exercises.md. The ones that are also in 7 Min Workout or 7-Minute Advanced are in
# exercises.py.
#
# An exercise with two sides is drawn for the left. From the front, the left is on the left of
# the screen, as in a mirror. From the side, the figure faces left, so its left arm and leg are near.
# Traced ones follow photos of people (frames of the exercise videos on sworkit.com, 960x540): their
# points are where the joints are in the photo, a bit moved where our thicker limbs need room.
from exercises import *
def photo(k,x,y,flip=False):
    """For Traced: k units a pixel; x of the photo is in the middle, and y is on the floor."""
    return lambda X,Y:(50+(X-x)*k*(-1 if flip else 1),95+(Y-y)*k)
def at(ox,oy,**k):
    """A key pose with points measured from (ox, oy) in the photo."""
    return {n:(v[0]+ox,v[1]+oy) if isinstance(v,tuple) else v for n,v in k.items()}
def mirrored(k,x):
    """The same key pose to the other side, mirrored at x: near and far change places."""
    f=lambda n:n if n in 'QNH' else n.swapcase()
    out={f(n):(2*x-v[0],v[1]) for n,v in k.items() if isinstance(v,tuple)}
    return {**k,**out,**({'order':''.join(c.swapcase() if c in 'aAlLtTcC' else c for c in k['order'])} if 'order' in k else {})}
# The front view as points, for Traced: poses where the arms go around the head.
FR=dict(Q=(50,2.2),N=(50,27),H=(50,47),S=(38,17.8),s=(62,17.8),P=(43.4,HY),p=(56.6,HY),K=(43,70),F=(42.6,FL),k=(57,70),f=(57.4,FL))
OVERHEAD=dict(E=(30,1),A=(46.8,-19),e=(70,1),a=(53.2,-19))    # hands together over the head
def T(turn,x,y,X,Y):
    """An arm or leg as seen from the front ('v'), turned with a body that leans over."""
    c,s_=cos(turn),sin(turn);return ('v',x*c-y*s_,x*s_+y*c,X*c-Y*s_,X*s_+Y*c)
flip=lambda q:('v',-q[1],q[2],-q[3],q[4])                   # the same limb on the other side
still=lambda *a,**o:K(*a,1,**o)
DOWN=('a',96,88)                                            # an arm that hangs, from the side
def line(a,b,w=0,c=0):return ('line',[a,b],w or WA,c,0)
def both(keys):return keys+[swap(q) for q in keys]          # and then the other side, seen from the side

# --- Upper body
TAP=('v',-7,13,-9.5,1)                                      # the hand at the other shoulder
def taps(o):return [pl(*o(DN),t=.2,hold=.1),pl(*o(('v',-8,13,-15,16)),t=.16),pl(*o(TAP),t=.18,hold=.22),pl(*o(('v',-8,13,-15,16)),t=.16)]
M['Shoulder taps']=Move(taps(lambda a:(a,DN))+taps(lambda a:(DN,a)),'vvpp')
to=photo(.19,450,512)
i0=at(160,60,Q=(520,-38),N=(525,63),H=(525,215),K=(525,320),F=(525,425),E=(516,140),A=(505,212),t=.45,hold=.15,order='L B !Q !A')
i1=at(160,60,Q=(315,345),N=(408,300),H=(520,215),K=(526,320),F=(525,425),E=(400,365),A=(395,430),t=.35)
i2=at(160,60,Q=(243,318),N=(345,300),H=(465,224),K=(500,322),F=(525,425),E=(322,365),A=(300,430),t=.35)
i3=at(160,60,Q=(152,305),N=(255,300),H=(395,262),K=(462,342),F=(525,425),E=(222,365),A=(195,430),t=.35)
i4=at(160,60,Q=(85,280),N=(185,300),H=(328,348),K=(428,388),F=(525,425),E=(186,365),A=(183,430),t=.35,hold=.3)
M['Inchworms']=Traced([i0,i1,i2,i3,i4,i3,i2,i1],to)
def toes(J,t):
    """Short feet, toes down: they show that it lies on its front."""
    k,a=J['nl'][1:];s=math.degrees(math.atan2(k[1]-a[1],a[0]-k[0]));q=math.radians(20+55*max(0,min(1,(s+1)/20)))
    return [('line',[a,(a[0]+8.5*math.cos(q),a[1]+8.5*math.sin(q))],8,0,0)],()
M['Supermans']=Move([K((56,87),180,R(178),R(178),R(1),R(1),.7,.15,head=182),K((56,88),186,R(203),R(203),R(341),R(341),.7,.5,head=212,curl=22)],'aaaa',extra=toes)
circle=[('v',12.5+1.5*cos(a),1+4.5*sin(a),25+3*cos(a),1+9*sin(a)) for a in range(0,360,45)]
M['Arm circles']=Move([K((50,HY),UP,flip(q),q,(42.6,FL),(57.4,FL),.15) for q in circle],'vvpp',front=True)
to=photo(.125,500,450)
r0=at(40,20,Q=(625,25),N=(645,175),H=(600,345),E=(685,275),A=(655,400),e=(640,275),a=(615,345),K=(405,345),F=(205,350),X=(185,270),k=(400,335),f=(205,340),x=(182,265),t=.8,hold=.3,order='a l !B L !Q !A')
r1=at(80,20,Q=(868,80),N=(735,165),H=(500,238),E=(752,280),A=(735,400),e=(700,280),a=(660,335),K=(330,292),F=(170,345),X=(118,280),k=(330,285),f=(170,335),x=(115,273),t=.8,hold=2)
M['Reverse plank']=Traced([r0,r1],to,foot=8)
to=photo(.17,400,412)                  # at an angle: from the side it looks like a push-up; here the arms make a diamond
d0=dict(Q=(215,186),N=(322,196),H=(478,232),S=(366,205),s=(290,190),P=(488,244),p=(468,222),E=(396,302),A=(334,392),e=(244,294),a=(280,384),K=(556,266),F=(622,290),k=(530,246),f=(590,272),t=.7,hold=.1,order='a !B l L !Q !A')
d1=dict(d0,Q=(205,338),N=(306,302),H=(470,278),S=(346,312),s=(286,304),P=(482,290),p=(460,268),E=(446,340),e=(212,318),K=(554,290),k=(530,270),t=.6,hold=.05)
M['Diamond push-ups']=Traced([d0,d1],to)

# --- Lower body
CLASP=('v',-5,13,7.2,9)                                     # hands together in front of the chest
def side_lunge(m):
    out=[dict(q) for q in sl(m)[:5]]
    for q in out:q.update(na=CLASP,fa=flip(CLASP))
    return out
M['Side lunges']=Move(side_lunge(1)[:4]+side_lunge(-1)[:4],'vvpp',front=True)
br=lambda h,a,**o:K(h,a,(57,HAND),(57,HAND),(75,FL),(75,FL),head=183,**o)
M['Glute bridges']=Move([br((56,86),180,t=.6,hold=.1),br((54.4,74.5),156.5,t=.6,hold=.35)],'pppp',elbow=-1,knee=-1)
to=photo(.24,465,487,True)
q0=at(260,0,Q=(208,71),N=(203,152),H=(200,274),K=(200,373),F=(198,464),X=(233,470),E=(196,214),A=(212,272),t=.5,hold=.15,order='L B !Q !A')
q1=at(260,0,Q=(223,38),N=(218,119),H=(215,241),K=(215,340),F=(212,433),X=(233,470),E=(211,181),A=(227,239),t=.55,hold=.4)
M['Calf raises']=Traced([q0,q1],to,foot=8.6)
QH=(62,FL-20)                                               # on hands and knees, facing left
QS=add(QH,196.5,TORSO);QA=(QS[0],HAND);KN=('a',90,2)
quad=lambda na=QA,fa=QA,nl=KN,fl=KN,**o:K(QH,196.5,na,fa,nl,fl,**{'head':192,**o})
M['Donkey kicks']=Move([quad(t=.5,hold=.1),quad(nl=('a',-14,-88),t=.5,hold=.3)],'ppaa')
top=lambda a,**o:K((50,HY),UP,('v',-6,14.5,-1,28),('a',285,275),('a',a,a),R(90),**o)
M['Side leg raises']=Turned(Move([top(92,t=.55,hold=.1),top(128,t=.55,hold=.3)],'vaaa',front=True,bent=True),45,75)
def behind_head(a,look):                                    # both hands at the back of the head
    s_=add((0,0),a,TORSO);h=add(add(s_,look,NECK),look-80,5);j,e=reach(s_,h,ARM,FORE,1);return ('a',ang(s_,j),ang(j,e))
gm=lambda h,a,**o:K(h,a,behind_head(a,a),behind_head(a,a),(48,FL),(48,FL),**o)
M['Good mornings']=Move([gm((48,HY),UP,t=.8,hold=.1),gm((41,51),345,t=.8,hold=.2)],'aapp',knee=-1)
M['Fire hydrants']=Move([quad(nl=('v',0,20,20,20.5),t=.5,hold=.1),quad(nl=('v',-3,3,16,1),t=.5,hold=.35)],'ppva',over=True)
def single(u,**o):
    h,a,q=squat(u,True);arm=R(100+82*u);return K(h,a,arm,arm,(50,FL),('a',112+66*u,104+72*u),head=q,**o)
M['Single leg squats']=Move(squats(single,.8,.8),'aapa',knee=1)

# --- Core
def bicycle(m,**o):
    q=crunch(38+4*m,224+4*m,60,**o);q['hip']=(55,84);IN=('a',238,12);OUT=('a',350,352)
    q['nl'],q['fl']=(IN,OUT) if m>0 else (OUT,IN);return q
M['Bicycle crunches']=Move([bicycle(1,t=.5,hold=.08),bicycle(-1,t=.5,hold=.08)],'ppaa',elbow=1)
def situp(h,a,look,curl,**o):
    s_=spine(h,a,curl)[-1];hd=add(s_,look,NECK);j,e=reach(s_,add(hd,look+60,4),ARM,FORE,1)
    q=('a',ang(s_,j),ang(j,e));return K(h,a,q,q,(80,FL),(80,FL),head=look,curl=curl,**o)
M['Sit-ups']=Move([situp((55,85),180,186,0,t=.35,hold=.15),situp((55,85),196,236,38,t=.55),situp((55,85),272,290,16,t=.6,hold=.2),situp((55,85),200,236,34,t=.4)],'aapp',knee=-1)
FLOOR=('a',3,3)                                             # an arm on the floor, along the body
lie=lambda nl,fl,na=FLOOR,fa=FLOOR,**o:K((55,85.5),180,na,fa,nl,fl,**{'head':182,**o})
M['Leg raises']=Move([lie(R(2),R(2),t=.8,hold=.05),lie(R(-88),R(-88),t=.85,hold=.15)],'aaaa')
M['Flutter kicks']=Move([lie(R(-8),R(-30),t=.28,head=204,curl=22),lie(R(-30),R(-8),t=.28,head=204,curl=22)],'aaaa')
to=photo(.152,455,405,True)
LG=dict(H=(265,335),K=(440,205),F=(590,275),k=(452,178),f=(612,238))
g=lambda **k:at(80,20,**{**LG,**k})                         # the arms go behind the legs or in front in the middle, where they are apart
near=g(Q=(155,58),N=(192,155),S=(135,212),s=(275,155),E=(112,325),A=(258,302),e=(325,225),a=(282,290),t=.35,hold=.15)
mid=g(Q=(150,60),N=(185,162),S=(187,178),s=(187,178),E=(240,240),A=(308,150),e=(240,240),a=(308,150),t=.35,order='B !l !L !Q !a !A')
far=g(Q=(155,58),N=(180,155),S=(250,160),s=(160,190),E=(335,222),A=(390,245),e=(335,222),a=(390,245),t=.35,hold=.15)
M['Russian twists']=Traced([mid,near,dict(mid,order='a B !Q !A !l !L'),far],to)
def held_low(k,o,**q):                                      # a kettlebell, both hands on the ball; it goes down beside the thighs
    k={**k,**g(**q)};k.update(Z=((k['A'][0]+k['a'][0])/2,k['A'][1]+50),order=o);return k
over=dict(E=(268,185),A=(352,128),e=(268,185),a=(352,128))
BESIDE,BEHIND='B !l !L !Q !a Z !A','a B !Q Z !A !l !L'
M['Weighted Russian twists']=Traced([held_low(mid,BESIDE,**over),held_low(near,BESIDE,E=(150,308),A=(262,268),a=(276,262),e=(325,215)),
    held_low(mid,BEHIND,**over),held_low(far,BEHIND,E=(300,240),A=(352,205),e=(300,240),a=(352,205))],to,bells='ball')
to=photo(.18,420,478)
LG=dict(H=(410,425),K=(322,325),F=(258,425),k=(340,295),f=(278,392))
a4=at(80,20,**LG,Q=(580,325),N=(545,415),S=(550,428),s=(505,380),E=(440,430),A=(305,425),e=(465,365),a=(420,362),t=.4,hold=.15,order='a l B !Q !L !A')
a2=at(80,20,**LG,Q=(565,270),N=(535,368),S=(552,388),s=(490,350),E=(495,425),A=(400,435),e=(430,360),a=(320,395),t=.4,hold=.15,order='a l B !Q !L !A')
M['Heel touches']=Traced([a4,a2],to)
UPA,TAB=R(272),('a',274,2)                                  # arms up, and the legs like a table
OVER,LONG=R(218),R(357)                                    # not all the way down: the head would hide the far arm
M['Dead bug']=Move([lie(TAB,TAB,UPA,UPA,t=.6,hold=.08),lie(TAB,LONG,OVER,UPA,t=.6,hold=.2),lie(TAB,TAB,UPA,UPA,t=.6,hold=.08),lie(LONG,TAB,UPA,OVER,t=.6,hold=.2)],'aaaa')
AF,LB=R(184),R(358)
bd=[quad(R(90),R(90),t=.6,hold=.1),quad(AF,R(90),KN,LB,t=.6,hold=.35)]
M['Bird dog']=Move(both(bd),'aaaa')
# Arms along the body and toes up: with the arms over the head, it looked like the superman.
o0=dict(Q=(15,74),N=(33,82),H=(60,86.5),K=(66,68),F=(82,80),X=(87,72),E=(47,76),A=(60.5,70.2),t=.7,hold=.3,order='L B !Q !A')
o1=dict(o0,Q=(14,71),N=(32,80.5),K=(79,80),F=(98,72.5),X=(97,63.5),E=(46.5,76.2),A=(60,72.2),hold=1.8)
M['Hollow body']=Traced([o0,o1],foot=8)
io=lambda a,f,**o:K((50,85),a,(26,HAND),(26,HAND),f,f,**o)
M['In and out abs']=Move([io(236,(66,70),t=.5,hold=.12,head=252),io(228,(88,79),t=.5,hold=.12,head=240)],'pppp',elbow=1,knee=-1)
def ears(turn,m=0):                                         # hands at the head, elbows out
    l=T(turn,-9,-8,3,-13);r=T(turn,9,-8,-3,-13)
    if m<0:l=T(turn,-13,6,2,-13)                            # that elbow comes down; the hand stays at the head
    if m>0:r=T(turn,13,6,-2,-13)
    return l,r
STL,STR=('v',0,20,0,39.9),('v',0,20,0,39.9)
def crunch_side(m,**o):
    a=UP+17*m;l,r=ears(a-UP,m);k=('v',18*m,-7,11*m,11)
    return K((50+2.5*m*-1,HY),a,l,r,k if m<0 else ('v',-1.5,20,-3,39.9),k if m>0 else ('v',1.5,20,3,39.9),**o)
M['Standing side crunches']=Move([crunch_side(0,t=.4,hold=.06),crunch_side(-1,t=.4,hold=.15),crunch_side(0,t=.4,hold=.06),crunch_side(1,t=.4,hold=.15)],'vvvv',front=True,bent=True,behind=True)

# --- Cardio
HEEL=('a',84,205)
M['Butt kicks']=Move([K((50,HY),274,B1,F1,HEEL,R(91),.3,.03),K((50,HY),274,F1,B1,R(91),HEEL,.3,.03)],'aaaa',knee=-1)
mc=lambda n,f,**o:K((61.4,69.8),195.5,(34,HAND),(34,HAND),n,f,head=196,**o)   # the hips a little higher, for the knees
M['Mountain climbers']=Move([mc((64,87),(97.5,88.5),t=.17,hold=.04),mc((80,75),(82,77),t=.17),mc((97.5,88.5),(64,87),t=.17,hold=.04),mc((82,77),(80,75),t=.17)],'pppp',elbow=-1,knee=1)
A_=(34,HAND);bu=lambda h,a,na=A_,f=(98,88.5),**o:K(h,a,na,na,f,f,**o)
M['Burpees']=Move([bu((50,HY),UP,(47,HY),(50,FL),t=.45,hold=.05),bu((62,69),197,f=(50,FL),t=.2,hold=.05),bu((70,58),190,f=(74,80),t=.2),bu(hi,ha,t=.3,hold=.2,head=ha-4),
  bu((70,58),190,f=(74,80),t=.2),bu((62,69),197,f=(50,FL),t=.4,hold=.05),bu((50,HY),UP,(28,14),(50,FL),t=.18),bu((50,HY-10),UP,(39,-16),(50,FL-10),t=.2),bu((50,HY),UP,(28,14),(50,FL),t=.35)],'pppp',elbow=-1,knee=1)
# One hand to the opposite foot, the other arm up behind the body; the free foot goes back, so the thigh hides most of
# it. The arm behind the body has no white edge: that would put it in front.
w0=dict(Q=(17,35),N=(34,46),H=(52,56),S=(29,39),s=(38,53),P=(49,55),p=(56,60),K=(29,69),F=(31,FL),E=(38,25),A=(47,14),e=(37,68),a=(33,82),k=(62,79),f=(70,71),t=.3,hold=.2,order='A c !t B L !Q !a')
w1=dict(Q=(50,4),N=(50,27),H=(50,48),S=(38,19.6),s=(62,19.6),P=(43.4,50),p=(56.6,50),K=(33,66),F=(22,82),k=(67,66),f=(78,82),E=(27,30),A=(19,42),e=(73,30),a=(81,42),t=.28,order='a C !T B l !Q !A')
w2=mirrored(w0,50);w3=mirrored(w1,50)
M['Skaters']=Traced([w0,w1,w2,w3])
js=lambda h,a,arm,f=FL,**o:K(h,a,arm,arm,(50,f),(50,f),**o)
def jd(u,arm,**o):h,a,q=squat(u);return js(h,a,arm,head=q,**o)
M['Jump squats']=Move([js(*squat(0)[:2],R(95),t=.16),jd(.3,R(65),t=.16),jd(.65,R(20),t=.18),jd(1,R(358),t=.13,hold=.12),jd(.6,R(30),t=.19),js((49,HY),275,R(95),t=.17),js((50,HY-13),UP,R(118),FL-13,t=.18),js((49.5,HY+1),272,R(100),t=.12)],'aapp',knee=-1)
to=photo(.135,480,485,True)
U=dict(E=(608,280),A=(605,385),e=(565,270),a=(568,335))
up=at(120,20,**U,Q=(715,122),N=(612,165),H=(408,150),K=(280,222),F=(155,310),k=(280,205),f=(150,265),t=.15,order='a l B !Q !L !A')
j1=at(120,20,**U,Q=(715,108),N=(612,165),H=(410,205),K=(270,285),F=(125,345),k=(270,285),f=(125,345),t=.15,hold=.1,order='a l B !Q !L !A')
j2=at(120,20,**U,Q=(715,108),N=(612,165),H=(412,218),K=(300,340),F=(185,445),k=(290,262),f=(165,300),t=.15,hold=.1)
M['Plank jacks']=Traced([j1,up,j2,up],to)
GN,GF=('a',72,292),('a',62,300);HIT=('a',-3,-2)             # fists up, and a punch
box_=lambda n,f,a,x=0,**o:K((48+x,HY+2.5),a,n,f,(38,FL),(61,FL),**o)
M['Shadow boxing']=Move([box_(GN,GF,272,t=.16,hold=.1),box_(HIT,GF,280,2,t=.18,hold=.1),box_(GN,GF,272,t=.16,hold=.1),box_(GN,HIT,280,2,t=.18,hold=.1)],'aapp',knee=-1)
fk=lambda nl,a=UP,**o:K((46,HY),a,GN,GF,nl,R(90),**o)
kick=[fk(R(90),t=.25,hold=.08),fk(('a',2,85),t=.2),fk(('a',-8,-8),262,t=.22,hold=.12),fk(('a',2,85),t=.25)]
def other(q):return dict(q,nl=q['fl'],fl=q['nl'])           # only the legs change places
M['Front kicks']=Move(kick+[other(q) for q in kick],'aaaa')
def rope(J,t):                                              # over the head, down in front, under the feet, up behind
    a=360*t/.75;(x,y),(X,Y)=J['na'][2],J['fa'][2];r=57 if sin(a)<0 else 45;d=-r*cos(a)
    P=[(x,y)]+[(50+(X-x)/2*u*1.12,y+d*v) for u,v in((-.97,.42),(-.86,.72),(-.55,.93),(0,1),(.55,.93),(.86,.72),(.97,.42))]+[(X,Y)]
    top=0<=a%360<180
    o=([('line',P,2.4,1,1.2)] if top else [])+[('line',P,2.4,0,0)]
    return ((),o) if top else (o,())
jr=lambda y,f,**o:K((50,y),UP,('v',-6,14,-19,21),('v',6,14,19,21),(43.4,f),(56.6,f),**o)
M['Jump rope hops']=Move([jr(HY+1,FL,t=.2,hold=.05),jr(HY-6,FL-7,t=.25),jr(HY+1,FL,t=.15,hold=.1)],'vvpp',front=True,extra=rope)
def steam(m,**o):                                           # the right knee comes up to the left elbow
    a=UP-9*m;l,r=ears(a-UP);e=T(a-UP,-3,14.5,0,-1)
    if m>0:l=e
    if m<0:r=flip(T(UP-a,-3,14.5,0,-1))
    k=('v',-9*m,-9,-7*m,10)
    return K((50,HY),a,l,r,k if m<0 else STL,k if m>0 else STR,**o)
M['Steam engine']=Move([steam(0,t=.32,hold=.04),steam(1,t=.32,hold=.1),steam(0,t=.32,hold=.04),steam(-1,t=.32,hold=.1)],'vvvv',front=True,bent=True,over=True,behind=True)
to=photo(.24,500,485)
F_=dict(P=(216,240),p=(264,240),K=(188,355),F=(162,460),k=(292,355),f=(318,460))
w0=at(260,0,**F_,Q=(240,68),N=(240,135),H=(240,235),S=(205,130),s=(275,130),E=(130,135),A=(60,138),e=(350,135),a=(420,138),t=.25,hold=.05,order='L l B a !Q !A')
w1=at(260,0,**F_,Q=(345,175),N=(290,205),H=(240,235),S=(272,235),s=(305,180),E=(208,275),A=(145,320),e=(338,112),a=(392,62),t=.22)
w2=at(260,0,**F_,Q=(398,300),N=(318,262),H=(240,232),S=(338,288),s=(332,245),E=(345,370),A=(343,452),e=(334,165),a=(322,85),t=.22,hold=.3)
M['Windmill']=Traced([w0,w1,w2,w1]+[mirrored(q,500) for q in (w0,w1,w2,w1)],to)
lj=[K((60,70),UP,F1,B1,(81,FL),(35,88.5),.2,.12),K((60,HY-3),UP,DOWN,DOWN,(66,FL-9),(52,FL-9),.2)]
M['Lunge jumps']=Move(both(lj),'aapp',knee=-1)

# --- Stretching
to=photo(.24,500,492)
f0=at(200,0,Q=(325,92),N=(328,173),H=(328,297),K=(328,385),F=(328,470),E=(320,235),A=(310,293),t=.6,hold=.3,order='L B !Q !A')
f1=at(200,0,Q=(155,262),N=(228,262),H=(340,300),K=(332,385),F=(328,470),E=(212,325),A=(205,385),t=.6)
f2=at(200,0,Q=(232,430),N=(252,350),H=(335,300),K=(332,385),F=(328,470),E=(268,410),A=(285,475),t=.6,hold=1.8)
M['Forward fold']=Traced([f0,f1,f2,f1],to)
M['Downward dog']=Move([still((66,55),142,(20.2,HAND),(20.2,HAND),(86,FL),(86,FL),head=136)],'pppp',elbow=-1)
to=photo(.155,420,470,True)
c0=at(80,60,Q=(668,85),N=(545,125),H=(310,170),E=(575,250),A=(612,365),e=(550,230),a=(580,290),K=(280,360),F=(110,350),k=(300,330),f=(130,300),t=.8,hold=.3,order='a l !B !L !Q !A')
c1=at(80,60,Q=(560,200),N=(440,180),H=(220,185),E=(528,280),A=(625,365),e=(530,250),a=(600,290),K=(265,355),F=(110,350),k=(300,330),f=(130,300),t=.7)
c3=at(80,60,Q=(505,270),N=(385,262),H=(175,210),E=(500,335),A=(620,365),e=(535,285),a=(610,292),K=(262,355),F=(110,350),k=(300,330),f=(130,300),t=.7,hold=1.8)
M["Child's pose"]=Traced([c0,c1,c3,c1],to,body=(15,18))
M['Cobra']=Move([still((58,87),196,(31,HAND),(31,HAND),R(3),R(3),head=262,curl=62)],'ppaa',elbow=-1)
cat=lambda a,c,look,**o:K(QH,a,QA,QA,KN,KN,head=look,curl=c,**o)
M['Cat-cow']=Move([cat(234,-75,138,t=1.1,hold=.5),cat(159,75,228,t=1.1,hold=.5)],'ppaa',elbow=-1)
M['Butterfly']=Move([still((50,82),UP,('v',-3,14,5,31),('v',3,14,-5,31),('v',-20,-3,4,6),('v',20,-3,-4,6))],'vvvv',front=True,bent=True,over=True)
to=photo(.165,480,460,True)
k0=at(80,60,Q=(650,310),N=(530,320),H=(350,320),K=(235,195),F=(135,335),E=(450,345),A=(350,350),t=.8,hold=.3,order='L !B !Q !A')
k1=at(80,60,Q=(645,300),N=(525,312),H=(365,300),K=(462,185),F=(335,165),E=(440,265),A=(420,170),t=.8,hold=1.8)
M['Knees to chest']=Traced([k0,k1],to)
M['Quad stretch']=Move([still((50,HY),273,(62.8,46.3),('a',172,176),('a',80,-50),R(90))],'paaa',elbow=-1,over=True)
to=photo(.165,440,460,True)
LG=dict(H=(230,335),K=(410,340),F=(585,345),X=(594,284))
h0=at(80,60,**LG,Q=(222,48),N=(222,170),E=(232,255),A=(330,300),t=.8,hold=.3,order='L !B !Q !A')
h1=at(80,60,**LG,Q=(462,150),N=(358,215),E=(462,292),A=(590,268),t=.8,hold=1.8)
M['Hamstring stretch']=Traced([h0,h1],to)
M['Hip flexor stretch']=Move([still((52,70),268,(35,64),(35,64),('a',66,2),(33,FL),head=266)],'ppap',elbow=-1,knee=1)
M['Calf stretch']=Move([still((68,58),238,(25,36),(25,36),(92,FL),(50,FL),head=242)],'pppp',elbow=-1,knee=1,props=(('box',((13,-6),(20.4,95)),0,2),))
v0=dict(FR,E=(57,21),A=(80,20),e=(65,36),a=(53,14),t=1,order='L l B !Q !A !a')
M['Shoulder stretch']=Traced([v0])
u0=dict(FR,E=(36.5,-9),A=(50,8),e=(64,-10),a=(41,-14),t=1,order='L l B A !Q !a')
M['Triceps stretch']=Traced([u0])
M['Side bend']=Move([still((50,HY),246,('v',-6,14,9,20),('a',250,212),(42.6,FL),(57.4,FL))],'vapp',front=True,behind=True)
to=photo(.17,480,430)
LG=dict(H=(530,345),K=(445,255),F=(375,352),k=(330,345),f=(150,350))
s0=at(100,20,**LG,Q=(545,45),N=(548,165),S=(550,180),s=(545,180),E=(500,265),A=(405,268),e=(470,235),a=(392,272),t=.6,hold=.4,order='l !a B !L !Q !A')
s1=at(100,20,**LG,Q=(550,45),N=(545,160),S=(608,166),s=(484,166),E=(650,255),A=(672,340),e=(400,150),a=(340,80),t=.35)
s2=at(100,20,**LG,Q=(550,45),N=(545,160),S=(612,165),s=(480,165),E=(665,255),A=(695,360),e=(425,225),a=(405,130),t=.35,hold=1.8)
# The far arm always comes from behind the body. Raised, it goes from behind the leg to in front of it.
M['Seated twist']=Traced([s0,dict(s1,order='l B !L !a S !Q !A'),s2,dict(s1,order='l !a B !L !Q !A',t=.6)],to)
# The calf is drawn on its own, flat on the floor, with the foot under the hip.
LG=dict(H=(59,74.5),K=(39,84),F=(58,89.7),X=(67.5,91.3),k=(78,84),f=(98,89))
u0=dict(LG,Q=(38,31),N=(45,48.5),E=(38,62),A=(32,75),e=(41,63),a=(36,76),t=.8,hold=.6,order='a l T B !C !Q !A')
u1=dict(LG,Q=(19,46),N=(34,60),E=(26,73),A=(18,86),e=(30,73),a=(23,85),t=.8,hold=1.8)
M['Pigeon pose']=Traced([u0,u1],foot=8)
tree=dict(FR,**OVERHEAD,t=1,order='l !L B A a !Q');tree.update(K=(25.4,58.8),F=(46,70),k=(54.5,70),f=(52,FL))
M['Tree pose']=Traced([tree])
M['Warrior II']=Move([still((44,66),UP,R(180),R(0),(16,FL),(84,FL))],'aapp',front=True,bent=True,knee=1)
n0=dict(FR,E=(23,7),A=(41,-10),e=(77,30),a=(62,43),t=.7,hold=.3,order='L l B !Q !a !A')
n1=dict(n0,Q=(43,4.5),E=(21,6),A=(37,-9),hold=1.8)
M['Neck stretch']=Traced([n0,n1])
to=photo(.245,455,487,True)
z0=at(260,0,Q=(210,88),N=(200,168),H=(200,275),K=(200,365),F=(197,455),X=(232,461),E=(200,228),A=(228,280),t=.7,hold=.3,order='L B !Q !A')
z1=at(260,0,Q=(230,88),N=(213,168),H=(204,275),K=(201,365),F=(197,455),X=(232,461),E=(168,212),A=(125,258),t=.7,hold=1.8)
M['Chest stretch']=Traced([z0,z1],to,body=(12.6,17),foot=8.6)
to=photo(.15,460,480,True)
LG=dict(H=(325,185),K=(320,375),F=(150,365),k=(330,340),f=(160,310))
n0=at(120,20,**LG,Q=(655,125),N=(550,165),E=(560,280),A=(590,385),e=(530,260),a=(560,340),t=.8,hold=.3,order='a l !B !L !Q !A')
n6=at(120,20,**LG,Q=(655,165),N=(550,180),E=(555,280),A=(590,385),e=(480,290),a=(520,400),t=.7)
n2=at(120,20,**LG,Q=(660,310),N=(545,258),E=(572,325),A=(605,385),e=(490,355),a=(500,450),t=.8,hold=1.8)
M['Thread the needle']=Traced([n0,n6,n2,n6],to)

# --- With dumbbells
HANG=('a',93,88)
stand=lambda arm,**o:K((50,HY),UP,arm,arm,(50,FL),(50,FL),**o)
M['Bicep curls']=Move([stand(('a',92,95),t=.6,hold=.1),stand(('a',95,226),t=.6,hold=.15)],'aapp',hands='d')
opr=lambda up,**o:lat(50,HY,(42.6,FL),(57.4,FL),up,**o)
M['Overhead press']=Move([opr(0,t=.6,hold=.12),opr(1,t=.6,hold=.2)],'vvpp',front=True,hands='e')
wide=lambda q,**o:K((50,HY),UP,q,flip(q),(42.6,FL),(57.4,FL),**o)
M['Side raises']=Move([wide(('v',-4,14.5,-6,28),t=.4,hold=.12),wide(('v',-12,9,-24,17),t=.35),wide(('v',-15,0,-29,-1),t=.4,hold=.2),wide(('v',-12,9,-24,17),t=.35)],'vvpp',front=True,hands='e')
M['Front raises']=Move([stand(HANG,t=.7,hold=.1),stand(R(180),t=.7,hold=.2)],'aapp',hands='d')
fl_=lambda y,**k:dict(H=(50,53),P=(43.4,53),p=(56.6,53),K=(42,71),F=(42.6,FL),k=(58,71),f=(57.4,FL),N=(50,y),S=(38,y),s=(62,y),**k)
f0=fl_(35,Q=(50,28),E=(35.5,49),A=(42.5,61),e=(64.5,49),a=(57.5,61),t=.4,hold=.12,order='L l B !A !a !Q')
f1=fl_(33,Q=(50,24.5),E=(26,42),A=(15,51),e=(74,42),a=(85,51),t=.35)
f2=fl_(31.5,Q=(50,21.5),E=(23,30.5),A=(9,31),e=(77,30.5),a=(91,31),t=.4,hold=.2)
M['Bent-over flys']=Traced([f0,f1,f2,f1],bells=True)
kb=lambda q,**o:K((62,55),212,q,q,(56,FL),(56,FL),head=207,**o)
M['Triceps kickbacks']=Move([kb(('a',6,112),t=.5,hold=.1),kb(('a',6,2),t=.5,hold=.25)],'aapp',knee=1,hands='d')
def toes(J,t):                                              # they show which side is the front
    x,y=J['nl'][2];return [('line',[(x,y+1.4),(x-9,y+1.4)],8.6,0,0)],()
M['Triceps extensions']=Move([stand(('a',300,48),head=252,t=.65,hold=.12),stand(('a',294,290),head=252,t=.6,hold=.2)],'aapp',hands='d',extra=toes)
fp=lambda q,**o:K((56,85.5),180,q,q,(82,FL),(82,FL),head=182,**o)
M['Floor press']=Move([fp(('v',4,3,2,-11),t=.6,hold=.12),fp(('v',0,-15,0,-29),t=.6,hold=.2)],'vvpp',knee=-1,hands='d')
def upright(J,t):                                           # one dumbbell, upright, between the arms: the near hand is over it
    x,y=J['na'][2];x-=1.5;o=[]
    for g,c in((1.5,1),(0,0)):
        o+=[('box',[(x-3-g,y-9),(x+3+g,y+9)],0,c,0)]+[('box',[(x-7-g,y+d-3-g),(x+7+g,y+d+3+g)],0,c,0) for d in(-11,11)]
    return (),(),o
def goblet(u,**o):
    h,a,q=squat(u,True);arm=('a',84+20*u,188-4*u);return K(h,a,arm,arm,(50,FL),(50,FL),head=q,**o)
M['Goblet squats']=Move(squats(goblet),'aapp',extra=upright)
def lift(u,**o):
    """0 standing, 1 down. The hips go back, so the dumbbells go straight up and down, close to the legs."""
    h=(54+20*u,HY+8.5*u**1.5);a=270-72*u;x,y=add(h,a,TORSO);q=(49,y+math.sqrt(29.3**2-(49-x)**2))
    return K(h,a,q,q,(54,FL),(54,FL),head=a+5*u,**o)
lifts=[lift(0,t=.3,hold=.12),lift(.3,t=.22),lift(.7,t=.3),lift(1,t=.3,hold=.15),lift(.7,t=.22),lift(.3,t=.3)]
M['Deadlifts']=Move(lifts,'pppp',hands='d')
def chop(hip,torso,head,arm,left,right,l=1,bent=True,w=0,**o):
    """One pose from the video: the feet stay, the body tips over the right leg and comes up to the left, always with the same
    width. arm: direction from the shoulder. l: how long the arm looks. bent: the knees bend, to the right.
    left, right: the shoulders, from the top of the body; the hands meet at the dumbbell.
    w: how far the hips are from the middle, while the person faces us. Then the legs change places: the left one is closer
    to us when the person faces right, and the right one when they face left."""
    N=add(hip,torso,TORSO);f,F=(63,FL),(37,FL);p,P=(hip[0]+w,hip[1]),(hip[0]-w,hip[1])
    knee=lambda h,q:reach(h,q,THIGH,SHIN,-1)[0] if bent else ((h[0]+q[0])/2,(h[1]+q[1])/2)
    def side(s,l_,q):x,y=add(N,arm,l_*l);return x+q*s[0],y+q*s[1]
    return dict(Q=add(N,head,NECK),N=N,H=hip,S=side(left,0,1),s=side(right,0,1),E=side(left,ARM,.6),A=side(left,ARM+FORE,.25),e=side(right,ARM,.6),a=side(right,ARM+FORE,.25),P=P,p=p,K=knee(P,F),F=F,k=knee(p,f),f=f,**o)
c=[chop((47,61.5),332,326,82,(-3,0),(8.5,1),t=.2,hold=.2,order='l !L V B !Q W'),chop((47.5,58),322,318,74,(-3,0),(8.5,0),t=.16),chop((48.5,54),296,298,80,(-6,0),(6,0),.9,w=4,t=.14),
   chop((50,52.4),277,280,130,(-5.5,2.5),(5.5,-2.5),.7,False,4,t=.14,order='L !l v B !Q w'),chop((48,53),271,272,178,(-5,5),(1,-1),.95,False,2,t=.2),chop((45.5,54),277,277,228,(-7,5),(2,1),1,False,t=.24,hold=.3)]
back=[{q:v for q,v in k.items() if q not in('hold','order')} for k in c[4:0:-1]]
back[2]['order']=c[0]['order']
M['Wood chops']=Traced(c+[dict(k,t=t) for k,t in zip(back,(.17,.16,.17,.22))],bells=True)
RW=[b(hb,hba,t=.45,hold=.1),b(hb,hba,na=ROW,t=.45,hold=.25)]
M['Plank rows']=Move(both(RW),'pppp',elbow=-1,hands='d')

# --- With a kettlebell
mid=lambda J:((J['na'][2][0]+J['fa'][2][0])/2,(J['na'][2][1]+J['fa'][2][1])/2)
one=lambda a=90:lambda J,t:((),kettle(J['na'][2],a))        # in the near hand, or the left one
two=lambda J,t:((),kettle(mid(J)))                          # in both hands, hanging down
along=lambda J,t:((),kettle(J['na'][2],ang(*J['na'][1:])))  # in line with the arms
rk=lambda q,**o:K((63,57),208,q,(47,70),(80,88.5),(49,FL),head=203,**o)
M['One-arm row']=Move([rk(R(90),t=.55,hold=.12),rk(('a',345,100),t=.55,hold=.2)],'appp',knee=1,elbow=1,extra=one())
pk=lambda q,**o:K((50,HY),UP,q,('v',4,14.5,6,28),(42.6,FL),(57.4,FL),**o)
M['One-arm press']=Move([pk(('v',-3.6,14.5,-4.1,.5),t=.6,hold=.15),pk(('v',-3,-17,-3,-36),t=.6,hold=.25)],'vvpp',front=True,extra=one(130))
M['Upright row']=Move([wide(('v',-5,14,7.5,27),t=.6,hold=.15),wide(('v',-14,-5,7.5,11),t=.6,hold=.2)],'vvpp',front=True,extra=two)
c0=dict(FR,E=(33,33),A=(45.5,24),e=(67,33),a=(54.5,24),Z=(50,40),t=.3,order='L l B !Q !A !a Z')
c1=dict(FR,E=(26,24),A=(27,3),e=(57,26),a=(33,10),Z=(27,22),t=.3)
c2=dict(FR,E=(24,2),A=(32,-15),e=(66,-7),a=(40,-19),Z=(27,-1),t=.25)
c3=dict(FR,E=(27,-3),A=(45,-12),e=(73,-3),a=(55,-12),Z=(50,4),t=.25)
other=lambda q:dict(mirrored(q,50),Z=(100-q['Z'][0],q['Z'][1]))
halo=[c0,c1,dict(c2,order='L l B !A !a Z !Q'),c3,dict(other(c2),order=c0['order']),other(c1)]
M['Halo']=Traced(halo,bells=True)
def swing(u,arm,**o):
    """0 standing, 1 down. As in a deadlift, the hips go back, and they push the kettlebell up."""
    h=(54+15*u,HY+7*u);a=270-46*u;return K(h,a,R(arm),R(arm),(54,FL),(54,FL),head=a+8*u,**o)
M['Kettlebell swings']=Move([swing(1,66,t=.2,hold=.06),swing(.45,112,t=.3),swing(0,186,t=.3,hold=.08),swing(.4,115,t=.25)],'aapp',extra=lambda J,t:((),*along(J,t)),through=True)
sd=lambda h,a,q,fl,**o:K(h,a,R(q),R(q),(52,FL),fl,**o)
M['Single leg deadlifts']=Move([sd((52,HY),UP,116,R(90),t=.9,hold=.15),sd((56,HY+.5),196,90,R(-4),t=.8,hold=.2,head=203)],'aapa',knee=1,extra=one())
def thrust(u,arm=None,**o):
    h,a,q=squat(u,True);arm=arm or ('a',84+20*u,188-4*u);return K(h,a,arm,arm,(50,FL),(50,FL),head=q,**o)
def held(J,t):                                              # at the chest, the ball is up and in front; over the head, on top
    x,y=J['na'][2];return (),kettle((x,y),270-35*max(0,min(1,(y+10)/30)))
M['Thrusters']=Move(squats(thrust)+[thrust(0,t=.35),thrust(0,R(258),t=.35,hold=.2)],'aapp',extra=held)
def situp2(q,arm):return dict(q,na=R(arm),fa=R(arm))
M['Weighted sit-ups']=Move([situp2(situp((55,85),180,186,0,t=.35,hold=.15),268),situp2(situp((55,85),196,236,38,t=.55),290),situp2(situp((55,85),272,290,16,t=.6,hold=.2),316),situp2(situp((55,85),200,236,34,t=.4),290)],'aapp',knee=-1,extra=along)
def turn(q,arm,left,right,l,w,**o):
    """One pose of the twist: only the arms and the hips turn. The rest as in chop."""
    k=chop((50,HY),UP,UP,arm,left,right,l,False,w,**o);A,a=k['A'],k['a']
    return dict(k,F=(42.6,FL),f=(57.4,FL),K=(43.5,70),k=(56.5,70),Z=((A[0]+a[0])/2,(A[1]+a[1])/2+15))
R1,R2=turn(0,2,(-1,0),(5,-3),1,1,t=.3,hold=.2),turn(0,24,(-5,0),(6,-1),.72,2.5,t=.2)
F0=turn(0,90,(-6,1),(6,1),.3,4,t=.2)
L2,L1=turn(0,156,(-6,-1),(5,0),.72,2.5,t=.3),turn(0,178,(-5,-3),(1,0),1,1,t=.3,hold=.2)
to_left,to_right='L !l v B !Q w','l !L V B !Q W'                # which side is near
M['Standing twists']=Traced([dict(R1,order=to_right),R2,dict(F0,order=to_left),L2,L1,dict(L2,t=.2),dict(F0,order=to_right),dict(R2,t=.3)],bells=True)
def sumo(u,**o):
    """0 standing with wide feet, 1 down. The knees go out over the feet, the kettlebell stays between them."""
    return K((50,FL-36.3+17.8*u),UP,('v',-3+u,14,7,27.5),('v',3-u,14,-7,27.5),(27,FL),(73,FL),**o)
M['Sumo squats']=Move([sumo(0,t=.8,hold=.12),sumo(1,t=.75,hold=.15)],'vvpp',knee=1,front=True,bent=True,extra=two)

# --- With a short exercise band (a loop)
part=lambda a,b,u:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def legs(bone,u,**o):                                       # around both legs: bone 0 the thigh, 1 the calf; u: how far down it
    return lambda J,t:((),band(*(part(*J[l][bone:bone+2],u) for l in('nl','fl')),**o))
hands=lambda J,t:((),band(J['na'][2],J['fa'][2],past=1,w=6)+[('dot',[J[l][2]],WA,0,0) for l in('na','fa')])   # the hands hold it
M['External rotations']=Move([wide(('v',-3,14,2,13),t=.6,hold=.12),wide(('v',-3,14,-16,9),t=.6,hold=.25)],'vvpp',front=True,extra=hands)
clasped=lambda h,nl,fl,**o:K(h,UP,CLASP,flip(CLASP),nl,fl,**o)
def leg(h,s,knee,foot):                                     # from the front, s: -1 the left one. knee: how far out it is, and its y
    x,y=h[0]+6.6*s,h[1];return ('v',50+s*knee[0]-x,knee[1]-y,50+s*foot-x,FL-y)
def bs(u,**o):h=(50,FL-39+17*u);return clasped(h,*(leg(h,s,(10+9*u,70+2.5*u),13) for s in(-1,1)),**o)
M['Band squats']=Move([bs(0,t=.8,hold=.12),bs(1,t=.75,hold=.15)],'vvvv',front=True,bent=True,extra=legs(0,.72))
tap=lambda m,**o:clasped((50-2*abs(m)*(m<0)+2*abs(m)*(m>0),HY+4),(43 if m>=0 else 23,FL),(57 if m<=0 else 77,FL),**o)
M['Side taps']=Move([tap(0,t=.35,hold=.06),tap(-1,t=.35,hold=.15),tap(0,t=.35,hold=.06),tap(1,t=.35,hold=.15)],'vvpp',front=True,extra=legs(1,.1))
kb=lambda a,q,**o:K((49,HY+.6),q,('a',72,150),('a',72,150),('a',a,a),(46,FL),head=q+6,**o)
M['Standing kickbacks']=Move([kb(74,262,t=.55,hold=.1),kb(38,254,t=.55,hold=.3)],'aaap',knee=1,extra=legs(1,.3))
to=photo(.27,298,322)
c0=dict(Q=(146,186),N=(203,228),H=(294,255),S=(225,206),s=(181,250),P=(290,236),p=(300,274),E=(262,188),A=(292,232),e=(166,284),a=(176,316),K=(386,258),F=(446,250),k=(384,296),f=(446,274),t=.6,hold=.15,order='a l B !L !Q !A')
M['Clam shells']=Traced([c0,dict(c0,K=(388,212),F=(447,246),hold=.3)],to,top=lambda J:band(part(J['K'],J['F'],.12),part(J['k'],J['f'],.12)))
def sr(u,m=0,**o):
    """u: down; m: which leg is out to the side."""
    h=(50-3*m,HY+.5+15*u);up=lambda s:('v',s*20*sin(38),20*cos(38),s*40*sin(38),40*cos(38))
    return clasped(h,*(up(s) if m==s else leg(h,s,(7.5+5*u,70+2*u),8) for s in(-1,1)),**o)
M['Squat and leg raise']=Move([sr(1,t=.6,hold=.1),sr(0,t=.35),sr(0,-1,t=.35,hold=.15),sr(0,t=.6),sr(1,t=.6,hold=.1),sr(0,t=.35),sr(0,1,t=.35,hold=.15),sr(0,t=.6)],'vvvv',front=True,bent=True,extra=legs(1,.1))
M['Leg openers']=Move([lie(R(-19),R(-21),t=.6,hold=.1),lie(R(-5),R(-38),t=.6,hold=.25)],'aaaa',extra=legs(0,.95))

# --- With a long exercise band (a closed loop too, as the owner's: from the front, there is a line from hand to hand)
SOLE=93.6
def strand(*p,w=2.8):return [('line',list(p),w,1,1.3),('line',list(p),w,0,0)]
holds=lambda J,*l:[('dot',[J[i][2]],WA,0,0) for i in l or ('na','fa')]        # the hands are over the band
under=lambda x:strand((50-x,SOLE),(50+x,SOLE))
def side(foot):                                             # from the side, both strands are one line, from the hands to the feet
    return lambda J,t:((),strand(J['na'][2],(foot,SOLE))+holds(J,'na'))
def ring(J,t):                                              # under the feet, up at both sides, and over the hands
    a,b=J['na'][2],J['fa'][2]
    return under(15)+strand(a,(35,SOLE))+strand(b,(65,SOLE)),strand((a[0],a[1]-2.5),(b[0],b[1]-2.5))+holds(J)
def ends(J,t):                                              # standing on its middle, one end in each hand
    return under(14)+band(J['na'][2],(35,SOLE-2),past=0,w=5.6)+band(J['fa'][2],(65,SOLE-2),past=0,w=5.6),holds(J)
M['Band shoulder press']=Move([wide(('v',-10.5,9.5,-12,-4.5),t=.6,hold=.12),wide(('v',-6,-13.5,-9.5,-27),t=.6,hold=.2)],'vvpp',front=True,extra=ring)
M['Band side raises']=Move([wide(('v',-4,14.5,-6,28),t=.4,hold=.12),wide(('v',-12,9,-24,17),t=.35),wide(('v',-15,0,-29,-1),t=.4,hold=.2),wide(('v',-12,9,-24,17),t=.35)],'vvpp',front=True,extra=ends)
M['Band front raises']=Move([stand(R(112),t=.7,hold=.1),stand(R(180),t=.7,hold=.2)],'aapp',extra=side(45))
apart=lambda q,**o:K((50,HY+1.6),UP,q,flip(q),(34,FL),(66,FL),**o)            # room for the band between the legs
between=lambda J,t:((),under(10)+strand(J['na'][2],(42.8,SOLE))+strand(J['fa'][2],(57.2,SOLE))+holds(J))
M['Band upright row']=Move([apart(('v',-5,14,7,27),t=.6,hold=.15),apart(('v',-14,-5,7,10),t=.6,hold=.2)],'vvpp',front=True,extra=between)
def back(J,t):                                              # behind the back, from the heels
    x,y=J['na'][2];return toes(J,t)[0]+strand((x,y),(max(61.5,x-1),max(y+4,24)),(58.5,SOLE)),holds(J,'na')
M['Band triceps extensions']=Move([stand(('a',300,48),head=252,t=.65,hold=.12),stand(('a',294,290),head=252,t=.6,hold=.2)],'aapp',extra=back)
M['Band bicep curls']=Move([stand(('a',92,112),t=.6,hold=.1),stand(('a',95,226),t=.6,hold=.15)],'aapp',extra=side(45))
hinge=lambda q,**o:K((69,52.8),217,q,q,(56,FL),(56,FL),head=204,**o)          # as in Sworkit's video, the hips further back
M['Band bent-over row']=Move([hinge(R(92),t=.6,hold=.12),hinge(('a',8,140),t=.6,hold=.25)],'aapp',knee=1,extra=side(51))
sit=lambda q,a,**o:K((67,84.5),a,q,q,R(180),R(180),**o)
def soles(J,t):                                             # around the feet, which point up
    x,y=J['nl'][2];return (),strand(J['na'][2],(x-3,y-7))+[('line',[(x-1,y),(x-1,y-12)],8.6,0,0)]+holds(J,'na')
M['Band seated row']=Move([sit(('a',160,166),268,t=.6,hold=.12),sit(('a',42,186),277,t=.6,hold=.25)],'aaaa',extra=soles)
M['Pull-aparts']=Move([wide(('v',-4,6,2,6),t=.6,hold=.12),wide(('v',-13.5,5,-26,12),t=.6,hold=.25)],'vvpp',front=True,extra=hands)
M['Pull-downs']=Move([wide(('v',-3,-14,-1,-28),t=.65,hold=.12),wide(('v',-11,10,-17,1),t=.65,hold=.25)],'vvpp',front=True,extra=hands)
RACK=('v',-7,11,-6,-1.5)                                    # hands at the shoulders
def fs(u,**o):h=(50,FL-39+17*u);return K(h,UP,RACK,flip(RACK),*(leg(h,s,(10+9*u,70+2.5*u),13) for s in(-1,1)),**o)
def outside(J,t):                                           # around the legs, on the outside of the knees
    o=under(20)
    for a,l,s in(('na','nl',-1),('fa','fl',1)):x,y=J[l][1];o+=strand(J[a][2],(50+s*max(20,abs(x-50)+8),y),(50+s*20.5,SOLE))
    return o,strand(J['na'][2],J['fa'][2])+holds(J)
M['Band front squats']=Move([fs(0,t=.8,hold=.12),fs(1,t=.75,hold=.15)],'vvvv',front=True,bent=True,extra=outside)
lun=lambda y,**o:K((53,y),UP,('a',112,262),('a',112,262),(38,FL),(72,88.5),**o)
M['Band lunges']=Move([lun(54,t=.65,hold=.1),lun(68.5,t=.65,hold=.15)],'aapp',knee=1,extra=side(35))
M['Band deadlifts']=Move(lifts,'pppp',extra=side(47))
bgm=lambda h,a,**o:K(h,a,('a',a-160,a+10),('a',a-160,a+10),(48,FL),(48,FL),**o)
M['Band good mornings']=Move([bgm((48,HY),UP,t=.8,hold=.1),bgm((41,51),345,t=.8,hold=.2)],'aapp',knee=-1,extra=side(51))
if __name__=='__main__':sheet(list(M)[18:])   # a check sheet, as in exercises.py

# --- More with weights
M['Weighted lunges']=Move(lu+[swap(q) for q in lu],'aapp',knee=-1,hands='d')
def hang(k):                                                # both hands on the kettlebell, between the legs
    k=dict(k);k.update(na=('v',-1,14.5,7.5,27.3),fa=('v',1,14.5,-7.5,27.3));return k
M['Weighted side lunges']=Move([hang(q) for m in(1,-1) for q in side_lunge(m)[:4]],'vvpp',front=True,extra=two)
M['Weighted calf raises']=Traced([q0,q1],photo(.24,465,487,True),foot=8.6,bells=True)
def wb(h,a,**o):                                            # the weight is on the hips, the elbows stay on the floor
    p=add(add(h,a,8),a+90,9);return br(h,a,**o)|dict(na=p,fa=p)
M['Weighted glute bridges']=Move([wb((56,86),180,t=.6,hold=.1),wb((54.4,74.5),156.5,t=.6,hold=.35)],'pppp',elbow=1,knee=-1,hands='d')
def wc(curl,look,arm,**o):                                  # as in Crunches, with the shins up and the weight over the chest
    return K((55,85),180,R(arm),R(arm),('a',290,2),('a',290,2),head=look,curl=curl,**o)
M['Weighted crunches']=Move([wc(0,186,282,t=.7,hold=.15),wc(50,236,306,t=.7,hold=.25)],'aaaa',hands='d')
def bend(a,**o):
    """a: degrees to the side, away from the weight. The weight hangs from the left arm, the right hand stays on the hip."""
    return K((50-a/12,HY),UP+a,('v',-2-a/14,14.7,-3-a/8,28.4),(62,41),(42.6,FL),(57.4,FL),head=UP+1.3*a,**o)
bends=[bend(-17,t=.8,hold=.12),bend(17,t=.8,hold=.25)]
M['Weighted side bends']=Move(bends,'vppp',front=True,extra=lambda J,t:((),disc(J['na'][2])))
def bar(p,a):
    """A dumbbell from its side, its handle in the hand at p, in direction a."""
    q=lambda x,y:(p[0]+x*cos(a)-y*sin(a),p[1]+x*sin(a)+y*cos(a))
    box=lambda x,y,X,Y,c:('poly',[q(x,y),q(X,y),q(X,Y),q(x,Y)],0,c,0)
    return [box(x-e,y-e,X+e,Y+e,c) for e,c in((1.4,1),(0,0)) for x,y,X,Y in((-13,-6.5,-7.4,6.5),(7.4,-6.5,13,6.5),(-9,-2.6,9,2.6))]
def hammer(J,t):return (),(),bar(J['na'][2],ang(*J['na'][1:])+90)      # the thumbs are up, so the dumbbells are seen from their side
M['Hammer curls']=Move([stand(('a',92,98),t=.6,hold=.1),stand(('a',95,210),t=.6,hold=.15)],'aapp',extra=hammer)
def pp(u,arm=('a',112,246),**o):                            # half a squat, from the side, then the press
    h,a,q=squat(u,True);return K(h,a,arm,arm,(50,FL),(50,FL),head=q,**o)
M['Push press']=Move([pp(0,t=.2,hold=.12),pp(.3,t=.22),pp(.62,t=.2,hold=.08),pp(.3,t=.15),pp(0,t=.3),pp(0,R(262),t=.55,hold=.25)],'aapp',hands='d')
one_curl=lambda arm,**o:K((50,HY),UP,arm,('a',92,95),(50,FL),(50,FL),**o)
M['One-arm curl']=Move([one_curl(('a',92,95),t=.6,hold=.1),one_curl(('a',95,218),t=.6,hold=.2)],'aapp',extra=one())


# --- Additional exercises from the Sworkit demos

M['Renegade row and push-up']=Move([
    b(hb,hba,t=.6,hold=.1),
    b(lb,lba,t=.55,hold=.08,head=lba+4),
    b(hb,hba,t=.45),
    b(hb,hba,na=ROW,t=.45,hold=.14),
    b(hb,hba,t=.45),
    b(hb,hba,fa=(49,61),t=.45,hold=.14),
],'pppp',elbow=-1,knee=1,hands='d')


def shoulder_bridge(near,far,**timing):
    return dict(br((54.4,74.5),156.5,**timing),nl=near,fl=far)

bridge_foot=(75,FL)
bridge_forward=(92,63)
bridge_up=(66,35)
M['Shoulder bridge']=Move([
    shoulder_bridge(bridge_foot,bridge_foot,t=.5,hold=.15),
    shoulder_bridge(bridge_forward,bridge_foot,t=.55),
    shoulder_bridge(bridge_up,bridge_foot,t=.55,hold=.5),
    shoulder_bridge(bridge_forward,bridge_foot,t=.5),
    shoulder_bridge(bridge_foot,bridge_foot,t=.5,hold=.15),
    shoulder_bridge(bridge_foot,bridge_forward,t=.55),
    shoulder_bridge(bridge_foot,bridge_up,t=.55,hold=.5),
    shoulder_bridge(bridge_foot,bridge_forward,t=.5),
],'pppp',elbow=-1,knee=-1)


# In the corkscrew both arms lie along the mat, directed toward the hips.
cork_body=dict(Q=(19,83),N=(36,85),H=(61,87),S=(35,89),s=(37,81),
               P=(58,89),p=(64,85),E=(47,93),A=(61,94),e=(49,83),a=(62,84))
def corkscrew(near,far,**timing):
    return dict(cork_body,K=part(cork_body['P'],near,.5),F=near,
                k=part(cork_body['p'],far,.5),f=far,**timing)

cork_top=corkscrew((59,49),(64,44),t=.48,hold=.12,order='a l B !Q !L !A')
cork_near=corkscrew((77,78),(82,73),t=.45)
cork_low=corkscrew((97,77),(101,72),t=.45)
cork_far=corkscrew((78,52),(83,47),t=.45)
M['Corkscrew']=Traced([cork_top,cork_near,cork_low,cork_far,
                      cork_top,cork_far,cork_low,cork_near])


# The thighs tuck into the same hip silhouette. Only the shins need an edge
# where they cross the upper arms.
crow_floor=dict(Q=(29,50),N=(44,55),H=(68,63),S=(45,58),s=(47,53),
                E=(44,74),A=(43,90),e=(48,70),a=(48,82),
                K=(52,73),F=(64,89),k=(56,69),f=(67,84),
                t=.6,hold=.3,order='a l B !Q !A !C L')
crow_lean=dict(crow_floor,Q=(23,60),N=(38,59),H=(62,48),S=(39,62),s=(43,56),
               E=(46,76),e=(50,69),K=(50,70),F=(64,82),k=(54,64),f=(68,76),
               t=.45,hold=0)
crow_hold=dict(crow_lean,Q=(20,64),N=(36,59),H=(59,43),S=(37,61),s=(41,56),
               E=(47,75),e=(50,68),K=(48,65),F=(67,68),k=(52,60),f=(66,63),
               t=.55,hold=2)
M['Crow pose']=Traced([crow_floor,crow_lean,crow_hold,crow_lean],body=(16,WT))


def double_reach(curl,look,arm,legs,**timing):
    return K((55,85),180,arm,arm,legs,legs,head=look,curl=curl,**timing)

M['Kettlebell double reach']=Move([
    double_reach(0,186,('a',200,193),('a',348,4),t=.35,hold=.15),
    double_reach(25,210,('a',260,209),('a',302,6),t=.35),
    double_reach(43,226,('a',303,228),('a',272,5),t=.35,hold=.22),
    double_reach(25,210,('a',260,209),('a',302,6),t=.35),
],'aaaa',extra=along)


floor_twist_body=dict(Q=(19,79),N=(36,83),H=(61,87),S=(34,87),s=(39,77),
                     P=(58,89),p=(64,85),E=(37,93),A=(49,99),e=(33,75),a=(21,72))
def twist_legs(near_knee,near_foot,far_knee,far_foot,**timing):
    return dict(floor_twist_body,K=near_knee,F=near_foot,k=far_knee,f=far_foot,**timing)

twist_middle=twist_legs((57,68),(77,68),(63,64),(84,64),t=.55,hold=.1)
twist_near=twist_legs((64,96),(83,96),(68,90),(87,91),t=.6,hold=.2)
twist_far=twist_legs((52,63),(71,59),(58,57),(77,54),t=.6,hold=.2)
twist_poses=[twist_middle,twist_near,twist_middle,twist_far]
twist_order='a l B !Q !A !L'

def raised_bell(J):
    return kettle(J['A'],270)

weighted_twists=[
    dict(pose,E=(35,65),A=(35,54),e=(38,64),a=(38,53),order=twist_order)
    for pose in twist_poses
]
M['Kettlebell leg sway']=Traced(weighted_twists,top=raised_bell)


seat_pose=K((54,87),248,R(56),R(56),(80,FL),(80,FL),t=.7,hold=.15,head=255)
balance_pose=K((54,87),226,R(44),R(44),(85,68),(83,65),t=.7,hold=2.2,head=251)
M['V balance']=Move([seat_pose,balance_pose],'aapp',knee=-1)

# A higher view gives the knees room to travel visibly to either side of the
# body. The thighs and the spacing between the knees roll together at the hip.
def bent_leg_twist(roll,**timing):
    hip=(61,66)
    def project(along,across,height):
        return (hip[0]+along-.39*across,hip[1]+.34*along+.79*across-.62*height)
    def leg(side):
        across,height=side*cos(roll),-side*sin(roll)
        thigh_across,thigh_height=across+20*sin(roll),height+20*cos(roll)
        return (project(0,across,height),project(0,thigh_across,thigh_height),
                project(20,thigh_across,thigh_height))
    P,K,F=leg(7)
    p,k,f=leg(-7)
    return dict(Q=(15,49),N=(33,56),H=hip,S=(30,62),s=(36,50),
                E=(25,73),A=(19,84),e=(41,40),a=(46,28),
                P=P,K=K,F=F,p=p,k=k,f=f,**timing)

M['Bent-leg twist']=Traced([
    bent_leg_twist(0,t=.72,hold=.1,order=twist_order),
    bent_leg_twist(62,t=.72,hold=.24),
    bent_leg_twist(0,t=.72,hold=.1),
    bent_leg_twist(-62,t=.72,hold=.24),
])


def close_squat(depth,**timing):
    hip,torso,head=squat(.72*depth,True)
    arm=('a',89+156*depth,209+44*depth)
    return K(hip,torso,arm,arm,(50,FL),(50,FL),head=head,**timing)

M['Close-stance kettlebell squat']=Move(squats(close_squat),'aapp',knee=1,extra=held)


def overhead_kneel(hip_y,left,right,**timing):
    left_arm=('v',-2,-16,7,-33)
    right_arm=('v',2,-16,-7,-33)
    return K((50,hip_y),UP,left_arm,right_arm,left,right,**timing)

standing_leg=('v',0,20,0,39.9)
kneel_left=('v',-9,15,-14,22)
kneel_right=('v',9,15,14,22)
left_forward=('v',-7,1,-7,22)
right_forward=('v',7,1,7,22)
kneel_cycle=[
    overhead_kneel(HY,standing_leg,standing_leg,t=.5,hold=.12),
    overhead_kneel(61,('v',-5,17,-8,24),('v',6,9,6,28),t=.35),
    overhead_kneel(68,kneel_left,right_forward,t=.45,hold=.15),
    overhead_kneel(70,kneel_left,kneel_right,t=.48,hold=.18),
    overhead_kneel(68,left_forward,kneel_right,t=.55,hold=.12),
]
def opposite_kneel(pose):
    return dict(pose,nl=flip(pose['fl']),fl=flip(pose['nl']))

M['Kettlebell kneel-to-stand']=Move(kneel_cycle+[opposite_kneel(pose) for pose in kneel_cycle],
                                   'vvvv',front=True,bent=True,behind=True,extra=lambda J,t:((),kettle(mid(J),270)))
# The uncompressed two-sided sequence must also fit in older watches' working memory.
M['Kettlebell kneel-to-stand'].export_fps=9


def front_squat(depth,**timing):
    hip,torso,head=squat(.9*depth,True)
    rack=('a',126+4*depth,229+4*depth)
    free=('a',89+28*depth,94+31*depth)
    return K(hip,torso,rack,free,(50,FL),(50,FL),head=head,**timing)

def front_rack(J,t):
    # One hand holds the handle, with the bell resting against the outside
    # of the forearm at the shoulder.
    return (),kettle(J['na'][2],10)

M['Kettlebell front squat']=Move(squats(front_squat),'aapp',extra=front_rack)


def figure_eight_pose(near_hand,far_hand,grip,**changes):
    return dict(FR,E=part(FR['S'],near_hand,.48),A=near_hand,
                e=part(FR['s'],far_hand,.48),a=far_hand,
                G=grip,Z=(grip[0],grip[1]+16)) | changes

# Lift the receiving-side knee. The gripping hand goes behind that leg for the handoff.
eight_left=figure_eight_pose((28,47),(71,46),(28,47),t=.28,hold=.10,
                           order='L B !Q !A !a Z !l')
eight_lift=figure_eight_pose((44,47),(69,42),(44,47),k=(61,52),f=(65,72),t=.22)
eight_pass=figure_eight_pose((61,47),(61,47),(61,47),k=(59,43),f=(62,67),t=.20)
eight_receive=figure_eight_pose((48,51),(69,46),(69,46),k=(60,48),f=(64,72),t=.32)
eight_lower=figure_eight_pose((30,48),(73,49),(73,49),k=(59,64),f=(59,86),t=.20)
eight_poses=[eight_left,eight_lift,eight_pass,eight_receive,eight_lower]
M['Kettlebell figure-eight pass']=Traced(
    eight_poses+[dict(other(pose),G=(100-pose['G'][0],pose['G'][1])) for pose in eight_poses],
    bells=True)


def suitcase_depth(depth,**timing):
    hip=(50+15*depth,HY+11.5*depth)
    torso=UP-48*depth
    shoulder_x,shoulder_y=add(hip,torso,TORSO)
    grip=(48,shoulder_y+math.sqrt(28.9**2-(48-shoulder_x)**2))
    return K(hip,torso,grip,R(88-9*depth),
             (50,FL),(50,FL),head=torso+8*depth,**timing)

M['Kettlebell suitcase deadlift']=Move(squats(suitcase_depth,.65,.7),'papp',elbow=-1,extra=one())


def tightrope_pose(depth,**timing):
    hip=(56+4*depth,HY+.5*depth)
    torso=UP-78*depth
    return K(hip,torso,R(96-40*depth),R(93-3*depth),
             (56,FL),R(90-93*depth),head=torso+5*depth,**timing)

tightrope_poses=[
    tightrope_pose(0,t=.65,hold=.16),
    tightrope_pose(.58,t=.45),
    tightrope_pose(1,t=.5,hold=.25),
    tightrope_pose(.58,t=.55),
]
M['Tightrope balance']=Move(tightrope_poses+[swap(pose) for pose in tightrope_poses],
                            'aapa',knee=1)


curtsy_bottom=dict(Q=(46,20),N=(46,43),H=(47,64),S=(35,39),s=(57,39),
                   P=(43,65),p=(53,64),E=(33,53),A=(45,35),e=(59,53),a=(49,35),
                   K=(43,69),F=(42,FL),k=(38,84),f=(27,82),
                   t=.32,hold=.05,order='l B !L !Q !A !a')
curtsy_up=dict(curtsy_bottom,Q=(46,13),N=(46,36),H=(47,57),S=(35,32),s=(57,32),
               P=(43,58),p=(53,57),E=(33,46),A=(45,28),e=(59,46),a=(49,28),
               K=(43,68),k=(41,79),t=.34)
M['Curtsy lunge pulse']=Traced([curtsy_up,curtsy_bottom])


reverse_stand=dict(Q=(36,3),N=(39,21),H=(43,50),E=(40,35),A=(39,49),
                   e=(43,34),a=(43,48),K=(41,70),F=(41,FL),k=(45,69),f=(46,FL),
                   t=.35,hold=.18,order='a l B !Q !L !A')
reverse_step=dict(reverse_stand,Q=(34,9),N=(39,27),H=(49,55),
                  E=(39,41),A=(37,55),e=(43,40),a=(44,54),
                  K=(38,70),k=(65,67),f=(80,82),t=.41,hold=0)
reverse_low=dict(reverse_stand,Q=(41,25),N=(47,43),H=(60,69),
                 E=(45,56),A=(44,70),e=(50,56),a=(51,69),
                 K=(41,69),k=(61,89),f=(81,87),t=.4,hold=.18)
M['Dumbbell reverse lunge']=Traced([
    reverse_stand,reverse_step,reverse_low,dict(reverse_step,t=.39)
],bells=True)


def dumbbell_reach_up(curl,look,arm,**timing):
    return K((55,85),180,R(arm),R(arm),R(278),R(278),head=look,curl=curl,**timing)

M['Dumbbell reach-up']=Move([
    dumbbell_reach_up(0,186,266,t=.58,hold=.12),
    dumbbell_reach_up(58,241,304,t=.58,hold=.24),
],'aaaa',hands='d')


def alternating_raise(near,far,**timing):
    return K((50,HY),UP,near,far,(48,FL),(53,FL),**timing)

M['Alternating front raises']=Move([
    alternating_raise(HANG,HANG,t=.52,hold=.1),
    alternating_raise(R(181),HANG,t=.55,hold=.18),
    alternating_raise(HANG,HANG,t=.52,hold=.1),
    alternating_raise(HANG,R(181),t=.55,hold=.18),
],'aapp',hands='d')


def near_dumbbell(J,t):
    return (),disc(J['na'][2])

kickback_base=dict(Q=(25,22),N=(40,32),H=(61,52),S=(40,32),s=(37,37),
                   P=(63,54),p=(59,51),E=(54,34),e=(36,52),a=(42,65),
                   K=(68,73),F=(79,FL),k=(42,69),f=(44,FL),
                   order='a l B !L !Q !A')
def kickback_pose(forearm,**timing):
    return dict(kickback_base,A=add(kickback_base['E'],forearm,FORE),**timing)

M['One-arm triceps kickback']=Traced([
    kickback_pose(146,t=.15,hold=.12),
    kickback_pose(102,t=.15),
    kickback_pose(58,t=.17),
    kickback_pose(8,t=.17,hold=.25),
    kickback_pose(58,t=.15),
    kickback_pose(102,t=.15),
],top=lambda joints:disc(joints['A']))


def dumbbell_snatch(depth,arm,free_arm,**timing):
    hip,torso,head=squat(depth,True)
    return K(hip,torso,arm,free_arm,(50,FL),(50,FL),head=head,**timing)

snatch_free=('a',89,92)
snatch_low=dumbbell_snatch(.91,('a',84,86),('a',104,107),t=.24,hold=.18)
snatch_pull=dumbbell_snatch(.4,('a',125,190),('a',96,100),t=.2)
snatch_rack=dumbbell_snatch(0,('a',130,250),snatch_free,t=.15)
snatch_top=dumbbell_snatch(0,R(251),snatch_free,t=.35,hold=.28)
snatch_hang=dumbbell_snatch(0,HANG,snatch_free,t=.48)
M['Dumbbell snatch']=Move([snatch_low,snatch_pull,snatch_rack,snatch_top,
                         dict(snatch_rack,t=.27),snatch_hang],
                        'aapp',extra=near_dumbbell)


def weighted_rotation(near,far,**timing):
    return K(hb,hba,near,far,(98,88.5),(98,88.5),head=hba-4,**timing)

rotation_poses=[
    weighted_rotation(G,G,t=.55,hold=.08),
    b(lb,lba,t=.55,hold=.06,head=lba+4),
    weighted_rotation(G,G,t=.5),
    weighted_rotation(R(274),G,t=.55,hold=.36),
]
M['Weighted push-up and rotation']=Move(both(rotation_poses),'vvpp',elbow=-1,hands='d')


def dumbbell_swing(depth,arm,**timing):
    pose=swing(depth,arm,**timing)
    pose['fa']=('a',164-16*depth,174-14*depth)
    return pose

M['One-arm dumbbell swing']=Move([
    dumbbell_swing(1,77,t=.23,hold=.08),
    dumbbell_swing(.45,112,t=.31),
    dumbbell_swing(0,186,t=.32,hold=.12),
    dumbbell_swing(.4,115,t=.28),
],'aapp',extra=lambda J,t:((),(),disc(J['na'][2])),through=True)
