import os
from pathlib import Path
import pytest
from tools.bntx_validator import validate

@pytest.fixture(params=['lym','shn'])
def sample(request):
    p=Path(os.environ.get('ZA_FIXTURES','/nonexistent'))/f'pm0445_00_00_body_a_{request.param}.bntx'
    if not p.exists(): pytest.skip('local fixture missing')
    return p.read_bytes()

def test_real(sample):
    r=validate(sample); t=r['textures'][0]
    assert r['size']==184432 and r['version']=='0x40101'
    assert (t['width'],t['height'],t['mips'],t['format'])==(256,512,10,'0x2001')

@pytest.mark.parametrize('data',[b'',b'BNTX',b'X'*100])
def test_invalid(data):
    with pytest.raises(ValueError): validate(data)

def test_truncated(sample):
    with pytest.raises(ValueError): validate(sample[:-1])

def test_bad_pointer(sample):
    b=bytearray(sample); b[40:48]=b'\xff'*8
    with pytest.raises(ValueError): validate(b)
