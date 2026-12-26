# The exercises as key poses for body.py. Side views unless front=True.
from body import *
R=lambda a:('a',a,a)
UP=270                         # an upright torso
HY=FL-39.9                     # hip height when standing
def plank(sy,foot=98,fy=88.5):
    """Hip and torso angle of a straight body from the feet to a shoulder at height sy."""
    a=math.degrees(math.asin((fy-sy)/(TORSO+39.9)));h=add((foot,fy),180+a,39.9);return h,180+a
M={}
# --- Classic
jj=lambda y,arm,x,fy,**o:K((50,y),UP,('a',*arm),('a',180-arm[0],180-arm[1]+360),(50-x,fy),(50+x,fy),**o)
# crouch, take off, fly with the feet apart, land wide; and the same back
M['Jumping jacks']=Move([jj(HY+3,(108,100),7.4,FL,t=.13,hold=.03),jj(HY-2,(140,136),10,FL-2,t=.16),jj(HY-11,(200,212),20,FL-13,t=.15),jj(HY+4.5,(242,258),27,FL,t=.13,hold=.03),
  jj(HY-1,(228,244),24,FL-2,t=.16),jj(HY-11,(180,184),15,FL-13,t=.15)],front=True,props=(('box',((20,97),(80,99)),0,2),))
wall=(('box',((76.5,-14),(83,95)),0,2),)
M['Wall sit']=Move([K((67,FL-20),UP,('a',118,170),('a',118,170),(47,FL),(47,FL),1)],knee=1,props=wall)
hi,ha=plank(62.3);lo,la=plank(77)
P=lambda h,a,**o:K(h,a,(34,HAND),(34,HAND),(98,88.5),(98,88.5),**o)
M['Push-ups']=Move([P(hi,ha,t=.7,hold=.1,head=ha-4),P(lo,la,t=.6,hold=.05,head=la+4)],'pppp',elbow=-1)
def crunch(curl,look,elbow,**o):   # the hips and the lower back stay on the floor, only the upper back curls
    h=(55,85);s=spine(h,180,curl)[-1];hd=add(s,look,NECK)
    return K(h,180,add(hd,look+elbow,4),add(hd,look+elbow,4),(80,FL),(80,FL),head=look,curl=curl,**o)
M['Crunches']=Move([crunch(0,186,60,t=.7,hold=.15),crunch(50,236,60,t=.7,hold=.25)],'aapp',elbow=1,knee=-1)
box=(('box',((62,76),(100,95)),0,2),);BT=76-5.3
A1=('a',70,40);A2=('a',112,75);A0=('a',95,85)
su=[K((44,HY),UP,A0,A0,(44,FL),(44,FL),.35,.08),K((46,HY),272,A2,A1,(56,65),(44,FL),.3),K((52,HY-1),276,A2,A1,(74,BT),(44,FL),.32),
    K((68,36),274,A0,A0,(74,BT),(54,68),.32),K((76,BT-39.9),UP,A0,A0,(76,BT),(76,BT),.35,.12)]
back=[dict(q,hold=0) for q in su[3:0:-1]]
swap=lambda q:dict(q,na=q['fa'],fa=q['na'],nl=q['fl'],fl=q['nl'])
M['Step-ups']=Move(su+back+[swap(q) for q in su+back],'aapp',knee=-1,props=box)
def squat(u,left=False):
    """Hip, torso angle and head angle of a squat, from 0 (standing) to 1 (down), with the feet at x = 50. The hips
    go back first; the knees go forward a little, and last. The shoulders stay above the feet. left: faces left."""
    if u==0:return (50,HY),UP,UP
    shin,thigh=15*u**1.6,84*u;x=50+20*sin(shin)-20*sin(thigh);y=FL-20*cos(shin)-20*cos(thigh)
    a=UP+math.degrees(math.asin((50+3*u-x)/TORSO));h=a-7*u
    return ((100-x,y),540-a,540-h) if left else ((x,y),a,h)
def squats(pose,down=.8,up=.75,hold=.12):
    """The key poses of a squat, down and up again. pose(u, t=, hold=) makes one."""
    return [pose(0,t=down*.32,hold=hold),pose(.3,t=down*.32),pose(.65,t=down*.36),pose(1,t=up*.36,hold=hold),pose(.65,t=up*.32),pose(.3,t=up*.32)]
def sq(u,**o):
    h,a,q=squat(u);arm=R(92-94*min(1,1.15*u));return K(h,a,arm,arm,(50,FL),(50,FL),head=q,**o)
M['Squats']=Move(squats(sq),'aapp',knee=-1)
chair=(('line',((61,69),(88,69)),4,0),('line',((64,69),(64,93)),4,0),('line',((88,34),(88,93)),4,0))
dip=lambda y,**o:K((48,y+29),UP,(62,63.5),(62,63.5),(19,FL),(19,FL),**o)
M['Triceps dips']=Move([dip(36.5,t=.7,hold=.1),dip(49.5,t=.65,hold=.05)],'pppp',elbow=-1,knee=1,props=chair)
h,a=plank(75.6);s_=add(h,a,TORSO)
M['Plank']=Move([K(h,a,('a',90,180),('a',90,180),(98,88.5),(98,88.5),1,head=a-6)])
F1,B1=('a',58,332),('a',138,48)          # elbows stay bent, arms swing past the body
M['High knees']=Move([K((50,HY),273,B1,F1,('a',2,96),R(91),.36,.03),K((50,HY),273,F1,B1,R(91),('a',2,96),.36,.03)],'aaaa',knee=-1)
AL=('a',97,84)
lu=[K((38,HY),UP,AL,AL,(38,FL),(38,FL),.3,.12),K((44,HY+2),UP,AL,AL,(62,83),(38,FL),.35),K((62,70),UP,AL,AL,(83,FL),(37,88.5),.4,.18),K((46,HY+3),UP,AL,AL,(64,83),(38,FL),.3)]
M['Lunges']=Move(lu+[swap(q) for q in lu],'aapp',knee=-1)
pr=K(hi,ha,(34,HAND),(34,HAND),(98,88.5),(98,88.5),.6,.05,head=ha-4)
pt=[pr,P(lo,la,t=.55,head=la+4),dict(pr,t=.6),K(hi,ha,R(274),(34,HAND),(98,88.5),(98,88.5),.6,.4,head=ha-4)]
M['Push-up and rotation']=Move(pt+[swap(q) for q in pt],'vvpp',elbow=-1)   # the arms take turns
class SidePlank:
    """The front view of a standing figure, tipped onto its side: the chest faces the viewer.
    top: hip, up or along (the free arm). fore: side or front (the forearm on the floor)."""
    period=1
    def __init__(s,top='along',fore=(-10,9,10),up=25):
        s.top,s.fore,s.up=top,fore,up
    def shapes(s,t,mirror=False):
        th=next(a/10 for a in range(100,400) if (69+UP4)*sin(a/10)>=s.up-1+6*cos(a/10))
        y0=FL-6*cos(th);P=lambda u,v:(99-u*cos(th)+v*sin(th),y0-u*sin(th)-v*cos(th))  # u: from the feet, v: upwards
        o=[];L=lambda pts,w,c=0,e=0:o.append(('line',list(pts),w,c,e))
        A,B=P(69+UP4,12),P(69+UP4,-12)
        L((P(40,6.6),P(0,6.6)),WL);L((P(40,-6.6),P(0,-6.6)),WL)
        o.append(('poly',[P(69+UP4,10),P(69+UP4,-10),P(39,-12),P(39,12)],0,0,0))
        E=(B[0],HAND)
        if s.fore=='side':L((B,E,(E[0]-15,E[1])),WA)
        else:                       # towards the viewer: shorter, slanting down the screen
            E=(B[0],FL+1-s.fore[1]);L((B,E),WA);L((E,(E[0]+s.fore[0],E[1]+s.fore[1])),s.fore[2])
        L((A,B),WA)
        o.append(('dot',[P(69+UP4+NECKF,0)],2*HEAD,1,1.6));o.append(('dot',[P(69+UP4+NECKF,0)],2*HEAD,0,0))
        if s.top=='hip':L((A,P(56,25),P(43,11)),WA)
        if s.top=='up':L((A,(A[0],A[1]-29)),WA)
        if s.top=='along':L((P(66+UP4,14.5),P(38+UP4,17.5)),WA,1,1.5);L((A,P(66+UP4,14.5),P(38+UP4,17.5)),WA)
        if mirror:o=[(k,[(100-x,y) for x,y in p],w,c,e) for k,p,w,c,e in o]
        return o
M['Side plank']=SidePlank()
# --- Advanced, after the New York Times chart
D1=('a',93,88)
rl=[K((52,HY),UP,D1,D1,(52,FL),(52,FL),.35,.15),K((44,HY+4),290,D1,D1,(52,FL),(28,82),.45),
    K((35,66),350,('v',2,14.5,4,29),(80,HAND),(50,FL),(-3,87.5),.6,.3,head=352),     # both hands on the floor
    K((35,66),350,('v',0,-15,0,-29),(80,HAND),(50,FL),(-3,87.5),.55,.6,head=342),   # one arm up to the ceiling
    K((44,HY+4),295,D1,D1,(52,FL),(28,82),.4)]
M['Reverse lunge and twist']=Move(rl+[swap(q) for q in rl],'vvpp',elbow=1,knee=-1)
G=(34,DB);hb,hba=plank(60.5);lb,lba=plank(76)
b=lambda h,a,na=G,fa=G,f=(98,88.5),**o:K(h,a,na,fa,f,f,**o)
ROW=(46,65)
M['Push-up, row, burpee']=Move([b(hb,hba,t=.6),b(lb,lba,t=.55,head=lba+4),b(hb,hba,t=.4,hold=.05),b(hb,hba,na=ROW,t=.4,hold=.12),b(hb,hba,t=.4),b(hb,hba,fa=ROW,t=.4,hold=.12),
  b(hb,hba,t=.25,hold=.05),b((70,58),190,f=(74,80),t=.2),b((62,69),197,f=(50,FL),t=.45,hold=.05),b((50,HY),UP,(47,HY),(47,HY),(50,FL),t=.18),b((50,HY-9),UP,(47,HY-9),(47,HY-9),(50,FL-9),t=.2),b((50,HY),UP,(47,HY),(47,HY),(50,FL),t=.45),
  b((62,69),197,f=(50,FL),t=.2,hold=.05),b((70,58),190,f=(74,80),t=.25)],'pppp',elbow=-1,knee=1,hands='d')
H0=('a',92,95)
dl=lambda h,a,arm,fl,**o:K(h,a,arm,arm,(52,FL),fl,**o)
std=dl((52,HY),UP,H0,R(90),t=.8,hold=.1)
M['Deadlift, curl, press']=Move([std,dl((56,HY+1),192,R(90),R(-6),t=.8,hold=.15,head=200),std,dl((52,HY),UP,('a',88,215),R(90),t=.55,hold=.05),dl((52,HY),UP,('a',256,266),R(90),t=.55,hold=.15),dl((52,HY),UP,('a',88,215),R(90),t=.55)],'aapa',knee=1,hands='d')
# one arm forward, past the head, in line with the body; the arms take turns, quickly
pl=lambda na,fa,**o:K(hi,ha,na,fa,(98,88.5),(98,88.5),**o)
DN=('v',0,15,0,28.4);MD=('v',-13,11,-26,21);FW=('v',-20,-.5,-41,-1)
def lift(o):return [pl(*o(DN),t=.2,hold=.12),pl(*o(MD),t=.22),pl(*o(FW),t=.22,hold=.4),pl(*o(MD),t=.2)]
M['Plank with arm lift']=Move(lift(lambda a:(a,DN))+lift(lambda a:(DN,a)),'vvpp')
def lat(x,y,l,r,up=0,**o):
    a=(('v',-3,-17,-3,-36),('v',3,-17,3,-36)) if up else (('v',-3.6,14.5,-4.1,.5),('v',3.6,14.5,4.1,.5))  # straight up
    return K((x,y),UP,*a,l,r,**o)
s0=lambda **o:lat(50,HY,(42.6,FL),(57.4,FL),**o)
# a wide step to one side: that knee bends, the other leg stays straight; then the press
def sl(m):
    x=lambda v:50+m*(v-50);f=lambda *q,**o:lat(x(q[0]),q[1],*((q[2],q[3]) if m>0 else ((x(q[3][0]),q[3][1]),(x(q[2][0]),q[2][1]))),**o)
    mid=lambda **o:f(35,HY+3.5,(20,82),(57.4,FL),**o)
    return [s0(t=.4,hold=.1),mid(t=.4),f(16,69.5,(5,FL),(57.4,FL),t=.45,hold=.3),mid(t=.4),s0(t=.5,hold=.1),s0(up=1,t=.5,hold=.25)]
M['Side lunge, press']=Move(sl(1)+sl(-1),'vvpp',front=True,knee=1,hands='e')
rw=lambda na,fa,**o:K((62,56),205,na,fa,(56,FL),(56,FL),head=200,**o)
RU=('a',338,100)
M['Bent-over row']=Move([rw(R(90),R(90),t=.55,hold=.1),rw(RU,R(90),t=.55,hold=.15),rw(R(90),R(90),t=.55,hold=.1),rw(R(90),RU,t=.55,hold=.15)],'aapp',knee=1,hands='d')
CLASSIC=['Jumping jacks','Wall sit','Push-ups','Crunches','Step-ups','Squats','Triceps dips','Plank','High knees','Lunges','Push-up and rotation','Side plank']
ADV=[('Reverse lunge and twist',30),('Side plank',30,'left'),('Push-up, row, burpee',60),('Side plank',30,'right'),('Deadlift, curl, press',60,'left'),('Deadlift, curl, press',60,'right'),('Plank with arm lift',30),('Side lunge, press',60),('Bent-over row',60)]
def sheet(names):              # a check sheet: python3 exercises.py out.png [first] [last]
    import sys
    from PIL import Image,ImageDraw
    names=names[int(sys.argv[2]) if len(sys.argv)>2 else 0:int(sys.argv[3]) if len(sys.argv)>3 else 99]
    C=12;S=4;W=Image.new('RGB',(C*130,len(names)*126),(255,255,255))
    for r,n in enumerate(names):
        for c in range(C):
            im=Image.new('RGB',(130*S,126*S),(255,255,255));draw(ImageDraw.Draw(im),M[n].shapes(M[n].period*c/C),14,22,1,S)
            W.paste(im.resize((130,126),Image.BOX),(c*130,r*126))
    W.save(sys.argv[1])
if __name__=='__main__':sheet(list(M))
