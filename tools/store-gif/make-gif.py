# make-gif.py IN.pkl OUT.gif [start seconds] : the recording as a GIF, in Pebble's bright colors. It ends
# shortly after the last movement
import sys,pickle,io
from PIL import Image
# The owner wants red and purple a bit more pastel
SOFTER={(255,0,0):(255,85,85),(170,0,170):(187,85,221),(255,85,255):(221,153,238)}
seg,got=pickle.load(open(sys.argv[1],'rb'));start=float(sys.argv[3]) if len(sys.argv)>3 else 0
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
    if (c>1 and n<2) or i in TORN:continue
    early=p<start;p=max(0,p-start)
    im=norm(b);k=im.tobytes()
    if P and P[-1][2]==k:continue
    if early:P=[(0,im,k)];continue       # what is on the screen at the start
    if P and p-P[-1][0]<.03:P[-1]=(P[-1][0],im,k)
    else:P.append((p,im,k))
total=P[-1][0]+.25;t=[round(x[0]*100) for x in P]+[round(total*100)];t[0]=0
cols=sorted({c for _,im,_ in P for _,c in im.getcolors()});pal=[v for c in cols for v in SOFTER.get(c,c)];ix={c:i for i,c in enumerate(cols)}
F=[]
for _,im,_ in P:
    q=Image.new('P',im.size);q.putpalette(pal+[0]*(768-len(pal)));q.putdata([ix[c] for c in im.get_flattened_data()]);F.append(q)
F[0].save(sys.argv[2],save_all=True,append_images=F[1:],duration=[10*(b-a) for a,b in zip(t,t[1:])],loop=0,optimize=False,disposal=1)
import os;print(len(F),'frames',total,'s',os.path.getsize(sys.argv[2])//1024,'KB',len(cols),'colours; longest',max(b-a for a,b in zip(t,t[1:]))*10,'ms')
