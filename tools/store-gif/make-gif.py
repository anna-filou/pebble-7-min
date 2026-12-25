# make-gif.py IN.pkl OUT.gif [end seconds] : the recording as a GIF, in the colours the watch's screen shows
import sys,pickle,io
from PIL import Image
# How the watch's screen shows the colors (the pebble tool's own table)
FIX={
 (0, 0, 0): (0, 0, 0),
 (0, 0, 85): (0, 30, 65),
 (0, 0, 170): (0, 67, 135),
 (0, 0, 255): (0, 104, 202),
 (0, 85, 0): (43, 74, 44),
 (0, 85, 85): (39, 81, 79),
 (0, 85, 170): (22, 99, 141),
 (0, 85, 255): (0, 125, 206),
 (0, 170, 0): (94, 152, 96),
 (0, 170, 85): (92, 155, 114),
 (0, 170, 170): (87, 165, 162),
 (0, 170, 255): (76, 180, 219),
 (0, 255, 0): (142, 227, 145),
 (0, 255, 85): (142, 230, 158),
 (0, 255, 170): (138, 235, 192),
 (0, 255, 255): (132, 245, 241),
 (85, 0, 0): (74, 22, 27),
 (85, 0, 85): (72, 39, 72),
 (85, 0, 170): (64, 72, 138),
 (85, 0, 255): (47, 107, 204),
 (85, 85, 0): (86, 78, 54),
 (85, 85, 85): (84, 84, 84),
 (85, 85, 170): (79, 103, 144),
 (85, 85, 255): (65, 128, 208),
 (85, 170, 0): (117, 154, 100),
 (85, 170, 85): (117, 157, 118),
 (85, 170, 170): (113, 166, 164),
 (85, 170, 255): (105, 181, 221),
 (85, 255, 0): (158, 229, 148),
 (85, 255, 85): (157, 231, 160),
 (85, 255, 170): (155, 236, 194),
 (85, 255, 255): (149, 246, 242),
 (170, 0, 0): (153, 53, 63),
 (170, 0, 85): (152, 62, 90),
 (170, 0, 170): (149, 86, 148),
 (170, 0, 255): (143, 116, 210),
 (170, 85, 0): (157, 91, 77),
 (170, 85, 85): (157, 96, 100),
 (170, 85, 170): (154, 112, 153),
 (170, 85, 255): (149, 135, 213),
 (170, 170, 0): (175, 160, 114),
 (170, 170, 85): (174, 163, 130),
 (170, 170, 170): (171, 171, 171),
 (170, 170, 255): (167, 186, 226),
 (170, 255, 0): (201, 232, 157),
 (170, 255, 85): (201, 234, 167),
 (170, 255, 170): (199, 240, 200),
 (170, 255, 255): (195, 249, 247),
 (255, 0, 0): (227, 84, 98),
 (255, 0, 85): (226, 88, 116),
 (255, 0, 170): (225, 106, 163),
 (255, 0, 255): (222, 131, 220),
 (255, 85, 0): (230, 110, 107),
 (255, 85, 85): (230, 114, 124),
 (255, 85, 170): (227, 127, 167),
 (255, 85, 255): (225, 148, 223),
 (255, 170, 0): (241, 170, 134),
 (255, 170, 85): (241, 173, 147),
 (255, 170, 170): (239, 181, 184),
 (255, 170, 255): (236, 195, 235),
 (255, 255, 0): (255, 238, 171),
 (255, 255, 85): (255, 241, 181),
 (255, 255, 170): (255, 246, 211),
 (255, 255, 255): (255, 255, 255),
 }
seg,got=pickle.load(open(sys.argv[1],'rb'));end=float(sys.argv[3]) if len(sys.argv)>3 else 1e9
def play(t):
    p=0
    for a,d,c in seg:
        if t<a+d:return p+(t-a)/c,c
        p+=d/c
    return p,1
def norm(b):
    im=Image.open(io.BytesIO(b)).convert('RGB');m=max(e[1] for e in im.getextrema()) or 255
    return im.point(lambda p:85*min(3,round(p*3/m)))
P=[]
def rows(b):
    w=600;return [b[-i*w:][:w] if i>1 else b[-w:] for i in range(228,0,-1)]
def torn(i):                             # the top of one picture and the bottom of another
    if i<1 or i+1>=len(got):return False
    a,b,c=rows(got[i-1][1]),rows(got[i][1]),rows(got[i+1][1]);n=len(b)
    for x,y in ((a,c),(c,a)):
        k=0
        while k<n and b[k]==x[k]:k+=1
        if k<n and b[k:]==y[k:]:return True
    return False
import numpy as np
def lines(b):                            # the list's text, without the clock and whatever is selected
    a=np.asarray(norm(b).convert('L')).astype(int)[29:];return np.abs(np.diff(a,axis=1))
def moved(x,y):                          # x is y, scrolled
    n=len(x)
    for d in range(-70,71):
        u,v=(x[d:],y[:n-d]) if d>=0 else (x[:n+d],y[-d:])
        if (u==v).all():return True
    return False
def scroll_torn(i):
    j=i
    while got[j][2]<2:j-=1
    k=i
    while k<len(got)-1 and got[k][2]<2:k+=1
    c=[p==0 for p in norm(got[i][1]).convert('L').crop((195,29,196,228)).get_flattened_data()]
    if sum(u!=v for u,v in zip([False]+c,c+[False]))>2:return True      # more than one selected row
    f=lines(got[i][1]);return not any(moved(f,lines(got[q][1])) for q in (j,k))
LISTS=[(a,a+d) for a,d,c in seg if c==1]
TORN={i for i in range(len(got)) if got[i][2]<2 and torn(i)};TORN|={i for i in range(1,len(got)) if got[i][2]<2 and any(a<=got[i][0]<b for a,b in LISTS) and scroll_torn(i)};print('torn',len(TORN))
for i,(t,b,n) in enumerate(got):
    p,c=play(t)
    if (c>1 and n<2) or i in TORN or p>end:continue
    im=norm(b);k=im.tobytes()
    if P and P[-1][2]==k:continue
    if P and p-P[-1][0]<.03:P[-1]=(P[-1][0],im,k)
    else:P.append((p,im,k))
total=min(end,play(1e9)[0]);t=[round(x[0]*100) for x in P]+[round(total*100)];t[0]=0
cols=sorted({c for _,im,_ in P for _,c in im.getcolors()});pal=[v for c in cols for v in FIX[c]];ix={c:i for i,c in enumerate(cols)}
F=[]
for _,im,_ in P:
    q=Image.new('P',im.size);q.putpalette(pal+[0]*(768-len(pal)));q.putdata([ix[c] for c in im.get_flattened_data()]);F.append(q)
F[0].save(sys.argv[2],save_all=True,append_images=F[1:],duration=[10*(b-a) for a,b in zip(t,t[1:])],loop=0,optimize=False,disposal=1)
import os;print(len(F),'frames',total,'s',os.path.getsize(sys.argv[2])//1024,'KB',len(cols),'colours; longest',max(b-a for a,b in zip(t,t[1:]))*10,'ms')
