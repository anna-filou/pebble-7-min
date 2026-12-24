# Turns the drawn exercises (tools/mockup/exercises.py) into what the app uses:
#
#   shared/figures/*.pdc        one moving figure per exercise, in Pebble's own vector
#                               format for animations (Pebble Draw Commands)
#   shared/c/exercise_list.h    the exercises' names and figures, for the watch
#   shared/js/exercise-list.js  the same names, for the settings page on the phone
#   apps/*/package.json         the figures each app has (only that part is changed)
#
# Run it after changing a figure or a name:  python3 tools/export-figures.py
#
# The figures are stored 4 times larger than they are drawn, because the watch scales
# them to its screen (shared/c/figure.c). A person standing is about 104 units high.
import json,math,os,struct,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode=True
sys.path.insert(0,ROOT+'/tools/mockup')
from exercises import M,CLASSIC,ADV
SCALE=4                        # units in the file for 1 unit of the drawing
FPS=16                         # frames a second
EDGE=1/1.15                    # the white edges are drawn for the size on a Pebble Time 2
COLOR=(0b11000000,0b11111111,0b11101010)     # black, white, light grey, as Pebble stores them
CLEAR=0
def command(points,color,width=0,fill=False,closed=False):
    """A path with points in eighths of a unit."""
    f='<BBBBBHH';p=[(round(x*SCALE*8),round(y*SCALE*8)) for x,y in points]
    return struct.pack(f,3,0,COLOR[color] if width else CLEAR,round(width*SCALE),COLOR[color] if fill else CLEAR,0 if closed else 1,len(p))+b''.join(struct.pack('<hh',*q) for q in p)
def taper(pts,w):
    """The outline of a line that gets wider: with a stroke as wide as its narrow end, it
    has the round ends of the drawing."""
    n=len(pts)-1;R=[(w[1]-w[0])*i/n/2 for i in range(n+1)];a=[];b=[]
    for i,(x,y) in enumerate(pts):
        p,q=pts[max(0,i-1)],pts[min(n,i+1)];l=math.dist(p,q);u,v=(p[1]-q[1])/l,(q[0]-p[0])/l
        a.append((x+u*R[i],y+v*R[i]));b.append((x-u*R[i],y-v*R[i]))
    l=math.dist(pts[-2],pts[-1]);d=((pts[-1][0]-pts[-2][0])/l,(pts[-1][1]-pts[-2][1])/l)
    tip=[(pts[-1][0]+d[0]*R[-1],pts[-1][1]+d[1]*R[-1])]
    return a+tip+b[:0:-1]
def commands(shapes):
    for kind,pts,w,c,e in shapes:
        e*=2*EDGE
        if kind=='line':yield command(pts,c,w+e)
        elif kind=='dot':yield command([pts[0],pts[0]],c,w+e)
        elif kind=='poly':yield command(pts,c,0,True,True)
        elif kind=='box':
            (a,b),(x,y)=pts;yield command([(a,b),(x,b),(x,y),(a,y)],c,0,True,True)
        elif kind=='taper':yield command(taper(pts,w),c,min(w)+e,True,True)
def sequence(m):
    n=max(1,round(m.period*FPS));frames=[]          # (commands, milliseconds)
    for i in range(n):
        ms=round((i+1)*m.period*1000/n)-round(i*m.period*1000/n);c=list(commands(m.shapes(i*m.period/n)))
        if frames and frames[-1][0]==c:frames[-1][1]+=ms     # nothing moved: the same frame, longer
        else:frames.append([c,ms])
    data=struct.pack('<BBhhHH',1,0,100*SCALE,100*SCALE,1,len(frames))
    for c,ms in frames:data+=struct.pack('<HH',ms,len(c))+b''.join(c)
    return b'PDCS'+struct.pack('<I',len(data))+data
slug=lambda n:n.lower().replace(',','').replace('-','_').replace(' ','_')
if __name__=='__main__':
    names=CLASSIC+[n for n in dict.fromkeys(a[0] for a in ADV) if n not in CLASSIC]
    total=0;os.makedirs(ROOT+'/shared/figures',exist_ok=True)
    for n in names:
        d=sequence(M[n]);total+=len(d);open(ROOT+'/shared/figures/%s.pdc'%slug(n),'wb').write(d)
        print('%-26s %4.1f s %6d bytes'%(n,M[n].period,len(d)))
    print('total',total)
    note='Made by tools/export-figures.py. Change the exercises there, not here.'
    sided=[n for n in names if n in('Side plank','Deadlift, curl, press')]
    with open(ROOT+'/shared/c/exercise_list.h','w') as f:
        f.write('// %s\n#pragma once\n\n// X(id, name, figure, has a left and a right side)'%note)
        for group,members in (('CLASSIC',CLASSIC),('MORE',names[len(CLASSIC):])):
            f.write('\n#define %s_EXERCISES(X) \\\n'%group+' \\\n'.join('  X(%s, "%s", RESOURCE_ID_FIGURE_%s, %s)'%(slug(n).upper(),n,slug(n).upper(),'true' if n in sided else 'false') for n in members)+'\n')
    with open(ROOT+'/shared/js/exercise-list.js','w') as f:
        f.write('// %s\n// The order is the same as on the watch: an exercise is sent as its place in this list.\nmodule.exports = [\n'%note)
        f.write(',\n'.join("  { name: '%s', sides: %s }"%(n,'true' if n in sided else 'false') for n in names)+'\n];\n')
    for app,members in (('7-min-workout',CLASSIC),('work-it',names)):
        path=ROOT+'/apps/%s/package.json'%app;package=json.load(open(path));resources=package['pebble']['resources']
        resources['media']=[m for m in resources['media'] if not m['file'].startswith('figures/')]+[{'type':'raw','name':'FIGURE_'+slug(n).upper(),'file':'figures/%s.pdc'%slug(n)} for n in members]
        with open(path,'w') as f:f.write(json.dumps(package,indent=2,ensure_ascii=False)+'\n')
