"""Arma index.html autocontenido (fuentes, GSAP, datos del mapa y QR incrustados).
Uso: python3 src/build.py  (desde la raíz del repo; necesita src/vendor/ y src/au.json)"""
import base64, json, pathlib
R = pathlib.Path(__file__).resolve().parent
s = (R / 'index.src.html').read_text()
b64 = lambda p: base64.b64encode((R / p).read_bytes()).decode()
vendor = ''.join(f'<script>{(R / "vendor" / f).read_text()}</script>\n' for f in ['gsap.min.js', 'SplitText.min.js', 'Draggable.min.js'])
assert '</script' not in ''.join((R / 'vendor' / f).read_text() for f in ['gsap.min.js', 'SplitText.min.js', 'Draggable.min.js'])
for k, v in {'/*FONT_TIGHT*/': b64('vendor/inter-tight.woff2'), '/*FONT_INTER*/': b64('vendor/inter.woff2'),
             '<!--VENDOR-->': vendor, '/*AU*/': (R / 'au.json').read_text().strip(), '/*ENV*/': (R / 'env.json').read_text().strip(), '/*OUTLINE*/': (R / 'outline.txt').read_text().strip(), '<!--QR-->': (R / 'qr.svg').read_text().strip(), '<!--QR2-->': (R / 'qr_info.svg').read_text().strip(), '<!--QR3-->': (R / 'qr_data.svg').read_text().strip()}.items():
    assert k in s, k
    s = s.replace(k, v)
(R.parent / 'index.html').write_text(s)
print('index.html', len(s) // 1024, 'KB')
