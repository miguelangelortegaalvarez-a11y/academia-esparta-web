"""Dibujos SVG para combinatoria-sencilla, probabilidad y problemas-con-enteros (6º)."""
import math
from motor import COL, ent

# colores «de verdad» para bolas, sectores y fichas que se nombran en el texto
VIVO = {'rojo': ('#e5554a', '#a93226'), 'azul': ('#4a8fe0', '#245a9c'), 'verde': ('#5cb85c', '#2e7d32'),
        'amarillo': ('#f7d33c', '#b7950b'), 'blanco': ('#ffffff', '#6f8a78'), 'negro': ('#333333', '#111111'),
        'morado': ('#9b59d0', '#6c3483'), 'naranja': ('#f39c33', '#b9690e'), 'marron': ('#a0683a', '#6e4423')}
SUAVE = {'rojo': ('#fbd0cb', '#c0392b'), 'azul': ('#cfe3fa', '#2f6fb5'), 'verde': ('#cdeec8', '#3d8a37'),
         'amarillo': ('#fde9a8', '#b7791f'), 'morado': ('#e9d5ff', '#7e22ce'), 'naranja': ('#fed7aa', '#c2410c'),
         'blanco': ('#ffffff', '#6f8a78'), 'negro': ('#333333', '#111111'), 'marron': ('#e2c3a5', '#8a5a2b')}


def chip(txt, color=None, txtcol=None):
    """Etiqueta coloreada en línea (para cabeceras de tabla)."""
    f, s = SUAVE[color] if color else ('#fff', '#6f8a78')
    tc = txtcol or ('#fff' if color == 'negro' else '#25302a')
    return (f'<span style="display:inline-block;background:{f};border:1.5px solid {s};border-radius:8px;'
            f'padding:0 9px;font-weight:800;color:{tc}">{txt}</span>')


def _tw(t, fs=15):
    return len(t) * fs * 0.56 + 18


def arbol(niveles, vacias=(), hojas='vacio', colores=None, dy=32, hojaw=96, fs=15, gap_extra=34, mostrar_primero=True):
    """Diagrama de árbol de izquierda a derecha.
    niveles: [[etiquetas nivel 1], [nivel 2], ...] (cada nodo se ramifica en todo el nivel siguiente).
    vacias: niveles (1, 2, …) cuyas etiquetas se dejan en blanco para completar (salvo el primer grupo si mostrar_primero).
    hojas: 'vacio' (caja para escribir), 'no', o lista de textos.
    colores: dict etiqueta → nombre de color de SUAVE."""
    colores = colores or {}
    n = len(niveles)
    total = 1
    for l in niveles:
        total *= len(l)
    anchos = [max(44, max(_tw(t, fs) for t in l) + 4) for l in niveles]
    xs = []
    x = 26
    for k in range(n):
        x += gap_extra
        xs.append(x)
        x += anchos[k]
    xh = x + 26
    W = xh + (hojaw if hojas != 'no' else 0) + 6
    H = total * dy + 10
    out = []
    caminos = [[]]
    for l in niveles:
        caminos = [c + [i] for c in caminos for i in range(len(l))]

    def yhoja(i):
        return 5 + dy / 2 + i * dy

    # nodos: prefijo → (y)
    nodos = {}
    for k in range(n):
        tam = 1
        for l in niveles[k + 1:]:
            tam *= len(l)
        ngrupos = total // tam
        for g in range(ngrupos):
            ys = [yhoja(g * tam + j) for j in range(tam)]
            nodos[(k, g)] = sum(ys) / len(ys)
    # raíz
    yr = H / 2
    out.append(f'<circle cx="14" cy="{yr}" r="5" fill="#25302a"/>')
    for k in range(n):
        tam_hijos = len(niveles[k])
        for g in range(len([1 for key in nodos if key[0] == k])):
            y = nodos[(k, g)]
            ip = g // tam_hijos  # padre
            if k == 0:
                x0, y0 = 19, yr
            else:
                x0, y0 = xs[k - 1] + anchos[k - 1], nodos[(k - 1, ip)]
            out.append(f'<line x1="{x0}" y1="{y0}" x2="{xs[k]}" y2="{y}" stroke="#6f8a78" stroke-width="2"/>')
    for k in range(n):
        tam_hijos = len(niveles[k])
        cnt = len([1 for key in nodos if key[0] == k])
        for g in range(cnt):
            y = nodos[(k, g)]
            et = niveles[k][g % tam_hijos]
            ip = g // tam_hijos
            blanco = (k + 1) in vacias and not (mostrar_primero and ip == 0)
            w = anchos[k]
            if blanco:
                out.append(f'<rect x="{xs[k]}" y="{y-13}" width="{w}" height="26" rx="8" fill="#fff" stroke="#6f8a78" stroke-width="1.5" stroke-dasharray="4 3"/>')
            else:
                f, s = SUAVE[colores[et]] if et in colores else COL[(g % tam_hijos + 2 * k) % 6]
                tc = '#fff' if colores.get(et) == 'negro' else '#25302a'
                out.append(f'<rect x="{xs[k]}" y="{y-13}" width="{w}" height="26" rx="8" fill="{f}" stroke="{s}" stroke-width="2"/>'
                           f'<text x="{xs[k]+w/2}" y="{y+5}" text-anchor="middle" font-size="{fs}" style="fill:{tc}">{et}</text>')
    if hojas != 'no':
        for i in range(total):
            y = yhoja(i)
            out.append(f'<line x1="{xs[-1]+anchos[-1]+4}" y1="{y}" x2="{xh-4}" y2="{y}" stroke="#9bb5a4" stroke-width="1.5" stroke-dasharray="3 3"/>')
            if hojas == 'vacio':
                out.append(f'<rect x="{xh}" y="{y-13}" width="{hojaw}" height="26" rx="6" fill="#fff" stroke="#6f8a78" stroke-width="1.5"/>')
            else:
                out.append(f'<text x="{xh+6}" y="{y+5}" font-size="{fs}">{hojas[i]}</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" stroke-linejoin="round">' + ''.join(out) + '</svg>'


def bolsa(bolas, por_fila=5, r=12, rotulo=None):
    """Saco con bolas de colores. bolas = lista de nombres de VIVO (p. ej. ['rojo','rojo','azul'])."""
    sp = 2 * r + 7
    filas = math.ceil(len(bolas) / por_fila)
    W = por_fila * sp + 34
    hb = filas * sp
    top = 26
    H = top + hb + 20 + (24 if rotulo else 0)
    out = [f'<path d="M{W/2-26},{top-12} L{W/2+26},{top-12} L{W/2+18},{top+2} L{W/2-18},{top+2} Z" fill="#f6efdd" stroke="#9a8457" stroke-width="2.5" stroke-linejoin="round"/>',
           f'<rect x="8" y="{top}" width="{W-16}" height="{hb+14}" rx="22" fill="#f6efdd" stroke="#9a8457" stroke-width="2.5"/>',
           f'<line x1="{W/2-24}" y1="{top-4}" x2="{W/2+24}" y2="{top-4}" stroke="#b9690e" stroke-width="3" stroke-linecap="round"/>']
    for i, c in enumerate(bolas):
        fi, co = divmod(i, por_fila)
        en_fila = min(por_fila, len(bolas) - fi * por_fila)
        x0 = W / 2 - (en_fila - 1) * sp / 2
        cx, cy = x0 + co * sp, top + 6 + r + fi * sp
        f, s = VIVO[c]
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{s}" stroke-width="2"/>')
    if rotulo:
        out.append(f'<text x="{W/2}" y="{H-6}" text-anchor="middle" font-size="15">{rotulo}</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + ''.join(out) + '</svg>'


def ruleta(sectores, r=72, rotulo=None, etiquetas=None, fs=15):
    """Ruleta de sectores iguales. sectores = lista de colores (nombres de VIVO). etiquetas = textos dentro (opcional)."""
    n = len(sectores)
    W = 2 * r + 20
    cx = W / 2
    cy = r + 22
    H = cy + r + 10 + (24 if rotulo else 0)
    out = []
    for i, c in enumerate(sectores):
        a0 = -math.pi / 2 + 2 * math.pi * i / n
        a1 = -math.pi / 2 + 2 * math.pi * (i + 1) / n
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        f, s = VIVO[c]
        large = 1 if (a1 - a0) > math.pi else 0
        out.append(f'<path d="M{cx},{cy} L{x0:.2f},{y0:.2f} A{r},{r} 0 {large} 1 {x1:.2f},{y1:.2f} Z" fill="{f}" stroke="#25302a" stroke-width="2" stroke-linejoin="round"/>')
        if etiquetas:
            am = (a0 + a1) / 2
            tx, ty = cx + 0.68 * r * math.cos(am), cy + 0.68 * r * math.sin(am)
            tc = '#fff' if c in ('negro', 'azul', 'morado', 'rojo') else '#25302a'
            out.append(f'<text x="{tx:.1f}" y="{ty+5:.1f}" text-anchor="middle" font-size="{fs}" style="fill:{tc}">{etiquetas[i]}</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#25302a" stroke-width="2.5"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#25302a"/>')
    out.append(f'<path d="M{cx-9},{cy-r-20} L{cx+9},{cy-r-20} L{cx},{cy-r+4} Z" fill="#25302a"/>')
    if rotulo:
        out.append(f'<text x="{cx}" y="{H-6}" text-anchor="middle" font-size="15">{rotulo}</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + ''.join(out) + '</svg>'


def recta(lo=-10, hi=10, u=30, saltos=(), fs=14):
    """Recta numérica de enteros. saltos = [(desde, hasta)] dibujados como arcos con flecha."""
    W = (hi - lo) * u + 40
    y = 58 if saltos else 22
    H = y + 30
    out = [f'<line x1="8" y1="{y}" x2="{W-8}" y2="{y}" stroke="#25302a" stroke-width="2"/>',
           f'<path d="M{W-14},{y-5} L{W-6},{y} L{W-14},{y+5}" fill="none" stroke="#25302a" stroke-width="2"/>',
           f'<path d="M14,{y-5} L6,{y} L14,{y+5}" fill="none" stroke="#25302a" stroke-width="2"/>']
    for v in range(lo, hi + 1):
        x = 20 + (v - lo) * u
        out.append(f'<line x1="{x}" y1="{y-6}" x2="{x}" y2="{y+6}" stroke="#25302a" stroke-width="{2.5 if v == 0 else 1.5}"/>')
        out.append(f'<text x="{x}" y="{y+22}" text-anchor="middle" font-size="{fs}">{ent(v)}</text>')
    for i, (a, b2) in enumerate(saltos):
        xa, xb = 20 + (a - lo) * u, 20 + (b2 - lo) * u
        f, s = COL[(i * 2) % 6]
        h = 30
        out.append(f'<path d="M{xa},{y-4} Q{(xa+xb)/2},{y-4-2*h} {xb},{y-4}" fill="none" stroke="{s}" stroke-width="2.5"/>')
        d = 1 if xb > xa else -1
        out.append(f'<path d="M{xb-7*d},{y-14} L{xb},{y-4} L{xb-10*d},{y-7}" fill="none" stroke="{s}" stroke-width="2.5"/>')
        out.append(f'<circle cx="{xa}" cy="{y}" r="5" fill="{s}"/>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" stroke-linejoin="round">' + ''.join(out) + '</svg>'


def edificio(arriba=6, abajo=4, h=24, fs=14):
    """Edificio con plantas sobre la calle (+), planta baja (0) y sótanos (−)."""
    n = arriba + abajo + 1
    W = 200
    H = n * h + 20
    out = []
    xb, wb = 70, 110
    y_calle = 10 + (arriba + 1) * h
    out.append(f'<rect x="0" y="{y_calle}" width="{W}" height="{H-y_calle}" fill="#efe0c8"/>')
    for i, p in enumerate(range(arriba, -abajo - 1, -1)):
        y = 10 + i * h
        f, s = (('#cfe3fa', '#2f6fb5') if p > 0 else ('#cdeec8', '#3d8a37') if p == 0 else ('#fed7aa', '#c2410c'))
        out.append(f'<rect x="{xb}" y="{y}" width="{wb}" height="{h}" fill="{f}" stroke="{s}" stroke-width="1.5"/>')
        out.append(f'<text x="{xb-10}" y="{y+h/2+5}" text-anchor="end" font-size="{fs}">{ent(p)}</text>')
        lab = 'planta baja' if p == 0 else ('sótano ' + str(-p) if p < 0 else '')
        if lab:
            out.append(f'<text x="{xb+wb/2}" y="{y+h/2+5}" text-anchor="middle" font-size="13">{lab}</text>')
    out.append(f'<line x1="0" y1="{y_calle}" x2="{W}" y2="{y_calle}" stroke="#25302a" stroke-width="2.5"/>')
    out.append(f'<text x="4" y="{y_calle-6}" font-size="13">calle</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" stroke-linejoin="round">' + ''.join(out) + '</svg>'


def mar(objetos, top=40, bot=-40, k=3.6, paso=5, cada=10, fs=14):
    """Escala vertical de alturas con el nivel del mar. objetos = [(altura, nombre, color)]."""
    W = 330
    y0 = 14
    H = int((top - bot) * k + 2 * y0)

    def Y(v):
        return y0 + (top - v) * k
    out = [f'<rect x="60" y="{Y(0)}" width="{W-60}" height="{Y(bot)-Y(0)+6}" fill="#cfe3fa"/>',
           f'<line x1="60" y1="{Y(0)}" x2="{W}" y2="{Y(0)}" stroke="#2f6fb5" stroke-width="2.5"/>',
           f'<text x="{W-6}" y="{Y(0)-6}" text-anchor="end" font-size="13">nivel del mar</text>',
           f'<line x1="56" y1="{Y(top)}" x2="56" y2="{Y(bot)}" stroke="#25302a" stroke-width="2"/>']
    for v in range(bot, top + 1, paso):
        lg = v % cada == 0
        out.append(f'<line x1="{50 if lg else 52}" y1="{Y(v)}" x2="62" y2="{Y(v)}" stroke="#25302a" stroke-width="{1.8 if lg else 1.2}"/>')
        if lg:
            out.append(f'<text x="44" y="{Y(v)+5}" text-anchor="end" font-size="{fs}">{ent(v)}</text>')
    for i, (h, nom, c) in enumerate(objetos):
        x = 100 + (i % 2) * 110
        f, s = VIVO[c]
        out.append(f'<line x1="62" y1="{Y(h)}" x2="{x}" y2="{Y(h)}" stroke="{s}" stroke-width="1.5" stroke-dasharray="4 3"/>')
        out.append(f'<circle cx="{x}" cy="{Y(h)}" r="8" fill="{f}" stroke="{s}" stroke-width="2"/>')
        out.append(f'<text x="{x+14}" y="{Y(h)+(-8 if h == 0 else 5)}" font-size="15">{nom}</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" stroke-linejoin="round">' + ''.join(out) + '</svg>'


def figs(items):
    return '<div class="fig">' + ''.join(f'<div>{s}<div>{t}</div></div>' for s, t in items) + '</div>'


def lado(svg, html, gap=24):
    return f'<div style="display:flex;gap:{gap}px;align-items:center;justify-content:center">{svg}<div style="flex:1">{html}</div></div>'


def rodear(items, ops):
    """Lista de frases con opciones (pastillas) para rodear. items = [(texto, correcta)]. Comprueba que no alternan."""
    vals = [c for _, c in items]
    if len(vals) >= 4 and len(set(ops)) == 2:
        assert not all(vals[i] != vals[i + 1] for i in range(len(vals) - 1)), 'opciones alternan'
    assert len(set(vals)) > 1
    return '<div class="vf">' + ''.join(
        f'<div class="vf-it"><span>{t}</span><span class="pills">' + ''.join(f'<span class="pv">{o}</span>' for o in ops) + '</span></div>'
        for t, _ in items) + '</div>'
