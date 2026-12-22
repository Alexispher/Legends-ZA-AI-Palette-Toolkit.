"""Mask-controlled PNG recoloring and strict integrity validation."""
import argparse
from PIL import Image

def recolor(source, mask, color):
    source = source.convert("RGBA")
    mask = mask.convert("L")
    if source.size != mask.size:
        raise ValueError("Mask dimensions differ")
    target = Image.new("RGBA", source.size)
    pixels = []
    for (r,g,b,a), m in zip(source.getdata(), mask.getdata()):
        # Relative luminance modulation; artistic tuning may be needed.
        lum = (0.2126*r + 0.7152*g + 0.0722*b)/255
        rgb = [round(c*(0.35+0.65*lum)) for c in color]
        pixels.append(tuple(round(x+(y-x)*m/255) for x,y in zip((r,g,b),rgb))+(a,) if a else (r,g,b,a))
    target.putdata(pixels)
    return target

def validate(source, candidate, mask):
    source, candidate, mask = source.convert("RGBA"), candidate.convert("RGBA"), mask.convert("L")
    if source.size != candidate.size or source.size != mask.size:
        raise ValueError("Dimension mismatch")
    for i,(a,b,m) in enumerate(zip(source.getdata(),candidate.getdata(),mask.getdata())):
        if a[3]!=b[3] or ((m==0 or a[3]==0) and a!=b):
            raise ValueError(f"Unauthorized change at pixel {i}")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("mask")
    p.add_argument("output")
    p.add_argument("--color",required=True,help="Six-digit RGB hex")
    a=p.parse_args()
    h=a.color.lstrip("#")
    if len(h)!=6: p.error("Expected six hex digits")
    color=tuple(int(h[i:i+2],16) for i in (0,2,4))
    from pathlib import Path
    if Path(a.output).resolve() in (Path(a.source).resolve(),Path(a.mask).resolve()):
        p.error("Output must not overwrite inputs")
    s,m=Image.open(a.source),Image.open(a.mask)
    result=recolor(s,m,color)
    validate(s,result,m)
    result.save(a.output,format="PNG")

if __name__=="__main__":
    main()
