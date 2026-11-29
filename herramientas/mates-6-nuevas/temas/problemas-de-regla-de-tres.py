import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent))
from motor import *
from decimal import Decimal as D

CSS = '''
.rod{display:flex;flex-direction:column;gap:7px}
.rod-it{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:16px;line-height:1.5}
.p3g{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}
.p3{border:1.5px solid #c7d6cc;border-radius:10px;padding:7px 12px;display:flex;flex-direction:column;gap:6px;justify-content:space-between}
.p3 .enun{font-size:16px;line-height:1.5}
.fila3{display:flex;align-items:center;justify-content:center;gap:16px}
.fila3 .pills{flex-direction:column;gap:5px}
.esq{border-collapse:collapse;display:inline-table;vertical-align:middle}
.esq td{padding:1px 8px 2px;text-align:center;font-weight:700;font-size:16px;height:32px;vertical-align:bottom}
.esq td.mg{font-size:15px;font-weight:800;border-bottom:1.5px solid #6f8a78}
.esq td.hu{min-width:66px;border-bottom:1.5px dashed #9bb5a4}
.esq .vok{color:#2e7d4f}
.xl{display:flex;justify-content:center;align-items:center;gap:4px;font-size:16px;font-weight:700;white-space:nowrap}
.xl .cj{min-width:58px}
.rec-esq{display:flex;align-items:center;gap:22px;flex-wrap:wrap;margin-top:2px}
.pl2{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px}
.pl2>div{display:flex;flex-direction:column;align-items:center;gap:4px}
'''
T = Tema('problemas', 'problemas-de-regla-de-tres', 'Problemas de regla de tres', 'Problemas de regla de tres', 'PROBLEMAS', 'Resolución de problemas', css=CSS)


def fx(x):
    return Fraction(D(str(x)))


def directa(a, b, c):
    return fx(b) * fx(c) / fx(a)


def inversa(a, b, c):
    return fx(a) * fx(b) / fx(c)


def n(x):
    """Número exacto en formato español (falla si no es decimal exacto)."""
    x = Fraction(x)
    assert (x * 100).denominator == 1, x
    return num(D(x.numerator) / D(x.denominator))


def e2(x):
    x = Fraction(x)
    assert (x * 100).denominator == 1, x
    return num(D(x.numerator) / D(x.denominator), 2)


def pills(ops):
    return '<span class="pills">' + ''.join(f'<span class="pv">{o}</span>' for o in ops) + '</span>'


def rodea(items, ops):
    vals = [v for _, v in items]
    assert len(set(vals)) > 1
    if len(vals) >= 4:
        assert not all(vals[i] != vals[i + 1] for i in range(len(vals) - 1)), 'alterna'
    return '<div class="rod">' + ''.join(f'<div class="rod-it"><span>{t}</span>{pills(ops)}</div>' for t, _ in items) + '</div>'


def esq(m1=None, m2=None, a=None, b=None, c=None, x=None, verde=True):
    """Tabla de la regla de tres. Sin datos → vacía, para plantearla."""
    if m1 is None:
        h = '<td class="hu"></td>'
        return (f'<table class="esq"><tr>{h}<td></td>{h}</tr><tr>{h}<td>→</td>{h}</tr><tr>{h}<td>→</td>{h}</tr></table>')
    xv = (f'<span class="vok">{x}</span>' if verde else str(x)) if x is not None else '<i>x</i>'
    return (f'<table class="esq"><tr><td class="mg">{m1}</td><td></td><td class="mg">{m2}</td></tr>'
            f'<tr><td>{a}</td><td>→</td><td>{b}</td></tr><tr><td>{c}</td><td>→</td><td>{xv}</td></tr></table>')


def xl(u, vals=None):
    if vals is None:
        return (f'<div class="xl"><i>x</i> = {cj(w=58)} × {cj(w=58)} : {cj(w=58)}</div>'
                f'<div class="xl"><i>x</i> = {cj(w=80)} {u}</div>')
    p, q, r, s = vals
    return f'<div class="xl"><i>x</i> = {p} × {q} : {r} = <b style="color:#2e7d4f">{s} {u}</b></div>'


def card(texto, u, di=False):
    pl = pills(['DIRECTA', 'INVERSA']) if di else ''
    return f'<div class="p3"><div class="enun">{texto}</div><div class="fila3">{esq()}{pl}</div>{xl(u)}</div>'


def cards(lista):
    return '<div class="p3g">' + ''.join(lista) + '</div>'


def modelo(texto, m1, m2, a, b, c, res, u, ops):
    """«Mira cómo se hace» con la tabla rellena. ops = (p, q, r) de x = p × q : r."""
    p, q, r = ops
    return mira(f'<div class="fl">{texto}</div><div class="rec-esq">{esq(m1, m2, a, b, c, res)}'
                f'<span class="xl"><i>x</i> = {p} × {q} : {r} = <b style="color:#2e7d4f">{res} {u}</b></span></div>')


def corto(F, emo, enun, cuerpo):
    """Extra corto: va el primero de los extras (sirve para tapar huecos)."""
    F.extras.insert(0, (emo, enun, cuerpo))


# ═════════ ficha 1 · directa ═════════
F = T.ficha(1, 'Problemas de regla de tres directa', '🛒', NIV[1], 'plantear y resolver problemas de proporcionalidad directa con una regla de tres')
assert directa(6, 9, 10) == 15
F.recuerda('Si al aumentar una magnitud la otra aumenta igual (el doble de kilos, el doble de euros), es <b>DIRECTA</b>: coloca cada magnitud en su columna, <b>multiplica en cruz</b> y divide entre el número que queda.',
           f'Ejemplo: «6 kg de naranjas cuestan 9 €. ¿Cuánto cuestan 10 kg?»<div class="rec-esq">{esq("kg", "€", 6, 9, 10)}'
           f'<span class="rec-ej"><i>x</i> = 9 × 10 : 6 = 90 : 6 = 15 €</span></div>')
r = [directa(2, 150, 5), directa(3, D('25.50'), 7), directa(8, 56, 5), directa(4, 240, 9)]
assert r == [375, Fraction(119, 2), 35, 540]
F.resp('375', '59,50', '35', '540')
F.ej('✏️', 'Coloca los datos en la tabla y resuelve (todas son directas):',
     cards([card('Un tren recorre <b>150 km</b> en <b>2 horas</b>, siempre a la misma velocidad. ¿Cuántos km recorre en <b>5 horas</b>?', 'km'),
            card('Tres pizzas iguales cuestan <b>25,50 €</b>. ¿Cuánto cuestan <b>siete</b> pizzas?', '€'),
            card('Con <b>8 litros</b> de pintura se pintan <b>56 m²</b> de pared. ¿Cuántos m² se pintan con <b>5 litros</b>?', 'm²'),
            card('Una máquina hace <b>240 helados</b> en <b>4 horas</b>. ¿Cuántos helados hace en <b>9 horas</b>?', 'helados')]))
assert directa(6, 750, 14) == 1750
assert directa(5, 12, 30) == 72
F.ej('🧮', 'Resuelve los problemas con una regla de tres directa:',
     problema('En una receta de croquetas para <b>6 personas</b> se usan <b>750 ml</b> de leche. ¿Cuánta leche hace falta para <b>14 personas</b>?', 'a') +
     problema('Un grifo que gotea pierde <b>12 litros</b> de agua en <b>5 días</b>. ¿Cuántos litros perderá en <b>30 días</b>?', 'b'))
F.resp('1.750 ml', '72')
assert directa(3, 1350, 8) == 3600
F.ej('📚', 'Resuelve el problema:',
        problema('Tres libros iguales pesan <b>1.350 g</b>. ¿Cuánto pesan <b>ocho</b> libros iguales?'))
F.resp('3.600')
# extras
assert [directa(3, D('13.50'), k) for k in (5, 8, 12)] == [D('22.5'), 36, 54]
F.extra('🎟️', 'Completa la tabla de proporcionalidad directa:',
        tabla(['Entradas', '3', '5', '8', '12'], [['Precio (€)', '13,50', '', '', '']]))
F.resp('22,50', '36,00', '54,00')
assert directa(4, 10, 7) == D('17.5')
assert directa(5, 3, 12) == D('7.2') and directa(9, 63, 4) == 28
F.extra('🧩', 'Ya están colocados. Resuelve como en el modelo:',
        modelo('«4 cuadernos cuestan 10 €. ¿Cuánto cuestan 7?»', 'cuadernos', '€', 4, 10, 7, '17,50', '€', (10, 7, 4)) +
        f'<div class="pl2"><div>{esq("kg", "€", 5, 3, 12)}{xl("€")}</div><div>{esq("horas", "km", 9, 63, 4)}{xl("km")}</div></div>')
F.resp('7,20', '28')


# ═════════ ficha 2 · inversa ═════════
F = T.ficha(2, 'Problemas de regla de tres inversa', '🚰', NIV[2], 'plantear y resolver problemas de proporcionalidad inversa: grifos, obreros, velocidad y tiempo')
assert inversa(5, 12, 6) == 10
F.recuerda('Si al aumentar una magnitud la otra <b>disminuye</b> igual (el doble de grifos, la mitad de tiempo), es <b>INVERSA</b>: coloca los datos igual, <b>multiplica en línea</b> (los dos de arriba) y divide entre el que queda.',
           f'Ejemplo: «5 máquinas tardan 12 h. ¿Y 6 máquinas?»<div class="rec-esq">{esq("máquinas", "horas", 5, 12, 6)}'
           f'<span class="rec-ej"><i>x</i> = 5 × 12 : 6 = 60 : 6 = 10 h</span></div>')
r = [inversa(2, 39, 3), inversa(100, 3, 120), inversa(16, 45, 24), inversa(8, 21, 12)]
assert r == [26, Fraction(5, 2), 30, 14]
F.resp('26', '2,5', '30', '14')
F.ej('✏️', 'Coloca los datos y resuelve (todas son inversas):',
     cards([card('Dos grifos iguales llenan una piscina en <b>39 horas</b>. ¿Cuánto tardan <b>tres</b> grifos?', 'horas'),
            card('Un coche a <b>100 km/h</b> tarda <b>3 horas</b> en un viaje. ¿Cuánto tarda a <b>120 km/h</b>?', 'horas'),
            card('<b>16 alumnos</b> recogen el patio en <b>45 minutos</b>. ¿Cuánto tardarían <b>24 alumnos</b>?', 'min'),
            card('Hay pienso para <b>8 cerdos</b> durante <b>21 días</b>. ¿Para cuántos días hay si son <b>12 cerdos</b>?', 'días')]))
assert inversa(10, 18, 12) == 15
assert inversa(20, 45, 25) == 36
F.ej('🧱', 'Resuelve los problemas con una regla de tres inversa:',
     problema('Para embaldosar una plaza, <b>10 albañiles</b> tardan <b>18 días</b>. ¿Cuántos días tardarían <b>12 albañiles</b> trabajando igual?', 'a') +
     problema('Un depósito se vacía en <b>45 minutos</b> si salen <b>20 litros</b> por minuto. ¿Cuánto tardaría en vaciarse si salieran <b>25 litros</b> por minuto?', 'b'))
F.resp('36')
# 9 obreros 20 días → ¿cuántos obreros para 12 días?
assert inversa(20, 9, 12) == 15
F.ej('👷', '¡Ahora lo que no sabes son los obreros! Resuelve:',
     problema('<b>9 obreros</b> terminan una obra en <b>20 días</b>. ¿Cuántos obreros hacen falta para terminarla en <b>12 días</b>?'))
F.resp('15')
assert [inversa(3, 18, k) for k in (2, 6, 9)] == [27, 9, 6]
corto(F, '🚿', 'Completa la tabla inversa (al multiplicar cada pareja sale siempre lo mismo):',
      tabla(['Grifos', '2', '3', '6', '9'], [['Horas', '', '18', '', '']]))
F.resp('27')
# extras
assert inversa(6, 8, 4) == 12 and inversa(3, 14, 7) == 6 and inversa(60, 5, 75) == 4
F.extra('🧩', 'Ya están colocados. Resuelve como en el modelo:',
        modelo('«6 amigos tocan a 8 € cada uno. ¿Y si son 4?»', 'amigos', '€ cada uno', 6, 8, 4, '12', '€', (6, 8, 4)) +
        f'<div class="pl2"><div>{esq("bombas", "horas", 3, 14, 7)}{xl("horas")}</div><div>{esq("km/h", "horas", 60, 5, 75)}{xl("horas")}</div></div>')
assert inversa(4, 33, 6) == 22
F.extra('🐴', 'Resuelve el problema:',
        problema('Un establo tiene paja para <b>4 caballos</b> durante <b>33 días</b>. ¿Para cuántos días habría paja si fueran <b>6 caballos</b>?'))
F.resp('22')

# ═════════ ficha 3 · ¿directa o inversa? ═════════
F = T.ficha(3, '¿Directa o inversa?', '🤔', NIV[2], 'decidir si un problema es de regla de tres directa, inversa o si no se puede resolver con regla de tres')
assert inversa(3, 8, 6) == 4
F.recuerda('Pregúntate: si una magnitud aumenta, ¿la otra <b>aumenta</b> (DIRECTA, en cruz) o <b>disminuye</b> (INVERSA, en línea)? Y si no cambian siempre igual, <b>no es una regla de tres</b>.',
           'Ejemplo: 3 albañiles tardan 8 días; 6 albañiles tardan menos → INVERSA → <span class="rec-ej"><i>x</i> = 3 × 8 : 6 = 4 días</span>')
F.ej('🎯', '¿Directa o inversa? Rodea (no hace falta calcular):',
     rodea([('Los litros de gasolina que echo y lo que pago.', 'D'),
            ('Las personas que pintan una valla y el tiempo que tardan.', 'I'),
            ('La velocidad de una corredora y lo que tarda en hacer 10 km.', 'I'),
            ('Los metros de cable que compro y lo que pesan.', 'D'),
            ('Los invitados de una fiesta y la tarta que le toca a cada uno.', 'I'),
            ('Las vueltas de una noria y los minutos que gira.', 'D')], ['DIRECTA', 'INVERSA']))
assert directa(4, 600, 7) == 1050
F.ej('🧐', '¡Cuidado! ¿Se puede resolver con una regla de tres? Rodea SÍ o NO y escribe la respuesta si la sabes:',
     '<div class="rod">' +
     f'<div class="rod-it"><span>a) Tres toallas tendidas al sol tardan 2 horas en secarse. ¿Cuánto tardan seis toallas tendidas a la vez?</span>{pills(["SÍ", "NO"])}</div>' +
     f'<div class="rod-it"><span>b) A los 10 años, Lucía medía 1,40 m. ¿Cuánto medirá a los 20 años?</span>{pills(["SÍ", "NO"])}</div>' +
     f'<div class="rod-it"><span>c) Cuatro bolsas iguales de pipas pesan 600 g. ¿Cuánto pesan siete bolsas?</span>{pills(["SÍ", "NO"])}</div>' +
     '</div>' + f'<div class="fl" style="margin-top:8px">a) {cj(w=110)} &nbsp; b) {cj(w=110)} &nbsp; c) {cj(w=110)}</div>')
F.resp('1.050')
r = [directa(5, 40, 8), inversa(75, 4, 100), inversa(4, 45, 6), directa(12, 8, 21)]
assert r == [64, 3, 30, 14]
F.resp('64', '30', '14')
F.ej('✏️', 'Rodea si es directa o inversa, coloca los datos y resuelve:',
     cards([card('Por <b>5 horas</b> cuidando niños, Paula cobra <b>40 €</b>. ¿Cuánto cobra por <b>8 horas</b>?', '€', True),
            card('Un camión a <b>75 km/h</b> tarda <b>4 horas</b> en un viaje. ¿Cuánto tarda a <b>100 km/h</b>?', 'horas', True),
            card('<b>4 amigos</b> se reparten un premio y tocan a <b>45 €</b> cada uno. ¿Cuánto tocarían si fueran <b>6</b>?', '€', True),
            card('Con <b>12 kg</b> de tomates se hacen <b>8 botes</b> de salsa. ¿Cuántos botes se hacen con <b>21 kg</b>?', 'botes', True)]))
corto(F, '🔁', '¿Directa o inversa? Rodea:',
      rodea([('Los kilos de harina y los bizcochos que salen.', 'D'),
             ('Las personas de una mudanza y las horas que tardan.', 'I'),
             ('Las personas que pagan un regalo y lo que pone cada una.', 'I')], ['DIRECTA', 'INVERSA']))
# extras
assert inversa(20, 3, 4) == 15
F.extra('🍪', 'Piensa si es directa o inversa y resuelve:',
        problema('Una caja de galletas da para <b>20 días</b> si se comen <b>3 galletas</b> al día. ¿Para cuántos días daría si se comieran <b>4 galletas</b> al día?'))
F.resp('15')
assert directa(2, 7, 6) == 21
F.extra('🧩', 'Rodea si es directa o inversa y resuelve como en el modelo:',
        modelo('«2 kg de cerezas cuestan 7 €. ¿Cuánto cuestan 6 kg?» → más kilos, más euros: DIRECTA', 'kg', '€', 2, 7, 6, '21', '€', (7, 6, 2)) +
        cards([card('<b>6 cajeros</b> atienden una cola en <b>20 minutos</b>. ¿Cuánto tardarían <b>8 cajeros</b>?', 'min', True),
               card('Un rollo de <b>5 m</b> de tela cuesta <b>18 €</b>. ¿Cuánto cuestan <b>15 m</b>?', '€', True)]))
assert inversa(6, 20, 8) == 15 and directa(5, 18, 15) == 54
F.resp('54')

# ═════════ ficha 4 · dos pasos ═════════
F = T.ficha(4, 'Problemas de dos pasos', '👣', NIV[2], 'problemas de regla de tres directa e inversa que necesitan otra operación después')
assert directa(3, D('4.50'), 5) == D('7.5') and 10 - D('7.50') == D('2.50')
F.recuerda('Muchos problemas tienen <b>dos pasos</b>: primero la regla de tres y después otra operación (restar, sumar, comparar…). Lee bien qué te preguntan al final.',
           'Ejemplo: 3 kg de manzanas cuestan 4,50 €. Compro 5 kg y pago con 10 € → 4,50 × 5 : 3 = 7,50 € → <span class="rec-ej">me devuelven 10 − 7,50 = 2,50 €</span>')
assert directa(100, 8, 425) == 34 and 34 - 20 == 14
assert directa(3, 18, 14 - 9) == 30 and 100 - 30 == 70
F.ej('🚐', 'Resuelve los problemas (regla de tres directa + otra operación):',
     problema('Una furgoneta gasta <b>8 litros</b> de gasoil cada <b>100 km</b>. Va a hacer un viaje de <b>425 km</b> y tiene <b>20 litros</b> en el depósito. ¿Cuántos litros le faltan?', 'a') +
     problema('Una costurera cose <b>18 camisetas</b> en <b>3 horas</b>. Hoy trabaja de <b>9:00 a 14:00</b>. ¿Cuántas camisetas cose hoy? Si le han encargado 100, ¿cuántas le faltan?', 'b'))
F.resp('34', '14 litros', '70')
assert inversa(60, 2, 80) == D('1.5') and 120 - 90 == 30
assert inversa(8, 45, 10) == 36 and 45 - 36 == 9
F.ej('🏡', 'Resuelve los problemas (regla de tres inversa + otra operación):',
     problema('Un autobús escolar a <b>60 km/h</b> tarda <b>2 horas</b> en llegar a una granja escuela. Si fuera a <b>80 km/h</b>, ¿cuántos minutos se ahorraría?', 'a') +
     problema('<b>8 amigos</b> alquilan una casa rural y pagan <b>45 €</b> cada uno. Si se apuntan <b>2 amigos más</b> y pagan a partes iguales, ¿cuánto pagará cada uno? ¿Cuánto se ahorra cada uno de los primeros?', 'b'))
F.resp('36', '1,5')
assert [directa(2, D('3.60'), k) for k in (5, 8)] == [9, D('14.4')]
corto(F, '🍎', 'Completa la tabla de proporcionalidad directa:',
      tabla(['Kilos de manzanas', '2', '5', '8'], [['Precio (€)', '3,60', '', '']]))
F.resp('9,00', '14,40')
# extras
assert directa(4, 6, 10) == 15 and 20 - 15 == 5
assert directa(6, 9, 10) == 15
F.extra('🧩', 'Completa los dos pasos como en el modelo:',
        mira(fila(f'«4 batidos cuestan 6 €. Compro 10 y pago con 20 €.» → 6 × 10 : 4 = {ok("15", 40)} € → cambio: 20 − 15 = {ok("5", 40)} €')) +
        fila(f'«5 batidos cuestan 8 €. Compro 12 y pago con 50 €.» → {cj(w=150)} = {cj(w=60)} € → cambio: {cj(w=120)} = {cj(w=60)} €'))
assert directa(5, 8, 12) == D('19.2') and 50 - D('19.20') == D('30.80')
F.resp('19,20', '30,80')
assert directa(2, 18, 7) == 63 and 150 - 40 - 63 == 47
F.extra('📖', 'Resuelve el problema:',
        problema('Marta lee <b>18 páginas</b> en <b>2 días</b>, siempre al mismo ritmo. Su libro tiene <b>150 páginas</b> y ya lleva leídas <b>40</b>. ¿Cuántas páginas le quedarán por leer dentro de <b>7 días</b>?'))
F.resp('63', '47')

# ═════════ ficha 5 · con unidades y varios pasos ═════════
F = T.ficha(5, 'Con unidades y varios pasos', '🧠', NIV[3], 'regla de tres con cambio de unidades (g y kg, minutos y horas) y problemas de varios pasos')
assert directa(500, 12, 2000) == 48
F.recuerda('Antes de la regla de tres, pon cada magnitud en la <b>misma unidad</b> en las dos filas (g y kg, minutos y horas…).',
           'Ejemplo: 500 g de jamón cuestan 12 €. ¿Cuánto cuestan 2 kg? → 2 kg = 2.000 g → <span class="rec-ej"><i>x</i> = 12 × 2.000 : 500 = 48 €</span>')
r = [directa(250, D('3.20'), 1000), directa(2, 9, 30), directa(40, 60, 120), inversa(4, 3 * 60, 16)]
assert r == [D('12.8'), 135, 180, 45]
F.resp('12,80', '135', '180', '45')
F.ej('⏱️', 'Pasa a la misma unidad, coloca los datos y resuelve:',
     cards([card('<b>250 g</b> de queso cuestan <b>3,20 €</b>. ¿Cuánto cuesta <b>1 kg</b>?', '€'),
            card('Un grifo echa <b>9 litros</b> en <b>2 minutos</b>. ¿Cuántos litros echa en <b>media hora</b>?', 'litros'),
            card('Un tren recorre <b>60 km</b> en <b>40 minutos</b>. ¿Cuántos km recorre en <b>2 horas</b>, a la misma velocidad?', 'km'),
            card('Andando a <b>4 km/h</b>, Leo tarda <b>3 horas</b> en una ruta. ¿Cuántos <b>minutos</b> tarda en bici a <b>16 km/h</b>?', 'min')]))
# obreros que se unen
assert 20 - 5 == 15 and inversa(6, 15, 9) == 10
assert 30 - 6 == 24 and inversa(12, 24, 8) == 36
F.ej('🐄', 'Resuelve los problemas (¡fíjate en lo que ya ha pasado!):',
     problema('<b>6 obreros</b> tardan <b>20 días</b> en hacer un muro. Después de trabajar <b>5 días</b>, llegan <b>3 obreros</b> más. ¿Cuántos días tardan en terminar lo que falta?', 'a') +
     problema('Una granja tiene pienso para <b>12 vacas</b> durante <b>30 días</b>. A los <b>6 días</b> venden <b>4 vacas</b>. ¿Para cuántos días más hay pienso?', 'b'))
F.resp('10 días', '36 días')
assert directa(3, 12, 4) == 16 and inversa(3, 12, 4) == 9
F.ej('🧐', 'Leo ha resuelto así este problema: «3 máquinas iguales tardan 12 horas en un trabajo. ¿Cuánto tardan 4 máquinas?»',
     f'<div class="mira" style="background:#fff"><div class="rec-esq">Leo: {esq("máquinas", "horas", 3, 12, 4, 16, verde=False)}<span class="xl"><i>x</i> = 12 × 4 : 3 = 16 horas</span></div></div>'
     '<div class="fl">¿Qué ha hecho mal? ¿Cómo se ve, sin calcular, que 16 horas no puede ser?</div>' + lineas(2) +
     f'<div class="fl" style="margin-top:8px">Resultado correcto: {cj()} horas</div>')
corto(F, '🔄', 'Pasa a la unidad que se pide, como en el modelo:',
      mira(fila(f'2,5 kg = {ok("2.500", 70)} g')) +
      grid([f'3,2 kg = {cj(w=70)} g', f'1 h 40 min = {cj(w=60)} min', f'1,5 h = {cj(w=60)} min'], 3))
F.resp('3.200', '100', '90')
# extras
assert directa(200, 3, 1500) == D('22.5')
assert directa(15, 2, 60) == 8
F.extra('🧩', 'Pasa a la misma unidad y resuelve como en el modelo:',
        mira(fila(f'«200 g de nueces cuestan 3 €. ¿Y 1,5 kg?» → 1,5 kg = {ok("1.500", 60)} g → 3 × 1.500 : 200 = {ok("22,50", 60)} €')) +
        fila(f'«400 g de almendras cuestan 6 €. ¿Y 2,4 kg?» → 2,4 kg = {cj(w=60)} g → {cj(w=150)} = {cj(w=60)} €') +
        fila(f'«Un ventilador gasta 2 céntimos en 15 min. ¿Y en 3 h?» → 3 h = {cj(w=60)} min → {cj(w=150)} = {cj(w=60)} céntimos'))
assert directa(400, 6, 2400) == 36 and directa(15, 2, 180) == 24
F.resp('2.400', '36', '180', '24')
assert inversa(8, 6, 6) == 8 and 8 - 6 == 2
F.extra('🖨️', 'Resuelve el problema:',
        problema('<b>8 impresoras</b> iguales hacen un pedido en <b>6 horas</b>. Justo antes de empezar se estropean <b>2</b>. ¿Cuántas horas tardarán las que quedan? ¿Cuántas horas más de lo previsto?'))

# ═════════ ficha 6 · repaso ═════════
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de problemas de regla de tres directa e inversa, con unidades y de dos pasos')
F.ej('🎯', 'Verdadero o falso:',
     vf([('Si 2 kg de peras cuestan 3 €, 6 kg cuestan 9 €.', True),
         ('Si 5 pintores tardan 4 días, 10 pintores tardan 8 días.', False),
         ('La edad de una persona y su peso son magnitudes directamente proporcionales.', False),
         ('En la regla de tres inversa se multiplican los dos números de arriba.', True),
         ('Antes de la regla de tres hay que poner cada magnitud en la misma unidad.', True)]))
r = [directa(6, 27, 10), inversa(5, 24, 8), inversa(90, 4, 120), directa(3, 75, 8)]
assert r == [45, 15, 3, 200]
F.resp('45', '200')
F.ej('✏️', 'Rodea si es directa o inversa, coloca los datos y resuelve:',
     cards([card('<b>6 entradas</b> del zoo cuestan <b>27 €</b>. ¿Cuánto cuestan <b>10 entradas</b>?', '€', True),
            card('<b>5 segadoras</b> cortan el césped de un campo en <b>24 minutos</b>. ¿Cuánto tardan <b>8 segadoras</b>?', 'min', True),
            card('Un tren a <b>90 km/h</b> tarda <b>4 horas</b>. ¿Cuánto tarda a <b>120 km/h</b>?', 'horas', True),
            card('Un ciclista recorre <b>75 km</b> en <b>3 horas</b>. ¿Cuántos km recorre en <b>8 horas</b>, al mismo ritmo?', 'km', True)]))
assert directa(250, D('1.80'), 1000) == D('7.2') and 20 - D('7.20') == D('12.80')
assert 24 - 4 == 20 and inversa(10, 20, 8) == 25
F.ej('🧀', 'Resuelve los problemas:',
     problema('<b>250 g</b> de aceitunas cuestan <b>1,80 €</b>. Compro <b>1 kg</b> y pago con un billete de <b>20 €</b>. ¿Cuánto me devuelven?', 'a') +
     problema('<b>10 voluntarios</b> limpian una playa en <b>24 horas</b>. Tras <b>4 horas</b> de trabajo, se van <b>2 voluntarios</b>. ¿Cuántas horas tardan los demás en terminar?', 'b'))
F.resp('12,80', '25')
# extras
assert directa(4, 14, 6) == 21 and inversa(4, 14, 7) == 8
F.extra('🧩', 'Escribe si es DIRECTA o INVERSA y resuelve como en el modelo:',
        mira(fila(f'«4 obreros tardan 14 días. ¿Y 7 obreros?» → INVERSA → 4 × 14 : 7 = {ok("8", 40)} días')) +
        fila(f'«4 kg de carne cuestan 14 €. ¿Y 7 kg?» → {cj(w=86)} → {cj(w=120)} = {cj(w=56)} €') +
        fila(f'«3 grifos llenan un depósito en 20 h. ¿Y 5?» → {cj(w=86)} → {cj(w=120)} = {cj(w=56)} h'))
assert directa(4, 14, 7) == D('24.5') and inversa(3, 20, 5) == 12
F.resp('24,50', '24,5', '12')
assert directa(5, 2, 30) == 12 and 12 * D('1.50') == 18
F.extra('🍋', 'Resuelve el problema:',
        problema('Con <b>5 limones</b> se hacen <b>2 litros</b> de limonada. Para una fiesta queremos hacer limonada con <b>30 limones</b> y venderla a <b>1,50 €</b> el litro. ¿Cuánto dinero sacaremos si la vendemos toda?'))
F.resp('18')

if __name__ == '__main__':
    main(T)
