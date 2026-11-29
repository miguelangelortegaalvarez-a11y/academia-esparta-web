import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from fractions import Fraction as Fr
from decimal import Decimal as D
from _estadistica_svg import (barras, lineas, sectores, circulo_marcas, pictograma, iconos, VIVO, unica_max, unica_min, principal)

T = Tema('estadistica', 'graficos-estadisticos', 'Gráficos estadísticos', 'Gráficos estadísticos', 'ESTADISTICA', 'Estadística y probabilidad',
         css='.tb td{height:36px;padding:3px 10px}.tb th{padding:4px 10px}.lado{display:flex;gap:18px;align-items:center;justify-content:space-between}'
             '.lado>.it2{flex:1;font-size:16px;line-height:2.1}')


def lado(svg, html):
    return f'<div class="lado"><div>{svg}</div><div class="it2">{html}</div></div>'


def htabla(cab, filas):
    return tabla(cab, [[b(n)] + list(c) for n, c in filas], cls='izq')


def rodea(items, ops):
    vals = [v for _, v in items]
    assert set(vals) == set(ops), 'falta alguna opción'
    if len(ops) == 2:
        assert not all(vals[i] != vals[i + 1] for i in range(len(vals) - 1)), 'alterna'
    return '<div class="vf">' + ''.join(
        f'<div class="vf-it"><span>{t}</span><span class="pills">' + ''.join(f'<span class="pv">{o}</span>' for o in ops) + '</span></div>' for t, _ in items) + '</div>'


def grados(fa, total):
    g = Fr(fa, total) * 360
    assert g.denominator == 1, (fa, total, g)
    return int(g)


def pct_dec(fa, total):
    f = Fr(fa, total)
    d = D(f.numerator) / D(f.denominator)
    assert d * total == fa
    return d


# ───────── ficha 1 ─────────
F = T.ficha(1, 'El diagrama de barras', '📊', NIV[1], 'leer un diagrama de barras con escala de 2 en 2 y de 10 en 10, y dibujarlo a partir de una tabla')
F.recuerda('En un <b>diagrama de barras</b> cada barra es una categoría y su <b>altura</b> es la frecuencia. Se lee en el eje vertical: mira a qué línea llega la barra.',
           'Si la barra llega a <b>mitad</b> de dos líneas, vale el número de en medio. Ejemplo: líneas de 2 en 2, barra entre el 10 y el 12 → <span class="rec-ej">11</span>')
fru = {'Manzana': 7, 'Plátano': 4, 'Fresa': 9, 'Naranja': 3, 'Uva': 5}
unica_max(fru); unica_min(fru)
assert sum(fru.values()) == 28
F.resp('28')
g1 = barras(list(fru), [('N.º de alumnos', 0, list(fru.values()))], 10, 2, 'Fruta favorita de los alumnos de 6.º B', 'N.º de alumnos', 'Fruta', W=400, H=280)
F.ej('🍎', 'Observa el diagrama de barras y contesta:',
     lado(g1, f'<b class="pl">a)</b> ¿Cuántos eligieron fresa? {cj()}<br><b class="pl">b)</b> ¿Qué fruta es la menos elegida?<br>{cj(w=130)}<br>'
              f'<b class="pl">c)</b> ¿Cuántos más eligieron manzana que uva? {cj()}<br><b class="pl">d)</b> ¿Cuántos alumnos hay en 6.º B? {cj()}'))
F.ej('✅', 'Mira el mismo diagrama. Verdadero o falso:',
     vf([('La fresa es la fruta más elegida.', True),
         ('Entre la manzana y la fresa suman 16 alumnos.', True),
         ('El plátano lo eligieron 5 alumnos.', False),
         ('La uva la eligieron más alumnos que la manzana.', False)]))
mas = {'Perro': 12, 'Gato': 8, 'Pez': 3, 'Pájaro': 6, 'Ninguna': 11}
assert sum(mas.values()) == 40
F.ej('🐾', 'Dibuja el diagrama de barras con los datos de la tabla. Colorea las barras de <b>azul</b>, como dice la leyenda.',
     htabla(['Mascota'] + list(mas), [('N.º de alumnos', list(mas.values()))]) +
     '<div class="cen" style="margin-top:6px">' + barras(list(mas), [('N.º de alumnos', 1, [0] * 5)], 14, 1, 'Mascotas de los alumnos de 6.º', 'N.º de alumnos', 'Mascota', W=560, H=300, vacio=True, marcas_cada=2) + '</div>')
lib = {'3.º': 35, '4.º': 50, '5.º': 45, '6.º': 60}
assert sum(lib.values()) == 190
unica_max(lib); unica_min(lib)
F.resp('190')
g2 = barras(list(lib), [('Libros leídos', 2, list(lib.values()))], 70, 10, 'Libros leídos en noviembre por curso', 'N.º de libros', 'Curso', W=380, H=235)
F.extra('📚', 'Lee el diagrama (las líneas van de 10 en 10) y contesta:',
        lado(g2, f'<b class="pl">a)</b> ¿Cuántos libros leyó 3.º? {cj()}<br><b class="pl">b)</b> ¿Qué curso leyó más? {cj(w=70)}<br>'
                 f'<b class="pl">c)</b> ¿Cuántos libros leyeron entre todos? {cj(w=70)}'))
F.extra('🧩', 'Completa como en el modelo (las líneas van de 2 en 2):',
        mira(fila(f'La barra llega a mitad entre el 14 y el 16 → vale {ok("15", 50)}')) +
        grid([f'Entre el 20 y el 22 → {cj()}', f'Entre el 8 y el 10 → {cj()}', f'Entre el 30 y el 32 → {cj()}'], 3))
F.resp('21', '31')

# ───────── ficha 2 ─────────
F = T.ficha(2, 'El gráfico de líneas', '📈', NIV[2], 'leer y dibujar gráficos de líneas, ver cuándo sube o baja un dato y comparar dos líneas')
F.recuerda('El <b>gráfico de líneas</b> sirve para ver cómo <b>cambia</b> un dato con el tiempo. Cada punto es un valor: si la línea sube, el dato aumenta; si baja, disminuye.',
           'Ejemplo: de 13 °C el lunes a 17 °C el martes → <span class="rec-ej">sube 4 °C</span>')
tem = {'Ene': 17, 'Feb': 18, 'Mar': 20, 'Abr': 22, 'May': 25, 'Jun': 29}
v = list(tem.values())
subidas = [v[i + 1] - v[i] for i in range(5)]
assert max(subidas) == 4 and subidas.count(4) == 1 and v[-1] - v[0] == 12
assert sum(1 for x in v if x > 21) == 3
unica_max(tem)
F.resp('12')
g = lineas(list(tem), [('Temperatura (°C)', 0, v)], 30, 2, 'Temperatura máxima media en Málaga', 'Grados (°C)', 'Mes', W=400, H=265, ymin=14)
F.ej('🌡️', 'Observa el gráfico (el eje vertical empieza en 14 °C) y contesta:',
     lado(g, f'<b class="pl">a)</b> ¿En qué mes hizo más calor? {cj(w=90)}<br><b class="pl">b)</b> ¿Cuántos meses pasaron de {nw("21 °C")}? {cj()}<br>'
             f'<b class="pl">c)</b> ¿Entre qué dos meses seguidos subió más?<br>{cj(w=90)} y {cj(w=90)}<br><b class="pl">d)</b> ¿Cuántos grados subió de enero a junio? {cj()}'))
F.ej('📋', 'Lee en el gráfico anterior la temperatura de cada mes y completa la tabla:',
     htabla(['Mes'] + list(tem), [('Temperatura (°C)', [''] * 6)]))
assert 31 - 24 == 7 and 15 - 9 == 6 and 40 - 28 == 12 and 81 - 63 == 18
F.resp('12', '18')
F.ej('🧩', 'Escribe si el dato sube o baja y cuánto, como en el modelo:',
     mira(fila(f'De 14 a 23 → {ok("sube", 60)} {ok("9", 40)}')) +
     grid([f'De 31 a 24 → {cj(w=70)} {cj(w=50)}', f'De 9 a 15 → {cj(w=70)} {cj(w=50)}', f'De 40 a 28 → {cj(w=70)} {cj(w=50)}', f'De 63 a 81 → {cj(w=70)} {cj(w=50)}'], 2))
sol = [30, 45, 70, 90, 85, 50]
luna = [50, 55, 70, 80, 95, 40]
iguales = [i for i in range(6) if sol[i] == luna[i]]
assert iguales == [2] and sol.index(max(sol)) == 3 and sol.count(max(sol)) == 1 and luna[4] > sol[4]
assert sol[5] + luna[5] == 90
F.ej('🍦', 'Helados vendidos por dos heladerías (las líneas van de 10 en 10). Lee el gráfico y contesta:',
     lado(lineas(['Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep'], [('Heladería Sol', 5, sol), ('Heladería Luna', 4, luna)], 100, 10,
                 'Helados vendidos al día (media de cada mes)', 'Helados al día', 'Mes', W=370, H=255, marcas_cada=2),
          f'<b class="pl">a)</b> Mes en que vendieron lo mismo: {cj(w=70)}<br><b class="pl">b)</b> La que vendió más en agosto: {cj(w=70)}<br>'
          f'<b class="pl">c)</b> Mes en que más vendió Sol: {cj(w=70)}<br><b class="pl">d)</b> Helados de las dos en septiembre: {cj()}'))
F.resp('90')
pla = [2, 5, 9, 11, 16, 20]
cre = [pla[i + 1] - pla[i] for i in range(5)]
assert max(cre) == 5 and cre.count(5) == 1 and pla[-1] - pla[0] == 18
F.ej('🌱', 'Dibuja el gráfico de líneas de la altura de una planta: marca cada punto y únelos con una línea <b>verde</b>. Después contesta.',
     lado(lineas([str(i) for i in range(1, 7)], [('Altura (cm)', 2, pla)], 20, 1, 'Altura de una planta de judía', 'Altura (cm)', 'Semana', W=420, H=290, vacio=True, marcas_cada=2),
          '<div class="cen">' + tabla(['Semana', 'Altura (cm)'], [[i + 1, x] for i, x in enumerate(pla)]) + '</div>') +
     fila(f'¿Entre qué semanas creció más? Entre la {cj(w=44)} y la {cj(w=44)} &nbsp;&nbsp; En total creció {cj()} cm'))
F.extra('✅', 'Mira el gráfico de las heladerías. Verdadero o falso:',
        vf([('Las dos heladerías venden más en verano que en abril.', True),
            ('De agosto a septiembre bajaron las ventas de las dos.', True),
            ('La heladería Luna vendió menos que la Sol en todos los meses.', False),
            ('En mayo la heladería Sol vendió 55 helados.', False)]))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'Pictogramas', '🖼️', NIV[2], 'leer y dibujar pictogramas en los que cada dibujo vale varias unidades, con medios dibujos')
F.recuerda(f'En un <b>pictograma</b> cada dibujo vale una cantidad, que dice la <b>leyenda</b>. Medio dibujo vale la mitad.',
           f'Ejemplo: si {iconos(2, "manzana", 2, 24)} = 10 kg, entonces {iconos(7, "manzana", 2, 24)} → <span class="rec-ej">3 × 10 + 5 = 35 kg</span>')
lb = {'Lunes': 8, 'Martes': 5, 'Miércoles': 6, 'Jueves': 11, 'Viernes': 3}
val = {k: n * 5 for k, n in lb.items()}
assert list(val.values()) == [40, 25, 30, 55, 15] and sum(val.values()) == 165
unica_max(val)
F.resp('165', '55', '25')
F.ej('📚', 'Libros prestados en la biblioteca del cole. Lee el pictograma, completa la tabla y contesta:',
     pictograma([(k, n) for k, n in lb.items()], 'libro', 1, '10 libros', 'Libros prestados cada día') +
     htabla(['Día'] + list(lb), [('Libros', [''] * 5)]) +
     grid([f'¿Qué día se prestaron más libros? {cj(w=100)}', f'¿Cuántos libros en toda la semana? {cj(w=70)}'], 1))
assert Fr(90, 20) == Fr(9, 2) and Fr(33, 6) == Fr(11, 2) and 8 * Fr(13, 2) == 52
F.resp('4,5', '5,5', '52')
F.ej('🤔', 'Piensa y completa:',
     f'<div class="fl"><b class="pl">a)</b> Cada dibujo vale 20. Para representar 90 hacen falta {cj()} dibujos.</div>'
     f'<div class="fl"><b class="pl">b)</b> Cada dibujo vale 6. Para representar 33 hacen falta {cj()} dibujos.</div>'
     f'<div class="fl"><b class="pl">c)</b> Cada dibujo vale 8. Seis dibujos y medio valen {cj()}.</div>')
dep = {'Fútbol': 12, 'Baloncesto': 20, 'Natación': 6, 'Tenis': 14}
nd = {k: Fr(v, 4) for k, v in dep.items()}
assert [str(x) for x in nd.values()] == ['3', '5', '3/2', '7/2']
F.resp('1,5', '3,5')
F.ej('✏️', f'Haz el pictograma. Cada {iconos(2, "persona", 4, 24)} vale <b>4 alumnos</b>. Escribe cuántos dibujos van en cada fila y dibújalos (medio dibujo = 2 alumnos).',
     tabla(['Deporte', 'Alumnos', 'N.º de dibujos', 'Dibujos'],
           [[k, v, '', '<span style="display:inline-block;width:250px"></span>'] for k, v in dep.items()], cls='izq'))
assert 12 * Fr(9, 2) - 12 * 3 == 18
F.resp('18')
F.ej('🍎', 'Resuelve el problema:',
     problema('En un pictograma de la cosecha de una huerta, cada dibujo vale 12 kg. El árbol A tiene cuatro dibujos y medio y el árbol B tiene tres dibujos. ¿Cuántos kilos más dio el árbol A que el B?'))
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Cada dibujo vale 6 → cuatro dibujos y medio = {ok("27", 50)}')) +
        grid([f'Cada dibujo vale 4 → dos dibujos y medio = {cj()}', f'Cada dibujo vale 100 → siete dibujos y medio = {cj(w=70)}'], 1))
F.resp('750')
mus = {'Viernes': 5, 'Sábado': 9, 'Domingo': 12}
assert [n * 25 for n in mus.values()] == [125, 225, 300] and sum(n * 25 for n in mus.values()) == 650
F.resp('125', '225', '650')
F.extra('🏛️', 'Visitantes de un museo el fin de semana. Contesta:',
        pictograma([(k, n) for k, n in mus.items()], 'persona', 5, '50 visitantes', 'Visitantes del museo') +
        grid([f'Viernes: {cj(w=70)}', f'Sábado: {cj(w=70)}', f'Total de los tres días: {cj(w=70)}'], 3))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'El diagrama de sectores', '🥧', NIV[2], 'ángulo de cada sector = frecuencia relativa × 360°; leer sectores con grados y con porcentajes')
F.recuerda('En un <b>diagrama de sectores</b> el círculo entero (360°) es el total. Cada sector mide: <b>ángulo = frecuencia relativa × 360°</b>.',
           f'Ejemplo: 3 de 10 alumnos → {fr(3, 10)} = 0,3 → <span class="rec-ej">0,3 × 360° = 108°</span>')
dep = {'Fútbol': 10, 'Baloncesto': 14, 'Natación': 8, 'Tenis': 6, 'Pádel': 2}
assert sum(dep.values()) == 40
ang = {k: grados(v, 40) for k, v in dep.items()}
assert list(ang.values()) == [90, 126, 72, 54, 18] and sum(ang.values()) == 360
F.resp('0,35', '126°', '0,2', '72°', '0,15', '54°', '0,05', '18°', '90°')
F.ej('📐', 'Deporte favorito de <b>40</b> alumnos. Calcula la frecuencia relativa y el ángulo de cada sector:',
     tabla(['Deporte', 'Alumnos', 'Frecuencia relativa', 'Ángulo del sector'], [[k, v, '', ''] for k, v in dep.items()] + [['<b>Total</b>', '40', '', '']], cls='izq'))
via = [('Playa', 150, 3), ('Montaña', 90, 2), ('Ciudad', 72, 1), ('Campo', 48, 5)]
per = {n: Fr(g, 360) * 120 for n, g, _ in via}
assert [int(x) for x in per.values()] == [50, 30, 24, 16]
F.resp('50', '30', '24', '16')
F.ej('🗺️', 'Se preguntó a <b>120</b> personas dónde prefieren ir de vacaciones. Calcula cuántas eligieron cada lugar:',
     lado(sectores([(n, g, c, f'{g}°') for n, g, c in via], r=95, titulo='Lugar favorito de vacaciones'),
          ''.join(f'{n}: {cj()} personas<br>' for n, _, _ in via) + f'¿Qué fracción eligió montaña? {cj()}'))
des = [('Leche con cacao', 40, 0), ('Zumo', 25, 3), ('Fruta', 20, 2), ('Otros', 15, 4)]
assert sum(p for _, p, _ in des) == 100
assert D(40) / 100 * 360 == 144 and D(25) / 100 * 360 == 90 and D(20) / 100 * 260 == 52 and D(40) / 100 * 260 == 104
F.resp('144°', '104', '52')
F.ej('🥛', 'Desayuno favorito de <b>260</b> personas. Lee el gráfico y contesta:',
     lado(sectores([(n, p * Fr(36, 10), c, f'{p} %') for n, p, c in des], r=95, titulo='Desayuno favorito'),
          f'<b class="pl">a)</b> ¿Cuántos grados mide el sector de leche con cacao? {cj()}<br><b class="pl">b)</b> ¿Y el de zumo? {cj()}<br>'
          f'<b class="pl">c)</b> ¿Cuántas personas eligieron leche con cacao? {cj()}<br><b class="pl">d)</b> ¿Y fruta? {cj()}'))
assert Fr(100, 360) * 72 == 20
F.resp('20')
F.ej('🎨', 'Resuelve el problema:',
     problema('En un diagrama de sectores sobre el color favorito de 72 alumnos, el sector del color azul mide 100°. ¿Cuántos alumnos eligieron el azul?'))
assert grados(27, 60) == 162 and grados(14, 40) == 126 and grados(26, 40) == 234 and grados(22, 40) == 198
F.resp('126°', '234°', '198°')
F.extra('🧩', 'Calcula el ángulo del sector como en el modelo:',
        mira(fila(f'27 de 60 → 0,45 × 360° = {ok("162°", 60)}')) +
        grid([f'14 de 40 → {cj(w=70)}', f'26 de 40 → {cj(w=70)}', f'22 de 40 → {cj(w=70)}'], 3))
F.extra('✅', 'Verdadero o falso:',
        vf([('Un sector de 180° es la mitad del total.', True),
            ('Si un sector es el 10 %, mide 36°.', True),
            ('Los ángulos de todos los sectores suman 100°.', False),
            ('Un sector de 90° es la tercera parte del círculo.', False)]))

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Dibujar sectores y elegir el gráfico', '🧭', NIV[3], 'dibujar un diagrama de sectores, elegir el gráfico adecuado y comparar gráficos de grupos distintos')
F.recuerda('<b>Barras</b>: comparar cantidades de varias categorías. &nbsp;<b>Líneas</b>: ver cómo cambia algo con el tiempo. &nbsp;<b>Sectores</b>: ver qué parte del total es cada categoría.',
           'Ejemplo: «peso de un bebé cada mes» → <span class="rec-ej">gráfico de líneas</span>')
F.ej('🧭', '¿Qué gráfico es el más adecuado? Rodea <b>B</b> (barras), <b>L</b> (líneas) o <b>S</b> (sectores):',
     rodea([('Temperatura de una ciudad a cada hora del día', 'L'), ('Qué parte de su paga gasta Ana en cada cosa', 'S'),
            ('Goles marcados por cada jugador de un equipo', 'B'), ('Cómo ha crecido un pueblo desde el año 2000 hasta hoy', 'L'),
            ('Porcentaje de votos de cada candidato a delegado', 'S'), ('Número de alumnos de cada curso de un colegio', 'B')], ['B', 'L', 'S']))
col = [('Rojo', 6, 0), ('Azul', 5, 1), ('Verde', 4, 2), ('Amarillo', 3, 3)]
assert sum(n for _, n, _ in col) == 18 and [grados(n, 18) for _, n, _ in col] == [120, 100, 80, 60]
F.resp('120°', '100°', '80°', '60°')
ley = ''.join(f'<span style="display:inline-block;width:15px;height:15px;border-radius:3px;background:{VIVO[c][0]};border:1.8px solid {VIVO[c][1]};vertical-align:middle"></span> {n}&nbsp;&nbsp; ' for n, _, c in col)
F.ej('🖍️', 'Color favorito de <b>18</b> alumnos. Calcula los grados de cada sector, dibújalos en el círculo (cada marca son 10°) y colorea cada sector con su color.',
     lado(tabla(['Color', 'Alumnos', 'Grados'], [[n, v, ''] for n, v, _ in col], cls='izq') + f'<div style="margin-top:6px;font-size:15.5px">{ley}</div>',
          '<div class="cen">' + circulo_marcas(r=105, titulo='Color favorito de 18 alumnos') + '</div>'))
A = [('Fútbol', 50, 1), ('Baloncesto', 30, 5), ('Otros', 20, 4)]
B = [('Fútbol', 25, 1), ('Baloncesto', 50, 5), ('Otros', 25, 4)]
assert D(50) / 100 * 20 == 10 and D(25) / 100 * 28 == 7
F.ej('🔍', 'Deporte favorito en dos clases: 6.º A tiene <b>20</b> alumnos y 6.º B tiene <b>28</b>. Verdadero o falso:',
     '<div class="fig">' + sectores([(n, p * Fr(36, 10), c, f'{p} %') for n, p, c in A], r=60, titulo='6.º A (20 alumnos)') +
     sectores([(n, p * Fr(36, 10), c, f'{p} %') for n, p, c in B], r=60, titulo='6.º B (28 alumnos)') + '</div>' +
     vf([('En 6.º A, 10 alumnos prefieren el fútbol.', True),
         ('En 6.º B, 7 alumnos prefieren el fútbol.', True),
         ('En 6.º A hay el doble de futboleros que en 6.º B.', False),
         ('Si un sector es más grande, siempre hay más alumnos, aunque las clases sean distintas.', False)]))
tb = [6, 9, 4, 7]
opc = {'A': [6, 7, 4, 9], 'B': [6, 9, 4, 7], 'C': [6, 9, 5, 7]}
assert [k for k, v in opc.items() if v == tb] == ['B']
F.ej('📊', '¿Qué diagrama corresponde a la tabla? Rodea la letra:',
     htabla(['Día', 'Lunes', 'Martes', 'Miércoles', 'Jueves'], [('Bocadillos vendidos', tb)]) +
     '<div class="fig">' + ''.join(f'<div>{barras(["L", "M", "X", "J"], [("Bocadillos", i + 1, v)], 10, 1, k + " · Bocadillos vendidos", "Bocadillos", "Día", W=205, H=205, marcas_cada=2)}</div>'
                                    for i, (k, v) in enumerate(opc.items())) + '</div>' + '<div style="display:flex;justify-content:center">' + opciones(['A', 'B', 'C']) + '</div>')
F.extra('✅', 'Verdadero o falso:',
        vf([('Para ver cómo cambia tu estatura cada año va mejor un gráfico de líneas.', True),
            ('Un pictograma se parece a un diagrama de barras hecho con dibujos.', True),
            ('En un diagrama de sectores se ve muy bien cómo cambia algo mes a mes.', False),
            ('En un diagrama de barras, la barra más ancha es la de más frecuencia.', False)]))
assert grados(14, 36) == 140 and grados(9, 36) == 90
F.resp('140°')
F.extra('🧩', 'Calcula los grados como en el modelo:',
        mira(fila(f'24 alumnos → 360° : 24 = 15° cada alumno → 7 alumnos = 7 × 15° = {ok("105°", 60)}')) +
        grid([f'36 alumnos → 14 alumnos = {cj(w=70)}', f'45 alumnos → 12 alumnos = {cj(w=70)}'], 2))
assert grados(12, 45) == 96 and grados(7, 24) == 105
F.resp('96°')

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de diagramas de barras, gráficos de líneas y diagramas de sectores')
ni = [12, 9, 14, 10]
na = [10, 13, 11, 8]
assert na.index(max(na)) == 1 and na.count(max(na)) == 1 and ni[2] + na[2] == 25
assert [c for c, a, b_ in zip(['3.º', '4.º', '5.º', '6.º'], ni, na) if a > b_] == ['3.º', '5.º', '6.º']
F.resp('25')
F.ej('🍽️', 'Alumnos que se quedan al comedor. Lee el diagrama y contesta:',
     lado(barras(['3.º', '4.º', '5.º', '6.º'], [('Niños', 1, ni), ('Niñas', 4, na)], 16, 2, 'Alumnos del comedor por curso', 'N.º de alumnos', 'Curso', W=400, H=290),
          f'<b class="pl">a)</b> ¿En qué curso hay más niñas? {cj(w=60)}<br><b class="pl">b)</b> ¿Cuántos alumnos de 5.º van al comedor? {cj()}<br>'
          f'<b class="pl">c)</b> ¿En qué cursos hay más niños que niñas?<br>{cj(w=170)}'))
pe = [2, 3, 5, 6, 8, 9]
assert pe[5] - pe[2] == 4 and pe.count(6) == 1 and pe[5] - pe[0] == 7
F.ej('🐶', 'Peso de un cachorro durante sus primeros meses. Contesta:',
     lado(lineas([str(i) for i in range(1, 7)], [('Peso (kg)', 3, pe)], 10, 1, 'Peso de un cachorro', 'Peso (kg)', 'Mes', W=380, H=270, marcas_cada=2),
          f'<b class="pl">a)</b> ¿En qué mes pesaba 6 kg? {cj()}<br><b class="pl">b)</b> ¿Cuántos kilos engordó del mes 3 al mes 6? {cj()}<br>'
          f'<b class="pl">c)</b> ¿Cuántos kilos engordó en total del mes 1 al 6? {cj()}'))
cole = [('Andando', 12), ('Coche', 9), ('Autobús', 6), ('Bici', 3)]
assert sum(n for _, n in cole) == 30 and [grados(n, 30) for _, n in cole] == [144, 108, 72, 36]
F.resp('144°', '108°', '72°', '36°')
F.ej('🚲', 'Cómo vienen al cole <b>30</b> alumnos. Calcula el ángulo de cada sector:',
     htabla(['Transporte'] + [n for n, _ in cole] + ['Total'], [('Alumnos', [v for _, v in cole] + [30]), ('Ángulo', [''] * 5)]))
F.ej('🎯', 'Verdadero o falso:',
     vf([('En un pictograma, medio dibujo vale la mitad de lo que vale uno entero.', True),
         ('En un diagrama de sectores, el 50 % mide 180°.', True),
         ('Para comparar los goles de cada jugador va mejor un diagrama de sectores.', False),
         ('En un gráfico de líneas, si la línea baja, el dato aumenta.', False),
         ('Un sector de 120° es la tercera parte del círculo.', True)]))
assert Fr(240, 360) * 48 == 32 and 48 - 32 == 16
F.resp('32', '16')
F.ej('🎵', 'Resuelve el problema:',
     problema('En un diagrama de sectores sobre 48 alumnos, el sector de los que tocan la flauta mide 240°. ¿Cuántos alumnos tocan la flauta? ¿Cuántos <b>no</b> la tocan?'))
assert grados(7, 40) == 63 and grados(3, 20) == 54 and grados(25, 60) == 150
F.resp('54°', '150°')
F.extra('🧩', 'Calcula el ángulo del sector como en el modelo:',
        mira(fila(f'Total 40 alumnos → 360° : 40 = 9° cada uno → 7 alumnos = {ok("63°", 60)}')) +
        grid([f'Total 20 alumnos → 3 alumnos = {cj(w=70)}', f'Total 60 alumnos → 25 alumnos = {cj(w=70)}'], 2))
fl = {'Lunes': 6, 'Martes': 3, 'Miércoles': 9}
assert [n * 4 for n in fl.values()] == [24, 12, 36] and sum(n * 4 for n in fl.values()) == 72
F.resp('36', '72')
F.extra('🍎', 'Kilos de fruta vendidos en una frutería. Contesta:',
        pictograma([(k, n) for k, n in fl.items()], 'manzana', 0, '8 kg', 'Fruta vendida (kg)') +
        grid([f'¿Cuántos kilos el miércoles? {cj()}', f'¿Cuántos kilos en los tres días? {cj()}'], 2))

if __name__ == '__main__':
    principal(T)
