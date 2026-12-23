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
M['Jumping jacks']=Move([K((50,HY),UP,('a',102,92),('a',78,88),(44.2,FL),(55.8,FL),.42,.06),
  K((50,HY),UP,('a',228,267),('a',312,273),(28,FL-1),(72,FL-1),.42,.06)],front=True)
wall=(('box',((76.5,-14),(83,95)),0,2),)
M['Wall sit']=Move([K((67,FL-20),UP,('a',118,170),('a',118,170),(47,FL),(47,FL),1)],knee=1,props=wall)
hi,ha=plank(62.3);lo,la=plank(77)
P=lambda h,a,**o:K(h,a,(34,HAND),(34,HAND),(98,88.5),(98,88.5),**o)
M['Push-ups']=Move([P(hi,ha,t=.7,hold=.1,head=ha-4),P(lo,la,t=.6,hold=.05,head=la+4)],'pppp',elbow=-1)
def crunch(a,**o):
    h=(55,86);s=add(h,a,TORSO);hd=add(s,a+6,NECK);return K(h,a,add(hd,a+30,1),add(hd,a+30,1),(83,FL),(83,FL),head=a+6,**o)
M['Crunches']=Move([crunch(181,t=.7,hold=.1),crunch(222,t=.7,hold=.2)],'aapp',elbow=1,knee=-1)
box=(('box',((62,76),(100,95)),0,2),);BT=76-5.3
A1=('a',70,40);A2=('a',112,75);A0=('a',95,85)
su=[K((44,HY),UP,A0,A0,(44,FL),(44,FL),.35,.08),K((46,HY),272,A2,A1,(56,65),(44,FL),.3),K((52,HY-1),276,A2,A1,(74,BT),(44,FL),.32),
    K((68,36),274,A0,A0,(74,BT),(54,68),.32),K((76,BT-39.9),UP,A0,A0,(76,BT),(76,BT),.35,.12)]
back=[dict(q,hold=0) for q in su[3:0:-1]]
swap=lambda q:dict(q,na=q['fa'],fa=q['na'],nl=q['fl'],fl=q['nl'])
M['Step-ups']=Move(su+back+[swap(q) for q in su+back],'aapp',knee=-1,props=box)
M['Squats']=Move([K((50,HY),UP,R(92),R(92),(50,FL),(50,FL),.8,.12),K((34,70),307,R(358),R(358),(50,FL),(50,FL),.75,.12,head=300)],'aapp',knee=-1)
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
M['Push-up and rotation']=Move([pr,P(lo,la,t=.55,head=la+4),dict(pr,t=.6),K(hi,ha,R(274),(34,HAND),(98,88.5),(98,88.5),.6,.4,head=ha-4)],'vppp',elbow=-1)
sh_,sa=plank(75.6)
M['Side plank']=Move([K(sh_,sa,R(272),('a',90,180),(98,88.5),(98,88.5),1)])
# --- Advanced, after the New York Times chart
D1=('a',93,88)
rl=[K((55,HY),UP,D1,D1,(55,FL),(55,FL),.35,.15),K((46,HY+4),285,D1,D1,(30,82),(55,FL),.4),
    K((36,66),350,('a',88,125),(84,HAND),(0,87.5),(55,FL),.55,.35,head=354),       # elbow down to the front foot
    K((36,66),350,R(270),(84,HAND),(0,87.5),(55,FL),.5,.55,head=342),               # same arm up to the ceiling
    K((46,HY+4),290,D1,D1,(30,82),(55,FL),.35)]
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
hd=dict(head=157)
pl=lambda na,fa,**o:K(hi,ha,na,fa,(98,88.5),(98,88.5),**hd,**o)
DN=R(88);FW=R(208)
M['Plank with arm lift']=Move([pl(DN,DN,t=.6,hold=.15),pl(FW,DN,t=.6,hold=.45),pl(DN,DN,t=.6,hold=.15),pl(DN,FW,t=.6,hold=.45)],'aapp',elbow=-1)
def lat(x,y,l,r,up=0,**o):
    a=(('a',250,262),('a',290,278)) if up else (('a',138,252),('a',42,288))
    return K((x,y),UP,*a,l,r,**o)
s0=lambda **o:lat(50,HY,(44,FL),(56,FL),**o)
M['Lunge, triceps press']=Move([s0(t=.35,hold=.05),lat(36,HY+2.3,(16,84),(56,FL),t=.35),lat(21.2,62.5,(1,FL),(56,FL),t=.4,hold=.15),lat(36,HY+2.3,(16,84),(56,FL),t=.35),s0(t=.55,hold=.05),s0(up=1,t=.55,hold=.15),
  s0(t=.35,hold=.05),lat(64,HY+2.3,(44,FL),(84,84),t=.35),lat(78.8,62.5,(44,FL),(99,FL),t=.4,hold=.15),lat(64,HY+2.3,(44,FL),(84,84),t=.35),s0(t=.55,hold=.05),s0(up=1,t=.55,hold=.15)],'aapp',front=True,knee=1,hands='b')
rw=lambda na,fa,**o:K((62,56),205,na,fa,(56,FL),(56,FL),head=200,**o)
RU=('a',338,100)
M['Bent-over row']=Move([rw(R(90),R(90),t=.55,hold=.1),rw(RU,R(90),t=.55,hold=.15),rw(R(90),R(90),t=.55,hold=.1),rw(R(90),RU,t=.55,hold=.15)],'aapp',knee=1,hands='d')
CLASSIC=['Jumping jacks','Wall sit','Push-ups','Crunches','Step-ups','Squats','Triceps dips','Plank','High knees','Lunges','Push-up and rotation','Side plank']
ADV=[('Reverse lunge and twist',30),('Side plank',30,'left'),('Push-up, row, burpee',60),('Side plank',30,'right'),('Deadlift, curl, press',60,'left'),('Deadlift, curl, press',60,'right'),('Plank with arm lift',30),('Lunge, triceps press',60),('Bent-over row',60)]
if __name__=='__main__':       # a check sheet: python3 exercises.py out.png [first] [last]
    import sys
    from PIL import Image,ImageDraw
    names=list(M)[int(sys.argv[2]) if len(sys.argv)>2 else 0:int(sys.argv[3]) if len(sys.argv)>3 else 99]
    C=12;S=4;W=Image.new('RGB',(C*130,len(names)*126),(255,255,255))
    for r,n in enumerate(names):
        for c in range(C):
            im=Image.new('RGB',(130*S,126*S),(255,255,255));draw(ImageDraw.Draw(im),M[n].shapes(M[n].period*c/C),14,22,1,S)
            W.paste(im.resize((130,126),Image.BOX),(c*130,r*126))
    W.save(sys.argv[1])
