#!/usr/bin/env python3
"""(28-nov-2026) Simetría de 2º:
- objetos de «¿es simétrica?» y el Recuerda → ilustraciones de GEMINI (img-fichas/simetria/, recortadas SIN
  el texto «SYMMETRICAL/NON-SYMMETRICAL» que Gemini escribió); se conservan las líneas del eje (dasharray);
- figuras geométricas → geocolor --caras (corazón de «¿está bien trazado el eje?» relleno rojo);
- cuadrículas de «dibuja la otra mitad» → mitad dibujada en azul y más gruesa, eje en rojo discontinuo,
  cuadrícula más grande;
- letras A F H L… en Nunito grande.
"""
import re, sys, os
sys.argv = [sys.argv[0], '--caras'] + sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geocolor
R = '../../../../../../img-fichas/simetria/'
OBJ = {'ficha-1.html': ['corazon', 'bota', 'corazon', 'taza', 'arbol', 'llave', 'mariposa', 'bandera'],
       'ficha-4.html': ['estrella', 'luna', 'casa', 'casa-chimenea', 'gafas', 'pez']}
CSS = ('<style id="simetria2">.mz svg[data-obj]{width:80px!important;height:80px!important}'
       '.mz .fig-caja svg[data-obj]{width:88px!important;height:88px!important}.mz .fig-caja{min-width:0;overflow:hidden}'
       '.mz svg[viewBox="-2 -2 116 116"],.mz svg[viewBox="-2 -2 196 100"],.mz svg[viewBox="-4 -8 104 110"]{zoom:1.5}'
       '.sim-letra,.mz .letra-caja{font-family:Nunito,sans-serif!important;font-variation-settings:normal!important;font-weight:800!important}</style>')


def aplicar(f):
    s = open(f, encoding='utf-8').read(); i = s.index('<body'); cab, b = s[:i], s[i:]
    nombres = iter(OBJ.get(os.path.basename(f), []))
    def obj(m):
        try: n = next(nombres)
        except StopIteration: return m.group(0)
        ejes = ''.join(re.findall(r'<line\b[^>]*dasharray[^>]*/?>', m.group(2)))
        ejes = ejes.replace('stroke="#000"', 'stroke="#d64541"')
        return (m.group(1).replace('<svg ', '<svg data-obj="1" ', 1) +
                f'<image href="{R}{n}.jpg" x="2" y="2" width="56" height="56"/>{ejes}</svg>')
    if os.path.basename(f) in OBJ:
        b = re.sub(r'(<svg viewBox="0 0 60 60">)(.*?)</svg>', obj, b, count=len(OBJ[os.path.basename(f)]), flags=re.S)
    # figuras geométricas
    geocolor._n[0] = 0
    b = re.sub(r'<(?:polygon|rect|circle) [^>]*fill="none"\s+stroke="#000"[^>]*>', geocolor._figura, b)
    b = re.sub(r'(<path d="M30,50 C14,38[^"]*")([^>]*)fill="none"([^>]*)stroke="#000"', r'\1\2fill="#f7a39b"\3stroke="#b03a2e"', b)
    # cuadrículas
    def cuad(m):
        d = m.group(0)
        d = re.sub(r'(<line\b[^>]*)stroke="#000"([^>]*dasharray)', r'\1stroke="#d64541"\2', d)
        d = re.sub(r'(<(?:path|polyline)\b(?![^>]*#bbb)[^>]*)stroke="#000" stroke-width="[\d.]+"', r'\1stroke="#2f6fd6" stroke-width="3.5"', d)
        return d
    b = re.sub(r'<svg class="svg-r[^"]*".*?</svg>|<svg viewBox="-2 -2 \d+ \d+">.*?</svg>', cuad, b, flags=re.S)
    # ejes que quedan en negro dentro de figuras → rojo
    b = re.sub(r'(<line\b[^>]*)stroke="#000"([^>]*dasharray)', r'\1stroke="#d64541"\2', b)
    if 'id="simetria2"' not in cab: cab = cab.replace('</head>', CSS + '\n' + geocolor.CSS + '\n</head>', 1)
    open(f, 'w', encoding='utf-8').write(cab + b)


if __name__ == '__main__':
    for f in sys.argv[2:]: aplicar(f); print('ok', f.split('primaria/')[-1])
