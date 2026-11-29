"""Ejercicios nuevos para la última página de las fichas de Geometría de 5º (lote B).

Mismo estilo que extras56.py: todo se calcula aquí y se comprueba con assert.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, ejercicio, mira, problema, dec, mil  # noqa: E402


def tabla(cab, modelo, filas):
    th = ''.join(f'<th>{x}</th>' for x in cab)
    ok = '<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in modelo) + '</tr>'
    resto = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas)
    return f'<table class="x56-tab"><tr>{th}</tr>{ok}{resto}</table>'


def grid(filas):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{f}</div>' for f in filas) + '</div>'


# ───────────── Cuerpos geométricos ─────────────
def prisma(n):
    return n + 2, 3 * n, 2 * n


def piramide(n):
    return n + 1, 2 * n, n + 1


def cuerpos_f1(n):
    mod = prisma(3)
    assert mod == (5, 9, 6)
    cuerpos = [('Cubo', prisma(4)), ('Prisma pentagonal', prisma(5)),
               ('Pirámide cuadrangular', piramide(4)), ('Pirámide triangular', piramide(3))]
    assert cuerpos[0][1] == (6, 12, 8) and cuerpos[1][1] == (7, 15, 10)
    assert cuerpos[2][1] == (5, 8, 5) and cuerpos[3][1] == (4, 6, 4)
    for _, (C, A, V) in cuerpos + [('m', mod)]:
        assert C + V == A + 2  # Euler: los datos son coherentes
    e1 = ejercicio(n, '🧊', 'Imagina cada poliedro y completa la tabla. La primera fila es el modelo:',
                   tabla(['Poliedro', 'Caras', 'Aristas', 'Vértices'],
                         ['Prisma triangular', *mod],
                         [(nom, '', '', '') for nom, _ in cuerpos]))
    objetos = ['Una lata de refresco', 'Un tetrabrik de leche', 'Una canica',
               'Un rollo de papel', 'Una pirámide de Egipto', 'Un cono de tráfico']
    sol = ['R', 'P', 'R', 'R', 'P', 'R']
    assert len(objetos) == len(sol) == 6
    cuerpo = mira(f'<div class="x56-fila">Una caja de zapatos → {c("P", 40)} &nbsp;(todas sus caras son planas)</div>')
    cuerpo += grid([f'{o} → {c(w=40)}' for o in objetos])
    e2 = ejercicio(n + 1, '🏷️', 'Escribe <b>P</b> si el objeto tiene forma de poliedro o <b>R</b> si es un cuerpo redondo:', cuerpo)
    return e1 + e2


def cuerpos_f4(n):
    # desarrollo: bases + caras laterales
    def des(tipo, k):
        return (2, k, 2 + k) if tipo == 'prisma' else (1, k, 1 + k)
    assert des('prisma', 3) == (2, 3, 5)
    filas = [('Cubo', 'cuadrados'), ('Prisma pentagonal', 'pentágonos'),
             ('Pirámide cuadrangular', 'cuadrado'), ('Pirámide hexagonal', 'hexágono')]
    tot = [6, des('prisma', 5)[2], des('piramide', 4)[2], des('piramide', 6)[2]]
    assert tot == [6, 7, 5, 7]
    e1 = ejercicio(n, '📦', 'Completa qué polígonos tiene el desarrollo de cada cuerpo. La primera fila es el modelo:',
                   tabla(['Cuerpo', 'Bases', 'Caras laterales', 'Total de caras'],
                         ['Prisma triangular', '2 triángulos', '3 rectángulos', 5],
                         [(nom, '', '', '') for nom, _ in filas]))
    a = 5
    assert 6 * a * a == 150
    e2 = ejercicio(n + 1, '✂️', 'Resuelve el problema:',
                   problema('Lucía quiere hacer un cubo de cartulina de <b>5 cm</b> de arista. '
                            '¿Cuántos cm² de cartulina ocupa su desarrollo (sin contar las pestañas)?'))
    return e1 + e2


def cuerpos_f6(n):
    mod = (5, 4, 3)
    assert mod[0] * mod[1] * mod[2] == 60
    filas = [(8, 5, 2), (10, 3, 4), (7, 6, 2), (9, 2, 5)]
    vols = [a * b * h for a, b, h in filas]
    assert vols == [80, 120, 84, 90]
    # sin repetir las medidas del ejercicio 4 (6·4·5, 3·3·3, 2,5·2·6)
    assert all(f not in [(6, 4, 5), (3, 3, 3)] for f in filas)
    e1 = ejercicio(n, '📦', 'Completa la tabla de volúmenes de ortoedros. La primera fila es el modelo:',
                   tabla(['Largo', 'Ancho', 'Alto', 'Volumen'],
                         ['5 cm', '4 cm', '3 cm', '60 cm³'],
                         [(f'{a} cm', f'{b} cm', f'{h} cm', '') for a, b, h in filas]))
    casos = [4, 6, 10, 7]
    cub = [k ** 3 for k in casos]
    assert cub == [64, 216, 1000, 343]
    assert 2 ** 3 == 8
    cuerpo = mira(f'<div class="x56-fila">Arista 2 cm → V = 2 × 2 × 2 = {c("8", 50)} cm³</div>')
    cuerpo += grid([f'Arista {k} cm → V = {c(w=70)} cm³' for k in casos])
    e2 = ejercicio(n + 1, '🎲', 'Calcula el volumen de cada cubo:', cuerpo)
    return e1 + e2


# ───────────── Áreas ─────────────
def areas_f6(n):
    D, d = 8, 6
    assert D * d / 2 == 24
    filas = [('Rectángulo', 'b = 12 cm, a = 5 cm', 12 * 5),
             ('Romboide', 'b = 9 cm, a = 7 cm', 9 * 7),
             ('Triángulo', 'b = 14 cm, a = 6 cm', 14 * 6 // 2),
             ('Trapecio', 'B = 10 cm, b = 6 cm, a = 5 cm', (10 + 6) * 5 // 2)]
    assert [x[2] for x in filas] == [60, 63, 42, 40]
    assert (10 + 6) * 5 % 2 == 0 and 14 * 6 % 2 == 0
    e1 = ejercicio(n, '📐', 'Calcula el área de cada figura. La primera fila es el modelo:',
                   tabla(['Figura', 'Medidas', 'Área'],
                         ['Rombo', 'D = 8 cm, d = 6 cm', '(8 × 6) : 2 = 24 cm²'],
                         [(f, m, '') for f, m, _ in filas]))
    assert 60 * 40 / 2 == 1200
    e2 = ejercicio(n + 1, '🪁', 'Resuelve el problema:',
                   problema('Una cometa tiene forma de rombo. Sus diagonales miden <b>60 cm</b> y <b>40 cm</b>. '
                            '¿Cuántos cm² de tela tiene la cometa?'))
    return e1 + e2


# ───────────── Circunferencia ─────────────
PI = 3.14


def L(d):
    return round(PI * d, 2)


def circ_f3(n):
    assert L(2) == 6.28
    casos = [3, 6, 4, 50]
    res = [L(d) for d in casos]
    assert res == [9.42, 18.84, 12.56, 157.0]
    cuerpo = mira(f'<div class="x56-fila">Diámetro 2 cm → L = 3,14 × 2 = {c("6,28", 70)} cm</div>')
    cuerpo += grid([f'Diámetro {d} cm → L = {c(w=80)} cm' for d in casos])
    e1 = ejercicio(n, 'π', 'Multiplica el diámetro por <b>3,14</b> para calcular la longitud de la circunferencia:', cuerpo)
    assert L(40) == 125.6
    e2 = ejercicio(n + 1, '🥁', 'Resuelve el problema:',
                   problema('Un tambor tiene <b>40 cm</b> de diámetro. Queremos rodear su borde con una cinta. '
                            '¿Cuántos cm de cinta hacen falta como mínimo?'))
    return e1 + e2


def circ_f6(n):
    assert (2 * 9, L(18)) == (18, 56.52)
    filas = [('r', 3), ('d', 8), ('r', 7), ('d', 30)]
    sol = []
    for t, v in filas:
        r = v if t == 'r' else v // 2
        sol.append((r, 2 * r, L(2 * r)))
    assert sol == [(3, 6, 18.84), (4, 8, 25.12), (7, 14, 43.96), (15, 30, 94.2)]
    rows = [((f'{v} cm', '', '') if t == 'r' else ('', f'{v} cm', '')) for t, v in filas]
    e1 = ejercicio(n, '⭕', 'Completa la tabla (usa π ≈ 3,14). La primera fila es el modelo:',
                   tabla(['Radio', 'Diámetro', 'Longitud'], ['9 cm', '18 cm', '56,52 cm'], rows))
    trozos = [3, 5, 6, 10, 12, 9]
    ang = [360 // k for k in trozos]
    assert all(360 % k == 0 for k in trozos) and ang == [120, 72, 60, 36, 30, 40]
    assert 8 not in trozos  # el 8 ya está en el ejercicio 4
    cuerpo = mira(f'<div class="x56-fila">4 trozos → 360° : 4 = {c("90", 50)}°</div>')
    cuerpo += grid([f'{k} trozos → {c(w=60)}°' for k in trozos])
    e2 = ejercicio(n + 1, '🍰', 'Una tarta se parte en trozos iguales desde el centro. ¿Cuánto mide el ángulo de cada trozo?', cuerpo)
    return e1 + e2


# ───────────── Coordenadas ─────────────
def p(x, y):
    return f'({x}, {y})'


def coord_f6(n):
    mod = ((2, 3), (4, 1))
    assert (mod[0][0] + mod[1][0], mod[0][1] + mod[1][1]) == (6, 4)
    movs = [((5, 6), (-3, -2)), ((0, 5), (6, 0)), ((8, 2), (-2, 5)), ((1, 1), (7, 3))]
    def txt(dx, dy):
        t = []
        if dx:
            t.append(f'{abs(dx)} a la {"derecha" if dx > 0 else "izquierda"}')
        if dy:
            t.append(f'{abs(dy)} hacia {"arriba" if dy > 0 else "abajo"}')
        return ' y '.join(t)
    lleg = [(x + dx, y + dy) for (x, y), (dx, dy) in movs]
    assert lleg == [(2, 4), (6, 5), (6, 7), (8, 4)]
    assert all(a >= 0 and b >= 0 for a, b in lleg)
    e1 = ejercicio(n, '🧭', 'Escribe a qué punto llegas. La primera fila es el modelo:',
                   tabla(['Sales de', 'Te mueves', 'Llegas a'],
                         [p(2, 3), txt(4, 1), p(6, 4)],
                         [(p(*a), txt(*m), '( &nbsp; , &nbsp; )') for a, m in movs]))
    pares = [((0, 3), (7, 3)), ((4, 1), (4, 9)), ((2, 6), (10, 6)), ((5, 0), (5, 3))]
    dist = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in pares]
    assert all(a[0] == b[0] or a[1] == b[1] for a, b in pares)
    assert dist == [7, 8, 8, 3]
    cuerpo = mira(f'<div class="x56-fila">{p(1, 2)} y {p(1, 7)} → 7 − 2 = {c("5", 40)} u</div>')
    cuerpo += grid([f'{p(*a)} y {p(*b)} → {c(w=50)} u' for a, b in pares])
    e2 = ejercicio(n + 1, '📏', 'Calcula la distancia entre los dos puntos (están en la misma fila o columna):', cuerpo)
    return e1 + e2


# ───────────── Triángulos y cuadriláteros ─────────────
def se_puede(a, b, cc):
    x = sorted([a, b, cc])
    return x[0] + x[1] > x[2]


def tri_f3(n):
    assert se_puede(4, 5, 8)
    lados = [(3, 6, 10), (7, 7, 13), (2, 5, 7)]
    assert [se_puede(*t) for t in lados] == [False, True, False]
    e1 = ejercicio(n, '📐', 'Suma los dos lados más cortos y compáralos con el más largo. La primera fila es el modelo:',
                   tabla(['Lados', 'Suma de los cortos', 'Comparo con el largo', '¿Triángulo?'],
                         ['4, 5 y 8 cm', '4 + 5 = 9', '9 &gt; 8', 'SÍ'],
                         [(f'{a}, {b} y {cc} cm', '', '', '') for a, b, cc in lados]))

    def rango(a, b):
        return abs(a - b) + 1, a + b - 1
    assert rango(2, 5) == (4, 6)
    casos = [(3, 8), (6, 6), (5, 9)]
    rs = [rango(a, b) for a, b in casos]
    assert rs == [(6, 10), (1, 11), (5, 13)]
    for (a, b), (mn, mx) in zip(casos, rs):
        assert se_puede(a, b, mn) and se_puede(a, b, mx)
        assert not se_puede(a, b, mn - 1) or mn == 1
        assert not se_puede(a, b, mx + 1)
    cuerpo = mira(f'<div class="x56-fila">Lados 2 cm y 5 cm → el más corto: {c("4", 40)} cm · el más largo: {c("6", 40)} cm</div>')
    cuerpo += ''.join(f'<div class="x56-fila">Lados {a} cm y {b} cm → el más corto: {c(w=40)} cm · el más largo: {c(w=40)} cm</div>'
                      for a, b in casos)
    e2 = ejercicio(n + 1, '🧩', 'El tercer lado mide un número entero de cm. ¿Cuál es la medida más corta y la más larga que puede tener?', cuerpo)
    return e1 + e2


def tri_f4(n):
    desc = [('4 lados iguales y ningún ángulo recto.', 'rombo'),
            ('Un solo par de lados paralelos y dos ángulos rectos.', 'trapecio rectángulo'),
            ('Ningún par de lados paralelos.', 'trapezoide'),
            ('Un solo par de lados paralelos y los otros dos iguales.', 'trapecio isósceles')]
    assert len({s for _, s in desc}) == len(desc)
    cuerpo = mira(f'<div class="x56-fila">4 lados iguales y 4 ángulos rectos. → {l("cuadrado", 230)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{t} → {l(w=230)}</div>' for t, _ in desc)
    e1 = ejercicio(n, '🔍', '¿Qué cuadrilátero es? Lee la pista y escribe su nombre:', cuerpo)
    pares = {'Romboide': 2, 'Trapecio escaleno': 1, 'Trapezoide': 0}
    assert pares == {'Romboide': 2, 'Trapecio escaleno': 1, 'Trapezoide': 0}
    e2 = ejercicio(n + 1, '🔷', '¿Cuántos pares de lados paralelos tiene cada cuadrilátero? La primera fila es el modelo:',
                   tabla(['Cuadrilátero', 'Pares de lados paralelos', '¿Es paralelogramo?'],
                         ['Trapecio isósceles', '1', 'NO'],
                         [(k, '', '') for k in pares]))
    return e1 + e2


def tri_f6(n):
    def tipo(x):
        return 'rectángulo' if x == 90 else ('obtusángulo' if x > 90 else 'acutángulo')

    def clasif(a, b):
        cc = 180 - a - b
        return cc, tipo(max(a, b, cc))
    assert clasif(40, 50) == (90, 'rectángulo')
    casos = [(30, 45), (70, 60), (25, 65), (80, 35)]
    res = [clasif(a, b) for a, b in casos]
    assert res == [(105, 'obtusángulo'), (50, 'acutángulo'), (90, 'rectángulo'), (65, 'acutángulo')]
    e1 = ejercicio(n, '📐', 'Calcula el tercer ángulo y escribe si el triángulo es acutángulo, rectángulo u obtusángulo. La primera fila es el modelo:',
                   tabla(['Dos ángulos', 'Tercer ángulo', 'Tipo de triángulo'],
                         ['40° y 50°', '90°', 'rectángulo'],
                         [(f'{a}° y {b}°', '', '') for a, b in casos]))
    assert (180 - 40) / 2 == 70
    e2 = ejercicio(n + 1, '⛺', 'Resuelve el problema:',
                   problema('La entrada de una tienda de campaña es un triángulo isósceles. El ángulo de arriba mide '
                            '<b>40°</b> y los dos de abajo son iguales. ¿Cuánto mide cada uno de los ángulos de abajo?'))
    return e1 + e2


EXTRAS = {
    '5/matematicas/geometria/cuerpos-geometricos-y-volumen/ficha-1.html': cuerpos_f1,
    '5/matematicas/geometria/cuerpos-geometricos-y-volumen/ficha-4.html': cuerpos_f4,
    '5/matematicas/geometria/cuerpos-geometricos-y-volumen/ficha-6.html': cuerpos_f6,
    '5/matematicas/geometria/areas-de-figuras-planas/ficha-6.html': areas_f6,
    '5/matematicas/geometria/circunferencia-y-circulo/ficha-3.html': circ_f3,
    '5/matematicas/geometria/circunferencia-y-circulo/ficha-6.html': circ_f6,
    '5/matematicas/geometria/coordenadas-cartesianas/ficha-6.html': coord_f6,
    '5/matematicas/geometria/triangulos-y-cuadrilateros/ficha-3.html': tri_f3,
    '5/matematicas/geometria/triangulos-y-cuadrilateros/ficha-4.html': tri_f4,
    '5/matematicas/geometria/triangulos-y-cuadrilateros/ficha-6.html': tri_f6,
}
