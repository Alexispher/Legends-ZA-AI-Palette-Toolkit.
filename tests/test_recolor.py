import pytest
from PIL import Image
from tools.recolor import recolor,validate

def test_protected_and_alpha():
    s=Image.frombytes('RGBA',(3,1),bytes([10,20,30,255,50,60,70,128,1,2,3,0]))
    m=Image.frombytes('L',(3,1),bytes([0,255,255]))
    o=recolor(s,m,(255,0,0)); validate(s,o,m)
    assert o.getpixel((0,0))==s.getpixel((0,0))
    assert o.getpixel((1,0))!=s.getpixel((1,0))
    assert o.getpixel((2,0))==s.getpixel((2,0))
def test_reject_alpha():
    with pytest.raises(ValueError): validate(Image.new('RGBA',(1,1),(1,2,3,255)),Image.new('RGBA',(1,1)),Image.new('L',(1,1),255))
def test_reject_size():
    with pytest.raises(ValueError): recolor(Image.new('RGBA',(1,1)),Image.new('L',(2,1)),(255,0,0))
