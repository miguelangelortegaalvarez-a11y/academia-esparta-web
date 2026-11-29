import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from _geo6_util import *

T = Tema('geometria', 'coordenadas-con-negativos', 'Coordenadas con negativos', 'Coordenadas con negativos', 'GEOMETRIA', 'Geometría')


def co(x, y):
    return f'({ent(x)}, {ent(y)})'


def hueco(w=44):
    return nw(f'( {cj(w=w)} , {cj(w=w)} )')


def cuad(x, y):
    if x == 0 and y == 0:
        return 'origen'
    if x == 0:
        return 'eje y'
    if y == 0:
        return 'eje x'
    return {(1, 1): 'I', (-1, 1): 'II', (-1, -1): 'III', (1, -1): 'IV'}[(1 if x > 0 else -1, 1 if y > 0 else -1)]


def lado(pl, der, cls=''):
    return f'<div style="display:flex;gap:26px;align-items:center;justify-content:center"><div style="flex:none">{pl}</div><div {cls}>{der}</div></div>'


def dist(p, q):
    assert p[0] == q[0] or p[1] == q[1]
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


# ───────── ficha 1 ─────────
F = T.ficha(1, 'Los cuatro cuadrantes', '🧭', NIV[1], 'ejes de coordenadas, origen, los cuatro cuadrantes y leer puntos (x, y) con números negativos')
assert cuad(-3, 2) == 'II'
F.recuerda('Un punto se escribe <b>(x, y)</b>: primero la <b>x</b> (horizontal: + a la derecha, − a la izquierda) y luego la <b>y</b> (vertical: + arriba, − abajo). El <b>origen</b> es (0, 0).',
           'Los ejes dividen el plano en 4 <b>cuadrantes</b>: I (+, +) · II (−, +) · III (−, −) · IV (+, −). '
           'Ejemplo: <span class="rec-ej">(−3, 2) → 3 a la izquierda y 2 arriba: cuadrante II</span>')
pts = [(4, 3, 'A'), (-2, 5, 'B'), (-5, -2, 'C'), (3, -4, 'D'), (-4, -3, 'E'), (0, -2, 'F'), (5, 0, 'G'), (-3, 1, 'H')]
assert (-3, 2) not in [(x, y) for x, y, _ in pts]
F.resp(*[co(x, y) for x, y, _ in pts if abs(x) + abs(y) > 0])
F.ej('📍', 'Escribe las coordenadas de cada punto:',
     lado(plano(6, 23, [(x, y, l, i % 6) for i, (x, y, l) in enumerate(pts)]),
          ''.join(fila(nw(f'<b>{l}</b> {hueco()}')) for _, _, l in pts)))
cs = [(4, -2), (-5, -6), (-2, 6), (3, 3), (0, -4), (-6, 0)]
assert [cuad(*c) for c in cs] == ['IV', 'III', 'II', 'I', 'eje y', 'eje x']
F.ej('🗂️', '¿Dónde está cada punto? Escribe el cuadrante (I, II, III o IV) o, si está sobre un eje, «eje x» o «eje y»:',
     grid([f'{co(*c)} → {ln(90)}' for c in cs], 3))
sit = [(2, -3, 'P'), (-4, 1, 'Q'), (-1, -5, 'R'), (5, 4, 'S'), (0, 3, 'T'), (-3, 0, 'U')]
F.ej('✏️', 'Dibuja y rotula estos puntos en la cuadrícula:',
     lado(plano(6, 23), ''.join(fila(f'<b>{l}</b> {co(x, y)}') for x, y, l in sit)))
assert cuad(-2, -7) == 'III' and cuad(0, 5) == 'eje y'
F.ej('🎯', 'Verdadero o falso:',
     vf([('El punto (−2, −7) está en el tercer cuadrante.', True),
         ('El punto (0, 5) está sobre el eje y.', True),
         ('En el segundo cuadrante, la x de los puntos es positiva.', False),
         ('(3, −1) y (−1, 3) son el mismo punto.', False),
         ('Todos los puntos del cuarto cuadrante tienen la y negativa.', True)]))
# extras
F.resp('(−6, 2)', '(−1, −4)', '(5, 0)')
F.extra('🧩', 'Escribe el punto como en el modelo:',
        mira(fila(f'3 a la derecha y 5 abajo → {ok("(3, −5)", 90)}')) +
        grid([f'6 a la izquierda y 2 arriba → {hueco()}', f'1 a la izquierda y 4 abajo → {hueco()}', f'5 a la derecha, sin subir ni bajar → {hueco()}'], 1))
cc = [(12, -3), (-8, -15), (6, 20), (-11, 4)]
assert [cuad(*c) for c in cc] == ['IV', 'III', 'I', 'II'] and cuad(-7, 9) == 'II'
F.extra('🔢', 'No hace falta dibujar: mira los signos. Escribe el cuadrante como en el modelo:',
        mira(fila(f'(−7, 9) → x negativa, y positiva → {ok("II", 50)}')) +
        grid([f'{co(*c)} → {cj(w=50)}' for c in cc], 4))

# ───────── ficha 2 ─────────
F = T.ficha(2, 'Leer y situar puntos', '📍', NIV[2], 'leer y situar puntos en los cuatro cuadrantes, descifrar mensajes y hallar puntos a partir de otros')
F.recuerda('Para situar <b>(x, y)</b> sal del origen: muévete <b>x</b> en horizontal y después <b>y</b> en vertical.',
           'Ejemplo: <span class="rec-ej">(2, −4) → 2 a la derecha y 4 abajo</span>')
let = {'E': (-4, 3), 'S': (2, -3), 'P': (-2, -5), 'A': (5, 2), 'R': (-3, -2), 'T': (1, 4), 'M': (4, -1), 'O': (-5, -4), 'L': (-2, 1), 'N': (3, -5)}
assert len(set(let.values())) == len(let) and (2, -4) not in let.values()
pal = 'ESPARTA'
F.resp(pal)
F.ej('🔐', 'Descifra la palabra: busca la letra que hay en cada punto y escríbelas en orden, de la 1.ª a la 7.ª.',
     lado(plano(6, 23, [(x, y, l, i % 6) for i, (l, (x, y)) in enumerate(let.items())]),
          grid([nw(f'<b>{i + 1}.ª</b> {co(*let[c])} → {cj(w=40)}') for i, c in enumerate(pal)], 2) + fila('Palabra: ' + ln(150))))
hal = [('3 unidades a la izquierda de (1, −2)', (-2, -2)), ('2 unidades por encima de (−4, −3)', (-4, -1)),
       ('en el eje x, 5 unidades a la izquierda del origen', (-5, 0)), ('4 unidades por debajo de (6, 1)', (6, -3))]
assert hal[0][1] == (1 - 3, -2) and hal[1][1] == (-4, -3 + 2) and hal[3][1] == (6, 1 - 4)
F.resp('(−2, −2)', '(−4, −1)', '(−5, 0)', '(6, −3)')
F.ej('🔎', '¿Qué punto es? Escribe sus coordenadas:', grid([f'{t} → {hueco()}' for t, _ in hal], 1))
pol = [(-4, 1), (-2, 4), (4, 2), (3, -3), (-3, -4)]
F.resp(*[co(*p) for p in pol])
F.ej('⭐', 'Escribe las coordenadas de los vértices del pentágono coloreado:',
     lado(plano(5, 23, [(x, y, l, 4, (8, -8) if x >= 0 else (-8, -8)) for (x, y), l in zip(pol, 'ABCDE')], [(pol, 4, True)]),
          ''.join(fila(nw(f'<b>{l}</b> {hueco()}')) for l in 'ABCDE')))
# extras
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'5 unidades a la derecha de (−7, 3) → {ok("(−2, 3)", 90)}')) +
        grid([f'6 unidades a la derecha de (−8, −1) → {hueco()}', f'7 unidades por debajo de (1, 4) → {hueco()}'], 1))
F.resp('(−2, −1)', '(1, −3)')
assert (-7 + 5, 3) == (-2, 3) and (-8 + 6, -1) == (-2, -1) and (1, 4 - 7) == (1, -3)
mapa = [(0, 0, 'Plaza', 1, (7, -7)), (-4, 2, 'Colegio', 2, (7, -8)), (3, -2, 'Piscina', 0, (7, 17)), (-3, -3, 'Parque', 3, (-7, 17)), (2, 3, 'Museo', 4, (7, -7))]
assert cuad(-3, -3) == 'III'
F.resp('(−4, 2)', 'Piscina')
F.extra('🗺️', 'Mira el plano del pueblo y contesta:',
        lado(plano(5, 24, [p for p in mapa], numeros=True),
             fila(f'¿Qué hay en el punto (3, −2)? {ln(100)}') + fila(f'Coordenadas del colegio: {hueco()}') +
             fila(f'¿Qué lugar está en el cuadrante III? {ln(100)}')))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'Figuras en el plano', '🔷', NIV[2], 'dibujar figuras uniendo puntos, hallar el vértice que falta y calcular perímetros y áreas contando cuadros')
F.recuerda('Para dibujar una figura, sitúa sus vértices y únelos <b>en orden</b>. Si cada cuadrado mide 1 unidad, cuenta cuadros para medir lados.',
           'Ejemplo: de (−2, 1) a (3, 1) hay <span class="rec-ej">5 unidades (2 + 3)</span>')
R = [(-4, -2), (3, -2), (3, 3), (-4, 3)]
assert dist(R[0], R[1]) == 7 and dist(R[1], R[2]) == 5 and 2 * (7 + 5) == 24 and 7 * 5 == 35
F.resp('24', '35')
F.ej('✏️', 'Dibuja los puntos A(−4, −2), B(3, −2), C(3, 3) y D(−4, 3) y únelos en orden. Después completa:',
     lado(plano(5, 24), fila(f'Figura: {ln(110)}') + fila(f'Base = {cj(w=50)} u') + fila(f'Altura = {cj(w=50)} u') +
          fila(f'Perímetro = {cj(w=50)} u') + fila(f'Área = {cj(w=50)} u²')))
rects = [[(-3, 1), (2, 1), (2, 4), (-3, 4)], [(-6, -2), (-1, -2), (-1, 3), (-6, 3)], [(0, -5), (4, -5), (4, -1), (0, -1)]]
med = [(dist(r[0], r[1]), dist(r[1], r[2])) for r in rects]
assert med == [(5, 3), (5, 5), (4, 4)] and [b_ * h_ for b_, h_ in med] == [15, 25, 16]
F.resp('15', '25', '16')
F.ej('📐', 'Sin dibujar: calcula la base, la altura y el área de cada rectángulo a partir de sus vértices.',
     tabla(['Vértices', 'Base', 'Altura', 'Área'], [[', '.join(co(*p) for p in r), f'{cj(w=44)} u', f'{cj(w=44)} u', f'{cj(w=50)} u²'] for r in rects], cls='izq'))
sq = [(-5, 4), (-2, 4), (-2, 1)]
rc = [(1, 4), (5, 4), (1, -2)]
assert dist(sq[0], sq[1]) == dist(sq[1], sq[2]) == 3
F.resp('(−5, 1)', '(5, −2)')
F.ej('🧩', 'Falta un vértice. Escribe sus coordenadas y dibújalo:',
     lado(plano(5, 24, [(x, y, l, 2) for (x, y), l in zip(sq, 'ABC')] +
                [(x, y, l, 0, (8, -8)) for (x, y), l in zip(rc, 'EFH')]),
          fila('<b>ABCD</b> es un <b>cuadrado</b>.') + fila(nw(f'D {hueco()}')) +
          '<div style="height:10px"></div>' + fila('<b>EFGH</b> es un <b>rectángulo</b>.') + fila(nw(f'G {hueco()}'))))
tri = [(-3, -4), (3, -4), (1, 2)]
assert dist(tri[0], tri[1]) == 6 and 2 - (-4) == 6 and 6 * 6 // 2 == 18
F.resp('18')
F.ej('🔺', 'Mira el triángulo coloreado. Escribe sus vértices y calcula su área (base × altura : 2):',
     lado(plano(5, 24, [(x, y, l, 5, (-8, 16) if i == 0 else ((8, 16) if i == 1 else (8, -8))) for i, ((x, y), l) in enumerate(zip(tri, 'PQR'))], [(tri, 5, True)]),
          fila(nw(f'P {hueco()}')) + fila(nw(f'Q {hueco()}')) + fila(nw(f'R {hueco()}')) +
          fila(f'Base = {cj(w=50)} u') + fila(f'Altura = {cj(w=50)} u') + fila(f'Área = {cj(w=50)} u²')))
F.resp('(−3, −4)', '(3, −4)', '(1, 2)')
# extras
assert dist((-6, -1), (2, -1)) == 8 and dist((-6, 4), (-6, -2)) == 6
F.resp('8', '6')
F.extra('📏', 'Cuenta las unidades entre los dos puntos, como en el modelo:',
        mira(fila(f'De (−4, 2) a (5, 2) → misma y → 4 + 5 = {ok("9", 40)} unidades')) +
        grid([f'De (−6, −1) a (2, −1) → {cj(w=50)} unidades', f'De (−6, 4) a (−6, −2) → {cj(w=50)} unidades'], 2))
assert dist((-4, 2), (5, 2)) == 9

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Distancias horizontales y verticales', '📏', NIV[2], 'distancia entre dos puntos con la misma x o la misma y, cruzando los ejes; recorridos en un plano')
assert dist((2, 3), (5, 3)) == 3 and dist((-4, 1), (6, 1)) == 10
F.recuerda('Si dos puntos tienen la <b>misma y</b>, la distancia es horizontal; si tienen la <b>misma x</b>, es vertical.',
           'Si están a <b>distinto lado</b> del eje, <b>suma</b>: de (−4, 1) a (6, 1) → 4 + 6 = 10. Si están al <b>mismo lado</b>, <b>resta</b>: de (2, 3) a (5, 3) → <span class="rec-ej">5 − 2 = 3 unidades</span>')
pares = [((-4, 3), (2, 3)), ((1, -2), (6, -2)), ((-5, -1), (-1, -1)), ((3, 4), (3, -3)), ((-2, 5), (-2, -4)), ((0, -6), (0, 2))]
ds = [dist(p, q) for p, q in pares]
assert ds == [6, 5, 4, 7, 9, 8]
F.ej('↔️', 'Calcula la distancia entre los dos puntos (sin dibujarlos):',
     grid([f'{co(*p)} y {co(*q)} → {cj(w=50)}' for p, q in pares], 2))
ruta = [(-5, 4), (1, 4), (1, -3), (5, -3)]
tr = [dist(ruta[i], ruta[i + 1]) for i in range(3)]
assert tr == [6, 7, 4] and sum(tr) == 17
F.resp('17')
F.ej('🤖', 'Un robot va de A a B, de B a C y de C a D. ¿Cuántas unidades recorre en cada tramo? ¿Y en total?',
     lado(plano(6, 23, [(x, y, l, 2, (8, -8)) for (x, y), l in zip(ruta, 'ABCD')], flechas=[(ruta[i], ruta[i + 1], 2) for i in range(3)]),
          fila(f'A → B: {cj(w=50)}') + fila(f'B → C: {cj(w=50)}') + fila(f'C → D: {cj(w=50)}') + fila(f'Total: {cj(w=60)} unidades')))
assert dist((-3, -2), (4, -2)) * 100 == 700
assert (-2 + 5, 3 - 7) == (3, -4)
F.resp('700', '(3, −4)')
F.ej('🚶', 'Resuelve los problemas:',
     problema('En el plano de un pueblo cada cuadro mide <b>100 m</b>. La casa de Lucía está en (−3, −2) y el colegio en (4, −2). ¿Cuántos metros hay en línea recta de la casa al colegio?', 'a') +
     problema('Hugo sale del punto (−2, 3), camina <b>5 unidades a la derecha</b> y luego <b>7 hacia abajo</b>. ¿En qué punto acaba? ¿En qué cuadrante está?', 'b'))
# extras
assert dist((-1, -5), (-1, 3)) == 8 and dist((-7, 0), (6, 0)) == 13
F.resp('13')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'De (4, −3) a (4, 6) → misma x → 3 + 6 = {ok("9", 40)} unidades')) +
        grid([f'De (−1, −5) a (−1, 3) → {cj(w=50)} unidades', f'De (−7, 0) a (6, 0) → {cj(w=50)} unidades'], 2))
assert dist((4, -3), (4, 6)) == 9
assert dist((-3, 2), (4, 2)) == 7 and dist((4, 2), (4, -4)) == 6 and 2 * (7 + 6) == 26
F.resp('26')
F.extra('🏡', 'Resuelve el problema:',
        problema('Un huerto rectangular tiene sus esquinas en (−3, 2), (4, 2), (4, −4) y (−3, −4). Cada unidad es 1 metro. ¿Cuántos metros de valla hacen falta para rodearlo?'))

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Traslaciones', '➡️', NIV[3], 'trasladar puntos y figuras en los cuatro cuadrantes y descubrir el movimiento de una traslación')


def tras(p, dx, dy):
    return (p[0] + dx, p[1] + dy)


assert tras((-1, 3), 4, -5) == (3, -2)
F.recuerda('<b>Trasladar</b> es mover una figura sin girarla. A la derecha se <b>suma</b> a la x, a la izquierda se <b>resta</b>; hacia arriba se suma a la y, hacia abajo se resta.',
           'Ejemplo: (−1, 3) moviéndolo 4 a la derecha y 5 abajo → <span class="rec-ej">(−1 + 4, 3 − 5) = (3, −2)</span>')
tab = [((2, 1), '3 a la izquierda y 4 abajo', -3, -4), ((-4, -2), '6 a la derecha y 4 arriba', 6, 4),
       ((-3, 5), '2 a la derecha y 7 abajo', 2, -7), ((5, -1), '8 a la izquierda', -8, 0)]
res = [tras(p, dx, dy) for p, _, dx, dy in tab]
assert res == [(-1, -3), (2, 2), (-1, -2), (-3, -1)]
F.resp(*[co(*r) for r in res])
F.ej('➡️', 'Traslada cada punto y escribe dónde llega:',
     tabla(['Punto', 'Movimiento', 'Llega a'], [[co(*p), m, hueco()] for p, m, _, _ in tab], cls='izq'))
triA = [(-5, 1), (-2, 1), (-4, 4)]
triB = [tras(p, 6, -5) for p in triA]
assert triB == [(1, -4), (4, -4), (2, -1)]
F.resp(*[co(*p) for p in triB])
F.ej('🔺', 'Traslada el triángulo ABC <b>6 unidades a la derecha y 5 hacia abajo</b>. Dibuja el nuevo triángulo A′B′C′ y escribe sus vértices:',
     lado(plano(6, 23, [(x, y, l, 0, (-8, 16) if l == 'A' else ((8, 16) if l == 'B' else (8, -8))) for (x, y), l in zip(triA, 'ABC')], [(triA, 0, True)]),
          fila(nw(f'A′ {hueco()}')) + fila(nw(f'B′ {hueco()}')) + fila(nw(f'C′ {hueco()}'))))
mov = [((2, -4), (-3, -2)), ((-1, -1), (-1, 4)), ((-6, 2), (1, -3))]
assert [(q[0] - p[0], q[1] - p[1]) for p, q in mov] == [(-5, 2), (0, 5), (7, -5)]
F.ej('🔍', '¿Qué movimiento se ha hecho? Completa:',
     ''.join(fila(f'{co(*p)} → {co(*q)}: &nbsp;{cj(w=44)} unidades a la {ln(90)} y {cj(w=44)} hacia {ln(80)}') for p, q in mov[:1] + mov[2:]) +
     fila(f'{co(*mov[1][0])} → {co(*mov[1][1])}: &nbsp;{cj(w=44)} unidades hacia {ln(80)}'))
b0 = (-5, -3)
b1 = tras(b0, 5, 6)
b2 = tras(b1, -3, -2)
assert b1 == (0, 3) and b2 == (-3, 1) and cuad(*b2) == 'II'
F.resp('(0, 3)', '(−3, 1)')
F.ej('⛵', 'Resuelve el problema:',
     problema('Un barco está en el punto (−5, −3). Navega <b>5 unidades a la derecha y 6 hacia arriba</b>. Después, <b>3 a la izquierda y 2 hacia abajo</b>. ¿Dónde está al final? ¿En qué cuadrante?'))
# extras
assert tras((-5, 2), 7, -6) == (2, -4) and tras((3, -6), -9, 4) == (-6, -2) and tras((0, 5), -4, -8) == (-4, -3)
F.resp('(−6, −2)', '(−4, −3)')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'(−5, 2), 7 a la derecha y 6 abajo → (−5 + 7, 2 − 6) = {ok("(2, −4)", 90)}')) +
        grid([f'(3, −6), 9 a la izquierda y 4 arriba → {hueco()}', f'(0, 5), 4 a la izquierda y 8 abajo → {hueco()}'], 1))
sqA = [(-5, -1), (-3, -1), (-3, -3), (-5, -3)]
assert [tras(p, 7, 5) for p in sqA] == [(2, 4), (4, 4), (4, 2), (2, 2)]
F.resp('(2, 4)', '(4, 2)')
F.extra('🟦', 'Este cuadrado se traslada <b>7 a la derecha y 5 hacia arriba</b>. Escribe los vértices nuevos:',
        lado(plano(5, 24, [(x, y, l, 2, (-8, -8) if l in 'AD' and False else ((-8, -8) if l == 'A' else ((8, -8) if l == 'B' else ((8, 16) if l == 'C' else (-8, 16))))) for (x, y), l in zip(sqA, 'ABCD')], [(sqA, 2, True)]),
             fila(nw(f'A′ {hueco()}')) + fila(nw(f'B′ {hueco()}')) + fila(nw(f'C′ {hueco()}')) + fila(nw(f'D′ {hueco()}'))))

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de coordenadas con negativos: cuadrantes, puntos, figuras, distancias y traslaciones')
pts = [(-3, 4, 'A'), (5, 2, 'B'), (-6, -2, 'C'), (2, -5, 'D'), (0, 4, 'E'), (-2, -3, 'F')]
F.resp(*[co(x, y) for x, y, _ in pts])
F.ej('📍', 'Escribe las coordenadas de cada punto y su cuadrante (o el eje):',
     lado(plano(6, 23, [(x, y, l, i % 6) for i, (x, y, l) in enumerate(pts)]),
          ''.join(fila(nw(f'<b>{l}</b> {hueco()} {ln(60)}')) for _, _, l in pts)))
assert [cuad(x, y) for x, y, _ in pts] == ['II', 'I', 'III', 'IV', 'eje y', 'III']
F.ej('🎯', 'Verdadero o falso:',
     vf([('El punto (−4, 0) está sobre el eje x.', True),
         ('De (−3, 5) a (6, 5) hay 9 unidades.', True),
         ('Si trasladamos (2, −1) 3 unidades a la izquierda, llega a (5, −1).', False),
         ('El punto (5, −5) está en el segundo cuadrante.', False),
         ('Un punto del tercer cuadrante tiene las dos coordenadas negativas.', True)]))
assert dist((-3, 5), (6, 5)) == 9 and tras((2, -1), -3, 0) == (-1, -1)
fig = [(-5, -3), (1, -3), (1, 2), (-5, 2)]
assert dist(fig[0], fig[1]) == 6 and dist(fig[1], fig[2]) == 5 and 2 * 11 == 22 and 30 == 6 * 5
fig2 = [tras(p, 3, 1) for p in fig]
assert fig2 == [(-2, -2), (4, -2), (4, 3), (-2, 3)]
F.resp('22', '30', '(−2, −2)', '(4, 3)')
F.ej('✏️', 'Dibuja el rectángulo A(−5, −3), B(1, −3), C(1, 2), D(−5, 2). Calcula su perímetro y su área. Después trasládalo <b>3 a la derecha y 1 hacia arriba</b> y escribe los vértices nuevos:',
     lado(plano(6, 23), fila(f'Perímetro = {cj(w=50)} u') + fila(f'Área = {cj(w=50)} u²') +
          fila('Vértices nuevos:') + ''.join(fila(nw(f'<b>{l}′</b> {hueco()}')) for l in 'ABCD')))
assert dist((-2, -4), (-2, 3)) * 50 == 350
assert tras((3, -2), -6, 4) == (-3, 2) and dist((3, -2), (-3, -2)) + dist((-3, -2), (-3, 2)) == 10
F.resp('350', '(−3, 2)')
F.ej('🗺️', 'Resuelve el problema:',
     problema('En un mapa cada cuadro son <b>50 m</b>. La fuente está en (−2, −4) y la estatua en (−2, 3). ¿Cuántos metros hay entre las dos?'))
# extras
cc6 = [(-9, 4), (7, -12), (-3, -8), (10, 6)]
assert [cuad(*c) for c in cc6] == ['II', 'IV', 'III', 'I'] and cuad(-5, -11) == 'III'
F.extra('🔢', 'Escribe el cuadrante sin dibujar, como en el modelo:',
        mira(fila(f'(−5, −11) → las dos negativas → {ok("III", 50)}')) + grid([f'{co(*c)} → {cj(w=50)}' for c in cc6], 4))
assert dist((-8, -3), (7, -3)) == 15 and tras((-8, -3), 10, 5) == (2, 2)
F.resp('15')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'(−2, 6) y (−2, −3) → misma x → distancia = 6 + 3 = {ok("9", 40)}') + fila(f'(−2, 6) trasladado 4 a la derecha → {ok("(2, 6)", 80)}')) +
        fila(f'(−8, −3) y (7, −3) → distancia = {cj(w=50)}') + fila(f'(−8, −3) trasladado 10 a la derecha y 5 arriba → {hueco()}'))
F.resp('(2, 2)')
assert dist((-2, 6), (-2, -3)) == 9
F.extra('🐜', 'Resuelve el problema:',
        problema('Una hormiga sale de (3, −2), anda <b>6 unidades a la izquierda</b> y después <b>4 hacia arriba</b>. ¿Dónde llega? ¿Cuántas unidades ha andado?'))

if __name__ == '__main__':
    main(T)
