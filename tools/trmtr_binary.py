"""Bounded reader for observed TRMTR color fields; preserves opaque bytes."""
import argparse
import hashlib
import json
import math
import re
import struct
from pathlib import Path

class Reader:
    def __init__(self, data): self.data = data
    def read(self, fmt, pos):
        size = struct.calcsize(fmt)
        if pos < 0 or pos + size > len(self.data): raise ValueError('out of bounds')
        return struct.unpack_from(fmt, self.data, pos)
    def u(self,p): return self.read('<I',p)[0]
    def h(self,p): return self.read('<H',p)[0]
    def ref(self,p):
        n=self.u(p)
        if n<4 or (p+n)%4 or p+n>=len(self.data): raise ValueError('invalid reference')
        return p+n
    def table(self,p):
        v=p-self.read('<i',p)[0]; n=self.h(v); size=self.h(v+2)
        if n<4 or n%2 or size<4 or v+n>len(self.data) or p+size>len(self.data): raise ValueError('invalid table')
        fields={}
        for i in range((n-4)//2):
            off=self.h(v+4+2*i)
            if off:
                if not 4<=off<size: raise ValueError('invalid field')
                fields[i]=p+off
        return fields,p+size
    def string(self,p):
        q=self.ref(p); n=self.u(q)
        if q+4+n>=len(self.data) or self.data[q+4+n]!=0: raise ValueError('invalid string')
        return self.data[q+4:q+4+n].decode('utf-8')
    def vector(self,p):
        q=self.ref(p); n=self.u(q)
        if n>(len(self.data)-q-4)//4: raise ValueError('invalid vector')
        return [self.ref(q+4+4*i) for i in range(n)]

def inspect(data):
    r=Reader(data); root,_=r.table(r.u(0)); result={}
    for m in r.vector(root[1]):
        fields,_=r.table(m); name=r.string(fields[0])
        for p in r.vector(fields[7]) if 7 in fields else []:
            f,end=r.table(p); param=r.string(f[0])
            if not re.fullmatch(r'[A-Za-z0-9_]*Color[A-Za-z0-9_]*',param): continue
            off=f[1]
            if off%4 or off+16>end or f[0] in range(off,off+16): raise ValueError('invalid RGBA field')
            key=name+'/'+param
            if key in result: raise ValueError('duplicate parameter')
            result[key]={'offset':off,'rgba':r.read('<4f',off)}
    return result

def patch(data,key,expected,rgb,sha256):
    if hashlib.sha256(data).hexdigest()!=sha256: raise ValueError('source hash mismatch')
    before=inspect(data); field=before[key]; off=field['offset']
    if tuple(expected)!=field['rgba']: raise ValueError('original mismatch')
    if len(rgb)!=3 or any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in rgb): raise ValueError('invalid RGB')
    out=bytearray(data); struct.pack_into('<3f',out,off,*rgb); out=bytes(out)
    after=inspect(out)
    if out[:off]!=data[:off] or out[off+12:]!=data[off+12:] or len(out)!=len(data): raise ValueError('unexpected byte change')
    if after.keys()!=before.keys() or any(after[k]!=before[k] for k in before if k!=key): raise ValueError('unexpected parameter change')
    return out

def main():
    p=argparse.ArgumentParser(); p.add_argument('source',type=Path); p.add_argument('--inspect',action='store_true'); p.add_argument('--plan',type=Path); p.add_argument('--output',type=Path); a=p.parse_args(); data=a.source.read_bytes()
    if a.plan:
        if not a.output: p.error('--output required')
        result=patch(data,**json.loads(a.plan.read_text()));
        with a.output.open('xb') as f: f.write(result)
    else: print(json.dumps({'sha256':hashlib.sha256(data).hexdigest(),'size':len(data),'parameters':inspect(data),'plans':[dict(key=k,expected=v['rgba'],rgb=v['rgba'][:3],sha256=hashlib.sha256(data).hexdigest()) for k,v in inspect(data).items()]},indent=2))
if __name__=='__main__': main()
