import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
from motor import *
from _cpe_svg import *

T = Tema('problemas', 'problemas-con-enteros', 'Problemas con enteros', 'Problemas con enteros', 'PROBLEMAS', 'Resolución de problemas')


def e(n):
    return ent(n)


def p(n):
    """Entero entre paréntesis si es negativo (para escribir restas y sumas)."""
    return f'({ent(n)})' if n < 0 else ent(n)


def grad(n):
    return f'{ent(n)} °C'


# ───────── ficha 1 ─────────
F = T.ficha(1, 'Problemas de temperaturas', '🌡️', NIV[1], 'problemas de temperaturas que suben y bajan y diferencia entre la máxima y la mínima, con ayuda de la recta')
assert -5 + 7 == 2
F.recuerda('Si la temperatura <b>sube</b>, se <b>suma</b>; si <b>baja</b>, se <b>resta</b>. Diferencia de temperaturas = mayor − menor.',
           f'Ejemplo: hace −5 °C y sube 7 °C → <span class="rec-ej">−5 + 7 = 2 °C</span>')
it1 = [(-3, 8), (4, -6), (-2, -5), (-9, 4)]
r1 = [a + c for a, c in it1]
assert r1 == [5, -2, -7, -5]
for a, c in it1:
    assert -10 <= a <= 10 and -10 <= a + c <= 10


def frase(a, c):
    return f'Hace {grad(a)} y {"sube" if c > 0 else "baja"} {abs(c)} °C'


F.ej('🌡️', 'Usa la recta para calcular la temperatura final (temperatura inicial, cuánto sube o baja):',
     f'<div class="cen">{recta(-10, 10, u=30)}</div>' +
     grid([nw(f'{grad(a)}, {"sube" if c > 0 else "baja"} {abs(c)} °C → {e(a)} {"+" if c > 0 else "−"} {abs(c)} = {cj(w=55)} °C') for a, c in it1], 2))
it2 = [(6, -9), (-8, 11), (-1, -9)]
r2 = [a + c for a, c in it2]
assert r2 == [-3, 3, -10]
F.resp(e(-10))
F.ej('✏️', 'Escribe la operación y calcula:',
     grid([f'{frase(a, c)} → {cj(w=110)} = {cj(w=55)} °C' for a, c in it2], 1))
ciud = [('Burgos', 7, -7), ('León', 6, -9), ('Moscú', -4, -13)]
dif = [mx - mn for _, mx, mn in ciud]
assert dif == [14, 15, 9] and 10 - (-2) == 12
F.resp('14', '15')
F.ej('📊', '¿Cuántos grados hay de diferencia entre la máxima y la mínima de cada ciudad?',
     mira(fila(f'Granada: máxima 10 °C, mínima −2 °C → 10 − (−2) = {ok("12", 45)} °C')) +
     tabla(['Ciudad', 'Máxima', 'Mínima', 'Operación', 'Diferencia'], [[c, grad(mx), grad(mn), '<span style="display:inline-block;min-width:120px"></span>', ''] for c, mx, mn in ciud]))
assert -4 + 13 == 9 and 5 - (-18) == 23
F.resp('23')
F.ej('❄️', 'Resuelve los problemas:',
     problema('A las 7 de la mañana el termómetro marcaba <b>−4 °C</b>. A mediodía la temperatura había subido <b>13 °C</b>. ¿Qué temperatura marcaba a mediodía?', 'a') +
     problema('Un congelador está a <b>−18 °C</b>. Lo desenchufamos para limpiarlo y su temperatura sube hasta <b>5 °C</b>. ¿Cuántos grados ha subido?', 'b'))
assert -6 + 5 == -1 and -7 + 10 == 3 and 3 - 12 == -9
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Hace −6 °C y sube 5 °C → −6 + 5 = {ok("−1", 45)} °C')) +
        grid([f'Hace −7 °C y sube 10 °C → {cj(w=110)} = {cj(w=55)} °C', f'Hace 3 °C y baja 12 °C → {cj(w=110)} = {cj(w=55)} °C'], 1))
assert -7 + 16 == 9
F.extra('🏔️', 'Resuelve el problema:',
        problema('Un día de enero, en Soria, la temperatura mínima fue de <b>−7 °C</b> y la máxima fue <b>16 °C</b> más alta. ¿Cuál fue la temperatura máxima?'))

# ───────── ficha 2 ─────────
F = T.ficha(2, 'El ascensor y los sótanos', '🏢', NIV[2], 'problemas de plantas y sótanos: subir es sumar, bajar es restar, y cuántas plantas hay entre dos')
assert 3 - 5 == -2
F.recuerda('Las plantas que están bajo la calle son <b>negativas</b> (sótano 1 = −1, sótano 2 = −2…) y la planta baja es la <b>0</b>. Subir es <b>sumar</b> y bajar es <b>restar</b>.',
           'Ejemplo: estoy en la planta 3 y bajo 5 plantas → <span class="rec-ej">3 − 5 = −2 (sótano 2)</span>')
mov = [(4, -7), (-3, 5), (-1, -3), (0, 6), (5, -5)]
rm = [a + c for a, c in mov]
assert rm == [-3, 2, -4, 6, 0] and all(-4 <= x <= 6 for x in rm + [a for a, _ in mov])


def fr_asc(a, c):
    return f'Estoy en la {e(a)} y {"subo" if c > 0 else "bajo"} {abs(c)}'


F.ej('🛗', 'Mira el edificio. Escribe la operación y la planta a la que llegas:',
     lado(edificio(6, 4), grid([f'{fr_asc(a, c)} → {cj(w=90)} = {cj(w=45)}' for a, c in mov], 1)))
pares = [(-3, 4), (6, -2), (-4, -1)]
rp = [abs(c - a) for a, c in pares]
assert rp == [7, 8, 3] and 3 - (-2) == 5
F.ej('🔢', '¿Cuántas plantas recorre el ascensor? Hazlo como en el modelo:',
     mira(fila(f'De la −2 a la 3 → 3 − (−2) = {ok("5", 40)} plantas')) +
     grid([f'De la {e(a)} a la {e(c)} → {cj(w=110)} = {cj(w=45)} plantas' for a, c in pares], 1))
assert -3 + 8 == 5 and 7 - 9 + 4 == 2
F.ej('🚗', 'Resuelve los problemas:',
     problema('Marta aparca el coche en el <b>sótano 3</b>. Sube <b>8 plantas</b> en el ascensor hasta su oficina. ¿En qué planta está su oficina?', 'a') +
     problema('Un ascensor está en la <b>planta 7</b>. Baja <b>9 plantas</b> y después sube <b>4</b>. ¿En qué planta se para al final?', 'b'))
viaje = [(2, -5), (None, 3), (None, -4), (None, 7)]
pos = 2
llega = []
for _, c in viaje:
    pos += c
    llega.append(pos)
assert llega == [-3, 0, -4, 3]
F.extra('📋', 'El ascensor hace este recorrido. Completa la tabla (cada viaje sale de donde llegó el anterior):',
        tabla(['Sale de', 'Movimiento', 'Llega a'],
              [{'ok': True, 'c': ['2', 'baja 5', '−3']}] + [['', ('sube ' if c > 0 else 'baja ') + str(abs(c)), ''] for _, c in viaje[1:]]))
assert 12 - (-3) == 15
F.resp('15')
F.extra('🏙️', 'Resuelve el problema:',
        problema('Un edificio tiene <b>12 plantas</b> sobre la calle y <b>3 sótanos</b>. ¿Cuántas plantas sube el ascensor desde el sótano más bajo hasta la planta más alta?'))

# ───────── ficha 3 ─────────
F = T.ficha(3, 'El saldo de la cuenta', '💳', NIV[2], 'ingresos y gastos en una cuenta: saldos positivos y negativos')
assert 40 - 65 == -25
F.recuerda('En una cuenta, los <b>ingresos</b> suman y los <b>gastos</b> restan. Si gastas más de lo que tienes, el saldo es <b>negativo</b>: debes dinero al banco.',
           'Ejemplo: tengo 40 € y pago 65 € → <span class="rec-ej">40 − 65 = −25 €</span>')
movs = [('Compra en el supermercado', -98), ('Ingreso de un regalo', 53), ('Recibo de la luz', -130), ('Ingreso del sueldo', 200), ('Gasolina', -60)]
s = 120
sal = []
for _, m in movs:
    s += m
    sal.append(s)
assert sal == [22, 75, -55, 145, 85]
F.resp('22', '75', '−55', '145', '85')
F.ej('📒', 'La cuenta de la familia de Nora empieza con <b>120 €</b>. Completa el saldo después de cada movimiento:',
     tabla(['Movimiento', 'Cantidad', 'Saldo'], [['Saldo inicial', '', '120 €']] + [[t, f'{ent(m, True)} €', ''] for t, m in movs], cls='izq'))
it = [(-30, 68), (20, -55), (-40, -25), (-90, 90)]
ri = [a + c for a, c in it]
assert ri == [38, -35, -65, 0]
F.resp('38', '−35', '−65')


def fr_s(a, c):
    return f'Saldo {e(a)} €, {"ingreso de" if c > 0 else "pago de"} {abs(c)} €'


F.ej('✏️', 'Escribe la operación y calcula el saldo final:',
     grid([f'{fr_s(a, c)} → {cj(w=120)} = {cj(w=60)} €' for a, c in it], 1))
assert -60 + 250 - 78 == 112 and 340 - 410 == -70 and 0 - (-70) == 70
F.resp('112', '−70')
F.ej('🏦', 'Resuelve los problemas:',
     problema('Luis tenía en su cuenta <b>−60 €</b> (debía 60 €). Cobra <b>250 €</b> por un trabajo y después paga una factura de <b>78 €</b>. ¿Qué saldo tiene ahora?', 'a') +
     problema('La cuenta de un club de baloncesto tiene <b>340 €</b>. Paga <b>410 €</b> por las equipaciones. ¿Qué saldo le queda? ¿Cuánto dinero tiene que ingresar para dejar la cuenta a 0 €?', 'b'))
assert -15 + 40 == 25 and -135 + 90 == -45 and 60 - 140 == -80
F.resp('−45', '−80')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Saldo −15 €, ingreso de 40 € → −15 + 40 = {ok("25", 45)} €')) +
        grid([f'Saldo −135 €, ingreso de 90 € → {cj(w=120)} = {cj(w=60)} €', f'Saldo 60 €, pago de 140 € → {cj(w=120)} = {cj(w=60)} €'], 1))
assert 25 - 72 == -47
F.resp('−47')
F.extra('🛼', 'Resuelve el problema:',
        problema('Ana tiene <b>25 €</b> en su cuenta y paga con la tarjeta unos patines de <b>72 €</b>. ¿Qué saldo le queda en la cuenta?'))

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Altitudes y profundidades', '🌊', NIV[2], 'alturas sobre el nivel del mar y profundidades: leer, comparar y calcular distancias verticales')
assert 22 - (-11) == 33
F.recuerda('Sobre el nivel del mar las alturas son <b>positivas</b>; bajo el mar, <b>negativas</b>. La <b>distancia</b> entre dos alturas es la mayor menos la menor.',
           'Ejemplo: un pájaro vuela a 22 m y un pez nada a −11 m → <span class="rec-ej">22 − (−11) = 33 m</span>')
obj = [(30, 'cometa', 'rojo'), (15, 'gaviota', 'amarillo'), (0, 'barca', 'naranja'), (-10, 'buzo', 'verde'), (-35, 'pez', 'morado')]
alt = {n: h for h, n, _ in obj}
F.resp('30', '15', '−35')
dist = [('la gaviota y el pez', 'gaviota', 'pez'), ('el buzo y el pez', 'buzo', 'pez'), ('la cometa y el buzo', 'cometa', 'buzo'), ('la cometa y el pez', 'cometa', 'pez')]
dd = [alt[a] - alt[c] for _, a, c in dist]
assert dd == [50, 25, 40, 65] and len(set(dd)) == 4
F.resp('50', '25', '40', '65')
F.ej('🌊', 'Escribe la altura (en metros) de cada uno, con su signo:',
     lado(mar(obj), grid([f'{n.capitalize()}: {cj(w=60)} m' for _, n, _ in obj], 1)))
F.ej('📏', '¿Cuántos metros de distancia vertical hay entre…?',
     grid([f'…{t} → {cj(w=130)} = {cj(w=55)} m' for t, _, _ in dist], 1))
assert 3479 - (-250) == 3729 and -180 + 75 - 38 == -143
F.resp('3.729', '−143')
F.ej('🚢', 'Resuelve los problemas:',
     problema('El Mulhacén tiene <b>3.479 m</b> de altitud. Un submarino navega a <b>−250 m</b>. ¿Qué distancia vertical hay entre la cima del Mulhacén y el submarino?', 'a') +
     problema('Un submarino está a <b>−180 m</b>. Sube <b>75 m</b> y después baja <b>38 m</b>. ¿A qué profundidad queda?', 'b'))
assert 900 - (-150) == 1050 and 300 - (-32) == 332 and 1200 - (-800) == 2000
F.resp('332', '2.000')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Un avión a 900 m y un submarino a −150 m → 900 − (−150) = {ok("1.050", 70)} m')) +
        grid([f'Un helicóptero a 300 m y un buzo a −32 m → {cj(w=120)} = {cj(w=70)} m',
              f'Una montaña de 1.200 m y una fosa de −800 m → {cj(w=120)} = {cj(w=70)} m'], 1))
assert -12 - 9 + 15 == -6
F.extra('🤿', 'Resuelve el problema:',
        problema('Un buceador está a <b>−12 m</b>. Baja <b>9 m</b> más y después sube <b>15 m</b>. ¿A qué profundidad está ahora?'))

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Dos pasos y fechas de la historia', '⏳', NIV[3], 'problemas de dos pasos con enteros y años antes de Cristo')
assert -120 - (-300) == 180
F.recuerda('Los años <b>antes de Cristo</b> (a. C.) se escriben con signo menos: 200 a. C. = −200. Años que pasaron = año posterior − año anterior.',
           'Ejemplo: un poblado se fundó en el 300 a. C. y se abandonó en el 120 a. C. → <span class="rec-ej">−120 − (−300) = 180 años</span>')
fe = [('350 a. C.', -350), ('476 d. C.', 476), ('27 a. C.', -27), ('1492 d. C.', 1492)]
F.resp('−350', '−27')
F.ej('🏛️', 'Escribe cada año como un número entero:',
     grid([f'{t} → {cj(w=80)}' for t, _ in fe], 2))
assert -209 - (-227) == 18 and -332 - (-2560) == 2228
F.resp('18', '2.228')
F.ej('📜', 'Resuelve los problemas (los dos años son antes de Cristo):',
     problema('Los cartagineses fundaron la ciudad de Cartagena en el año <b>227 a. C.</b> y los romanos la conquistaron en el <b>209 a. C.</b> ¿Cuántos años pasaron?', 'a') +
     problema('La Gran Pirámide de Guiza se terminó hacia el año <b>2560 a. C.</b> Alejandro Magno llegó a Egipto en el <b>332 a. C.</b> ¿Cuántos años habían pasado?', 'b'))
assert -5 + 12 - 9 == -2 and 85 - 120 + 50 == 15
F.ej('🔁', 'Resuelve los problemas de dos pasos (escribe una sola operación con todos los cambios):',
     problema('A las 6 de la mañana la temperatura era de <b>−5 °C</b>. Hasta las 2 de la tarde subió <b>12 °C</b>, y por la noche bajó <b>9 °C</b>. ¿Qué temperatura hacía por la noche?', 'a') +
     problema('Ana tenía <b>85 €</b> en la cuenta. Pagó <b>120 €</b> por una bici y después le ingresaron <b>50 €</b>. ¿Qué saldo tiene ahora?', 'b'))
filas = [('Ascensor: está en la planta 2, baja 6 y sube 3', 2, -6, 3), ('Temperatura: −4 °C, sube 7 °C y baja 10 °C', -4, 7, -10),
         ('Saldo: −20 €, ingresa 45 € y paga 30 €', -20, 45, -30), ('Submarino: a −50 m, baja 30 m y sube 45 m', -50, -30, 45)]
rf = [a + b2 + c for _, a, b2, c in filas]
assert rf == [-1, -7, -5, -35]
F.resp('−35')
F.ej('📋', 'Completa la tabla:',
     tabla(['Situación', 'Operación', 'Resultado'], [[t, '<span style="display:inline-block;min-width:150px"></span>', ''] for t, *_ in filas], cls='izq'))
assert -10 + 25 - 8 == 7 and 30 - 45 + 6 == -9 and -16 - 8 + 30 == 6
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Empieza en −10, sube 25 y baja 8 → −10 + 25 − 8 = {ok("7", 40)}')) +
        grid([f'Empieza en 30, baja 45 y sube 6 → {cj(w=130)} = {cj(w=55)}', f'Empieza en −16, baja 8 y sube 30 → {cj(w=130)} = {cj(w=55)}'], 1))
assert -8 - 14 + 10 == -12
F.resp('−12')
F.extra('🤿', 'Resuelve el problema:',
        problema('Un buzo está a <b>−8 m</b>. Baja <b>14 m</b> más y después sube <b>10 m</b>. ¿A qué profundidad está?'))

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de problemas con enteros: temperaturas, ascensores, saldos, altitudes y fechas')
sit = [('Estaba a −6 °C y la temperatura subió 9 °C', -6 + 9), ('Debía 35 € (saldo −35 €) y me ingresan 50 €', -35 + 50),
       ('El ascensor está en el sótano 2 y sube 7 plantas', -2 + 7), ('Un submarino a −40 m baja 25 m', -40 - 25)]
assert [x for _, x in sit] == [3, 15, 5, -65]
F.resp('15', '−65')
F.ej('🔍', 'Escribe la operación y el resultado:',
     tabla(['Situación', 'Operación', 'Resultado'], [[t, '<span style="display:inline-block;min-width:130px"></span>', ''] for t, _ in sit], cls='izq'))
var = [('Martes', 3), ('Miércoles', -5), ('Jueves', 4), ('Viernes', -1)]
t = -2
temps = []
for _, v in var:
    t += v
    temps.append(t)
assert temps == [1, -4, 0, -1]
todas = [-2] + temps
assert todas.count(min(todas)) == 1 and min(todas) == -4
F.ej('📈', 'El lunes a las 8 de la mañana había <b>−2 °C</b>. Cada día, a la misma hora, la temperatura varió así. Completa la tabla:',
     lado(tabla(['Día', 'Variación', 'Temperatura'], [['Lunes', '—', '−2 °C']] + [[d, f'{ent(v, True)} °C', ''] for d, v in var]),
          f'<div class="fl">¿Qué día hizo más frío a esa hora?</div><div class="fl">{ln(150)}</div>'))
assert -384 - (-427) == 43 and 45 - 80 + 12 == -23
F.resp('43', '−23')
F.ej('📜', 'Resuelve el problema:',
     problema('El filósofo griego Platón nació en el año <b>427 a. C.</b> y su alumno Aristóteles, en el <b>384 a. C.</b> ¿Cuántos años después de Platón nació Aristóteles?'))
F.ej('💳', 'Resuelve el problema:',
     problema('Mi cuenta tiene <b>45 €</b>. Pago <b>80 €</b> por una excursión y después me devuelven <b>12 €</b>. ¿Qué saldo tengo?'))
assert 1500 - (-600) == 2100 and -4 + 9 - 3 == 2
F.resp('2.100')
F.ej('✈️', 'Resuelve los problemas:',
     problema('Un avión vuela a <b>1.500 m</b> sobre una zona del mar que tiene <b>600 m</b> de profundidad. ¿Qué distancia vertical hay entre el avión y el fondo del mar?', 'a') +
     problema('Lucía sale del <b>sótano 4</b>, sube <b>9 plantas</b> y después baja <b>3</b>. ¿En qué planta está?', 'b'))
assert 4 - 10 + 3 == -3 and 5 - 9 + 2 == -2 and -7 - 4 + 15 == 4
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Empieza en 4, baja 10 y sube 3 → 4 − 10 + 3 = {ok("−3", 45)}')) +
        grid([f'Empieza en 5, baja 9 y sube 2 → {cj(w=120)} = {cj(w=55)}', f'Empieza en −7, baja 4 y sube 15 → {cj(w=120)} = {cj(w=55)}'], 1))
assert 41 - (-12) == 53
F.resp('53')
F.extra('🌡️', 'Resuelve el problema:',
        problema('En un pueblo de Teruel, la temperatura más baja del año fue de <b>−12 °C</b> y la más alta, de <b>41 °C</b>. ¿Cuántos grados de diferencia hay?'))

if __name__ == '__main__':
    main(T)
