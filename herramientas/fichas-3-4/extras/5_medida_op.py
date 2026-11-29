"""Ejercicios nuevos para la última página: 5º Mates · medida, operaciones y estadística."""
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa


def es(x):
    """Número en formato español: punto de millares y coma decimal (sin ceros sobrantes)."""
    x = F(x)
    ent = int(x)
    resto = x - ent
    s = mil(ent)
    if resto:
        d = ''
        r = resto
        for _ in range(8):
            r *= 10
            d += str(int(r))
            r -= int(r)
            if not r:
                break
        assert not r, x
        s += ',' + d
    return s


def fr(a, b):
    """Fracción vertical (a puede ser una casilla)."""
    return ('<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;'
            'line-height:1.1;margin:0 3px;font-weight:700">'
            f'<span style="padding:0 4px 2px">{a}</span><span style="border-top:2px solid #333;align-self:stretch"></span>'
            f'<span style="padding:2px 4px 0">{b}</span></span>')


def tabla(cab, ok, filas):
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>'
    o = ''.join('<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in fila) + '</tr>' for fila in ok)
    r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in fila) + '</tr>' for fila in filas)
    return f'<table class="x56-tab">{h}{o}{r}</table>'


def grid(filas):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{x}</div>' for x in filas) + '</div>'


# ───────────── Estadística ─────────────
def sect_f1(n):
    mod = (5, 2)
    casos = [(4, 3), (10, 7), (20, 9), (25, 4)]
    def pc(p, s):
        assert 100 % p == 0
        return 100 // p, 100 // p * s
    assert pc(*mod) == (20, 40)
    sol = [pc(*x) for x in casos]
    assert sol == [(25, 75), (10, 70), (5, 45), (4, 16)]
    e1 = ejercicio(n, '🥧', 'Un círculo está partido en partes iguales. Completa la tabla. La primera fila es el modelo:',
                   tabla(['Partes iguales', 'Cada parte', 'Partes coloreadas', '% coloreado'],
                         [['5', '20 %', '2', '40 %']],
                         [[str(p), '%', str(s), '%'] for p, s in casos]))
    and_, coche = 40, 35
    bus = 100 - and_ - coche
    assert bus == 25  # la cuarta parte del círculo
    e2 = ejercicio(n + 1, '🚌', 'Resuelve el problema:',
                   problema(f'En un gráfico de sectores sobre cómo vienen al colegio, el <b>{and_} %</b> viene andando, '
                            f'el <b>{coche} %</b> en coche y el resto en autobús. ¿Qué porcentaje viene en autobús? '
                            '¿Ocupa ese sector la mitad, la cuarta parte o la décima parte del círculo?'))
    return e1 + e2


def sect_f3(n):
    mod = (12, 20)
    assert F(*mod) == F(60, 100)
    casos = [(13, 25), (19, 50)]
    sol = [F(a, b) * 100 for a, b in casos]
    assert all(s.denominator == 1 for s in sol) and [int(s) for s in sol] == [52, 38]
    cuerpo = mira(f'<div class="x56-fila">12 de 20 → {fr(12, 20)} = {fr(c(60, 40), 100)} = {c(60, 40)} %</div>')
    cuerpo += grid([f'{a} de {b} → {fr(a, b)} = {fr(c(w=40), 100)} = {c(w=40)} %' for a, b in casos])
    e1 = ejercicio(n, '💯', 'Pasa a centésimas y escribe el porcentaje del sector:', cuerpo)
    tot, si = 50, 23
    no = tot - si
    assert F(no, tot) * 100 == 54
    e2 = ejercicio(n + 1, '🧠', 'Resuelve el problema:',
                   problema(f'En un colegio preguntan a <b>{tot}</b> alumnos si juegan al ajedrez. <b>{si}</b> dicen que sí. '
                            'En el gráfico de sectores, ¿qué porcentaje ocupará el sector de los que <b>no</b> juegan?'))
    return e1 + e2


def tab_f3(n):
    mod = (9, 25)
    assert F(*mod) == F(36, 100)
    casos = [(11, 20), (7, 50), (18, 25)]
    sol = [F(a, b) for a, b in casos]
    assert [es(s) for s in sol] == ['0,55', '0,14', '0,72']
    assert [int(s * 100) for s in sol] == [55, 14, 72] and all((s * 100).denominator == 1 for s in sol)
    e1 = ejercicio(n, '🔁', 'Escribe la frecuencia relativa en decimal y en porcentaje. La primera fila es el modelo:',
                   tabla(['Frecuencia', 'Fracción', 'Decimal', 'Porcentaje'],
                         [['9 de 25', fr(9, 25), '0,36', '36 %']],
                         [[f'{a} de {b}', fr(a, b), '', '%'] for a, b in casos]))
    tot, ver = 40, 14
    assert F(ver, tot) == F(35, 100)
    e2 = ejercicio(n + 1, '☀️', 'Resuelve el problema:',
                   problema(f'Se pregunta a <b>{tot}</b> alumnos por su estación favorita y <b>{ver}</b> eligen el verano. '
                            'Escribe la frecuencia relativa del verano en fracción, en decimal y en porcentaje.'))
    return e1 + e2


def tab_f1(n):
    goles = [0, 1, 2, 3, 4]
    absf = [2, 5, 4, 3, 1]
    acum = [sum(absf[:i + 1]) for i in range(5)]
    assert acum == [2, 7, 11, 14, 15]
    ok = [[str(goles[i]), str(absf[i]), str(acum[i])] for i in range(2)]
    resto = [[str(goles[i]), str(absf[i]), ''] for i in range(2, 5)] + [['Total', '', '—']]
    assert sum(absf) == 15 and acum[2] == 11 and sum(absf[3:]) == 4
    cuerpo = tabla(['Goles', 'Frecuencia absoluta', 'Frecuencia acumulada'], ok, resto)
    cuerpo += (f'<div class="x56-fila">a) ¿Cuántos partidos jugó el equipo? {l()}</div>'
               f'<div class="x56-fila">b) ¿En cuántos partidos marcó 2 goles o menos? {l()}</div>'
               f'<div class="x56-fila">c) ¿En cuántos partidos marcó más de 2 goles? {l()}</div>')
    e1 = ejercicio(n, '⚽', 'Goles que marcó un equipo en cada partido. Completa la tabla (las dos primeras filas son el modelo: 2 + 5 = 7) y responde:',
                   cuerpo)
    return e1


# ───────────── Medida ─────────────
def esc_f6(n):
    # (escala, plano cm o None, realidad o None, unidad)
    mod = (300, 4, 12, 'm')
    assert mod[0] * mod[1] / 100 == mod[2]
    casos = [(500, 7, None, 'm'), (1000, None, 60, 'm'), (50000, 3, None, 'km'), (200000, None, 10, 'km')]
    a = 500 * 7 / 100
    b = 60 * 100 / 1000
    cc = F(50000 * 3, 100000)
    d = 10 * 100000 / 200000
    assert (a, b, cc, d) == (35, 6, F(3, 2), 5)
    filas = []
    for e, p, r, u in casos:
        filas.append([f'1 : {mil(e)}', 'cm' if p is None else f'{p} cm', f'{u}' if r is None else f'{r} {u}'])
    e1 = ejercicio(n, '🗺️', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Escala', 'En el plano', 'En la realidad'], [['1 : 300', '4 cm', '12 m']], filas))
    esc, la, an = 200, 5, 3
    L, A = esc * la / 100, esc * an / 100
    assert (L, A, 2 * (L + A)) == (10, 6, 32)
    e2 = ejercicio(n + 1, '🏠', 'Resuelve el problema:',
                   problema(f'En un plano a escala <b>1 : {esc}</b>, un salón rectangular mide <b>{la} cm</b> de largo y '
                            f'<b>{an} cm</b> de ancho. ¿Cuántos metros mide el perímetro real del salón?'))
    return e1 + e2


def sm_f6(n):
    mod = [('1,2 m', 120), ('95 cm', 95), ('1.300 mm', 130)]
    assert sorted(mod, key=lambda x: x[1])[0][0] == '95 cm'
    lst = [('2,5 l', F(5, 2)), ('205 cl', F(205, 100)), ('2.600 ml', F(2600, 1000)), ('24 dl', F(24, 10))]
    orden = [x[0] for x in sorted(lst, key=lambda x: x[1])]
    assert orden == ['205 cl', '24 dl', '2,5 l', '2.600 ml'] and len({x[1] for x in lst}) == 4
    cuerpo = mira(f'<div class="x56-fila">1,2 m · 95 cm · 1.300 mm → {l("95 cm", 70)} &lt; {l("1,2 m", 70)} &lt; {l("1.300 mm", 90)}</div>')
    cuerpo += ('<div class="x56-fila">' + ' · '.join(x[0] for x in lst) + '</div>'
               f'<div class="x56-fila">{l(w=100)} &lt; {l(w=100)} &lt; {l(w=100)} &lt; {l(w=100)}</div>')
    e1 = ejercicio(n, '🧃', 'Pasa a la misma unidad y ordena de <b>menor a mayor</b>:', cuerpo)
    caja, libros, kg = F(750, 1000), 8, F(4, 10)
    tot = caja + libros * kg
    assert tot == F(395, 100)
    e2 = ejercicio(n + 1, '📦', 'Resuelve el problema:',
                   problema('Una caja vacía pesa <b>750 g</b>. Meto dentro <b>8 libros</b> de <b>0,4 kg</b> cada uno. '
                            '¿Cuántos kilos pesa la caja llena?'))
    return e1 + e2


def sm_f3(n):
    assert F(5) + F(3, 10) + F(2, 100) == F(532, 100)
    casos = [('2 km 3 hm 5 dam', 'km', F(2) + F(3, 10) + F(5, 100)),
             ('8 kg 4 hg 6 g', 'kg', F(8) + F(4, 10) + F(6, 1000)),
             ('3 l 7 cl', 'l', F(3) + F(7, 100)),
             ('4 hm 9 m', 'hm', F(4) + F(9, 100))]
    assert [es(x[2]) for x in casos] == ['2,35', '8,406', '3,07', '4,09']
    cuerpo = mira(f'<div class="x56-fila">5 m 3 dm 2 cm = {c("5,32", 70)} m</div>')
    cuerpo += grid([f'{a} = {c(w=70)} {u}' for a, u, _ in casos])
    e1 = ejercicio(n, '🧩', 'Escribe en forma incompleja, en la unidad que se indica:', cuerpo)
    tot = F(235, 100) + F(18, 10)
    assert tot == F(415, 100)
    e2 = ejercicio(n + 1, '📦', 'Resuelve el problema:',
                   problema('Un paquete pesa <b>2 kg 350 g</b> y otro pesa <b>1,8 kg</b>. ¿Cuánto pesan entre los dos? '
                            'Escribe el resultado en forma incompleja (kg) y en forma compleja (kg y g).'))
    return e1 + e2


def sup_f2(n):
    assert F(9, 10) * 100 == 90
    casos = [('4,08 m²', F(408, 100) * 10000, 'cm²'), ('0,3 dm²', F(3, 10) * 100, 'cm²'),
             ('2.500 dm²', F(2500, 100), 'm²'), ('6 cm²', F(6, 100), 'dm²'),
             ('7,5 km²', F(75, 10) * 100, 'hm²'), ('125 mm²', F(125, 100), 'cm²')]
    assert [es(x[1]) for x in casos] == ['40.800', '30', '25', '0,06', '750', '1,25']
    cuerpo = mira(f'<div class="x56-fila">0,9 dam² = {c("90", 70)} m² &nbsp; (bajo 1 escalón: la coma, dos lugares a la derecha)</div>')
    cuerpo += grid([f'{a} = {c(w=80)} {u}' for a, _, u in casos])
    e1 = ejercicio(n, '🪜', 'Sube o baja la escalera. Pon ceros si hace falta:', cuerpo)
    tot = 20 * 9
    assert tot == 180 and es(F(tot, 100)) == '1,8'
    e2 = ejercicio(n + 1, '🧱', 'Resuelve el problema:',
                   problema('Cada baldosa ocupa <b>9 dm²</b>. ¿Cuántos <b>m²</b> de suelo cubren <b>20 baldosas</b>?'))
    return e1 + e2


def vol_f1(n):
    mod = (3, 2, 4)
    assert mod[0] * mod[1] == 6 and 6 * mod[2] == 24
    casos = [(5, 4, 3), (6, 3, 2), (4, 4, 4), (7, 2, 3)]
    sol = [(a * b, a * b * h) for a, b, h in casos]
    assert sol == [(20, 60), (18, 36), (16, 64), (14, 42)]
    e1 = ejercicio(n, '🧊', 'Cubitos de 1 cm³: calcula por capas. La primera fila es el modelo:',
                   tabla(['Largo', 'Ancho', 'Alto (capas)', 'Cubitos por capa', 'Volumen'],
                         [['3', '2', '4', '3 × 2 = 6', '6 × 4 = 24 cm³']],
                         [[str(a), str(b), str(h), '', 'cm³'] for a, b, h in casos]))
    la, an, al, puestas = 6, 4, 5, 2
    falta = la * an * (al - puestas)
    assert falta == 72
    e2 = ejercicio(n + 1, '📦', 'Resuelve el problema:',
                   problema(f'Quiero llenar una caja con cubitos: caben <b>{la}</b> de largo, <b>{an}</b> de ancho y '
                            f'<b>{al}</b> de alto. Ya he puesto <b>{puestas} capas</b> completas. ¿Cuántos cubitos me faltan?'))
    return e1 + e2


def vol_f2(n):
    assert F(32, 10) * 1000 == 3200
    casos = [('2,5 m³', F(25, 10) * 1000, 'dm³'), ('0,8 dm³', F(8, 10) * 1000, 'cm³'),
             ('4.500 cm³', F(4500, 1000), 'dm³'), ('1,25 m³', F(125, 100) * 1000, 'dm³'),
             ('300 dm³', F(300, 1000), 'm³'), ('0,06 m³', F(6, 100) * 1000, 'dm³')]
    assert [es(x[1]) for x in casos] == ['2.500', '800', '4,5', '1.250', '0,3', '60']
    cuerpo = mira(f'<div class="x56-fila">3,2 dm³ = {c("3.200", 80)} cm³ &nbsp; (la coma, tres lugares a la derecha)</div>')
    cuerpo += grid([f'{a} = {c(w=80)} {u}' for a, _, u in casos])
    e1 = ejercicio(n, '🪜', 'Con decimales. Mueve la coma tres lugares por escalón:', cuerpo)
    # comparar (todo en cm³)
    M3, DM3 = 1000000, 1000
    pares = [('3 m³', 3 * M3, '3.000 dm³', 3000 * DM3), ('5.000 cm³', 5000, '50 dm³', 50 * DM3),
             ('0,4 m³', F(4, 10) * M3, '40 dm³', 40 * DM3), ('8.000.000 cm³', 8000000, '9 m³', 9 * M3)]
    sig = ['=' if a == b else ('&gt;' if a > b else '&lt;') for _, a, _, b in pares]
    assert sig == ['=', '&lt;', '&gt;', '&lt;']
    assert 6 * DM3 > 600
    cuerpo = mira(f'<div class="x56-fila">6 dm³ {c("&gt;", 40)} 600 cm³ &nbsp; (6 dm³ = 6.000 cm³)</div>')
    cuerpo += grid([f'{a} {c(w=40)} {b}' for a, _, b, _ in pares])
    e2 = ejercicio(n + 1, '⚖️', 'Escribe <b>&gt;</b>, <b>&lt;</b> o <b>=</b>:', cuerpo)
    return e1 + e2


def vol_f4(n):
    assert F(2, 10) * 1000 == 200
    casos = [('1,2 m³', F(12, 10) * 1000, 'l'), ('600 cm³', F(600, 1000), 'l'),
             ('3,5 l', F(35, 10) * 1000, 'cm³'), ('4.500 l', F(4500, 1000), 'm³'),
             ('0,25 dm³', F(25, 100) * 1000, 'ml'), ('80 ml', 80, 'cm³')]
    assert [es(x[1]) for x in casos] == ['1.200', '0,6', '3.500', '4,5', '250', '80']
    cuerpo = mira(f'<div class="x56-fila">0,2 m³ = {c("200", 70)} l &nbsp; (1 m³ = 1.000 l)</div>')
    cuerpo += grid([f'{a} = {c(w=80)} {u}' for a, _, u in casos])
    e1 = ejercicio(n, '💧', 'Completa:', cuerpo)
    la, an, al = 6, 3, 4
    assert la * an * al == 72
    e2 = ejercicio(n + 1, '🐠', 'Resuelve el problema:',
                   problema(f'Una pecera mide por dentro <b>{la} dm</b> de largo, <b>{an} dm</b> de ancho y <b>{al} dm</b> de alto. '
                            '¿Cuántos litros de agua caben?'))
    return e1 + e2


# ───────────── Operaciones ─────────────
def pot_f2(n):
    assert 13 ** 2 == 169
    casos = [(8, 2), (3, 4), (14, 2), (20, 3), (2, 6)]
    sol = [a ** e for a, e in casos]
    assert sol == [64, 81, 196, 8000, 64]
    e1 = ejercicio(n, '🧩', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Potencia', 'Base', 'Exponente', 'Multiplicación', 'Resultado'],
                         [[f'13{sup(2)}', '13', '2', '13 × 13', '169']],
                         [[f'{a}{sup(e)}', '', '', '', ''] for a, e in casos]))
    k = 8
    assert k ** 3 == 512
    e2 = ejercicio(n + 1, '🏀', 'Resuelve el problema. Escribe la operación como potencia:',
                   problema(f'En un almacén hay <b>{k}</b> estanterías. Cada estantería tiene <b>{k}</b> cajas y en cada caja '
                            f'hay <b>{k}</b> balones. ¿Cuántos balones hay en total?'))
    return e1 + e2


def div_f2(n):
    def dv(a, b):
        q, r = divmod(a, b)
        assert 1 <= q <= 9 and b * q + r == a and r < b
        return q, r
    assert dv(1476, 246) == (6, 0)
    casos = [(2140, 356), (1950, 275), (3200, 415), (958, 187)]
    sol = [dv(a, b) for a, b in casos]
    assert sol == [(6, 4), (7, 25), (7, 295), (5, 23)]
    e1 = ejercicio(n, '🔎', 'Tantea el cociente, calcula el resto y haz la prueba. La primera fila es el modelo:',
                   tabla(['División', 'Cociente', 'Resto', 'Prueba: divisor × cociente + resto'],
                         [['1476 ÷ 246', '6', '0', '246 × 6 + 0 = 1476']],
                         [[f'{a} ÷ {b}', '', '', ''] for a, b in casos]))
    tor, bol = 1850, 240
    q, r = dv(tor, bol)
    assert (q, r) == (7, 170)
    e2 = ejercicio(n + 1, '🔩', 'Resuelve el problema:',
                   problema(f'Una ferretería tiene <b>{tor}</b> tornillos y los guarda en bolsas de <b>{bol}</b>. '
                            '¿Cuántas bolsas llena? ¿Cuántos tornillos sobran?'))
    return e1 + e2


def jer_f1(n):
    def izq(toks):
        v = toks[0]
        pasos = []
        for i in range(1, len(toks), 2):
            o, x = toks[i], toks[i + 1]
            if o == '+': v = v + x
            elif o == '−': v = v - x
            elif o == '×': v = v * x
            else:
                assert v % x == 0
                v = v // x
            pasos.append(v)
        return pasos
    assert izq([72, '÷', 8, '×', 3]) == [9, 27]
    casos = [[60, '÷', 5, '×', 2], [9, '×', 4, '÷', 6], [100, '÷', 10, '÷', 5],
             [7, '×', 6, '÷', 3], [45, '−', 18, '+', 7], [90, '−', 35, '−', 25]]
    sol = [izq(t) for t in casos]
    assert sol == [[12, 24], [36, 6], [10, 2], [42, 14], [27, 34], [55, 30]]
    def txt(t):
        return ' '.join(str(x) for x in t)
    cuerpo = mira(f'<div class="x56-fila">72 ÷ 8 × 3 = {l("9", 50)} × 3 = {c(27)}</div>')
    cuerpo += grid([f'{txt(t)} = {l(w=50)} {t[3]} {t[4]} = {c()}' for t in casos])
    e1 = ejercicio(n, '➡️', 'Calcula de izquierda a derecha:', cuerpo)
    assert izq([40, '−', 15, '+', 8]) == [25, 33]
    e2 = ejercicio(n + 1, '🃏', 'Resuelve el problema. Escribe las operaciones en una sola línea:',
                   problema('Ana tiene <b>40</b> cromos. Regala <b>15</b> a su hermano y después su prima le da <b>8</b>. '
                            '¿Cuántos cromos tiene ahora Ana?'))
    return e1 + e2


B = '5/matematicas/'
EXTRAS = {
    B + 'estadistica/graficos-de-sectores-con-porcentaje/ficha-1.html': sect_f1,
    B + 'estadistica/graficos-de-sectores-con-porcentaje/ficha-3.html': sect_f3,
    B + 'medida/escalas-y-planos/ficha-6.html': esc_f6,
    B + 'medida/sistema-metrico-con-decimales/ficha-6.html': sm_f6,
    B + 'medida/volumen-y-capacidad/ficha-1.html': vol_f1,
    B + 'medida/volumen-y-capacidad/ficha-2.html': vol_f2,
    B + 'operaciones/potencias-y-raiz-cuadrada/ficha-2.html': pot_f2,
    B + 'estadistica/tablas-y-frecuencia-relativa/ficha-3.html': tab_f3,
    B + 'medida/sistema-metrico-con-decimales/ficha-3.html': sm_f3,
    B + 'medida/superficie-y-sus-unidades/ficha-2.html': sup_f2,
    B + 'medida/volumen-y-capacidad/ficha-4.html': vol_f4,
    B + 'operaciones/division-por-tres-cifras/ficha-2.html': div_f2,
    B + 'operaciones/jerarquia-de-operaciones-y-parentesis/ficha-1.html': jer_f1,
    B + 'estadistica/tablas-y-frecuencia-relativa/ficha-1.html': tab_f1,
}
