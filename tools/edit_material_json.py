"""Apply explicitly authorized numeric RGBA leaf edits to exported JSON."""
import argparse
import json
import math
from pathlib import Path

def apply_edits(data, edits):
    for edit in edits:
        path=edit["path"]
        if not path or not isinstance(path,list) or path[0]!="Materials":
            raise ValueError("Only explicit paths under Materials are allowed")
        node=data
        for key in path[:-1]: node=node[key]
        key=path[-1]
        old=node[key]
        new=edit["value"]
        if type(old) not in (float,int) or type(new) not in (float,int) or not math.isfinite(new):
            raise ValueError("Only finite numeric leaves are supported")
        if not any(isinstance(k,str) and k in ("Vec4fParams","LightParams") for k in path):
            raise ValueError("Only color parameter containers are supported")
        if not 0<=new<=1 or old!=edit["expected"]:
            raise ValueError("Range or expected original mismatch")
        node[key]=new
    return data

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path)
    p.add_argument("edits",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    if a.output.exists(): p.error("Output already exists")
    data=json.loads(a.source.read_text(encoding="utf-8-sig"))
    edits=json.loads(a.edits.read_text(encoding="utf-8-sig"))
    result=apply_edits(data,edits)
    with a.output.open("x",encoding="utf-8") as f: json.dump(result,f,indent=2,allow_nan=False)
