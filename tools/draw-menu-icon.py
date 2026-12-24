# Draws the launcher icon (25x25, black on transparent) from the app's own figures.
# python3 tools/draw-menu-icon.py OUT.png [exercise] [second]
import os,sys
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/mockup')
import body
from exercises import M
from PIL import Image,ImageDraw
out=sys.argv[1];name=sys.argv[2] if len(sys.argv)>2 else 'Jumping jacks';t=float(sys.argv[3]) if len(sys.argv)>3 else .45
S=16;im=Image.new('RGB',(25*S,25*S),(255,)*3)
sh=[s for s in M[name].shapes(t) if s[3]!=2];b=list(body.bounds(sh))
L,T,R,B=min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)
k=23/max(R-L,B-T);sh=[(a,p,w,c,1/2 if e else 0) for a,p,w,c,e in sh]
body.draw(ImageDraw.Draw(im),sh,12.5-(L+R)/2*k,12.5-(T+B)/2*k,k,S)
a=im.convert('L').resize((25,25),Image.BOX).point(lambda v:255 if v<128 else 0)
o=Image.new('RGBA',(25,25),(0,0,0,0));o.putalpha(a);o.save(out)
