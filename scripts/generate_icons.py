# Generate local PNG app icons without external libraries (Python standard library).
import struct, zlib, os

def png(size):
    def rgb(x,y):
        # Green rounded tile; light leaf-like mark
        rr=size/2
        cx=cy=rr
        dx=(x+0.5-cx)/rr
        dy=(y+0.5-cy)/rr
        c=(18,79,54)
        # central growing leaves, simple silhouettes
        u=(x+0.5)/size; v=(y+0.5)/size
        stalk=abs(u-.5)<.012 and .39<v<.78
        left=((u-.39)/.15)**2+((v-.42)/.095)**2<1 and u<.5
        right=((u-.61)/.15)**2+((v-.36)/.095)**2<1 and u>.5
        tip=((u-.5)/.055)**2+((v-.24)/.12)**2<1
        if stalk or left or right or tip: c=(223,246,209)
        return bytes(c)
    pixels=b''.join(b'\x00'+b''.join(rgb(x,y) for x in range(size)) for y in range(size))
    def chunk(name,data):return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',size,size,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(pixels,9))+chunk(b'IEND',b'')
os.makedirs('icons',exist_ok=True)
for n,s in [('icon-192.png',192),('icon-512.png',512),('apple-touch-icon.png',180)]:
    path=os.path.join('icons',n)
    if not os.path.exists(path):
        with open(path,'wb') as f: f.write(png(s))
