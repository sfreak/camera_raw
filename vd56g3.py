from PIL import Image
from unpack_raw10 import unpack_raw10

inpath = 'raw/vd56g300000.raw'
outpath = 'out/vd56g300000.png'

# VD56G3
width = 1124 # number of pixels per scanline
height = 1364 # number of scanlines

img = unpack_raw10(inpath, width, height)

im = Image.fromarray(img)
im = im.rotate(180)
im.save(outpath)
