# Round 7: Q6 with only the coloured bar: no black lines, no dots.
# python3 tools/mockup/plain.py design/mockups
from square import *
DEEP=((255,85,0),(0,85,255))
def row(name,**o):
    o=dict(line=0,**o)
    return [(Z('Push-ups',1,30,**o),name),(Z('Push-ups',.7,21,fr=1,**o),'work'),(Z('Lunges',.4,12,fr=1,**o),'work'),(Z('Side plank',.6,6,True,'left',**o),'rest'),(Z('Deadlift, curl, press',.8,8,True,'left',1,**o),'rest, longest name')]
if __name__=='__main__':
    sheet([row('P1 As you asked'),row('P2 Same, stronger colours',cols=DEEP),row('P3 Slimmer bar',t=16)],O+'22-plain-bar.png','Q6 with only the coloured bar (Pebble Time 2)',sub='No black lines, no dots. Starts full, empties counterclockwise from the top.')
    fs=[];du=[]
    def add(s,ms):fs.append(s.out(2).convert('RGB').quantize(64));du.append(ms)
    for t in range(30,0,-1):add(Z('Push-ups',t/30,t,fr=t%2,line=0),200)
    for t in range(20,0,-1):add(Z('Lunges',t/20,(t+1)//2,True,fr=(t//2)%2,line=0),250)
    for t in range(30,22,-1):add(Z('Lunges',t/30,t,fr=t%2,line=0),400)
    fs[0].save(O+'23-plain-bar.gif',save_all=True,append_images=fs[1:],duration=du,loop=0)
