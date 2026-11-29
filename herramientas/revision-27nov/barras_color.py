#!/usr/bin/env python3
"""(28-nov-2026) Gráficos de barras de 2º en color: cada barra gris (#d6d6d6) toma un color que ROTA
dentro de su gráfico (el color no dice nada del valor), borde del mismo tono más oscuro, esquinas
redondeadas arriba no (se cuentan cuadritos: la barra tiene que llegar justo a la línea). Números y
nombres del gráfico en Nunito. Las barras en blanco (para que el niño coloree) no se tocan.
Uso: python3 barras_color.py ficha.html …
"""
import re, sys
PAL = [('#f7a39b', '#b03a2e'), ('#a9cdf5', '#2f6fb5'), ('#a8dca0', '#3d7f35'), ('#fde68a', '#a8701a'),
       ('#d8b4fe', '#7e22ce'), ('#fdba74', '#b4400b')]


def aplicar(src):
    i = src.index('<body'); cab, cuerpo = src[:i], src[i:]
    def svg(m):
        n = [0]
        g = m.group(0)
        otros = [f for f in re.findall(r'<rect\b[^>]*fill="(#[0-9a-fA-F]{3,6})"', g) if f.lower() not in ('#d6d6d6', '#fff', '#ffffff')]
        if len(otros) >= 2:   # dos series: un color por serie (y la leyenda igual)
            g = g.replace('fill="#d6d6d6"', 'fill="#a9cdf5"')
            oscuro = max(set(otros), key=otros.count)
            g = g.replace(f'fill="{oscuro}"', 'fill="#f7a39b"')
            return g.replace('font-family="sans-serif"', 'font-family="Nunito,sans-serif" font-weight="700"')
        def barra(t):
            f, b = PAL[n[0] % len(PAL)]; n[0] += 1
            return t.group(0).replace('fill="#d6d6d6"', f'fill="{f}"').replace('stroke="#000"', f'stroke="{b}"')
        d = re.sub(r'<rect\b[^>]*fill="#d6d6d6"[^>]*>', barra, m.group(0))
        return d.replace('font-family="sans-serif"', 'font-family="Nunito,sans-serif" font-weight="700"')
    cuerpo = re.sub(r'<svg class="(?:grafico|graf)\b[^"]*".*?</svg>', svg, cuerpo, flags=re.S)
    if 'id="barras-color"' not in cab:
        cab = cab.replace('</head>', '<style id="barras-color">.mz svg.grafico text,.mz svg.grafico-mini text{font-variation-settings:normal}</style>\n</head>', 1)
    return cab + cuerpo


if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read(); n = aplicar(s)
        if n != s: open(f, 'w', encoding='utf-8').write(n); print('ok', f.split('primaria/')[-1], n.count('fill="#d6d6d6"'))
