import argparse
from PIL import Image
from recolor import validate

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("original")
    p.add_argument("candidate")
    p.add_argument("mask")
    a=p.parse_args()
    with Image.open(a.original) as s, Image.open(a.candidate) as c, Image.open(a.mask) as m:
        if c.format!="PNG" or c.mode!="RGBA": p.error("Expected RGBA PNG")
        validate(s,c,m)
    print("Pixel integrity checks passed; visual and BNTX checks remain required.")
