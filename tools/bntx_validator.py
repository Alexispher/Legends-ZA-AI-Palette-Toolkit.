"""Read-only validator for little-endian NX BNTX 4.1.1, observed BC formats."""
import argparse
import json
import struct
from pathlib import Path


def validate(data):
    def require(ok, message):
        if not ok:
            raise ValueError(message)
    def read(fmt, offset):
        require(0 <= offset <= len(data)-struct.calcsize(fmt), 'truncated field')
        return struct.unpack_from(fmt, data, offset)[0]
    u32=lambda p: read('<I',p)
    u64=lambda p: read('<Q',p)
    require(len(data)>=72 and data[:8]==b'BNTX\0\0\0\0','invalid BNTX header')
    require(data[12:14]==b'\xff\xfe' and data[32:36]==b'NX  ','unsupported platform or endian')
    version=u32(8)
    require(version==0x40101,'unsupported version')
    require(u32(28)==len(data),'file size mismatch')
    reloc=u32(24); payload=u64(48); count=u32(36); table=u64(40)
    require(0<payload<reloc<len(data) and data[reloc:reloc+4]==b'_RLT','invalid relocation location')
    require(data[payload:payload+4]==b'BRTD' and payload+u64(payload+8)==reloc,'invalid data block')
    require(0<count<=1024 and 72<=table and table+8*count<=payload,'invalid texture table')
    textures=[]
    for i in range(count):
        p=u64(table+8*i)
        require(72<=p and p+0x78<=payload and data[p:p+4]==b'BRTI','invalid texture block')
        require(p+u64(p+8)<=payload and u64(p+8)>=0x78,'invalid texture block size')
        fmt=u32(p+28); w=u32(p+36); h=u32(p+40); depth=u32(p+44)
        mips=read('<H',p+22); size=u32(p+80); name=u64(p+96); ptr=u64(p+112)
        require(0<w<=16384 and 0<h<=16384 and depth==1 and 0<mips<=max(w,h).bit_length(),'unsupported dimensions or mip count')
        require(fmt in (0x1a01,0x1b01,0x1c01,0x1d01,0x1e01,0x1f01,0x2001,0x2006),'unsupported texture format')
        require(0<name<payload-2,'invalid name pointer')
        n=read('<H',name); require(name+2+n<payload and data[name+2+n]==0,'invalid name')
        require(0<ptr and ptr+8*mips<=payload,'invalid mip table')
        offsets=[u64(ptr+8*j) for j in range(mips)]
        require(payload+16<=offsets[0] and offsets==sorted(set(offsets)) and offsets[-1]<offsets[0]+size<=reloc,'invalid mip data bounds')
        textures.append(dict(name=data[name+2:name+2+n].decode('utf-8'),width=w,height=h,depth=depth,mips=mips,format=hex(fmt),image_size=size))
    return dict(version=hex(version),size=len(data),textures=textures)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('file',type=Path); a=p.parse_args()
    try: print(json.dumps(validate(a.file.read_bytes()),indent=2))
    except (ValueError,OSError) as e: p.error(str(e))
