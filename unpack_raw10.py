import numpy as np
from PIL import Image

"""
R10_CSI2P:
This is a packed grey-scale image format with a depth of 10 bits per
pixel. Every four consecutive pixels are packed into 5 bytes.  Each of
the first 4 bytes contain the 8 high order bits of the pixels, and the
5th byte contains the 2 least significants bits of each pixel, in the
same order.
"""

def unpack_raw10(fname:str, width:int, height:int, stride:int=None) -> np.ndarray:
    
    # number of data bytes per scanline (excludes padding)
    width_bytes = int(width * 5 / 4)

    if stride is None:
        # try to guess the actual line length in memory
        # assume that lines are a multiple of 32 bytes
        stride = int(width_bytes/32+0.5) * 32
    
    pixels_packed = np.fromfile(fname, dtype=np.uint8)

    img = np.empty((height, width), dtype=np.uint16)


    for line in range(height):
        linedata = pixels_packed[(line*stride):(line*stride+width_bytes)]

        # unpack R10_CSI2P to 16-bit values: 5 bytes contain 4 pixels
        tmp = np.reshape(linedata, (-1, 5)).astype(np.uint16)
        pixels = tmp[:, :4].astype(np.uint16) << 2 # 8 highest bits
        lo = tmp[:, 4] # two lowest bits
        pixels[:, 0] += (lo >> 0) & 3
        pixels[:, 1] += (lo >> 2) & 3
        pixels[:, 2] += (lo >> 4) & 3
        pixels[:, 3] += (lo >> 6) & 3
        pixels = pixels.flatten()
        pixels <<= 6

        img[line, :] = pixels

    return img
