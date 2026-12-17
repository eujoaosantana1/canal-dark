# pycairo no lugar do cairocffi (Windows): mesma API usada pelo motor
import os, sys
from cairo import *
import cairo as _c
def ImageSurface(fmt, w, h, data=None, stride=None):
    if data is None: return _c.ImageSurface(fmt, w, h)
    return _c.ImageSurface.create_for_data(data, fmt, w, h, stride)
# fonte Poppins Bold privada (so para este processo), se estiver em ..\fontes
_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fontes', 'Poppins-Bold.ttf')
if sys.platform == 'win32' and os.path.exists(_f):
    import ctypes
    ctypes.windll.gdi32.AddFontResourceExW(os.path.abspath(_f), 0x10, 0)
