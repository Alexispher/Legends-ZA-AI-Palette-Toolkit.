import unittest
from PIL import Image
from tools.recolor import recolor, validate

class RecolorTests(unittest.TestCase):
    def test_protected_and_alpha(self):
        s=Image.new("RGBA",(3,1))
        s.putdata([(10,20,30,255),(50,60,70,128),(1,2,3,0)])
        m=Image.new("L",(3,1))
        m.putdata([0,255,255])
        o=recolor(s,m,(255,0,0))
        validate(s,o,m)
        self.assertEqual(o.getpixel((0,0)),s.getpixel((0,0)))
        self.assertNotEqual(o.getpixel((1,0)),s.getpixel((1,0)))
        self.assertEqual(o.getpixel((2,0)),s.getpixel((2,0)))
    def test_reject_alpha(self):
        s=Image.new("RGBA",(1,1),(1,2,3,255))
        with self.assertRaises(ValueError):
            validate(s,Image.new("RGBA",(1,1)),Image.new("L",(1,1),255))
    def test_reject_size(self):
        with self.assertRaises(ValueError):
            recolor(Image.new("RGBA",(1,1)),Image.new("L",(2,1)),(255,0,0))
