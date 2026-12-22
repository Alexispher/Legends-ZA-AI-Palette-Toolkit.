import hashlib,json,os,zipfile
from pathlib import Path
import pytest
from tools.package_mod import package
from tools.trmtr_binary import patch

@pytest.fixture
def inputs(tmp_path):
    archive=Path(os.environ.get('ZA_FIXTURES','/nonexistent'))/'Garchomp_Debug.zip'
    if not archive.exists(): pytest.skip('local game fixture missing')
    name='pm0445_00_00_rare.trmtr'
    with zipfile.ZipFile(archive) as z: old=z.read(next(n for n in z.namelist() if n.endswith(name)))
    original=tmp_path/name; original.write_bytes(old)
    plan=Path('examples/edit.json'); new=patch(old,**json.loads(plan.read_text()))
    edited=tmp_path/'edited.trmtr'; edited.write_bytes(new)
    exported=tmp_path/'exported'; rel=Path('romfs/ik_pokemon/data/pm0445/pm0445_00_00')/name
    for p,b in [(rel,new),(Path('romfs/arc/data.trpfd'),b'test index'),(Path('za_mod_info.json'),b'{}')]:
        dest=exported/p; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(b)
    return original,plan,edited,exported,tmp_path/'output'

def test_package(inputs):
    original,plan,edited,exported,output=inputs; old=original.read_bytes()
    package(*inputs)
    assert (output/'backup'/original.name).read_bytes()==old==original.read_bytes()
    manifest=json.loads((output/'manifest.json').read_text())
    for p,h in manifest.items(): assert hashlib.sha256((output/p).read_bytes()).hexdigest()==h
    assert len(manifest)==3
    with pytest.raises(FileExistsError): package(*inputs)
    assert original.read_bytes()==old

def test_reject_modified(inputs):
    inputs[2].write_bytes(b'invalid')
    with pytest.raises(ValueError): package(*inputs)
    assert not inputs[4].exists()
