import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent))
from motor import *
from decimal import Decimal as D
from fractions import Fraction as Fr
from math import gcd

T = Tema('problemas', 'problemas-mixtos', 'Problemas mixtos', 'Problemas mixtos', 'PROBLEMAS', 'Resolución de problemas')

_problema = problema


def problema(texto, letra=None, alto=130):
    """Como el del motor, pero sin partir «15 cm» entre dos renglones."""
    texto = re.sub(r'<b>([^<\s]+) ([^<\s]+)</b>', lambda m: f'<b>{m.group(1)}&nbsp;{m.group(2)}</b>', texto)
    return _problema(texto, letra, alto)


DI = '<div class="fl" style="margin-top:4px">Rodea: <span class="pv">Directa</span> &nbsp;<span class="pv">Inversa</span></div>'




def mini(modelo, items):
    """Extra corto en un solo renglón: el modelo resuelto en su caja punteada y los ítems al lado."""
    return ('<div class="fl" style="display:flex;flex-wrap:wrap;gap:6px 24px;align-items:center">'
            f'<span class="mira" style="margin:0;padding:1px 12px">Mira: {modelo}</span>' + ''.join(f'<span>{i}</span>' for i in items) + '</div>')

def frde(n, d, q):
    r = Fr(n, d) * q
    assert r.denominator == 1, (n, d, q)
    return int(r)


def lcm(a, b):
    return a * b // gcd(a, b)


def pills(sit, a, b):
    return '<div class="vf">' + ''.join(f'<div class="vf-it"><span>{t}</span><span class="pills"><span class="pv">{a}</span><span class="pv">{b}</span></span></div>' for t, _ in sit) + '</div>'


def rodea(items):
    """items = [(texto, [opciones], índice correcto)]; comprueba que la correcta no cae siempre en el mismo sitio."""
    pos = [i for _, _, i in items]
    assert len(set(pos)) > 1
    return ''.join(f'<div class="fl"><b>{chr(97 + k)})</b> {t}</div>{opciones(o)}<div style="height:2px"></div>' for k, (t, o, _) in enumerate(items))


# ═════════ ficha 1 ═════════
F = T.ficha(1, 'Fracciones, decimales y dinero', '🍫', NIV[1], 'problemas de fracciones de una cantidad, decimales y dinero, de uno y dos pasos')
assert frde(3, 4, 28) == 21
F.recuerda('Para hallar una <b>fracción de una cantidad</b>, divide entre el denominador y multiplica por el numerador.',
           f'Ejemplo: {fr(3, 4)} de 28 € → 28 : 4 = 7 → <span class="rec-ej">7 × 3 = 21 €</span>')
its = [(2, 3, 90), (3, 5, 40), (7, 8, 56), (3, 10, 250), (5, 9, 81), (2, 7, 63)]
rs = [frde(n, d, q) for n, d, q in its]
assert rs == [60, 24, 49, 75, 45, 18]
F.resp(*[str(r) for r in rs])
F.ej('🧮', 'Calcula:', grid([f'{fr(n, d)} de {q} = {cj(w=64)}' for n, d, q in its], 3))
assert frde(3, 5, 25) == 15 and 25 - 15 == 10
assert 48 - frde(3, 8, 48) == 30
F.resp('30')
F.ej('🎒', 'Resuelve los problemas:',
     problema(f'En una clase de <b>25 alumnos</b>, {fr(3, 5)} van al colegio andando. ¿Cuántos alumnos <b>no</b> van andando?', 'a') +
     problema(f'Marta tiene <b>48 €</b> y gasta {fr(3, 8)} en un libro. ¿Cuánto dinero le queda?', 'b'))
dev = 50 - (3 * D('2.35') + D('18.90'))
assert dev == D('24.05')
assert D('6.40') * D('2.5') == 16
F.resp('24,05', '16')
F.ej('🛒', 'Resuelve los problemas:',
     problema('Compramos <b>3 cuadernos</b> a <b>2,35 €</b> cada uno y una mochila de <b>18,90 €</b>. Pagamos con un billete de <b>50 €</b>. ¿Cuánto nos devuelven?', 'a', alto=150) +
     problema('Un kilo de cerezas cuesta <b>6,40 €</b>. ¿Cuánto cuestan <b>2,5 kg</b>?', 'b'))
tq = [('Barra de pan', '2', D('1.15')), ('Litro de leche', '6', D('0.89')), ('Manzanas (kg)', '1,5', D('2.20'))]
tot = [D(c.replace(',', '.')) * p for _, c, p in tq]
assert tot == [D('2.30'), D('5.34'), D('3.300')] and sum(tot) == D('10.94')
F.resp('2,30', '5,34', '3,30', '10,94')
F.ej('🧾', 'Completa el tique de la compra:',
     tabla(['Producto', 'Cantidad', 'Precio', 'Total'], [[n, c, euros(p), ''] for n, c, p in tq] + [['<b>TOTAL</b>', '', '', '']], cls='izq'))
# extras
assert frde(2, 5, 35) == 14 and frde(3, 4, 160) == 120 and frde(5, 8, 320) == 200
F.resp('120', '200')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'{fr(2, 5)} de 35 kg → 35 : 5 = 7 → 7 × 2 = {ok("14", 50)} kg')) +
        grid([f'{fr(3, 4)} de 160 l = {cj(w=70)} l', f'{fr(5, 8)} de 320 m = {cj(w=70)} m'], 2))
assert 1200 - frde(2, 3, 1200) == 400
F.resp('400')
F.extra('🛢️', 'Resuelve el problema:',
        problema(f'Un depósito de <b>1.200 litros</b> está lleno hasta sus {fr(2, 3)}. ¿Cuántos litros faltan para llenarlo?'))
assert D('4.75') * 12 == 57
F.resp('57')
F.extra('🐷', 'Resuelve el problema:',
        problema('Pedro ahorra <b>4,75 €</b> cada semana. ¿Cuánto dinero tendrá ahorrado dentro de <b>12 semanas</b>?'))

assert frde(1, 4, 36) == 9 and frde(3, 4, 44) == 33 and frde(2, 5, 65) == 26
F.resp('33', '26')
F.extra('🧩', 'Completa como en el modelo:',
        mini(f'{fr(1, 4)} de 36 = {ok("9", 40)}', [f'{fr(3, 4)} de 44 = {cj(w=60)}', f'{fr(2, 5)} de 65 = {cj(w=60)}']))
F.extras.insert(0, F.extras.pop())  # corto: primero, para tapar el hueco de la pág. 1

# ═════════ ficha 2 ═════════
F = T.ficha(2, 'Elige la operación y ordena los pasos', '🧭', NIV[2], 'leer bien el problema: elegir la operación que lo resuelve y ordenar los pasos de un problema de varios pasos')
F.recuerda('Antes de calcular, <b>piensa</b>: ¿qué me preguntan? ¿qué datos uso? ¿qué hago primero y qué después?',
           'Ejemplo: 4 cajas de 12 huevos; se rompen 5. ¿Cuántos quedan? → <span class="rec-ej">primero 4 × 12, después − 5</span>')
F.ej('🎯', 'Rodea la operación que resuelve cada problema (no hace falta calcular):',
     rodea([('Un tren lleva 8 vagones con 64 asientos cada uno. ¿Cuántos asientos hay en el tren?', ['64 + 8', '64 × 8', '64 : 8', '64 − 8'], 1),
            ('Repartimos 96 cromos entre 8 amigos a partes iguales. ¿Cuántos le tocan a cada uno?', ['96 − 8', '96 × 8', '96 : 8', '96 + 8'], 2),
            (f'Por la mañana el termómetro marca {ent(-3)}° y al mediodía ha subido 9°. ¿Qué temperatura marca?', [f'{ent(-3)} + 9', f'{ent(-3)} − 9', '3 + 9', '9 × 3'], 0),
            ('Ana mide 1,52 m y su hermano 1,38 m. ¿Cuánto más alta es Ana?', ['1,52 + 1,38', '1,52 × 1,38', '1,52 : 1,38', '1,52 − 1,38'], 3)]))
but = 18 * 24
assert but == 432 and but - frde(3, 4, but) == 108
F.resp('432', '108')
F.ej('🎬', 'Piensa los pasos y resuelve:',
     problema(f'Un cine tiene <b>18 filas</b> de <b>24 butacas</b>. En una sesión se venden {fr(3, 4)} de las butacas. ¿Cuántas butacas quedan libres?', alto=150))
cam = 3 * D('12.75')
sob = 50 - cam
assert cam == D('38.25') and sob == D('11.75') and sob / D('2.35') == 5
F.resp('38,25', '11,75')
pasos = [('Divido lo que le sobra entre lo que cuesta un par de calcetines.', 3), ('Calculo lo que cuestan las 3 camisetas.', 1), ('Resto ese gasto de los 50 €.', 2)]
F.ej('🔢', 'Lee el problema, ordena los pasos (escribe 1, 2 y 3) y después resuélvelo:',
     fila('Laura tiene <b>50 €</b>. Compra <b>3 camisetas</b> de <b>12,75 €</b> cada una y, con lo que le sobra, compra calcetines a <b>2,35 €</b> el par. ¿Cuántos pares puede comprar?') +
     ''.join(fila(f'{cj(w=40)} &nbsp;{t}') for t, _ in pasos) +
     zona(72, 'Operaciones') + '<div style="height:6px"></div>' +
     grid([f'Paso 1: {cj(w=86)} €', f'Paso 2: {cj(w=86)} €', f'Paso 3: {cj(w=60)} pares'], 3))
hu = 348 - 24
assert hu == 324 and hu // 12 == 27 and hu % 12 == 0 and 27 * D('2.40') == D('64.80')
F.resp('324', '27', '64,80')
pasos = [('Calculo cuántas cajas se llenan.', 2), ('Calculo el dinero que sacan con todas las cajas.', 3), ('Resto los huevos rotos.', 1)]
F.ej('🥚', 'Ordena los pasos (1, 2 y 3) y resuelve:',
     fila('En una granja recogen <b>348 huevos</b>. Se rompen <b>24</b> y el resto se pone en cajas de <b>una docena</b>. Cada caja se vende a <b>2,40 €</b>. ¿Cuánto dinero sacan?') +
     ''.join(fila(f'{cj(w=40)} &nbsp;{t}') for t, _ in pasos) +
     zona(72, 'Operaciones') + '<div style="height:6px"></div>' +
     grid([f'Paso 1: {cj(w=70)} huevos', f'Paso 2: {cj(w=60)} cajas', f'Paso 3: {cj(w=86)} €'], 3))
# extras
assert 10 - 5 * D('1.20') == 4 and 5 - 4 * D('0.85') == D('1.60') and 20 - 3 * D('1.45') == D('15.65')
F.resp('1,60', '15,65')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'5 libretas a 1,20 €, pago con 10 € → primero 5 × 1,20 = 6; después 10 − 6 = {ok("4", 40)} €')) +
        fila(f'4 rotuladores a 0,85 €, pago con 5 € → me devuelven {cj(w=80)} €') +
        fila(f'3 kg de naranjas a 1,45 € el kg, pago con 20 € → me devuelven {cj(w=80)} €'))
et = D('42.5') + D('38.75') + 51
assert et == D('132.25') and 150 - et == D('17.75')
F.resp('17,75', '132,25')
F.extra('🚴', 'Resuelve el problema:',
        problema('Un ciclista quiere recorrer <b>150 km</b> en cuatro etapas. Las tres primeras miden <b>42,5 km</b>, <b>38,75 km</b> y <b>51 km</b>. ¿Cuántos kilómetros mide la última?', alto=150))

# ═════════ ficha 3 ═════════
F = T.ficha(3, 'Porcentajes y regla de tres', '🏷️', NIV[2], 'problemas de descuentos, IVA y aumentos con porcentajes, y de regla de tres directa e inversa')
assert D(45) * 20 / 100 == 9 and D('7.20') / 3 == D('2.40') and D('2.40') * 4 == D('9.60')
F.recuerda('<b>Descuento</b>: precio − el % del precio · <b>IVA o subida</b>: precio + el % del precio. &nbsp;El 20&nbsp;% de 45&nbsp;€ = 45 × 20 : 100 = 9&nbsp;€.',
           'Regla de tres <b>directa</b> (más → más) e <b>inversa</b> (más → menos). Ejemplo: 3 kg cuestan 7,20 € → 1 kg = 2,40 € → <span class="rec-ej">4 kg = 9,60 €</span>')
pc = [(10, 350), (25, 96), (15, 60), (8, 450), (21, 300), (50, D('7.40'))]
rp = [D(p) * D(q) / 100 for p, q in pc]
assert rp == [35, 24, 9, 36, 63, D('3.70')]
F.resp('35', '24', '36', '63', '3,70', '3,7')
F.ej('🧮', 'Calcula:', grid([f'{p} % de {num(q)} = {cj(w=70)}' if p != 50 else f'{p} % de {euros(q)} = {cj(w=70)}' for p, q in pc], 3))
z = 64 - D(64) * 15 / 100
bi = 250 + D(250) * 21 / 100
assert z == D('54.40') and bi == D('302.50')
F.resp('54,40', '54,4', '302,50', '302,5')
F.ej('👟', 'Resuelve los problemas:',
     problema('Unas zapatillas cuestan <b>64 €</b> y tienen un <b>15 %</b> de descuento. ¿Cuánto pagamos por ellas?', 'a') +
     problema('Una bici cuesta <b>250 €</b> sin IVA. Hay que añadirle el <b>21 %</b> de IVA. ¿Cuál es el precio final?', 'b'))
assert D(45) / 6 * 10 == 75 and 4 * 9 / 3 == 12
F.resp('75', '12')
F.ej('🎨', 'Resuelve los problemas. Antes, rodea si la regla de tres es <b>directa</b> o <b>inversa</b>:',
     problema('Con <b>6 litros</b> de pintura se pintan <b>45 m²</b> de pared. ¿Cuántos m² se pintan con <b>10 litros</b>?' + DI, 'a') +
     problema('<b>4 grifos</b> iguales llenan un depósito en <b>9 horas</b>. ¿Cuántas horas tardarían <b>3 grifos</b>?' + DI, 'b'))
# extras
assert D(90) * 30 / 100 == 27 and D(400) * 6 / 100 == 24 and D(85) * 40 / 100 == 34
F.resp('34')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'30 % de 90 = 90 × 30 : 100 = {ok("27", 50)}')) +
        grid([f'6 % de 400 = {cj(w=70)}', f'40 % de 85 = {cj(w=70)}'], 2))
assert 40 + D(40) * 5 / 100 == 42
F.resp('42')
F.extra('🚌', 'Resuelve el problema:',
        problema('El abono mensual del autobús costaba <b>40 €</b> y este año sube un <b>5 %</b>. ¿Cuánto cuesta ahora?'))
assert 26 * 50 // 100 == 13 and 26 - 13 == 13
assert 25 * 36 // 100 == 9 and 25 * 36 % 100 == 0 and 25 - 9 == 16
F.resp('16')
F.extra('🏫', 'Resuelve el problema:',
        problema('En una clase de <b>25 alumnos</b>, el <b>36 %</b> son chicos. ¿Cuántas chicas hay?'))

assert 50 - 5 == 45 and 70 - 7 == 63 and 120 - 12 == 108
F.resp('108')
F.extra('🏷️', 'Precio con un 10 % de descuento. Completa como en el modelo:',
        mini(f'50 € → 50 − 5 = {ok("45", 44)} €', [f'70 € → {cj(w=60)} €', f'120 € → {cj(w=60)} €']))
F.extras.insert(0, F.extras.pop())  # corto: primero, para tapar el hueco de la pág. 1

# ═════════ ficha 4 ═════════
F = T.ficha(4, 'Enteros, mcm y mcd', '🌡️', NIV[2], 'problemas de números enteros (temperaturas, profundidades, saldo) y de mcm y mcd')
assert lcm(6, 8) == 24
F.recuerda(f'<b>Enteros</b>: bajo cero, bajo el nivel del mar o lo que se debe → número negativo ({ent(-5)}). &nbsp;<b>mcm</b>: «¿cuándo vuelven a coincidir?» · <b>mcd</b>: «trozos iguales lo más largos posible, o el mayor número de grupos iguales, sin que sobre nada».',
           'Ejemplo: dos autobuses salen a la vez, uno cada 6 minutos y otro cada 8 → mcm(6, 8) = <span class="rec-ej">24 minutos</span>')
ciu = [('Burgos', -4, 9), ('Madrid', -1, 14), ('León', -7, 5), ('Granada', 2, 19)]
dif = [mx - mn for _, mn, mx in ciu]
assert dif == [13, 15, 12, 17] and min(ciu, key=lambda c: c[1])[0] == 'León' and len({c[1] for c in ciu}) == 4
F.resp('13', '15', '12', '17')
F.ej('🌡️', 'Completa la tabla: ¿cuántos grados sube la temperatura desde la mínima hasta la máxima? Después contesta.',
     tabla(['Ciudad', 'Mínima', 'Máxima', 'Diferencia'], [[c, f'{ent(mn)}°', f'{mx}°', ''] for c, mn, mx in ciu], cls='izq') +
     fila(f'¿Qué ciudad tuvo la mínima más fría? {ln(140)}'))
sub = -120 + 45 - 30
sal = -35 + 120 - 48
assert sub == -105 and sal == 37
F.resp(f'{ent(-105)}', '105', '37')
F.ej('🤿', 'Resuelve el problema:',
     problema(f'Un submarino está a <b>{ent(-120)} m</b> (bajo el nivel del mar). Sube <b>45 m</b> y luego baja <b>30 m</b>. ¿A qué profundidad está ahora?'))
assert lcm(10, 25) == 50 and gcd(48, 60) == 12 and 48 // 12 + 60 // 12 == 9
F.resp('50', '12')
F.ej('💡', 'Resuelve los problemas:',
     problema('Una luz se enciende cada <b>10 segundos</b> y otra cada <b>25 segundos</b>. Ahora se han encendido a la vez. ¿Cuántos segundos pasarán hasta que vuelvan a coincidir?', 'a') +
     problema('Tenemos una cinta de <b>48 cm</b> y otra de <b>60 cm</b>. Queremos cortarlas en trozos iguales, lo más largos posible, sin que sobre nada. ¿Cuánto medirá cada trozo? ¿Cuántos trozos saldrán?', 'b', alto=150))
assert gcd(36, 54) == 18 and gcd(240, 180) == 60 and lcm(8, 14) == 56 and lcm(4, 10) == 20
sit = [('Hacer el mayor número de bolsas iguales con 36 caramelos y 54 chicles, sin que sobre nada', 'mcd'),
       ('Saber cuándo coinciden dos relojes que pitan cada 8 y cada 14 minutos', 'mcm'),
       ('Buscar el número más pequeño de canicas que se puede repartir en grupos de 4 y de 10', 'mcm'),
       ('Partir un suelo de 240 cm × 180 cm en baldosas cuadradas lo más grandes posible', 'mcd')]
F.ej('🤔', '¿Se resuelve con el <b>mcm</b> o con el <b>mcd</b>? Rodea:', pills(sit, 'mcm', 'mcd'))
# extras
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'De {ent(-3)}° a 6° → sube 3 + 6 = {ok("9", 40)} grados')) +
        grid([f'De {ent(-8)}° a 4° → sube {cj(w=60)} grados', f'De {ent(-14)}° a 3° → sube {cj(w=60)} grados'], 2))
assert 4 - (-8) == 12 and 3 - (-14) == 17
assert lcm(4, 6) == 12
F.extra('🏦', 'Resuelve el problema:',
        problema(f'Rosa debe <b>35 €</b> al banco (su saldo es de {ent(-35)} €). Ingresa <b>120 €</b> y paga una factura de <b>48 €</b>. ¿Cuál es su saldo ahora?'))
F.extra('🏊', 'Resuelve el problema:',
        problema('Lucía va a la piscina cada <b>4 días</b> y Pablo cada <b>6 días</b>. Hoy han coincidido. ¿Dentro de cuántos días volverán a coincidir?'))

assert -20 + 45 == 25 and -16 + 42 == 26 and -60 + 38 == -22
F.resp('26', ent(-22))
F.extra('🏦', 'Saldo de una cuenta tras un ingreso. Completa como en el modelo:',
        mini(f'{ent(-20)} + 45 = {ok("25", 44)} €', [f'{ent(-16)} + 42 = {cj(w=60)} €', f'{ent(-60)} + 38 = {cj(w=60)} €']))
F.extras.insert(0, F.extras.pop())  # corto: primero, para tapar el hueco de la pág. 1

# ═════════ ficha 5 ═════════
F = T.ficha(5, '¿Qué dato sobra o falta?', '🔎', NIV[3], 'leer con lupa: el dato que sobra, el que falta, inventar la pregunta y problemas de medida y de la media')
assert (7 + 9 + 8) / 3 == 8
F.recuerda('Un problema necesita los datos justos. A veces <b>sobra</b> un dato (no se usa) y a veces <b>falta</b> uno (y no se puede resolver).',
           '<b>Media</b> = suma de todos los datos : número de datos. &nbsp;Ejemplo: 7, 9 y 8 → 24 : 3 = <span class="rec-ej">8</span>')
assert 25 * 18 == 450 and 280 / 35 == 8
F.resp('450')
F.ej('✂️', '¿Qué dato <b>sobra</b>? Táchalo y resuelve:',
     problema('Un camión de <b>12 m</b> de largo lleva <b>25 cajas</b> de <b>18 kg</b> cada una. ¿Cuántos kilos lleva el camión?', 'a', alto=105) +
     problema('Elena tiene <b>11 años</b> y lee <b>35 páginas</b> cada día. Su libro tiene <b>280 páginas</b>. ¿Cuántos días tarda en leerlo?', 'b', alto=105))
F.ej('❓', '¿Qué dato <b>falta</b>? Escribe qué necesitarías saber para resolverlo:',
     fila('<b>a)</b> Compro 3 kg de manzanas. ¿Cuánto pago?') + lineas(1) +
     fila('<b>b)</b> Un coche va a 90 km/h. ¿Cuántos kilómetros recorre?') + lineas(1) +
     fila('<b>c)</b> Un jardín rectangular mide 12 m de largo. ¿Cuál es su área?') + lineas(1))
F.ej('✍️', 'Inventa una pregunta que se pueda resolver con estos datos y resuélvela:',
     fila('Para una excursión se reservan <b>3 autobuses</b> de <b>54 plazas</b>. Se apuntan <b>148 personas</b> y la entrada al parque cuesta <b>6,50 €</b>.') +
     fila('Mi pregunta:') + lineas(1) + zona(100, 'Operaciones y solución'))
no = [D(7), D('8.5'), D(6), D(9), D('7.5')]
assert sum(no) == 38 and sum(no) / 5 == D('7.6')
go = [3, 1, 4, 0, 2]
assert D('2.5') * 6 - sum(go) == 5
F.resp('7,6', '38')
F.ej('📊', 'Resuelve los problemas:',
     problema('Las notas de Sara en cinco exámenes son <b>7</b>; <b>8,5</b>; <b>6</b>; <b>9</b> y <b>7,5</b>. ¿Cuál es su nota media?', 'a') +
     problema('Un equipo ha marcado <b>3, 1, 4, 0 y 2 goles</b> en cinco partidos. ¿Cuántos goles tiene que marcar en el sexto partido para que su media sea de <b>2,5 goles</b>?', 'b', alto=150))
# extras
assert (12 + 15 + 18) / 3 == 15 and (20 + 24 + 19 + 25) / 4 == 22 and (D('4.5') + 6 + D('7.5')) / 3 == 6
F.resp('22')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Temperaturas de 12°, 15° y 18° → (12 + 15 + 18) : 3 = 45 : 3 = {ok("15", 40)}°')) +
        grid([f'20, 24, 19 y 25 → media = {cj(w=60)}', f'4,5; 6 y 7,5 → media = {cj(w=60)}'], 2))
assert 5 * D('1.5') * 1000 / 250 == 30
F.resp('30')
F.extra('🥤', 'Resuelve el problema:',
        problema('Una botella de agua tiene <b>1,5 l</b>. ¿Cuántos vasos de <b>250 ml</b> se llenan con <b>5 botellas</b>?'))

# ═════════ ficha 6 ═════════
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de problemas de fracciones, porcentajes, regla de tres, enteros, mcm y mcd, medida y media')
assert lcm(4, 6) == 12 and frde(3, 4, 100) == 75 and -8 < -3
F.ej('🎯', 'Verdadero o falso:',
     vf([('El 50 % de una cantidad es su mitad.', True),
         (f'{ent(-8)} es menor que {ent(-3)}.', True),
         ('Si 2 kg de peras cuestan 5 €, 6 kg cuestan 10 €.', False),
         ('El mcm de 4 y 6 es 24.', False),
         (f'{fr(3, 4)} de 100 es 75.', True)]))
lu = frde(5, 8, 160)
ma = 160 * 90 // 100
assert lu == 100 and ma == 144 and ma - lu == 44
F.resp('44', '144')
F.ej('🏨', 'Resuelve el problema:',
     problema(f'Un hotel tiene <b>160 habitaciones</b>. El lunes están ocupadas {fr(5, 8)} de ellas y el martes, el <b>90 %</b>. ¿Cuántas habitaciones más hay ocupadas el martes que el lunes?', alto=150))
s = Fr(117 * 40, 18)
assert s == 260 and 260 == 4 * 60 + 20
F.resp('260', '4 min 20 s')
F.ej('🖨️', 'Resuelve el problema:',
     problema('Una impresora imprime <b>18 páginas</b> en <b>40 segundos</b>. ¿Cuánto tarda en imprimir <b>117 páginas</b>? Dalo en minutos y segundos.', alto=150))
tm = (-4 + 5 + 2)
assert tm == 3 and tm / 3 == 1
lit = 6 * D('1.5')
assert lit == 9 and lit * 1000 / 200 == 45 and 6 * D('1.35') == D('8.10') and D('8.10') / 45 == D('0.18')
F.resp('45', '0,18', '8,10')
F.ej('🎉', 'Resuelve los problemas:',
     problema(f'A las 6 h el termómetro marca <b>{ent(-4)}°</b>, a las 12 h marca <b>5°</b> y a las 18 h, <b>2°</b>. ¿Cuál es la temperatura media de esas tres horas?', 'a') +
     problema('Para una fiesta compran <b>6 botellas</b> de <b>1,5 l</b> de refresco a <b>1,35 €</b> cada una. Lo sirven en vasos de <b>200 ml</b>. ¿Cuántos vasos se llenan? ¿Cuánto cuesta el refresco de cada vaso?', 'b', alto=150))
# extras
assert 35 - D(35) * 20 / 100 == 28 and 80 - D(80) * 15 / 100 == 68 and 36 - D(36) * 25 / 100 == 27
F.resp('68', '27')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'20 % de descuento en 35 € → 35 × 20 : 100 = 7 → 35 − 7 = {ok("28", 50)} €')) +
        grid([f'15 % de descuento en 80 € → {cj(w=70)} €', f'25 % de descuento en 36 € → {cj(w=70)} €'], 2))
assert lcm(20, 30) == 60
F.resp('11:00')
F.extra('🔔', 'Resuelve el problema:',
        problema('Una campana suena cada <b>20 minutos</b> y otra cada <b>30 minutos</b>. Han sonado juntas a las <b>10:00</b>. ¿A qué hora volverán a sonar juntas?'))

if __name__ == '__main__':
    main(T)
