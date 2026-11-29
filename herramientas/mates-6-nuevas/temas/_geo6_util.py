"""Dibujos SVG para los temas de cuerpos, volumen y coordenadas (6º)."""
import math
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent))
from motor import COL, ent

OSC = '#333'
TX = 'paint-order="stroke" stroke="#fff" stroke-width="3" stroke-linejoin="round"'


def t(x, y, s, anchor='middle', fs=15, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{fs}" {TX} {extra}>{s}</text>'


def img(nombre, w=90):
    return (f'<svg viewBox="0 0 60 60" style="width:{w}px"><image href="../../../../../../img-fichas/cuerpos/{nombre}.png" '
            f'x="0" y="0" width="60" height="60" preserveAspectRatio="xMidYMid meet"/></svg>')


def P(pts):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def caja(L, W, H, ll=None, lw=None, lh=None, color=2, rej=None, k=0.55, ang=35):
    """Ortoedro en perspectiva caballera. L ancho frontal, W fondo, H alto (px).
    ll, lw, lh = rótulos. rej = (nl, nw, nh) para dibujar cubitos."""
    fill, st = COL[color]
    ox = W * k * math.cos(math.radians(ang))
    oy = W * k * math.sin(math.radians(ang))
    padl = 14 + (7.5 * len(lh) if lh else 0)
    x0 = padl
    y0 = oy + H + 8
    A, B, C, D = (x0, y0), (x0 + L, y0), (x0 + L, y0 - H), (x0, y0 - H)
    a, bb, c, d = [(p[0] + ox, p[1] - oy) for p in (A, B, C, D)]
    padr = 10 + (7.5 * len(lw) if lw else 0)
    Wt = x0 + L + ox + padr
    Ht = y0 + (26 if ll else 10)
    s = f'<svg width="{Wt:.0f}" height="{Ht:.0f}" viewBox="0 0 {Wt:.0f} {Ht:.0f}">'
    # ocultas
    for q in (A, bb, d):
        s += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{st}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    s += f'<polygon points="{P([D, C, c, d])}" fill="{fill}" fill-opacity=".75" stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<polygon points="{P([B, bb, c, C])}" fill="{fill}" fill-opacity=".9" stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<polygon points="{P([A, B, C, D])}" fill="{fill}" stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>'
    if rej:
        nl, nw, nh = rej
        g = f'stroke="{st}" stroke-width="1.2"'
        for i in range(1, nl):
            x = x0 + L * i / nl
            s += f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0 - H}" {g}/>'
            s += f'<line x1="{x:.1f}" y1="{y0 - H}" x2="{x + ox:.1f}" y2="{y0 - H - oy:.1f}" {g}/>'
        for j in range(1, nh):
            y = y0 - H * j / nh
            s += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + L}" y2="{y:.1f}" {g}/>'
            s += f'<line x1="{x0 + L}" y1="{y:.1f}" x2="{x0 + L + ox:.1f}" y2="{y - oy:.1f}" {g}/>'
        for m in range(1, nw):
            dx, dy = ox * m / nw, oy * m / nw
            s += f'<line x1="{x0 + dx:.1f}" y1="{y0 - H - dy:.1f}" x2="{x0 + L + dx:.1f}" y2="{y0 - H - dy:.1f}" {g}/>'
            s += f'<line x1="{x0 + L + dx:.1f}" y1="{y0 - dy:.1f}" x2="{x0 + L + dx:.1f}" y2="{y0 - H - dy:.1f}" {g}/>'
    if ll:
        s += t(x0 + L / 2, y0 + 20, ll)
    if lh:
        s += t(x0 - 7, y0 - H / 2 + 5, lh, 'end')
    if lw:
        s += t(x0 + L + ox / 2 + 8, y0 - oy / 2 + 8, lw, 'start')
    return s + '</svg>'


def prisma_tri(b, h, L, lb=None, lh=None, lL=None, lhip=None, color=0, k=0.6, ang=30):
    """Prisma triangular tumbado: base = triángulo rectángulo (catetos b horizontal, h vertical), largo L hacia el fondo."""
    fill, st = COL[color]
    ox = L * k * math.cos(math.radians(ang))
    oy = L * k * math.sin(math.radians(ang))
    x0 = 14 + (8 * len(lh) if lh else 0)
    y0 = oy + h + 8
    A, B, C = (x0, y0), (x0 + b, y0), (x0, y0 - h)
    a, bb, c = [(p[0] + ox, p[1] - oy) for p in (A, B, C)]
    padr = 12 + (8 * len(lL) if lL else 0)
    Wt = x0 + b + ox + padr
    Ht = y0 + (26 if lb else 10)
    s = f'<svg width="{Wt:.0f}" height="{Ht:.0f}" viewBox="0 0 {Wt:.0f} {Ht:.0f}">'
    for q in (A, bb, c):
        s += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{st}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    s += f'<polygon points="{P([B, bb, c, C])}" fill="{fill}" fill-opacity=".8" stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<polygon points="{P([A, B, C])}" fill="{fill}" stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>'
    # ángulo recto
    s += f'<polyline points="{P([(x0 + 11, y0), (x0 + 11, y0 - 11), (x0, y0 - 11)])}" fill="none" stroke="{st}" stroke-width="1.5"/>'
    if lb:
        s += t(x0 + b / 2, y0 + 20, lb)
    if lh:
        s += t(x0 - 7, y0 - h / 2 + 5, lh, 'end')
    if lL:
        s += t(x0 + b + ox / 2 + 8, y0 - oy / 2 + 8, lL, 'start')
    if lhip:
        s += t(x0 + b / 2 + 0.3 * ox, y0 - h / 2 - 0.3 * oy + 5, lhip)
    return s + '</svg>'


def cilindro(R, Hh, lr=None, lh=None, color=2, ry=None):
    """Cilindro de pie con radio (sólido) y altura (cota discontinua a la derecha)."""
    fill, st = COL[color]
    ry = ry or R * 0.32
    padt = 22 if lr else 6
    padr = 22 + (8 * len(lh) + 6 if lh else 0)
    cx = 8 + R
    y1 = padt + ry
    y2 = y1 + Hh
    Wt = cx + R + padr
    Ht = y2 + ry + 8
    s = f'<svg width="{Wt:.0f}" height="{Ht:.0f}" viewBox="0 0 {Wt:.0f} {Ht:.0f}">'
    s += (f'<path d="M{cx - R},{y1} L{cx - R},{y2} A{R},{ry} 0 0 0 {cx + R},{y2} L{cx + R},{y1} Z" fill="{fill}" stroke="none"/>')
    s += f'<path d="M{cx - R},{y2} A{R},{ry} 0 0 1 {cx + R},{y2}" fill="none" stroke="{st}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    s += f'<path d="M{cx - R},{y2} A{R},{ry} 0 0 0 {cx + R},{y2}" fill="none" stroke="{st}" stroke-width="2.5"/>'
    s += f'<line x1="{cx - R}" y1="{y1}" x2="{cx - R}" y2="{y2}" stroke="{st}" stroke-width="2.5"/>'
    s += f'<line x1="{cx + R}" y1="{y1}" x2="{cx + R}" y2="{y2}" stroke="{st}" stroke-width="2.5"/>'
    s += f'<ellipse cx="{cx}" cy="{y1}" rx="{R}" ry="{ry}" fill="#fff" stroke="{st}" stroke-width="2.5"/>'
    s += f'<ellipse cx="{cx}" cy="{y1}" rx="{R}" ry="{ry}" fill="{fill}" fill-opacity=".6" stroke="{st}" stroke-width="2.5"/>'
    if lr and not lr.startswith('r'):
        lr = 'r = ' + lr
    if lh and not lh.startswith('h'):
        lh = 'h = ' + lh
    padr = 22 + (8 * len(lh) + 6 if lh else 0)
    Wt = max(cx + R + padr, cx + R / 2 + 4 * len(lr) + 6 if lr else 0)
    s = s.replace(s[:s.index('>') + 1], f'<svg width="{Wt:.0f}" height="{Ht:.0f}" viewBox="0 0 {Wt:.0f} {Ht:.0f}">', 1)
    if lr:
        s += f'<line x1="{cx}" y1="{y1}" x2="{cx + R}" y2="{y1}" stroke="{OSC}" stroke-width="2"/><circle cx="{cx}" cy="{y1}" r="2.5" fill="{OSC}"/>'
        s += t(cx + R / 2, y1 - ry - 5, lr)
    if lh:
        xc = cx + R + 12
        s += (f'<line x1="{xc}" y1="{y1}" x2="{xc}" y2="{y2}" stroke="{OSC}" stroke-width="1.8" stroke-dasharray="5 3"/>'
              f'<line x1="{xc - 5}" y1="{y1}" x2="{xc + 5}" y2="{y1}" stroke="{OSC}" stroke-width="1.8"/>'
              f'<line x1="{xc - 5}" y1="{y2}" x2="{xc + 5}" y2="{y2}" stroke="{OSC}" stroke-width="1.8"/>')
        s += t(xc + 7, (y1 + y2) / 2 + 5, lh, 'start')
    return s + '</svg>'


# ───────── desarrollos planos ─────────
def red_cubo(celdas, s=26, color=2):
    """celdas = [(col, fila)] de los 6 cuadrados."""
    fill, st = COL[color]
    mc = max(c for c, _ in celdas) + 1
    mf = max(f for _, f in celdas) + 1
    W, Hh = mc * s + 6, mf * s + 6
    o = f'<svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">'
    for c, f in celdas:
        o += f'<rect x="{3 + c * s}" y="{3 + f * s}" width="{s}" height="{s}" fill="{fill}" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>'
    return o + '</svg>'


def red_cilindro(R=18, w=110, h=60, color=0, lr=None, lw=None, lh=None):
    fill, st = COL[color]
    padl = 10 + (8 * len(lh) + 4 if lh else 0)
    x0 = padl
    W = x0 + w + 10
    cy1 = 4 + R
    y0 = cy1 + R
    Hh = y0 + h + 2 * R + 4
    cx = x0 + w / 2
    o = f'<svg width="{W:.0f}" height="{Hh:.0f}" viewBox="0 0 {W:.0f} {Hh:.0f}">'
    o += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{fill}" stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>'
    o += f'<circle cx="{cx}" cy="{cy1}" r="{R}" fill="{fill}" stroke="{st}" stroke-width="2.5"/>'
    o += f'<circle cx="{cx}" cy="{y0 + h + R}" r="{R}" fill="{fill}" stroke="{st}" stroke-width="2.5"/>'
    if lr:
        o += f'<line x1="{cx}" y1="{cy1}" x2="{cx + R}" y2="{cy1}" stroke="{OSC}" stroke-width="2"/><circle cx="{cx}" cy="{cy1}" r="2.5" fill="{OSC}"/>'
        o += t(cx + R + 6, cy1 + 5, lr, 'start')
    if lw:
        o += t(cx, y0 + h / 2 + 5, lw)
    if lh:
        o += t(x0 - 6, y0 + h / 2 + 5, lh, 'end')
    return o + '</svg>'


def red_piramide(s=40, color=3):
    fill, st = COL[color]
    a = s * 0.85
    W = s + 2 * a + 8
    x0, y0 = 4 + a, 4 + a
    sq = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
    tri = [[(x0, y0), (x0 + s, y0), (x0 + s / 2, y0 - a)], [(x0 + s, y0), (x0 + s, y0 + s), (x0 + s + a, y0 + s / 2)],
           [(x0, y0 + s), (x0 + s, y0 + s), (x0 + s / 2, y0 + s + a)], [(x0, y0), (x0, y0 + s), (x0 - a, y0 + s / 2)]]
    o = f'<svg width="{W:.0f}" height="{W:.0f}" viewBox="0 0 {W:.0f} {W:.0f}">'
    for tr in tri:
        o += f'<polygon points="{P(tr)}" fill="{fill}" fill-opacity=".8" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>'
    o += f'<polygon points="{P(sq)}" fill="{fill}" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>'
    return o + '</svg>'


def red_prisma_tri(s=34, h=70, color=1):
    """Tres rectángulos iguales y dos triángulos equiláteros en el del medio."""
    fill, st = COL[color]
    th = s * math.sqrt(3) / 2
    W = 3 * s + 8
    y0 = 4 + th
    Hh = y0 + h + th + 4
    o = f'<svg width="{W:.0f}" height="{Hh:.0f}" viewBox="0 0 {W:.0f} {Hh:.0f}">'
    for i in range(3):
        o += f'<rect x="{4 + i * s}" y="{y0:.1f}" width="{s}" height="{h}" fill="{fill}" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>'
    x = 4 + s
    o += f'<polygon points="{P([(x, y0), (x + s, y0), (x + s / 2, y0 - th)])}" fill="{fill}" fill-opacity=".8" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>'
    o += f'<polygon points="{P([(x, y0 + h), (x + s, y0 + h), (x + s / 2, y0 + h + th)])}" fill="{fill}" fill-opacity=".8" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>'
    return o + '</svg>'


def red_caja(a, b, c, la=None, lb=None, lc=None, color=4, k=1):
    """Desarrollo de un ortoedro (cruz): largo a, ancho b, alto c (px)."""
    fill, st = COL[color]
    padl = 10 + (8 * len(lc) + 4 if lc else 0)
    # columnas: c | a | c | a ; filas: b | c | b   (cruz con tapa y fondo sobre la 2ª columna)
    x0 = padl
    xs = [x0, x0 + c, x0 + c + a, x0 + 2 * c + a]
    ws = [c, a, c, a]
    y0 = 6
    yb = y0 + c
    W = x0 + 2 * c + 2 * a + 10
    Hh = y0 + 2 * c + b + 26
    o = f'<svg width="{W:.0f}" height="{Hh:.0f}" viewBox="0 0 {W:.0f} {Hh:.0f}">'
    for i in range(4):
        o += f'<rect x="{xs[i]}" y="{yb}" width="{ws[i]}" height="{b}" fill="{fill}" stroke="{st}" stroke-width="2" stroke-linejoin="round" fill-opacity="{1 if i % 2 else .75}"/>'
    o += f'<rect x="{xs[1]}" y="{y0}" width="{a}" height="{c}" fill="{fill}" fill-opacity=".55" stroke="{st}" stroke-width="2"/>'
    o += f'<rect x="{xs[1]}" y="{yb + b}" width="{a}" height="{c}" fill="{fill}" fill-opacity=".55" stroke="{st}" stroke-width="2"/>'
    if la:
        o += t(xs[1] + a / 2, yb + b + c + 18, la)
    if lb:
        o += t(x0 - 6, yb + b / 2 + 5, lb, 'end')
    if lc:
        o += t(xs[1] - 6, y0 + c / 2 + 5, lc, 'end')
    return o + '</svg>'


# ───────── plano de coordenadas ─────────
def plano(n=6, cel=26, puntos=(), poligonos=(), flechas=(), m=None, numeros=True, ny=None):
    """Cuadrícula de −n a n. puntos = [(x, y, rótulo, color, (dx,dy))]; poligonos = [(lista, color, relleno)]."""
    ny = ny or n
    m = m or 30
    W = 2 * n * cel + 2 * m
    Hh = 2 * ny * cel + 2 * m
    ox, oy = m + n * cel, m + ny * cel
    X = lambda x: ox + x * cel
    Y = lambda y: oy - y * cel
    o = f'<svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">'
    for i in range(-n, n + 1):
        o += f'<line x1="{X(i)}" y1="{Y(-ny)}" x2="{X(i)}" y2="{Y(ny)}" stroke="#c7d6cc" stroke-width="1"/>'
    for j in range(-ny, ny + 1):
        o += f'<line x1="{X(-n)}" y1="{Y(j)}" x2="{X(n)}" y2="{Y(j)}" stroke="#c7d6cc" stroke-width="1"/>'
    for pts, color, rel in poligonos:
        f, st = COL[color]
        o += (f'<polygon points="{P([(X(x), Y(y)) for x, y in pts])}" fill="{f if rel else "none"}" fill-opacity=".7" '
              f'stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>')
    for (x1, y1), (x2, y2), color in flechas:
        st = COL[color][1]
        a1, b1, a2, b2 = X(x1), Y(y1), X(x2), Y(y2)
        L = math.hypot(a2 - a1, b2 - b1)
        ux, uy = (a2 - a1) / L, (b2 - b1) / L
        e2x, e2y = a2 - ux * 6, b2 - uy * 6
        o += f'<line x1="{a1}" y1="{b1}" x2="{e2x:.1f}" y2="{e2y:.1f}" stroke="{st}" stroke-width="2.5"/>'
        hx, hy = a2 - ux * 13, b2 - uy * 13
        o += f'<polygon points="{a2 - ux * 3:.1f},{b2 - uy * 3:.1f} {hx - uy * 6:.1f},{hy + ux * 6:.1f} {hx + uy * 6:.1f},{hy - ux * 6:.1f}" fill="{st}"/>'
    o += f'<line x1="{X(-n) - 8}" y1="{oy}" x2="{X(n) + 14}" y2="{oy}" stroke="#25302a" stroke-width="2"/>'
    o += f'<line x1="{ox}" y1="{Y(ny) - 14}" x2="{ox}" y2="{Y(-ny) + 8}" stroke="#25302a" stroke-width="2"/>'
    o += f'<polygon points="{X(n) + 18},{oy} {X(n) + 9},{oy - 5} {X(n) + 9},{oy + 5}" fill="#25302a"/>'
    o += f'<polygon points="{ox},{Y(ny) - 18} {ox - 5},{Y(ny) - 9} {ox + 5},{Y(ny) - 9}" fill="#25302a"/>'
    o += t(X(n) + 14, oy - 9, 'x', fs=15) + t(ox + 13, Y(ny) - 8, 'y', fs=15)
    if numeros:
        for i in range(-n, n + 1):
            if i:
                o += t(X(i) - (3 if i < 0 else 0), oy + 16, ent(i), fs=13, extra='stroke-width="4"')
        for j in range(-ny, ny + 1):
            if j:
                o += t(ox - 8, Y(j) + (10 if j == -1 else 5), ent(j), 'end', fs=13, extra='stroke-width="4"')
    usados = []
    for p in puntos:
        x, y, lab, color = p[:4]
        if len(p) > 4:
            dx, dy = p[4]
        else:
            # cajas ocupadas: números de los ejes y los propios ejes
            def caja_lab(dx, dy):
                x1 = X(x) + dx if dx >= 0 else X(x) + dx - 12
                return (x1, Y(y) + dy - 13, x1 + 12, Y(y) + dy + 2)
            ocup = []
            for i in range(-n, n + 1):
                if i:
                    cxn = X(i) - (3 if i < 0 else 0)
                    ocup.append((cxn - 4.5 * len(ent(i)) - 2, oy + 3, cxn + 4.5 * len(ent(i)) + 2, oy + 20))
            for j in range(-ny, ny + 1):
                if j:
                    bj = Y(j) + (10 if j == -1 else 5)
                    ocup.append((ox - 8 - 9 * len(ent(j)) - 2, bj - 13, ox - 6, bj + 3))
            ocup.append((ox - 1.5, -1e9, ox + 1.5, 1e9))
            ocup.append((-1e9, oy - 1.5, 1e9, oy + 1.5))
            ocup += usados
            cands = [((7 if x >= 0 else -7), (-7 if y >= 0 else 17)), ((-7 if x >= 0 else 7), (-7 if y >= 0 else 17)),
                     ((7 if x >= 0 else -7), (17 if y >= 0 else -7)), ((-7 if x >= 0 else 7), (17 if y >= 0 else -7))]
            def choca(bx):
                return any(bx[0] < q[2] and q[0] < bx[2] and bx[1] < q[3] and q[1] < bx[3] for q in ocup)
            dx, dy = next((c for c in cands if not choca(caja_lab(*c))), cands[0])
            usados.append(caja_lab(dx, dy))
        st = COL[color][1]
        o += f'<circle cx="{X(x)}" cy="{Y(y)}" r="4.5" fill="{st}"/>'
        if lab:
            anc = 'start' if dx >= 0 else 'end'
            o += t(X(x) + dx, Y(y) + dy, lab, anc, fs=16, extra=f'style="fill:{st}"')
    return o + '</svg>'
