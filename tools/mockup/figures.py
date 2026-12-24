# All figures of the random workouts in motion, one GIF per type (mockups 38 to 42).
# python3 tools/mockup/figures.py design/mockups
import glob,math,sys
from multiprocessing import Pool
sys.path[:0]=[__file__.rsplit('/',2)[0]]
from PIL import Image,ImageDraw,ImageFont
import body
from exercise_list import CLASSIC,MORE
from more_exercises import M
COLS,W,H,K=3,232,226,1.62                # a cell in pixels, and the scale of the figures
N,MS=160,60                              # every figure moves a whole number of times
FONT=ImageFont.truetype(next(iter(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True))),16)
def cell(n,i):
    m=M[n];t=i*max(1,round(N*MS/1000/m.period))%N/N*m.period
    P=[b for k in range(40) for b in body.bounds(m.shapes(m.period*k/40))]
    x0,x1=min(b[0] for b in P),max(b[2] for b in P)
    im=Image.new('RGB',(W*2,H*2),'white');d=ImageDraw.Draw(im)
    body.draw(d,m.shapes(t),W/2-(x0+x1)/2*K,H-14-96*K,K,2)
    return im.convert('L').resize((W,H),Image.LANCZOS)
def frame(a):
    names,i=a;h=H+30;im=Image.new('L',(COLS*W+4,-(-len(names)//COLS)*h+4),120);d=ImageDraw.Draw(im)
    for j,n in enumerate(names):
        x,y=j%COLS*W+4,j//COLS*h+4
        d.rectangle((x,y,x+W-5,y+h-5),fill=255);im.paste(cell(n,i).crop((2,0,W-2,H-1)),(x,y+27))
        d.text((x+W/2-2,y+7),n,fill=0,font=FONT,anchor='ma')
    return im.quantize(8)
if __name__=='__main__':
    with Pool() as pool:
        for k,g in enumerate(['UPPER_BODY','LOWER_BODY','CORE','CARDIO','STRETCHING']):
            names=[n for n,t,_ in CLASSIC+MORE if t==g];fs=pool.map(frame,[(names,i) for i in range(N)],chunksize=8)
            fs[0].save('%s/%d-figures-%s.gif'%(sys.argv[1],38+k,g.lower().replace('_','-')),save_all=True,append_images=fs[1:],duration=MS,loop=0)
