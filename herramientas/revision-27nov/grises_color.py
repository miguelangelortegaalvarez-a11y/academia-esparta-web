#!/usr/bin/env python3
"""Colorea las figuras que siguen en GRIS en las fichas de Mates de 3º-6º (Miguel, 29-nov-2026).

Reglas (para que el color nunca cambie el significado):
- Dentro de cada SVG, cada tono de gris distinto pasa a un color distinto; el mismo gris, al mismo color.
- SVG con un solo gris (una figura, partes coloreadas de una fracción, una porción…): color suave que va
  rotando de un SVG a otro, con el borde a juego.
- SVG con varios grises (cubitos y cuerpos en 3D, escalera con el escalón marcado, transportador):
  tonos de UN mismo color, respetando qué gris era más claro y cuál más oscuro (sigue viéndose el volumen).
- Gráficos de estadística (modo «categorias»): cada gris es una categoría → un color distinto, y la
  leyenda en HTML (background:#gris) cambia al mismo color. El mapa es de toda la ficha.
- No se tocan: textos, líneas, blancos/negros, ni las fichas de simetría (la «figura oscura/clara»).

Uso: python3 grises_color.py <ficha.html> [...]
"""
import re
import sys

SUAVES = [('#fbd0cb', '#c0392b'), ('#cdeec8', '#3d8a37'), ('#cfe3fa', '#2f6fb5'),
          ('#fde9a8', '#b7791f'), ('#e9d5ff', '#7e22ce'), ('#fed7aa', '#c2410c')]
TONOS = [  # de claro a oscuro, por familia
    ['#e3effc', '#cfe3fa', '#a9cdf5', '#86b6ec', '#5f9be0'],
    ['#e4f5e1', '#cdeec8', '#a9dfa2', '#86cd7e', '#5fb357'],
    ['#fdf3d0', '#fde9a8', '#f9d872', '#f2c443', '#d9a520'],
    ['#f3e8ff', '#e9d5ff', '#d8b4fe', '#c08af9', '#a463f0'],
]
CATEG = ['#f7a39b', '#a9cdf5', '#b4e2ad', '#fde68a', '#d8b4fe', '#fdba74', '#f9a8d4', '#99e2dc']

FIG = re.compile(r'<(polygon|rect|circle|path|ellipse)\b[^>]*>')


def norm(c):
    c = c.lower().strip()
    m = re.fullmatch(r'#([0-9a-f])([0-9a-f])([0-9a-f])', c)
    if m:
        c = '#' + ''.join(x * 2 for x in m.groups())
    return c


def gris(c):
    m = re.fullmatch(r'#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})', norm(c))
    if not m:
        return None
    r, g, b = (int(x, 16) for x in m.groups())
    return r if (r == g == b and 110 <= r <= 245) else None


def grises_de(svg):
    out = []
    for t in FIG.findall(svg):
        pass
    for m in FIG.finditer(svg):
        f = re.search(r'\bfill="([^"]+)"', m.group(0))
        if f and gris(f.group(1)) is not None and norm(f.group(1)) not in out:
            out.append(norm(f.group(1)))
    return out


def pinta(tag, mapa, borde=None):
    f = re.search(r'\bfill="([^"]+)"', tag)
    if not f or norm(f.group(1)) not in mapa:
        return tag
    tag = tag.replace(f.group(0), f'fill="{mapa[norm(f.group(1))]}"', 1)
    tag = re.sub(r'\s*fill-opacity="[^"]*"', '', tag)
    if borde and re.search(r'\bstroke="#000(000)?"', tag) and not tag.startswith('<rect'):
        tag = re.sub(r'\bstroke="#000(000)?"', f'stroke="{borde}"', tag, count=1)
    return tag


def colorea(s, categorias=False):
    rot = [0]
    fam = [0]
    if categorias:
        todos = []
        for svg in re.findall(r'<svg.*?</svg>', s, re.S):
            for g in grises_de(svg):
                if g not in todos:
                    todos.append(g)
        mapa = {g: CATEG[i % len(CATEG)] for i, g in enumerate(sorted(todos, key=gris, reverse=True))}

        def svg_cat(m):
            return FIG.sub(lambda t: pinta(t.group(0), mapa), m.group(0))
        s = re.sub(r'<svg.*?</svg>', svg_cat, s, flags=re.S)
        # leyendas en HTML con el mismo gris
        def bg(m):
            c = norm(m.group(2))
            return m.group(1) + mapa[c] if c in mapa else m.group(0)
        s = re.sub(r'(background(?:-color)?:\s*)(#[0-9a-fA-F]{3,6})\b', bg, s)
        return s, len(mapa)

    n = [0]

    def svg_fig(m):
        svg = m.group(0)
        gs = grises_de(svg)
        if not gs:
            return svg
        n[0] += 1
        if len(gs) == 1:
            relleno, borde = SUAVES[rot[0] % len(SUAVES)]
            rot[0] += 1
            return FIG.sub(lambda t: pinta(t.group(0), {gs[0]: relleno}, borde), svg)
        tonos = TONOS[fam[0] % len(TONOS)]
        fam[0] += 1
        orden = sorted(gs, key=gris, reverse=True)  # del más claro al más oscuro
        if len(orden) > len(tonos):
            return svg  # demasiados grises: no se toca
        paso = (len(tonos) - 1) / max(1, len(orden) - 1) if len(orden) > 1 else 0
        mapa = {g: tonos[round(i * paso)] if len(orden) < len(tonos) else tonos[i] for i, g in enumerate(orden)}
        if len(orden) == 2:
            mapa = {orden[0]: tonos[1], orden[1]: tonos[3]}
        return FIG.sub(lambda t: pinta(t.group(0), mapa), svg)
    s = re.sub(r'<svg.*?</svg>', svg_fig, s, flags=re.S)
    return s, n[0]


if __name__ == '__main__':
    for f in sys.argv[1:]:
        if 'simetria' in f:
            print('simetría: no se toca', f)
            continue
        s = open(f).read()
        cat = '/estadistica/' in f
        s2, k = colorea(s, cat)
        if s2 != s:
            open(f, 'w').write(s2)
        print(('categorías ' if cat else '') + f'{k} cambiados', f)
