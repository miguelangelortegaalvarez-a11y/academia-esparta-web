import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from fractions import Fraction as Fr
from decimal import Decimal as D
from collections import Counter
from _estadistica_svg import palotes, barajar, unica_max, unica_min, principal

T = Tema('estadistica', 'variables-y-frecuencias', 'Variables y frecuencias', 'Variables y frecuencias', 'ESTADISTICA', 'Estadística y probabilidad',
         css='.tb td{height:36px;padding:3px 10px}.tb th{padding:4px 10px}')


def rodea(items, a, b):
    """items = [(texto, valor)] con valor a o b: rodear una de las dos pastillas."""
    vals = [v for _, v in items]
    assert set(vals) == {a, b}
    assert not all(vals[i] != vals[i + 1] for i in range(len(vals) - 1)), 'alterna'
    return '<div class="vf">' + ''.join(
        f'<div class="vf-it"><span>{t}</span><span class="pills"><span class="pv">{a}</span><span class="pv">{b}</span></span></div>' for t, _ in items) + '</div>'


def datos(lista, cols=12):
    celdas = ''.join(f'<span style="display:inline-block;width:{100 / cols:.3f}%;text-align:center;font-weight:700">{x}</span>' for x in lista)
    return f'<div style="border:1.5px dashed #9bb5a4;border-radius:10px;padding:6px 10px;margin-bottom:10px;font-size:16.5px;line-height:1.9">{celdas}</div>'


def htabla(cab, filas):
    """Tabla horizontal: cab = cabecera (primera fila), filas = [(nombre, [celdas])]."""
    return tabla(cab, [[b(n)] + list(c) for n, c in filas], cls='izq')


def pct(fa, total):
    f = Fr(fa, total)
    d = D(f.numerator) / D(f.denominator)
    assert d * total == fa
    return f, d, d * 100


# ───────── ficha 1 ─────────
F = T.ficha(1, 'Población, muestra y variables', '🔎', NIV[1], 'población y muestra de un estudio, y variables cualitativas y cuantitativas')
F.recuerda('La <b>población</b> es todo el grupo que queremos estudiar; la <b>muestra</b> es la parte de la población a la que preguntamos.',
           'La <b>variable</b> es lo que se pregunta. Es <b>cualitativa</b> si la respuesta es una cualidad (color, deporte…) y <b>cuantitativa</b> si es un número (edad, peso…).',
           'Ejemplo: se pregunta su postre favorito a 40 de los 520 vecinos de un barrio → <span class="rec-ej">población: 520 vecinos · muestra: 40 vecinos · variable: postre favorito (cualitativa)</span>')
casos = ['Para conocer el libro favorito de los 450 alumnos de un colegio, se pregunta a 60 de ellos.',
         'Una fábrica hace 2.000 bombillas al día y prueba 25 para ver si funcionan bien.',
         'Un ayuntamiento quiere saber cuántas horas de deporte hacen los 8.400 jóvenes del pueblo y pregunta a 300.']
F.ej('🏫', 'Escribe la población y la muestra de cada estudio:',
     ''.join(f'<div class="fl"><b class="pl">{l})</b> {c}</div><div class="fl" style="margin:0 0 8px 22px">Población: {ln(200)} &nbsp; Muestra: {ln(200)}</div>'
             for l, c in zip('abc', casos)))
F.ej('🎨', '¿La variable es <b>cualitativa</b> (CL) o <b>cuantitativa</b> (CU)? Rodea:',
     rodea([('Color de los ojos', 'CL'), ('Número de hermanos', 'CU'), ('Deporte favorito', 'CL'), ('Estatura en centímetros', 'CU'),
            ('Peso de la mochila', 'CU'), ('Marca de las zapatillas', 'CL'), ('Minutos que tardas en llegar al cole', 'CU'), ('Instrumento que tocas', 'CL')], 'CL', 'CU'))
F.ej('✅', 'Verdadero o falso:',
     vf([('La muestra es una parte de la población.', True),
         ('La variable «número de goles» es cualitativa.', False),
         ('Para saber la comida favorita de todo un colegio, lo mejor es preguntar solo a los alumnos de 1.º.', False),
         ('La variable «país donde naciste» es cualitativa.', True),
         ('Si preguntamos a 30 alumnos de los 400 de un colegio, la población son esos 30 alumnos.', False)]))
F.ej('✏️', 'Escribe dos respuestas posibles de cada variable y de qué tipo es:',
     tabla(['Variable', 'Dos respuestas posibles', 'Tipo'],
           [[v, '<span style="display:inline-block;width:230px"></span>', '<span style="display:inline-block;width:130px"></span>']
            for v in ['Mascota que tienes', 'Libros que has leído este mes', 'Transporte para ir al cole', 'Temperatura de hoy']], cls='izq'))
F.extra('🎯', 'Queremos saber el deporte favorito de los alumnos de un colegio de 1.º a 6.º. Rodea la muestra que <b>mejor</b> representa a todo el colegio:',
        opciones(['30 alumnos de 1.º', '30 alumnos del equipo de fútbol', '5 alumnos de cada curso, de 1.º a 6.º', '30 alumnos de 6.º']))
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Se mide la estatura de 50 de los 600 alumnos de un instituto → población: {ok("600 alumnos", 110)} · muestra: {ok("50 alumnos", 100)} · variable: {ok("estatura", 80)} ({ok("cuantitativa", 100)})')) +
        f'<div class="fl"><b class="pl">a)</b> Se pregunta su color favorito a 80 de los 900 socios de un club.</div>'
        f'<div class="fl" style="margin-left:22px">Población: {ln(140)} Muestra: {ln(120)} Variable: {ln(120)} ({ln(110)})</div>'
        f'<div class="fl"><b class="pl">b)</b> Se cuentan las páginas de 12 de los 340 libros de la biblioteca del colegio.</div>'
        f'<div class="fl" style="margin-left:22px">Población: {ln(140)} Muestra: {ln(120)} Variable: {ln(120)} ({ln(110)})</div>')

# ───────── ficha 2 ─────────
F = T.ficha(2, 'Cuantitativas: discretas y continuas', '📏', NIV[2], 'variables cuantitativas discretas (se cuentan) y continuas (se miden)')
F.recuerda('Una variable cuantitativa es <b>discreta</b> si se <b>cuenta</b> (solo toma valores sueltos: 0, 1, 2…) y <b>continua</b> si se <b>mide</b> (puede tomar cualquier valor intermedio: 1,5 · 1,52…).',
           'Ejemplo: <span class="rec-ej">número de primos → discreta · horas que duermes → continua</span>')
F.ej('🔢', 'Rodea <b>D</b> si la variable es discreta o <b>C</b> si es continua:',
     rodea([('Número de goles en un partido', 'D'), ('Peso de un bebé al nacer', 'C'), ('Número de páginas de un libro', 'D'), ('Litros de agua de una piscina', 'C'),
            ('Número de alumnos de una clase', 'D'), ('Distancia de tu casa al cole', 'C'), ('Tiempo que tardas en correr 100 m', 'C'), ('Número de ventanas de un edificio', 'D')], 'D', 'C'))
F.ej('📋', 'Marca con una X el tipo de cada variable:',
     tabla(['Variable', 'Cualitativa', 'Cuantitativa discreta', 'Cuantitativa continua'],
           [['Sabor de helado favorito', '', '', ''], ['Número de mascotas', '', '', ''], ['Estatura', '', '', ''],
            ['Equipo de fútbol favorito', '', '', ''], ['Kilos de fruta que compra una familia', '', '', ''], ['Veces que vas al cine en un año', '', '', '']], cls='izq'))
F.ej('🚫', 'Piensa qué valores puede tomar cada variable y rodea:',
     f'<div class="fl"><b class="pl">a)</b> Los valores que <b>no</b> puede tomar «número de mascotas de un alumno»:</div>' +
     opciones(['3', '1,5', '0', ent(-1), '4', '2,25']) +
     f'<div class="fl" style="margin-top:8px"><b class="pl">b)</b> Los valores que <b>sí</b> puede tomar «estatura de un alumno de 6.º, en metros»:</div>' +
     opciones(['1,48', '0', '1,5', '14', '1,525', '1,39']))
F.ej('🧑‍🔬', 'Inventa una variable de cada tipo para hacer una encuesta en tu clase:',
     f'<div class="fl">Cualitativa: {ln(430)}</div><div class="fl">Cuantitativa discreta: {ln(350)}</div><div class="fl">Cuantitativa continua: {ln(350)}</div>')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Kilómetros que recorre un ciclista → se {ok("mide", 60)} → {ok("continua", 90)}')) +
        grid([f'Número de canastas de un partido → se {cj(w=70)} → {cj(w=100)}',
              f'Temperatura del agua del mar → se {cj(w=70)} → {cj(w=100)}',
              f'Número de letras de tu nombre → se {cj(w=70)} → {cj(w=100)}'], 1))
F.extra('✅', 'Verdadero o falso:',
        vf([('El número de hermanos de un alumno puede ser 2,5.', False),
            ('La duración de una película es una variable continua.', True),
            ('Todas las variables cuantitativas son discretas.', False),
            ('El color del pelo no es una variable cuantitativa.', True),
            ('El número de coches de un aparcamiento es una variable discreta.', True)]))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'Recuento y frecuencia absoluta', '🗂️', NIV[2], 'recuento con palotes, frecuencia absoluta y total de datos')
F.recuerda(f'Para hacer el <b>recuento</b> se pone una marca por cada dato, en grupos de cinco: {palotes(5)} = 5.',
           'La <b>frecuencia absoluta</b> de un valor es las veces que aparece. Todas juntas suman el <b>total de datos</b>.',
           'Ejemplo: datos A, B, A, A, C → <span class="rec-ej">A: 3 · B: 1 · C: 1 · total: 5</span>')
dep = {'F': 8, 'B': 6, 'N': 5, 'T': 3, 'P': 2}
unica_max(dep); unica_min(dep)
lista = barajar(dep, 31)
assert len(lista) == 24
F.resp('24')
F.ej('⚽', 'Deportes favoritos de los alumnos de 6.º A (F = fútbol, B = baloncesto, N = natación, T = tenis, P = pádel). Haz el recuento y completa:',
     datos(lista, 12) +
     htabla(['Deporte', 'Fútbol', 'Baloncesto', 'Natación', 'Tenis', 'Pádel', 'Total'], [('Recuento', [''] * 5 + ['—']), ('Frecuencia absoluta', [''] * 6)]) +
     grid([f'¿Cuántos alumnos hay en la clase? {cj()}', f'¿Cuál es el deporte menos elegido? {cj(w=110)}'], 1))
her = {0: 4, 1: 9, 2: 7, 3: 3, 4: 2}
lista = barajar(her, 7)
assert sum(her.values()) == 25 and sum(v for k, v in her.items() if k > 2) == 5 and 25 - her[0] == 21
F.resp('21', '25')
F.ej('👨‍👩‍👧', 'Número de hermanos de cada alumno de 6.º B. Haz la tabla y contesta:',
     datos(lista, 13) +
     htabla(['N.º de hermanos'] + [str(k) for k in her] + ['Total'], [('Recuento', [''] * 5 + ['—']), ('Frecuencia absoluta', [''] * 6)]) +
     grid([f'<b class="pl">a)</b> ¿Cuántos no tienen hermanos? {cj()}', f'<b class="pl">b)</b> ¿Cuántos tienen más de 2? {cj()}',
           f'<b class="pl">c)</b> ¿Cuántos tienen al menos uno? {cj()}', f'<b class="pl">d)</b> ¿Cuántos alumnos hay? {cj()}'], 2))
zumo = {'Naranja': 11, 'Piña': None, 'Melocotón': 8, 'Manzana': 4}
zumo['Piña'] = 30 - 11 - 8 - 4
assert zumo['Piña'] == 7
unica_max(zumo)
F.ej('🧃', 'Se preguntó a <b>30</b> alumnos su zumo favorito. Completa la frecuencia que falta y contesta:',
     htabla(['Zumo'] + list(zumo) + ['Total'], [('Frecuencia absoluta', ['' if k == 'Piña' else v for k, v in zumo.items()] + ['30'])]) +
     grid([f'¿Qué zumo es el más elegido? {cj(w=110)}', f'¿Cuántos <b>no</b> eligieron naranja? {cj()}'], 1))
F.resp('19')
assert 30 - 11 == 19
assert 26 - 6 - 6 * 2 == 8 and (50 - 18 - 12) // 2 == 10
F.ej('🚶', 'Resuelve los problemas:',
     problema('En 6.º C hay 26 alumnos. 6 vienen al cole andando, el doble vienen en coche y el resto en autobús. ¿Cuántos vienen en autobús?', 'a') +
     problema('En una encuesta a 50 personas sobre su fruta favorita, 18 eligieron fresa, 12 plátano y el resto se repartió a partes iguales entre manzana y pera. ¿Cuántas eligieron pera?', 'b'))
F.extra('🧩', '¿Qué número representa cada recuento? Completa como en el modelo:',
        mira(fila(f'{palotes(13)} &nbsp;=&nbsp; {ok("13", 50)}')) +
        grid([f'{palotes(17)} = {cj()}', f'{palotes(9)} = {cj()}', f'{palotes(22)} = {cj()}'], 3))
F.resp('17', '22')
F.extra('✏️', 'Dibuja el recuento de cada número con palotes en grupos de cinco:',
        grid([f'14 → {zona(40)}', f'8 → {zona(40)}', f'21 → {zona(40)}'], 3))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Frecuencia relativa', '➗', NIV[2], 'frecuencia relativa como fracción, decimal y porcentaje; suman 1 y 100 %')
F.recuerda('La <b>frecuencia relativa</b> es la frecuencia absoluta dividida entre el total de datos. Se escribe como <b>fracción</b>, como <b>decimal</b> o como <b>porcentaje</b>. Todas juntas suman <b>1</b>.',
           f'Ejemplo: 6 de 20 → <span class="rec-ej">{fr(6, 20)} = {fr(3, 10)} = 0,3 = 30 %</span>')
bici = {'Rojo': 10, 'Azul': 7, 'Negro': 5, 'Verde': 3}
assert sum(bici.values()) == 25
for v in bici.values():
    pct(v, 25)
assert [pct(v, 25)[1] for v in bici.values()] == [D('0.4'), D('0.28'), D('0.2'), D('0.12')]
F.resp('0,28', '28 %', '0,12', '12 %', '0,4', '40 %')
F.ej('🚲', 'Una tienda vendió <b>25</b> bicis en un mes. Completa la tabla de frecuencias relativas:',
     tabla(['Color', 'Frecuencia absoluta', 'Fracción', 'Decimal', 'Porcentaje'], [[k, v, '', '', ''] for k, v in bici.items()] + [['<b>Total</b>', '25', '', '', '']]))
hel = {'Chocolate': 35, 'Fresa': 20, 'Vainilla': None, 'Limón': 18}
hel['Vainilla'] = 100 - 35 - 20 - 18
assert hel['Vainilla'] == 27 and D('0.27') * 200 == 54
F.resp('27 %', '54')
F.ej('🍦', 'Completa el porcentaje que falta y contesta:',
     '<div style="display:flex;gap:30px;align-items:center;justify-content:center">' +
     tabla(['Sabor favorito', 'Porcentaje'], [[k, '' if k == 'Vainilla' else f'{v} %'] for k, v in hel.items()], cls='izq') +
     f'<div class="fl">Si se preguntó a <b>200</b> personas, ¿cuántas<br>eligieron vainilla? {cj()} personas</div></div>')
filas = [(Fr(3, 4), None, None), (None, '0,45', None), (None, None, '8 %'), (Fr(11, 20), None, None)]
assert D(3) / 4 == D('0.75') and Fr(45, 100) == Fr(9, 20) and Fr(8, 100) == Fr(2, 25) and D(11) / 20 == D('0.55')
F.resp('0,75', '75 %', '45 %', '0,08', '0,55', '55 %')
F.ej('🔄', 'Escribe cada frecuencia relativa de las otras dos formas (fracción simplificada):',
     tabla(['Fracción', 'Decimal', 'Porcentaje'], [[fr(f.numerator, f.denominator) if f else '', d or '', p or ''] for f, d, p in filas]))
assert pct(15, 25)[2] == 60 and pct(13, 20)[2] == 65
F.resp('60 %', '65 %')
F.ej('🐶', 'Resuelve el problema:',
     problema('En 6.º A hay 25 alumnos y 15 tienen mascota. En 6.º B hay 20 alumnos y 13 tienen mascota. ¿En qué clase es mayor el <b>porcentaje</b> de alumnos con mascota?'))
assert pct(9, 25)[1] == D('0.36') and pct(17, 20)[1] == D('0.85') and pct(3, 50)[1] == D('0.06') and pct(6, 40)[1] == D('0.15')
F.resp('0,85', '85 %', '0,06', '6 %', '0,15', '15 %', '0,66', '66 %')
assert pct(33, 50)[1] == D('0.66')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'9 de 25 → {fr(9, 25)} = {ok("0,36", 60)} = {ok("36 %", 60)}')) +
        grid([f'17 de 20 → {cj()} = {cj()}', f'3 de 50 → {cj()} = {cj()}', f'6 de 40 → {cj()} = {cj()}', f'33 de 50 → {cj()} = {cj()}'], 2))
F.extra('✅', 'Verdadero o falso:',
        vf([('Si la frecuencia relativa de un valor es 0,5, ese valor es la mitad de los datos.', True),
            ('Un 25 % es lo mismo que la cuarta parte de los datos.', True),
            ('Las frecuencias relativas de una tabla pueden sumar 1,2.', False),
            ('Si 5 de 10 alumnos llevan gafas, la frecuencia relativa es 5.', False),
            ('Una frecuencia relativa nunca es mayor que 1.', True)]))

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Tablas de frecuencias completas', '📋', NIV[3], 'tabla completa con frecuencia absoluta, relativa y porcentaje; del porcentaje a la cantidad y al total')
F.recuerda('Una tabla completa tiene, para cada valor, la <b>frecuencia absoluta</b>, la <b>relativa</b> y el <b>porcentaje</b>. La fila del total da: número de datos · 1 · 100 %.',
           'Del porcentaje a la cantidad: <b>cantidad = porcentaje × total</b>. Ejemplo: el 70 % de 60 → <span class="rec-ej">0,7 × 60 = 42</span>')
gol = {0: 3, 1: 6, 2: 5, 3: 4, 4: 2}
lista = barajar(gol, 5)
assert len(lista) == 20
rel = [pct(v, 20) for v in gol.values()]
assert [r[1] for r in rel] == [D('0.15'), D('0.3'), D('0.25'), D('0.2'), D('0.1')]
assert sum(v for k, v in gol.items() if k > 2) == 6 and pct(20 - gol[0], 20)[2] == 85
F.resp('0,15', '15 %', '0,3', '30 %', '0,25', '25 %', '0,2', '20 %', '0,1', '10 %', '85 %')
F.ej('⚽', 'Goles que marcó un equipo en cada uno de sus partidos de la temporada. Completa la tabla y contesta:',
     datos(lista, 10) +
     tabla(['Goles', 'Recuento', 'Frecuencia absoluta', 'Frecuencia relativa', 'Porcentaje'], [[k, '', '', '', ''] for k in gol] + [['<b>Total</b>', '', '', '', '']]) +
     f'<div class="fl" style="margin-top:6px">¿En qué porcentaje de partidos marcó algún gol? {cj(w=80)}</div>')
cole = {'Andando': 18, 'Autobús': None, 'Coche': None, 'Bici': None}
cole['Autobús'] = int(D('0.35') * 40)
cole['Coche'] = int(D('0.05') * 40)
cole['Bici'] = 40 - 18 - cole['Autobús'] - cole['Coche']
assert cole == {'Andando': 18, 'Autobús': 14, 'Coche': 2, 'Bici': 6}
assert pct(6, 40)[1] == D('0.15') and pct(18, 40)[1] == D('0.45')
F.resp('0,45', '45 %', '35 %', '0,05', '0,15', '15 %')
F.ej('🚌', 'Se preguntó a <b>40</b> alumnos cómo vienen al cole. Completa la tabla (empieza por lo que puedas calcular):',
     htabla(['Transporte', 'Andando', 'Autobús', 'Coche', 'Bici', 'Total'],
            [('Frecuencia absoluta', ['18', '', '', '', '40']), ('Frecuencia relativa', ['', '0,35', '', '', '']), ('Porcentaje', ['', '', '5 %', '', ''])]))
pue = {'Niños': 16, 'Jóvenes': 24, 'Adultos': 42, 'Mayores': 18}
assert sum(pue.values()) == 100
cant = {k: D(v) / 100 * 1200 for k, v in pue.items()}
assert list(cant.values()) == [192, 288, 504, 216]
F.resp('192', '288', '504', '216', '18 %')
F.ej('🏘️', 'Un pueblo tiene <b>1.200</b> habitantes. Completa el porcentaje que falta y cuántos habitantes hay de cada edad:',
     htabla(['Edad'] + list(pue), [('Porcentaje', ['' if k == 'Mayores' else f'{v} %' for k, v in pue.items()]), ('Habitantes', [''] * 4)]))
assert D(12) / D('0.48') == 25 and D(50) / (1 - D('0.32') - D('0.43')) == 200
F.resp('25', '200')
F.ej('🔍', 'Resuelve los problemas:',
     problema('En una clase, 12 alumnos llevan gafas, y son el 48 % de la clase. ¿Cuántos alumnos hay en la clase?', 'a') +
     problema('En una encuesta, el 32 % eligió la playa, el 43 % la montaña y el resto, que son 50 personas, la ciudad. ¿A cuántas personas se preguntó?', 'b'))
assert D('0.65') * 80 == 52 and D('0.34') * 50 == 17 and D('0.09') * 300 == 27 and D('0.55') * 120 == 66
F.resp('17', '27', '66')
F.extra('🧩', 'Calcula la cantidad como en el modelo:',
        mira(fila(f'El 65 % de 80 → 0,65 × 80 = {ok("52", 50)}')) +
        grid([f'El 34 % de 50 = {cj()}', f'El 9 % de 300 = {cj()}', f'El 55 % de 120 = {cj()}'], 3))
F.extra('✅', 'Verdadero o falso:',
        vf([('Si un valor tiene frecuencia relativa 0,4 en 30 datos, aparece 12 veces.', True),
            ('Si el 50 % de 30 alumnos lleva gafas, son 15 alumnos.', True),
            ('En una tabla de 50 datos, la frecuencia relativa de un valor que aparece 5 veces es 0,5.', False),
            ('Los porcentajes de una tabla de frecuencias pueden sumar 90 %.', False),
            ('Si el 20 % de una clase son 5 alumnos, en la clase hay 25 alumnos.', True)]))

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de población y muestra, tipos de variables y tablas de frecuencias')
F.ej('🎯', 'Verdadero o falso:',
     vf([('La muestra es todo el grupo que se quiere estudiar.', False),
         ('«Número de primos» es una variable cuantitativa discreta.', True),
         ('«Litros de leche que bebe una familia en una semana» es una variable continua.', True),
         ('Los porcentajes de una tabla de frecuencias suman 100 %.', True),
         ('«Fruta favorita» es una variable cuantitativa.', False)]))
est = {1: 1, 2: 2, 3: 6, 4: 9, 5: 7}
lista = barajar(est, 12)
assert len(lista) == 25
rel = [pct(v, 25) for v in est.values()]
assert [r[1] for r in rel] == [D('0.04'), D('0.08'), D('0.24'), D('0.36'), D('0.28')]
assert pct(est[4] + est[5], 25)[2] == 64
F.resp('0,04', '4 %', '0,08', '8 %', '0,24', '24 %', '0,36', '36 %', '0,28', '28 %', '64 %')
F.ej('⭐', 'Estrellas (de 1 a 5) que dieron los clientes de un restaurante. Completa la tabla y contesta:',
     datos(lista, 13) +
     tabla(['Estrellas', 'Frecuencia absoluta', 'Frecuencia relativa', 'Porcentaje'], [[k, '', '', ''] for k in est] + [['<b>Total</b>', '', '', '']]) +
     f'<div class="fl" style="margin-top:6px"><b class="pl">a)</b> ¿Qué porcentaje de clientes dio 4 o más estrellas? {cj(w=80)}</div>'
     f'<div class="fl"><b class="pl">b)</b> ¿De qué tipo es la variable «número de estrellas»? {ln(220)}</div>')
assert pct(49, 140)[2] == 35
F.resp('35 %')
F.ej('🎬', 'Un cine quiere saber qué opinan sus 3.500 espectadores del mes y pregunta a 140 de ellos. A 49 les gustó mucho el cine.',
     f'<div class="fl"><b class="pl">a)</b> Población: {ln(200)} &nbsp; Muestra: {ln(200)}</div>'
     f'<div class="fl"><b class="pl">b)</b> ¿Qué porcentaje de la muestra dijo que le gustó mucho? {cj(w=80)}</div>')
assert D('0.38') * 450 - D('0.22') * 450 == 72 and D(26) / D('0.40') == 65
F.resp('72', '65')
F.ej('🏊', 'Resuelve los problemas:',
     problema('En un colegio de 450 alumnos, el 22 % hace natación y el 38 % juega al fútbol. ¿Cuántos alumnos más hay en fútbol que en natación?', 'a') +
     problema('En una encuesta, 26 personas, que son el 40 % del total, prefieren el verano. ¿Cuántas personas respondieron a la encuesta?', 'b'))
tab = {'A': 12, 'B': None, 'C': 9, 'D': None}
tab['B'] = int(D('0.3') * 50)
tab['D'] = 50 - 12 - 15 - 9
assert tab['D'] == 14
F.resp('0,24', '15', '0,18', '14', '0,28')
F.extra('📋', 'Completa la tabla de <b>50</b> datos:',
        htabla(['Valor', 'A', 'B', 'C', 'D', 'Total'], [('Frecuencia absoluta', ['12', '', '9', '', '50']), ('Frecuencia relativa', ['', '0,3', '', '', '1'])]))
F.extra('🔢', 'Rodea <b>CL</b> (cualitativa), <b>D</b> (discreta) o <b>C</b> (continua):',
        '<div class="vf">' + ''.join(f'<div class="vf-it"><span>{t}</span><span class="pills"><span class="pv">CL</span><span class="pv">D</span><span class="pv">C</span></span></div>'
                                     for t in ['Número de móviles en casa', 'Tiempo que pasas leyendo al día', 'Asignatura favorita', 'Número de dientes que se te han caído', 'Peso de una sandía'])
        + '</div>')

if __name__ == '__main__':
    principal(T)
