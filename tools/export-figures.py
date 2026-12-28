# Turns the list of exercises (tools/exercise_list.py) and the drawn ones
# (tools/mockup/exercises.py and more_exercises.py) into what the apps use:
#
#   shared/figures/*.bin        one moving figure per drawn exercise: Pebble's own vector format
#                               for animations (Pebble Draw Commands), packed
#   shared/c/exercise_list.h    the exercises, for the watch
#   shared/js/exercise-list.js  the same names, for the settings page on the phone
#   apps/*/package.json         the figures each app has (only that part is changed)
#
# Run it after changing a figure or a name:  python3 tools/export-figures.py
#
# The figures are stored 4 times larger than they are drawn, because the watch scales
# them to its screen (shared/c/figure.c). A person standing is about 104 units high.
import json,math,os,struct,sys
from itertools import groupby
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode=True
sys.path[:0]=[ROOT+'/tools',ROOT+'/tools/mockup']
from exercise_list import CLASSIC,MORE
from more_exercises import M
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
def film(m):
    n=max(1,round(m.period*FPS));frames=[]          # (commands, milliseconds)
    for i in range(n):
        ms=round((i+1)*m.period*1000/n)-round(i*m.period*1000/n);c=list(commands(m.shapes(i*m.period/n)))
        if frames and frames[-1][0]==c:frames[-1][1]+=ms     # nothing moved: the same frame, longer
        else:frames.append([c,ms])
    return frames
def pack(frames):
    """Much smaller than Pebble's own file, which has every shape again in every frame. Here the
    shapes are there once, and then only how far each point moves. The watch turns it back into
    exactly Pebble's file (prv_unpack in shared/c/figure.c).

    The size of Pebble's file (2 bytes), its first 10 bytes, and then parts, each a run of frames
    with the same shapes:
      the number of frames, shapes and different points (1 byte each)
      the first 9 bytes of each shape, which have its look and its number of points
      which of the different points each point of the shapes is (1 byte each)
      for each frame: its milliseconds (2 bytes), and how far each different point moved, x and y:
        1 byte, or -128 and then 2 bytes if it is too far. The points start at 0,0."""
    size=10+sum(4+sum(map(len,c)) for c,ms in frames)
    out=struct.pack('<HBBhhHH',size,1,0,100*SCALE,100*SCALE,1,len(frames))
    for looks,part in groupby(frames,key=lambda f:[c[:9] for c in f[0]]):
        part=list(part)
        paths=list(zip(*[[q for c in shapes for q in struct.iter_unpack('<hh',c[9:])] for shapes,ms in part]))
        different=list(dict.fromkeys(paths));assert len(different)<=48     # MAX_DIFFERENT in figure.c
        out+=bytes([len(part),len(looks),len(different)])+b''.join(looks)+bytes(map(different.index,paths))
        for i,(shapes,ms) in enumerate(part):
            out+=struct.pack('<H',ms)
            for path in different:
                for a,b in zip(path[i-1] if i else (0,0),path[i]):
                    out+=struct.pack('<b',b-a) if abs(b-a)<128 else struct.pack('<bh',-128,b-a)
    return out
slug=lambda n:n.lower().replace(',','').replace("'",'').replace('-','_').replace(' ','_')
if __name__=='__main__':
    drawn=lambda group:[n for n,type,notes in group if n in M]
    total=0;os.makedirs(ROOT+'/shared/figures',exist_ok=True)
    for n in drawn(CLASSIC+MORE):
        d=pack(film(M[n]));total+=len(d);open(ROOT+'/shared/figures/%s.bin'%slug(n),'wb').write(d)
        print('%-26s %4.1f s %6d bytes'%(n,M[n].period,len(d)))
    print('total',total)
    note='Made by tools/export-figures.py from tools/exercise_list.py. Change them there, not here.'
    with open(ROOT+'/shared/c/exercise_list.h','w') as f:
        f.write('// %s\n#pragma once\n\n// X(id, name, figure or 0, whether it has a left and a right side, type in random workouts, equipment)'%note)
        for label,group in (('CLASSIC',CLASSIC),('MORE',MORE)):
            rows=['  X(%s, "%s", %s, %s, %s, %s)'%(slug(n).upper(),n,'RESOURCE_ID_FIGURE_'+slug(n).upper() if n in M else '0','TWO_SIDES' if 'sides' in notes else 'TWO_HALVES' if 'halves' in notes else 'ONE_SIDE',type,' | '.join('EQUIPMENT_'+e.upper() for e in ('dumbbells','kettlebell','short_band','long_band') if e in notes) or 'EQUIPMENT_NONE') for n,type,notes in group]
            f.write('\n#define %s_EXERCISES(X) \\\n'%label+' \\\n'.join(rows)+'\n')
    with open(ROOT+'/shared/js/exercise-list.js','w') as f:
        f.write('// %s\n// The order is the same as on the watch: an exercise is sent as its place in this list.\nmodule.exports = [\n'%note)
        f.write(',\n'.join("  { name: '%s', sides: %s }"%(n.replace("'","\\'"),'true' if 'sides' in notes or 'halves' in notes else 'false') for n,type,notes in CLASSIC+MORE)+'\n];\n')
    for app,group in (('7-min-workout',CLASSIC),('work-it',CLASSIC+MORE)):
        path=ROOT+'/apps/%s/package.json'%app;package=json.load(open(path));resources=package['pebble']['resources']
        resources['media']=[m for m in resources['media'] if not m['file'].startswith('figures/')]+[{'type':'raw','name':'FIGURE_'+slug(n).upper(),'file':'figures/%s.bin'%slug(n)} for n in drawn(group)]
        with open(path,'w') as f:f.write(json.dumps(package,indent=2,ensure_ascii=False)+'\n')
