# pycairo no lugar do cairocffi (Windows): mesma API usada pelo motor
import os, sys
# fonte Poppins Bold de ..\fontes: registrada ANTES do cairo e sem FR_PRIVATE (0x10),
# porque o cairo 1.18 usa DirectWrite, que ignora fontes privadas. Sai do Windows ao fim do processo.
_f = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fontes', 'Poppins-Bold.ttf'))
if sys.platform == 'win32' and os.path.exists(_f):
    import ctypes, atexit, time
    ctypes.windll.gdi32.AddFontResourceExW(_f, 0, 0); time.sleep(1)
    atexit.register(lambda: ctypes.windll.gdi32.RemoveFontResourceExW(_f, 0, 0))
from cairo import *
import cairo as _c
def ImageSurface(fmt, w, h, data=None, stride=None):
    if data is None: return _c.ImageSurface(fmt, w, h)
    return _c.ImageSurface.create_for_data(data, fmt, w, h, stride)
if sys.platform == 'win32' and os.path.exists(_f):
    _x = _c.Context(_c.ImageSurface(_c.FORMAT_RGB24, 8, 8)); _l = []
    for _n in ('Poppins', 'Fonte Que Nao Existe'): _x.select_font_face(_n, 0, 1); _x.set_font_size(100); _l.append(_x.text_extents('cabeça')[4])
    if _l[0] == _l[1]: print('AVISO: a Poppins nao carregou, textos sairao em Arial', file=sys.stderr)
