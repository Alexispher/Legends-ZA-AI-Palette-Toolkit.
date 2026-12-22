import hashlib
import os
from pathlib import Path
import zipfile
import pytest
from tools.trmtr_binary import inspect,patch

@pytest.fixture
def real():
    root=Path(os.environ.get('ZA_FIXTURES','/nonexistent'))
    archive=root/'Garchomp_Debug.zip'
    if not archive.exists(): pytest.skip('local game fixture not supplied')
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        return z.read(next(n for n in z.namelist() if n.endswith('rare.trmtr')))

def test_inspect(real):
    assert len(real)==22236
    assert inspect(real)['body_a_00/BaseColorLayer2']['offset']==6304

def test_patch(real):
    key='body_a_00/BaseColorLayer2'; f=inspect(real)[key]; sha=hashlib.sha256(real).hexdigest()
    out=patch(real,key,f['rgba'],[.25,.5,.75],sha)
    assert out!=real and out[:6304]==real[:6304] and out[6316:]==real[6316:]
    assert inspect(out)[key]['rgba']==(.25,.5,.75,1.)
    assert patch(out,key,inspect(out)[key]['rgba'],f['rgba'][:3],hashlib.sha256(out).hexdigest())==real

def test_noop(real):
    key='body_b/BaseColorLayer3'; f=inspect(real)[key]
    assert patch(real,key,f['rgba'],f['rgba'][:3],hashlib.sha256(real).hexdigest())==real

@pytest.mark.parametrize('rgb', [[-1,0,0],[float('nan'),0,0],[1,2,3],[1,0]])
def test_invalid(real,rgb):
    key='body_b/BaseColorLayer3'; f=inspect(real)[key]
    with pytest.raises(ValueError): patch(real,key,f['rgba'],rgb,hashlib.sha256(real).hexdigest())

def test_hash(real):
    with pytest.raises(ValueError): patch(real,'body_b/BaseColorLayer3',[0,0,0,1],[1,0,0],'bad')

def test_truncated():
    with pytest.raises(ValueError): inspect(b'\xff'*4)


def test_example(real):
    import json
    plan=json.loads(Path('examples/edit.json').read_text())
    assert patch(real,**plan)!=real
