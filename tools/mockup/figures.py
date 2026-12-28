# All figures in motion, one GIF per type (mockups 38 to 42), with how many there are. Mockup 46 has the
# two that are only in 7-Minute Advanced.
# python3 tools/mockup/figures.py design/mockups
import glob,math,sys
from multiprocessing import Pool
sys.path[:0]=[__file__.rsplit('/',2)[0]]
from PIL import Image,ImageDraw,ImageFont
import body
from exercise_list import CLASSIC,MORE
from more_exercises import M
COLS,W,H,K,TOP=4,204,192,1.4,66                # a cell in pixels, and the scale of the figures
N,MS=160,60                              # every figure moves a whole number of times
def font(name,size): return ImageFont.truetype(next(iter(glob.glob('/usr/share/fonts/**/%s.ttf'%name,recursive=True))),size)
FONT,SMALL,SMALLER,TITLE=font('DejaVuSans-Bold',14),font('DejaVuSans',12),font('DejaVuSans',16),font('DejaVuSans-Bold',28)
NOTES={'sides':'left and right','jumps':'jumps','dumbbells':'dumbbells','kettlebell':'kettlebell','short_band':'short band','long_band':'long band'}
def cell(n,i):
    m=M[n];t=i*max(1,round(N*MS/1000/m.period))%N/N*m.period
    P=[b for k in range(40) for b in body.bounds(m.shapes(m.period*k/40))]
    x0,x1=min(b[0] for b in P),max(b[2] for b in P)
    im=Image.new('RGB',(W*2,H*2),'white');d=ImageDraw.Draw(im)
    body.draw(d,m.shapes(t),W/2-(x0+x1)/2*K,H-14-96*K,K,2)
    return im.convert('L').resize((W,H),Image.LANCZOS)
def frame(a):
    title,rows,i=a;h=H+44;im=Image.new('L',(COLS*W+4,-(-len(rows)//COLS)*h+4+TOP),120);d=ImageDraw.Draw(im)
    d.rectangle((0,0,im.width,TOP),fill=255);d.text((14,10),'%s: %d'%(title,len(rows)),fill=0,font=TITLE)
    count={w:sum(w in note for _,note in rows) for w in NOTES}
    d.text((14,42),', '.join('%d %s'%(n,{'sides':'left and right','jumps':'jumps','dumbbells':'dumbbells','kettlebell':'kettlebell','short_band':'short band','long_band':'long band'}[w]) for w,n in count.items() if n),fill=70,font=SMALLER)
    for j,(n,note) in enumerate(rows):
        x,y=j%COLS*W+4,j//COLS*h+4+TOP
        d.rectangle((x,y,x+W-5,y+h-5),fill=255);im.paste(cell(n,i).crop((2,0,W-2,H-1)),(x,y+41))
        d.text((x+W/2-2,y+7),n,fill=0,font=FONT,anchor='ma')
        d.text((x+W/2-2,y+25),', '.join(NOTES[w] for w in NOTES if w in note).replace('dumbbells, kettle','dumbbells or kettle').replace('left and right, dumbbells or','L/R, dumbbells or'),fill=90,font=SMALL,anchor='ma')
    return im.quantize(8)
if __name__=='__main__':
    with Pool() as pool:
        for k,g,title in ((38,'UPPER_BODY','Upper body'),(39,'LOWER_BODY','Lower body'),(40,'CORE','Core'),(41,'CARDIO','Cardio'),(42,'STRETCHING','Stretching'),(46,'NONE','Only in 7-Minute Advanced')):
            rows=[(n,note) for n,t,note in CLASSIC+MORE if t==g];print(title,len(rows))
            fs=pool.map(frame,[(title,rows,i) for i in range(N)],chunksize=8)
            fs[0].save('%s/%d-figures-%s.gif'%(sys.argv[1],k,title.lower().replace(' ','-')),save_all=True,append_images=fs[1:],duration=MS,loop=0)
