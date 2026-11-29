"""Ejercicios nuevos para la última página: 3º Mates · geometría (ángulos, polígonos, rectas) y medida
(capacidad, dinero, reloj, longitud, masa, superficie). Lista K2."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa


# ───────── parche: las fichas de geometría de 3º numeran sin punto («1», no «1.») ─────────
# aplicar() de extras56 solo busca «<span class="num">N.</span>» y fallaría (max de lista vacía).
# Se envuelve aplicar() para que, si la ficha no tiene ningún número con punto, cuente también los
# que van sin punto. Para el resto de fichas no cambia nada.
def _envolver():
    for nombre in ('__main__', 'extras56'):
        m = sys.modules.get(nombre)
        if m is None or not hasattr(m, 'aplicar') or getattr(m.aplicar, '_k2', False):
            continue
        orig = m.aplicar

        def aplicar(rel, todos=None, _orig=orig, _m=m):
            s = (_m.RAIZ / rel).read_text()
            if re.search(r'<span class="num">\d+\.</span>', s) or 'class="problema-num"' in s:
                return _orig(rel, todos)
            # numeración sin punto: se inserta una marca temporal que aplicar() sí reconoce
            base = _m.quitar(s) if 'id="extras56"' in s else s
            n = max(int(x) for x in re.findall(r'<span class="num">(\d+)</span>', base))
            marca = f'<!--k2--><span class="num">{n}.</span><!--/k2-->'
            (_m.RAIZ / rel).write_text(s.replace('</body>', marca + '</body>', 1))
            try:
                _orig(rel, todos)
            finally:
                t = (_m.RAIZ / rel).read_text()
                assert t.count(marca) == 1
                (_m.RAIZ / rel).write_text(t.replace(marca, '', 1))
        aplicar._k2 = True
        m.aplicar = aplicar


_envolver()


# ───────── ayudantes ─────────
def ej(num, emo, enunciado, cuerpo, punto=True):
    p = '.' if punto else ''
    return (f'<div class="ej-blq"><div class="mz"><div class="ej-block">'
            f'<div class="ej-enunciado"><span class="num">{num}{p}</span><span class="ej-emo">{emo}</span>'
            f'<span class="txt-flex"> {enunciado}</span></div>{cuerpo}</div></div></div>')


def fila_flex(items, gap='12px 26px'):
    return (f'<div class="x56-k2" style="display:flex;flex-wrap:wrap;gap:{gap};justify-content:center;'
            f'align-items:flex-end;margin:6px 0 4px">' + ''.join(items) + '</div>')


def caja(dibujo, pie, letra=None):
    t = f'<div style="font-size:15px;font-weight:800;color:#1F3D2B">{letra}</div>' if letra else ''
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:4px;font-size:16px">'
            f'{t}{dibujo}<div>{pie}</div></div>')


def renglon():
    return '<div class="x56-l" style="display:block;width:100%;height:30px;margin:8px 0"></div>'


ROJO, AZUL = '#d64541', '#2f6fd6'
NUM_POS = [(50, 17), (68, 22), (82, 36), (87, 54), (82, 72), (68, 86), (50, 91), (32, 86), (18, 72), (13, 54), (18, 36), (32, 22)]


def reloj(h=None, m=0, px=96):
    """Reloj como el de las fichas. Horaria ROJA en su posición proporcional, minutera AZUL."""
    nums = ''.join(f'<text x="{x}" y="{y}">{12 if i == 0 else i}</text>' for i, (x, y) in enumerate(NUM_POS))
    agujas = ''
    if h is not None:
        am = math.radians(m * 6)
        ah = math.radians(((h % 12) + m / 60) * 30)
        mx, my = 50 + 31 * math.sin(am), 50 - 31 * math.cos(am)
        hx, hy = 50 + 21 * math.sin(ah), 50 - 21 * math.cos(ah)
        agujas = (f'<line x1="50" y1="50" x2="{mx:.1f}" y2="{my:.1f}" stroke="{AZUL}" stroke-width="2.5" stroke-linecap="round"/>'
                  f'<line x1="50" y1="50" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{ROJO}" stroke-width="4" stroke-linecap="round"/>')
    return (f'<svg viewBox="0 0 100 100" width="{px}" height="{px}"><circle cx="50" cy="50" r="46" fill="#fffdf3" stroke="#2e8b57" stroke-width="4"/>'
            f'<g font-family="Nunito,sans-serif" font-size="10" font-weight="700" text-anchor="middle" fill="#000">{nums}</g>'
            f'{agujas}<circle cx="50" cy="50" r="2.5" fill="#000"/></svg>')


def angulo(deg, w=130, h=90):
    """Ángulo con un lado horizontal hacia la derecha y el otro girado deg grados. Arco de color."""
    vx, vy, L = (w / 2, h - 14, 52) if deg > 100 else (24, h - 14, 70)
    a = math.radians(deg)
    x2, y2 = vx + L * math.cos(a), vy - L * math.sin(a)
    if deg == 90:
        marca = (f'<path d="M{vx + 14},{vy} L{vx + 14},{vy - 14} L{vx},{vy - 14}" fill="#fde9a8" stroke="#b7791f" stroke-width="2"/>')
    else:
        r = 16
        ex, ey = vx + r * math.cos(a), vy - r * math.sin(a)
        grande = 1 if deg > 180 else 0
        marca = (f'<path d="M{vx},{vy} L{vx + r},{vy} A{r},{r} 0 {grande} 0 {ex:.1f},{ey:.1f} Z" fill="#fde9a8" stroke="#b7791f" stroke-width="2"/>')
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{marca}'
            f'<line x1="{vx}" y1="{vy}" x2="{vx + L}" y2="{vy}" stroke="#222" stroke-width="3" stroke-linecap="round"/>'
            f'<line x1="{vx}" y1="{vy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#222" stroke-width="3" stroke-linecap="round"/></svg>')


def poligono(pts, fill='#ffffff', stroke='#222', w=110, h=90, extra='', sw=2.5):
    p = ' '.join(f'{x},{y}' for x, y in pts)
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}"><polygon points="{p}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linejoin="round"/>{extra}</svg>')


def regular(nl, cx=55, cy=47, r=38, rot=-90):
    return [(round(cx + r * math.cos(math.radians(rot + 360 * i / nl)), 1),
             round(cy + r * math.sin(math.radians(rot + 360 * i / nl)), 1)) for i in range(nl)]


def puntos(cols=5, filas=4, paso=24, trazo=None, fill='#cfe3fa', stroke='#2f6fb5'):
    w, h = (cols - 1) * paso + 20, (filas - 1) * paso + 20
    t = ''
    if trazo:
        p = ' '.join(f'{10 + c * paso},{10 + f * paso}' for c, f in trazo)
        t = f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="2.5" stroke-linejoin="round"/>'
    d = ''.join(f'<circle cx="{10 + c * paso}" cy="{10 + f * paso}" r="2.6" fill="#222"/>' for c in range(cols) for f in range(filas))
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{t}{d}</svg>'


def cuadricula(cols, filas, celdas=(), fill='#cdeec8', stroke='#3d8a37', paso=20):
    w, h = cols * paso + 2, filas * paso + 2
    r = ''.join(f'<rect x="{1 + c * paso}" y="{1 + f * paso}" width="{paso}" height="{paso}" fill="{fill}"/>' for c, f in celdas)
    g = ''.join(f'<line x1="{1 + c * paso}" y1="1" x2="{1 + c * paso}" y2="{h - 1}"/>' for c in range(cols + 1))
    g += ''.join(f'<line x1="1" y1="{1 + f * paso}" x2="{w - 1}" y2="{1 + f * paso}"/>' for f in range(filas + 1))
    borde = ''
    if celdas:
        cs = set(celdas)
        for c, f in cs:
            x, y = 1 + c * paso, 1 + f * paso
            if (c, f - 1) not in cs:
                borde += f'<line x1="{x}" y1="{y}" x2="{x + paso}" y2="{y}"/>'
            if (c, f + 1) not in cs:
                borde += f'<line x1="{x}" y1="{y + paso}" x2="{x + paso}" y2="{y + paso}"/>'
            if (c - 1, f) not in cs:
                borde += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + paso}"/>'
            if (c + 1, f) not in cs:
                borde += f'<line x1="{x + paso}" y1="{y}" x2="{x + paso}" y2="{y + paso}"/>'
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{r}<g stroke="#9bb5a4" stroke-width="1">{g}</g>'
            f'<g stroke="{stroke}" stroke-width="2.5" stroke-linecap="square">{borde}</g></svg>')


def tabla(cab, ok, filas):
    hh = '<tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>'
    o = ''.join('<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in ok)
    r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas)
    return f'<table class="x56-tab" style="margin-left:auto;margin-right:auto">{hh}{o}{r}</table>'


def grid(filas):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{x}</div>' for x in filas) + '</div>'


def eur(c):
    """Céntimos → «3,45 €» (como en las fichas)."""
    assert c >= 0
    return f'{c // 100},{c % 100:02d} €'


def ml(x):
    return mil(x)


def tipo_ang(d):
    d = d % 360
    d = min(d, 360 - d)
    return 'agudo' if d < 90 else 'recto' if d == 90 else 'llano' if d == 180 else 'obtuso'


def ang_tri(p, a, b):
    """Ángulo (grados) en el vértice p del triángulo p-a-b."""
    v1 = (a[0] - p[0], a[1] - p[1])
    v2 = (b[0] - p[0], b[1] - p[1])
    c = (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
    return math.degrees(math.acos(max(-1, min(1, c))))


def tri_nombre_lados(a, b, c):
    assert a + b > c and a + c > b and b + c > a
    s = len({a, b, c})
    return {1: 'EQUILÁTERO', 2: 'ISÓSCELES', 3: 'ESCALENO'}[s]


def corta(p1, p2, p3, p4):
    """Punto de corte de los segmentos p1p2 y p3p4 (o None)."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(d) < 1e-9:
        return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / d
    if 0 <= t <= 1 and 0 <= u <= 1:
        return (round(x1 + t * (x2 - x1), 3), round(y1 + t * (y2 - y1), 3))
    return None


def svg_rectas(segs, w=140, h=100, colores=None):
    colores = colores or ['#2f6fb5'] * len(segs)
    ls = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
                 for (a, b), c in zip(segs, colores))
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{ls}</svg>'


# ═════════════════ GEOMETRÍA ═════════════════
def angulos_f6(n):
    # 5: ángulo que forman las agujas a las horas en punto
    def tipo_hora(h):
        return tipo_ang(h * 30)
    assert tipo_hora(10) == 'agudo'
    horas = [1, 9, 8, 6]
    sol = [tipo_hora(h) for h in horas]
    assert sol == ['agudo', 'recto', 'obtuso', 'llano'] and not {2, 3, 4} & set(horas + [10])
    mod = caja(reloj(10, 0, 92), f'10 en punto<br>{l("agudo", 90)}')
    items = [caja(reloj(h, 0, 92), f'{h} en punto<br>{l(w=100)}') for h in horas]
    e1 = ej(n, '🕰️', 'Mira las agujas a cada hora en punto. ¿Qué ángulo forman? Escribe <b>agudo</b>, <b>recto</b>, <b>obtuso</b> o <b>llano</b>.',
            mira(fila_flex([mod])) + fila_flex(items), punto=False)
    return e1
    # 6: ordenar ángulos de más cerrado a más abierto
    modelo = {'P': 120, 'Q': 45, 'R': 90}
    om = ''.join(sorted(modelo, key=modelo.get))
    assert om == 'QRP'
    angs = {'A': 150, 'B': 30, 'C': 90, 'D': 60}
    orden = sorted(angs, key=angs.get)
    assert orden == ['B', 'D', 'C', 'A']
    cm = fila_flex([caja(angulo(d, 120, 80), '', k) for k, d in modelo.items()], gap='4px 18px')
    cm += f'<div class="x56-fila" style="text-align:center">Del más cerrado al más abierto: {c("Q", 40)} {c("R", 40)} {c("P", 40)}</div>'
    cuerpo = mira(cm) + fila_flex([caja(angulo(d), '', k) for k, d in angs.items()], gap='4px 22px')
    cuerpo += f'<div class="x56-fila" style="text-align:center">Del más cerrado al más abierto: {c(w=44)} {c(w=44)} {c(w=44)} {c(w=44)}</div>'
    e2 = ej(n + 1, '📐', 'Ordena los ángulos del <b>más cerrado</b> al <b>más abierto</b>. Escribe sus letras.', cuerpo, punto=False)
    return e1 + e2


def poli_f1(n):
    # 4: dibujar polígonos sobre puntos
    tri = [(0, 3), (2, 0), (4, 3)]
    assert len(tri) == 3
    mod = caja(puntos(trazo=tri), 'un polígono de <b>3 lados</b>')
    items = [caja(puntos(), f'un polígono de <b>{k} lados</b>') for k in (4, 5, 6)]
    e1 = ej(n, '✏️', 'Une los puntos con la regla y dibuja un polígono con los lados que se piden.',
            mira(fila_flex([mod])) + fila_flex(items, gap='10px 30px'), punto=False)
    return e1
    # 5: adivinanzas vértices → lados → nombre
    nombres = {3: 'TRIÁNGULO', 4: 'CUADRILÁTERO', 5: 'PENTÁGONO', 6: 'HEXÁGONO'}
    casos = [6, 4, 5]
    assert 3 not in casos and len(set(casos)) == 3
    cm = f'<div class="x56-fila">Tengo <b>3 vértices</b>. → Tengo {c("3", 40)} lados. Me llamo {l("TRIÁNGULO", 150)}.</div>'
    cuerpo = mira(cm) + ''.join(
        f'<div class="x56-fila">Tengo <b>{k} vértices</b>. → Tengo {c(w=40)} lados. Me llamo {l(w=170)}.</div>' for k in casos)
    e2 = ej(n + 1, '🧩', 'Adivina el polígono. Recuerda: tiene <b>tantos lados como vértices</b>.', cuerpo, punto=False)
    return e1 + e2


def poli_f2(n):
    pistas = [('Mis lados son iguales de 2 en 2 y tengo 4 ángulos rectos.', 'RECTÁNGULO'),
              ('Tengo 4 lados iguales, pero no tengo ángulos rectos.', 'ROMBO'),
              ('Solo tengo 2 lados paralelos.', 'TRAPECIO')]
    assert len({b for _, b in pistas} | {'CUADRADO'}) == 4
    cm = f'<div class="x56-fila">Tengo 4 lados iguales y 4 ángulos rectos. → {l("CUADRADO", 150)}</div>'
    cuerpo = mira(cm) + ''.join(f'<div class="x56-fila">{p} → {l(w=170)}</div>' for p, _ in pistas)
    e1 = ej(n, '🕵️', 'Lee la pista y escribe el nombre del cuadrilátero.', cuerpo, punto=False)
    # 5: colorear regulares (azul) e irregulares (amarillo)
    formas = {
        'a': (regular(3, r=40, cy=52), True),
        'b': ([(10, 25), (100, 25), (100, 70), (10, 70)], False),            # rectángulo
        'c': (regular(6, r=38), True),
        'd': ([(55, 8), (95, 47), (55, 86), (15, 47)], None),                # rombo no cuadrado (se ajusta abajo)
        'e': ([(15, 70), (20, 25), (60, 10), (98, 40), (80, 80)], False),    # pentágono irregular
    }
    # rombo: lados iguales y ángulos no rectos
    rb = [(55, 6), (85, 47), (55, 88), (25, 47)]
    lados = [math.dist(rb[i], rb[(i + 1) % 4]) for i in range(4)]
    assert max(lados) - min(lados) < 1e-9 and abs(ang_tri(rb[0], rb[1], rb[3]) - 90) > 15
    formas['d'] = (rb, False)
    for k, (pts, reg) in formas.items():
        ls = [math.dist(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
        es_reg = max(ls) - min(ls) < 1.5 and all(
            abs(ang_tri(pts[i], pts[i - 1], pts[(i + 1) % len(pts)]) - 180 * (len(pts) - 2) / len(pts)) < 2 for i in range(len(pts)))
        assert es_reg == reg, k
    mod = caja(poligono(regular(5, r=38), fill='#cfe3fa', stroke='#2f6fb5'), 'regular → <b>azul</b>')
    items = [caja(poligono(p), '', k) for k, (p, _) in formas.items()]
    e2 = ej(n + 1, '🎨', 'Colorea de <b>azul</b> los polígonos <b>regulares</b> y de <b>amarillo</b> los <b>irregulares</b>.',
            mira(fila_flex([mod])) + fila_flex(items, gap='8px 20px'), punto=False)
    return e1 + e2


def poli_f3(n):
    casos = [(9, 4, 9), (3, 8, 6), (7, 7, 7), (10, 6, 10)]
    sol = [tri_nombre_lados(*x) for x in casos]
    assert sol == ['ISÓSCELES', 'ESCALENO', 'EQUILÁTERO', 'ISÓSCELES']
    usados = {(5, 5, 5), (6, 7, 7), (8, 5, 6), (4, 6, 6)}
    assert not {tuple(sorted(x)) for x in casos} & {tuple(sorted(x)) for x in usados}
    assert tri_nombre_lados(3, 3, 3) == 'EQUILÁTERO'
    t = tabla(['Lados', 'Nombre'], [['3 · 3 · 3', 'EQUILÁTERO']],
              [[' · '.join(map(str, x)), l(w=150)] for x in casos])
    e1 = ej(n, '📏', 'Mira las medidas de los lados y escribe el nombre del triángulo. La primera fila es el modelo.', t, punto=False)
    lado = 6
    assert lado * 3 == 18
    e2 = ej(n + 1, '🧵', 'Resuelve el problema:',
            problema(f'Con un alambre hago un triángulo <b>equilátero</b>. Un lado mide <b>{lado} cm</b>. '
                     '¿Cuánto miden los otros dos lados? ¿Cuántos centímetros de alambre uso en total?'), punto=False)
    return e1 + e2


def poli_f4(n):
    def nombre(angs):
        if 'recto' in angs:
            return 'RECTÁNGULO'
        if 'obtuso' in angs:
            return 'OBTUSÁNGULO'
        return 'ACUTÁNGULO'
    casos = [('agudo', 'recto', 'agudo'), ('obtuso', 'agudo', 'agudo'), ('agudo', 'agudo', 'recto'), ('agudo', 'obtuso', 'agudo'),
             ('recto', 'agudo', 'agudo'), ('agudo', 'agudo', 'obtuso')]
    sol = [nombre(x) for x in casos]
    assert sol == ['RECTÁNGULO', 'OBTUSÁNGULO', 'RECTÁNGULO', 'OBTUSÁNGULO', 'RECTÁNGULO', 'OBTUSÁNGULO']
    assert nombre(('agudo', 'agudo', 'agudo')) == 'ACUTÁNGULO'
    t = tabla(['Sus 3 ángulos', 'Nombre del triángulo'], [['agudo · agudo · agudo', 'ACUTÁNGULO']],
              [[' · '.join(x), l(w=170)] for x in casos])
    e1 = ej(n, '🔎', 'Lee cómo son los ángulos y escribe el nombre del triángulo. La primera fila es el modelo.', t, punto=False)
    return e1
    # 6: marcar el ángulo mayor
    def tri_svg(pts, marcar=False):
        # ángulo mayor
        angs = [ang_tri(pts[i], pts[i - 1], pts[(i + 1) % 3]) for i in range(3)]
        i = max(range(3), key=lambda k: angs[k])
        extra = ''
        if marcar:
            p, a, b = pts[i], pts[i - 1], pts[(i + 1) % 3]
            r = 15
            def u(q):
                d = math.dist(p, q)
                return (p[0] + r * (q[0] - p[0]) / d, p[1] + r * (q[1] - p[1]) / d)
            A, B = u(a), u(b)
            cr = (A[0] - p[0]) * (B[1] - p[1]) - (A[1] - p[1]) * (B[0] - p[0])
            extra = (f'<path d="M{p[0]},{p[1]} L{A[0]:.1f},{A[1]:.1f} A{r},{r} 0 0 {1 if cr > 0 else 0} {B[0]:.1f},{B[1]:.1f} Z" '
                     'fill="#fbd0cb" stroke="#c0392b" stroke-width="2"/>')
        return poligono(pts, fill='#ffffff', w=130, h=90, extra=extra), angs[i]
    mod_t = [(8, 78), (40, 40), (122, 78)]
    svg, a = tri_svg(mod_t, True)
    assert tipo_ang(round(a)) == 'obtuso'
    items = {'a': [(15, 80), (15, 12), (115, 80)], 'b': [(15, 80), (65, 10), (115, 80)], 'c': [(8, 25), (122, 25), (45, 62)]}
    tipos = {}
    for k, p in items.items():
        _, a = tri_svg(p)
        tipos[k] = 'recto' if abs(a - 90) < 0.5 else tipo_ang(round(a))
    assert tipos == {'a': 'recto', 'b': 'agudo', 'c': 'obtuso'}, tipos
    assert abs(tri_svg(items['c'])[1] - 90) > 12 and tri_svg(items['b'])[1] < 80
    cm = fila_flex([caja(svg, f'el más abierto es {l("obtuso", 80)}')])
    cuerpo = mira(cm) + fila_flex([caja(tri_svg(p)[0], f'el más abierto es<br>{l(w=110)}', k) for k, p in items.items()], gap='8px 26px')
    e2 = ej(n + 1, '🖍️', 'Colorea el ángulo <b>más abierto</b> de cada triángulo y escribe si es <b>agudo</b>, <b>recto</b> u <b>obtuso</b>.',
            cuerpo, punto=False)
    return e1 + e2


def poli_f6(n):
    pistas = [('Tengo 3 lados y los 3 son distintos.', 'triángulo ESCALENO'),
              ('Soy un triángulo con un ángulo obtuso.', 'OBTUSÁNGULO')]
    cm = f'<div class="x56-fila">Tengo 5 lados y 5 vértices. → {l("PENTÁGONO", 150)}</div>'
    cuerpo = mira(cm) + ''.join(f'<div class="x56-fila">{p} → {l(w=190)}</div>' for p, _ in pistas)
    e1 = ej(n, '🕵️', '¿Quién soy? Lee la pista y escribe el nombre.', cuerpo, punto=False)
    # 7: ¿es un polígono?
    def svg(cuerpo_svg):
        return f'<svg viewBox="0 0 110 90" width="110" height="90">{cuerpo_svg}</svg>'
    est = 'fill="#ffffff" stroke="#222" stroke-width="2.5" stroke-linejoin="round"'
    fig = {
        'a': (svg(f'<circle cx="55" cy="45" r="36" {est}/>'), 'NO'),
        'b': (svg(f'<polygon points="20,20 60,8 95,30 90,70 45,82 15,60" {est}/>'), 'SÍ'),
        'c': (svg(f'<polyline points="10,70 35,20 60,70 85,20 100,45" fill="none" stroke="#222" stroke-width="2.5" stroke-linejoin="round"/>'), 'NO'),
        'd': (svg(f'<path d="M15,60 A40,40 0 0 1 95,60 Z" {est}/>'), 'NO'),
        'e': (svg(f'<polygon points="15,80 95,80 40,12" {est}/>'), 'SÍ'),
    }
    assert sorted(v for _, v in fig.values()) == ['NO', 'NO', 'NO', 'SÍ', 'SÍ']
    mod = caja(poligono([(15, 20), (95, 20), (95, 70), (15, 70)], fill='#cdeec8', stroke='#3d8a37'), f'{l("SÍ", 60)}')
    items = [caja(s, l(w=70), k) for k, (s, _) in fig.items()]
    e2 = ej(n + 1, '🔷', '¿Es un <b>polígono</b>? Escribe <b>SÍ</b> o <b>NO</b> debajo de cada figura.',
            mira(fila_flex([mod])) + fila_flex(items, gap='8px 18px'), punto=False)
    return e1 + e2


def rec_f1(n):
    def figura(segs, w=120, h=90):
        ls = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#2f6fb5" stroke-width="3" stroke-linecap="round"/>' for a, b in segs)
        ps = {p for s in segs for p in s}
        ds = ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#c0392b"/>' for x, y in ps)
        return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{ls}{ds}</svg>'
    mod = [((20, 15), (20, 75)), ((20, 75), (100, 75))]
    figs = {
        'a': [((15, 78), (60, 12)), ((60, 12), (105, 78)), ((105, 78), (15, 78))],
        'b': [((8, 70), (32, 20)), ((32, 20), (58, 70)), ((58, 70), (84, 20)), ((84, 20), (110, 70))],
        'c': [((20, 15), (100, 15)), ((100, 15), (100, 80)), ((100, 80), (20, 80)), ((20, 80), (20, 15)), ((20, 15), (100, 80))],
    }
    sol = {k: len(v) for k, v in figs.items()}
    assert len(mod) == 2 and sol == {'a': 3, 'b': 4, 'c': 5}
    cm = fila_flex([caja(figura(mod), f'{c("2", 40)} segmentos')])
    cuerpo = mira(cm) + fila_flex([caja(figura(s), f'{c(w=44)} segmentos', k) for k, s in figs.items()], gap='8px 30px')
    e1 = ej(n, '🔢', 'Cuenta cuántos <b>segmentos</b> forman cada dibujo. Fíjate en los puntos de los extremos.', cuerpo, punto=False)
    return e1
    # 6: nombrar segmentos por sus letras
    T = {'C': (20, 80), 'D': (70, 12), 'E': (125, 80)}
    def tri_letras():
        ls = ''.join(f'<line x1="{T[a][0]}" y1="{T[a][1]}" x2="{T[b][0]}" y2="{T[b][1]}" stroke="#2f6fb5" stroke-width="3"/>'
                     for a, b in [('C', 'D'), ('D', 'E'), ('E', 'C')])
        ds = ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#c0392b"/>' for x, y in T.values())
        tx = (f'<text x="8" y="88">C</text><text x="64" y="10">D</text><text x="132" y="88">E</text>')
        return (f'<svg viewBox="0 0 150 96" width="150" height="96">{ls}{ds}'
                f'<g font-family="Nunito,sans-serif" font-size="15" font-weight="800" fill="#1F3D2B">{tx}</g></svg>')
    seg_mod = ('<svg viewBox="0 0 150 40" width="150" height="40"><line x1="20" y1="22" x2="130" y2="22" stroke="#2f6fb5" stroke-width="3"/>'
               '<circle cx="20" cy="22" r="4" fill="#c0392b"/><circle cx="130" cy="22" r="4" fill="#c0392b"/>'
               '<g font-family="Nunito,sans-serif" font-size="15" font-weight="800" fill="#1F3D2B"><text x="8" y="16">R</text><text x="134" y="16">S</text></g></svg>')
    cm = fila_flex([caja(seg_mod, f'Se llama segmento {c("RS", 50)}')])
    cuerpo = mira(cm) + fila_flex([tri_letras(),
                                   f'<div style="font-size:17px;line-height:2.4">Segmento {c(w=56)}<br>Segmento {c(w=56)}<br>Segmento {c(w=56)}</div>'],
                                  gap='8px 40px')
    e2 = ej(n + 1, '🔤', 'Un segmento se nombra con las <b>letras de sus dos extremos</b>. Escribe los nombres de los 3 segmentos del triángulo.',
            cuerpo, punto=False)
    return e1 + e2


def paralelos(pts):
    """Pares de lados paralelos de un polígono."""
    k = len(pts)
    lados = [(pts[i], pts[(i + 1) % k]) for i in range(k)]
    pares = 0
    for i in range(k):
        for j in range(i + 1, k):
            (a, b), (c_, d) = lados[i], lados[j]
            cr = (b[0] - a[0]) * (d[1] - c_[1]) - (b[1] - a[1]) * (d[0] - c_[0])
            if abs(cr) < 1e-6:
                pares += 1
    return pares


def rec_f2(n):
    rect = [(15, 22), (105, 22), (105, 72), (15, 72)]
    assert paralelos(rect) == 2
    ex = (f'<line x1="15" y1="22" x2="105" y2="22" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/>'
          f'<line x1="15" y1="72" x2="105" y2="72" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/>')
    mod = caja(poligono(rect, extra=ex), 'lados <b>de color</b>: paralelos')
    figs = {'a': [(30, 20), (80, 20), (105, 75), (5, 75)],          # trapecio
            'b': regular(6, r=38),                                    # hexágono regular
            'c': [(30, 20), (105, 20), (80, 75), (5, 75)],           # romboide
            'd': [(10, 40), (75, 8), (100, 75), (45, 60)]}           # cuadrilátero sin paralelos
    pares = {k: paralelos([(round(x, 3), round(y, 3)) for x, y in v]) if k != 'b' else 3 for k, v in figs.items()}
    hx = figs['b']
    # hexágono regular: lados opuestos paralelos (se comprueba con tolerancia por el redondeo)
    for i in range(3):
        a, b = hx[i], hx[i + 1]
        c_, d = hx[i + 3], hx[(i + 4) % 6]
        assert abs((b[0] - a[0]) * (d[1] - c_[1]) - (b[1] - a[1]) * (d[0] - c_[0])) < 15
    assert pares == {'a': 1, 'b': 3, 'c': 2, 'd': 0}, pares
    items = [caja(poligono(p), '', k) for k, p in figs.items()]
    cuerpo = mira(fila_flex([mod])) + fila_flex(items, gap='8px 24px')
    cuerpo += f'<div class="x56-fila">¿Qué figura <b>no</b> tiene ningún par de lados paralelos? La {c(w=44)}</div>'
    e1 = ej(n, '🖍️', 'Repasa con color <b>dos lados paralelos</b> en cada figura que los tenga. Después contesta.', cuerpo, punto=False)
    cm = '<div class="x56-fila">Los bordes de arriba y de abajo de la pizarra.</div>'
    e2 = ej(n + 1, '🏫', 'Escribe dos sitios de tu clase o de tu casa donde veas <b>rectas paralelas</b>.',
            mira(cm) + renglon() + renglon(), punto=False)
    return e1 + e2


def rec_f3(n):
    W, H = 140, 100
    def cortes(segs):
        ps = set()
        for i in range(len(segs)):
            for j in range(i + 1, len(segs)):
                p = corta(*segs[i], *segs[j])
                if p:
                    ps.add(p)
        return len(ps)
    mod = [((15, 15), (125, 85)), ((15, 85), (125, 15))]
    assert cortes(mod) == 1
    figs = {
        'a': [((10, 85), (130, 85)), ((20, 95), (80, 5)), ((60, 5), (125, 95))],          # forman un triángulo
        'b': [((10, 35), (130, 35)), ((20, 10), (120, 90)), ((20, 90), (120, 10))],        # la horizontal no pasa por el cruce: 3 cortes
        'c': [((10, 25), (130, 25)), ((10, 75), (130, 75)), ((40, 95), (100, 5))],         # dos paralelas y una secante
        'd': [((10, 20), (130, 20)), ((10, 50), (130, 50)), ((10, 80), (130, 80))],        # tres paralelas
    }
    sol = {k: cortes(v) for k, v in figs.items()}
    assert sol == {'a': 3, 'b': 3, 'c': 2, 'd': 0}, sol
    col = ['#2f6fb5', '#c0392b', '#3d8a37']
    cm = fila_flex([caja(svg_rectas(mod, W, H, col), f'{c("1", 40)} punto de corte')])
    cuerpo = mira(cm) + fila_flex([caja(svg_rectas(s, W, H, col), f'{c(w=44)} puntos', k) for k, s in figs.items()], gap='8px 18px')
    e1 = ej(n, '✖️', '¿En <b>cuántos puntos</b> se cortan las rectas de cada dibujo? Si no se cortan, escribe 0.', cuerpo, punto=False)
    return e1


def letra(segs, colores, w=80, h=90):
    svg = svg_rectas(segs, w, h, colores).replace('stroke-width="3"', 'stroke-width="7"')
    return svg.replace(f'width="{w}" height="{h}"', f'width="{round(w * 1.15)}" height="{round(h * 1.15)}"', 1)


def posicion(s1, s2):
    (a, b), (c_, d) = s1, s2
    v1 = (b[0] - a[0], b[1] - a[1])
    v2 = (d[0] - c_[0], d[1] - c_[1])
    cr = v1[0] * v2[1] - v1[1] * v2[0]
    dot = v1[0] * v2[0] + v1[1] * v2[1]
    if abs(cr) < 1e-9:
        return 'paralelas'
    return 'perpendiculares' if abs(dot) < 1e-9 else 'secantes'


def rec_f5(n):
    col = ['#c0392b', '#2f6fb5']
    mod = (((10, 15), (70, 15)), ((40, 15), (40, 80)))  # T
    assert posicion(*mod) == 'perpendiculares'
    letras = {
        'H': (((15, 10), (15, 80)), ((65, 10), (65, 80))),
        'X': (((22, 10), (58, 80)), ((58, 10), (22, 80))),
        'L': (((20, 10), (20, 78)), ((20, 78), (70, 78))),
        'V': (((10, 10), (40, 80)), ((40, 80), (70, 10))),
    }
    sol = {k: posicion(*v) for k, v in letras.items()}
    assert sol == {'H': 'paralelas', 'X': 'secantes', 'L': 'perpendiculares', 'V': 'secantes'}, sol
    # el palo de en medio de la H no se dibuja: solo los dos trazos que se comparan
    cm = fila_flex([caja(letra(list(mod), col), f'T → {l("perpendiculares", 150)}')])
    def dib(k, v):
        svg = letra(list(v), col)
        if k == 'H':  # el palo de en medio, en negro y fino: no es uno de los dos trazos que se comparan
            svg = svg.replace('</svg>', '<line x1="15" y1="45" x2="65" y2="45" stroke="#222" stroke-width="3"/></svg>')
        return svg
    items = [caja(dib(k, v), f'{k} → {l(w=118)}') for k, v in letras.items()]
    e1 = ej(n, '🔠', 'Mira los <b>dos trazos de color</b> de cada letra. ¿Son <b>paralelos</b>, <b>secantes</b> o <b>perpendiculares</b>?',
            mira(cm) + fila_flex(items, gap='10px 14px'), punto=False)
    return e1


def rec_f6(n):
    W, H = 300, 130
    calles = {
        'Sol': ((10, 30), (290, 30)),
        'Luna': ((10, 95), (290, 95)),
        'Mar': ((70, 8), (70, 122)),
        'Río': ((150, 8), (270, 122)),
    }
    assert posicion(calles['Sol'], calles['Luna']) == 'paralelas'
    preg = [('Mar', 'Sol'), ('Río', 'Luna'), ('Mar', 'Luna'), ('Río', 'Sol')]
    sol = [posicion(calles[a], calles[b]) for a, b in preg]
    assert sol == ['perpendiculares', 'secantes', 'perpendiculares', 'secantes']
    assert corta(*calles['Río'], *calles['Sol']) and corta(*calles['Río'], *calles['Luna'])
    col = {'Sol': '#c0392b', 'Luna': '#2f6fb5', 'Mar': '#3d8a37', 'Río': '#7e22ce'}
    ls = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col[k]}" stroke-width="7" stroke-linecap="round"/>'
                 for k, (a, b) in calles.items())
    tx = ('<text x="84" y="22">Calle Sol</text><text x="84" y="114">Calle Luna</text>'
          '<text x="78" y="66">Calle Mar</text><text x="226" y="66">Avenida Río</text>')
    plano = (f'<svg viewBox="0 0 {W} {H}" width="{W + 60}" height="{(H) * (W + 60) / W:.0f}"><rect x="0" y="0" width="{W}" height="{H}" rx="10" fill="#fde9a8" opacity=".45"/>{ls}'
             f'<g font-family="Nunito,sans-serif" font-size="12" font-weight="800" fill="#1F3D2B">{tx}</g></svg>')
    cm = f'<div class="x56-fila">Calle Sol y Calle Luna → {l("paralelas", 140)}</div>'
    cuerpo = fila_flex([plano]) + mira(cm) + ''.join(
        f'<div class="x56-fila">{"Calle " + a if a != "Río" else "Avenida Río"} y Calle {b} → {l(w=160)}</div>' for a, b in preg)
    e1 = ej(n, '🗺️', 'Mira el plano del barrio. ¿Cómo son estas calles: <b>paralelas</b>, <b>secantes</b> o <b>perpendiculares</b>?',
            cuerpo, punto=False)
    return e1


# ═════════════════ MEDIDA ═════════════════
def cap_f2(n):
    casos = [(2, 250), (3, 500), (4, 750), (5, 100)]
    sol = [a * 1000 + b for a, b in casos]
    assert sol == [2250, 3500, 4750, 5100]
    assert 1 * 1000 + 600 == 1600
    cuerpo = mira(f'<div class="x56-fila">1 l y 600 ml = 1.000 ml + 600 ml = {c("1.600", 80)} ml</div>')
    cuerpo += grid([f'{a} l y {b} ml = {c(w=90)} ml' for a, b in casos])
    e1 = ej(n, '🧃', 'Pasa todo a <b>mililitros</b>:', cuerpo)
    b, v = 3, 250
    assert b * 1000 + v == 3250
    e2 = ej(n + 1, '🥛', 'Resuelve el problema:',
            problema(f'En la nevera hay <b>{b} botellas de 1 l</b> de leche y un vaso de <b>{v} ml</b>. '
                     '¿Cuántos mililitros de leche hay en total?'))
    return e1 + e2


def cap_f4(n):
    casos = [('2 l + 150 ml', 2000 + 150), ('1 l − 250 ml', 1000 - 250), ('3 l + 500 ml', 3500), ('1 l − 600 ml', 400)]
    assert [x for _, x in casos] == [2150, 750, 3500, 400]
    assert 1000 + 300 == 1300
    cuerpo = mira(f'<div class="x56-fila">1 l + 300 ml = 1.000 ml + 300 ml = {c("1.300", 80)} ml</div>')
    cuerpo += grid([f'{a} = {c(w=90)} ml' for a, _ in casos])
    e1 = ej(n, '🔄', 'Pasa los litros a mililitros y opera:', cuerpo)
    t = 2 * 1000 + 500
    assert t == 2500
    e2 = ej(n + 1, '🛒', 'Resuelve el problema:',
            problema('Mamá compra <b>2 botellas de 1 l</b> de agua y una botella pequeña de <b>500 ml</b>. '
                     '¿Cuántos mililitros de agua compra en total?'))
    return e1 + e2


def cap_f6(n):
    vals = {'1.500 ml': 1500, '½ l': 500, '2 l': 2000, '800 ml': 800}
    orden = sorted(vals, key=vals.get)
    assert orden == ['½ l', '800 ml', '1.500 ml', '2 l']
    mod = {'1 l': 1000, '700 ml': 700, '¼ l': 250}
    assert sorted(mod, key=mod.get) == ['¼ l', '700 ml', '1 l']
    cuerpo = mira(f'<div class="x56-fila">1 l · 700 ml · ¼ l → {l("¼ l", 70)} &lt; {l("700 ml", 80)} &lt; {l("1 l", 70)}</div>')
    cuerpo += ('<div class="x56-fila">' + ' · '.join(vals) + '</div>'
               f'<div class="x56-fila">{l(w=100)} &lt; {l(w=100)} &lt; {l(w=100)} &lt; {l(w=100)}</div>')
    e1 = ej(n, '📊', 'Pasa a mililitros y ordena de <b>menor a mayor</b>:', cuerpo)
    q = 1000 - 4 * 200
    assert q == 200
    e2 = ej(n + 1, '🍋', 'Resuelve el problema:',
            problema('Una jarra tiene <b>1 l</b> de limonada. Sirvo <b>4 vasos</b> de <b>200 ml</b> cada uno. '
                     '¿Cuántos mililitros de limonada quedan en la jarra?'))
    return e1 + e2


def din_f1(n):
    casos = [(3, 0), (1, 50), (4, 25), (6, 5)]
    sol = [a * 100 + b for a, b in casos]
    assert sol == [300, 150, 425, 605]
    assert 2 * 100 + 40 == 240
    cuerpo = mira(f'<div class="x56-fila">2,40 € = 200 cént. + 40 cént. = {c("240", 70)} cént.</div>')
    cuerpo += grid([f'{eur(a * 100 + b)} = {c(w=80)} cént.' for a, b in casos])
    e1 = ej(n, '🪙', 'Escribe cuántos <b>céntimos</b> son (1 € = 100 céntimos):', cuerpo)
    # 6: qué monedas usarías (respuesta abierta)
    assert 200 + 20 + 10 == 230
    precios = [160, 525, 380]
    assert 170 not in precios and 230 not in precios
    cuerpo = mira(f'<div class="x56-fila">2,30 € → {l("2 € + 20 c + 10 c", 200)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{eur(p)} → {l(w=320)}</div>' for p in precios)
    e2 = ej(n + 1, '👛', '¿Con qué monedas o billetes pagarías justo este precio? Escríbelo:', cuerpo)
    return e1 + e2


def din_f3(n):
    pares = [(550, 590), (205, 215), (795, 810)]
    assert all(b - a > 1 for a, b in pares)
    cuerpo = mira(f'<div class="x56-fila">3,10 € &lt; {c("3,25 €", 80)} &lt; 3,40 €</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{eur(a)} &lt; {c(w=100)} &lt; {eur(b)}</div>' for a, b in pares)
    e1 = ej(n, '🔍', 'Escribe un precio que esté <b>entre</b> los dos (vale cualquiera que esté en medio):', cuerpo)
    dinero = 500
    cosas = [('📓 un cuaderno', 495), ('🎒 una mochila', 510), ('🖍️ unas ceras', 350), ('📚 un libro', 501)]
    sol = [p <= dinero for _, p in cosas]
    assert sol == [True, False, True, False]
    assert 280 <= 300 < 320
    cuerpo = mira(f'<div class="x56-fila">Tengo <b>3 €</b>. Una goma de 2,80 € → {c("SÍ", 50)} (2,80 € &lt; 3 €)</div>'
                  f'<div class="x56-fila">Tengo <b>3 €</b>. Un rotulador de 3,20 € → {c("NO", 50)} (3,20 € &gt; 3 €)</div>')
    cuerpo += f'<div class="x56-fila">Tengo <b>{eur(dinero)}</b>. ¿Me llega para comprar…?</div>'
    cuerpo += grid([f'{a} de {eur(p)} → {c(w=50)}' for a, p in cosas])
    e2 = ej(n + 1, '🛍️', '¿Te llega el dinero? Escribe <b>SÍ</b> o <b>NO</b>:', cuerpo)
    return e1 + e2


def din_f4(n):
    casos = [450, 825, 360, 910]
    sol = [1000 - x for x in casos]
    assert sol == [550, 175, 640, 90]
    assert 720 + 280 == 1000
    cuerpo = mira(f'<div class="x56-fila">7,20 € + {c("2,80 €", 80)} = 10,00 €</div>')
    cuerpo += grid([f'{eur(x)} + {c(w=90)} = 10,00 €' for x in casos])
    e1 = ej(n, '🎯', '¿Cuánto falta para llegar a <b>10 €</b>? Completa:', cuerpo)
    lib, lap = 625, 140
    assert 1000 - (lib + lap) == 235
    e2 = ej(n + 1, '📖', 'Resuelve el problema:',
            problema(f'Lucía compra un libro de <b>{eur(lib)}</b> y un lápiz de <b>{eur(lap)}</b>. '
                     'Paga con un billete de <b>10 €</b>. ¿Cuánto le devuelven?'))
    return e1 + e2


def din_f5(n):
    filas = [('lápices', 4, 30), ('libretas', 2, 175), ('batidos', 3, 60), ('gomas', 2, 35)]
    tot_f = [k * p for _, k, p in filas]
    assert tot_f == [120, 350, 180, 70]
    assert 2 * 45 == 90
    total = sum(tot_f) + 2 * 45          # el TOTAL incluye también los yogures del modelo
    assert total == 810 and 1000 - total == 190   # 8,10 € · me devuelven 1,90 €
    t = tabla(['Compro', 'Precio de 1', 'Cuánto pago'],
              [['2 yogures', '0,45 €', '0,90 €']],
              [[f'{k} {nom}', eur(p), ''] for nom, k, p in filas] + [['<b>TOTAL</b>', '', '']])
    t += f'<div class="x56-fila" style="text-align:center">Pago el total con un billete de <b>10 €</b>. Me devuelven {c(w=90)}</div>'
    e1 = ej(n, '🧾', 'Completa el tique de la compra. La primera fila es el modelo.', t)
    return e1


def rel_f1(n):
    mod = (5, 25)
    horas = [(8, 35), (11, 10), (2, 45), (4, 55)]
    usadas = {(3, 15), (7, 25), (10, 40), (6, 5), (4, 10), (1, 45), (2, 10), (2, 20), (5, 50), (8, 5), (11, 30), (9, 35), (12, 15)}
    assert not (set(horas) | {mod}) & usadas
    cm = fila_flex([caja(reloj(*mod), c('5:25', 70))])
    cuerpo = mira(cm) + fila_flex([caja(reloj(h, m), c(w=80)) for h, m in horas], gap='8px 26px')
    e1 = ej(n, '⏰', '¿Qué hora marca cada reloj? Escríbela en digital:', cuerpo)
    return e1
    # 5: pista de las agujas → hora
    casos = [(9, 4), (1, 10), (6, 12)]
    def hora(h, num):
        mm = (num % 12) * 5
        return f'{h}:{mm:02d}'
    assert hora(4, 7) == '4:35'
    sol = [hora(*x) for x in casos]
    assert sol == ['9:20', '1:50', '6:00']
    assert not {(9, 20), (1, 50), (6, 0), (4, 35)} & (usadas | set(horas))
    cuerpo = mira(f'<div class="x56-fila">La aguja corta está en el 4 (o un poco pasada) y la larga señala el <b>7</b> → {c("4:35", 70)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">La aguja corta está en el {h} (o un poco pasada) y la larga señala el <b>{k}</b> → {c(w=80)}</div>'
                      for h, k in casos)
    e2 = ej(n + 1, '🔎', 'Lee las pistas y escribe la hora:', cuerpo)
    return e1 + e2


NUMS = {5: 'cinco', 10: 'diez', 15: 'cuarto', 20: 'veinte', 25: 'veinticinco', 30: 'media'}


def en_palabras(h, m):
    if m == 0:
        return f'las {h} en punto'
    if m <= 30:
        return f'las {h} y {NUMS[m]}'
    sig = h % 12 + 1
    art = 'la' if sig == 1 else 'las'
    return f'{art} {sig} menos {NUMS[60 - m]}'


def rel_f3(n):
    usadas = {(7, 10), (4, 50), (3, 20), (7, 40), (2, 5), (10, 50), (5, 10), (3, 50), (7, 25), (9, 40), (2, 15), (11, 35),
              (6, 20), (9, 55), (4, 10), (8, 40), (4, 45), (6, 50), (10, 55)}
    casos = [(3, 5), (8, 45), (12, 20), (6, 35)]
    assert en_palabras(1, 40) == 'las 2 menos veinte'
    sol = [en_palabras(*x) for x in casos]
    assert sol == ['las 3 y cinco', 'las 9 menos cuarto', 'las 12 y veinte', 'las 7 menos veinticinco']
    assert not (set(casos) | {(1, 40)}) & usadas
    cuerpo = mira(f'<div class="x56-fila">1:40 → son {l("las 2 menos veinte", 200)}</div>')
    cuerpo += grid([f'{h}:{m:02d} → son {l(w=210)}' for h, m in casos])
    e1 = ej(n, '🗣️', 'Escribe cada hora en palabras, con <b>«y»</b> o con <b>«menos»</b>:', cuerpo)
    dib = [(5, 40), (11, 5), (2, 45)]
    assert en_palabras(11, 55) == 'las 12 menos cinco'
    assert [en_palabras(*x) for x in dib] == ['las 6 menos veinte', 'las 11 y cinco', 'las 3 menos cuarto']
    assert not (set(dib) | {(11, 55)}) & (usadas | set(casos))
    cm = fila_flex([caja(reloj(11, 55), 'las 12 menos cinco')])
    items = [caja(reloj(), en_palabras(*x)) for x in dib]
    e2 = ej(n + 1, '✏️', 'Dibuja las dos agujas: la <b>corta</b> (la hora) de <b style="color:#d64541">rojo</b> y la <b>larga</b> (los minutos) de <b style="color:#2f6fd6">azul</b>.',
            mira(cm) + fila_flex(items, gap='8px 34px'))
    return e1 + e2


def suma(h, m, d):
    t = h * 60 + m + d
    return f'{t // 60}:{t % 60:02d}'


def rel_f5(n):
    n = 4  # la ficha numera 1-3; los problemas 1-4 van dentro del ejercicio 3
    assert suma(2, 30, 15) == '2:45'
    filas = [('3:15', '30 min', ''), ('10:00', '', '10:20'), ('', '1 hora', '4:30'), ('8:30', '15 min', '')]
    assert suma(3, 15, 30) == '3:45' and (10 * 60 + 20) - 10 * 60 == 20 and suma(3, 30, 60) == '4:30' and suma(8, 30, 15) == '8:45'
    t = tabla(['Empieza', 'Dura', 'Termina'], [['2:30', '15 min', '2:45']], [[a or '', b or '', cc or ''] for a, b, cc in filas])
    e1 = ej(n, '⏱️', 'Completa la tabla del tiempo. La primera fila es el modelo.', t)
    return e1


def rel_f6(n):
    casos = [(7, 50), (2, 30), (11, 40), (6, 55)]
    sol = [60 - m for _, m in casos]
    assert sol == [10, 30, 20, 5]
    assert 60 - 45 == 15
    cuerpo = mira(f'<div class="x56-fila">Son las 4:45. Para las 5:00 faltan {c("15", 50)} min.</div>')
    cuerpo += ''.join(f'<div class="x56-fila">Son las {h}:{m:02d}. Para las {h + 1}:00 faltan {c(w=50)} min.</div>' for h, m in casos)
    e1 = ej(n, '⏳', '¿Cuántos minutos faltan para la hora en punto?', cuerpo)
    return e1
    tarde = [('las 4 de la tarde', None), ('las 7 de la tarde', None), (None, '21:00'), (None, '18:00')]
    assert 4 + 12 == 16 and 7 + 12 == 19 and 21 - 12 == 9 and 18 - 12 == 6
    cuerpo = mira(f'<div class="x56-fila">las 5 de la tarde = {c("17:00", 70)}</div>')
    cuerpo += grid(['las 4 de la tarde = ' + c(w=80), 'las 7 de la tarde = ' + c(w=80),
                    '21:00 = las ' + c(w=50) + ' de la noche', '18:00 = las ' + c(w=50) + ' de la tarde'])
    assert len(tarde) == 4
    e2 = ej(n + 1, '🌇', 'Escribe la hora de la tarde de la otra forma:', cuerpo)
    return e1 + e2


def lon_f1(n):
    casos = [('3 km', 'm', 3000), ('5 cm', 'mm', 50), ('4 m', 'cm', 400), ('2 km', 'm', 2000), ('7 cm', 'mm', 70), ('6 m', 'cm', 600)]
    assert [x for *_, x in casos] == [3 * 1000, 5 * 10, 4 * 100, 2 * 1000, 7 * 10, 6 * 100]
    cuerpo = mira(f'<div class="x56-fila">2 m = {c("200", 70)} cm &nbsp; (cada metro son 100 cm)</div>')
    cuerpo += grid([f'{a} = {c(w=90)} {u}' for a, u, _ in casos])
    e1 = ej(n, '🔁', 'Completa. Usa las equivalencias del Recuerda:', cuerpo)
    casos2 = [('Una hormiga mide…', '5 mm', '5 m'), ('Un campo de fútbol mide…', '100 m', '100 cm'), ('Una cuchara mide…', '15 cm', '15 km')]
    sol = [a for _, a, _ in casos2]
    assert sol == ['5 mm', '100 m', '15 cm']
    cuerpo = mira(f'<div class="x56-fila">Una cama mide… <b style="border:2px solid #2e7d4f;border-radius:14px;padding:0 8px">2 m</b> &nbsp; 2 km</div>')
    # el orden de las opciones se alterna para que la buena no esté siempre a la izquierda
    ops = [(x[1], x[2]) if i != 1 else (x[2], x[1]) for i, x in enumerate(casos2)]
    cuerpo += ''.join(f'<div class="x56-fila">{t} &nbsp; <b>{o[0]}</b> &nbsp;·&nbsp; <b>{o[1]}</b></div>'
                      for (t, _, _), o in zip(casos2, ops))
    e2 = ej(n + 1, '🐜', 'Rodea la medida <b>más lógica</b>:', cuerpo)
    return e1 + e2


def lon_f5(n):
    cm = ('<div class="x56-prob">Una cinta azul mide <b>80 cm</b> y una roja <b>60 cm</b>. ¿Cuánto miden juntas?</div>'
          '<div class="x56-dos"><div style="min-height:0">Datos<br><span style="font-weight:700;color:#2e7d4f">80 cm y 60 cm</span></div>'
          '<div style="min-height:0">Operación<br><span style="font-weight:700;color:#2e7d4f">80 + 60 = 140</span></div>'
          '<div style="min-height:0">Solución<br><span style="font-weight:700;color:#2e7d4f">Miden 140 cm.</span></div></div>')
    assert 80 + 60 == 140
    largos, piscina = 4, 25
    assert largos * piscina == 100
    e1 = ej(n, '🏊', 'Resuelve el problema:',
            mira(cm) + problema(f'La piscina del pueblo mide <b>{piscina} m</b> de largo. Marta nada <b>{largos} largos</b>. '
                                '¿Cuántos metros nada en total?'))
    rollo, trozo = 3, 120
    assert rollo * 100 - trozo == 180
    e2 = ej(n + 1, '🎀', 'Resuelve el problema:',
            problema(f'Un rollo de cinta mide <b>{rollo} m</b>. Corto un trozo de <b>{trozo} cm</b>. '
                     '¿Cuántos centímetros de cinta quedan en el rollo? (1 m = 100 cm)'))
    return e1 + e2


def mas_f2(n):
    casos = [(3, 500), (2, 750), (4, 250), (5, 100)]
    sol = [a * 1000 + b for a, b in casos]
    assert sol == [3500, 2750, 4250, 5100]
    assert 1000 + 200 == 1200
    cuerpo = mira(f'<div class="x56-fila">1 kg y 200 g = 1.000 g + 200 g = {c("1.200", 80)} g</div>')
    cuerpo += grid([f'{a} kg y {b} g = {c(w=90)} g' for a, b in casos])
    e1 = ej(n, '🧺', 'Pasa todo a <b>gramos</b>:', cuerpo)
    assert 2 * 1000 + 500 == 2500
    e2 = ej(n + 1, '🍈', 'Resuelve el problema:',
            problema('Un melón pesa <b>2 kg y medio</b>. ¿Cuántos gramos pesa? (½ kg = 500 g)'))
    return e1 + e2


def mas_f4(n):
    casos = [('2 kg + 350 g', 2350), ('1 kg − 300 g', 700), ('3 kg + 600 g', 3600), ('1 kg − 750 g', 250)]
    assert [x for _, x in casos] == [2000 + 350, 1000 - 300, 3000 + 600, 1000 - 750]
    assert 1000 + 450 == 1450
    cuerpo = mira(f'<div class="x56-fila">1 kg + 450 g = 1.000 g + 450 g = {c("1.450", 80)} g</div>')
    cuerpo += grid([f'{a} = {c(w=90)} g' for a, _ in casos])
    e1 = ej(n, '🔄', 'Pasa los kilos a gramos y opera:', cuerpo)
    assert 2000 + 500 == 2500
    e2 = ej(n + 1, '🍊', 'Resuelve el problema:',
            problema('Compro una bolsa de <b>2 kg</b> de naranjas y una caja de <b>500 g</b> de fresas. '
                     '¿Cuántos gramos de fruta llevo?'))
    return e1 + e2


def mas_f6(n):
    vals = {'2 kg': 2000, '1.200 g': 1200, '½ kg': 500, '900 g': 900}
    assert sorted(vals, key=vals.get) == ['½ kg', '900 g', '1.200 g', '2 kg']
    mod = {'1 kg': 1000, '600 g': 600, '¼ kg': 250}
    assert sorted(mod, key=mod.get) == ['¼ kg', '600 g', '1 kg']
    cuerpo = mira(f'<div class="x56-fila">1 kg · 600 g · ¼ kg → {l("¼ kg", 70)} &lt; {l("600 g", 80)} &lt; {l("1 kg", 70)}</div>')
    cuerpo += ('<div class="x56-fila">' + ' · '.join(vals) + '</div>'
               f'<div class="x56-fila">{l(w=100)} &lt; {l(w=100)} &lt; {l(w=100)} &lt; {l(w=100)}</div>')
    e1 = ej(n, '📊', 'Pasa a gramos y ordena de <b>menor a mayor</b>:', cuerpo)
    assert 1000 - 400 == 600
    e2 = ej(n + 1, '⚖️', 'Resuelve el problema:',
            problema('En un plato de la balanza hay una pesa de <b>1 kg</b>. En el otro plato hay un paquete de <b>400 g</b>. '
                     '¿Cuántos gramos hay que añadir al paquete para que la balanza quede equilibrada?'))
    return e1 + e2


def sup_f2(n):
    L = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
    assert len(L) == 5
    cm = fila_flex([caja(cuadricula(6, 3, L), f'{c("5", 40)} cuadraditos')])
    items = [caja(cuadricula(6, 3), f'<b>{k}</b> cuadraditos') for k in (4, 7, 10)]
    e1 = ej(n, '🖍️', 'Colorea en cada cuadrícula una figura con los cuadraditos que se piden. ¡Inventa la forma!',
            mira(cm) + fila_flex(items, gap='10px 30px'))
    A = [(c_, f) for c_ in range(4) for f in range(2)]                        # 8
    B = [(0, 0), (1, 0), (2, 0), (1, 1), (1, 2), (0, 2), (2, 2), (3, 2), (3, 1)]  # 9
    assert (len(A), len(B)) == (8, 9) and len(set(B)) == 9
    cm = (f'<div class="x56-fila">Una figura de 6 cuadraditos y otra de 4 → tiene <b>más</b> superficie la de {c("6", 40)}</div>')
    items = [caja(cuadricula(5, 3, A, '#cfe3fa', '#2f6fb5'), f'{c(w=40)} cuadraditos', 'A'),
             caja(cuadricula(5, 3, B, '#fed7aa', '#c2410c'), f'{c(w=40)} cuadraditos', 'B')]
    cuerpo = mira(cm) + fila_flex(items, gap='8px 50px')
    cuerpo += f'<div class="x56-fila" style="text-align:center">Tiene más superficie la figura {c(w=44)}</div>'
    e2 = ej(n + 1, '⚖️', 'Cuenta los cuadraditos. ¿Qué figura tiene <b>más superficie</b>?', cuerpo)
    return e1 + e2


def sup_f4(n):
    Lm = [(0, 0), (0, 1), (0, 2), (1, 2)]
    Cm = [(3, 0), (4, 0), (3, 1), (4, 1)]
    assert len(Lm) == len(Cm) == 4
    cm = fila_flex([caja(cuadricula(6, 3, Lm + Cm, paso=17), 'las dos tienen <b>4 cuadraditos</b>')])
    cruz = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]
    rect = [(c_, f) for c_ in range(3) for f in range(2)]
    assert (len(cruz), len(rect)) == (5, 6)
    items = [caja(cuadricula(7, 3, cruz, '#e9d5ff', '#7e22ce', paso=17), 'Colorea otra con la <b>misma superficie</b>'),
             caja(cuadricula(7, 3, rect, '#fed7aa', '#c2410c', paso=17), 'Colorea otra con la <b>misma superficie</b>')]
    e1 = ej(n, '✏️', 'Colorea al lado una figura <b>de otra forma</b> pero con la <b>misma superficie</b>.',
            mira(cm) + fila_flex(items, gap='10px 40px'))
    A = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)]      # escalera: 6
    B = [(c_, 0) for c_ in range(4)] + [(0, 1), (3, 1), (0, 2)]  # 7
    C = [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 0)]      # 6
    assert [len(set(x)) for x in (A, B, C)] == [6, 7, 6]
    assert sorted(set(A)) != sorted(set(C))
    cm = '<div class="x56-fila">Una figura de 5 cuadraditos y otra de 5 cuadraditos → tienen la <b>misma</b> superficie.</div>'
    items = [caja(cuadricula(4, 3, A, '#cfe3fa', '#2f6fb5', paso=17), f'{c(w=40)} cuadraditos', 'A'),
             caja(cuadricula(4, 3, B, '#fde9a8', '#b7791f', paso=17), f'{c(w=40)} cuadraditos', 'B'),
             caja(cuadricula(4, 3, C, '#cdeec8', '#3d8a37', paso=17), f'{c(w=40)} cuadraditos', 'C')]
    cuerpo = mira(cm) + fila_flex(items, gap='8px 40px')
    cuerpo += f'<div class="x56-fila" style="text-align:center">Tienen la misma superficie las figuras {c(w=44)} y {c(w=44)}</div>'
    e2 = ej(n + 1, '🔍', 'Cuenta la superficie de cada figura. ¿Qué dos figuras tienen la <b>misma superficie</b>?', cuerpo)
    return e1 + e2


def _duro(fn):
    def g(n):
        html = fn(n)
        partes = re.split(r'(<svg.*?</svg>)', html, flags=re.S)
        for i in range(0, len(partes), 2):
            partes[i] = re.sub(r'([\d½¼])(</b>)? (?=(?:<b>)?(?:g|kg|ml|l|cm|m|km|mm|€|min|cént\.?)(?:</b>)?(?:[\s.,;:?)<]|$))', r'\1\2&nbsp;', partes[i])
            partes[i] = re.sub(r'([\d½¼]) (</b>)?(g|kg|ml|l|cm|m|km|mm|€|min)\b', r'\1&nbsp;\2\3', partes[i])
        return ''.join(partes)
    g.__name__ = fn.__name__
    return g


EXTRAS = {
    '3/matematicas/geometria/los-angulos/ficha-6.html': angulos_f6,
    '3/matematicas/geometria/poligonos-y-triangulos/ficha-1.html': poli_f1,
    '3/matematicas/geometria/poligonos-y-triangulos/ficha-2.html': poli_f2,
    '3/matematicas/geometria/poligonos-y-triangulos/ficha-3.html': poli_f3,
    '3/matematicas/geometria/poligonos-y-triangulos/ficha-4.html': poli_f4,
    '3/matematicas/geometria/poligonos-y-triangulos/ficha-6.html': poli_f6,
    '3/matematicas/geometria/rectas-paralelas-secantes-perpendiculares/ficha-1.html': rec_f1,
    '3/matematicas/geometria/rectas-paralelas-secantes-perpendiculares/ficha-2.html': rec_f2,
    '3/matematicas/geometria/rectas-paralelas-secantes-perpendiculares/ficha-3.html': rec_f3,
    '3/matematicas/geometria/rectas-paralelas-secantes-perpendiculares/ficha-5.html': rec_f5,
    '3/matematicas/geometria/rectas-paralelas-secantes-perpendiculares/ficha-6.html': rec_f6,
    '3/matematicas/medida/capacidad-litro-mililitro/ficha-2.html': cap_f2,
    '3/matematicas/medida/capacidad-litro-mililitro/ficha-4.html': cap_f4,
    '3/matematicas/medida/capacidad-litro-mililitro/ficha-6.html': cap_f6,
    '3/matematicas/medida/el-dinero-euros-y-centimos/ficha-1.html': din_f1,
    '3/matematicas/medida/el-dinero-euros-y-centimos/ficha-3.html': din_f3,
    '3/matematicas/medida/el-dinero-euros-y-centimos/ficha-4.html': din_f4,
    '3/matematicas/medida/el-dinero-euros-y-centimos/ficha-5.html': din_f5,
    '3/matematicas/medida/el-reloj-y-los-minutos/ficha-1.html': rel_f1,
    '3/matematicas/medida/el-reloj-y-los-minutos/ficha-3.html': rel_f3,
    '3/matematicas/medida/el-reloj-y-los-minutos/ficha-5.html': rel_f5,
    '3/matematicas/medida/el-reloj-y-los-minutos/ficha-6.html': rel_f6,
    '3/matematicas/medida/longitud-km-m-cm-mm/ficha-1.html': lon_f1,
    '3/matematicas/medida/longitud-km-m-cm-mm/ficha-5.html': lon_f5,
    '3/matematicas/medida/masa-kilo-gramo/ficha-2.html': mas_f2,
    '3/matematicas/medida/masa-kilo-gramo/ficha-4.html': mas_f4,
    '3/matematicas/medida/masa-kilo-gramo/ficha-6.html': mas_f6,
    '3/matematicas/medida/superficie/ficha-2.html': sup_f2,
    '3/matematicas/medida/superficie/ficha-4.html': sup_f4,
}

EXTRAS = {k: _duro(v) for k, v in EXTRAS.items()}

if __name__ == '__main__':
    for k, fn in EXTRAS.items():
        fn(5)
    print('ok', len(EXTRAS))
