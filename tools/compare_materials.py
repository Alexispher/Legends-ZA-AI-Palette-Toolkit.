"""Report semantic JSON differences; no files are modified."""
import argparse
import json

def diff(a,b,path=()):
    if type(a) is not type(b):
        yield path,a,b
    elif isinstance(a,dict):
        for k in sorted(a.keys() | b.keys()):
            if k not in a or k not in b:
                yield path+(k,),a.get(k),b.get(k)
            else:
                yield from diff(a[k],b[k],path+(k,))
    elif isinstance(a,list):
        if len(a)!=len(b):
            yield path+("length",),len(a),len(b)
        for i,(x,y) in enumerate(zip(a,b)):
            yield from diff(x,y,path+(i,))
    elif a!=b:
        yield path,a,b

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("original")
    p.add_argument("candidate")
    args=p.parse_args()
    with open(args.original,encoding="utf-8-sig") as f: a=json.load(f)
    with open(args.candidate,encoding="utf-8-sig") as f: b=json.load(f)
    for path,old,new in diff(a,b):
        print(json.dumps({"path":path,"old":old,"new":new},ensure_ascii=False))
