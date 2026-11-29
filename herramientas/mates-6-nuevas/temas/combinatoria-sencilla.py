import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from _cpe_svg import *
from itertools import product, permutations, combinations

T = Tema('estadistica', 'combinatoria-sencilla', 'Combinatoria sencilla', 'Combinatoria sencilla', 'ESTADISTICA', 'Estadística y probabilidad')


def prod(*xs):
    r = 1
    for x in xs:
        r *= x
    return r


def contar(*listas):
    return len(list(product(*listas)))


def sin_rep(cifras, k, sin_cero_delante=False):
    out = [p for p in permutations(cifras, k) if not (sin_cero_delante and p[0] == 0)]
    return len(out)


def con_rep(cifras, k):
    return len(list(product(cifras, repeat=k)))


# ───────── ficha 1 ─────────
F = T.ficha(1, 'Contar con una tabla de doble entrada', '📋', NIV[1], 'contar las combinaciones de dos elecciones con una tabla de doble entrada: filas × columnas')
assert prod(2, 3) == 6
F.recuerda('Para contar las combinaciones de <b>dos elecciones</b>, haz una <b>tabla de doble entrada</b>: una elección en las filas y la otra en las columnas. Cada casilla es una combinación.',
           'Ejemplo: 2 gorras y 3 bufandas → 2 filas × 3 columnas = <span class="rec-ej">6 combinaciones</span>')
cam = [('roja', 'R', 'rojo'), ('azul', 'A', 'azul'), ('verde', 'V', 'verde'), ('naranja', 'N', 'naranja')]
pan = ['vaquero (1)', 'chándal (2)', 'corto (3)']
assert contar(cam, pan) == 12 and len({c[1] for c in cam}) == 4
F.resp('12')
F.ej('👕', 'Lucía tiene 4 camisetas y 3 pantalones. Completa la tabla: en cada casilla escribe la <b>inicial de la camiseta</b> y el <b>número del pantalón</b>.',
     tabla(['Camiseta ↓ · Pantalón →'] + [b(p) for p in pan], [[chip(f'{n} ({i})', c)] + [''] * 3 for n, i, c in cam]) +
     f'<div class="fl" style="margin-top:8px">a) ¿Cuántos conjuntos distintos puede formar Lucía? {cj(w=70)}</div><div class="fl">b) ¿En cuántos de ellos lleva la camiseta azul? {cj(w=50)}</div>')
items = [('5 sabores de helado y 2 tipos de cucurucho', 5, 2), ('3 tipos de pan y 6 rellenos', 3, 6),
         ('6 colores de funda y 4 modelos de móvil', 6, 4), ('7 días de la semana y 2 turnos (mañana o tarde)', 7, 2),
         ('4 excursiones y 5 fechas posibles', 4, 5)]
res = [a * c for _, a, c in items]
assert res == [10, 18, 24, 14, 20] and len(set(res)) == 5
F.resp(*[str(x) for x in res])
F.ej('🔢', '¿Cuántas casillas tendría la tabla de doble entrada? Calcula las combinaciones:',
     grid([f'{t} → {cj(w=60)}' for t, _, _ in items], 1))
assert prod(5, 3) == 15 and prod(4, 4) == 16
F.resp('15', '16')
F.ej('🥪', 'Resuelve los problemas:',
     problema('En la cafetería del colegio se elige un bocadillo (jamón, queso, tortilla, atún o pavo) y un zumo (naranja, piña o melocotón). ¿Cuántos almuerzos distintos de bocadillo y zumo se pueden pedir?', 'a') +
     problema('Para el carnaval, Hugo puede elegir entre <b>4 máscaras</b> y <b>4 capas</b>. Se pone una máscara y una capa. ¿Cuántos disfraces distintos puede hacer?', 'b'))
assert prod(3, 3) == 9
ex = [('9 dorsales y 3 colores de camiseta', 9, 3), ('5 camisetas y 5 gorras', 5, 5), ('7 pulseras y 3 cajas de regalo', 7, 3)]
rx = [a * c for _, a, c in ex]
assert rx == [27, 25, 21]
F.resp(*[str(x) for x in rx])
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'3 cuadernos y 3 forros → 3 × 3 = {ok("9", 40)} combinaciones')) +
        grid([f'{t} → {cj(w=90)} combinaciones' for t, _, _ in ex], 1))
assert prod(11, 2) == 22
F.resp('22')
F.extra('🍦', 'Resuelve el problema:',
        problema('Una heladería tiene <b>11 sabores</b> y dos formas de servirlos: en <b>tarrina</b> o en <b>cucurucho</b>. Si pides una bola, ¿de cuántas formas distintas puedes pedir tu helado?'))

# ───────── ficha 2 ─────────
F = T.ficha(2, 'El diagrama de árbol', '🌳', NIV[2], 'contar combinaciones dibujando un diagrama de árbol: cada camino completo es una combinación')
F.recuerda('En un <b>diagrama de árbol</b> cada rama es una opción. Al final de cada camino completo hay una combinación: se cuentan los finales.',
           'Ejemplo: lanzar una moneda dos veces (cara C, cruz X) → <span class="rec-ej">CC, CX, XC, XX: 4 caminos</span>')
F.ej('🥪', 'Pablo elige un bocadillo (<b>J</b>amón o <b>Q</b>ueso) y una bebida (<b>A</b>gua, <b>Z</b>umo o <b>B</b>atido). Escribe al final de cada camino la combinación con las iniciales y cuéntalas.',
     lado(arbol([['Jamón', 'Queso'], ['Agua', 'Zumo', 'Batido']], hojas='vacio', hojaw=80),
          f'<div class="fl">Hay {cj(w=50)} combinaciones.</div>'))
assert contar('JQ', 'AZB') == 6
F.resp()
sab = ['fresa', 'chocolate', 'vainilla']
top = ['nata', 'nueces', 'sirope']
assert contar(sab, top) == 9
F.ej('🍨', 'Completa las ramas vacías del árbol: cada sabor se puede servir con nata, nueces o sirope.',
     lado(arbol([sab, top], vacias=(2,), hojas='no', dy=30, colores={'fresa': 'rojo', 'chocolate': 'marron', 'vainilla': 'amarillo'}),
          f'<div class="fl">¿Cuántas copas distintas hay?<br>{cj(w=60)}</div>'))
assert contar(['blanca', 'verde'], ['negro', 'azul', 'blanco', 'rojo']) == 8
F.ej('⚽', 'Dibuja tú el árbol en el recuadro y responde:',
     '<div class="pb-t">La camiseta del equipo puede ser <b>blanca o verde</b>, y el pantalón <b>negro, azul, blanco o rojo</b>. ¿Cuántos uniformes distintos hay?</div>' +
     zona(150) + f'<div class="fl" style="margin-top:6px">Hay {cj(w=60)} uniformes distintos.</div>')
assert prod(3, 4) == 12
F.resp('12')
F.ej('🧭', 'Resuelve el problema:',
     problema('Para ir de su casa a la plaza, Pablo puede ir por <b>3 calles</b> distintas, y de la plaza a la biblioteca por <b>4 calles</b>. ¿Cuántos caminos distintos hay de su casa a la biblioteca pasando por la plaza?'))
ex = [('7 rellenos y 4 tipos de pan', 7, 4), ('5 helados y 5 coberturas', 5, 5)]
rx = [a * c for _, a, c in ex]
assert rx == [28, 25]
F.resp('28', '25')
F.extra('🧩', 'Sin dibujar el árbol, ¿cuántos caminos tendría? Hazlo como en el modelo:',
        mira(fila(f'2 pantalones y 5 camisetas → 2 ramas × 5 ramas = {ok("10", 40)} caminos')) +
        grid([f'{t} → {cj(w=70)} caminos' for t, _, _ in ex], 1))
assert contar('SE', 'CP', 'FY') == 8
F.extra('🍽️', 'Menú de tres pasos: primero (<b>S</b>opa o <b>E</b>nsalada), segundo (<b>C</b>arne o <b>P</b>escado) y postre (<b>F</b>ruta o <b>Y</b>ogur). Escribe cada menú al final de su camino.',
        lado(arbol([['Sopa', 'Ensalada'], ['Carne', 'Pescado'], ['Fruta', 'Yogur']], hojas='vacio', dy=29, hojaw=80, gap_extra=26),
             f'<div class="fl">Hay {cj(w=50)} menús distintos.</div>'))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'La regla del producto', '✖️', NIV[2], 'contar combinaciones de dos y tres elecciones multiplicando las opciones de cada una')
assert prod(2, 4, 3) == 24
F.recuerda('Si hay que hacer <b>varias elecciones seguidas</b>, el número de combinaciones es el <b>producto</b> de las opciones de cada elección: es la <b>regla del producto</b>.',
           'Ejemplo: 2 entrantes, 4 platos y 3 postres → <span class="rec-ej">2 × 4 × 3 = 24 menús</span>')
filas = [('Pizza: 3 masas, 5 ingredientes, 2 tamaños', (3, 5, 2)), ('Bici: 4 colores, 2 manillares, 4 sillines', (4, 2, 4)),
         ('Viaje: 3 días, 2 hoteles, 2 excursiones', (3, 2, 2)), ('Coche: 6 colores, 3 motores, 3 tapicerías', (6, 3, 3))]
rf = [prod(*x) for _, x in filas]
assert rf == [30, 32, 12, 54]
F.resp('30', '32', '12', '54')
F.ej('📋', 'Completa la tabla con la operación y el número de combinaciones:',
     tabla(['Situación', 'Operación', 'Combinaciones'], [[t, '', ''] for t, _ in filas], cls='izq'))
assert 28 // 4 == 7 and 45 // 9 == 5 and 60 // (2 * 5) == 6
F.ej('🔍', 'Busca el número de opciones que falta:',
     grid([f'4 × {cj(w=50)} = 28 combinaciones',
           f'Hay 45 combinaciones de funda y protector de pantalla. Si hay 9 fundas, hay {cj(w=50)} protectores.',
           f'2 × 5 × {cj(w=50)} = 60 combinaciones'], 1))
assert 4 + 5 + 2 == 11 and prod(4, 5, 2) == 40
F.resp('40')
F.ej('🤔', 'Leo tiene <b>4 gorras</b>, <b>5 camisetas</b> y <b>2 pares de zapatillas</b>. Dice que puede vestirse de 4 + 5 + 2 = 11 maneras. ¿Qué ha hecho mal? ¿Cuántas maneras hay de verdad?',
     lineas(1) + f'<div class="fl" style="margin-top:8px">Maneras de vestirse: {cj(w=70)}</div>')
assert prod(3, 3, 4) == 36 and con_rep(range(10), 3) == 1000
F.resp('36', '1.000')
F.ej('🔐', 'Resuelve los problemas:',
     problema('En el viaje de fin de curso se elige un destino (Granada, Sevilla o Córdoba), un alojamiento (albergue, hotel o camping) y una actividad (museo, parque acuático, senderismo o tirolina). ¿Cuántos viajes distintos se pueden organizar?', 'a') +
     problema('Un candado tiene <b>3 ruedas</b> y cada rueda tiene las cifras del <b>0 al 9</b>. Las cifras se pueden repetir (por ejemplo, 5-5-0). ¿Cuántas combinaciones distintas tiene el candado?', 'b'))
ex = [('3 camisetas, 3 pantalones y 3 gorras', (3, 3, 3)), ('6 rellenos, 2 panes y 4 bebidas', (6, 2, 4))]
rx = [prod(*x) for _, x in ex]
assert rx == [27, 48] and prod(2, 3, 3) == 18
F.resp('27', '48')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'2 cascos, 3 bicis y 3 rutas → 2 × 3 × 3 = {ok("18", 40)} opciones')) +
        grid([f'{t} → {cj(w=120)} = {cj(w=60)} opciones' for t, _ in ex], 1))
assert con_rep(range(1, 10), 2) == 81
F.resp('81')
F.extra('🗝️', 'Resuelve el problema:',
        problema('La clave de una taquilla tiene <b>2 cifras</b>, cada una del <b>1 al 9</b>, y se pueden repetir. ¿Cuántas claves distintas hay?'))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Números con cifras: ¿se pueden repetir?', '🔢', NIV[2], 'contar los números que se forman con unas cifras, pudiendo repetirlas o sin repetirlas')
assert con_rep([1, 2, 3], 2) == 9 and sin_rep([1, 2, 3], 2) == 6
F.recuerda('Si las cifras <b>se pueden repetir</b>, cada posición tiene todas las opciones. Si <b>no se pueden repetir</b>, cada posición tiene una opción menos que la anterior.',
           'Ejemplo: números de 2 cifras con 1, 2 y 3 → con repetir 3 × 3 = 9; <span class="rec-ej">sin repetir 3 × 2 = 6</span>')
cif = [4, 5, 7, 8]
assert sin_rep(cif, 2) == 12 and con_rep(cif, 2) == 16
F.resp('12', '16')
X = '<span style="color:#c0392b;font-weight:800">✗</span>'
F.ej('📝', 'Escribe en la tabla todos los números de dos cifras que se forman con <b>4, 5, 7 y 8</b> <b>sin repetir</b> cifras (las casillas con ✗ tendrían la cifra repetida).',
     lado(tabla(['Decenas ↓ · Unidades →'] + [b(c) for c in cif], [[b(d)] + [X if d == u else '' for u in cif] for d in cif]),
          f'<div class="fl">¿Cuántos números hay? {cj(w=60)}</div><div class="fl">¿Y si se pudieran repetir las cifras? {cj(w=60)}</div>'))
c3 = [2, 6, 9]
nums = sorted(int(''.join(map(str, p))) for p in permutations(c3, 3))
assert len(nums) == 6 and max(nums) == 962 and min(nums) == 269
F.resp('962', '269')
F.ej('🌳', 'Completa el árbol para formar todos los números de <b>tres cifras distintas</b> con <b>2, 6 y 9</b>. Escribe cada número al final.',
     lado(arbol([['2', '6', '9'], ['', ''], ['']], hojas='vacio', dy=30, hojaw=70, vacias=(2, 3), mostrar_primero=False),
          f'<div class="fl">¿Cuántos números hay? {cj(w=50)}</div><div class="fl">El mayor: {cj(w=70)}</div><div class="fl">El menor: {cj(w=70)}</div>'))
filas = [([1, 2, 3, 4, 5], 2), ([3, 5, 7], 3), ([1, 3, 5, 7, 9], 3), ([2, 4, 6, 8], 3)]
rr = [(con_rep(c, k), sin_rep(c, k)) for c, k in filas]
assert rr == [(25, 20), (27, 6), (125, 60), (64, 24)]
F.resp('25', '20', '27', '125', '60', '64', '24')
F.ej('📋', 'Completa la tabla: ¿cuántos números se pueden formar?',
     tabla(['Cifras que se usan', 'Números de…', 'Pudiendo repetir', 'Sin repetir'],
           [[', '.join(map(str, c)), f'{k} cifras', '', ''] for c, k in filas]))
assert sin_rep([1, 2, 3, 4, 5, 6], 3) == 120
F.resp('120')
F.ej('🎟️', 'Resuelve el problema:',
     problema('Para un sorteo se hacen papeletas con números de <b>3 cifras</b> usando solo las cifras <b>1, 2, 3, 4, 5 y 6</b>, <b>sin repetir</b> ninguna cifra en la misma papeleta. ¿Cuántas papeletas distintas se pueden hacer?'))
assert sin_rep(range(6), 2) == 30 and sin_rep(range(7), 2) == 42 and con_rep(range(9), 2) == 81
F.resp('42', '81')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Con 6 cifras distintas (sin el 0), números de 2 cifras sin repetir → 6 × 5 = {ok("30", 40)}')) +
        grid([f'Con 7 cifras distintas (sin el 0), números de 2 cifras sin repetir → {cj(w=120)} = {cj(w=60)}',
              f'Con las cifras del 1 al 9, números de 2 cifras pudiendo repetir → {cj(w=120)} = {cj(w=60)}'], 1))
assert sin_rep(range(10), 3) == 720
F.resp('720')
F.extra('📱', 'Resuelve el problema:',
        problema('Marta elige un PIN de <b>3 cifras</b> para su candado de bici, con las cifras del <b>0 al 9</b> y <b>sin repetir</b> ninguna. (En un PIN el 0 sí puede ir delante: 015 vale.) ¿Cuántos PIN distintos puede elegir?'))

assert len(list(product([3, 6], repeat=2))) == 4 and sin_rep([4, 7, 9], 2) == 6
F.extra('✍️', 'Escribe todos los números, como en el modelo:',
        mira(fila(f'Con 3 y 6, de 2 cifras pudiendo repetir → {ok("33, 36, 63, 66", 150)} → 4 números')) +
        fila(f'Con 4, 7 y 9, de 2 cifras sin repetir → {cj(w=230)} → {cj(w=50)} números'))
F.extras.insert(0, F.extras.pop())  # corto: primero, para tapar el hueco de la página 1

# ───────── ficha 5 ─────────
F = T.ficha(5, '¿Importa el orden?', '🔀', NIV[3], 'distinguir cuándo importa el orden (puestos, cargos) y cuándo no (parejas, equipos), y contar en cada caso')
assert sin_rep('ABC', 2) == 6 and len(list(combinations('ABC', 2))) == 3
F.recuerda('Si el <b>orden importa</b> (1.º y 2.º puesto, delegado y subdelegado), AB y BA son distintos. Si <b>no importa</b> (una pareja, dos sabores), AB y BA son lo mismo: se cuenta la <b>mitad</b>.',
           'Ejemplo: 3 amigos A, B y C → puestos 1.º y 2.º: 3 × 2 = 6 &nbsp;·&nbsp; parejas: <span class="rec-ej">6 : 2 = 3 (AB, AC, BC)</span>')
sit = [('Elegir presidente y tesorero del club', 'SÍ'), ('Elegir 2 frutas para un batido', 'NO'),
       ('Elegir 2 compañeros para ir a la biblioteca', 'NO'), ('Dar a dos amigos el asiento de la ventanilla y el del pasillo', 'SÍ'),
       ('Formar un número de dos cifras', 'SÍ'), ('Elegir 2 libros para llevar de vacaciones', 'NO')]
F.ej('🎯', '¿Importa el orden? Rodea SÍ o NO:', rodear(sit, ['SÍ', 'NO']))
am = 5
assert am * (am - 1) == 20 and len(list(combinations(range(am), 2))) == 10
F.resp('20', '10')
nom = ['Ana', 'Bea', 'Carlos', 'Dani', 'Eva']
F.ej('👋', 'Cinco amigos se saludan: cada uno da la mano <b>una vez</b> a cada uno de los demás. Marca en la tabla las casillas de los saludos (nadie se saluda a sí mismo).',
     lado(tabla([''] + [b(n) for n in nom], [[b(n)] + [X if n == m else '' for m in nom] for n in nom]),
          f'<div class="fl">a) Casillas que marcas: {cj(w=50)}</div><div class="fl" style="line-height:1.5">b) Ana-Bea y Bea-Ana son el mismo saludo: cada saludo sale dos veces.</div><div class="fl">Saludos de verdad: {cj(w=50)}</div>'))
filas = [('Conductor y copiloto entre 6 amigos', True, 6), ('Parejas de baile entre 6 alumnos', False, 6),
         ('Capitán y subcapitán entre 8 jugadores', True, 8), ('Elegir 2 representantes (sin cargo) entre 8 candidatos', False, 8)]
rr = [n * (n - 1) if o else n * (n - 1) // 2 for _, o, n in filas]
assert rr == [30, 15, 56, 28]
assert rr[0] == sin_rep(range(6), 2) and rr[1] == len(list(combinations(range(6), 2)))
F.resp('30', '15', '56', '28')
F.ej('🏅', 'Completa la tabla:',
     tabla(['Situación', '¿Importa el orden?', 'Cuenta', 'Total'], [[t, '', '<span style="display:inline-block;min-width:110px"></span>', ''] for t, _, _ in filas], cls='izq'))
assert 4 * 10 * 10 == 400 and sin_rep([0, 1, 2, 3], 2, sin_cero_delante=True) == 9
F.resp('400')
F.ej('🚲', 'Resuelve los problemas:',
     problema('Las bicis de un club llevan un código de <b>una letra</b> (A, B, C o D) seguida de <b>dos cifras</b> del 0 al 9, que se pueden repetir (por ejemplo, B-07). ¿Cuántos códigos distintos hay?', 'a') +
     problema('¿Cuántos números de <b>dos cifras distintas</b> se pueden formar con <b>0, 1, 2 y 3</b>? (Cuidado: un número no empieza por 0.)', 'b'))
assert 4 * 3 // 2 == 6 and 7 * 6 // 2 == 21 and 9 * 8 // 2 == 36
F.resp('21', '36')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Parejas con 4 amigos → 4 × 3 = 12 → 12 : 2 = {ok("6", 40)} parejas')) +
        grid([f'Parejas con 7 amigos → {cj(w=150)} = {cj(w=60)} parejas',
              f'Liguilla de 9 equipos (cada pareja juega una vez) → {cj(w=150)} = {cj(w=60)} partidos'], 1))
assert sin_rep(range(7), 2) == 42
F.resp('42')
F.extra('⚽', 'Resuelve el problema:',
        problema('En una liguilla de <b>7 equipos</b>, cada equipo juega <b>dos veces</b> contra cada uno de los demás: una en su campo y otra en el campo del rival. ¿Cuántos partidos se juegan en total?'))

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de tablas de doble entrada, diagramas de árbol, regla del producto, cifras con y sin repetir y orden')
F.ej('🎯', 'Verdadero o falso:',
     vf([('Con 3 camisetas y 4 pantalones se pueden formar 7 conjuntos distintos.', False),
         ('En un diagrama de árbol, cada camino completo es una combinación.', True),
         ('Si las cifras no se pueden repetir, salen menos números que si se pueden repetir.', True),
         ('Elegir capitán y subcapitán da las mismas opciones que elegir dos jugadores para recoger los balones.', False),
         ('Con las cifras 1, 2 y 3, sin repetir, se pueden formar 6 números de tres cifras.', True)]))
assert sin_rep([1, 2, 3], 3) == 6
assert contar(['bus', 'metro'], ['mañana', 'tarde', 'noche']) == 6
F.ej('🚌', 'Irene va a la piscina en <b>bus</b> o en <b>metro</b>, y puede ir por la <b>mañana</b>, por la <b>tarde</b> o por la <b>noche</b>. Completa el árbol y escribe las combinaciones con las iniciales.',
     lado(arbol([['bus', 'metro'], ['mañana', 'tarde', 'noche']], vacias=(2,), hojas='vacio', hojaw=70, dy=30),
          f'<div class="fl">¿Cuántas combinaciones hay? {cj(w=50)}</div><div class="fl">¿En cuántas va por la tarde? {cj(w=50)}</div>'))
items = [('Menús con 4 primeros, 3 segundos y 3 postres', prod(4, 3, 3)),
         ('Números de 2 cifras con 2, 4, 6, 8 y 9, sin repetir', sin_rep([2, 4, 6, 8, 9], 2)),
         ('Números de 3 cifras con 1, 2, 3 y 4, pudiendo repetir', con_rep([1, 2, 3, 4], 3)),
         ('Parejas que se forman con 8 niños (el orden no importa)', len(list(combinations(range(8), 2))))]
assert [x for _, x in items] == [36, 20, 64, 28]
F.resp('36', '20', '64', '28')
F.ej('🧮', 'Calcula:', grid([f'{t} → {cj(w=70)}' for t, _ in items], 1))
assert len(list(combinations(range(6), 2))) == 15 and 3 * 9 == 27
F.resp('15', '27')
F.ej('🍨', 'Resuelve los problemas:',
     problema('Una heladería tiene <b>6 sabores</b>. ¿Cuántas copas de <b>2 bolas de sabores distintos</b> se pueden hacer? (Da igual qué bola va arriba.)', 'a') +
     problema('Las taquillas del gimnasio tienen un código de <b>una letra</b> (A, B o C) y <b>una cifra</b> del 1 al 9. ¿Cuántas taquillas pueden tener un código distinto?', 'b'))
assert prod(4, 3, 2) == 24 and prod(5, 4, 3) == 60 and prod(6, 5, 4) == 120
F.resp('60', '120')
F.extra('🥇', 'Podio de una carrera (1.º, 2.º y 3.º): completa como en el modelo.',
        mira(fila(f'4 corredores → 4 × 3 × 2 = {ok("24", 40)} podios')) +
        grid([f'5 corredores → {cj(w=130)} = {cj(w=60)} podios', f'6 corredores → {cj(w=130)} = {cj(w=60)} podios'], 1))
assert con_rep([1, 3, 5, 7, 9], 2) == 25
F.resp('25')
F.extra('👕', 'Resuelve el problema:',
        problema('Un club numera las camisetas con números de <b>2 cifras</b> usando solo <b>1, 3, 5, 7 y 9</b>, y las cifras <b>se pueden repetir</b> (el 77 vale). ¿Cuántas camisetas distintas puede numerar?'))

if __name__ == '__main__':
    main(T)
