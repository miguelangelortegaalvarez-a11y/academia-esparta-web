"""Ejercicios nuevos para la última página: 4º Mates · geometría, medida y números (lote G).

Mismo estilo que extras56.py: todo lo que se imprime se calcula aquí y se comprueba con assert.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, ejercicio, mira, problema, mil  # noqa: E402

COL = [('#fbd0cb', '#c0392b'), ('#cdeec8', '#3d8a37'), ('#cfe3fa', '#2f6fb5'),
       ('#fde9a8', '#b7791f'), ('#e9d5ff', '#7e22ce'), ('#fed7aa', '#c2410c')]
LINEA = '#b9d3c1'


def tabla(cab, modelos, filas):
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>'
    o = ''.join('<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in modelos)
    r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas)
    return f'<table class="x56-tab">{h}{o}{r}</table>'


def grid(filas, cols=2):
    est = '' if cols == 2 else f' style="grid-template-columns:repeat({cols},1fr)"'
    return f'<div class="x56-grid"{est}>' + ''.join(f'<div class="x56-fila">{x}</div>' for x in filas) + '</div>'


def svg(w, h, inner, extra=''):
    return (f'<svg viewBox="0 0 {w} {h}" style="width:{w}px;height:{h}px;vertical-align:middle{extra}">'
            f'{inner}</svg>')


def pol(pts, k=0, sw=2.2):
    f, s = COL[k % len(COL)]
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round"/>'


def regular(nl, r, cx, cy, rot=-90):
    return [(cx + r * math.cos(math.radians(rot + 360 * i / nl)), cy + r * math.sin(math.radians(rot + 360 * i / nl)))
            for i in range(nl)]


def figs(items, w=150):
    """Fila de figuras con su rótulo y su respuesta debajo."""
    cel = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:{w}px">'
                  f'{d}<div style="font-size:17px">{t}</div></div>' for d, t in items)
    return f'<div style="display:flex;justify-content:space-around;align-items:flex-end;margin:6px 0 4px">{cel}</div>'


def eur(cent):
    assert cent >= 0 and cent == int(cent)
    cent = int(cent)
    return f'{cent // 100} €' if cent % 100 == 0 else f'{cent // 100},{cent % 100:02d} €'


def cuad(cols, rows, celdas, eje=None, t=20, extra=''):
    """Cuadrícula; celdas = {(col, fila): k_color}; eje = columna (borde) del eje vertical."""
    w, h = cols * t, rows * t
    s = ''
    for (x, y), k in celdas.items():
        assert 0 <= x < cols and 0 <= y < rows
        f, st = COL[k]
        s += f'<rect x="{x * t}" y="{y * t}" width="{t}" height="{t}" fill="{f}" stroke="{st}" stroke-width="1.5"/>'
    for i in range(cols + 1):
        s += f'<line x1="{i * t}" y1="0" x2="{i * t}" y2="{h}" stroke="{LINEA}" stroke-width="1"/>'
    for j in range(rows + 1):
        s += f'<line x1="0" y1="{j * t}" x2="{w}" y2="{j * t}" stroke="{LINEA}" stroke-width="1"/>'
    # repinta los bordes de las celdas encima de la rejilla
    for (x, y), k in celdas.items():
        s += f'<rect x="{x * t}" y="{y * t}" width="{t}" height="{t}" fill="none" stroke="{COL[k][1]}" stroke-width="1.5"/>'
    if eje is not None:
        s += (f'<line x1="{eje * t}" y1="-4" x2="{eje * t}" y2="{h + 4}" stroke="#1F3D2B" stroke-width="2.4" '
              f'stroke-dasharray="6,4"/>')
    s += extra
    return f'<svg viewBox="-2 -6 {w + 4} {h + 12}" style="width:{w + 4}px;height:{h + 12}px">{s}</svg>'


def espejo(celdas, eje):
    return {(2 * eje - 1 - x, y): k for (x, y), k in celdas.items()}


def V(t, x, y, anchor='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="15" font-weight="700" text-anchor="{anchor}" '
            f'fill="#1F3D2B" font-family="Nunito,sans-serif">{t}</text>')


# ═════════════════ Polígonos y triángulos ═════════════════
NOMBRE = {3: 'triángulo', 4: 'cuadrilátero', 5: 'pentágono', 6: 'hexágono', 7: 'heptágono', 8: 'octógono',
          9: 'eneágono', 10: 'decágono'}


def pyt_f1(n):
    filas = [4, 7, 10, 9]
    assert 5 not in filas
    e1 = ejercicio(n, '🔷', 'Completa la tabla. Un polígono tiene tantos lados como vértices y como ángulos. '
                   'La primera fila es el modelo:',
                   tabla(['Polígono', 'Lados', 'Vértices', 'Ángulos'], [('pentágono', 5, 5, 5)],
                         [(NOMBRE[k], '', '', '') for k in filas]))
    # hexágono ABCDEF: lado o diagonal
    P = regular(6, 62, 90, 80, rot=-120)
    let = 'ABCDEF'
    dib = pol(P, 2)
    for i, (x, y) in enumerate(P):
        dx, dy = (x - 90) * 0.28, (y - 80) * 0.28
        dib += V(let[i], x + dx, y + dy + 5)
    dib = svg(180, 165, dib)

    def tipo(a, b):
        i, j = let.index(a), let.index(b)
        return 'lado' if (i - j) % 6 in (1, 5) else 'diagonal'
    mod = ('A', 'B')
    casos = [('C', 'D'), ('B', 'E'), ('A', 'C'), ('F', 'A'), ('D', 'F'), ('C', 'F')]
    assert tipo(*mod) == 'lado'
    sol = [tipo(*x) for x in casos]
    assert sol == ['lado', 'diagonal', 'diagonal', 'lado', 'diagonal', 'diagonal']
    lista = grid([f'<b>{a}{b}</b> → {l(w=120)}' for a, b in casos])
    cuerpo = mira(f'<div class="x56-fila"><b>AB</b> une dos vértices seguidos → {l("lado", 120)}</div>')
    cuerpo += (f'<div style="display:flex;align-items:center;gap:24px"><div>{dib}</div>'
               f'<div style="flex:1">{lista}</div></div>')
    e2 = ejercicio(n + 1, '✏️', 'Mira el hexágono y escribe si cada segmento es un <b>lado</b> o una <b>diagonal</b>:',
                   cuerpo)
    return e1 + e2


def pyt_f2(n):
    def dv(k):
        return k - 3
    assert dv(5) == 2
    filas = [6, 7, 8, 10]
    assert [dv(k) for k in filas] == [3, 4, 5, 7]
    e1 = ejercicio(n, '📐', 'Desde un vértice salen diagonales a todos los vértices menos a él mismo y a sus 2 vecinos. '
                   'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Polígono', 'Nº de vértices', 'Diagonales desde UN vértice'],
                         [('pentágono', 5, '5 − 3 = 2')],
                         [(NOMBRE[k], '', '') for k in filas]))
    casos = [('Un triángulo con sus 3 lados de 6 cm y sus 3 ángulos de 60°', 'R'),
             ('Un rectángulo con lados de 8 cm y 4 cm', 'I'),
             ('Un hexágono con sus 6 lados de 3 cm y sus 6 ángulos de 120°', 'R'),
             ('Un rombo con sus 4 lados de 5 cm y ángulos de 120° y 60°', 'I')]
    cuerpo = mira(f'<div class="x56-fila">Un pentágono con sus 5 lados de 4 cm y sus 5 ángulos de 108° → '
                  f'{c("R", 40)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{t} → {c(w=40)}</div>' for t, _ in casos)
    e2 = ejercicio(n + 1, '🔍', 'Escribe <b>R</b> si el polígono es regular o <b>I</b> si es irregular:', cuerpo)
    return e1 + e2


def pyt_f3(n):
    datos = {'cuadrado': (2, 'paralelogramo'), 'romboide': (2, 'paralelogramo'), 'trapecio': (1, 'trapecio'),
             'trapezoide': (0, 'trapezoide'), 'rombo': (2, 'paralelogramo'), 'rectángulo': (2, 'paralelogramo')}
    filas = ['romboide', 'trapezoide', 'rombo', 'trapecio']
    e1 = ejercicio(n, '🧱', 'Completa la tabla de los cuadriláteros. La primera fila es el modelo:',
                   tabla(['Cuadrilátero', 'Pares de lados paralelos', 'Grupo'],
                         [('rectángulo', *datos['rectángulo'])],
                         [(k, '', '') for k in filas]))
    adiv = [('Soy un paralelogramo. Mis lados son iguales dos a dos y no tengo ningún ángulo recto.', 'romboide'),
            ('Ninguno de mis lados es paralelo a otro.', 'trapezoide'),
            ('Soy un rombo, pero mis 4 ángulos son rectos.', 'cuadrado')]
    for _, s in adiv:
        assert s in datos
    cuerpo = mira('<div class="x56-fila">Tengo 4 lados y solo un par de lados paralelos. → '
                  f'{l("trapecio", 150)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{t} → {l(w=150)}</div>' for t, _ in adiv)
    e2 = ejercicio(n + 1, '🕵️', '¿Quién soy? Escribe el nombre del cuadrilátero:', cuerpo)
    return e1 + e2


def clas_lados(a, b, c_):
    assert a + b > c_ and a + c_ > b and b + c_ > a  # el triángulo existe
    k = len({a, b, c_})
    return {1: 'equilátero', 2: 'isósceles', 3: 'escaleno'}[k]


def pyt_f4(n):
    mod = (3, 4, 5)
    assert clas_lados(*mod) == 'escaleno'
    casos = [(10, 10, 10), (4, 6, 4), (6, 7, 9), (8, 11, 11)]
    sol = [clas_lados(*x) for x in casos]
    assert sol == ['equilátero', 'isósceles', 'escaleno', 'isósceles']
    viejos = [(5, 5, 5), (7, 4, 7), (3, 6, 8), (9, 9, 5)]
    assert not set(casos + [mod]) & set(viejos)
    e1 = ejercicio(n, '📏', 'Estos son los lados de varios triángulos. Escribe cómo es cada uno. La primera fila es el modelo:',
                   tabla(['Lados', '<span style="display:inline-block;min-width:150px">Cómo es</span>'], [('3 cm · 4 cm · 5 cm', 'escaleno')],
                         [(f'{a} cm · {b} cm · {c_} cm', '') for a, b, c_ in casos]))
    per = [24, 30]
    assert [p // 3 for p in per] == [8, 10] and all(p % 3 == 0 for p in per)
    cuerpo = mira(f'<div class="x56-fila">Perímetro 18 cm → cada lado mide 18 : 3 = {c("6", 50)} cm</div>')
    # envoltorio: esta ficha fuerza 15 px en los hijos directos de .ej-block
    cuerpo += '<div>' + ''.join(f'<div class="x56-fila">Perímetro {p} cm → cada lado mide {c(w=60)} cm</div>' for p in per) + '</div>'
    e2 = ejercicio(n + 1, '🔺', 'Un triángulo <b>equilátero</b> tiene los 3 lados iguales. '
                   'Sabiendo lo que miden sus 3 lados juntos (el perímetro), calcula cada lado:', cuerpo)
    return e1 + e2


def clas_ang(a, b, c_):
    assert a + b + c_ == 180
    m = max(a, b, c_)
    return 'rectángulo' if m == 90 else ('obtusángulo' if m > 90 else 'acutángulo')


def pyt_f5(n):
    mod = (20, 70, 90)
    assert clas_ang(*mod) == 'rectángulo'
    # 90·50·40 (propuesta del auditor) ya está en el ej. 2 a) de la ficha → 90·15·75
    casos = [(100, 50, 30), (80, 50, 50), (90, 15, 75), (40, 20, 120), (75, 75, 30), (90, 25, 65)]
    sol = [clas_ang(*x) for x in casos]
    assert sol == ['obtusángulo', 'acutángulo', 'rectángulo', 'obtusángulo', 'acutángulo', 'rectángulo']
    viejos = {(90, 60, 30), (70, 60, 50), (110, 40, 30), (45, 45, 90), (90, 40, 50), (55, 65, 60), (25, 130, 25),
              (60, 90, 30), (90, 45, 45), (60, 60, 60), (110, 35, 35), (90, 55, 35), (65, 60, 55), (120, 35, 25)}
    S = lambda xs: {tuple(sorted(x)) for x in xs}  # noqa: E731
    assert not S(casos + [mod]) & S(viejos)
    assert len(S(casos + [mod])) == 7
    cuerpo = mira(f'<div class="x56-fila">20° · 70° · 90° → {l("rectángulo", 140)}</div>')
    cuerpo += grid([f'{a}° · {b}° · {c_}° → {l(w=140)}' for a, b, c_ in casos])
    e1 = ejercicio(n, '📐', 'Estos son los ángulos de varios triángulos. Escribe cómo es cada uno según sus ángulos:',
                   cuerpo)
    # tercer ángulo: 180 − los dos que se dan; ningún triángulo repetido de la ficha ni del ejercicio anterior
    m2 = (40, 100)
    items = [(60, 85), (15, 25), (90, 28), (70, 70)]
    tri = [(a, b, 180 - a - b) for a, b in [m2] + items]
    assert [t[2] for t in tri] == [40, 35, 140, 62, 40]
    assert [clas_ang(*t) for t in tri] == ['obtusángulo', 'acutángulo', 'obtusángulo', 'rectángulo', 'acutángulo']
    assert not S(tri) & (S(viejos) | S(casos + [mod])) and len(S(tri)) == 5
    t2 = tabla(['Ángulos que conoces', 'Tercer ángulo', 'Cómo es el triángulo'],
               [['40° y 100°', '180° − 140° = 40°', 'obtusángulo']],
               [[f'{a}° y {b}°', '', ''] for a, b in items])
    e2 = ejercicio(n + 1, '✏️', 'Los tres ángulos de un triángulo suman <b>180°</b>. Calcula el tercer ángulo y di cómo es el triángulo:', t2)
    return e1 + e2


def pyt_f6(n):
    mod = (4, 4, 4)
    assert clas_lados(*mod) == 'equilátero'
    casos = [(6, 6, 3), (5, 7, 9), (8, 8, 8), (10, 4, 10)]
    assert [clas_lados(*x) for x in casos] == ['isósceles', 'escaleno', 'equilátero', 'isósceles']
    e1 = ejercicio(n, '🔺', 'Escribe cómo es cada triángulo según sus <b>lados</b>. La primera fila es el modelo:',
                   tabla(['Lados', '<span style="display:inline-block;min-width:150px">Cómo es</span>'], [('4 cm · 4 cm · 4 cm', 'equilátero')],
                         [(f'{a} cm · {b} cm · {c_} cm', '') for a, b, c_ in casos]))
    filas = [6, 8, 10]
    assert [k - 3 for k in filas] == [3, 5, 7]
    e2 = ejercicio(n + 1, '📐', 'Desde un vértice salen diagonales a todos los vértices menos a él mismo y a sus 2 '
                   'vecinos. Completa la tabla. La primera fila es el modelo:',
                   tabla(['Polígono', 'Nº de lados', 'Diagonales desde UN vértice'],
                         [('pentágono', 5, 2)],
                         [(NOMBRE[k], '', '') for k in filas]))
    return e1 + e2


# ═════════════════ Rectas y ángulos ═════════════════
def ra_f1(n):
    objs = [('Las dos rayas del signo =', 'paralelas'),
            ('Las dos rayas del signo +', 'perpendiculares'),
            ('Las dos rayas de la letra V', 'secantes'),
            ('Los raíles de una vía de tren', 'paralelas')]
    cuerpo = mira(f'<div class="x56-fila">Los dos bordes largos de una regla → {l("paralelas", 170)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{t} → {l(w=170)}</div>' for t, _ in objs)
    e1 = ejercicio(n, '🔎', 'Escribe si las líneas son <b>paralelas</b>, <b>secantes</b> (se cortan sin formar ángulo '
                   'recto) o <b>perpendiculares</b>:', cuerpo)
    # trapecio rectángulo ABCD
    A, B, Cc, D = (20, 120), (220, 120), (150, 30), (20, 30)
    # AB ∥ DC (horizontales), AD ⟂ AB (vertical), BC oblicua
    assert A[1] == B[1] and Cc[1] == D[1] and A[0] == D[0] and B[0] != Cc[0]
    dib = pol([A, B, Cc, D], 1)
    dib += V('A', A[0] - 12, A[1] + 6) + V('B', B[0] + 12, B[1] + 6) + V('C', Cc[0] + 10, Cc[1] - 4) + V('D', D[0] - 12, D[1] - 2)
    dib += f'<polyline points="{A[0]},{A[1] - 14} {A[0] + 14},{A[1] - 14} {A[0] + 14},{A[1]}" fill="none" stroke="#3d8a37" stroke-width="1.6"/>'
    dib += f'<polyline points="{D[0]},{D[1] + 14} {D[0] + 14},{D[1] + 14} {D[0] + 14},{D[1]}" fill="none" stroke="#3d8a37" stroke-width="1.6"/>'
    dib = svg(245, 140, dib)
    casos = [('AB', 'DC', 'paralelas'), ('AD', 'DC', 'perpendiculares'), ('BC', 'AB', 'secantes')]
    lista = mira(f'<div class="x56-fila">Lado <b>AD</b> y lado <b>AB</b> → {l("perpendiculares", 160)}</div>')
    lista += ''.join(f'<div class="x56-fila">Lado <b>{a}</b> y lado <b>{b}</b> → {l(w=160)}</div>' for a, b, _ in casos)
    e2 = ejercicio(n + 1, '✏️', 'Mira la figura. Escribe si cada pareja de lados son <b>paralelos</b>, <b>secantes</b> o '
                   '<b>perpendiculares</b>:',
                   f'<div style="display:flex;align-items:center;gap:26px"><div>{dib}</div><div style="flex:1">{lista}</div></div>')
    return e1 + e2


def reloj(h, r=33):
    cx = cy = r + 4
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fde9a8" stroke="#b7791f" stroke-width="2.2"/>'
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x1, y1 = cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a)
        x2, y2 = cx + (r - 1) * math.cos(a), cy + (r - 1) * math.sin(a)
        s += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#b7791f" stroke-width="{2.4 if i % 3 == 0 else 1.4}"/>'
    s += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 8}" stroke="#2f6fb5" stroke-width="3" stroke-linecap="round"/>'
    a = math.radians(h * 30 - 90)
    s += (f'<line x1="{cx}" y1="{cy}" x2="{cx + (r - 18) * math.cos(a):.1f}" y2="{cy + (r - 18) * math.sin(a):.1f}" '
          f'stroke="#c0392b" stroke-width="4" stroke-linecap="round"/>')
    s += f'<circle cx="{cx}" cy="{cy}" r="3" fill="#1F3D2B"/>'
    return svg(2 * r + 8, 2 * r + 8, s)


def tipo_reloj(h):
    g = min(h * 30 % 360, 360 - h * 30 % 360)
    return 'agudo' if 0 < g < 90 else 'recto' if g == 90 else 'obtuso' if g < 180 else 'llano'


def ra_f4(n):
    assert tipo_reloj(11) == 'agudo'
    horas = [9, 2, 4, 8]
    assert [tipo_reloj(h) for h in horas] == ['recto', 'agudo', 'obtuso', 'obtuso']
    assert not set(horas + [11]) & {3, 1, 6, 5}
    modelo = (f'<div style="display:flex;align-items:center;gap:16px">{reloj(11, 34)}'
              f'<div class="x56-fila">Las 11:00 → {l("agudo", 110)}</div></div>')
    cuerpo = mira(modelo) + figs([(reloj(h), f'Las {h}:00<br>{l(w=110)}') for h in horas], w=150)
    e1 = ejercicio(n, '🕘', 'Mira las agujas y escribe si forman un ángulo <b>recto</b>, <b>agudo</b>, <b>obtuso</b> '
                   'o <b>llano</b>:', cuerpo)
    # ángulos rectos de cada figura
    tri = [(10, 80), (90, 80), (10, 15)]          # rectángulo en (10,80)
    casa = [(15, 85), (85, 85), (85, 42), (50, 10), (15, 42)]
    trap = [(10, 80), (95, 80), (60, 20), (10, 20)]
    rombo = [(50, 8), (78, 50), (50, 92), (22, 50)]   # más estrecho: que no parezca un cuadrado
    hexa = regular(6, 42, 50, 50, rot=0)

    def rectos(p):
        k = 0
        for i in range(len(p)):
            a, b, c_ = p[i - 1], p[i], p[(i + 1) % len(p)]
            u = (a[0] - b[0], a[1] - b[1])
            v = (c_[0] - b[0], c_[1] - b[1])
            if abs(u[0] * v[0] + u[1] * v[1]) < 1e-6:
                k += 1
        return k
    assert rectos(tri) == 1
    figuras = [(casa, 1), (trap, 2), (rombo, 4), (hexa, 5)]
    sol = [rectos(p) for p, _ in figuras]
    assert sol == [2, 2, 0, 0]
    mod = (f'<div style="display:flex;align-items:center;gap:16px">{svg(100, 90, pol(tri, 0))}'
           f'<div class="x56-fila">Ángulos rectos: {c("1", 44)}</div></div>')
    cuerpo = mira(mod) + figs([(svg(100, 100, pol(p, k)), f'Rectos: {c(w=44)}') for p, k in figuras], w=150)
    e2 = ejercicio(n + 1, '🔷', '¿Cuántos ángulos rectos tiene cada figura? Escribe el número. <b>Compruébalo con la escuadra</b>:', cuerpo)
    return e1 + e2


# ═════════════════ Simetría, traslación y giros ═════════════════
def letra(nombre):
    """Letras dibujadas con trazos exactos (para que su simetría sea exacta)."""
    st = 'fill="none" stroke="#2f6fb5" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"'
    d = {
        'V': 'M12,10 L35,70 L58,10',
        'M': 'M10,70 L10,10 L35,45 L60,10 L60,70',
        'X': 'M12,10 L58,70 M58,10 L12,70',
        'L': 'M15,10 L15,70 L58,70',
        'N': 'M12,70 L12,10 L58,70 L58,10',
        'U': 'M12,10 L12,48 A23,22 0 0 0 58,48 L58,10',
        'D': 'M14,10 L14,70 L34,70 A24,30 0 0 0 34,10 Z',
    }[nombre]
    return svg(70, 80, f'<path d="{d}" {st}/>')


def sim_f1(n):
    ejes = {'V': 1, 'M': 1, 'X': 2, 'L': 0, 'N': 0, 'U': 1, 'D': 1}
    items = ['M', 'X', 'L', 'D', 'N', 'U']
    assert not set(items + ['V']) & set('AFETRCH')
    mod = f'<div style="display:flex;align-items:center;gap:16px">{letra("V")}<div class="x56-fila">Ejes: {c(ejes["V"], 44)}</div></div>'
    cuerpo = mira(mod) + figs([(letra(x), f'Ejes: {c(w=44)}') for x in items], w=105)
    e1 = ejercicio(n, '🔤', '¿Cuántos ejes de simetría tiene cada letra? Escribe el número (si no tiene, escribe 0):',
                   cuerpo)
    casa = [(15, 88), (85, 88), (85, 45), (50, 12), (15, 45)]
    hexa = regular(6, 42, 50, 52, rot=0)
    trap = [(8, 80), (92, 80), (70, 25), (30, 25)]
    romboide = [(8, 80), (68, 80), (92, 25), (32, 25)]
    estrella = []
    for i in range(10):
        r = 44 if i % 2 == 0 else 18
        a = math.radians(-90 + 36 * i)
        estrella.append((50 + r * math.cos(a), 54 + r * math.sin(a)))
    figuras = [(hexa, 6, 2), (trap, 1, 1), (romboide, 0, 3), (estrella, 5, 4)]
    mod = (f'<div style="display:flex;align-items:center;gap:16px">{svg(100, 100, pol(casa, 0))}'
           f'<div class="x56-fila">Ejes: {c("1", 44)}</div></div>')
    cuerpo = mira(mod) + figs([(svg(100, 100, pol(p, k), ';width:84px;height:84px'), f'Ejes: {c(w=44)}') for p, _, k in figuras], w=150)
    e2 = ejercicio(n + 1, '🪞', '¿Cuántos ejes de simetría tiene cada figura? Escríbelo:', cuerpo)
    return e1 + e2


def sim_f2(n):
    eje = 5
    mod = {(3, 1): 0, (4, 1): 0, (4, 2): 0, (2, 3): 0, (3, 3): 0, (4, 3): 0}
    modelo = cuad(10, 5, {**mod, **{k: 2 for k in espejo(mod, eje)}}, eje)
    f1 = {(4, 0): 1, (4, 1): 1, (3, 1): 1, (2, 2): 1, (3, 2): 1, (4, 2): 1, (4, 3): 1, (4, 4): 1}
    f2 = {(1, 1): 5, (2, 1): 5, (3, 1): 5, (1, 2): 5, (1, 3): 5, (2, 3): 5}
    for f in (mod, f1, f2):
        assert all(x < eje for x, _ in f) and not set(espejo(f, eje)) & set(f)
    cuerpo = mira(f'<div style="display:flex;justify-content:center">{modelo}</div>')
    cuerpo += (f'<div style="display:flex;justify-content:space-around;margin-top:6px">'
               f'<div style="text-align:center">{cuad(10, 5, f1, eje)}<div>Figura 5</div></div>'
               f'<div style="text-align:center">{cuad(10, 5, f2, eje)}<div>Figura 6</div></div></div>')
    e1 = ejercicio(n, '🪞', 'Dibuja el simétrico de cada figura al otro lado del eje (la línea discontinua):', cuerpo)
    # ¿está bien? SÍ / NO
    a = {(2, 1): 1, (3, 1): 1, (3, 2): 1}
    bien = {**a, **{k: 2 for k in espejo(a, eje)}}
    b = {(1, 1): 1, (1, 2): 1, (2, 2): 1, (3, 2): 1}
    mal_b = {**b, **{(x + 5, y): 2 for (x, y) in b}}       # trasladada, no reflejada
    cc = {(3, 0): 1, (3, 1): 1, (2, 1): 1, (3, 2): 1}
    bien_c = {**cc, **{k: 2 for k in espejo(cc, eje)}}
    assert {(x + 5, y) for x, y in b} != set(espejo(b, eje))
    sino = '<div class="x56-fila" style="text-align:center">SÍ &nbsp;·&nbsp; NO</div>'
    cuerpo = (f'<div style="display:flex;justify-content:space-around">'
              + ''.join(f'<div style="text-align:center">{cuad(10, 4, g, eje, t=17)}{sino}</div>'
                        for g in (bien, mal_b, bien_c)) + '</div>')
    e2 = ejercicio(n + 1, '🔍', '¿Está bien dibujado el simétrico (la parte azul)? Rodea <b>SÍ</b> o <b>NO</b>:', cuerpo)
    return e1 + e2


def flecha(x1, y1, x2, y2, t):
    return (f'<line x1="{x1 * t}" y1="{y1 * t}" x2="{x2 * t}" y2="{y2 * t}" stroke="#c2410c" stroke-width="2.4"/>'
            f'<circle cx="{x2 * t}" cy="{y2 * t}" r="3.5" fill="#c2410c"/>')


def sim_f4(n):
    t = 20
    fig = {(1, 0): 0, (0, 1): 0, (1, 1): 0, (2, 1): 0}
    mov = {(x + 5, y + 2): 2 for x, y in fig}
    modelo = cuad(10, 4, {**fig, **mov}, extra=flecha(1.5, 0.5, 6.5, 2.5, t))
    f1 = {(0, 0): 1, (0, 1): 1, (1, 1): 1, (0, 2): 1}
    f2 = {(5, 0): 4, (6, 0): 4, (7, 0): 4, (6, 1): 4}
    assert all(x + 4 < 10 and y + 3 < 6 for x, y in f1) and all(x - 3 >= 0 and y + 3 < 6 for x, y in f2)
    cuerpo = mira('<div style="display:flex;align-items:center;gap:20px">' + modelo +
                  '<div class="x56-fila">5 casillas a la derecha<br>y 2 hacia abajo</div></div>')
    cuerpo += (f'<div style="display:flex;justify-content:space-around;margin-top:6px">'
               f'<div style="text-align:center">{cuad(10, 6, f1)}<div class="x56-fila">4 casillas a la derecha<br>y 3 hacia abajo</div></div>'
               f'<div style="text-align:center">{cuad(10, 6, f2)}<div class="x56-fila">3 casillas a la izquierda<br>y 3 hacia abajo</div></div></div>')
    e1 = ejercicio(n, '➡️', 'Dibuja cada figura trasladada como dice debajo:', cuerpo)
    # ¿es una traslación?
    g = {(0, 0): 1, (0, 1): 1, (0, 2): 1, (1, 2): 1}
    tras = {(x + 5, y + 1): 2 for x, y in g}
    gir = {(5, 1): 2, (6, 1): 2, (7, 1): 2, (5, 2): 2}           # girada
    gr = {(5, 0): 2, (5, 1): 2, (5, 2): 2, (5, 3): 2, (6, 3): 2, (7, 3): 2, (6, 2): 2}  # más grande / otra forma
    def norm(f):
        mx, my = min(x for x, _ in f), min(y for _, y in f)
        return {(x - mx, y - my) for x, y in f}
    assert norm(tras) == norm(g) and norm(gir) != norm(g) and norm(gr) != norm(g) and len(gir) == len(g)
    sino = '<div class="x56-fila" style="text-align:center">SÍ &nbsp;·&nbsp; NO</div>'
    cuerpo = ('<div style="display:flex;justify-content:space-around">'
              + ''.join(f'<div style="text-align:center">{cuad(9, 4, {**g, **h}, t=17)}{sino}</div>'
                        for h in (gir, tras, gr)) + '</div>')
    e2 = ejercicio(n + 1, '🔍', '¿La figura azul es la verde <b>trasladada</b> (igual, sin girar)? Rodea <b>SÍ</b> o <b>NO</b>:',
                   cuerpo)
    return e1 + e2


DIRS = ['arriba', 'derecha', 'abajo', 'izquierda']
FL = {'arriba': '⬆', 'derecha': '➡', 'abajo': '⬇', 'izquierda': '⬅'}


def girar(d, g):
    assert g in (90, 180, 360)
    return DIRS[(DIRS.index(d) + g // 90) % 4]


def sim_f5(n):
    assert girar('arriba', 90) == 'derecha'
    casos = [('derecha', 180), ('abajo', 90), ('izquierda', 90), ('arriba', 360), ('derecha', 90), ('abajo', 180)]
    sol = [girar(*x) for x in casos]
    assert sol == ['izquierda', 'izquierda', 'arriba', 'arriba', 'abajo', 'arriba']
    filas = [(f'{FL[d]} {d}', f'{g}°', '') for d, g in casos]
    e1 = ejercicio(n, '🔄', 'La flecha gira en el sentido de las agujas del reloj. ¿Hacia dónde apunta después? '
                   'La primera fila es el modelo:',
                   tabla(['Antes apunta', 'Gira', 'Después apunta'], [('⬆ arriba', '90°', '➡ derecha')], filas))
    assert 15 * 6 == 90 and 30 * 6 == 180
    e2 = ejercicio(n + 1, '🕒', 'Resuelve el problema:',
                   problema('El minutero de un reloj gira <b>90°</b> (un cuarto de vuelta) cada <b>15 minutos</b>. '
                            '¿Cuántos grados gira en <b>30 minutos</b>? ¿Es un cuarto de vuelta, media vuelta o '
                            'una vuelta completa?'))
    return e1 + e2


# ═════════════════ El dinero ═════════════════
def din_f2(n):
    mod = (275, 160)
    assert sum(mod) == 435
    filas = [(390, 265), (525, 180), (1260, 375), (860, 495)]
    tot = [a + b for a, b in filas]
    assert tot == [655, 705, 1635, 1355]
    viejos = {345, 280, 560, 175, 290, 450, 625, 380, 430, 1000, 475, 820, 1550, 780, 600, 850, 1290, 245}
    assert all(a not in viejos and b not in viejos for a, b in filas)
    e1 = ejercicio(n, '🛒', 'Suma lo que cuestan las dos cosas. La primera fila es el modelo:',
                   tabla(['Cosa 1', 'Cosa 2', 'Total'], [(eur(275), eur(160), eur(435))],
                         [(eur(a), eur(b), '') for a, b in filas]))
    tiene, a, b = 2000, 975, 240
    assert tiene - (a + b) == 785
    e2 = ejercicio(n + 1, '📚', 'Resuelve el problema:',
                   problema(f'Luis tiene <b>{eur(tiene)}</b>. Compra un libro de <b>{eur(a)}</b> y una libreta de '
                            f'<b>{eur(b)}</b>. ¿Cuánto dinero le queda?'))
    return e1 + e2


def din_f3(n):
    assert 3 * 140 == 420
    filas = [('🥐 cruasanes', 4, 125), ('🧃 zumos', 6, 75), ('🍦 helados', 3, 420), ('🎈 globos', 5, 240)]
    tot = [k * p for _, k, p in filas]
    assert tot == [500, 450, 1260, 1200]
    e1 = ejercicio(n, '🧾', 'Calcula cuánto cuesta cada compra. La primera fila es el modelo:',
                   tabla(['Compro', 'Cantidad', 'Precio de una', 'Total'], [('🥤 batidos', 3, eur(140), eur(420))],
                         [(t, k, eur(p), '') for t, k, p in filas]))
    assert 2 * 750 + 3 * 120 == 1860
    e2 = ejercicio(n + 1, '👕', 'Resuelve el problema:',
                   problema(f'Carlos compra <b>2 camisetas</b> a <b>{eur(750)}</b> cada una y <b>3 pares de calcetines</b> '
                            f'a <b>{eur(120)}</b> cada par. ¿Cuánto paga en total?'))
    return e1 + e2


def din_f4(n):
    assert 840 // 2 == 420
    casos = [(2800, 4), (480, 2), (4500, 9), (630, 3), (1600, 8), (1000, 4)]
    sol = []
    for t, k in casos:
        assert t % k == 0
        sol.append(t // k)
    assert sol == [700, 240, 500, 210, 200, 250]
    viejos = {(1500, 3), (2400, 4), (1250, 5), (2000, 4), (3000, 6), (1800, 2), (1800, 6), (750, 3)}
    assert not set(casos) & viejos
    cuerpo = mira(f'<div class="x56-fila">{eur(840)} ÷ 2 = {c("4,20", 70)} €</div>')
    cuerpo += grid([f'{eur(t)} ÷ {k} = {c(w=70)} €' for t, k in casos])
    e1 = ejercicio(n, '➗', 'Reparte a partes iguales:', cuerpo)
    assert 1320 // 6 == 220 and 1320 % 6 == 0
    e2 = ejercicio(n + 1, '🍕', 'Resuelve el problema:',
                   problema(f'<b>6 amigos</b> compran una pizza familiar que cuesta <b>{eur(1320)}</b> y la pagan a partes '
                            'iguales. ¿Cuánto pone cada uno?'))
    return e1 + e2


def din_f5(n):
    mod = (1000, 430)
    assert mod[0] - mod[1] == 570
    filas = [(2000, 1145), (5000, 2790), (500, 165), (200, 85)]
    sol = [a - b for a, b in filas]
    assert sol == [855, 2210, 335, 115]
    e1 = ejercicio(n, '💶', 'Calcula el cambio. La primera fila es el modelo:',
                   tabla(['Pago con', 'Cuesta', 'Cambio'], [(eur(1000), eur(430), eur(570))],
                         [(eur(a), eur(b), '') for a, b in filas]))
    return e1


# ═════════════════ El tiempo ═════════════════
def tie_f6(n):
    assert 4 * 60 == 240
    casos = [('5 h', 'min', 5 * 60), ('3 días', 'h', 3 * 24), ('120 s', 'min', 120 // 60),
             ('2 siglos', 'años', 200), ('36 meses', 'años', 36 // 12), ('180 min', 'h', 180 // 60)]
    assert [x[2] for x in casos] == [300, 72, 2, 200, 3, 3]
    cuerpo = mira(f'<div class="x56-fila">4 min = {c("240", 70)} s</div>')
    cuerpo += grid([f'{a} = {c(w=70)} {u}' for a, u, _ in casos])
    e1 = ejercicio(n, '⏱️', 'Convierte:', cuerpo)
    return e1


# ═════════════════ Longitud ═════════════════
def lon_f5(n):
    # en cm / m para calcular exacto
    assert 100 + 25 == 125
    casos = [('4 m + 60 cm', 460, 'm'), ('2 km − 300 m', 1700, 'km'), ('3 m + 5 cm', 305, 'm'),
             ('2 km + 250 m', 2250, 'km'), ('5 m − 20 cm', 480, 'm'), ('1 km − 50 m', 950, 'km')]
    assert [400 + 60, 2000 - 300, 300 + 5, 2000 + 250, 500 - 20, 1000 - 50] == [x[1] for x in casos]
    cuerpo = mira(f'<div class="x56-fila">1 m + 25 cm = 1 m + 0,25 m = {c("1,25", 70)} m</div>')
    cuerpo += grid([f'{t} = {c(w=80)} {u}' for t, _, u in casos])
    e1 = ejercicio(n, '📏', 'Pasa a la misma unidad y opera:', cuerpo)
    assert 250 - 175 == 75
    e2 = ejercicio(n + 1, '🥾', 'Resuelve el problema:',
                   problema('Un camino mide <b>2,5 km</b>. Pablo ya ha andado <b>1,75 km</b>. '
                            '¿Cuántos kilómetros le faltan para llegar al final?'))
    return e1 + e2


def lon_f6(n):
    casos = [('4,5 m', 'cm', 450), ('2.000 m', 'km', 2), ('70 mm', 'cm', 7),
             ('8 dm', 'cm', 80), ('1,2 km', 'm', 1200), ('900 cm', 'm', 9)]
    assert [45 * 10, 2000 // 1000, 70 // 10, 8 * 10, 12 * 100, 900 // 100] == [x[2] for x in casos]
    assert 3 * 1000 == 3000
    cuerpo = mira(f'<div class="x56-fila">3 km = {c(mil(3000), 80)} m</div>')
    cuerpo += grid([f'{a} = {c(w=80)} {u}' for a, u, _ in casos])
    e1 = ejercicio(n, '🪜', 'Convierte (fíjate si subes o bajas la escalera):', cuerpo)
    return e1


# ═════════════════ Capacidad ═════════════════
def cap_f3(n):
    assert 3 * 10 == 30
    casos = [('5 l', 'cl', 500), ('2 l', 'ml', 2000), ('40 dl', 'l', 4),
             ('7 hl', 'l', 700), ('300 cl', 'l', 3), ('6 dal', 'l', 60)]
    assert [5 * 100, 2 * 1000, 40 // 10, 7 * 100, 300 // 100, 6 * 10] == [x[2] for x in casos]
    cuerpo = mira(f'<div class="x56-fila">3 l = {c("30", 70)} dl &nbsp;(bajo 1 escalón: × 10)</div>')
    cuerpo += grid([f'{a} = {c(w=80)} {u}' for a, u, _ in casos])
    e1 = ejercicio(n, '🥛', 'Convierte usando la escalera:', cuerpo)
    assert 200 // 25 == 8 and 200 % 25 == 0
    e2 = ejercicio(n + 1, '🍶', 'Resuelve el problema:',
                   problema('Una botella tiene <b>2 l</b> de agua. ¿Cuántos vasos de <b>25 cl</b> se pueden llenar? '
                            '(Pasa antes los litros a centilitros)'))
    return e1 + e2


# ═════════════════ Superficie ═════════════════
def sup_f1(n):
    mod = {(0, 0): 0, (1, 0): 0, (0, 1): 0, (1, 1): 0, (2, 1): 0}
    a = {(0, 0): 1, (1, 0): 1, (2, 0): 1, (3, 0): 1, (0, 1): 1, (1, 1): 1, (2, 1): 1, (3, 1): 1}
    b = {(1, 0): 2, (0, 1): 2, (1, 1): 2, (2, 1): 2, (1, 2): 2, (1, 3): 2}
    cc = {(0, 0): 4, (0, 1): 4, (0, 2): 4, (1, 2): 4, (2, 2): 4, (3, 2): 4, (3, 1): 4, (3, 0): 4, (2, 0): 4}
    assert (len(mod), len(a), len(b), len(cc)) == (5, 8, 6, 9)
    m = (f'<div style="display:flex;align-items:center;gap:16px">{cuad(4, 2, mod, t=22)}'
         f'<div class="x56-fila">Superficie: {c("5", 44)} cm²</div></div>')
    cuerpo = mira(m) + figs([(cuad(5, 4, a, t=22), f'Figura d: {c(w=44)} cm²'),
                             (cuad(5, 4, b, t=22), f'Figura e: {c(w=44)} cm²'),
                             (cuad(5, 4, cc, t=22), f'Figura f: {c(w=44)} cm²')], w=200)
    e1 = ejercicio(n, '🟩', 'Cuenta los cuadrados (cada uno es 1 cm²) y escribe la superficie:', cuerpo)
    casos = [('Una moneda', 'cm²', 'm²'), ('El patio del colegio', 'cm²', 'm²'),
             ('La tapa de un libro', 'dm²', 'm²'), ('Un botón', 'cm²', 'm²')]
    pill = '<span style="display:inline-block;border:1.5px solid #9bb5a4;border-radius:14px;padding:0 12px;margin:0 4px">'
    cuerpo = mira(f'<div class="x56-fila">Una pared de la clase → {pill}cm²</span> '
                  f'<span style="display:inline-block;border:2.5px solid #2e7d4f;border-radius:50%;padding:0 10px;'
                  f'margin:0 4px;color:#2e7d4f;font-weight:700">m²</span></div>')
    cuerpo += grid([f'{t} → {pill}{u1}</span>{pill}{u2}</span>' for t, u1, u2 in casos])
    e2 = ejercicio(n + 1, '📏', '¿En qué unidad medirías la superficie de cada cosa? Rodea la más adecuada:', cuerpo)
    return e1 + e2


def sup_f6(n):
    assert 7 * 4 == 28
    filas = [('Rectángulo', 'base 8 cm, altura 7 cm', 56), ('Cuadrado', 'lado 5 cm', 25),
             ('Rectángulo', 'base 11 cm, altura 4 cm', 44), ('Cuadrado', 'lado 10 cm', 100)]
    assert [8 * 7, 5 * 5, 11 * 4, 10 * 10] == [x[2] for x in filas]
    e1 = ejercicio(n, '📐', 'Calcula el área de cada figura. La primera fila es el modelo:',
                   tabla(['Figura', 'Medidas', '<span style="display:inline-block;min-width:110px">Operación</span>', '<span style="display:inline-block;min-width:100px">Área</span>'],
                         [('Rectángulo', 'base 7 cm, altura 4 cm', '7 × 4', '28 cm²')],
                         [(f, m, '', '') for f, m, _ in filas]))
    return e1


# ═════════════════ Comparar números ═════════════════
def signo(a, b):
    return '&gt;' if a > b else '&lt;' if a < b else '='


def cmp_f1(n):
    mod = (380415, 308415)
    assert signo(*mod) == '&gt;'
    casos = [(245360, 245630), (999999, 1000000), (67480, 67480), (310200, 301200), (88999, 90000), (725014, 725041)]
    assert [signo(a, b) for a, b in casos] == ['&lt;', '&lt;', '=', '&gt;', '&lt;', '&lt;']
    cuerpo = mira(f'<div class="x56-fila">{mil(mod[0])} {c("&gt;", 44)} {mil(mod[1])}</div>')
    cuerpo += grid([f'{mil(a)} {c(w=44)} {mil(b)}' for a, b in casos])
    e1 = ejercicio(n, '⚖️', 'Escribe el signo <b>&gt;</b>, <b>&lt;</b> o <b>=</b>:', cuerpo)
    trios = [(406710, 460710, 407610), (99999, 100100, 99990), (523600, 523060, 532600)]
    assert [min(t) for t in trios] == [406710, 99990, 523060]
    assert [len(set(t)) for t in trios] == [3, 3, 3]
    mt = (754300, 745300, 754030)
    assert min(mt) == 745300
    circ = ('<span style="display:inline-block;border:2.5px solid #2e7d4f;border-radius:20px;padding:0 8px;'
            'color:#2e7d4f;font-weight:700">')
    cuerpo = mira(f'<div class="x56-fila">{mil(mt[0])} &nbsp;&nbsp; {circ}{mil(mt[1])}</span> &nbsp;&nbsp; {mil(mt[2])}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{" &nbsp;&nbsp;&nbsp; ".join(mil(x) for x in t)}</div>' for t in trios)
    e2 = ejercicio(n + 1, '🎯', 'Rodea el número <b>menor</b> de cada fila:', cuerpo)
    return e1 + e2


B = '4/matematicas/'
EXTRAS = {
    B + 'geometria/poligonos-y-triangulos/ficha-1.html': pyt_f1,
    B + 'geometria/poligonos-y-triangulos/ficha-2.html': pyt_f2,
    B + 'geometria/poligonos-y-triangulos/ficha-3.html': pyt_f3,
    B + 'geometria/poligonos-y-triangulos/ficha-4.html': pyt_f4,
    B + 'geometria/poligonos-y-triangulos/ficha-5.html': pyt_f5,
    B + 'geometria/poligonos-y-triangulos/ficha-6.html': pyt_f6,
    B + 'geometria/rectas-y-angulos/ficha-1.html': ra_f1,
    B + 'geometria/rectas-y-angulos/ficha-4.html': ra_f4,
    B + 'geometria/simetria-traslacion-y-giros/ficha-1.html': sim_f1,
    B + 'geometria/simetria-traslacion-y-giros/ficha-2.html': sim_f2,
    B + 'geometria/simetria-traslacion-y-giros/ficha-4.html': sim_f4,
    B + 'geometria/simetria-traslacion-y-giros/ficha-5.html': sim_f5,
    B + 'medida/el-dinero/ficha-2.html': din_f2,
    B + 'medida/el-dinero/ficha-3.html': din_f3,
    B + 'medida/el-dinero/ficha-4.html': din_f4,
    B + 'medida/el-dinero/ficha-5.html': din_f5,
    B + 'medida/el-tiempo/ficha-6.html': tie_f6,
    B + 'medida/longitud-la-escalera/ficha-5.html': lon_f5,
    B + 'medida/longitud-la-escalera/ficha-6.html': lon_f6,
    B + 'medida/masa-y-capacidad/ficha-3.html': cap_f3,
    B + 'medida/superficie-cm2-m2/ficha-1.html': sup_f1,
    B + 'medida/superficie-cm2-m2/ficha-6.html': sup_f6,
    B + 'numeros/comparar-y-ordenar/ficha-1.html': cmp_f1,
}
