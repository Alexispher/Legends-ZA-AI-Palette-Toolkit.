import argparse
from pathlib import Path
from PIL import Image
from tools.recolor import validate

def batch(originals,candidates,masks,output):
    names=sorted(p.name for p in originals.glob('*.png'))
    if not names: raise ValueError('No PNGs')
    if output.exists(): raise FileExistsError(output)
    for name in names:
        with Image.open(originals/name) as s, Image.open(candidates/name) as c, Image.open(masks/name) as m:
            if c.mode!='RGBA' or c.format!='PNG': raise ValueError(name)
            validate(s,c,m)
    output.mkdir()
    for name in names:
        with (output/name).open('xb') as f: f.write((candidates/name).read_bytes())

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('originals','candidates','masks','output'): p.add_argument(n,type=Path)
    batch(**vars(p.parse_args()))
