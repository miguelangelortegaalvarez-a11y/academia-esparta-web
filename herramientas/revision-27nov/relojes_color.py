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
    d = re.sub(r'<circle cx="50" cy="50" r="46" fill="#fff" stroke="#(?:000|1a1a1a)" stroke-width="2.5"/>',
               f'<circle cx="50" cy="50" r="46" fill="{FONDO}" stroke="{BORDE}" stroke-width="4"/>', d)
    def aguja(t):
        a = t.group(0); w = float(re.search(r'stroke-width="([\d.]+)"', a).group(1))
        return a.replace('stroke="#000"', f'stroke="{HORA if w >= 3.5 else MIN}"').replace('stroke="#1a1a1a"', f'stroke="{HORA if w >= 3.5 else MIN}"')
    d = re.sub(r'<line x1="50" y1="50"[^>]*/>', aguja, d)
    d = d.replace('<circle cx="50" cy="50" r="2.5" fill="#000"/>', '<circle cx="50" cy="50" r="3.5" fill="#333"/>')
    d = d.replace('font-family="sans-serif"', 'font-family="Nunito,sans-serif"')
    return d


def aplicar(src):
    i = src.index('<body'); cab, cuerpo = src[:i], src[i:]
    cuerpo = re.sub(r'<svg class="(?:reloj|reloj-mini|xm-reloj)"[^>]*>.*?</svg>', reloj, cuerpo, flags=re.S)
    if 'id="relojes-color"' not in cab:
        cab = cab.replace('</head>', '<style id="relojes-color">.mz svg.reloj text,.mz svg.reloj-mini text,.mz svg.xm-reloj text,svg.xm-reloj text{font-variation-settings:normal;font-weight:800}</style>\n</head>', 1)
    return cab + cuerpo


if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read(); n = aplicar(s)
        if n != s: open(f, 'w', encoding='utf-8').write(n); print('ok', f.split('primaria/')[-1])
