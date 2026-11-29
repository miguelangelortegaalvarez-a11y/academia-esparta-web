import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from fractions import Fraction as Fr
from decimal import Decimal as D
from collections import Counter
from _estadistica_svg import barajar, principal

T = Tema('estadistica', 'media-mediana-moda-y-rango', 'Media, mediana, moda y rango', 'Media, mediana, moda y rango', 'ESTADISTICA', 'Estadística y probabilidad',
         css='.tb td{height:36px;padding:3px 10px}.tb th{padding:4px 10px}')


def Dd(x):
    return D(str(x).replace(',', '.'))


def media(ds):
    ds = [Dd(x) for x in ds]
    m = sum(ds) / len(ds)
    assert m * len(ds) == sum(ds), 'media no exacta'
    return m


def mediana(ds):
    s = sorted(Dd(x) for x in ds)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def modas(ds):
    c = Counter(Dd(x) for x in ds)
    m = max(c.values())
    if m == 1:
        return []
    return sorted(k for k, v in c.items() if v == m)


def rango(ds):
    s = [Dd(x) for x in ds]
    return max(s) - min(s)


def lista(ds):
    """Con decimales, los datos se separan con punto y coma para no confundir la coma decimal."""
    sep = '; ' if any(Dd(x) != int(Dd(x)) for x in ds) else ', '
    return sep.join(num(Dd(x)) for x in ds)


def htabla(cab, filas):
    return tabla(cab, [[b(n)] + list(c) for n, c in filas], cls='izq')


def tabla_media(vals, fr_, total, sum_):
    assert sum(fr_) == total and sum(v * f for v, f in zip(vals, fr_)) == sum_


# ───────── ficha 1 ─────────
F = T.ficha(1, 'La media aritmética', '➗', NIV[1], 'media = suma de los datos : número de datos, con resultados enteros y decimales')
assert media([3, 9, 7, 5]) == 6
F.recuerda('La <b>media</b> es lo que le tocaría a cada dato si se repartiera todo por igual: <b>media = suma de los datos : número de datos</b>.',
           'Ejemplo: 3, 9, 7, 5 → (3 + 9 + 7 + 5) : 4 = <span class="rec-ej">24 : 4 = 6</span>')
g1 = [[5, 10, 11, 6], [14, 9, 11, 16, 15], [20, 35, 25, 40], [8, 3, 10, 4, 6, 11]]
r1 = [media(g) for g in g1]
assert r1 == [8, 13, 30, 7]
for g, m in zip(g1, r1):
    assert m not in g
F.resp('13', '30', '65', '120')
F.ej('🧮', 'Calcula la media de cada grupo de datos:',
     grid([f'<b class="pl">{l})</b> {lista(g)} → suma {cj(w=52)} : {cj(w=40)} = {cj(w=52)}' for l, g in zip('abcd', g1)], 1))
tem = [10, 15, 14, 9, 11, 17, 8]
assert sum(tem) == 84 and media(tem) == 12 and 12 not in tem
F.resp('84', '12')
F.ej('🌡️', 'Temperaturas máximas de una semana de invierno en Granada. Calcula la temperatura media:',
     htabla(['Día', 'Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb', 'Dom'], [('Temperatura (°C)', tem)]) +
     fila(f'Suma: {cj()} °C &nbsp; → &nbsp; Media: {cj()} : 7 = {cj()} °C'))
g3 = [[7, 8, 6, 9], [3, 6, 4, 2, 8], ['1,5', '2,5', 4, 3], ['12,4', '13,1', '11,8', '12,7']]
r3 = [media(g) for g in g3]
assert r3 == [Dd('7.5'), Dd('4.6'), Dd('2.75'), Dd('12.5')]
F.resp('7,5', '4,6', '2,75', '12,5')
F.ej('🔟', 'Calcula la media. Ahora puede salir un número decimal:',
     grid([f'<b class="pl">{l})</b> {lista(g)} → {cj(w=64)}' for l, g in zip('abcd', g3)], 2))
assert media([6, 8, 7, 10]) == Dd('7.75') and media([42, 38, 55]) == 45
F.resp('7,75', '45')
F.ej('📝', 'Resuelve los problemas:',
     problema('Lucía ha sacado en los exámenes de Matemáticas un 6, un 8, un 7 y un 10. ¿Cuál es su nota media?', 'a') +
     problema('Un ciclista recorre 42 km el lunes, 38 km el martes y 55 km el miércoles. ¿Cuántos kilómetros recorre de media cada día?', 'b'))
gx = [[10, 19, 25], [6, 9, 14, 19], [26, 31, 51]]
assert [media(g) for g in gx] == [18, 12, 36]
for g, m in zip(gx, [18, 12, 36]):
    assert m not in g and media([4, 8, 9]) == 7
F.resp('18', '36')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'4, 8, 9 → (4 + 8 + 9) : 3 = 21 : 3 = {ok("7", 40)}')) +
        '<div style="display:flex;flex-wrap:wrap;gap:8px 34px">' + ''.join(f'<span class="nw" style="font-size:16px;line-height:1.9">{x}</span>' for x in [f'{lista(g)} → {cj(w=50)}' for g in gx]) + '</div>')
F.extra('✅', 'Verdadero o falso:',
        vf([('La media de 4 y 10 es 7.', True),
            ('Si todos los datos valen 5, la media es 5.', True),
            ('La media siempre es uno de los datos.', False),
            ('La media de 2, 4 y 6 es 12.', False)]))

# ───────── ficha 2 ─────────
F = T.ficha(2, 'La mediana', '📍', NIV[2], 'mediana: ordenar los datos y tomar el del centro, o la media de los dos centrales si hay un número par')
assert mediana([10, 3, 8, 5]) == Dd('6.5')
F.recuerda('La <b>mediana</b> es el dato que queda en el <b>centro</b> cuando los ordenamos de menor a mayor. Si hay un número <b>par</b> de datos, es la media de los dos del centro.',
           'Ejemplo: 10, 3, 8, 5 → 3, 5, 8, 10 → <span class="rec-ej">(5 + 8) : 2 = 6,5</span>')
g1 = [[8, 3, 12, 5, 9], [17, 21, 11, 19, 13], [6, 2, 9, 4, 7, 1, 5], [34, 29, 41, 30, 36, 28, 33]]
r1 = [mediana(g) for g in g1]
assert r1 == [8, 17, 5, 33]
for g in g1:
    assert len(g) % 2 == 1 and len(set(g)) == len(g)
F.ej('🔢', 'Hay un número <b>impar</b> de datos. Ordénalos de menor a mayor y escribe la mediana:',
     ''.join(f'<div class="fl"><b class="pl">{l})</b> {lista(g)} → {ln(230)} → mediana {cj()}</div>' for l, g in zip('abcd', g1)))
g2 = [[7, 2, 9, 4], [12, 22, 10, 16, 14, 20], [3, 8, 7, 1, 9, 5], [25, 31, 22, 28]]
r2 = [mediana(g) for g in g2]
assert r2 == [Dd('5.5'), 15, 6, Dd('26.5')]
F.resp('5,5', '15', '26,5')
F.ej('✌️', 'Ahora hay un número <b>par</b> de datos. Ordénalos y calcula la mediana:',
     ''.join(f'<div class="fl"><b class="pl">{l})</b> {lista(g)} → {ln(230)} → mediana {cj(w=70)}</div>' for l, g in zip('abcd', g2)))
ed = [10, 11, 11, 12, 46]
assert sum(ed) == 90 and media(ed) == 18 and mediana(ed) == 11
F.resp('18')
F.ej('🎂', 'Edades de las personas de un cumpleaños: <b>10, 11, 11, 12 y 46</b> años (la de 46 es la madre).',
     fila(f'<b class="pl">a)</b> Media: {cj()} años &nbsp;&nbsp; <b class="pl">b)</b> Mediana: {cj()} años') +
     fila(f'<b class="pl">c)</b> ¿Cuál de las dos dice mejor la edad de la mayoría? {cj(w=110)}'))
alt = ['1,62', '1,58', '1,70', '1,65', '1,55', '1,68']
assert mediana(alt) == Dd('1.635')
F.resp('1,635')
F.ej('🏀', 'Resuelve el problema:',
     problema('Las estaturas de los 6 jugadores de un equipo de baloncesto son 1,62 m, 1,58 m, 1,70 m, 1,65 m, 1,55 m y 1,68 m. ¿Cuál es la mediana de las estaturas?'))
gx = [[21, 16, 19], [5, 12, 9, 3], [40, 52, 47, 44, 38]]
assert [mediana(g) for g in gx] == [19, 7, 44] and mediana([13, 7, 10]) == 10
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'13, 7, 10 → 7, 10, 13 → mediana {ok("10", 40)}')) +
        '<div style="display:flex;flex-wrap:wrap;gap:8px 34px">' + ''.join(f'<span class="nw" style="font-size:16px;line-height:1.9">{x}</span>' for x in [f'{lista(g)} → {cj(w=50)}' for g in gx]) + '</div>')
F.extra('✅', 'Verdadero o falso:',
        vf([('Para hallar la mediana primero hay que ordenar los datos.', True),
            ('Con 8 datos, la mediana se calcula con el 4.º y el 5.º dato ordenados.', True),
            ('La mediana de 1, 2 y 30 es 11.', False),
            ('La mediana siempre es mayor que la media.', False)]))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'La moda y el rango', '🔝', NIV[2], 'moda (una, dos o ninguna), moda de datos cualitativos y rango, también con temperaturas bajo cero')
assert modas([3, 5, 5, 8, 2]) == [5] and rango([3, 5, 5, 8, 2]) == 6
F.recuerda('La <b>moda</b> es el dato que más se repite. Puede haber <b>dos modas</b> (si dos datos empatan) o <b>ninguna</b> (si ningún dato se repite).',
           'El <b>rango</b> es la diferencia entre el dato mayor y el menor. Ejemplo: 3, 5, 5, 8, 2 → <span class="rec-ej">moda 5 · rango 8 − 2 = 6</span>')
g1 = [[4, 7, 2, 7, 10, 7, 3], [12, 15, 12, 18, 11, 20], [31, 28, 35, 28, 40, 26, 28], ['1,5', 2, '1,5', '3,5', '2,5']]
mo = [modas(g) for g in g1]
ra = [rango(g) for g in g1]
assert mo == [[7], [12], [28], [Dd('1.5')]] and ra == [8, 9, 14, 2]
for m, r in zip(mo, ra):
    assert m[0] != r
F.resp('14')
F.ej('🔍', 'Halla la moda y el rango de cada grupo de datos:',
     ''.join(f'<div class="fl"><b class="pl">{l})</b> {lista(g)} → moda {cj()} · rango {cj()}</div>' for l, g in zip('abcd', g1)))
g2 = [[3, 6, 6, 2, 9, 3], [5, 8, 1, 4, 7], [10, 12, 10, 15, 12, 10], [20, 25, 30, 25, 35]]
assert [len(modas(g)) for g in g2] == [2, 0, 1, 1]
F.ej('🤔', '¿Cuántas modas tiene cada grupo? Rodea <b>0</b>, <b>1</b> o <b>2</b> y escríbelas si las hay:',
     '<div class="vf">' + ''.join(f'<div class="vf-it"><span><b class="pl">{l})</b> {lista(g)} &nbsp;→ moda: {cj(w=80)}</span><span class="pills"><span class="pv">0</span><span class="pv">1</span><span class="pv">2</span></span></div>'
                                  for l, g in zip('abcd', g2)) + '</div>')
cam = {'azul': 6, 'rojo': 4, 'verde': 3, 'blanco': 2}
li = barajar(cam, 4)
assert modas(list(range(1))) == [] and Counter(li).most_common(2)[0][1] > Counter(li).most_common(2)[1][1]
F.ej('👕', 'Color favorito de camiseta de 15 jugadores de un equipo:',
     f'<div class="fl" style="border:1.5px dashed #9bb5a4;border-radius:10px;padding:4px 12px;margin-bottom:8px">{", ".join(li)}</div>' +
     fila(f'<b class="pl">a)</b> ¿Cuál es la moda? {cj(w=100)}') +
     fila(f'<b class="pl">b)</b> ¿Se puede calcular la media de estos datos? ¿Por qué? {ln(220)}'))
tmin = [-3, 1, -5, 2, 0, -1, 4]
assert max(tmin) - min(tmin) == 9 and modas(tmin) == []
assert 8 - (-4) == 12 and 19 - 6 == 13
F.resp('13')
F.ej('❄️', 'Temperaturas mínimas de una semana en Teruel (°C): ' + ', '.join(ent(x) for x in tmin) + '.',
     fila(f'<b class="pl">a)</b> Temperatura más alta: {cj()} °C · más baja: {cj()} °C · rango: {cj()} °C') +
     fila(f'<b class="pl">b)</b> Un día en Burgos la máxima fue 8 °C y la mínima {ent(-4)} °C; en Sevilla, 19 °C y 6 °C. ¿Dónde fue mayor el rango? {cj(w=90)}'))
gx = [[8, 12, 5, 12, 10], [22, 17, 30, 17, 25, 30]]
assert modas(gx[0]) == [12] and rango(gx[0]) == 7 and modas(gx[1]) == [17, 30] and rango(gx[1]) == 13
assert modas([6, 9, 6, 15, 3]) == [6] and rango([6, 9, 6, 15, 3]) == 12
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'6, 9, 6, 15, 3 → moda {ok("6", 40)} · rango 15 − 3 = {ok("12", 40)}')) +
        grid([f'{lista(g)} → moda(s) {cj(w=80)} · rango {cj()}' for g in gx], 1))
F.extra('✅', 'Verdadero o falso:',
        vf([('Un grupo de datos puede no tener moda.', True),
            ('El rango de 5, 9 y 12 es 7.', True),
            ('El rango se puede calcular con colores.', False),
            ('La moda de «rojo, azul, rojo, verde» es rojo.', True),
            ('Si todos los datos son distintos, la moda es el mayor.', False)]))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Desde una tabla de frecuencias', '📋', NIV[3], 'media con dato × frecuencia, moda, mediana y rango a partir de una tabla de frecuencias')
assert (Fr(2 * 3 + 5 * 1, 4)) == Fr(11, 4)
F.recuerda('Con una tabla: <b>media</b> = suma de (dato × frecuencia) : número total de datos. Ejemplo: el 2 tres veces y el 5 una vez → <span class="rec-ej">(2 × 3 + 5 × 1) : 4 = 2,75</span>',
           'La <b>moda</b> es el dato con <b>mayor frecuencia</b>. Para la <b>mediana</b>, cuenta las frecuencias hasta llegar al dato del centro.')
gv, gf = [0, 1, 2, 3, 4], [2, 5, 6, 4, 3]
tabla_media(gv, gf, 20, 41)
assert D(41) / 20 == Dd('2.05')
F.resp('41', '2,05')
F.ej('⚽', 'Goles que marcó un equipo en sus partidos. Completa la tabla y calcula:',
     '<div style="display:flex;gap:26px;align-items:center;justify-content:center">' +
     tabla(['Goles', 'Partidos', 'Goles × partidos'], [[v, f, ''] for v, f in zip(gv, gf)] + [['<b>Total</b>', '', '']]) +
     f'<div class="fl">Media: {cj(w=70)} goles<br>Moda: {cj()} goles<br>Rango: {cj()} goles</div></div>')
nv, nf = [2, 4, 5, 6, 7, 8, 9, 10], [1, 1, 2, 8, 4, 5, 3, 1]
tabla_media(nv, nf, 25, 169)
lst = [v for v, f in zip(nv, nf) for _ in range(f)]
assert mediana(lst) == 7 and modas(lst) == [6] and rango(lst) == 8 and media(lst) == Dd('6.76')
F.resp('169', '6,76')
F.ej('📝', 'Notas de un examen de los <b>25</b> alumnos de 6.º A:',
     htabla(['Nota'] + nv, [('Alumnos', nf)]) +
     grid([f'<b class="pl">a)</b> Media: {cj(w=70)}', f'<b class="pl">b)</b> Moda: {cj()}', f'<b class="pl">c)</b> Mediana (el alumno 13.º): {cj()}', f'<b class="pl">d)</b> Rango: {cj()}'], 2))
fv, ff = [1, 2, 3, 4], [3, None, 6, 4]
ff[1] = 20 - 3 - 6 - 4
tabla_media(fv, ff, 20, 51)
assert ff[1] == 7 and D(51) / 20 == Dd('2.55')
F.resp('51', '2,55')
F.ej('🧃', 'En una encuesta a <b>20</b> alumnos sobre cuántas piezas de fruta comen al día, falta una frecuencia. Complétala y calcula la media:',
     htabla(['Piezas de fruta', '1', '2', '3', '4', 'Total'], [('Alumnos', ['3', '', '6', '4', '20'])]) +
     fila(f'Media: {cj(w=70)} piezas de fruta al día'))
assert Fr(1 * 5 + 3 * 3 + 4 * 2, 10) == Fr(22, 10) and Fr(5 * 2 + 10 * 3, 5) == 8 and Fr(1 * 4 + 2 * 6 + 3 * 10, 20) == Fr(23, 10)
F.resp('2,2')
F.extra('🧩', 'Calcula la media como en el modelo:',
        mira(fila(f'1 (4 veces), 2 (6 veces), 3 (10 veces) → (4 + 12 + 30) : 20 = {ok("2,3", 50)}')) +
        grid([f'5 (2 veces), 10 (3 veces) → media {cj()}', f'1 (5 veces), 3 (3 veces), 4 (2 veces) → media {cj()}'], 1))
hv, hf = [0, 1, 2, 3, 4], [4, 7, 5, 3, 1]
tabla_media(hv, hf, 20, 30)
F.resp('1,5')
F.extra('👨‍👩‍👧', 'Número de hermanos de 20 alumnos. Calcula la media y la moda:',
        htabla(['Hermanos'] + hv, [('Alumnos', hf)]) + fila(f'Media: {cj()} &nbsp;&nbsp; Moda: {cj()}'))

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Problemas de media', '🎯', NIV[3], 'el dato que falta para una media, la nota necesaria, comparar grupos y elegir entre media y mediana')
assert 7 * 3 - (6 + 9) == 6
F.recuerda('Si conoces la media y cuántos datos hay: <b>suma total = media × número de datos</b>. Así puedes hallar el dato que falta.',
           'Ejemplo: media 7 en 3 exámenes → suman 21. Si dos notas son 6 y 9, la otra es <span class="rec-ej">21 − 15 = 6</span>')
assert 7 * 4 - (6 + 8 + 5) == 9 and 13 * 5 - (15 + 16 + 11 + 9) == 14
F.resp('9', '14', '65')
F.ej('📝', 'Resuelve los problemas:',
     problema('Marta tiene un 6, un 8 y un 5 en los tres primeros exámenes. ¿Qué nota necesita en el cuarto para tener <b>media 7</b>?', 'a') +
     problema('La media de edad de 5 amigos es 13 años. Cuatro de ellos tienen 15, 16, 11 y 9 años. ¿Cuántos años tiene el quinto?', 'b'))
fil = [([8, 5], 7), ([10, 13, 7], 11), ([4, 6, 8, 3], 6), ([16, 21], 18)]
falta = [m * (len(d) + 1) - sum(d) for d, m in fil]
assert falta == [8, 14, 9, 17]
for (d, m), x in zip(fil, falta):
    assert media(d + [x]) == m
F.resp('17')
F.ej('🧮', 'Escribe el dato que falta para que la media sea la que se indica:',
     tabla(['Datos', 'Media', 'Suma total', 'Dato que falta'], [[lista(d) + ', ?', m, '', ''] for d, m in fil]))
su = [1200, 1250, 1300, 1250, 6000]
assert media(su) == 2200 and mediana(su) == 1250 and modas(su) == [1250]
F.resp('2.200')
F.ej('💶', 'Los sueldos de los 5 trabajadores de una tienda son: ' + ', '.join(nw(x) for x in ['1.200 €', '1.250 €', '1.300 €', '1.250 €']) + ' y ' + nw('6.000 €') + ' (el de la dueña).',
     fila(f'<b class="pl">a)</b> Media: {cj(w=80)} € &nbsp; Mediana: {cj(w=80)} € &nbsp; Moda: {cj(w=80)} €') +
     fila(f'<b class="pl">b)</b> ¿Qué dato describe mejor el sueldo de la mayoría, la media o la mediana? {cj(w=100)}'))
assert 25 * 4 == 100 and 22 * 6 == 132
F.resp('100', '132')
F.ej('🏆', 'Resuelve el problema:',
     problema('El equipo A ha jugado 4 partidos con una media de 25 puntos. El equipo B ha jugado 6 partidos con una media de 22 puntos. ¿Qué equipo ha marcado más puntos en total? ¿Cuántos más?'))
assert 7 * 3 - (8 + 4) == 9 and 6 * 4 - (4 + 8 + 5) == 7 and 7 * 3 - (5 + 8) == 8
F.extra('🧩', '¿Qué nota necesita? Completa como en el modelo:',
        mira(fila(f'Notas 5 y 8, quiere media 7 en 3 exámenes → 7 × 3 = 21 → 21 − 13 = {ok("8", 40)}')) +
        grid([f'Notas 8 y 4, quiere media 7 en 3 exámenes → {cj()}', f'Notas 4, 8 y 5, quiere media 6 en 4 exámenes → {cj()}'], 1))
F.extra('✅', 'Verdadero o falso:',
        vf([('Si la media de 4 números es 5, entre todos suman 20.', True),
            ('Si añades un dato mayor que la media, la media sube.', True),
            ('Si a todos los datos les sumas 2, la media sube 2.', True),
            ('Un dato muy grande cambia más la mediana que la media.', False)]))

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de media, mediana, moda y rango con datos sueltos, tablas y problemas')
pts = [14, 9, 18, 12, 22, 9, 21]
assert media(pts) == 15 and mediana(pts) == 14 and modas(pts) == [9] and rango(pts) == 13 and 15 not in pts
F.resp('15', '13', '105')
F.ej('🏀', 'Puntos de una jugadora de baloncesto en 7 partidos: <b>14, 9, 18, 12, 22, 9, 21</b>.',
     grid([f'Media: {cj()}', f'Mediana: {cj()}', f'Moda: {cj()}', f'Rango: {cj()}'], 4))
nad = [38, 41, 35, 46]
assert media(nad) == 40 and mediana(nad) == Dd('39.5') and rango(nad) == 11
F.resp('40', '39,5', '11')
F.ej('🏊', 'Segundos que tardan 4 nadadores en hacer 50 m: <b>38, 41, 35 y 46</b>.',
     grid([f'Media: {cj(w=70)} s', f'Mediana: {cj(w=70)} s', f'Rango: {cj(w=70)} s'], 3))
lv, lf = [0, 1, 2, 3, 4], [3, 6, 5, 4, 2]
tabla_media(lv, lf, 20, 36)
F.resp('1,8', '36')
F.ej('📚', 'Libros que leyeron en verano los alumnos de 6.º B:',
     htabla(['Libros'] + lv, [('Alumnos', lf)]) +
     grid([f'Número de alumnos: {cj()}', f'Media: {cj(w=70)} libros', f'Moda: {cj()} libros', f'Rango: {cj()} libros'], 2))
assert Fr(65, 10) * 4 - 6 * 3 == 8 and (12 * 4 + 22) / 5 == 14
F.resp('70')
F.ej('🎯', 'Resuelve los problemas:',
     problema('Pablo lleva 3 exámenes con una media de 6. ¿Qué nota necesita en el cuarto para tener media 6,5?', 'a') +
     problema('La media de 4 números es 12. Si añadimos el número 22, ¿cuál es la nueva media?', 'b'))
F.ej('✏️', 'Inventa cinco datos que cumplan cada condición (hay muchas soluciones):',
     ''.join(f'<div class="fl"><b class="pl">{l})</b> {c}: {ln(300)}</div>' for l, c in zip('abc', ['Su media es 6', 'Su moda es 4 y su rango es 5', 'Su mediana es 10 y su media es mayor que 10'])))
gx = [[2, 7, 7, 3, 2], [12, 14, 19, 16], [5, 5, 9, 1, 5]]
assert [len(modas(g)) for g in gx] == [2, 0, 1]
F.extra('🤔', '¿Cuántas modas tiene cada grupo? Rodea:',
        '<div class="vf">' + ''.join(f'<div class="vf-it"><span>{lista(g)}</span><span class="pills"><span class="pv">0</span><span class="pv">1</span><span class="pv">2</span></span></div>' for g in gx) + '</div>')
F.extra('✅', 'Verdadero o falso:',
        vf([('Para la mediana de 6 datos se hace la media de los dos del centro.', True),
            ('La moda de una variable cualitativa se puede calcular.', True),
            ('El rango de 3, 10 y 7 es 4.', False),
            ('La media de 10, 20 y 30 es 20.', True),
            ('La moda siempre es el dato mayor.', False)]))

if __name__ == '__main__':
    principal(T)
