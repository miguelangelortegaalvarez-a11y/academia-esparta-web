import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from _cpe_svg import *
from fractions import Fraction as Fr
from decimal import Decimal as D
from itertools import product

T = Tema('estadistica', 'probabilidad', 'Probabilidad', 'Probabilidad', 'ESTADISTICA', 'Estadística y probabilidad',
         css='.fb{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;gap:3px;margin:4px 3px}'
             '.fb .cj{min-width:40px;height:27px;line-height:24px}.fbr{width:50px;border-top:2px solid #25302a}')


def fb():
    """Fracción en blanco para escribir."""
    return f'<span class="fb">{cj(w=40)}<span class="fbr"></span>{cj(w=40)}</span>'


def okfr(n, d):
    return f'<span class="cj ok" style="height:auto;line-height:1.15;padding:3px 8px">{fr(n, d)}</span>'


def frf(x):
    x = Fr(x)
    return fr(x.numerator, x.denominator)


def pct(x):
    p = Fr(x) * 100
    assert p.denominator == 1 or p.denominator in (2, 4, 5, 10)
    return num(p) + ' %'


def dec(x):
    x = Fr(x)
    return num(x)


def P(fav, tot):
    return Fr(fav, tot)


DADO = list(range(1, 7))

# ───────── ficha 1 ─────────
F = T.ficha(1, 'Seguro, posible o imposible', '🎲', NIV[1], 'sucesos seguros, posibles e imposibles y qué es más o menos probable')
F.recuerda('Un suceso es <b>seguro</b> si pasa siempre, <b>imposible</b> si no puede pasar nunca y <b>posible</b> si unas veces pasa y otras no.',
           'Ejemplo: en un dado normal (del 1 al 6), sacar un 9 es <span class="rec-ej">imposible</span>')
bol = ['rojo'] * 4 + ['azul'] * 2
suc = [('Sacar una bola roja', 'posible'), ('Sacar una bola verde', 'imposible'),
       ('Sacar una bola roja o azul', 'seguro'), ('Sacar una bola azul', 'posible')]
assert bol.count('verde') == 0 and set(bol) == {'rojo', 'azul'}
F.ej('🎒', 'En la bolsa hay <b>4 bolas rojas</b> y <b>2 azules</b>. Sacas una sin mirar. Rodea cómo es cada suceso:',
     lado(bolsa(bol, por_fila=3), rodear(suc, ['seguro', 'posible', 'imposible'])))
rul = ['amarillo', 'verde', 'amarillo', 'azul', 'amarillo', 'verde', 'amarillo', 'verde']
cnt = {c: rul.count(c) for c in set(rul)}
assert cnt == {'amarillo': 4, 'verde': 3, 'azul': 1}
F.ej('🎡', 'La ruleta tiene sectores <b>amarillos</b>, <b>verdes</b> y <b>uno azul</b>, todos del mismo tamaño. Responde:',
     lado(ruleta(rul, r=74),
          f'<div class="fl">a) El color más probable: {ln(130)}</div><div class="fl">b) El color menos probable: {ln(130)}</div>'
          f'<div class="fl">c) ¿Es posible que salga rojo? {ln(100)}</div><div class="fl">d) ¿Es más probable verde o azul? {ln(110)}</div>'))
F.ej('✏️', 'Lanzas un dado normal (del 1 al 6). Inventa un suceso de cada tipo:',
     f'<div class="fl">Seguro: {ln(480)}</div><div class="fl">Posible: {ln(474)}</div><div class="fl">Imposible: {ln(462)}</div>')
cal = {'blanco': 6, 'negro': 3, 'rojo': 1}
assert sorted(cal.values()) == [1, 3, 6]
F.ej('🧦', 'En un cajón hay <b>6 calcetines blancos</b>, <b>3 negros</b> y <b>1 rojo</b>. Sacas uno sin mirar. Ordena los colores de <b>más</b> a <b>menos</b> probable:',
     f'<div class="fl cen">Más probable {cj(w=110)} &nbsp;→&nbsp; {cj(w=110)} &nbsp;→&nbsp; {cj(w=110)} Menos probable</div>')
assert all(x < 7 for x in DADO) and 0 not in DADO
F.extra('🧩', 'Con un dado normal, ¿es seguro, posible o imposible? Hazlo como en el modelo:',
        mira(fila(f'Sacar un número par → {ok("posible", 90)}')) +
        grid([f'Sacar un número menor que 7 → {cj(w=110)}', f'Sacar un 0 → {cj(w=110)}',
              f'Sacar un 5 → {cj(w=110)}', f'Sacar un número mayor que 6 → {cj(w=110)}'], 1))
bv = ['verde'] * 5
F.extra('🟢', 'En esta bolsa solo hay bolas <b>verdes</b>. Sacas una sin mirar:',
        lado(bolsa(bv), rodear([('Sacar una bola verde', 'seguro'), ('Sacar una bola roja', 'imposible')], ['seguro', 'posible', 'imposible'])))

# ───────── ficha 2 ─────────
F = T.ficha(2, 'El espacio muestral', '🗂️', NIV[2], 'escribir todos los resultados posibles de un experimento (espacio muestral) y los casos favorables a un suceso')
F.recuerda('El <b>espacio muestral</b> es la lista de <b>todos los resultados posibles</b> de un experimento. Se escribe entre llaves { }.',
           'Ejemplo: lanzar una moneda → <span class="rec-ej">E = {cara, cruz}: 2 resultados</span>')
rA = ['rojo', 'azul', 'verde', 'amarillo']
bB = ['rojo'] * 3 + ['azul'] * 4 + ['verde'] * 2
assert len(set(rA)) == 4 and len(set(bB)) == 3 and len(bB) == 9
filas = [('Lanzar un dado de 6 caras', 6), ('Girar la ruleta A', 4), ('Sacar una bola de la bolsa B y mirar su color', 3),
         ('Elegir al azar un día de la semana (usa las iniciales L, M, X, J, V, S, D)', 7)]
F.ej('🔎', 'Escribe el espacio muestral de cada experimento y cuenta sus resultados:',
     figs([(ruleta(rA, r=58, rotulo='Ruleta A'), ''), (bolsa(bB, por_fila=5, rotulo='Bolsa B'), '')]) +
     tabla(['Experimento', 'Espacio muestral', 'N.º de resultados'], [[t, '<span style="display:inline-block;min-width:230px"></span>', ''] for t, _ in filas], cls='izq'))
mon = list(product(['C', 'X'], repeat=2))
assert len(mon) == 4 and sum(1 for a, b2 in mon if a != b2) == 2
F.ej('🪙', 'Lanzas <b>dos monedas</b>, una detrás de otra (C = cara, X = cruz). Completa el árbol y responde:',
     lado(arbol([['C', 'X'], ['C', 'X']], hojas='vacio', hojaw=70, dy=34, colores={'C': 'amarillo', 'X': 'naranja'}),
          f'<div class="fl">E = {{ {ln(200)} }}</div><div class="fl">¿Cuántos resultados hay? {cj(w=50)}</div>'
          f'<div class="fl">¿En cuántos sale una cara y una cruz? {cj(w=50)}</div>'))
md = list(product(['cara', 'cruz'], DADO))
assert len(md) == 12
F.resp('12')
F.ej('🎲', 'Lanzas una moneda y un dado. Completa la tabla con todos los resultados (por ejemplo, con C o X y el número).',
     tabla(['Moneda ↓ · Dado →'] + [b(d) for d in DADO], [[b('Cara (C)')] + [''] * 6, [b('Cruz (X)')] + [''] * 6]) +
     f'<div class="fl cen" style="margin-top:6px">El espacio muestral tiene {cj(w=60)} resultados.</div>')
sucs = [('Sacar un número par', [2, 4, 6]), ('Sacar más de 4', [5, 6]), ('Sacar un múltiplo de 3', [3, 6]), ('Sacar menos de 1', [])]
assert [x for x in DADO if x % 2 == 0] == [2, 4, 6] and [x for x in DADO if x > 4] == [5, 6] and [x for x in DADO if x % 3 == 0] == [3, 6] and [x for x in DADO if x < 1] == []
F.ej('🤔', 'Lanzas un dado. Escribe los <b>casos favorables</b> de cada suceso (si no hay ninguno, escribe { }):',
     grid([f'{t}: {{ {ln(110)} }}' for t, _ in sucs], 2))
F.extra('🧩', 'Elige una letra al azar de cada palabra. Completa como en el modelo:',
        mira(fila(f'PATO → E = {{ {ok("P, A, T, O", 120)} }} → {ok("4", 40)} resultados')) +
        grid([f'LIBRO → E = {{ {cj(w=150)} }} → {cj(w=50)} resultados', f'SOL → E = {{ {cj(w=150)} }} → {cj(w=50)} resultados'], 1))
assert len(set('LIBRO')) == 5 == len('LIBRO') and len(set('SOL')) == 3 == len('SOL')
r8 = ['rojo', 'azul', 'verde', 'amarillo'] * 2
pr = [x for x in range(1, 9) if x > 1 and all(x % d for d in range(2, x))]
assert pr == [2, 3, 5, 7]
F.extra('🎯', 'Esta ruleta tiene los números del 1 al 8. Escribe los casos favorables:',
        lado(ruleta(r8, r=66, etiquetas=list(range(1, 9))),
             grid([f'Número par: {{ {ln(140)} }}', f'Mayor que 5: {{ {ln(140)} }}', f'Número primo: {{ {ln(140)} }}'], 1)))

F.extra('🗂️', '¿Cuántos resultados tiene el espacio muestral? Hazlo como en el modelo:',
        mira(fila(f'Sacar una carta y mirar el palo (oros, copas, espadas o bastos) → {ok("4", 40)} resultados')) +
        grid([f'Elegir una vocal al azar → {cj(w=50)}', f'Un color del arcoíris → {cj(w=50)}'], 2))
F.extras.insert(0, F.extras.pop())  # corto: primero, para tapar el hueco de la página 1

# ───────── ficha 3 ─────────
F = T.ficha(3, 'La probabilidad como fracción', '➗', NIV[2], 'calcular la probabilidad como fracción: casos favorables entre casos posibles, simplificando')
assert P(2, 10) == Fr(1, 5)
F.recuerda(f'Si todos los resultados son igual de probables: <b>probabilidad = casos favorables : casos posibles</b>. Se escribe en fracción y se simplifica si se puede.',
           f'Ejemplo: bolsa con 2 bolas rojas y 8 azules → P(roja) = {fr(2, 10)} = <span class="rec-ej">{fr(1, 5)}</span>')
b3 = ['rojo'] * 3 + ['azul'] * 4 + ['verde'] * 5
ps = [P(3, 12), P(4, 12), P(5, 12), P(0, 12)]
assert ps == [Fr(1, 4), Fr(1, 3), Fr(5, 12), 0]
F.ej('🎒', 'Sacas una bola sin mirar. Completa la tabla (simplifica la fracción si se puede):',
     lado(bolsa(b3, por_fila=4),
          tabla(['Suceso', 'Favorables', 'Posibles', 'Probabilidad'],
                [['Sacar roja', '', '', ''], ['Sacar azul', '', '', ''], ['Sacar verde', '', '', ''], ['Sacar amarilla', '', '', '']])))
pd = [('sacar un 4', Fr(1, 6)), ('sacar un número par', Fr(1, 2)), ('sacar un múltiplo de 3', Fr(1, 3)),
      ('sacar más de 1', Fr(5, 6)), ('sacar un 7', Fr(0)), ('sacar menos de 7', Fr(1))]
assert Fr(len([x for x in DADO if x > 1]), 6) == Fr(5, 6) and Fr(len([x for x in DADO if x % 3 == 0]), 6) == Fr(1, 3)
F.ej('🎲', 'Lanzas un dado normal. Calcula la probabilidad de:',
     grid([nw(f'P({t}) = {fb()}') for t, _ in pd], 2))
r3 = ['rojo', 'azul', 'rojo', 'verde', 'rojo', 'azul', 'amarillo', 'verde']
c3 = {c: r3.count(c) for c in set(r3)}
assert c3 == {'rojo': 3, 'azul': 2, 'verde': 2, 'amarillo': 1}
assert P(3, 8) == Fr(3, 8) and P(2, 8) == Fr(1, 4) and P(1, 8) == Fr(1, 8) and P(5, 8) == Fr(5, 8) and P(4, 8) == Fr(1, 2)
F.ej('🎡', 'La ruleta tiene <b>8 sectores iguales</b>: rojos, azules, verdes y uno amarillo. Calcula:',
     lado(ruleta(r3, r=70),
          grid([f'P(rojo) = {fb()}', f'P(azul) = {fb()}', f'P(amarillo) = {fb()}', f'P(no rojo) = {fb()}', f'P(verde o azul) = {fb()}'], 2)))
assert P(10, 25) == Fr(2, 5) and P(30, 200) == Fr(3, 20)
F.ej('🎟️', 'Resuelve los problemas (da la probabilidad en fracción simplificada):',
     problema('En una clase de <b>25 alumnos</b> hay <b>15 chicas</b> y el resto son chicos. Se sortea un libro entre todos. ¿Qué probabilidad hay de que le toque a un chico?', 'a') +
     problema('En una tómbola hay <b>200 papeletas</b> y <b>30</b> tienen premio. Si compras una, ¿qué probabilidad tienes de que tenga premio?', 'b'))
assert P(4, 6) == Fr(2, 3) and P(3, 9) == Fr(1, 3) and P(5, 20) == Fr(1, 4)
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'6 bolas: 4 blancas y 2 negras → P(blanca) = {fr(4, 6)} = {okfr(2, 3)}')) +
        grid([f'9 bolas: 6 blancas y 3 negras → P(negra) = {fb()} = {fb()}', f'20 bolas: 5 blancas y 15 negras → P(blanca) = {fb()} = {fb()}'], 1))
assert P(10, 40) == Fr(1, 4) and P(4, 40) == Fr(1, 10) and P(12, 40) == Fr(3, 10)
F.extra('🃏', 'La baraja española tiene <b>40 cartas</b>: 10 de cada palo (oros, copas, espadas y bastos). En cada palo hay un as y 3 figuras (sota, caballo y rey). Sacas una carta:',
        grid([f'P(oros) = {fb()}', f'P(as) = {fb()}', f'P(figura) = {fb()}'], 3))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Fracción, decimal y porcentaje', '💯', NIV[2], 'expresar la probabilidad en fracción, decimal y porcentaje, entre 0 y 1 (0 % y 100 %)')
assert Fr(3, 4) == Fr(D('0.75')) and pct(Fr(3, 4)) == '75 %'
F.recuerda('La probabilidad es un número entre <b>0</b> (imposible) y <b>1</b> (seguro). Se puede escribir en <b>fracción</b>, en <b>decimal</b> o en <b>porcentaje</b>.',
           f'Ejemplo: P = {fr(3, 4)} → 3 : 4 = 0,75 → <span class="rec-ej">75 %</span>')
filas = [(Fr(1, 2), 'f'), (Fr(1, 5), 'd'), (Fr(7, 20), 'p'), (Fr(7, 10), 'f'), (Fr(2, 25), 'd'), (Fr(1), 'p')]
cells = []
resp = []
for x, dado in filas:
    cells.append([frf(x) if dado == 'f' else '', dec(x) if dado == 'd' else '', pct(x) if dado == 'p' else ''])
    if dado != 'd':
        resp.append(dec(x))
    if dado != 'p':
        resp.append(pct(x))
assert resp == ['0,5', '50 %', '20 %', '0,35', '0,7', '70 %', '8 %', '1']
F.resp(*resp)
F.ej('📋', 'Completa la tabla:', tabla(['Fracción', 'Decimal', 'Porcentaje'], cells))
b4 = ['rojo'] * 8 + ['azul'] * 5 + ['verde'] * 6 + ['amarillo']
pr4 = [Fr(b4.count(c), 20) for c in ['rojo', 'azul', 'verde', 'amarillo']]
assert len(b4) == 20 and sum(pr4) == 1
r4 = [(dec(x), pct(x)) for x in pr4]
assert r4 == [('0,4', '40 %'), ('0,25', '25 %'), ('0,3', '30 %'), ('0,05', '5 %')]
F.resp('0,4', '40 %', '0,25', '25 %', '0,3', '30 %', '0,05', '5 %')
F.ej('🎒', 'En la bolsa hay <b>20 bolas</b>. Sacas una sin mirar. Completa:',
     lado(bolsa(b4, por_fila=5),
          tabla(['Color', 'Fracción', 'Decimal', '%'], [[chip(n, c), '', '', ''] for n, c in
                                                        [('roja', 'rojo'), ('azul', 'azul'), ('verde', 'verde'), ('amarilla', 'amarillo')]])))
ords = {'A': Fr(3, 5), 'B': Fr(D('0.55')), 'C': Fr(62, 100), 'D': Fr(1, 2)}
orden = sorted(ords, key=lambda k: ords[k])
assert orden == ['D', 'B', 'A', 'C'] and len(set(ords.values())) == 4
F.ej('🔢', 'Ordena estos sucesos de <b>menos</b> a <b>más</b> probable (pásalos antes a la misma forma):',
     f'<div class="fl cen">A: {fr(3, 5)} &nbsp;&nbsp;&nbsp; B: 0,55 &nbsp;&nbsp;&nbsp; C: 62 % &nbsp;&nbsp;&nbsp; D: {fr(1, 2)}</div>'
     f'<div class="fl cen">{cj(w=50)} &nbsp;<b>&lt;</b>&nbsp; {cj(w=50)} &nbsp;<b>&lt;</b>&nbsp; {cj(w=50)} &nbsp;<b>&lt;</b>&nbsp; {cj(w=50)}</div>')
assert pct(Fr(6, 50)) == '12 %' and dec(1 - Fr(15, 100)) == '0,85'
F.resp('12 %', '0,85')
F.ej('🌧️', 'Resuelve los problemas:',
     problema('En una rifa hay <b>50 papeletas</b> y Ana compra <b>6</b>. ¿Qué probabilidad tiene de ganar? Escríbela en <b>porcentaje</b>.', 'a', alto=112) +
     problema('La probabilidad de que llueva mañana es del <b>15 %</b>. ¿Cuál es la probabilidad de que <b>no</b> llueva? Escríbela en <b>decimal</b>.', 'b', alto=112))
assert dec(Fr(9, 20)) == '0,45' and dec(Fr(13, 20)) == '0,65' and dec(Fr(12, 25)) == '0,48'
F.resp('0,65', '65 %', '0,48', '48 %')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'P = {fr(9, 20)} → 9 : 20 = {ok("0,45", 60)} → {ok("45 %", 60)}')) +
        grid([f'P = {fr(13, 20)} → {cj(w=80)} → {cj(w=80)}', f'P = {fr(12, 25)} → {cj(w=80)} → {cj(w=80)}'], 2))
F.extra('🎯', 'Verdadero o falso:',
        vf([('Una probabilidad de 0,9 es mayor que una del 85 %.', True), ('La probabilidad de un suceso seguro es el 100 %.', True),
            ('Una probabilidad puede valer 1,5.', False), (f'{fr(1, 4)} y el 25 % son la misma probabilidad.', True)]))
assert D('0.9') > D('0.85') and Fr(1, 4) == Fr(25, 100)

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Comparar probabilidades', '🆚', NIV[3], 'comparar probabilidades con distinto número de casos, juegos justos y experimentos con dos dados')
assert Fr(2, 5) > Fr(3, 10)
F.recuerda('Para saber qué es más probable, compara las <b>probabilidades</b>, no el número de bolas. Si los denominadores son distintos, pásalas a % o a decimal (o a común denominador).',
           'Ejemplo: bolsa A, 2 verdes de 5 (40 %); bolsa B, 3 verdes de 10 (30 %) → <span class="rec-ej">es mejor la bolsa A</span>')
pares = [(['rojo'] * 3 + ['azul'], ['rojo'] * 4 + ['azul'] * 4),
         (['rojo'] * 2 + ['azul'] * 3, ['rojo'] * 4 + ['azul'] * 6)]
gan = []
for a, c in pares:
    pa, pc = Fr(a.count('rojo'), len(a)), Fr(c.count('rojo'), len(c))
    gan.append('1' if pa > pc else '2' if pc > pa else '=')
assert gan == ['1', '=']
# trampa: en el primer par la bolsa 2 tiene MÁS bolas rojas y aun así es peor
assert pares[0][1].count('rojo') > pares[0][0].count('rojo')
lets = [('C', 'D'), ('E', 'F')]
F.ej('🎒', '¿De qué bolsa es más probable sacar una bola <b>roja</b>? Escribe la probabilidad de cada bolsa y rodea la respuesta.',
     ''.join(f'<div style="display:flex;align-items:center;gap:16px;justify-content:center;margin-bottom:6px">'
             f'{bolsa(a, por_fila=5, rotulo="Bolsa " + l1, r=11)}{bolsa(c, por_fila=5, rotulo="Bolsa " + l2, r=11)}'
             f'<div><div class="fl">P = {cj(w=60)} &nbsp; P = {cj(w=60)}</div>{opciones(["Bolsa " + l1, "Bolsa " + l2, "Igual"])}</div></div>'
             for (a, c), (l1, l2) in zip(pares, lets)))
R1 = ['verde', 'naranja', 'morado', 'verde', 'naranja', 'morado']
R2 = ['verde', 'naranja', 'morado', 'naranja']
p1, p2 = Fr(R1.count('verde'), 6), Fr(R2.count('verde'), 4)
assert p1 == Fr(1, 3) and p2 == Fr(1, 4) and p1 > p2 and Fr(4, 12) == p1 and Fr(3, 12) == p2
F.ej('🎡', '¿En qué ruleta es más probable que salga <b>verde</b>? Calcula cada probabilidad y compáralas con común denominador.',
     lado(figs([(ruleta(R1, r=52, rotulo='Ruleta 1'), ''), (ruleta(R2, r=52, rotulo='Ruleta 2'), '')]),
          f'<div class="fl">P(verde) en la ruleta 1 = {fb()}</div><div class="fl">P(verde) en la ruleta 2 = {fb()}</div>'
          f'<div class="fl">Es más probable en la {ln(110)}</div>'))
ana, pab = {2, 4, 6}, {1, 3}
assert not (ana & pab) and Fr(len(ana), 6) == Fr(1, 2) and Fr(len(pab), 6) == Fr(1, 3) and len({1, 3, 5}) == 3
F.ej('🎮', 'Juegan con un dado. En cada tirada, <b>Ana</b> gana si sale un número <b>par</b>; <b>Pablo</b> gana si sale un <b>1</b> o un <b>3</b>; si sale un 5, no gana nadie.',
     grid([f'P(gana Ana) = {fb()}', f'P(gana Pablo) = {fb()}'], 2) +
     f'<div class="fl">¿Es un juego justo? ¿Por qué? {ln(370)}</div><div class="fl">Cambia la regla de Pablo para que el juego sea justo: {ln(250)}</div>')
sumas = [a + c for a, c in product(range(1, 5), repeat=2)]
from collections import Counter
cs = Counter(sumas)
assert cs.most_common(2)[0] == (5, 4) and cs.most_common(2)[1][1] < 4
assert Fr(cs[5], 16) == Fr(1, 4) and Fr(cs[8], 16) == Fr(1, 16) and Fr(cs[6] + cs[7] + cs[8], 16) == Fr(3, 8)
F.ej('🎲', 'Lanzas dos dados de <b>4 caras</b> (del 1 al 4) y sumas los puntos. Completa la tabla de sumas y responde:',
     lado(tabla(['+'] + [b(i) for i in range(1, 5)], [[b(i)] + [''] * 4 for i in range(1, 5)]),
          f'<div class="fl">a) La suma más probable: {cj(w=50)}</div><div class="fl">b) P(suma 5) = {fb()}</div>'
          f'<div class="fl">c) P(suma 8) = {fb()}</div><div class="fl">{nw("d) P(suma mayor que 5) = " + fb())}</div>'))
assert Fr(9, 24) < Fr(8, 20)
F.extra('👓', 'Resuelve el problema:',
        problema('En 6.º A hay <b>24 alumnos</b> y <b>9</b> llevan gafas. En 6.º B hay <b>20 alumnos</b> y <b>8</b> llevan gafas. Se elige al azar un alumno de cada clase. ¿En qué clase es más probable que el elegido lleve gafas?', alto=96))

assert Fr(3, 4) > Fr(7, 10) and Fr(9, 20) > Fr(2, 5) and Fr(4, 25) > Fr(3, 20)
F.extra('🧩', 'Compara pasando a porcentaje, como en el modelo:',
        mira(fila(f'A: {fr(3, 4)} = 75 % &nbsp; B: {fr(7, 10)} = 70 % → más probable {ok("A", 40)}')) +
        grid([f'A: {fr(2, 5)} = {cj(w=60)} &nbsp; B: {fr(9, 20)} = {cj(w=60)} → más probable {cj(w=40)}',
              f'A: {fr(4, 25)} = {cj(w=60)} &nbsp; B: {fr(3, 20)} = {cj(w=60)} → más probable {cj(w=40)}'], 1))
F.resp('45 %', '16 %', '15 %')
# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de sucesos, espacio muestral, probabilidad en fracción, decimal y porcentaje, y comparar probabilidades')
F.ej('🎯', 'Verdadero o falso:',
     vf([('Sacar un 8 en un dado normal es un suceso imposible.', True),
         ('Si una bolsa tiene más bolas rojas que otra, siempre es más probable sacar roja de ella.', False),
         ('Al lanzar dos monedas, el espacio muestral tiene 3 resultados.', False),
         ('Una probabilidad de 0,6 es lo mismo que un 60 %.', True),
         ('La probabilidad de un suceso seguro es 1.', True)]))
assert len(list(product('CX', repeat=2))) == 4
b6 = ['rojo'] * 5 + ['azul'] * 3 + ['verde'] * 2
rr = [Fr(5, 10), Fr(3, 10), Fr(2, 10), Fr(7, 10), Fr(0)]
assert rr == [Fr(1, 2), Fr(3, 10), Fr(1, 5), Fr(7, 10), 0]
F.resp('50 %', '30 %', '20 %', '70 %')
F.ej('🎒', 'Sacas una bola de la bolsa sin mirar. Completa la tabla:',
     lado(bolsa(b6, por_fila=5),
          tabla(['Suceso', 'Fracción', '%'], [['Sacar roja', '', ''], ['Sacar azul', '', ''], ['Sacar verde', '', ''],
                                              ['No sacar azul', '', ''], ['Sacar morada', '', '']])))
r12 = ['rojo', 'azul', 'verde', 'amarillo'] * 3
n12 = list(range(1, 13))
m4 = [x for x in n12 if x % 4 == 0]
pri = [x for x in n12 if x > 1 and all(x % d for d in range(2, x))]
div = [x for x in n12 if 12 % x == 0]
assert Fr(len(m4), 12) == Fr(1, 4) and Fr(len(pri), 12) == Fr(5, 12) and Fr(len(div), 12) == Fr(1, 2)
F.ej('🎡', 'La ruleta tiene los números del 1 al 12. Calcula la probabilidad (en fracción simplificada) de que salga:',
     lado(ruleta(r12, r=76, etiquetas=n12, fs=14),
          grid([nw(f'múltiplo de 4: {fb()}'), nw(f'número primo: {fb()}'), nw(f'divisor de 12: {fb()}'), nw(f'mayor que 12: {fb()}')], 2)))
assert 40 - 12 - 10 == 18 and Fr(18, 40) == Fr(9, 20) and pct(Fr(9, 20)) == '45 %'
assert Fr(3, 8) < Fr(5, 12) and Fr(9, 24) < Fr(10, 24)
F.resp('45 %')
F.ej('🍬', 'Resuelve los problemas:',
     problema('En una caja hay <b>40 caramelos</b>: 12 de fresa, 10 de limón y el resto de menta. Si coges uno sin mirar, ¿qué probabilidad hay de que sea de menta? Escríbela en fracción y en %.', 'a') +
     problema('En la bolsa A hay <b>3 bolas premiadas de 8</b>, y en la bolsa B, <b>5 premiadas de 12</b>. ¿De qué bolsa te conviene sacar una bola?', 'b'))
assert Fr(2, 6) == Fr(1, 3) and Fr(3, 6) == Fr(1, 2) and Fr(5, 6) == Fr(5, 6)
F.extra('🧩', 'Lanzas un dado normal. Completa como en el modelo:',
        mira(fila(f'P(sacar 3 o 4) = {fr(2, 6)} = {okfr(1, 3)}')) +
        grid([f'P(sacar 1, 2 o 3) = {fb()} = {fb()}', f'P(no sacar un 6) = {fb()}'], 2))
mr = list(product(['C', 'X'], ['rojo', 'azul', 'verde']))
assert len(mr) == 6 and Fr(1, len(mr)) == Fr(1, 6)
F.extra('🪙', 'Lanzas una moneda y giras una ruleta de 3 colores iguales (rojo, azul y verde). Completa la tabla y calcula:',
        lado(tabla(['Moneda ↓ · Ruleta →', chip('rojo', 'rojo'), chip('azul', 'azul'), chip('verde', 'verde')], [[b('Cara (C)'), '', '', ''], [b('Cruz (X)'), '', '', '']]),
             f'<div class="fl">P(cara y rojo) = {fb()}</div><div class="fl">P(cruz) = {fb()}</div>'))

if __name__ == '__main__':
    main(T)
