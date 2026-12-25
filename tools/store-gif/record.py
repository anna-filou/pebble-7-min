# record.py OUT PLATFORM key:seconds ... : presses buttons in the emulator and records every new picture of the screen
import socket,json,sys,time,os,pickle
from PIL import Image
out,plat=sys.argv[1:3];steps=[a.split(':') for a in sys.argv[3:]]
port=json.load(open('/tmp/pb-emulator.json'))[plat]['4.44']['qemu']['monitor'];tmp='/dev/shm/film.ppm'
K=dict(back='left',up='up',select='right',down='down')
s=socket.create_connection(('127.0.0.1',port));s.settimeout(5)
def wait():
    b=b''
    while not b.endswith(b'(qemu) '):b+=s.recv(4096)
wait();t0=time.time();T=0;todo=[]
seg=[]                                   # (start, length, scale): a scale of 2 is recorded at half speed
for k,d,c in steps:
    c=float(c);d=float(d)*c;todo.append((T,k));seg.append((T,d,c));T+=d
got=[];last=None;n=0
while time.time()-t0<T:
    while todo and time.time()-t0>=todo[0][0]:
        k=todo.pop(0)[1]
        if k!='wait':s.sendall(b'sendkey '+K[k].encode()+b' 60\n');wait()
    s.sendall(b'screendump '+tmp.encode()+b'\n');wait();n+=1
    b=open(tmp,'rb').read();t=time.time()-t0
    if b!=last:got.append([t,b,1]);last=b
    else:got[-1][2]+=1
pickle.dump((seg,got),open(out,'wb'));print(n,'dumps',len(got),'pictures',sum(g[2]>1 for g in got),'seen twice',round(T,1),'s')
