#!/usr/bin/env python3
"""(28-nov-2026) Relojes de 1º-2º en color SIN cambiar la hora: esfera con borde verde y fondo crema,
números en Nunito, aguja CORTA (la hora, la gruesa) en ROJO y aguja LARGA (los minutos) en AZUL.
Los relojes sin agujas (para dibujarlas) solo cambian esfera y números. Idempotente.
Uso: python3 relojes_color.py ficha.html …
"""
import re, sys
HORA, MIN, BORDE, FONDO = '#d64541', '#2f6fd6', '#2e8b57', '#fffdf3'


def reloj(m):
    d = m.group(0)
    c = re.search(r'<circle\b[^>]*cx="([\d.]+)"[^>]*cy="([\d.]+)"[^>]*r="([\d.]+)"[^>]*/?>', d)
    if not c: return d
    cx, cy, r = c.group(1), c.group(2), float(c.group(3))
    # esfera = el círculo grande
    def esfera(t):
        a = t.group(0); rr = re.search(r'\br="([\d.]+)"', a)
        if not rr or float(rr.group(1)) < r * 0.8: return a
        a = re.sub(r'fill="#fff(?:fff)?"', f'fill="{FONDO}"', a)
        a = re.sub(r'stroke="#(?:000|1a1a1a)"', f'stroke="{BORDE}"', a)
        return re.sub(r'stroke-width="[\d.]+"', 'stroke-width="4"', a)
    d = re.sub(r'<circle\b[^>]*/?>', esfera, d)
    desde = lambda a: f'x1="{cx}"' in a or f'x1="{float(cx):g}"' in a
    anchos = [float((re.search(r'stroke-width="([\d.]+)"', l) or [0, 2.5])[1]) for l in re.findall(r'<line\b[^>]*/?>', d) if desde(l)]
    gruesa = max(anchos) if anchos else 99
    def aguja(t):
        a = t.group(0)
        if not desde(a): return a
        w = float((re.search(r'stroke-width="([\d.]+)"', a) or [0, 2.5])[1])
        col = HORA if (w >= gruesa and len(set(anchos)) > 1) or (len(set(anchos)) == 1 and w >= 3.5) else MIN
        return re.sub(r'stroke="#(?:000|1a1a1a)"', f'stroke="{col}"', a)
    d = re.sub(r'<line\b[^>]*/?>', aguja, d)
    d = d.replace('font-family="sans-serif"', 'font-family="Nunito,sans-serif"')
    return d


def aplicar(src):
    i = src.index('<body'); cab, cuerpo = src[:i], src[i:]
    cuerpo = re.sub(r'<svg class="(?:reloj[a-z-]*|xm-reloj)"[^>]*>.*?</svg>', reloj, cuerpo, flags=re.S)
    if 'id="relojes-color"' not in cab:
        cab = cab.replace('</head>', '<style id="relojes-color">svg[class^="reloj"] text,svg.xm-reloj text{font-variation-settings:normal;font-weight:800}</style>\n</head>', 1)
    return cab + cuerpo


if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read(); n = aplicar(s)
        if n != s: open(f, 'w', encoding='utf-8').write(n); print('ok', f.split('primaria/')[-1])
