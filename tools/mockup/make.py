# Makes the mockup sheets: python3 tools/mockup/make.py design/mockups
# (needs Pillow and the Pebble SDK). settings.html is the phone page's mockup.
from draw import *
O=sys.argv[1]+'/'
hl='Push-up, row, burpee'
sheet([[(f('Jumping jacks',.7,21,fr=1),n+': work'),(f('Deadlift, curl, press',.4,12,side='right',fr=0),'long name'),(f('Side plank',.6,6,True,'left'),'rest')] for f,n in((A,'A'),(B,'B'),(C,'C'))],O+'1-layouts.png','Three layouts for the workout screen (Pebble Time 2)',sub='Orange = work, blue = rest. The circle empties clockwise. Shown at 2x.')
def menu():
    s=Scr(200,228);s.text('10:30','24b',10,-2);s.text('/ TUE 22','24',60,-2)
    ImageDraw.Draw(s.im).rectangle([0,28,200,82],fill=K)
    for i,(a,b) in enumerate([('Classic','12 exercises, 8 min'),('Advanced','Dumbbells, 8 min'),('Back day','6 exercises, 4 min')]):
        y=28+i*54;c=W_ if i==0 else K;s.text(a,'28b',10,y,c=c);s.text(b,'18',10,y+28,c=c)
    return s
def ready():
    s=A('Jumping jacks',.8,8,True);return s
def done():
    s=Scr(200,228,GRN);s.fig('Push-up, row, burpee',100,80,120,1,bg=GRN);s.text('Done','36b',100,140,'c');s.text('Classic, 8 min','24',100,180,'c');return s
sheet([[(menu(),'1. Pick a workout\nUP/DOWN, SELECT'),(ready(),'2. Get ready (10 s)'),(A('Jumping jacks',.7,21,fr=1),'3. Work (30 s)\nfigure moves')],
 [(A('Wall sit',.5,5,True),'4. Rest (10 s)\nshows what’s next'),(A('Jumping jacks',.7,21,pause=True,fr=0),'5. SELECT pauses:\nback, resume, skip'),(done(),'6. Done')]],O+'2-flow.png','The whole workout, in layout A',sub='A buzz marks every change from work to rest and back.')
def cell(n,side=None,sec=None):
    k=len(F[n]);w=max(260,k*122);im=Image.new('RGB',(w,190),W_)
    for i in range(k):
        s=Scr(120,120);s.fig(n,60,61,112,i,side);im.paste(s.im,((w-k*122)//2+i*122+1,4))
    s=Scr(w,60);s.wrap(label(n,side)+(f', {sec} s' if sec else ''),'24b',w//2,2,w-10,26);im.paste(s.im,(0,128));return im.convert('RGBA')
cl=[(cell(n),'') for n in CLASSIC];ad=[(cell(a[0],a[2] if len(a)>2 else None,a[1]),'') for a in ADV]
sheet([cl[i:i+4] for i in range(0,12,4)],O+'3-figures-classic.png','Classic: 12 exercises, 30 s each, 10 s rest',k=1,pad=16,sub='Two frames per exercise; the watch alternates between them.')
sheet([ad[:3],ad[3:5],ad[5:7],ad[7:]],O+'4-figures-advanced.png','Advanced: 8 exercises, 9 steps, needs two dumbbells',k=1,pad=16,sub='Redrawn after the New York Times chart. Two to four frames each; sides are mirrored.')
def small(w,h,bw,rnd,rest):
    s=Scr(w,h,bw=bw,round_=rnd);n='Push-up and rotation' if not rest else 'Wall sit';fr=0 if rest else 1;col=BLU if rest else (K if bw else ORG)
    if rnd:
        r=w//2-3;th=12 if w==180 else 15;s.ring(w//2,h//2,r,th,.6,col)
        big=w==260;s.fig(n,w//2,int(h*.40),int(w*.46),fr);f='28b' if big else '24b';y=int(h*.63)
        if rest:s.text('Next','24' if big else '18',w//2,y-4,'c');s.wrap(n,f,w//2,y+(20 if big else 14),int(w*.7),24)
        else:s.wrap(n,f,w//2,y,int(w*(.66 if big else .7)),28 if big else 23)
    else:
        s.ring(72,56,54,11,.6,col);s.fig(n,72,57,80,fr);s.text('18' if not rest else '6','L20',143,1,'r')
        if rest:s.text('Next','18',72,109,'c');s.wrap(n,'24b',72,130,142,24)
        else:s.wrap(n,'24b',72,112,142,25)
    return s
sheet([[(small(144,168,False,False,r),'Pebble Time'),(small(144,168,True,False,r),'Pebble 2 / 2 Duo'),(small(180,180,False,True,r),'Time Round'),(small(260,260,False,True,r),'Round 2')] for r in(False,True)],O+'5-other-watches.png','Layout A on the other watches',sub='Top: work. Bottom: rest. On black and white, work is solid and rest is checkered.')

def trio(st,name,**o):
    return [(V(st,'Jumping jacks',.7,21,fr=1,**o),name),(V(st,'Deadlift, curl, press',.4,24,side='right',fr=2,**o),'work'),(V(st,'Side plank',.6,6,True,'left',0,**o),'rest')]
sheet([trio('plain','B1 As before')+trio('full','B2 Colour to the edges'),trio('flat','B3 Flat, no lines')+trio('sticker','B4 No disc, bigger figure'),trio('rays','B5 Sunburst: 30 rays that go one by one')+trio('dark','B6 Dark')],O+'7-b-variations.png','Six variations on layout B (Pebble Time 2)',sub='Left to right in each: work, work, rest. Orange = work, blue = rest.')
PAL=[('Orange / blue',(ORG,BLU)),('Green / yellow',((85,255,85),(255,255,85))),('Pink / mint',((255,85,170),(85,255,170))),('Yellow / sky',((255,255,0),(85,255,255)))]
sheet([[(V('full','Wall sit' if r else 'Jumping jacks',.7,7 if r else 21,rest=r,fr=0 if r else 1,cols=c),n+(': rest' if r else ': work')) for n,c in PAL] for r in(False,True)]+[[(V('full','Squats',.5,15,fr=1),'Solid head'),(V('full','Squats',.5,15,fr=1,whead=True),'White head, like your app now'),(V('full','Reverse lunge and twist',.6,6,True,fr=1),'Longest name, at rest'),(V('full','Reverse lunge and twist',.4,12,fr=1),'Longest name, at work')]],O+'8-colours-and-figure.png','Colour pairs and figure style, shown on B2',sub='Any pair and either head goes with any of the six variations.')
