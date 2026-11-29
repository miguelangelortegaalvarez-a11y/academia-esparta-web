import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from _geo6_util import *
from decimal import Decimal as D

PI = D('3.14')
T = Tema('geometria', 'volumen-de-prismas-y-cilindros', 'Volumen de prismas y cilindros', 'Volumen de prismas y cilindros', 'GEOMETRIA', 'Geometría')


def figs(items):
    return '<div class="fig">' + ''.join(f'<div>{s}<div>{tx}</div></div>' for s, tx in items) + '</div>'


def Vc(r, h):
    return PI * D(str(r)) * D(str(r)) * D(str(h))


def Do(*xs):
    p = D(1)
    for x in xs:
        p *= D(str(x))
    return p


# ───────── ficha 1 ─────────
F = T.ficha(1, 'Volumen del ortoedro y del cubo', '🧊', NIV[1], 'el volumen como número de cubitos; V = largo × ancho × alto y volumen del cubo')
assert 5 * 2 * 3 == 30
F.recuerda('El <b>volumen</b> es lo que ocupa un cuerpo. Se mide en unidades <b>cúbicas</b>: un cubito de 1 cm de arista ocupa <b>1 cm³</b>.',
           'Ortoedro: <b>V = largo × ancho × alto</b>. Cubo: <b>V = arista × arista × arista</b>. Ejemplo: <span class="rec-ej">5 cm × 2 cm × 3 cm = 30 cm³</span>')
cub = [(4, 2, 3), (3, 3, 2), (5, 2, 2)]
assert [a * b * c for a, b, c in cub] == [24, 18, 20]
F.resp('24 cubitos', '18 cubitos', '20 cubitos', '24 cm³', '18 cm³', '20 cm³')
s = 26
F.ej('🧱', 'Cada cubito ocupa 1 cm³. ¿Cuántos cubitos tiene cada cuerpo? ¿Cuál es su volumen?',
     figs([(caja(a * s, b * s, c * s, color=(i * 2) % 6, rej=(a, b, c), k=0.85), f'{cj(w=50)} cubitos<br>V = {cj(w=50)} cm³') for i, (a, b, c) in enumerate(cub)]))
ort = [(8, 5, 4), (12, 5, 2), (6, 6, 6)]
assert [a * b * c for a, b, c in ort] == [160, 120, 216]
F.resp('160', '120', '216')
F.ej('📦', 'Calcula el volumen de cada cuerpo:',
     figs([(caja(96, 60, 48, '8 cm', '5 cm', '4 cm', color=1), f'V = {cj(w=80)} cm³'),
           (caja(120, 50, 20, '12 cm', '5 cm', '2 cm', color=3), f'V = {cj(w=80)} cm³'),
           (caja(66, 66, 66, '6 cm', '6 cm', '6 cm', color=4), f'V = {cj(w=80)} cm³')]))
cubos = [D(3), D(4), D(10), D('1.5'), D('0.5')]
vs = [a * a * a for a in cubos]
assert vs == [27, 64, 1000, D('3.375'), D('0.125')]
F.resp('27', '64', '1.000', '3,375', '0,125')
F.ej('🎲', 'Completa la tabla del volumen del cubo:',
     tabla(['Arista', 'Operación', 'Volumen'], [[f'{num(a)} cm', '', ''] for a in cubos]))
assert 30 * 20 * 10 == 6000 and 24 * 12 * 6 == 1728
F.resp('6.000', '1.728')
F.ej('📚', 'Resuelve los problemas:',
     problema('Una caja de zapatos mide <b>30 cm</b> de largo, <b>20 cm</b> de ancho y <b>10 cm</b> de alto. ¿Cuál es su volumen?', 'a') +
     problema('Un ladrillo mide <b>24 cm</b> × <b>12 cm</b> × <b>6 cm</b>. ¿Qué volumen ocupa?', 'b'))
# extras
assert 7 * 3 * 2 == 42 and 9 * 4 * 5 == 180 and D('2.5') * 4 * 10 == 100
F.resp('180', '100')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'7 cm × 3 cm × 2 cm → V = {ok("42", 50)} cm³')) +
        grid([f'9 cm × 4 cm × 5 cm → V = {cj(w=70)} cm³', f'2,5 m × 4 m × 10 m → V = {cj(w=70)} m³'], 2))
assert 6 * 5 * 3 == 90
F.resp('90')
F.extra('🧊', 'Resuelve el problema:',
        problema('¿Cuántos cubitos de 1 cm³ caben, como máximo, en una caja de <b>6 cm</b> de largo, <b>5 cm</b> de ancho y <b>3 cm</b> de alto?'))

# ───────── ficha 2 ─────────
F = T.ficha(2, 'Volumen del prisma', '📐', NIV[2], 'volumen de cualquier prisma: área de la base × altura; prismas triangulares y de base regular')
assert 6 * 4 // 2 == 12 and 12 * 10 == 120
F.recuerda('El volumen de <b>cualquier prisma</b> es: <b>V = área de la base × altura</b>.',
           'Ejemplo: la base es un triángulo de 6 cm de base y 4 cm de altura → área = 6 × 4 : 2 = 12 cm². '
           'Si el prisma mide 10 cm → <span class="rec-ej">V = 12 × 10 = 120 cm³</span>')
filas = [('25 cm²', '8 cm', 'cm³', D(25) * 8), ('42 m²', '3 m', 'm³', D(42) * 3), ('12,5 dm²', '6 dm', 'dm³', D('12.5') * 6), ('9 cm²', '2,5 cm', 'cm³', 9 * D('2.5'))]
assert [f[3] for f in filas] == [200, 126, 75, D('22.5')]
F.resp('200', '126', '75', '22,5')
F.ej('📋', 'Completa la tabla:', tabla(['Área de la base', 'Altura', 'Volumen'], [[a, h, f'{cj(w=70)} {u}'] for a, h, u, _ in filas]))
tri = [(3, 4, 10, 60), (5, 6, 12, 180), (8, 6, 4, 96)]
for a, b, l, v in tri:
    assert D(a) * b / 2 * l == v
F.resp('60', '180', '96')
F.ej('⛺', 'La base de estos prismas es un triángulo rectángulo. Calcula su volumen:',
     figs([(prisma_tri(27, 36, 90, '3 cm', '4 cm', '10 cm', color=0, k=0.85), f'V = {cj(w=70)} cm³'),
           (prisma_tri(45, 54, 108, '5 cm', '6 cm', '12 cm', color=2, k=0.85), f'V = {cj(w=70)} cm³'),
           (prisma_tri(72, 54, 36, '8 cm', '6 cm', '4 cm', color=1, k=0.85), f'V = {cj(w=70)} cm³')]))
assert D(36) * D('5.2') / 2 == D('93.6') and D('93.6') * 10 == 936
assert D(50) * D('6.9') / 2 == D('172.5') and D('172.5') * 4 == 690
F.resp('93,6', '936', '172,5', '690')
F.ej('🐝', 'Prismas con base de polígono regular (área de la base = perímetro × apotema : 2). Calcula:',
     tabla(['Base del prisma', 'Altura', 'Área base', 'Volumen'],
           [['Hexágono: lado 6 cm, apotema 5,2 cm', '10 cm', nw(f'{cj(w=70)} cm²'), nw(f'{cj(w=80)} cm³')],
            ['Pentágono: lado 10 cm, apotema 6,9 cm', '4 cm', nw(f'{cj(w=70)} cm²'), nw(f'{cj(w=80)} cm³')]], cls='izq'))
assert D(2) * D('1.5') / 2 == D('1.5') and D('1.5') * 3 == D('4.5')
assert D(3) * D('0.5') / 2 == D('0.75') and D('0.75') * 2 == D('1.5')
F.resp('4,5')
F.ej('🏕️', 'Resuelve los problemas:',
     problema('Una tienda de campaña tiene forma de prisma triangular. El triángulo de la entrada mide <b>2 m</b> de base y <b>1,5 m</b> de altura, y la tienda mide <b>3 m</b> de largo. ¿Cuánto aire cabe dentro?', 'a') +
     problema('Una rampa de hormigón es un prisma triangular. Su lado es un triángulo rectángulo de <b>3 m</b> de largo y <b>0,5 m</b> de alto, y la rampa mide <b>2 m</b> de ancho. ¿Cuántos m³ de hormigón tiene?', 'b'))
# extras
assert 16 * 5 == 80 and 35 * 4 == 140 and D('7.5') * 6 == 45
F.resp('140', '45')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Área de la base 16 cm², altura 5 cm → V = 16 × 5 = {ok("80", 50)} cm³')) +
        grid([f'Área de la base 35 cm², altura 4 cm → V = {cj(w=70)} cm³', f'Área de la base 7,5 cm², altura 6 cm → V = {cj(w=70)} cm³'], 1))
assert 150 // 30 == 5 and 360 // 45 == 8 and 91 // 13 == 7
F.extra('🔍', 'Ahora sabes el volumen. Halla la altura del prisma como en el modelo:',
        mira(fila(f'V = 150 cm³, área de la base 30 cm² → altura = 150 : 30 = {ok("5", 40)} cm')) +
        grid([f'V = 360 cm³, área de la base 45 cm² → altura = {cj(w=60)} cm', f'V = 91 cm³, área de la base 13 cm² → altura = {cj(w=60)} cm'], 1))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'Volumen del cilindro', '🥫', NIV[2], 'volumen del cilindro: V = π × r × r × h, con π = 3,14')
assert Vc(2, 5) == D('62.80')
F.recuerda('El cilindro también es «base × altura»: la base es un círculo, así que <b>V = π × r × r × h</b> (π = 3,14).',
           'Ejemplo: r = 2 cm, h = 5 cm → <span class="rec-ej">V = 3,14 × 2 × 2 × 5 = 62,8 cm³</span>')
cs = [(3, 10), (5, 4), (10, 2)]
assert [Vc(r, h) for r, h in cs] == [D('282.60'), D('314.00'), D('628.00')]
F.resp('282,6', '314', '628')
F.ej('🧮', 'Calcula el volumen de cada cilindro:',
     figs([(cilindro(24, 80, '3 cm', '10 cm', color=2), f'V = {cj(w=90)} cm³'),
           (cilindro(40, 32, '5 cm', '4 cm', color=5), f'V = {cj(w=90)} cm³'),
           (cilindro(80, 16, '10 cm', '2 cm', color=4), f'V = {cj(w=90)} cm³')]))
filas = [('', '8 cm', '5 cm', Vc(4, 5)), ('', '2 cm', '7 cm', Vc(1, 7)), ('6 cm', '', '0,5 cm', Vc(6, D('0.5'))), ('2 cm', '', '1,5 cm', Vc(2, D('1.5')))]
assert [f[3] for f in filas] == [D('251.20'), D('21.98'), D('56.520'), D('18.840')]
F.resp('251,2', '21,98', '56,52', '18,84')
F.ej('📋', 'Completa la tabla. Si te dan el diámetro, halla antes el radio:',
     tabla(['Radio', 'Diámetro', 'Altura', 'Volumen'], [[r, d, h, f'{cj(w=80)} cm³'] for r, d, h, _ in filas]))
assert Vc(5, 12) == D('942.00') and Vc(2, 3) == D('37.68')
F.resp('942', '37,68')
F.ej('🫙', 'Resuelve los problemas:',
     problema('Un bote de garbanzos tiene <b>5 cm</b> de radio y <b>12 cm</b> de altura. ¿Cuál es su volumen?', 'a') +
     problema('Un depósito cilíndrico de agua mide <b>4 m</b> de diámetro y <b>3 m</b> de altura. ¿Cuál es su volumen?', 'b'))
assert Vc(5, 13) == D('1020.50') and 10 ** 3 == 1000 and Vc(5, 13) > 1000
F.resp('1.020,5')
F.ej('🤔', '¿Qué recipiente tiene más volumen? Calcula y rodea el mayor:',
     figs([(caja(90, 90, 90, '10 cm', '10 cm', '10 cm', color=3), f'Cubo: V = {cj(w=90)} cm³'),
           (cilindro(45, 117, '5 cm', '13 cm', color=0), f'Cilindro: V = {cj(w=90)} cm³')]))
# extras
assert Vc(4, 3) == D('150.72') and Vc(3, 4) == D('113.04') and Vc(10, 10) == D('3140.00')
F.resp('113,04', '3.140')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'r = 4 cm, h = 3 cm → V = 3,14 × 16 × 3 = {ok("150,72", 80)} cm³')) +
        grid([nw(f'r = 3 cm, h = 4 cm → V = {cj(w=80)} cm³'), nw(f'd = 20 cm, h = 10 cm → V = {cj(w=80)} cm³')], 2))
assert Vc(D('0.5'), 6) == D('4.7100')
F.resp('4,71')
F.extra('🪵', 'Resuelve el problema:',
        problema('Un tronco de árbol tiene forma de cilindro de <b>0,5 m</b> de radio y <b>6 m</b> de largo. ¿Qué volumen de madera tiene?'))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Volumen y capacidad', '💧', NIV[2], 'relación entre volumen y capacidad: 1 dm³ = 1 L, 1 cm³ = 1 mL, 1 m³ = 1.000 L')
assert 20 * 10 * 5 == 1000
F.recuerda('<b>1 dm³ = 1 L</b> &nbsp;·&nbsp; <b>1 cm³ = 1 mL</b> &nbsp;·&nbsp; <b>1 m³ = 1.000 L</b>',
           'Ejemplo: una caja de 20 cm × 10 cm × 5 cm → <span class="rec-ej">1.000 cm³ = 1 dm³ = 1 L</span>')
conv = [('2.500 cm³', 'L', '2,5'), ('4 m³', 'L', '4.000'), ('0,75 dm³', 'mL', '750'), ('0,6 m³', 'L', '600'), ('45 L', 'm³', '0,045'), ('8.000 L', 'm³', '8')]
assert D(2500) / 1000 == D('2.5') and 4 * 1000 == 4000 and D('0.75') * 1000 == 750 and D('0.6') * 1000 == 600 and D(45) / 1000 == D('0.045') and 8000 / 1000 == 8
F.resp('2,5', '4.000', '750', '600', '0,045')
F.ej('🔄', 'Completa:', grid([f'{a} = {cj(w=80)} {u}' for a, u, _ in conv], 3))
cajas = [(60, 30, 40), (25, 20, 10), (50, 40, 35)]
vv = [a * b * c for a, b, c in cajas]
assert vv == [72000, 5000, 70000]
F.resp('72.000', '72', '5.000', '70.000', '70')
F.ej('🐠', 'Calcula el volumen de cada recipiente y cuántos litros caben:',
     tabla(['Recipiente', 'Medidas', 'Volumen', 'Capacidad'],
           [['Acuario', '60 cm × 30 cm × 40 cm', f'{cj(w=90)} cm³', f'{cj(w=60)} L'],
            ['Caja de cartón', '25 cm × 20 cm × 10 cm', f'{cj(w=90)} cm³', f'{cj(w=60)} L'],
            ['Cubo de basura', '50 cm × 40 cm × 35 cm', f'{cj(w=90)} cm³', f'{cj(w=60)} L']], cls='izq'))
assert Vc(10, 6) == D('1884.00') and 10 * 10 * 20 == 2000 and D('1.884') < D('1.9') < 2
F.resp('1,884')
F.ej('🥤', 'Calcula la capacidad en litros de cada recipiente y rodea el que tiene <b>más</b> capacidad:',
     figs([(caja(70, 70, 140, '10 cm', '10 cm', '20 cm', color=2), f'A: {cj(w=90)} L'),
           (cilindro(80, 48, '10 cm', '6 cm', color=0), f'B: {cj(w=90)} L'),
           ('<div style="font-size:48px;line-height:1;font-family:Apple Color Emoji,sans-serif">🧃</div><div>Brik de 1,9 L</div>', 'C')]))
assert Vc(1, 2) == D('6.28') and D('6.28') * 1000 == 6280
assert 2 * D('1.5') * 1 == 3 and 3000 / 50 == 60
F.resp('6,28', '6.280', '3.000')
F.ej('🚰', 'Resuelve los problemas:',
     problema('Un depósito cilíndrico tiene <b>1 m</b> de radio y <b>2 m</b> de altura. ¿Cuántos litros de agua caben?', 'a') +
     problema('Un depósito con forma de ortoedro mide <b>2 m</b> × <b>1,5 m</b> × <b>1 m</b>. Un grifo echa <b>50 litros</b> por minuto. ¿Cuántos minutos tarda en llenarlo?', 'b'))
# extras
assert D('3.5') * 1000 == 3500 and D('0.8') * 1000 == 800 and D(1250) / 1000 == D('1.25')
F.resp('800', '1,25')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'3,5 m³ = 3,5 × 1.000 = {ok("3.500", 70)} L')) +
        grid([f'0,8 m³ = {cj(w=80)} L', f'1.250 cm³ = {cj(w=80)} L'], 2))
assert 40 * 25 * 30 == 30000 and D(30) * 3 / 4 == D('22.5')
F.resp('30 L', '22,5')
F.extra('🐟', 'Resuelve el problema:',
        problema('Una pecera mide <b>40 cm</b> × <b>25 cm</b> × <b>30 cm</b>. ¿Cuántos litros caben? Si la llenamos solo hasta los <b>3/4</b>, ¿cuántos litros echamos?'))

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Problemas de cajas y depósitos', '🚚', NIV[3], 'problemas de varios pasos: cuántas cajas caben, nivel del agua, volumen libre y tiempo de llenado')
assert (10 // 2) * (6 // 2) * (4 // 2) == 30
F.recuerda('Para saber <b>cuántas cajas caben</b>, mira cuántas caben a lo largo, a lo ancho y a lo alto, y <b>multiplica</b>.',
           'Ejemplo: cubos de 2 cm en una caja de 10 × 6 × 4 cm → <span class="rec-ej">5 × 3 × 2 = 30 cubos</span>')
cab = [((30, 20, 15), 5, 72), ((200, 120, 100), (40, 30, 20), 100)]
assert (30 // 5) * (20 // 5) * (15 // 5) == 72 and (200 // 40) * (120 // 30) * (100 // 20) == 100
F.resp('72', '100')
F.ej('📦', '¿Cuántas caben? Calcula como en el Recuerda:',
     fila('<b>a)</b> Cubos de 5 cm de arista en una caja de 30 cm × 20 cm × 15 cm:') +
     fila(nw(f'&nbsp;&nbsp;&nbsp;&nbsp;{cj(w=50)} × {cj(w=50)} × {cj(w=50)} = {cj(w=70)} cubos')) +
     fila('<b>b)</b> Cajas de 40 cm × 30 cm × 20 cm en un contenedor de 2 m × 1,2 m × 1 m (pasa antes a cm):') +
     fila(nw(f'&nbsp;&nbsp;&nbsp;&nbsp;{cj(w=50)} × {cj(w=50)} × {cj(w=50)} = {cj(w=70)} cajas')))
assert 50 * 30 == 1500 and 6000 / 1500 == 4
assert 10 * 5 * D('1.5') == 75 and 75 * 1000 == 75000
F.resp('75.000')
F.ej('🏊', 'Resuelve los problemas:',
     problema('Un acuario tiene una base de <b>50 cm</b> × <b>30 cm</b>. Echamos <b>6 litros</b> de agua. ¿Cuántos centímetros sube el agua? (Pasa los litros a cm³.)', 'a') +
     problema('Una piscina mide <b>10 m</b> de largo y <b>5 m</b> de ancho, y se llena hasta <b>1,5 m</b> de altura. ¿Cuántos litros de agua tiene?', 'b'))
lata = Vc(4, 12)
assert lata == D('602.88') and 6 * lata == D('3617.28') and 40 * 30 * 20 - 6 * lata == D('20382.72')
assert Do(2, 1, '0.5') + Do(2, '0.5', '0.5') == D('1.5') and D('1.5') * 80 == 120
F.resp('20.382,72', '120')
F.ej('🥫', 'Resuelve los problemas:',
     problema('En una caja de <b>40 cm</b> × <b>30 cm</b> × <b>20 cm</b> metemos <b>6 latas</b> cilíndricas de <b>4 cm</b> de radio y <b>12 cm</b> de altura. ¿Cuántos cm³ de la caja quedan libres?', 'a') +
     problema('Una escalera de hormigón tiene dos bloques: uno de 2 m × 1 m × 0,5 m y, encima, otro de 2 m × 0,5 m × 0,5 m. El hormigón cuesta <b>80 €</b> el m³. ¿Cuánto cuesta el hormigón?', 'b'))
dep = Vc(1, D('1.5'))
assert dep == D('4.710') and dep * 1000 == 4710 and 4710 / 30 == 157 and 157 == 2 * 60 + 37
F.resp('4.710', '157')
F.ej('⏱️', 'Resuelve el problema:',
     problema('Un depósito cilíndrico de <b>1 m</b> de radio y <b>1,5 m</b> de altura está vacío. Una bomba echa <b>30 litros</b> por minuto. ¿Cuántos minutos tarda en llenarse? ¿Cuántas horas y minutos son?'))
# extras
assert (40 // 10) * (30 // 10) * (20 // 10) == 24 and (12 // 3) * (12 // 3) * (9 // 3) == 48 and (20 // 4) * (16 // 4) * (8 // 4) == 40
F.resp('48', '40 cubos')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Cubos de 10 cm en una caja de 40 × 30 × 20 cm → 4 × 3 × 2 = {ok("24", 50)} cubos')) +
        fila(f'Cubos de 3 cm en una caja de 12 × 12 × 9 cm → {cj(w=70)} cubos') +
        fila(f'Cubos de 4 cm en una caja de 20 × 16 × 8 cm → {cj(w=70)} cubos'))
assert D('62.8') / (PI * 4) == 5 and D(471) / (PI * 25) == 6 and D(2512) / (PI * 100) == 8
F.extra('🥛', 'Echamos agua en un vaso cilíndrico. ¿Hasta qué altura llega? (altura = volumen : área de la base)',
        mira(fila(f'r = 2 cm, 62,8 mL = 62,8 cm³ → área de la base = 3,14 × 4 = 12,56 cm² → altura = 62,8 : 12,56 = {ok("5", 40)} cm')) +
        fila(f'r = 5 cm, 471 mL → altura = {cj(w=60)} cm') + fila(f'r = 10 cm, 2.512 mL → altura = {cj(w=60)} cm'))

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de volumen de ortoedro, cubo, prisma y cilindro, y relación con los litros')
F.ej('🎯', 'Verdadero o falso:',
     vf([('En un cubo de 1 dm de arista cabe 1 litro.', True),
         ('Si duplicamos la arista de un cubo, su volumen también se duplica.', False),
         ('1 m³ son 100 litros.', False),
         ('El volumen de un cilindro es π × r × r × h.', True),
         ('Un prisma y un cilindro con la misma área de la base y la misma altura tienen el mismo volumen.', True)]))
assert 15 * 8 * 6 == 720 and D(4) * 9 / 2 * 10 == 180 and Vc(3, 8) == D('226.08')
F.resp('720', '180', '226,08')
F.ej('📐', 'Calcula el volumen de cada cuerpo:',
     figs([(caja(120, 64, 48, '15 cm', '8 cm', '6 cm', color=3), f'V = {cj(w=90)} cm³'),
           (prisma_tri(36, 81, 90, '4 cm', '9 cm', '10 cm', color=4, k=0.85), f'V = {cj(w=90)} cm³'),
           (cilindro(42, 112, '3 cm', '8 cm', color=1), f'V = {cj(w=90)} cm³')]))
cu = [('20 cm', 'cm³', 8000, '8'), ('5 dm', 'dm³', 125, '125'), ('1 m', 'm³', 1, '1.000')]
assert 20 ** 3 == 8000 and 5 ** 3 == 125
F.resp('8.000', '1.000')
F.ej('🎲', 'Completa la tabla de estos cubos:',
     tabla(['Arista', 'Volumen', 'Capacidad'], [[a, f'{cj(w=80)} {u}', f'{cj(w=80)} L'] for a, u, _, _ in cu]))
assert 12 * 6 * D('1.5') == 108 and 108 * 1000 == 108000 and 108000 / 200 == 540 and 540 / 60 == 9
assert Vc(D('0.5'), D('1.2')) == D('0.94200') and D('0.942') * 1000 == 942
F.resp('108.000', '540', '942')
F.ej('🏊', 'Resuelve los problemas:',
     problema('Una piscina mide <b>12 m</b> × <b>6 m</b> y tiene <b>1,5 m</b> de profundidad. Se llena con una manguera que echa <b>200 litros</b> por minuto. ¿Cuántas horas tarda en llenarse?', 'a') +
     problema('Un bidón cilíndrico mide <b>1 m</b> de diámetro y <b>1,2 m</b> de altura. ¿Cuántos litros caben?', 'b'))
# extras
assert 5 * 5 * 5 == 125 and 2 * 2 * 2 * 125 == 1000
assert Vc(1, 10) == D('31.40') and Vc(2, 10) == D('125.60')
F.resp('31,4', '125,6')
F.extra('🧩', 'Completa como en el modelo y fíjate en lo que pasa al duplicar el radio:',
        mira(fila(f'r = 3 cm, h = 10 cm → V = 3,14 × 9 × 10 = {ok("282,6", 70)} cm³')) +
        grid([f'r = 1 cm, h = 10 cm → V = {cj(w=80)} cm³', f'r = 2 cm, h = 10 cm → V = {cj(w=80)} cm³'], 2) +
        fila(f'Al duplicar el radio, el volumen se multiplica por {cj(w=50)}'))
assert Vc(3, 10) == D('282.60')
assert 4 * 3 * 2 == 24 and 24 * 1000 == 24000
F.resp('24.000')
F.extra('🚚', 'Resuelve el problema:',
        problema('Un camión cisterna tiene un depósito con forma de ortoedro de <b>4 m</b> × <b>3 m</b> × <b>2 m</b>. ¿Cuántos litros de leche puede transportar?'))

if __name__ == '__main__':
    main(T)
