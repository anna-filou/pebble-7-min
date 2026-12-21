# Reads Pebble's system fonts out of the SDK's emulator image, so mockup text is
# pixel for pixel the watch's. The addresses below are for SDK 4.44.
import struct,sys,bz2,os
SDK=os.path.expanduser('~/.local/share/pebble-sdk/SDKs/4.44/sdk-core/pebble')
BASE={'emery':0x620000,'basalt':0x380000}
class Font:
    def __init__(s,b):
        s.b=b;s.ver,s.h,s.n,s.wild,s.hs,s.cb=struct.unpack_from('<BBHHBB',b,0)
        s.feat=0;hl=8
        if s.ver==3: hl,s.feat=b[8],b[9]
        s.g={};ot=hl+4*s.hs
        of='H' if s.feat&1 else 'I'; cf='H' if s.cb==2 else 'I'
        sz=struct.calcsize('<'+cf+of)
        cnt=0
        for i in range(s.hs):
            hv,c,o=struct.unpack_from('<BBH',b,hl+4*i)
            cnt+=c
            for k in range(c):
                cp,go=struct.unpack_from('<'+cf+of,b,ot+o+k*sz); s.g[cp]=go
        s.gt=ot+cnt*sz
    def glyph(s,ch):
        o=s.g.get(ord(ch)) if isinstance(ch,str) else ch
        if o is None: o=s.g.get(s.wild,0)
        if not o: return 0,0,0,0,0,[]
        p=s.gt+o
        w,h,l,t,a=struct.unpack_from('<BBbbb',s.b,p); p+=5
        if s.feat&2:
            bits=[];
            for i in range(h):
                u=(s.b[p+i//2]>>(4*(i&1)))&15
                bits+= [u>>3]*((u&7)+1)
            h=len(bits)//w if w else 0
        else: bits=[(s.b[p+i//8]>>(i&7))&1 for i in range(w*h)]
        return w,h,l,t,a,bits
    def width(s,t): return sum(s.glyph(c)[4] for c in t)
def pack(plat):
    d=bz2.open(f'{SDK}/{plat}/qemu/qemu_spi_flash.bin.bz2').read();b=BASE[plat];n=struct.unpack_from('<I',d,b)[0]
    ents=[struct.unpack_from('<IIII',d,b+12+16*i) for i in range(n)]
    for body in (0x200c,0x300c,0x400c,0x100c,12+16*n):
        yield body,[(e[0],d[b+body+e[1]:b+body+e[1]+e[2]]) for e in ents]
