# The exercises that only Work It's random workouts have, as key poses for body.py, in the order
# of design/exercises.md. The ones that are also in 7 Min Workout or 7-Minute Advanced are in
# exercises.py.
#
# An exercise with two sides is drawn for the left. From the front, the left is on the left of
# the screen, as in a mirror. From the side, the figure faces left, so its left arm and leg are near.
# Solid ones (seen from an angle) are as in reality.
from exercises import *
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
w=lambda h,a,n,f,**o:K(h,a,(n,HAND),(f,HAND),(97,FL-.6),(97,FL-.6),**o)
walk=[w((90,50.3),141,54,54,t=.35,head=146),w((84.5,52.2),151,42,58,t=.35,head=153),w((78,54.8),163,42,36,t=.35,head=162)]
wh,wa=plank(62.3,97,FL-.6)
M['Inchworms']=Move([K((97,HY-.6),UP,(96,49.2),(96,49.2),(97,FL-.6),(97,FL-.6),.8,.15)]+walk+[w(wh,wa,33,33,t=.35,hold=.2,head=wa-4)]+walk[::-1][:2]+[dict(walk[0],t=.8)],'pppp',elbow=-1,knee=1)
M['Supermans']=Move([K((56,87),180,R(178),R(178),R(1),R(1),.7,.15,head=182),K((56,88),186,R(203),R(203),R(341),R(341),.7,.5,head=212,curl=22)],'aaaa')
circle=[('v',12.5+1.5*cos(a),1+4.5*sin(a),25+3*cos(a),1+9*sin(a)) for a in range(0,360,45)]
M['Arm circles']=Move([K((50,HY),UP,flip(q),q,(42.6,FL),(57.4,FL),.15) for q in circle],'vvpp',front=True)
def rp(h,a,**o):return K(h,a,(35.3,HAND),(35.3,HAND),(94,FL-.5),(94,FL-.5),t=.8,**o)
rh,ra=plank(62,94,FL-.5)                                    # from sitting up to a straight body, face up
M['Reverse plank']=Move([rp((55,84.5),250,head=258,hold=.3),rp(rh,ra,head=ra-22,hold=2)],'pppp',elbow=-1,knee=1)
M['Overhead arm claps']=Move([K((50,HY),UP,R(178),R(2),(42.6,FL),(57.4,FL),.42,.05),K((50,HY),UP,('a',286,302),('a',254,238),(42.6,FL),(57.4,FL),.42,.08)],'aapp',front=True,behind=True)

# --- Lower body
CLASP=('v',-5,13,7.2,9)                                     # hands together in front of the chest
def side_lunge(m):
    out=[dict(q) for q in sl(m)[:5]]
    for q in out:q.update(na=CLASP,fa=flip(CLASP))
    return out
M['Side lunges']=Move(side_lunge(1)[:4]+side_lunge(-1)[:4],'vvpp',front=True)
br=lambda h,a,**o:K(h,a,(57,HAND),(57,HAND),(75,FL),(75,FL),head=183,**o)
M['Glute bridges']=Move([br((56,86),180,t=.6,hold=.1),br((54.4,74.5),156.5,t=.6,hold=.35)],'pppp',elbow=-1,knee=-1)
foot=lambda J,t:([line(J['nl'][2],(60,FL+.8),9)],())         # the toes stay on the floor
ca=lambda x,y,**o:K((x,y-39.9),UP,DOWN,DOWN,(x,y),(x,y),**o)
M['Calf raises']=Move([ca(46,FL-.6,t=.5,hold=.15),ca(50.5,FL-10.5,t=.55,hold=.35)],'aapp',extra=foot)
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
M['Single leg squats']=Move([K((50,HY),UP,R(100),R(100),(50,FL),('a',112,104),.8,.1),K((63,66),238,R(182),R(182),(50,FL),('a',178,176),.8,.15,head=244)],'aapa',knee=1)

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
ALL=('la','ra','ll','rl')
def twist(m,**o):                                           # leaning back, both hands to one side
    h=(-3,20,18*m) if m else (5,29,0);return K3((0,10,0),-42,h,h,(29,14,5),(29,14,-5),turn=-70*m,**o)
M['Russian twists']=Solid([twist(1,t=.35,hold=.15),twist(0,t=.35),twist(-1,t=.35,hold=.15),twist(0,t=.35)],35,20,60,91,lines=ALL)
def ht(m,**o):                                              # on the back, bending to one side
    NEAR,FAR=(6,5),(-6,8);a,b=(NEAR,FAR) if m>0 else (FAR,NEAR)
    return K3((0,9.5,0),-72,(*a,14),(*b,-14),(18,5.3,8),(18,5.3,-8),side=17*m,nod=12,**o)
M['Heel touches']=Solid([ht(1,t=.4,hold=.15),ht(-1,t=.4,hold=.15)],180,45,42,86,lines=ALL)
UPA,TAB=R(272),('a',274,2)                                  # arms up, and the legs like a table
OVER,LONG=R(184),R(357)
M['Dead bug']=Move([lie(TAB,TAB,UPA,UPA,t=.6,hold=.08),lie(TAB,LONG,OVER,UPA,t=.6,hold=.2),lie(TAB,TAB,UPA,UPA,t=.6,hold=.08),lie(LONG,TAB,UPA,OVER,t=.6,hold=.2)],'aaaa')
AF,LB=R(184),R(358)
bd=[quad(R(90),R(90),t=.6,hold=.1),quad(AF,R(90),KN,LB,t=.6,hold=.35)]
M['Bird dog']=Move(both(bd),'aaaa')
M['Hollow body']=Move([still((52,85.5),180,R(-12),R(-12),R(-16),R(-16),head=214,curl=42)],'aaaa')
io=lambda a,f,**o:K((50,85),a,(26,HAND),(26,HAND),f,f,**o)
M['In and out abs']=Move([io(236,(66,70),t=.5,hold=.12,head=252),io(228,(88,79),t=.5,hold=.12,head=240)],'pppp',elbow=1,knee=-1)
def ears(turn,m=0):                                         # hands at the head, elbows out
    l=T(turn,-9,-8,3,-13);r=T(turn,9,-8,-3,-13)
    if m<0:l=T(turn,-8,12,-2,-3)                            # that elbow comes down
    if m>0:r=T(turn,8,12,2,-3)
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
def skate(m,**o):                                           # on one leg, the other crossing behind it
    x=lambda v:50+m*(v-50);a=UP-14*m;l,r=T(0,-8,12,-16,20),T(0,2,14,-9,19)
    if m<0:l,r=flip(r),flip(l)
    n,f=(x(30),FL),(x(12),FL-7);return K((x(36),59),a,l,r,n if m>0 else f,f if m>0 else n,**o)
sky=K((50,51),UP,('v',-7,13,-12,24),('v',7,13,12,24),(36,FL-9),(64,FL-9),.24)
M['Skaters']=Move([skate(1,t=.24,hold=.16),sky,skate(-1,t=.24,hold=.16),sky],'vvpp',front=True)
js=lambda h,a,arm,f=FL,**o:K(h,a,arm,arm,(50,f),(50,f),**o)
M['Jump squats']=Move([js((50,HY),UP,R(95),t=.5),js((34,70),307,R(358),t=.32,hold=.12,head=300),js((49,HY),275,R(95),t=.17),js((50,HY-13),UP,R(118),FL-13,t=.18),js((49.5,HY+1),272,R(100),t=.12)],'aapp',knee=-1)
def jack(z,y=0,**o):                                        # seen from behind and above, so the feet part
    a=22.4;return K3((39.9*cos(a),6+y+39.9*sin(a),0),90-a,(65,4.3,12),(65,4.3,-12),(0,6+y,z),(0,6+y,-z),nod=-6,poles=dict(la=(1,0,0),ra=(1,0,0)),**o)
M['Plank jacks']=Solid([jack(5,t=.17,hold=.12),jack(15,4,t=.17),jack(25,t=.17,hold=.12),jack(15,4,t=.17)],-37,27,85,86)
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
IN_,OUT_=('v',-6,13,6,8),('v',-10,10,-17,-2)
st=lambda x,l,r,arm=OUT_,ly=0,ry=0,**o:K((x,HY+1),UP,arm,flip(arm),(l,FL-ly),(r,FL-ry),**o)
M['Step touch']=Move([st(34,27,41,IN_,t=.22,hold=.06),st(43,27,57,ry=5,t=.22),st(50,33,67,t=.22,hold=.04),st(57,43,73,ly=5,t=.22),
  st(66,59,73,IN_,t=.22,hold=.06),st(57,43,73,ly=5,t=.22),st(50,33,67,t=.22,hold=.04),st(43,27,57,ry=5,t=.22)],'vvpp',front=True)
def steam(m,**o):                                           # the right knee comes up to the left elbow
    a=UP-9*m;l,r=ears(a-UP);e=T(a-UP,-3,14.5,0,-1)
    if m>0:l=e
    if m<0:r=flip(T(UP-a,-3,14.5,0,-1))
    k=('v',-9*m,-9,-7*m,10)
    return K((50,HY),a,l,r,k if m<0 else STL,k if m>0 else STR,**o)
M['Steam engine']=Move([steam(0,t=.32,hold=.04),steam(1,t=.32,hold=.1),steam(0,t=.32,hold=.04),steam(-1,t=.32,hold=.1)],'vvvv',front=True,bent=True,over=True,behind=True)
def mill(m,**o):                                            # the arms stay in line with the shoulders
    lean,side,turn=85*abs(m),28*m,-88*m;hip=(-8*abs(m),43,0);f,u,l=turned(lean,side,turn)
    L_,R_=[tuple(hip[i]+(TORSO+1)*u[i]+q*41*l[i] for i in range(3)) for q in(1,-1)]
    return K3(hip,lean,L_,R_,(0,5.3,24),(0,5.3,-24),side=side,turn=turn,**{'t':.2,**o})
M['Windmill']=Solid([mill(q*m,hold=h) for m in(1,-1) for q,h in((0,.05),(.33,0),(.67,0),(1,.25),(.67,0),(.33,0))],90,5,joined=True)
lj=[K((60,70),UP,F1,B1,(81,FL),(35,88.5),.2,.12),K((60,HY-3),UP,DOWN,DOWN,(66,FL-9),(52,FL-9),.2)]
M['Lunge jumps']=Move(both(lj),'aapp',knee=-1)

# --- Stretching
M['Forward fold']=Move([still((44,50.2),10,(59,HAND),(59,HAND),(50,FL),(50,FL),head=78,curl=46)],'pppp',elbow=1,knee=-1)
M['Downward dog']=Move([still((66,55),142,(20.5,HAND),(20.5,HAND),(86,FL),(86,FL),head=136)],'pppp')
M["Child's pose"]=Move([still((82,77),170,(24,HAND-.5),(24,HAND-.5),('a',142,2),('a',142,2),head=172)],'ppaa',elbow=-1)
M['Cobra']=Move([still((58,87),196,(31,HAND),(31,HAND),R(3),R(3),head=262,curl=62)],'ppaa',elbow=-1)
cat=lambda a,c,look,**o:K(QH,a,QA,QA,KN,KN,head=look,curl=c,**o)
M['Cat-cow']=Move([cat(234,-75,138,t=1.1,hold=.5),cat(159,75,228,t=1.1,hold=.5)],'ppaa',elbow=-1)
M['Butterfly']=Move([still((50,82),UP,('v',-3,14,5,31),('v',3,14,-5,31),('v',-20,-3,4,6),('v',20,-3,-4,6))],'vvvv',front=True,bent=True,over=True)
M['Knees to chest']=Move([still((55,85),180,(43,65),(43,65),('a',229,342),('a',229,342),head=186)],'ppaa',elbow=1)
M['Quad stretch']=Move([still((50,HY),273,(62.5,47.5),('a',172,176),('a',80,-38),R(90))],'paaa',elbow=1,over=True)
M['Hamstring stretch']=Move([still((74,84),238,(38,80),(38,80),R(175),R(175),head=226)],'ppaa',elbow=1)
M['Hip flexor stretch']=Move([still((52,70),268,(35,64),(35,64),('a',66,2),(33,FL),head=266)],'ppap',elbow=-1,knee=1)
M['Calf stretch']=Move([still((68,58),238,(25,36),(25,36),(92,FL),(50,FL),head=242)],'pppp',elbow=-1,knee=1,props=(('box',((13,-6),(20.4,95)),0,2),))
S_=dict(nl=(42.6,FL),fl=(57.4,FL))
front=lambda na,fa,a=UP,**o:still((50,HY),a,na,fa,S_['nl'],S_['fl'],**o)
M['Shoulder stretch']=Move([front(('v',15,6,30,9),('v',-1,15,-10.5,4))],'vvpp',front=True)
M['Triceps stretch']=Move([front(('v',-1,-15,8,-26),('v',3,-15,-9,-23))],'vvpp',front=True,behind=True)
M['Side bend']=Move([front(('v',-6,14,9,20),('a',250,212),246)],'vapp',front=True,behind=True)
SIT=dict(ll=(17,5.3,-13),rl=(39,6,-6))                      # the left foot over the right leg
M['Seated twist']=Solid([K3((0,10,0),0,(10,30,10),(16,31,-6),t=.8,hold=.3,**SIT),K3((0,10,0),-4,(-20,4.3,12),(16,24,14),turn=-65,t=.8,hold=1.8,**SIT)],30,15,65,90,lines=ALL)
M['Pigeon pose']=Move([still((58,83.5),234,(36,HAND),(36,HAND),('v',-20,3,-4,6),R(7),head=246)],'ppva',elbow=-1,over=True)
M['Tree pose']=Move([still((50,HY),UP,('a',286,302),('a',254,238),('v',-18,9,2,20),(52,FL))],'aavp',front=True,bent=True,behind=True)
M['Warrior II']=Move([still((44,66),UP,R(180),R(0),(16,FL),(84,FL))],'aapp',front=True,bent=True,knee=1)
M['Neck stretch']=Move([front(('v',-9,-12,4,-24.5),('v',3,14.5,4,29),head=246)],'vvpp',front=True,behind=True)
def door(x,lean,**o):                                       # the forearms stay on the door frame
    return K3((x,43,0),lean,(-3,87,27),(-3,87,-27),(-14,5.3,14),(18,5.3,-14),nod=-lean*.7,poles=dict(la=(0,-1,.3),ra=(0,-1,-.3)),t=.8,**o)
M['Chest stretch']=Solid([door(-3,0,hold=.3),door(5,15,hold=1.8)],65,6,50,91.5,joined=True,props=[(-6,z,106,6.5) for z in(36,-36)])
AF_=dict(ll=(-20,5.3,6.6),rl=(-20,5.3,-6.6),poles=dict(ll=(0,-1,0),rl=(0,-1,0)),t=.9)
M['Thread the needle']=Solid([K3((0,25.3,0),74,(30,4.3,12),(30,4.3,-12),hold=.3,**AF_),K3((-2,25.3,0),110,(22,4.3,-32),(44,4.3,-16),turn=55,hold=1.8,**AF_)],155,15,40,87)
if __name__=='__main__':sheet(list(M)[18:])   # a check sheet, as in exercises.py
