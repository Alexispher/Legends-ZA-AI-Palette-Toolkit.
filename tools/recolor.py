"""Mask-controlled PNG recoloring and integrity validation."""
import argparse
from pathlib import Path
from PIL import Image

def pixels(image):
    raw=image.tobytes()
    return zip(raw[::4],raw[1::4],raw[2::4],raw[3::4])

def recolor(source, mask, color):
    source,mask=source.convert('RGBA'),mask.convert('L')
    if source.size!=mask.size: raise ValueError('Dimension mismatch')
    out=bytearray()
    for (r,g,b,a),m in zip(pixels(source),mask.tobytes()):
        lum=(.2126*r+.7152*g+.0722*b)/255
        rgb=[round(c*(.35+.65*lum)) for c in color]
        out.extend(tuple(round(x+(y-x)*m/255) for x,y in zip((r,g,b),rgb))+(a,) if a else (r,g,b,a))
    return Image.frombytes('RGBA',source.size,bytes(out))

def validate(source,candidate,mask):
    source,candidate,mask=source.convert('RGBA'),candidate.convert('RGBA'),mask.convert('L')
    if source.size!=candidate.size or source.size!=mask.size: raise ValueError('Dimension mismatch')
    for a,b,m in zip(pixels(source),pixels(candidate),mask.tobytes()):
        if a[3]!=b[3] or ((m==0 or a[3]==0) and a!=b): raise ValueError('Unauthorized change')

def main():
    p=argparse.ArgumentParser()
    for n in ('source','mask','output'): p.add_argument(n,type=Path)
    p.add_argument('--color',required=True); a=p.parse_args()
    h=a.color.lstrip('#')
    if len(h)!=6: p.error('Expected six hex digits')
    color=tuple(int(h[i:i+2],16) for i in (0,2,4))
    with Image.open(a.source) as s, Image.open(a.mask) as m:
        result=recolor(s,m,color); validate(s,result,m)
        with a.output.open('xb') as f: result.save(f,format='PNG')
if __name__=='__main__': main()
