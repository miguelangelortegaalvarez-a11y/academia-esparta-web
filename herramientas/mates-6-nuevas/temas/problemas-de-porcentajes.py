import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent))
from motor import *
from decimal import Decimal as D

CSS = '''
.rec-ej2{display:inline-block;border:1.5px dashed #7fa58c;border-radius:6px;padding:0 8px;font-weight:700;background:#fff}
'''
T = Tema('problemas', 'problemas-de-porcentajes', 'Problemas de porcentajes', 'Problemas de porcentajes', 'PROBLEMAS', 'Resolución de problemas', css=CSS)


def d(x):
    return D(str(x))


def pct(c, r):
    """r % de c, exacto."""
    return d(c) * d(r) / 100


def E(x):
    """Euros con 2 decimales (se comprueba que no se pierde nada al redondear)."""
    x = d(x)
    assert x == x.quantize(D('0.01')), x
    return euros(x)


def e(x):
    """Solo la cifra de euros, con 2 decimales (para respuestas)."""
    x = d(x)
    assert x == x.quantize(D('0.01')), x
    return num(x, 2)


def P(r):
    return f'{num(d(r))} %'


# ═════════ ficha 1 · el % de una cantidad ═════════
F = T.ficha(1, 'El tanto por ciento de una cantidad', '💯', NIV[1], 'calcular el tanto por ciento de una cantidad, con atajos de cálculo mental y en problemas')
assert pct(70, 30) == 21
F.recuerda('Para calcular el <b>r %</b> de una cantidad: <b>cantidad × r : 100</b>. Atajos: 50 % = la mitad · 25 % = la cuarta parte · 75 % = tres cuartas partes · 10 % = dividir entre 10 · 5 % = la mitad del 10 % · 1 % = dividir entre 100.',
           'Ejemplo: el 30 % de 70 → <span class="rec-ej">70 × 30 : 100 = 2.100 : 100 = 21</span>')
filas = [(80, 35), (240, 35), (1500, 8), (360, 75), (D('12.50'), 40)]
res = [pct(c, r) for c, r in filas]
assert res == [28, 84, 120, 270, 5]
F.resp('28', '84', '120', '270', '5,00')
F.ej('📋', 'Completa la tabla:',
     tabla(['Cantidad', 'Tanto por ciento', 'Resultado'],
           [[mil(c) if i < 4 else E(c), P(r), ''] for i, (c, r) in enumerate(filas)]))
men = [(50, 86), (25, 132), (10, 450), (1, 700), (5, 260), (75, 48)]
rm = [pct(c, r) for r, c in men]
assert rm == [43, 33, 45, 7, 13, 36]
F.resp('43', '33', '45', '13', '36')
F.ej('🧠', 'Cálculo mental. Usa los atajos:',
     grid([f'{P(r)} de {mil(c)} = {cj()}' for r, c in men], 3))
assert pct(25, 40) == 10 and 25 - 10 == 15
assert pct(3200, 15) == 480
F.ej('👓', 'Resuelve los problemas:',
     problema('En una clase de <b>25 alumnos</b>, el <b>40 %</b> lleva gafas. ¿Cuántos alumnos llevan gafas? ¿Cuántos no las llevan?', 'a') +
     problema('Un pueblo tiene <b>3.200 habitantes</b>. El <b>15 %</b> tiene más de 65 años. ¿Cuántos habitantes tienen más de 65 años?', 'b'))
F.resp('480')
# extras
assert pct(230, 10) == 23 and pct(640, 10) == 64 and pct(98, 50) == 49
F.extra('⚡', 'Con los atajos, como en el modelo:',
        mira(fila(f'10 % de 230 → 230 : 10 = {ok("23", 40)}')) +
        grid([f'10 % de 640 → {cj(w=100)} = {cj()}', f'50 % de 98 → {cj(w=100)} = {cj()}'], 2))
F.resp('64', '49')
assert pct(250, 12) == 30 and pct(350, 18) == 63 and pct(1450, 6) == 87
F.extra('🧩', 'Calcula como en el modelo:',
        mira(fila(f'12 % de 250 → 250 × 12 : 100 = {ok("30", 40)}')) +
        grid([f'18 % de 350 → {cj(w=150)} = {cj()}', f'6 % de 1.450 → {cj(w=150)} = {cj()}'], 1))
F.resp('63', '87')
assert pct(60, 45) == 27
F.extra('⛽', 'Resuelve el problema:',
        problema('El depósito de un coche tiene <b>60 litros</b> y está lleno al <b>45 %</b>. ¿Cuántos litros de gasolina tiene?'))
F.resp('27')

# ═════════ ficha 2 · descuentos ═════════
F = T.ficha(2, 'Descuentos y rebajas', '🏷️', NIV[2], 'calcular el descuento y el precio final en rebajas, de dos maneras, y comparar ofertas')
assert pct(60, 15) == 9 and 60 - 9 == 51
F.recuerda('<b>Descuento</b> = precio × % : 100. &nbsp;<b>Precio final</b> = precio − descuento. &nbsp;Otra forma: si te descuentan el 15 %, pagas el <b>85 %</b>.',
           f'Ejemplo: zapatillas de {E(60)} con un 15 % → descuento {E(9)} → <span class="rec-ej">pagas {E(51)}</span>')
filas = [(40, 20), (75, 10), (120, 25), (36, 15), (249, 30)]
rr = [(pct(p, r), d(p) - pct(p, r)) for p, r in filas]
assert rr == [(8, 32), (D('7.5'), D('67.5')), (30, 90), (D('5.4'), D('30.6')), (D('74.7'), D('174.3'))]
F.resp(*[e(x) for a in rr for x in a])
F.ej('🏷️', 'Completa la tabla de las rebajas:',
     tabla(['Precio', 'Descuento', 'Descuento (€)', 'Precio final'], [[E(p), P(r), '', ''] for p, r in filas]))
assert pct(80, 70) == 56
it = [(50, 40), (150, 35), (D('24.80'), 25)]
ri = [pct(p, 100 - r) for p, r in it]
assert ri == [30, D('97.5'), D('18.6')]
F.resp('60', '30,00', '65', '97,50', '75', '18,60')
F.ej('✂️', 'En un solo paso: si te descuentan el <b>r %</b>, pagas el <b>(100 − r) %</b>. Completa como en el modelo:',
     mira(fila(f'{E(80)} con un 30 % de descuento → pagas el {ok("70", 40)} % → 80 × 70 : 100 = {ok(E(56), 90)}')) +
     grid([f'{E(p)} con un {r} % → pagas el {cj(w=46)} % → {cj(w=130)} = {cj(w=90)}' for p, r in it], 1))
assert d(280) - pct(280, 25) == 210
a_, b_ = d(92) - pct(92, 20), d(85) - pct(85, 10)
assert (a_, b_) == (D('73.6'), D('76.5')) and a_ < b_ and b_ - a_ == D('2.9')
F.ej('🚲', 'Resuelve los problemas:',
     problema(f'Una bici cuesta <b>{E(280)}</b>. En rebajas tiene un <b>25 %</b> de descuento. ¿Cuánto cuesta en rebajas?', 'a') +
     problema(f'En la tienda A la chaqueta cuesta <b>{E(92)}</b> y tiene un <b>20 %</b> de descuento; en la tienda B cuesta <b>{E(85)}</b> y tiene un <b>10 %</b>. ¿En qué tienda sale más barata? ¿Cuántos euros más barata?', 'b'))
F.resp('210,00', '73,60', '76,50', '2,90')
# extras
assert pct(45, 20) == 9 and 45 - 9 == 36
assert pct(65, 40) == 26 and 65 - 26 == 39 and pct(18, 15) == D('2.7') and 18 - D('2.7') == D('15.3')
F.extra('🧩', 'Calcula el descuento y el precio final, como en el modelo:',
        mira(fila(f'{E(45)} − 20 % → 45 × 20 : 100 = {ok(E(9), 70)} → 45 − 9 = {ok(E(36), 80)}')) +
        grid([f'{E(65)} − 40 % → {cj(w=140)} = {cj(w=70)} € → {cj(w=80)} €', f'{E(18)} − 15 % → {cj(w=140)} = {cj(w=70)} € → {cj(w=80)} €'], 1))
F.resp('26,00', '39,00', '2,70', '15,30')
assert d(320) - pct(320, 15) == 272 and 300 - 272 == 28
F.extra('📱', 'Resuelve el problema:',
        problema(f'Un móvil cuesta <b>{E(320)}</b> y tiene un <b>15 %</b> de descuento. Pago con <b>{E(300)}</b>. ¿Cuánto me devuelven?'))
F.resp('272,00', '28,00')

# ═════════ ficha 3 · aumentos e IVA ═════════
F = T.ficha(3, 'Aumentos y el IVA', '🧾', NIV[2], 'calcular aumentos en tanto por ciento y el precio con IVA (21 % y 10 %)')
assert pct(50, 21) == D('10.5') and 50 + D('10.5') == D('60.5')
F.recuerda('<b>Aumento</b> = cantidad × % : 100 → se <b>suma</b>. El <b>IVA</b> es un impuesto que se suma al precio: el <b>21 %</b> en casi todo y el <b>10 %</b>, por ejemplo, en restaurantes y transporte.',
           f'Ejemplo: {E(50)} + 21 % de IVA → 50 × 21 : 100 = 10,50 → <span class="rec-ej">{E("60.50")}</span>')
filas = [(100, 21), (30, 21), (250, 21), (45, 10), (D('23.60'), 10)]
rr = [(pct(p, r), d(p) + pct(p, r)) for p, r in filas]
assert rr == [(21, 121), (D('6.3'), D('36.3')), (D('52.5'), D('302.5')), (D('4.5'), D('49.5')), (D('2.36'), D('25.96'))]
F.resp(*[e(x) for a in rr for x in a])
F.ej('🧾', 'Completa la tabla (calcula el IVA y súmalo):',
     tabla(['Precio sin IVA', 'IVA', 'IVA (€)', 'Precio con IVA'], [[E(p), P(r), '', ''] for p, r in filas]))
au = [('El sueldo de Rosa', 1500, 4, '€', True, 'sube'), ('Una entrada de teatro', 12, 25, '€', True, 'sube'), ('Un árbol de 80 cm', 80, 15, 'cm', False, 'crece')]
ra = [d(c) + pct(c, r) for _, c, r, _, _, _ in au]
assert ra == [1560, 15, 92]
F.resp('1.560,00', '15,00', '92')
F.ej('📈', 'Calcula cuánto queda después del aumento:',
     grid([f'{t}{" de " + E(c) if eu else ""} {v} un {r} % → aumento: {cj(w=90)} → {cj(w=100)} {u}' for t, c, r, u, eu, v in au], 1))
assert d(64) + pct(64, 10) == D('70.4')
assert d(450) + pct(450, 21) == D('544.5')
F.ej('🍝', 'Resuelve los problemas:',
     problema(f'Una cena en un restaurante cuesta <b>{E(64)}</b> sin IVA. ¿Cuánto hay que pagar con el <b>10 %</b> de IVA?', 'a') +
     problema(f'Un portátil cuesta <b>{E(450)}</b> sin IVA. ¿Cuánto cuesta con el <b>21 %</b> de IVA?', 'b'))
F.resp('70,40', '544,50')
# extras
assert d(200) * 121 / 100 == 242 and d(35) * 121 / 100 == D('42.35') and d(80) * 121 / 100 == D('96.8')
F.extra('🧩', 'Con el IVA del 21 % pagas el <b>121 %</b>. Calcula en un solo paso, como en el modelo:',
        mira(fila(f'{E(80)} → 80 × 121 : 100 = {ok(E("96.80"), 90)}')) +
        grid([f'{E(200)} → {cj(w=140)} = {cj(w=90)}', f'{E(35)} → {cj(w=140)} = {cj(w=90)}'], 1))
F.resp('242,00', '42,35')
assert d(40) + pct(40, 5) == 42
F.extra('🚌', 'Resuelve el problema:',
        problema(f'El abono mensual del autobús costaba <b>{E(40)}</b> y este año sube un <b>5 %</b>. ¿Cuánto cuesta ahora?'))
F.resp('42,00')

# ═════════ ficha 4 · ¿qué % es? ═════════
F = T.ficha(4, '¿Qué tanto por ciento es?', '🔍', NIV[2], 'hallar qué tanto por ciento representa una parte del total, y el porcentaje de descuento o de aumento')
assert d(9) * 100 / 36 == 25
F.recuerda('Para saber qué <b>%</b> es una parte del total: <b>parte × 100 : total</b>.',
           'Ejemplo: 9 de los 36 alumnos van en bici → 9 × 100 : 36 = 900 : 36 → <span class="rec-ej">el 25 %</span>')
filas = [(18, 60), (7, 20), (45, 50), (120, 800), (3, 4), (26, 200)]
rp = [d(a) * 100 / d(b) for a, b in filas]
assert rp == [30, 35, 90, 15, 75, 13]
F.resp('30 %', '35 %', '90 %', '15 %', '75 %', '13 %')
F.ej('📋', '¿Qué tanto por ciento es? Completa:',
     tabla(['Parte', 'Total', 'Tanto por ciento'], [[mil(a), mil(b), ''] for a, b in filas]))
reb = [(80, 68), (120, 84), (40, 38)]
rb = [(d(a) - d(b), (d(a) - d(b)) * 100 / d(a)) for a, b in reb]
assert rb == [(12, 15), (36, 30), (2, 5)]
F.resp('12,00', '36,00', '2,00')
F.ej('🛍️', 'Averigua qué tanto por ciento te han descontado:',
     tabla(['Antes', 'Ahora', 'Descuento (€)', 'Descuento (%)'], [[E(a), E(b), '', ''] for a, b in reb]))
assert d(34) * 100 / 40 == 85
assert (d(25) - 20) * 100 / 25 == 20
F.ej('📝', 'Resuelve los problemas:',
     problema('En un examen de <b>40 preguntas</b>, Iván acierta <b>34</b>. ¿Qué tanto por ciento de preguntas ha acertado?', 'a') +
     problema(f'Una camiseta costaba <b>{E(25)}</b> y ahora cuesta <b>{E(20)}</b>. ¿Qué tanto por ciento de descuento le han hecho?', 'b'))
F.resp('85 %', '20 %')
# extras
assert d(4) * 100 / 10 == 40 and d(12) * 100 / 16 == 75 and d(21) * 100 / 70 == 30
F.extra('⚡', '¿Qué tanto por ciento es? Calcula como en el modelo:',
        mira(fila(f'4 de 10 → 4 × 100 : 10 = {ok("40", 40)} %')) +
        grid([f'12 de 16 → {cj(w=110)} = {cj(w=46)} %', f'21 de 70 → {cj(w=110)} = {cj(w=46)} %'], 2))
assert (d(15) - 12) * 100 / 15 == 20 and (d(25) - 20) * 100 / 25 == 20
assert (d(23) - 20) * 100 / 20 == 15 and (d(52) - 40) * 100 / 40 == 30
F.extra('📈', 'Ahora el precio <b>sube</b>. Calcula qué tanto por ciento ha subido, como en el modelo:',
        mira(fila(f'De {E(50)} a {E(54)} → sube {E(4)} → 4 × 100 : 50 = {ok("8", 40)} %')) +
        grid([f'De {E(20)} a {E(23)} → sube {cj(w=80)} € → {cj(w=46)} %', f'De {E(40)} a {E(52)} → sube {cj(w=80)} € → {cj(w=46)} %'], 1))
assert (d(54) - 50) * 100 / 50 == 8
F.resp('3,00')
assert d(18) * 100 / 24 == 75
F.extra('⚽', 'Resuelve el problema:',
        problema('Un equipo de fútbol ha jugado <b>24 partidos</b> y ha ganado <b>18</b>. ¿Qué tanto por ciento de los partidos ha ganado?'))

# ═════════ ficha 5 · sin IVA y encadenados ═════════
F = T.ficha(5, 'Precio sin IVA y descuentos encadenados', '🔗', NIV[3], 'quitar el IVA a un precio, aplicar dos descuentos seguidos y descuento más IVA')
assert d('60.50') * 100 / 121 == 50
F.recuerda('Con IVA del 21 % pagas el <b>121 %</b>. Para <b>quitar el IVA</b>: precio con IVA × 100 : 121 (con el 10 %: × 100 : 110).',
           '<b>Dos descuentos seguidos</b>: el segundo se calcula sobre el precio ya rebajado.',
           f'Ejemplo: {E("60.50")} con IVA → 60,50 × 100 : 121 → <span class="rec-ej">{E(50)} sin IVA</span>')
filas = [(D('423.50'), 21), (D('36.30'), 21), (605, 21), (55, 10), (D('108.90'), 21)]
rs = [d(p) * 100 / (100 + r) for p, r in filas]
assert rs == [350, 30, 500, 50, 90]
F.resp('350,00', '30,00', '500,00', '90,00')
F.ej('🧾', 'Quita el IVA. Completa la tabla:',
     tabla(['Precio con IVA', 'IVA', 'Precio sin IVA'], [[E(p), P(r), ''] for p, r in filas]))
enc = [(100, 20, 10), (150, 30, 10), (80, 25, 20)]
re_ = []
for p, r1, r2 in enc:
    p1 = d(p) - pct(p, r1)
    p2 = p1 - pct(p1, r2)
    re_.append((p1, p2))
assert re_ == [(80, 72), (105, D('94.5')), (60, 48)]
F.resp('72,00', '105,00', '94,50', '48,00')
F.ej('🔗', 'Aplica los dos descuentos, uno detrás de otro:',
     tabla(['Precio', '1.ª rebaja', 'Después', '2.ª rebaja', 'Precio final'], [[E(p), P(r1), '', P(r2), ''] for p, r1, r2 in enc]))
p1 = d(200) - pct(200, 20)
p2 = p1 - pct(p1, 10)
assert (p1, p2) == (160, 144) and d(200) - pct(200, 30) == 140
F.ej('🧐', f'Leo dice: «Una rebaja del 20 % y después otra del 10 % es lo mismo que una rebaja del 30 %». Compruébalo con un precio de {E(200)}:',
     f'<div class="fl">Con el 20 % y luego el 10 %: {cj(w=90)} € &nbsp;&nbsp; Con el 30 %: {cj(w=90)} €</div>'
     '<div class="fl">¿Tiene razón Leo? Explica por qué:</div>' + lineas(2))
F.resp('144,00', '140,00')
assert d(484) * 100 / 121 == 400 and 484 - 400 == 84
p1 = d(300) - pct(300, 20)
assert p1 == 240 and p1 + pct(p1, 21) == D('290.4')
F.ej('📺', 'Resuelve los problemas:',
     problema(f'Una tele cuesta <b>{E(484)}</b> con el 21 % de IVA incluido. ¿Cuánto cuesta sin IVA? ¿Cuántos euros son de IVA?', 'a') +
     problema(f'Una bici cuesta <b>{E(300)}</b> sin IVA. Primero le hacen un <b>20 %</b> de descuento y después se le suma el <b>21 %</b> de IVA. ¿Cuánto se paga?', 'b'))
F.resp('400,00', '84,00', '290,40')
# extras
F.extra('⚡', '¿Qué tanto por ciento pagas? Completa como en el modelo:',
        mira(fila(f'Descuento del 40 % → pagas el {ok("60", 40)} %')) +
        grid([f'Descuento del 15 % → pagas el {cj(w=50)} %', f'Aumento del 8 % → pagas el {cj(w=50)} %'], 2))
F.resp('108')
assert d(66) * 100 / 110 == 60 and d(132) * 100 / 110 == 120
F.extra('🧩', 'Quita el IVA del 10 % como en el modelo:',
        mira(fila(f'Una comida de {E(33)} con IVA → 33 × 100 : 110 = {ok(E(30), 90)}')) +
        grid([f'Un viaje en tren de {E(66)} con IVA → {cj(w=140)} = {cj(w=90)}', f'Una cena de {E(132)} con IVA → {cj(w=140)} = {cj(w=90)}'], 1))
assert d(33) * 100 / 110 == 30
F.resp('60,00', '120,00')
p1 = d(120) - pct(120, 40)
p2 = p1 - pct(p1, 25)
assert (p1, p2) == (72, 54) and (120 - p2) * 100 / 120 == 55
F.extra('👢', 'Resuelve el problema:',
        problema(f'Unas botas cuestan <b>{E(120)}</b>. Tienen una rebaja del <b>40 %</b> y, al pagar, te descuentan otro <b>25 %</b> del precio rebajado. ¿Cuánto pagas? ¿Qué tanto por ciento te han descontado en total?'))
F.resp('54,00', '55 %')

# ═════════ ficha 6 · repaso ═════════
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de porcentajes: tanto por ciento de una cantidad, descuentos, aumentos, IVA y qué % es una parte')
F.ej('🎯', 'Verdadero o falso:',
     vf([('El 50 % de una cantidad es su mitad.', True),
         ('Si te descuentan el 35 %, pagas el 65 % del precio.', True),
         ('Un descuento del 10 % y después otro del 10 % es lo mismo que uno del 20 %.', False),
         ('Si un precio sin IVA es de 100,00 €, con el 21 % de IVA cuesta 121,00 €.', True),
         ('Para quitar el IVA del 21 % basta con restar el 21 % del precio con IVA.', False)]))
assert d(1200) - pct(1200, 15) == 1020
assert d(28) - 21 == 7 and d(7) * 100 / 28 == 25
F.ej('🛒', 'Resuelve los problemas:',
     problema(f'Una familia compra una lavadora de <b>{E(450)}</b> y un frigorífico de <b>{E(750)}</b>. Por comprar los dos le hacen un <b>15 %</b> de descuento en el total. ¿Cuánto paga?', 'a') +
     problema('En una clase de <b>28 alumnos</b>, <b>21</b> han aprobado Matemáticas. ¿Qué tanto por ciento de la clase ha suspendido?', 'b'))
assert 450 + 750 == 1200
F.resp('1.020,00')
mix = [(f'El 35 % de {mil(60)}', pct(60, 35), ''), (f'{E(85)} con un 20 % de descuento', d(85) - pct(85, 20), '€'),
       (f'{E(70)} + el 21 % de IVA', d(70) + pct(70, 21), '€'), (f'¿Qué % es 14 de 50?', d(14) * 100 / 50, '%')]
assert [x for _, x, _ in mix] == [21, 68, D('84.7'), 28]
F.resp('68,00', '84,70')
F.ej('✏️', 'Calcula:',
     grid([f'{t} → {cj(w=170)} = {cj(w=90)} {u}' for t, _, u in mix], 1))
# extras
assert pct(80, 25) == 20 and pct(45, 20) == 9 and pct(140, 5) == 7
F.extra('⚡', 'Cálculo mental, como en el modelo:',
        mira(fila(f'25 % de 80 → 80 : 4 = {ok("20", 40)}')) +
        grid([f'20 % de 45 → {cj(w=90)} = {cj(w=46)}', f'5 % de 140 → {cj(w=90)} = {cj(w=46)}'], 2))
assert d(120) * 100 / 600 == 20 and d(240) * 100 / 600 == 40
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'De los 600 libros de la biblioteca, 120 son cómics → 120 × 100 : 600 = {ok("20", 40)} %')) +
        fila(f'De los 600 libros, 240 son novelas → {cj(w=150)} = {cj(w=46)} %'))
F.resp('40')
p1 = d(60) - pct(60, 25)
assert p1 == 45 and p1 + pct(p1, 10) == D('49.5')
F.extra('🍽️', 'Resuelve el problema:',
        problema(f'Un menú cuesta <b>{E(60)}</b> sin IVA. Con un cupón te descuentan el <b>25 %</b> y después se suma el <b>10 %</b> de IVA. ¿Cuánto pagas?'))
F.resp('49,50')


if __name__ == '__main__':
    main(T)
