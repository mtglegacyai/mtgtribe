import sys
from PIL import Image, ImageFilter, ImageChops
def bloom(im):
    im=im.convert('RGB'); hi=im.point(lambda v:max(0,v-120)*1.6)
    w=im.width; g=Image.blend(hi.filter(ImageFilter.GaussianBlur(w/70)),hi.filter(ImageFilter.GaussianBlur(w/22)),.5)
    return ImageChops.screen(im,g.point(lambda v:v*.75))
if __name__=='__main__': bloom(Image.open(sys.argv[1])).save(sys.argv[2],quality=82)
