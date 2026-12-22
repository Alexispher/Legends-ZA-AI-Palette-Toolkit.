from PIL import Image
from tools.batch_icons import batch

def test_batch(tmp_path):
    s,c,m,o=[tmp_path/x for x in 'scmo']
    for p in (s,c,m): p.mkdir()
    for n in ('a.png','b.png'):
        Image.new('RGBA',(2,2),(1,2,3,255)).save(s/n)
        Image.new('RGBA',(2,2),(4,5,6,255)).save(c/n)
        Image.new('L',(2,2),255).save(m/n)
    batch(s,c,m,o)
    assert sorted(p.name for p in o.iterdir())==['a.png','b.png']
