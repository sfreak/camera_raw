from PIL import Image
from unpack_raw10 import unpack_raw10

inpath = 'raw/vd56g300000.raw'
outpath = 'out/vd56g300000.png'

# VD56G3
stride = 1408 # every video line can have padding at the end
width = 1124 # number of pixels per scanline
height = 1364 # number of scanlines

width_bytes = int(width * 5/4)
padding = stride - width_bytes
print(f'{padding} bytes padding per line')

img = unpack_raw10(inpath, stride, width, height)

im = Image.fromarray(img)
im = im.rotate(180)
im.save(outpath)
