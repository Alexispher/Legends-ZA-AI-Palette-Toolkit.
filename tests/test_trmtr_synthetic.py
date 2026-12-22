import hashlib
import struct
import pytest
from tools.trmtr_binary import inspect, patch


def fixture():
    # Minimal synthetic tables matching the supported field layout, not game data.
    b = bytearray(256)
    def put(fmt, p, *v): struct.pack_into('<'+fmt,b,p,*v)
    put('I',0,16); put('4H',8,8,8,0,4); put('iI',16,8,4)
    put('II',24,1,36)
    put('10H',44,20,12,4,0,0,0,0,0,0,8)
    put('iII',64,20,76,4); put('II',76,1,28)
    put('4H',96,8,24,4,8); put('iI4f',108,12,64,.25,.5,.75,1)
    for p,s in [(144,b'new_material'),(176,b'AccentColor')]:
        put('I',p,len(s)); b[p+4:p+4+len(s)]=s
    # name reference at 68 points to 144; parameter reference at 112 to 176.
    return bytes(b)


def test_unknown_material():
    data=fixture(); key='new_material/AccentColor'
    f=inspect(data)[key]
    out=patch(data,key,f['rgba'],[1,0,0],hashlib.sha256(data).hexdigest())
    assert inspect(out)[key]['rgba']==(1,0,0,1)
    assert out[:116]==data[:116] and out[128:]==data[128:]


def test_invalid_reference():
    data=bytearray(fixture()); struct.pack_into('<I',data,68,0xffffffff)
    with pytest.raises(ValueError): inspect(data)
