"""Stage validated material and imported BNTX; require toolkit-generated index."""
import argparse, hashlib, json, re
from pathlib import Path
from tools.trmtr_binary import patch
from tools.bntx_validator import validate

def package(original,plan,edited,exported,output):
    name=original.name
    match=re.fullmatch(r'(pm\d{4})_(\d{2}_\d{2})_rare\.trmtr',name)
    if not match: raise ValueError('Expected rare material filename')
    old=original.read_bytes(); new=edited.read_bytes()
    if patch(old,**json.loads(plan.read_text()))!=new: raise ValueError('Material differs from plan')
    rel=Path('romfs/ik_pokemon/data')/match[1]/(match[1]+'_'+match[2])/name
    if (exported/rel).read_bytes()!=new: raise ValueError('Toolkit export differs')
    files={rel:new}
    for p in exported.rglob('*.bntx'):
        if p.parent!=exported/rel.parent/'icon' or not p.name.endswith('_1.bntx'): raise ValueError('Unexpected texture')
        data=p.read_bytes(); validate(data); files[p.relative_to(exported)]=data
    for p in (Path('romfs/arc/data.trpfd'),Path('za_mod_info.json')):
        data=(exported/p).read_bytes()
        if not data: raise ValueError('Empty metadata')
        files[p]=data
    if output.exists(): raise FileExistsError(output)
    output.mkdir()
    for p,data in files.items():
        target=output/p; target.parent.mkdir(parents=True,exist_ok=True); target.write_bytes(data)
    (output/'backup').mkdir(); (output/'backup'/name).write_bytes(old)
    (output/'manifest.json').write_text(json.dumps({str(p):hashlib.sha256(b).hexdigest() for p,b in files.items()},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('original','plan','edited','exported','output'): p.add_argument(n,type=Path)
    package(**vars(p.parse_args()))
