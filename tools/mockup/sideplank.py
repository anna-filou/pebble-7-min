# Three ways to show the side plank. python3 tools/mockup/sideplank.py design/mockups
from moves import *
from moves import _pl
from exercises import SidePlank
r=[]
for t,c in(('hip','A Hand on the hip, like your photo'),('up','B Arm up'),('along','C Arm along the body')):
    M['Side plank']=SidePlank(t,'side');_pl.clear();r.append((Z('Side plank',.7,21,side='left',line=0,cols=DEEP),c))
sheet([r],O+'27-side-plank.png','Side plank: three ways (Pebble Time 2)',sub='The chest faces you. It does not move.')
