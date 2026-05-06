from PIL import Image
from unpack_raw10 import unpack_raw10

width = 1280
height = 800
stride = int(width*5/4) # no padding

inpath = 'raw/ov9281_raw10_1280x800.raw' # file contains multiple frames
outpath = 'out/ov9281.png'

img = unpack_raw10(inpath, stride, width, height)

im = Image.fromarray(img)
im = im.rotate(180)
im.save(outpath)