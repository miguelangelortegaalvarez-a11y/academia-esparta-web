import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent))
from motor import *
from math import gcd

CSS = '''
.rod{display:flex;flex-direction:column;gap:7px}
.rod-it{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:16px;line-height:1.5}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:12px 16px}
.cd{border:1.5px solid #c7d6cc;border-radius:10px;padding:7px 12px;font-size:16px;line-height:1.5;display:flex;flex-direction:column;gap:6px;justify-content:space-between}
.cd .pie-cd{display:flex;justify-content:space-between;align-items:center;gap:8px}
'''
T = Tema('problemas', 'problemas-de-mcm-y-mcd', 'Problemas de mcm y mcd', 'Problemas de mcm y mcd', 'PROBLEMAS', 'Resolución de problemas', css=CSS)


def mcm(*xs):
    r = 1
    for x in xs:
        r = r * x // gcd(r, x)
    return r


def mcd(*xs):
    r = 0
    for x in xs:
        r = gcd(r, x)
    return r


def hora(h, m):
    h += m // 60
    m = m % 60
    return f'{h}:{m:02d}'


def pills(ops):
    return '<span class="pills">' + ''.join(f'<span class="pv">{o}</span>' for o in ops) + '</span>'


def rodea(items, ops=('mcm', 'mcd')):
    """items = [(texto, opción correcta)]: ni todas iguales ni alternando."""
    vals = [v for _, v in items]
    assert len(set(vals)) > 1
    if len(vals) >= 4:
        assert not all(vals[i] != vals[i + 1] for i in range(len(vals) - 1)), 'alterna'
    return '<div class="rod">' + ''.join(f'<div class="rod-it"><span>{t}</span>{pills(ops)}</div>' for t, _ in items) + '</div>'


def cards(items):
    return '<div class="cards">' + ''.join(f'<div class="cd">{x}</div>' for x in items) + '</div>'


def card_calc(texto, unidad, w=60):
    return f'{texto}<div class="pie-cd">{pills(["mcm", "mcd"])}<span>= {cj(w=w)} {unidad}</span></div>'


def figs(items):
    return '<div class="fig">' + ''.join(f'<div>{s}<div>{t}</div></div>' for s, t in items) + '</div>'


def rect(a_txt, b_txt, wa, hb, color=2, cuadros=None):
    """Rectángulo con sus medidas (cota abajo y a la izquierda)."""
    fill, st = COL[color]
    x0, y0 = int(26 + 9.5 * len(b_txt)), 10
    W = x0 + wa + 20
    Hh = y0 + hb + 40
    s = f'<svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">'
    s += f'<rect x="{x0}" y="{y0}" width="{wa}" height="{hb}" fill="{fill}" stroke="{st}" stroke-width="2.5" stroke-linejoin="round"/>'
    if cuadros:
        n, m = cuadros
        for i in range(1, n):
            x = x0 + wa * i / n
            s += f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y0+hb}" stroke="{st}" stroke-width="1" stroke-dasharray="4 3"/>'
        for j in range(1, m):
            y = y0 + hb * j / m
            s += f'<line x1="{x0}" y1="{y}" x2="{x0+wa}" y2="{y}" stroke="{st}" stroke-width="1" stroke-dasharray="4 3"/>'
    yb = y0 + hb + 14
    s += f'<line x1="{x0}" y1="{yb}" x2="{x0+wa}" y2="{yb}" stroke="#333" stroke-width="1.5"/>'
    s += f'<line x1="{x0}" y1="{yb-5}" x2="{x0}" y2="{yb+5}" stroke="#333" stroke-width="1.5"/><line x1="{x0+wa}" y1="{yb-5}" x2="{x0+wa}" y2="{yb+5}" stroke="#333" stroke-width="1.5"/>'
    s += f'<text x="{x0+wa/2}" y="{yb+20}" text-anchor="middle" font-size="15">{a_txt}</text>'
    xl = x0 - 12
    s += f'<line x1="{xl}" y1="{y0}" x2="{xl}" y2="{y0+hb}" stroke="#333" stroke-width="1.5"/>'
    s += f'<line x1="{xl-5}" y1="{y0}" x2="{xl+5}" y2="{y0}" stroke="#333" stroke-width="1.5"/><line x1="{xl-5}" y1="{y0+hb}" x2="{xl+5}" y2="{y0+hb}" stroke="#333" stroke-width="1.5"/>'
    s += f'<text x="{xl-6}" y="{y0+hb/2+5}" text-anchor="end" font-size="15">{b_txt}</text>'
    return s + '</svg>'


def prob_fig(texto, svg):
    """Problema con el dibujo junto al enunciado y Datos · Operación · Solución a todo el ancho."""
    return (f'<div class="pb"><div style="display:flex;gap:18px;align-items:center;margin-bottom:6px">'
            f'<div class="pb-t" style="flex:1;margin:0">{texto}</div><div>{svg}</div></div>{dos(130)}</div>')


def corto(F, emo, enun, cuerpo):
    """Extra corto: va el primero de los extras (sirve para tapar huecos)."""
    F.extras.insert(0, (emo, enun, cuerpo))


# ═════════ ficha 1 · ¿mcm o mcd? ═════════
F = T.ficha(1, '¿mcm o mcd?', '🤔', NIV[1], 'distinguir en un problema cuándo hay que calcular el mcm (volver a coincidir, el menor número) y cuándo el mcd (repartir en partes iguales lo más grandes posible)')
assert mcm(4, 10) == 20
F.recuerda('Si buscas cuándo <b>vuelven a coincidir</b> dos cosas que se repiten, o <b>el menor número</b> que es múltiplo de varios → <b>mcm</b>.',
           'Si buscas <b>repartir</b> o <b>cortar</b> en partes iguales, <b>lo más grandes posible</b> y sin que sobre nada → <b>mcd</b>.',
           'Ejemplo: dos grifos gotean a la vez, uno cada 4 s y otro cada 10 s. ¿Cuándo vuelven a coincidir? → <span class="rec-ej">mcm(4, 10) = 20 s</span>')
F.ej('🎯', '¿Qué hay que calcular? Rodea <b>mcm</b> o <b>mcd</b> (todavía no hace falta calcular):',
     rodea([('Dos faros se encienden a la vez, uno cada 12 s y otro cada 18 s. ¿Cuándo vuelven a coincidir?', 'mcm'),
            ('Cortamos dos listones de 60 cm y 84 cm en trozos iguales, lo más largos posible.', 'mcd'),
            ('Hacemos el mayor número de lotes posible, todos iguales, con 24 lápices y 32 gomas, sin que sobre nada.', 'mcd'),
            ('El menor número de cromos que se puede repartir en sobres de 5 o de 6 sin que sobre.', 'mcm'),
            ('Marta riega los cactus cada 15 días y los abona cada 10. ¿Cuándo vuelve a hacer las dos cosas el mismo día?', 'mcm'),
            ('Baldosas cuadradas, las más grandes posible, para cubrir un patio de 6 m por 4 m.', 'mcd')]))
# 2 rodea y calcula
c2 = [(mcm(3, 7), 'días'), (mcd(20, 28), 'ramos'), (mcm(6, 9), 'min'), (mcd(35, 49), 'cm')]
assert c2 == [(21, 'días'), (4, 'ramos'), (18, 'min'), (7, 'cm')]
F.resp('21')
assert mcm(4, 6) == 12 and mcd(4, 6) == 2 and mcm(7, 9) == 63 and mcd(26, 39) == 13
corto(F, '🧮', 'Calcula como en el modelo:',
      mira(fila(f'mcm(4, 6) = {ok("12", 40)} · mcd(4, 6) = {ok("2", 40)}')) +
      grid([f'mcm(7, 9) = {cj()}', f'mcd(26, 39) = {cj()}'], 2))
F.resp('63', '13')
F.ej('✏️', 'Rodea <b>mcm</b> o <b>mcd</b> y calcula:',
     cards([card_calc('Pablo nada cada 3 días y Lucía cada 7. Hoy nadan juntos. ¿Dentro de cuántos días vuelven a coincidir?', 'días'),
            card_calc('Con 20 rosas y 28 margaritas se hacen ramos iguales (las mismas flores de cada tipo), el mayor número de ramos posible. ¿Cuántos ramos?', 'ramos'),
            card_calc('Un tranvía pasa cada 6 min y un autobús cada 9 min. Ahora pasan juntos. ¿Dentro de cuántos minutos coinciden otra vez?', 'min'),
            card_calc('Dos cintas de 35 cm y 49 cm se cortan en trozos iguales, lo más largos posible. ¿Cuánto mide cada trozo?', 'cm')]))
# 3 problemas
assert mcm(10, 25) == 50 and hora(8, 50) == '8:50'
assert mcd(45, 75) == 15
F.ej('🚌', 'Primero decide si es mcm o mcd. Después, resuelve:',
     problema('Dos autobuses salen de la plaza a las <b>8:00</b>. Uno vuelve a salir cada <b>10 minutos</b> y el otro cada <b>25 minutos</b>. ¿A qué hora vuelven a salir juntos?', 'a') +
     problema('Ana tiene una cuerda roja de <b>45 cm</b> y una azul de <b>75 cm</b>. Quiere cortarlas en trozos iguales, lo más largos posible, sin que sobre nada. ¿Cuánto medirá cada trozo?', 'b'))
F.resp('8:50', '15 cm')
# extras
assert mcd(18, 27) == 9 and mcm(8, 14) == 56 and mcd(16, 40) == 8
F.extra('🧩', 'Escribe si es mcm o mcd y calcula, como en el modelo:',
        mira(fila(f'Bolsas iguales con 18 peras y 27 manzanas, el mayor número de bolsas → {ok("mcd", 50)}(18, 27) = {ok("9", 40)} bolsas')) +
        fila(f'Dos luces parpadean cada 8 s y cada 14 s. ¿Cuándo coinciden? → {cj(w=50)}(8, 14) = {cj()} s') +
        fila(f'Trozos iguales y lo más largos posible de dos tablas de 16 dm y 40 dm → {cj(w=50)}(16, 40) = {cj()} dm'))
F.resp('56')
assert mcm(6, 16) == 48
F.extra('🐕', 'Resuelve el problema:',
        problema('Kevin pasea al perro cada <b>6 días</b> por el parque grande y su prima cada <b>16 días</b>. Hoy se han encontrado allí. ¿Dentro de cuántos días volverán a encontrarse?'))
F.resp('48')

# ═════════ ficha 2 · volver a coincidir ═════════
F = T.ficha(2, 'Volver a coincidir', '🚦', NIV[2], 'problemas de mcm: autobuses, faros, alarmas y horarios que vuelven a coincidir')
assert mcm(6, 15) == 30
F.recuerda('Si dos cosas empiezan <b>a la vez</b> y se repiten cada cierto tiempo, vuelven a coincidir pasado el <b>mcm</b> de los dos tiempos.',
           'Ejemplo: un faro destella cada 6 s y otro cada 15 s → mcm(6, 15) = 30 → <span class="rec-ej">coinciden cada 30 s</span>')
filas = [(12, 16), (20, 35), (8, 14), (15, 18)]
res = [mcm(a, c) for a, c in filas]
assert res == [48, 140, 56, 90]
hs = [hora(9, r) for r in res]
assert hs == ['9:48', '11:20', '9:56', '10:30']
F.resp('48', '140', '56', '90', '9:48', '11:20', '9:56', '10:30')
F.ej('📋', 'Dos campanas tocan juntas a las <b>9:00</b>. Completa la tabla:',
     tabla(['Tocan cada…', 'mcm (minutos)', 'Vuelven a coincidir a las…'], [[f'{a} min y {c} min', '', ''] for a, c in filas]))
assert mcm(15, 20) == 60
veces = len(range(8 * 60, 12 * 60 + 1, 60))
assert veces == 5
F.ej('⏰', 'Resuelve el problema (¡tiene dos pasos!):',
     problema('Dos alarmas suenan juntas a las <b>8:00</b>. Una suena cada <b>15 minutos</b> y la otra cada <b>20 minutos</b>. ¿Cuántas veces suenan juntas desde las 8:00 hasta las 12:00, contando la de las 8:00 y la de las 12:00?'))
assert mcm(40, 60) == 120 and 120 // 40 == 3
assert mcm(4, 6, 9) == 36
F.ej('🚥', 'Resuelve los problemas:',
     problema('Dos semáforos se ponen en verde a la vez. Uno se pone en verde cada <b>40 segundos</b> y el otro cada <b>60 segundos</b>. ¿Dentro de cuántos segundos vuelven a coincidir? ¿Cuántas veces se habrá puesto en verde el primero en ese tiempo, sin contar la primera vez?', 'a') +
     problema('Eva va a la biblioteca cada <b>4 días</b>, Sara cada <b>6</b> y Nuria cada <b>9</b>. Hoy han coincidido las tres. ¿Dentro de cuántos días volverán a coincidir?', 'b'))
F.resp('120', '36')
assert mcm(4, 14) == 28 and mcm(10, 35) == 70 and mcm(6, 21) == 42
corto(F, '🔔', 'Dos timbres suenan a la vez. ¿Cada cuánto vuelven a coincidir? Mira el modelo:',
      mira(fila(f'Cada 4 s y cada 14 s → mcm = {ok("28", 40)} s')) +
      grid([f'Cada 10 s y cada 35 s → {cj()} s', f'Cada 6 s y cada 21 s → {cj()} s'], 2))
F.resp('70', '42')
# extras
assert mcm(10, 12) == 60 and mcm(9, 15) == 45 and hora(11, 45) == '11:45' and mcm(25, 40) == 200 and hora(7, 30 + 200) == '10:50'
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Cada 10 y cada 12 min, desde las 17:00 → mcm = {ok("60", 46)} min → coinciden a las {ok("18:00", 66)}')) +
        fila(f'Cada 9 y cada 15 min, desde las 11:00 → mcm = {cj(w=50)} min → a las {cj(w=66)}') +
        fila(f'Cada 25 y cada 40 min, desde las 7:30 → mcm = {cj(w=50)} min → a las {cj(w=66)}'))
F.resp('45', '11:45', '200', '10:50')
assert mcm(18, 24) == 72
F.extra('🌊', 'Resuelve el problema:',
        problema('En la costa hay dos faros. Uno da un destello cada <b>18 segundos</b> y el otro cada <b>24 segundos</b>. Si acaban de destellar a la vez, ¿cuántos segundos pasarán hasta que vuelvan a coincidir?'))
F.resp('72')

# ═════════ ficha 3 · repartir en partes iguales ═════════
F = T.ficha(3, 'Repartir en partes iguales', '✂️', NIV[2], 'problemas de mcd: cortar en trozos iguales lo más largos posible, hacer lotes iguales y cubrir con cuadrados')
assert mcd(32, 40) == 8 and 32 // 8 + 40 // 8 == 9
F.recuerda('Para <b>cortar</b> o <b>repartir</b> varias cantidades en partes <b>iguales</b>, <b>lo más grandes posible</b> y sin que sobre nada, calcula el <b>mcd</b>.',
           'Ejemplo: dos cintas de 32 cm y 40 cm → mcd(32, 40) = 8 → trozos de 8 cm → <span class="rec-ej">4 + 5 = 9 trozos</span>')
filas = [(36, 84), (45, 63), (56, 70), (40, 100)]
res = [(mcd(a, c), a // mcd(a, c) + c // mcd(a, c)) for a, c in filas]
assert res == [(12, 10), (9, 12), (14, 9), (20, 7)]
F.resp('12 cm', '14 cm', '20 cm')
F.ej('🎀', 'Cortamos cada pareja de cintas en trozos iguales, lo más largos posible. Completa:',
     tabla(['Cintas de…', 'Cada trozo mide (mcd)', 'Número de trozos'], [[f'{a} cm y {c} cm', '', ''] for a, c in filas]))
assert mcd(420, 300) == 60 and (420 // 60) * (300 // 60) == 35
F.resp('60 cm', '35')
assert mcd(18, 24) == 6 and mcd(28, 42) == 14 and mcd(27, 36) == 9
corto(F, '📏', 'Trozos iguales, lo más largos posible. Mira el modelo:',
      mira(fila(f'Cuerdas de 18 m y 24 m → mcd = {ok("6", 40)} m')) +
      grid([f'Cuerdas de 28 m y 42 m → {cj()} m', f'Cuerdas de 27 m y 36 m → {cj()} m'], 2))
F.ej('🟩', 'Resuelve el problema:',
     prob_fig('Queremos cubrir el suelo de una habitación de <b>420&nbsp;cm</b> por <b>300&nbsp;cm</b> con baldosas cuadradas, lo más grandes posible y sin cortar ninguna. ¿Cuánto mide el lado de cada baldosa? ¿Cuántas baldosas hacen falta?',
              rect("420 cm", "300 cm", 150, 107, color=1)))
assert mcd(24, 36) == 12 and 24 // 12 == 2 and 36 // 12 == 3
assert mcd(12, 16) == 4 and 12 // 4 == 3 and 16 // 4 == 4 and 12 + 16 <= 28
F.ej('🎁', 'Resuelve los problemas:',
     problema('Una tienda tiene <b>24 botellas de agua</b> y <b>36 zumos</b>. Quiere hacer packs iguales, todos con lo mismo, el mayor número de packs posible y sin que sobre nada. ¿Cuántos packs hace? ¿Qué lleva cada pack?', 'a') +
     problema('En una clase hay <b>12 chicos</b> y <b>16 chicas</b>. La profe quiere hacer el mayor número posible de equipos iguales (los mismos chicos y chicas en cada uno). ¿Cuántos equipos hace? ¿Cuántos chicos y chicas hay en cada equipo?', 'b'))
# extras
assert mcd(24, 42) == 6 and mcd(27, 45) == 9 and 27 // 9 + 45 // 9 == 8 and mcd(39, 52) == 13 and 39 // 13 + 52 // 13 == 7
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Cuerdas de 24 m y 42 m → mcd(24, 42) = {ok("6", 40)} m → {ok("4", 30)} + {ok("7", 30)} = {ok("11", 30)} trozos')) +
        fila(f'Cuerdas de 27 m y 45 m → mcd = {cj(w=46)} m → {cj(w=34)} + {cj(w=34)} = {cj(w=34)} trozos') +
        fila(f'Cuerdas de 39 m y 52 m → mcd = {cj(w=46)} m → {cj(w=34)} + {cj(w=34)} = {cj(w=34)} trozos'))
F.resp('13')
assert mcd(90, 120) == 30 and 90 // 30 + 120 // 30 == 7
F.extra('✏️', 'Resuelve el problema:',
        problema('Hay <b>90 lápices rojos</b> y <b>120 azules</b>. Se guardan en cajas iguales, de un solo color, con el mayor número de lápices posible en cada caja y sin que sobre ninguno. ¿Cuántos lápices lleva cada caja? ¿Cuántas cajas hacen falta?'))
F.resp('30')

# ═════════ ficha 4 · el menor número que… ═════════
F = T.ficha(4, 'El menor número que…', '🔢', NIV[2], 'problemas de mcm: el menor número que se puede agrupar de varias maneras, el cuadrado más pequeño con baldosas y múltiplos comunes entre dos números')
assert mcm(6, 8) == 24
F.recuerda('El <b>menor</b> número que se puede agrupar exactamente de varias maneras (de 6 en 6, de 8 en 8…) es el <b>mcm</b>. Los demás son sus múltiplos.',
           'Ejemplo: el menor número de caramelos que se reparte exacto en bolsas de 6 o de 8 → <span class="rec-ej">mcm(6, 8) = 24 caramelos</span>')
it = [(4, 5, 'alumnos que se pueden colocar en filas de 4 o de 5'), (9, 12, 'huevos que se pueden guardar en cajas de 9 o de 12'),
      (10, 15, 'cromos que se pueden repartir en sobres de 10 o de 15'), (14, 35, 'flores que caben en ramos de 14 o de 35')]
r4 = [mcm(a, c) for a, c, _ in it]
assert r4 == [20, 36, 30, 70]
F.resp('36', '30', '70')
F.ej('✏️', 'Calcula el menor número de…',
     grid([f'… {t}: {cj()}' for a, c, t in it], 1))
assert mcm(12, 18) == 36 and (36 // 12) * (36 // 18) == 6
assert mcm(15, 25) == 75
F.ej('🧱', 'Resuelve el problema:',
     prob_fig('Con baldosas de <b>12&nbsp;cm</b> por <b>18&nbsp;cm</b>, todas colocadas igual, queremos formar el cuadrado más pequeño posible sin cortar ninguna. ¿Cuánto mide su lado? ¿Cuántas baldosas hacen falta?',
              rect("18 cm", "12 cm", 108, 72, color=3)))
F.ej('📦', 'Resuelve el problema:',
     problema('Apilamos cajas rojas de <b>15 cm</b> de alto en una pila y cajas azules de <b>25 cm</b> en otra. ¿A qué altura, como mínimo, tendrán las dos pilas la misma altura?'))
F.resp('6', '75 cm')
assert mcm(2, 9) == 18 and mcm(7, 4) == 28 and mcm(11, 3) == 33
corto(F, '👥', 'El menor número que se puede repartir en grupos iguales de… Mira el modelo:',
      mira(fila(f'… 2 o de 9 → mcm = {ok("18", 40)}')) +
      grid([f'… 7 o de 4 → {cj()}', f'… 11 o de 3 → {cj()}'], 2))
F.resp('28', '33')
assert [x for x in range(41, 55) if x % 6 == 0 and x % 8 == 0] == [48]
assert [x for x in range(21, 50) if x % 9 == 0 and x % 12 == 0] == [36]
F.ej('🔮', 'Resuelve los problemas (calcula el mcm y piensa en sus múltiplos):',
     problema('Tengo <b>más de 40</b> y <b>menos de 55</b> canicas. Si las cuento de 6 en 6 o de 8 en 8, no sobra ninguna. ¿Cuántas canicas tengo?', 'a') +
     problema('Las sillas de un salón se pueden colocar en filas de <b>10</b> o de <b>25</b> sin que sobre ninguna. Hay más de 75 y menos de 140 sillas. ¿Cuántas sillas hay?', 'b'))
assert [x for x in range(76, 140) if x % 10 == 0 and x % 25 == 0] == [100]
F.resp('48', '100')
# extras
assert mcm(3, 7) == 21 and [x for x in range(25, 66) if x % 21 == 0] == [42, 63]
assert mcm(5, 6) == 30 and [x for x in range(50, 111) if x % 30 == 0] == [60, 90]
assert mcm(8, 14) == 56 and [x for x in range(111, 200) if x % 56 == 0] == [112, 168]
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Múltiplos comunes de 3 y 7 entre 25 y 65 → mcm = {ok("21", 40)} → {ok("42", 40)} y {ok("63", 40)}')) +
        fila(f'Múltiplos comunes de 5 y 6 entre 50 y 110 → mcm = {cj(w=50)} → {cj(w=50)} y {cj(w=50)}') +
        fila(f'Múltiplos comunes de 8 y 14 entre 110 y 200 → mcm = {cj(w=50)} → {cj(w=50)} y {cj(w=50)}'))
F.resp('60', '56', '112', '168')
assert mcm(16, 20) == 80
F.extra('🥚', 'Resuelve el problema:',
        problema('Un granjero puede guardar sus huevos en hueveras de <b>16</b> o en cajas de <b>20</b> sin que sobre ninguno. ¿Cuántos huevos tiene, como mínimo?'))
F.resp('80')

# ═════════ ficha 5 · mcm y mcd mezclados ═════════
F = T.ficha(5, 'mcm y mcd mezclados', '🧩', NIV[3], 'problemas de mcm y mcd mezclados, de dos pasos: decidir qué se calcula y usar el resultado')
assert mcd(54, 36) == 18 and 54 // 18 == 3 and 36 // 18 == 2
F.recuerda('Lee la pregunta: ¿<b>coincidir</b> o el <b>menor</b> número? → <b>mcm</b>. ¿<b>Repartir</b> en partes iguales lo más <b>grandes</b> posible? → <b>mcd</b>. Después, usa el resultado para lo que te piden.',
           'Ejemplo: 54 bolis y 36 lápices en estuches iguales, el mayor número posible → mcd = 18 estuches → <span class="rec-ej">3 bolis y 2 lápices en cada uno</span>')
c5 = [(mcm(3, 8), 'min'), (mcd(30, 48), 'cm'), (mcd(28, 35), 'bolsas'), (mcm(12, 20), 'días')]
assert c5 == [(24, 'min'), (6, 'cm'), (7, 'bolsas'), (60, 'días')]
F.resp('24', '60')
F.ej('🎯', 'Rodea <b>mcm</b> o <b>mcd</b> y calcula:',
     cards([card_calc('Un niño tarda 3 min en dar una vuelta a la pista y su padre 8 min. Salen juntos. ¿Cuándo vuelven a pasar juntos por la salida?', 'min'),
            card_calc('Una tela de 30 cm por 48 cm se corta en cuadrados iguales, lo más grandes posible. ¿Cuánto mide el lado de cada cuadrado?', 'cm'),
            card_calc('Con 28 piruletas y 35 chicles se hacen bolsas iguales, el mayor número posible. ¿Cuántas bolsas?', 'bolsas'),
            card_calc('Un barco llega al puerto cada 12 días y otro cada 20. Hoy coinciden. ¿Dentro de cuántos días vuelven a coincidir?', 'días')]))
assert mcm(30, 45) == 90 and mcd(30, 45) == 15
F.ej('🧐', 'Leo ha resuelto así este problema: «Cortamos dos cintas de 30 cm y 45 cm en trozos iguales, lo más largos posible. ¿Cuánto mide cada trozo?»',
     f'<div class="mira" style="background:#fff">Leo: mcm(30, 45) = 90 → cada trozo mide 90 cm.</div>'
     f'<div class="fl">¿Qué ha hecho mal? ¿Cómo sabes, sin calcular, que su resultado no puede ser?</div>' + lineas(2) +
     f'<div class="fl" style="margin-top:8px">Resultado correcto: {cj()} cm</div>')
F.resp('15')
assert mcd(72, 48) == 24 and 2 * (72 + 48) // 24 == 10
assert mcm(6, 14) == 42 and 42 // 6 == 7 and 42 // 14 == 3
F.ej('🌳', 'Resuelve los problemas:',
     problema('Queremos plantar árboles alrededor de un terreno rectangular de <b>72 m</b> por <b>48 m</b>, todos a la misma distancia, la mayor posible, y con un árbol en cada esquina. ¿Cada cuántos metros se planta un árbol? ¿Cuántos árboles hacen falta?', 'a') +
     problema('Dos ciclistas dan vueltas a un circuito. Uno tarda <b>6 minutos</b> en cada vuelta y el otro <b>14 minutos</b>. Salen juntos de la meta. ¿Cuándo vuelven a pasar juntos por la meta? ¿Cuántas vueltas habrá dado cada uno?', 'b'))
F.resp('24 m', '10', '42')
assert mcd(14, 21) == 7 and mcm(16, 40) == 80 and mcd(33, 55) == 11
corto(F, '🧮', 'Escribe mcm o mcd y calcula, como en el modelo:',
      mira(fila(f'Lotes iguales, los más posibles, con 14 y 21 → {ok("mcd", 50)} = {ok("7", 30)} lotes')) +
      grid([f'Coinciden cada 16 y cada 40 días → {cj(w=50)} = {cj(w=46)} días', f'Trozos máximos de 33 y 55 cm → {cj(w=50)} = {cj(w=46)} cm'], 1))
F.resp('80', '11')
# extras
assert mcd(40, 56) == 8 and 40 // 8 == 5 and 56 // 8 == 7
assert mcd(45, 54) == 9 and 45 // 9 == 5 and 54 // 9 == 6
assert mcd(32, 44) == 4 and 32 // 4 == 8 and 44 // 4 == 11
F.extra('🧩', 'Cajas iguales, el mayor número posible y sin que sobre nada. Completa como en el modelo:',
        mira(fila(f'40 yogures y 56 natillas → mcd = {ok("8", 30)} cajas → {ok("5", 30)} yogures y {ok("7", 30)} natillas en cada caja')) +
        fila(f'45 yogures y 54 natillas → mcd = {cj(w=40)} cajas → {cj(w=34)} yogures y {cj(w=34)} natillas en cada caja') +
        fila(f'32 yogures y 44 natillas → mcd = {cj(w=40)} cajas → {cj(w=34)} yogures y {cj(w=34)} natillas en cada caja'))
F.resp('11')
assert mcm(16, 12) == 48
F.extra('🎈', 'Resuelve el problema:',
        problema('Para una fiesta se compran globos en bolsas de <b>16</b> y platos en paquetes de <b>12</b>. Se quiere el mismo número de globos que de platos, el menor posible. ¿Cuántas bolsas de globos y cuántos paquetes de platos hay que comprar?'))

# ═════════ ficha 6 · repaso ═════════
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de problemas de mcm y mcd: decidir cuál se calcula, coincidir, repartir y dos pasos')
F.ej('🎯', 'Verdadero o falso:',
     vf([('Para saber cuándo vuelven a coincidir dos autobuses se calcula el mcm.', True),
         ('Si cortamos dos cuerdas en trozos iguales lo más largos posible, cada trozo mide el mcd de las dos longitudes.', True),
         ('El mcd de dos números puede ser mayor que el número más pequeño.', False),
         ('Para hacer el mayor número posible de lotes iguales se calcula el mcm.', False),
         ('El mcm de dos números nunca es menor que el número mayor.', True)]))
F.ej('🔍', '¿Qué hay que calcular? Rodea <b>mcm</b> o <b>mcd</b>:',
     rodea([('Bandejas iguales, las más llenas posible, con 30 croquetas y 42 empanadillas, sin mezclarlas.', 'mcd'),
            ('Dos cometas se ven cada 6 y cada 8 años. Este año se han visto los dos. ¿Cuándo vuelven a coincidir?', 'mcm'),
            ('El menor número de libros que se puede colocar en estantes de 15 o de 20 sin que sobre.', 'mcm'),
            ('Dividir un jardín de 18 m por 24 m en parcelas cuadradas iguales, lo más grandes posible.', 'mcd')]))
assert mcd(30, 42) == 6 and mcm(6, 8) == 24 and mcm(15, 20) == 60 and mcd(18, 24) == 6
assert mcd(150, 90) == 30 and 150 // 30 * (90 // 30) == 15
F.ej('🧶', 'Resuelve el problema:',
     problema('Un mantel de <b>150 cm</b> por <b>90 cm</b> se decora con cuadrados de tela iguales, lo más grandes posible, que lo cubren entero sin sobrar ni cortar. ¿Cuánto mide el lado de cada cuadrado? ¿Cuántos cuadrados hacen falta?'))
F.resp('30 cm')
assert mcm(20, 30) == 60 and hora(18, 60) == '19:00'
assert mcd(80, 64) == 16 and 80 // 16 == 5 and 64 // 16 == 4
F.ej('🚍', 'Resuelve los problemas:',
     problema('Del pueblo salen dos autobuses a las <b>18:00</b>: uno sale cada <b>20 minutos</b> y otro cada <b>30 minutos</b>. ¿A qué hora vuelven a salir juntos? ¿Cuántos autobuses del primero habrán salido entre medias (sin contar los de las dos horas)?', 'a') +
     problema('Un panadero tiene <b>80 magdalenas</b> y <b>64 cruasanes</b>. Quiere hacer el mayor número posible de cestas iguales, sin que sobre nada. ¿Cuántas cestas hace? ¿Qué lleva cada una?', 'b'))
assert len(range(18 * 60 + 20, 19 * 60, 20)) == 2
F.resp('19:00', '16')
# extras
assert mcm(9, 12) == 36 and mcd(9, 12) == 3
assert mcm(10, 14) == 70 and mcd(10, 14) == 2 and mcm(21, 28) == 84 and mcd(21, 28) == 7
F.extra('🧩', 'Calcula el mcm y el mcd, como en el modelo:',
        mira(fila(f'9 y 12 → mcm = {ok("36", 40)} · mcd = {ok("3", 40)}')) +
        grid([f'10 y 14 → mcm = {cj(w=50)} · mcd = {cj(w=40)}', f'21 y 28 → mcm = {cj(w=50)} · mcd = {cj(w=40)}'], 2))
F.resp('70', '84')
assert mcm(8, 10, 12) == 120
F.extra('🏃', 'Resuelve el problema:',
        problema('Tres amigos corren alrededor de un parque. Tardan <b>8</b>, <b>10</b> y <b>12 minutos</b> en dar una vuelta. Si salen juntos, ¿cuántos minutos pasan hasta que vuelven a coincidir los tres en la salida?'))
F.resp('120')

if __name__ == '__main__':
    main(T)
