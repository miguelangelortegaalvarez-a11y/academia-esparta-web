import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from _geo6_util import *
from decimal import Decimal as D

PI = D('3.14')
T = Tema('geometria', 'cuerpos-euler-y-areas', 'Cuerpos: Euler y áreas', 'Cuerpos: Euler y áreas', 'GEOMETRIA', 'Geometría')


def figs(items):
    return '<div class="fig">' + ''.join(f'<div>{s}<div>{tx}</div></div>' for s, tx in items) + '</div>'


def pills(*ops):
    return '<span class="pills">' + ''.join(f'<span class="pv">{o}</span>' for o in ops) + '</span>'


def euler(c, v, a):
    return c + v == a + 2


def prisma(n):
    return n + 2, 2 * n, 3 * n


def piramide(n):
    return n + 1, n + 1, 2 * n


def AL_cil(r, h):
    return 2 * PI * D(str(r)) * D(str(h))


def AB_cil(r):
    return PI * D(str(r)) * D(str(r))


# ───────── ficha 1 ─────────
F = T.ficha(1, 'Caras, vértices y aristas', '🧊', NIV[1], 'poliedros y cuerpos redondos; contar caras, vértices y aristas de prismas y pirámides')
assert prisma(5) == (7, 10, 15)
F.recuerda('Un <b>poliedro</b> es un cuerpo cuyas caras son todas <b>polígonos</b> (prismas, pirámides…). Los <b>cuerpos redondos</b> tienen alguna superficie curva (cilindro, cono, esfera).',
           'Las <b>aristas</b> son los lados donde se juntan dos caras y los <b>vértices</b>, las esquinas. '
           'Ejemplo: <span class="rec-ej">prisma pentagonal → 7 caras, 10 vértices, 15 aristas</span>')
cuerpos = [('cono-naranja', 'R'), ('cubo-morado', 'P'), ('esfera-azul', 'R'), ('piramide-verde', 'P'), ('cilindro-rojo', 'R'), ('prisma-amarillo', 'P')]
F.ej('🔎', 'Rodea <b>P</b> si es un poliedro o <b>R</b> si es un cuerpo redondo:',
     '<div class="fig">' + ''.join(f'<div>{img(n, 84)}<div>{pills("P", "R")}</div></div>' for n, _ in cuerpos) + '</div>')
assert prisma(4) == (6, 8, 12) and piramide(4) == (5, 5, 8)
F.resp('12')
F.ej('✋', 'Cuenta y completa la tabla (no olvides las caras, vértices y aristas que no se ven):',
     '<div style="display:flex;gap:22px;align-items:center;justify-content:center">'
     + tabla(['Cuerpo', 'Caras', 'Vértices', 'Aristas'],
             [[f'<div style="display:flex;align-items:center;gap:8px">{img(n, 54)}<span>{nm}</span></div>', '', '', '']
              for n, nm in [('cubo-azul', 'Cubo'), ('prisma-verde', 'Ortoedro'), ('piramide-rojo', 'Pirámide de base cuadrada')]], cls='izq')
     + '</div>')
F.estilo('.tb.izq td:first-child{min-width:250px}')
assert prisma(3) == (5, 6, 9) and prisma(6) == (8, 12, 18) and piramide(3) == (4, 4, 6) and piramide(6) == (7, 7, 12)
F.resp('18')
F.ej('📐', 'Completa. Piensa: un <b>prisma</b> tiene 2 bases y tantas caras laterales como lados tiene la base; una <b>pirámide</b> tiene 1 base.',
     tabla(['Cuerpo', 'Caras', 'Vértices', 'Aristas'],
           [['Prisma triangular', '', '', ''], ['Prisma hexagonal', '', '', ''], ['Pirámide triangular', '', '', ''], ['Pirámide hexagonal', '', '', '']], cls='izq'))
F.ej('🎯', 'Verdadero o falso:',
     vf([('El cilindro tiene dos bases que son círculos.', True),
         ('Todas las caras de un poliedro son polígonos.', True),
         ('La esfera tiene un vértice.', False),
         ('Un cubo tiene 8 aristas.', False),
         ('El cono tiene una sola base.', True)]))
# extras
assert prisma(10)[0] - 2 == 10 and piramide(7)[0] - 1 == 7 and prisma(6)[0] - 2 == 6
F.extra('🔢', '¿Cuántas caras laterales tiene? Completa como en el modelo:',
        mira(fila(f'Prisma decagonal → {ok("10", 40)} caras laterales')) +
        grid([f'Pirámide heptagonal → {cj(w=44)}', f'Prisma hexagonal → {cj(w=44)}'], 2))
assert piramide(5) == (6, 6, 10) and piramide(8) == (9, 9, 16) and prisma(8) == (10, 16, 24)
F.resp('16', '24')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Pirámide pentagonal → caras {ok("6", 40)} vértices {ok("6", 40)} aristas {ok("10", 40)}')) +
        fila(f'Pirámide octogonal → caras {cj(w=50)} vértices {cj(w=50)} aristas {cj(w=50)}') +
        fila(f'Prisma octogonal → caras {cj(w=50)} vértices {cj(w=50)} aristas {cj(w=50)}'))
F.extra('🕵️', '¿Qué cuerpo soy? Escribe su nombre:',
        mira(fila(f'Tengo 2 bases que son pentágonos y 5 caras rectangulares → {ok("prisma pentagonal", 170)}')) +
        grid([f'Tengo 6 caras cuadradas iguales. → {ln(140)}',
              f'Tengo una base que es un círculo y un vértice. → {ln(140)}',
              f'No tengo ni caras planas ni vértices. → {ln(140)}',
              f'Tengo 4 caras que son triángulos y 4 vértices. → {ln(140)}'], 1))

# ───────── ficha 2 ─────────
F = T.ficha(2, 'La fórmula de Euler', '🧮', NIV[2], 'comprobar la fórmula de Euler C + V = A + 2 en poliedros y usarla para hallar el dato que falta')
assert euler(*piramide(5))
F.recuerda('En todo poliedro (sin huecos) se cumple la <b>fórmula de Euler</b>: <b>Caras + Vértices = Aristas + 2</b> &nbsp;(C + V = A + 2).',
           'Ejemplo: pirámide pentagonal → C = 6, V = 6, A = 10 → <span class="rec-ej">6 + 6 = 12 y 10 + 2 = 12 ✓</span>')
filas = [('Cubo', 6, 8, 12), ('Prisma triangular', 5, 6, 9), ('Pirámide hexagonal', 7, 7, 12), ('Octaedro', 8, 6, 12), ('Prisma octogonal', 10, 16, 24)]
for _, c, v, a in filas:
    assert euler(c, v, a)
F.resp('11', '14', '26')
F.ej('✅', 'Comprueba la fórmula de Euler en cada poliedro:',
     tabla(['Poliedro', 'C', 'V', 'A', 'C + V', 'A + 2'], [[n, c, v, a, '', ''] for n, c, v, a in filas], cls='izq'))
falta = [('?', 10, 15, 7), (13, '?', 33, 22), (10, 9, '?', 17), (20, 12, '?', 30), ('?', 4, 6, 4)]
for c, v, a, r in falta:
    cc, vv, aa = [r if x == '?' else x for x in (c, v, a)]
    assert euler(cc, vv, aa)
F.resp('22', '17', '30')
F.ej('🔍', 'Usa la fórmula de Euler para hallar el dato que falta:',
     tabla(['Caras', 'Vértices', 'Aristas'], [['' if x == '?' else x for x in (c, v, a)] for c, v, a, _ in falta]))
existe = [(6, 6, 10), (8, 8, 12), (10, 10, 19), (9, 12, 19)]
assert [euler(*e) for e in existe] == [True, False, False, True]
F.ej('🤔', '¿Puede existir un poliedro así? Rodea <b>Sí</b> o <b>No</b>:',
     '<div class="vf">' + ''.join(f'<div class="vf-it"><span>{c} caras, {v} vértices y {a} aristas</span>{pills("Sí", "No")}</div>' for c, v, a in existe) + '</div>')
assert 32 + 60 - 2 == 90 and 16 + 2 - 10 == 8
F.resp('90')
F.ej('⚽', 'Resuelve los problemas:',
     problema('El balón de fútbol clásico tiene forma de poliedro con <b>32 caras</b> y <b>60 vértices</b>. ¿Cuántas aristas tiene?', 'a') +
     problema('Un poliedro tiene <b>16 aristas</b> y <b>10 vértices</b>. ¿Cuántas caras tiene?', 'b'))
# extras
assert prisma(7) == (9, 14, 21) and piramide(7) == (8, 8, 14) and prisma(10) == (12, 20, 30)
F.resp('14')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Prisma heptagonal: C = 9, V = 14 → A = 9 + 14 − 2 = {ok("21", 50)}')) +
        fila(f'Pirámide heptagonal: C = 8, V = 8 → A = {cj()}') +
        fila(f'Prisma decagonal: C = 12, V = 20 → A = {cj()}'))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'Desarrollos planos', '✂️', NIV[2], 'reconocer el desarrollo plano de cubo, cilindro, prisma y pirámide, y medir sus piezas')
F.recuerda('El <b>desarrollo plano</b> es la figura que sale al «abrir» un cuerpo y extenderlo sobre la mesa.',
           'Cubo → 6 cuadrados · Ortoedro → 6 rectángulos (iguales de dos en dos) · Cilindro → 2 círculos y 1 rectángulo · Pirámide → la base y triángulos.')
F.ej('🗺️', 'Escribe de qué cuerpo es cada desarrollo:',
     figs([(red_piramide(40, 3), 'A) ' + ln(120)), (red_cilindro(20, 120, 56, 0), 'B) ' + ln(120)),
           (red_prisma_tri(34, 70, 1), 'C) ' + ln(120)), (red_cubo([(0, 0), (1, 0), (2, 0), (1, 1), (1, 2), (1, 3)], 26, 2), 'D) ' + ln(120))]))
redes = [[(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)], [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],
         [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1)], [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)]]
F.ej('🎲', '¿Con cuál de estos desarrollos se puede construir un cubo? Rodea <b>Sí</b> o <b>No</b>:',
     figs([(red_cubo(r, 28, (i + 3) % 6), f'{"ABCD"[i]}) {pills("Sí", "No")}') for i, r in enumerate(redes)]))
# 3 ortoedro 6 × 4 × 3
a1, a2, a3 = 6 * 3, 6 * 4, 4 * 3
assert (a1, a2, a3) == (18, 24, 12) and 2 * (a1 + a2 + a3) == 108
F.resp('18', '36', '48', '108')
F.ej('📦', 'Esta caja mide 6 cm de largo, 4 cm de ancho y 3 cm de alto. Su desarrollo tiene 6 rectángulos. Completa:',
     '<div style="display:flex;gap:18px;align-items:center;justify-content:center"><div style="flex:none">' + caja(108, 72, 54, '6 cm', '4 cm', '3 cm', color=4) + '</div>' +
     tabla(['Caras', 'Medidas', 'Una cara', 'Las dos'],
           [['Delante y detrás', '6 × 3', '', ''], ['Arriba y abajo', '6 × 4', '', ''], ['Izquierda y derecha', '4 × 3', '', '']], cls='izq') + '</div>'
     + f'<div class="fl cen" style="margin-top:6px">Área de todo el desarrollo = {cj(w=80)} cm²</div>')
# 4 cilindro
assert 2 * PI * 2 == D('12.56')
F.resp('12,56')
F.ej('🥫', 'Este es el desarrollo del cilindro. El largo del rectángulo es la longitud de la circunferencia de la base. Completa:',
     '<div style="display:flex;gap:40px;align-items:center;justify-content:center">' + cilindro(36, 90, 'r = 2 cm', 'h = 5 cm', color=0) +
     red_cilindro(26, 163, 64, 0, lw='largo ?', lh='ancho ?') +
     '<div>' + fila(nw(f'Largo = {cj(w=80)} cm')) + fila(nw(f'Ancho = {cj(w=80)} cm')) + '</div></div>')
# extras
assert 6 * 3 * 3 == 54 and 6 * 25 == 150 and 6 * 49 == 294
F.resp('150', '294')
F.extra('🧩', 'El desarrollo de un cubo son 6 cuadrados iguales. Completa como en el modelo:',
        mira(fila(f'Arista 3 cm → 6 × 3 × 3 = {ok("54", 50)} cm²')) +
        grid([f'Arista 5 cm → {cj(w=80)} cm²', f'Arista 7 cm → {cj(w=80)} cm²'], 2))
assert 2 * PI * 1 == D('6.28') and D('6.28') * 4 == D('25.12')
assert 2 * PI * 3 == D('18.84') and D('18.84') * 10 == D('188.4') and 2 * PI * 5 == D('31.40') and D('31.4') * 2 == D('62.8')
F.resp('18,84', '188,4', '31,4', '62,8')
F.extra('🧻', 'Calcula el largo y el área del rectángulo del desarrollo de cada cilindro:',
        mira(fila(f'r = 1 cm, h = 4 cm → largo = 2 × 3,14 × 1 = {ok("6,28", 60)} cm → área = 6,28 × 4 = {ok("25,12", 70)} cm²')) +
        fila(f'r = 3 cm, h = 10 cm → largo = {cj(w=80)} cm → área = {cj(w=80)} cm²') +
        fila(f'r = 5 cm, h = 2 cm → largo = {cj(w=80)} cm → área = {cj(w=80)} cm²'))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Área de los prismas', '📦', NIV[2], 'área lateral y área total de prismas: ortoedro, cubo y prisma triangular')
assert 4 * 4 * 10 == 160 and 160 + 2 * 16 == 192
F.recuerda('<b>Área lateral</b> = suma de las caras laterales = <b>perímetro de la base × altura</b>.',
           '<b>Área total</b> = área lateral + 2 × área de la base. &nbsp;Ejemplo: base cuadrada de 4 cm y altura 10 cm → '
           '<span class="rec-ej">AL = 16 × 10 = 160 cm² · AT = 160 + 2 × 16 = 192 cm²</span>')


def orto(l, w, h):
    P_ = 2 * (l + w)
    return P_ * h, P_ * h + 2 * l * w


assert orto(6, 4, 5) == (100, 148) and orto(8, 5, 3) == (78, 158) and orto(10, 10, 7) == (280, 480)
F.resp('100', '148', '78', '158', '280', '480')
F.ej('📦', 'Calcula el área lateral y el área total de cada caja (la altura es la medida vertical):',
     figs([(caja(84, 56, 70, '6 cm', '4 cm', '5 cm', color=2), f'AL = {cj(w=70)} cm²<br>AT = {cj(w=70)} cm²'),
           (caja(104, 65, 39, '8 cm', '5 cm', '3 cm', color=1), f'AL = {cj(w=70)} cm²<br>AT = {cj(w=70)} cm²'),
           (caja(80, 80, 56, '10 cm', '10 cm', '7 cm', color=5), f'AL = {cj(w=70)} cm²<br>AT = {cj(w=70)} cm²')]))
cub = [(D(3), 9, 54), (D(6), 36, 216), (D(10), 100, 600), (D('1.5'), D('2.25'), D('13.5'))]
for a_, c_, t_ in cub:
    assert a_ * a_ == c_ and 6 * a_ * a_ == t_
F.resp('54', '36', '216', '600', '2,25', '13,5')
F.ej('🎲', 'Un cubo tiene 6 caras cuadradas iguales. Completa la tabla:',
     tabla(['Arista', 'Área de una cara', 'Área total'], [[f'{num(a_)} cm', '', ''] for a_, _, _ in cub]))
assert 3 + 4 + 5 == 12 and 12 * 10 == 120 and 3 * 4 // 2 == 6 and 120 + 12 == 132
F.resp('120', '132')
F.ej('⛺', 'La base de este prisma es un triángulo rectángulo (la altura del prisma es el largo, 10 cm). Calcula:',
     '<div style="display:flex;gap:30px;align-items:center;justify-content:center">' +
     prisma_tri(48, 64, 160, '3 cm', '4 cm', '10 cm', '5 cm', color=0, k=1) +
     '<div>' + fila(f'Perímetro de la base = {cj(w=70)} cm') + fila(f'Área lateral = {cj(w=80)} cm²') +
     fila(f'Área de la base = {cj(w=70)} cm²') + fila(f'Área total = {cj(w=80)} cm²') + '</div></div>')
assert (60 + 40) * 12 == 1200 and 1200 + 600 == 1800
assert 18 * 3 == 54 and D(54) - 2 - D('1.5') == D('50.5')
F.resp('1.800', '50,5')
F.ej('🖌️', 'Resuelve los problemas:',
     problema('Queremos forrar por fuera una caja <b>sin tapa</b> de 30 cm de largo, 20 cm de ancho y 12 cm de alto. ¿Cuántos cm² de papel necesitamos?', 'a') +
     problema('Vamos a pintar las 4 paredes de una habitación de 5 m de largo, 4 m de ancho y 3 m de alto. La puerta ocupa 2 m² y la ventana 1,5 m², que no se pintan. ¿Cuántos m² hay que pintar?', 'b'))
# extras
assert D(24) * D('3.46') / 2 == D('41.52') and 24 * 10 == 240 and 240 + 2 * D('41.52') == D('323.04')
assert D(30) * D('4.1') / 2 == D('61.5') and 30 * 10 == 300 and 300 + 2 * D('61.5') == D('423')
F.resp('61,5', '300', '423')
F.extra('🧩', 'Prismas de base regular. El área de la base es perímetro × apotema : 2. Completa como en el modelo:',
        mira(fila('Hexágono de lado 4 cm, apotema 3,46 cm, altura 10 cm →') +
             fila(f'A base = 24 × 3,46 : 2 = {ok("41,52", 70)} · AL = 24 × 10 = {ok("240", 50)} · AT = 240 + 2 × 41,52 = {ok("323,04", 80)} cm²')) +
        fila('Pentágono de lado 6 cm, apotema 4,1 cm, altura 10 cm →') +
        fila(f'A base = {cj(w=70)} cm² · AL = {cj(w=70)} cm² · AT = {cj(w=80)} cm²'))
assert 6 * 25 * 25 == 3750
F.resp('3.750')
F.extra('🎁', 'Resuelve el problema:', problema('Queremos pintar por completo un cubo de madera de <b>25 cm</b> de arista. ¿Cuántos cm² hay que pintar?'))

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Área del cilindro', '🥫', NIV[3], 'área lateral (2 × π × r × h) y área total del cilindro, con π = 3,14')
assert AL_cil(1, 6) == D('37.68') and AB_cil(1) == D('3.14') and AL_cil(1, 6) + 2 * AB_cil(1) == D('43.96')
F.recuerda('<b>Área lateral</b> del cilindro = longitud de la circunferencia × altura = <b>2 × π × r × h</b>.',
           '<b>Área total</b> = área lateral + 2 × área de la base (π × r × r). Ejemplo: r = 1 cm, h = 6 cm → '
           '<span class="rec-ej">AL = 37,68 cm² · AT = 37,68 + 2 × 3,14 = 43,96 cm²</span>')
cs = [(3, 6), (5, 4), (4, 10)]
vals = [(AL_cil(r, h), AL_cil(r, h) + 2 * AB_cil(r)) for r, h in cs]
assert vals == [(D('113.04'), D('169.56')), (D('125.60'), D('282.60')), (D('251.20'), D('351.68'))]
F.resp('113,04', '169,56', '125,6', '282,6', '251,2', '351,68')
F.ej('🧮', 'Calcula el área lateral y el área total de cada cilindro:',
     figs([(cilindro(36, 72, '3 cm', '6 cm', color=2), f'AL = {cj(w=90)} cm²<br>AT = {cj(w=90)} cm²'),
           (cilindro(60, 48, '5 cm', '4 cm', color=4), f'AL = {cj(w=90)} cm²<br>AT = {cj(w=90)} cm²'),
           (cilindro(48, 120, '4 cm', '10 cm', color=1), f'AL = {cj(w=90)} cm²<br>AT = {cj(w=90)} cm²')]))
filas = [('2 cm', '', '15 cm', AL_cil(2, 15)), ('', '10 cm', '7 cm', AL_cil(5, 7)), ('', '6 cm', '12 cm', AL_cil(3, 12)), ('0,5 m', '', '2 m', AL_cil(D('0.5'), 2))]
assert [f[3] for f in filas] == [D('188.40'), D('219.80'), D('226.08'), D('6.280')]
F.resp('188,4', '219,8', '226,08', '6,28')
F.ej('📋', 'Completa la tabla. Si te dan el diámetro, halla antes el radio:',
     tabla(['Radio', 'Diámetro', 'Altura', 'Área lateral'], [[r, d, h, nw(f'{cj(w=80)} ' + ('m²' if 'm' in h and 'cm' not in h else 'cm²'))] for r, d, h, _ in filas]))
assert AL_cil(4, 11) == D('276.32') and AL_cil(1, 3) + 2 * AB_cil(1) == D('25.12')
F.resp('276,32', '25,12')
F.ej('🏷️', 'Resuelve los problemas:',
     problema('Una lata de tomate tiene <b>4 cm</b> de radio y <b>11 cm</b> de altura. ¿Cuántos cm² de papel tiene la etiqueta que la rodea entera (sin las tapas)?', 'a') +
     problema('Hay que pintar entero (también las dos tapas) un depósito cilíndrico de <b>1 m</b> de radio y <b>3 m</b> de altura. ¿Cuántos m² hay que pintar?', 'b'))
assert AL_cil(2, 12) == D('150.72') and 16 * 12 == 192
F.resp('150,72', '192')
F.ej('🤔', 'Un cilindro de radio 2 cm y una caja de base cuadrada de 4 cm de lado tienen los dos 12 cm de altura. Calcula el área lateral de cada uno y rodea el que necesita más papel para forrar sus caras laterales:',
     figs([(cilindro(24, 144, '2 cm', '12 cm', color=0), f'AL = {cj(w=90)} cm²'), (caja(48, 48, 144, '4 cm', '4 cm', '12 cm', color=2), f'AL = {cj(w=90)} cm²')]))
# extras
assert AL_cil(6, 10) == D('376.80') and AL_cil(7, 10) == D('439.60') and AL_cil(5, 20) == D('628.00')
F.resp('439,6', '628')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'r = 6 cm, h = 10 cm → AL = 2 × 3,14 × 6 × 10 = {ok("376,8", 70)} cm²')) +
        grid([f'r = 7 cm, h = 10 cm → AL = {cj(w=90)} cm²', f'd = 10 cm, h = 20 cm → AL = {cj(w=90)} cm²'], 2))
assert AL_cil(D('2.5'), 20) == D('314.000') and 314 * 10 == 3140
F.resp('314', '3.140')
F.extra('🖌️', 'Resuelve el problema:',
        problema('Un rodillo de pintar es un cilindro de <b>2,5 cm</b> de radio y <b>20 cm</b> de largo. ¿Cuántos cm² pinta en una vuelta? ¿Y en 10 vueltas?'))

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de caras, vértices y aristas, fórmula de Euler, desarrollos y áreas de prismas y cilindros')
assert prisma(6)[0] == 8 and euler(6, 8, 12) and piramide(4)[1] == 5
F.ej('🎯', 'Verdadero o falso:',
     vf([('Un prisma hexagonal tiene 8 caras.', True),
         ('Si un poliedro tiene 6 caras y 8 vértices, tiene 12 aristas.', True),
         ('El desarrollo de un cilindro tiene dos círculos y un triángulo.', False),
         ('El área lateral de un cilindro es 2 × π × r × h.', True),
         ('Una pirámide de base cuadrada tiene 8 vértices.', False)]))
falta = [('?', 14, 21, 9), (9, '?', 16, 9), (11, 18, '?', 27)]
for c, v, a, r in falta:
    cc, vv, aa = [r if x == '?' else x for x in (c, v, a)]
    assert euler(cc, vv, aa)
F.resp('27')
F.ej('🔍', 'Usa la fórmula de Euler (C + V = A + 2) para completar:',
     tabla(['Caras', 'Vértices', 'Aristas'], [['' if x == '?' else x for x in (c, v, a)] for c, v, a, _ in falta]))
assert orto(12, 5, 4) == (136, 256)
assert AL_cil(5, 9) == D('282.60') and AL_cil(5, 9) + 2 * AB_cil(5) == D('439.60')
F.resp('136', '256', '282,6', '439,6')
F.ej('📐', 'Calcula el área lateral y el área total (la altura es la medida vertical):',
     figs([(caja(144, 70, 48, '12 cm', '5 cm', '4 cm', color=3), f'AL = {cj(w=90)} cm²<br>AT = {cj(w=90)} cm²'),
           (cilindro(55, 99, '5 cm', '9 cm', color=4), f'AL = {cj(w=90)} cm²<br>AT = {cj(w=90)} cm²')]))
assert 6 * 30 * 30 == 5400 and AL_cil(5, 200) == D('6280.00')
F.resp('5.400', '6.280')
F.ej('🎁', 'Resuelve los problemas:',
     problema('Forramos con papel de regalo una caja con forma de cubo de <b>30 cm</b> de arista. ¿Cuántos cm² de papel hacen falta como mínimo?', 'a') +
     problema('Un tubo cilíndrico sin tapas tiene <b>5 cm</b> de radio y <b>2 m</b> de largo. ¿Cuántos cm² de chapa tiene? (Pasa antes los metros a cm.)', 'b'))
# extras
assert (6 + 8 + 10) * 5 == 120 and 6 * 8 // 2 == 24 and 120 + 48 == 168
assert (5 + 12 + 13) * 10 == 300 and 5 * 12 // 2 == 30 and 300 + 60 == 360
F.resp('300', '360')
F.extra('🧩', 'Prismas con base de triángulo rectángulo. Completa como en el modelo:',
        mira(fila('Lados 6, 8 y 10 cm (catetos 6 y 8), altura 5 cm →') + fila(f'AL = 24 × 5 = {ok("120", 50)} cm² · A base = 6 × 8 : 2 = {ok("24", 40)} cm² · AT = {ok("168", 50)} cm²')) +
        fila('Lados 5, 12 y 13 cm (catetos 5 y 12), altura 10 cm →') + fila(f'AL = {cj(w=70)} cm² · A base = {cj(w=60)} cm² · AT = {cj(w=70)} cm²'))
F.extra('✂️', '¿Qué polígonos forman el desarrollo de cada cuerpo? Completa como en el modelo:',
        mira(fila(f'Pirámide pentagonal → {ok("5", 40)} triángulos y {ok("1", 40)} pentágono')) +
        fila(f'Pirámide octogonal → {cj(w=50)} triángulos y {cj(w=50)} {ln(110)}') +
        fila(f'Prisma hexagonal → {cj(w=50)} rectángulos y {cj(w=50)} {ln(110)}'))

if __name__ == '__main__':
    main(T)
