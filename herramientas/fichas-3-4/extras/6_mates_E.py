"""Ejercicios nuevos para la última página: 6º Mates · enteros, mcm/mcd, números grandes, razón,
regla de tres, fracciones combinadas, operaciones con enteros y potencias (lote E).

Mismo estilo que extras56.py: todo se calcula aquí y se comprueba con assert.
"""
import sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_DOWN
from fractions import Fraction as F
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, sup, mil, ejercicio, mira, problema  # noqa: E402


# ───────────── ayudantes propios ─────────────
def tabla(cab, ok, filas):
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>'
    o = ''.join('<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in fila) + '</tr>' for fila in ok)
    r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in fila) + '</tr>' for fila in filas)
    return f'<table class="x56-tab">{h}{o}{r}</table>'


def grid(filas):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{x}</div>' for x in filas) + '</div>'


def filas(items):
    return ''.join(f'<div class="x56-fila">{x}</div>' for x in items)


def fr(a, b, ok=False):
    col = 'color:#2e7d4f;' if ok else ''
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;'
            f'line-height:1.1;font-weight:700;margin:0 3px;{col}"><span style="padding:0 4px 2px">{a}</span>'
            f'<span style="border-top:2px solid currentColor;align-self:stretch"></span>'
            f'<span style="padding:2px 4px 0">{b}</span></span>')


def frq(q, ok=False):
    q = F(q)
    return fr(q.numerator, q.denominator, ok)


def ent(x):
    """Entero con signo como en las fichas: −5, +4 (el 0 sin signo)."""
    return '0' if x == 0 else (f'+{x}' if x > 0 else f'−{-x}')


def par(x):
    return f'({ent(x)})'


def pot(b, e):
    return f'{b}{sup(e)}'


def es(x):
    """Decimal en formato español (coma), x es Decimal o str."""
    return str(x).replace('.', ',')


def renglon():
    return '<div class="x56-l" style="display:block;width:100%;height:30px;margin:8px 0"></div>'


def pills(*ops, ok=None):
    out = ''
    for o in ops:
        st = ('border:2px solid #2e7d4f;color:#2e7d4f;' if o == ok else 'border:1.5px solid #6f8a78;color:#1F3D2B;')
        out += (f'<span style="display:inline-block;{st}border-radius:999px;padding:0 10px;margin-left:6px;'
                f'font-size:13px;font-weight:700;line-height:1.6">{o}</span>')
    return out


def r3(cab, f1, f2, ok=None):
    """Tabla de regla de tres pequeña (ok = valor de la x en verde)."""
    td = 'style="padding:1px 12px;text-align:center;font-weight:700;font-size:17px"'
    th = 'style="padding:1px 12px;text-align:center;font-size:14px;font-weight:800;border-bottom:1.5px solid #6f8a78"'
    x = f'<span style="color:#2e7d4f">{ok}</span>' if ok is not None else '<i>x</i>'
    return (f'<table style="border-collapse:collapse;display:inline-table;vertical-align:middle;margin:2px 10px 2px 0">'
            f'<tr><td {th}>{cab[0]}</td><td></td><td {th}>{cab[1]}</td></tr>'
            f'<tr><td {td}>{f1[0]}</td><td {td}>→</td><td {td}>{f1[1]}</td></tr>'
            f'<tr><td {td}>{f2[0]}</td><td {td}>→</td><td {td}>{x}</td></tr></table>')


def caja_r3(cab, f1, f2):
    return (f'<div style="border:1.5px solid #c7d6cc;border-radius:10px;padding:4px 10px">{r3(cab, f1, f2)}'
            f'<div class="x56-fila"><i>x</i> = {c(w=38)} × {c(w=38)} : {c(w=38)} = {c(w=62)}</div></div>')


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mcm(a, b):
    return a * b // gcd(a, b)


def fact(n):
    """Descomposición con potencias, como en las fichas: 2<sup>2</sup>·3."""
    out, p = [], 2
    while n > 1:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append(str(p) if e == 1 else pot(p, e))
        p += 1
    return '·'.join(out)


assert fact(12) == '2' + sup(2) + '·3'


# ───────────── letras para números grandes ─────────────
UN = ['', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce',
      'trece', 'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte',
      'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco', 'veintiséis', 'veintisiete',
      'veintiocho', 'veintinueve']
DE = ['', '', '', 'treinta', 'cuarenta', 'cincuenta', 'sesenta', 'setenta', 'ochenta', 'noventa']
CE = ['', 'ciento', 'doscientos', 'trescientos', 'cuatrocientos', 'quinientos', 'seiscientos', 'setecientos',
      'ochocientos', 'novecientos']


def _tres(n, apoc=False):
    if n == 100:
        return 'cien'
    c_, r = divmod(n, 100)
    p = [CE[c_]] if c_ else []
    if r:
        if r < 30:
            w = UN[r]
        else:
            d, u = divmod(r, 10)
            w = DE[d] + (' y ' + UN[u] if u else '')
        if apoc:
            w = w[:-3] + 'ún' if w.endswith('veintiuno') else (w[:-1] if w.endswith('uno') else w)
        p.append(w)
    return ' '.join(p)


def _seis(n, apoc=False):
    """0 < n < 10**6, en palabras (apoc: «un», «veintiún» delante de millones/billones)."""
    ml, u = divmod(n, 1000)
    p = []
    if ml:
        p.append('mil' if ml == 1 else _tres(ml, True) + ' mil')
    if u:
        p.append(_tres(u, apoc))
    return ' '.join(p)


def letras(n):
    assert 0 < n < 10 ** 18
    bi, rest = divmod(n, 10 ** 12)
    mi, u = divmod(rest, 10 ** 6)
    p = []
    if bi:
        p.append('un billón' if bi == 1 else _seis(bi, True) + ' billones')
    if mi:
        p.append('un millón' if mi == 1 else _seis(mi, True) + ' millones')
    if u:
        p.append(_seis(u))
    return ' '.join(p)


assert letras(12600045000) == 'doce mil seiscientos millones cuarenta y cinco mil'
assert letras(2000300000000) == 'dos billones trescientos millones'
assert letras(21400000000) == 'veintiún mil cuatrocientos millones'
assert letras(1500000000000) == 'un billón quinientos mil millones'


def red(x, paso):
    """Redondeo (entero) al múltiplo de paso: 5 o más sube."""
    return ((x + paso // 2) // paso) * paso


def rdec(x, q):
    return D(x).quantize(D(q), rounding=ROUND_HALF_UP)


def tdec(x, q):
    return D(x).quantize(D(q), rounding=ROUND_DOWN)


# ═════════════════════════ Los números enteros ═════════════════════════
def ent_f5(n):
    def entre(a, b):
        return list(range(a + 1, b))
    assert entre(-3, 2) == [-2, -1, 0, 1]
    casos = [(-6, -1), (-2, 3), (-10, -7), (-1, 4)]
    sol = [entre(a, b) for a, b in casos]
    assert sol == [[-5, -4, -3, -2], [-1, 0, 1, 2], [-9, -8], [0, 1, 2, 3]]
    cuerpo = mira(f'<div class="x56-fila">Entre <b>−3</b> y <b>2</b> → {l("−2, −1, 0, 1", 200)}</div>')
    cuerpo += grid([f'Entre <b>{ent(a) if a < 0 else a}</b> y <b>{ent(b) if b < 0 else b}</b> → {l(w=170)}'
                    for a, b in casos])
    e1 = ejercicio(n, '🔍', 'Escribe <b>todos</b> los números enteros que hay entre los dos números:', cuerpo)
    t = {'Madrid': -3, 'Burgos': -7, 'Sevilla': 5, 'León': -5, 'Málaga': 9}
    orden = sorted(t, key=t.get)
    assert orden == ['Burgos', 'León', 'Madrid', 'Sevilla', 'Málaga'] and len(set(t.values())) == 5
    e2 = ejercicio(n + 1, '🌡️', 'Resuelve el problema:',
                   problema('A medianoche, el termómetro marcaba: Madrid <b>−3 °C</b>, Burgos <b>−7 °C</b>, '
                            'Sevilla <b>5 °C</b>, León <b>−5 °C</b> y Málaga <b>9 °C</b>. Ordena las ciudades de la '
                            'más fría a la más cálida. ¿Qué ciudad tuvo la temperatura más baja?'))
    return e1 + e2


def ent_f6(n):
    casos = [9, -21, -6, 35]
    for x in casos:
        assert -x != x and abs(x) > 0
    e1 = ejercicio(n, '🧮', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Número', 'Opuesto', 'Valor absoluto'],
                         [['−14', '14', '14']],
                         [[ent(x) if x < 0 else str(x), '', ''] for x in casos]))
    garaje, casa = -3, 4
    assert casa - garaje == 7
    e2 = ejercicio(n + 1, '🛗', 'Resuelve el problema:',
                   problema('En un edificio, el garaje está en la planta <b>−3</b>, la planta baja es la <b>0</b> '
                            'y Laura vive en la planta <b>4</b>. Escribe las plantas en orden desde el garaje hasta la '
                            'casa de Laura. ¿Cuántas plantas sube el ascensor desde el garaje hasta su casa?'))
    return e1 + e2


# ═════════════════════════ mcm y mcd ═════════════════════════
def mcd_f2(n):
    def comunes(a, b):
        return [d for d in divisores(a) if b % d == 0]
    assert comunes(10, 15) == [1, 5]
    casos = [(14, 21), (18, 27), (24, 36), (15, 28)]
    sol = [comunes(a, b) for a, b in casos]
    assert sol == [[1, 7], [1, 3, 9], [1, 2, 3, 4, 6, 12], [1]]
    assert [max(s) for s in sol] == [gcd(a, b) for a, b in casos] == [7, 9, 12, 1]
    e1 = ejercicio(n, '🔍', 'Escribe los divisores comunes y el mcd. La primera fila es el modelo:',
                   tabla(['Números', 'Divisores comunes', 'mcd'],
                         [['10 y 15', '1, 5', '5']],
                         [[f'{a} y {b}', '<span style="display:inline-block;width:190px"></span>', ''] for a, b in casos]))
    a, b = 36, 48
    g = gcd(a, b)
    assert g == 12 and a // g + b // g == 7
    e2 = ejercicio(n + 1, '🎀', 'Resuelve el problema:',
                   problema(f'Lucía tiene una cinta de <b>{a} cm</b> y otra de <b>{b} cm</b>. Quiere cortarlas en trozos '
                            'iguales, lo más largos posible, sin que sobre nada. ¿Cuánto medirá cada trozo? '
                            '¿Cuántos trozos saldrán en total?'))
    return e1 + e2


def mcm_f3(n):
    assert mcm(10, 4) == 20
    casos = [(18, 30, f'2·3{sup(2)}·5', 90), (24, 20, f'2{sup(3)}·3·5', 120), (14, 21, '2·3·7', 42),
             (27, 12, f'2{sup(2)}·3{sup(3)}', 108)]
    for a, b, _, m in casos:
        assert mcm(a, b) == m
    assert fact(18) == f'2·3{sup(2)}' and fact(24) == f'2{sup(3)}·3' and fact(27) == f'3{sup(3)}'
    cuerpo = mira(f'<div class="x56-fila">10 = 2·5 &nbsp;y&nbsp; 4 = 2{sup(2)} → mcm = {c(f"2{sup(2)}·5", 90)} = {c(20, 60)}</div>')
    cuerpo += filas([f'{a} = {fact(a)} &nbsp;y&nbsp; {b} = {fact(b)} → mcm = {c(w=130)} = {c(w=70)}' for a, b, _, _ in casos])
    e1 = ejercicio(n, '🌳', 'Escribe el mcm con potencias y calcúlalo:', cuerpo)
    assert mcm(6, 8) == 24
    e2 = ejercicio(n + 1, '🏊', 'Resuelve el problema:',
                   problema('Marta va a la piscina cada <b>6 días</b> y su hermano Pablo, cada <b>8 días</b>. '
                            'Hoy han coincidido en la piscina. ¿Dentro de cuántos días volverán a coincidir?'))
    return e1 + e2


def mcd_f4(n):
    assert gcd(20, 30) == 10
    casos = [(36, 60, 12), (54, 90, 18), (63, 98, 7), (21, 50, 1)]
    for a, b, g in casos:
        assert gcd(a, b) == g
    cuerpo = mira(f'<div class="x56-fila">20 = 2{sup(2)}·5 &nbsp;y&nbsp; 30 = 2·3·5 → mcd = {c("2·5", 80)} = {c(10, 60)}</div>')
    cuerpo += filas([f'{a} = {fact(a)} &nbsp;y&nbsp; {b} = {fact(b)} → mcd = {c(w=110)} = {c(w=70)}' for a, b, _ in casos])
    e1 = ejercicio(n, '🔎', 'Escribe el mcd con potencias y calcúlalo:', cuerpo)
    r, a_ = 42, 56
    g = gcd(r, a_)
    assert g == 14 and r // g + a_ // g == 7
    e2 = ejercicio(n + 1, '🎈', 'Resuelve el problema:',
                   problema(f'Para una fiesta hay <b>{r} globos rojos</b> y <b>{a_} azules</b>. Se hacen ramos iguales, '
                            'de un solo color, con el mayor número posible de globos y sin que sobre ninguno. '
                            '¿Cuántos globos lleva cada ramo? ¿Cuántos ramos salen?'))
    return e1 + e2


def mcm_f6(n):
    assert (mcm(6, 10), gcd(6, 10)) == (30, 2)
    casos = [(12, 30), (14, 35), (9, 24)]
    sol = [(mcm(a, b), gcd(a, b)) for a, b in casos]
    assert sol == [(60, 6), (70, 7), (72, 3)]
    e1 = ejercicio(n, '🧮', 'Calcula el mcm y el mcd. La primera fila es el modelo:',
                   tabla(['Números', 'Descomposición', 'mcm', 'mcd'],
                         [['6 y 10', '6 = 2·3 y 10 = 2·5', '30', '2']],
                         [[f'{a} y {b}', '<span style="display:inline-block;width:200px"></span>', '', '']
                          for a, b in casos]))
    m = mcm(8, 12)
    assert m == 24
    e2 = ejercicio(n + 1, '🔔', 'Resuelve el problema:',
                   problema('Una campana suena cada <b>8 minutos</b> y otra, cada <b>12 minutos</b>. '
                            'Si a las <b>10:00</b> suenan a la vez, ¿a qué hora vuelven a sonar juntas?'))
    return e1 + e2


# ═════════════════════════ Números grandes y aproximación ═════════════════════════
def gr_f2(n):
    mod = 7030000000
    assert letras(mod) == 'siete mil treinta millones'
    casos = [902000050000, 1300000000000]
    sol = [letras(x) for x in casos]
    assert sol == ['novecientos dos mil millones cincuenta mil', 'un billón trescientos mil millones']
    cuerpo = mira(f'<div class="x56-fila">{mil(mod)} → {l(letras(mod), 300)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila"><b>{mil(x)}</b></div>{renglon()}' for x in casos)
    e1 = ejercicio(n, '📖', 'Escribe con palabras:', cuerpo)
    tot, edu = 12500000000, 3000000000
    resto = tot - edu
    assert resto == 9500000000 and letras(resto) == 'nueve mil quinientos millones'
    e2 = ejercicio(n + 1, '🏛️', 'Resuelve el problema:',
                   problema('Un país tiene un presupuesto de <b>doce mil quinientos millones</b> de euros y dedica '
                            '<b>tres mil millones</b> a educación. Escribe las dos cantidades en cifras. ¿Cuánto dinero '
                            'queda para lo demás? Escríbelo en cifras y con palabras.'))
    return e1 + e2


def gr_f3(n):
    assert 6 * 10 ** 6 == 6000000
    casos = [(8000000000, 8, 9), (30000000, 3, 7), (500000000000, 5, 11), (2000000000000, 2, 12),
             (70000000000, 7, 10), (900000, 9, 5)]
    for num, a, e in casos:
        assert a * 10 ** e == num
    cuerpo = mira(f'<div class="x56-fila">6.000.000 = 6 × 10{sup(c(6, 30))}</div>')
    cuerpo += grid([f'{mil(num)} = {a} × 10{sup(c(w=30))}' for num, a, e in casos])
    e1 = ejercicio(n, '🔟', 'Completa el exponente:', cuerpo)
    lst = [(4, 9), (9, 8), (3, 10), (5, 7)]
    vals = sorted(a * 10 ** e for a, e in lst)
    assert vals == [50000000, 900000000, 4000000000, 30000000000]
    mod = sorted([2 * 10 ** 6, 8 * 10 ** 5, 1 * 10 ** 7])
    assert mod == [800000, 2000000, 10000000]
    cuerpo = mira(f'<div class="x56-fila">2 × 10{sup(6)} · 8 × 10{sup(5)} · 1 × 10{sup(7)} → '
                  f'{l("800.000", 80)} &lt; {l("2.000.000", 95)} &lt; {l("10.000.000", 105)}</div>')
    cuerpo += ('<div class="x56-fila">' + ' · '.join(f'{a} × 10{sup(e)}' for a, e in lst) + '</div>'
               f'<div class="x56-fila">{l(w=280)} &lt; {l(w=280)} &lt;</div>'
               f'<div class="x56-fila">{l(w=280)} &lt; {l(w=280)}</div>')
    e2 = ejercicio(n + 1, '🎯', 'Calcula cada número y ordénalos de <b>menor a mayor</b>:', cuerpo)
    return e1 + e2


def gr_f4(n):
    CM, CMi = 10 ** 5, 10 ** 8
    mod = 6284719000
    assert (red(mod, CM), red(mod, CMi)) == (6284700000, 6300000000)
    casos = [2519450000, 17963280000, 405071960000]
    sol = [(red(x, CM), red(x, CMi)) for x in casos]
    assert sol == [(2519500000, 2500000000), (17963300000, 18000000000), (405072000000, 405100000000)]
    e1 = ejercicio(n, '🔢', 'Redondea cada número. La primera fila es el modelo:',
                   tabla(['Número', 'a las centenas de millar', 'a las centenas de millón'],
                         [[mil(mod), mil(sol_ := red(mod, CM)), mil(red(mod, CMi))]],
                         [[mil(x), '', ''] for x in casos]))
    assert sol_ == 6284700000
    v = {'A': 1408762, 'B': 1480267, 'C': 1408726}
    orden = sorted(v, key=v.get, reverse=True)
    assert orden == ['B', 'A', 'C'] and red(v['B'], 1000) == 1480000
    e2 = ejercicio(n + 1, '🎵', 'Resuelve el problema:',
                   problema('En un concurso de canciones, la canción A obtuvo <b>1.408.762</b> votos, la B '
                            '<b>1.480.267</b> y la C <b>1.408.726</b>. Ordénalas de más a menos votos. '
                            'Redondea a los millares los votos de la ganadora.'))
    return e1 + e2


def gr_f5(n):
    mod = '4,672'
    assert (rdec('4.672', '0.1'), tdec('4.672', '0.1')) == (D('4.7'), D('4.6'))
    casos = ['9.348', '0.861', '15.05', '6.96']
    sol = [(rdec(x, '0.1'), tdec(x, '0.1')) for x in casos]
    assert sol == [(D('9.3'), D('9.3')), (D('0.9'), D('0.8')), (D('15.1'), D('15.0')), (D('7.0'), D('6.9'))]
    assert mod == es('4.672')
    e1 = ejercicio(n, '✂️', 'Redondea y trunca a las <b>décimas</b>. Escribe siempre un decimal, aunque sea un 0. '
                   'La primera fila es el modelo:',
                   tabla(['Número', 'Redondeo', 'Truncamiento'],
                         [[mod, '4,7', '4,6']],
                         [[es(x), '', ''] for x in casos]))
    q = (D(20) / D(3))
    cada = rdec(q, '0.01')
    assert cada == D('6.67') and cada * 3 == D('20.01')
    e2 = ejercicio(n + 1, '🍕', 'Resuelve el problema:',
                   problema('Tres amigos pagan a partes iguales una pizza de <b>20 €</b>. La calculadora da '
                            '<b>6,6666…</b> € para cada uno. Redondea a los céntimos. Si cada uno paga esa cantidad, '
                            '¿cuánto pagan entre los tres? ¿Sobra o falta dinero? ¿Cuánto?'))
    return e1 + e2


def gr_f6(n):
    def una(x):
        """Redondea dejando una sola cifra distinta de 0 (enteros)."""
        k = 10 ** (len(str(x)) - 1)
        return red(x, k)
    assert (una(289), una(31), 300 * 30) == (300, 30, 9000)
    casos = [(612, '×', 49), (8120, ':', 42), (1960, '×', 21), (5830, ':', 29)]
    sol = []
    for a, op, b in casos:
        ra, rb = una(a), una(b)
        r = ra * rb if op == '×' else ra // rb
        if op == ':':
            assert ra % rb == 0
        sol.append((ra, rb, r))
    assert sol == [(600, 50, 30000), (8000, 40, 200), (2000, 20, 40000), (6000, 30, 200)]
    cuerpo = mira(f'<div class="x56-fila">289 × 31 ≈ {c(300, 60)} × {c(30, 46)} = {c("9.000", 80)}</div>')
    cuerpo += filas([f'{mil(a)} {op} {b} ≈ {c(w=70)} {op} {c(w=50)} = {c(w=100)}' for a, op, b in casos])
    e1 = ejercicio(n, '🧠', 'Estima redondeando cada número hasta dejar una sola cifra distinta de 0:', cuerpo)
    est = una(48) * una(312)
    assert est == 15000 and 48 * 312 == 14976 > 10000
    e2 = ejercicio(n + 1, '💻', 'Resuelve el problema:',
                   problema('Un colegio quiere comprar <b>48 tabletas</b> a <b>312 €</b> cada una. Estima cuánto '
                            'costarán redondeando los dos números. ¿Le bastarán <b>10.000 €</b>?'))
    return e1 + e2


# ═════════════════════════ Razón y proporción ═════════════════════════
def prop(a, b, c_, d):
    return a * d == b * c_


def raz_f2(n):
    mod = ((2, 3), [(4, 5), (6, 9), (3, 2)])
    assert [prop(*mod[0], *o) for o in mod[1]] == [False, True, False]
    casos = [((3, 4), [(6, 10), (15, 20), (9, 16)]),
             ((5, 6), [(10, 14), (6, 5), (20, 24)]),
             ((7, 2), [(21, 6), (14, 6), (2, 7)]),
             ((8, 5), [(16, 12), (5, 8), (24, 15)])]
    for (a, b), ops in casos:
        assert sum(prop(a, b, x, y) for x, y in ops) == 1
    rodea = (lambda x: f'<span style="display:inline-block;border:2px solid #2e7d4f;border-radius:50%;'
                       f'padding:0 4px">{x}</span>')
    cuerpo = mira(f'<div class="x56-fila">{fr(2, 3)} → {fr(4, 5)} &nbsp; {rodea(fr(6, 9, True))} &nbsp; {fr(3, 2)}'
                  f' &nbsp;(2 · 9 = 18 y 3 · 6 = 18)</div>')
    cuerpo += grid([f'{fr(a, b)} → ' + ' &nbsp; '.join(fr(x, y) for x, y in ops) for (a, b), ops in casos])
    e1 = ejercicio(n, '🔗', 'Multiplica en cruz y rodea la razón que forma proporción con la primera:', cuerpo)
    assert not prop(4, 3, 10, 7) and 4 * 7 == 28 and 3 * 10 == 30
    e2 = ejercicio(n + 1, '🍹', 'Resuelve el problema:',
                   problema('La receta de un refresco dice: <b>4 vasos de agua por cada 3 de zumo</b>. Luis pone '
                            '<b>10 vasos de agua</b> y <b>7 de zumo</b>. ¿Ha respetado la proporción de la receta? '
                            'Compruébalo multiplicando en cruz.'))
    return e1 + e2


def raz_f3(n):
    def falta(a, b, c_, d):
        """Uno de los cuatro es None: devuelve el valor que hace la proporción."""
        if a is None:
            v = F(b * c_, d)
        elif b is None:
            v = F(a * d, c_)
        elif c_ is None:
            v = F(a * d, b)
        else:
            v = F(b * c_, a)
        assert v.denominator == 1
        return int(v)
    assert falta(3, 5, None, 20) == 12
    casos = [(2, 7, None, 21), (4, None, 12, 27), (None, 8, 15, 24), (9, 6, 12, None)]
    sol = [falta(*x) for x in casos]
    assert sol == [6, 9, 5, 8]
    xi = '<i>x</i>'
    cuerpo = mira(f'<div class="x56-fila">{fr(3, 5)} = {fr(xi, 20)} → 5 · {xi} = 3 · 20 = 60 → {xi} = {c(12, 46)}</div>')
    cuerpo += grid([f'{fr(xi if a is None else a, xi if b is None else b)} = '
                    f'{fr(xi if c_ is None else c_, xi if d is None else d)} → {xi} = {c(w=60)}'
                    for a, b, c_, d in casos])
    e1 = ejercicio(n, '🧩', 'Usa la propiedad fundamental para calcular el término que falta:', cuerpo)
    assert falta(2, 5, 14, None) == 35
    e2 = ejercicio(n + 1, '🗺️', 'Resuelve el problema:',
                   problema('En un mapa, <b>2 cm</b> son <b>5 km</b> en la realidad. Dos pueblos están a <b>14 cm</b> '
                            'en el mapa. Escribe la proporción y calcula a cuántos kilómetros están en realidad.'))
    return e1 + e2


def raz_f6(n):
    def simp(a, b):
        g = gcd(a, b)
        return a // g, b // g
    assert simp(12, 16) == (3, 4)
    casos = [('20 manzanas y 15 peras', 'manzanas : peras', 20, 15),
             ('21 lápices rojos y 35 azules', 'rojos : azules', 21, 35),
             ('30 aciertos y 10 fallos', 'aciertos : fallos', 30, 10)]
    sol = [simp(a, b) for _, _, a, b in casos]
    assert sol == [(4, 3), (3, 5), (3, 1)]
    cuerpo = mira(f'<div class="x56-fila">12 chicas y 16 chicos → chicas : chicos = {c("12 : 16", 80)} = {c("3 : 4", 70)}</div>')
    cuerpo += filas([f'{t} → {r} = {c(w=80)} = {c(w=70)}' for t, r, _, _ in casos])
    e1 = ejercicio(n, '⚖️', 'Escribe la razón y simplifícala:', cuerpo)
    x = F(2 * 12, 3)
    assert x == 8
    e2 = ejercicio(n + 1, '🎨', 'Plantea una proporción y resuelve:',
                   problema('Para pintar <b>3 paredes</b> iguales se gastan <b>2 botes</b> de pintura. '
                            '¿Cuántos botes hacen falta para pintar <b>12 paredes</b> como esas?'))
    return e1 + e2


# ═════════════════════════ La regla de tres ═════════════════════════
def r3_f1(n):
    assert 6 * 10 / 4 == 15
    casos = [(('entradas', '€'), (3, 21), 8), (('minutos', 'páginas'), (5, 40), 9)]
    for _, (a, b), c_ in casos:
        assert b * c_ % a == 0
    assert [b * c_ // a for _, (a, b), c_ in casos] == [56, 72]
    m = (f'<div class="x56-fila">{r3(("litros", "€"), (4, 6), (10, ""), ok=15)}'
         f' <i>x</i> = 6 × 10 : 4 = 60 : 4 = <b style="color:#2e7d4f">15 €</b></div>')
    cuerpo = mira(m) + ('<div class="x56-grid">' +
                        ''.join(f'<div>{caja_r3(cab, f1, (c_, ""))}</div>' for cab, f1, c_ in casos) + '</div>')
    e1 = ejercicio(n, '🧮', 'Ya están colocados. Multiplica en cruz y resuelve:', cuerpo)
    return e1


def r3_f2(n):
    assert D('3.50') * 8 / 5 == D('5.6')
    m = (f'<div class="x56-fila">«Cinco bolígrafos cuestan 3,50 €. ¿Cuánto cuestan ocho?»</div>'
         f'<div class="x56-fila">{r3(("bolígrafos", "€"), (5, "3,50"), (8, ""), ok="5,60")}'
         f' <i>x</i> = 3,50 × 8 : 5 = 28 : 5 = <b style="color:#2e7d4f">5,60 €</b></div>')
    assert 4 * 15 % 6 == 0 and 4 * 15 // 6 == 10
    assert 75 * 7 % 3 == 0 and 75 * 7 // 3 == 175
    e1 = ejercicio(n, '🔢', 'Resuelve con una regla de tres directa:',
                   mira(m) +
                   problema('Con un grifo se llenan <b>4 cubos</b> en <b>6 minutos</b>. ¿Cuántos cubos se '
                            'llenan en <b>15 minutos</b>?'))
    return e1


def r3_f3(n):
    k = 2 * 30
    am = [2, 3, 4, None, 10]
    eu = [30, None, None, 10, None]
    sol_am = [k // e if a is None else a for a, e in zip(am, eu)]
    sol_eu = [k // a if e is None else e for a, e in zip(sol_am, eu)]
    assert sol_am == [2, 3, 4, 6, 10] and sol_eu == [30, 20, 15, 10, 6]
    assert all(a * e == k for a, e in zip(sol_am, sol_eu))
    mod = tabla(['Grupos', '2', '4', '8'], [['Alumnos en cada grupo', '12', '6', '3']], [])
    cuerpo = mira(f'<div class="x56-fila">{mod}</div><div class="x56-fila">2 × 12 = 4 × 6 = 8 × 3 = '
                  f'{c(24, 46)} → es inversa</div>')
    cuerpo += ('<table class="x56-tab"><tr><th>Amigos</th>' +
               ''.join(f'<td>{"" if a is None else a}</td>' for a in am) + '</tr><tr><th>€ cada uno</th>' +
               ''.join(f'<td>{"" if e is None else e}</td>' for e in eu) + '</tr></table>'
               f'<div class="x56-fila">Número fijo: {c(w=60)}</div>')
    e1 = ejercicio(n, '🎁', 'Varios amigos pagan un regalo a partes iguales. Completa la tabla inversa:', cuerpo)
    kk = 4 * 6
    assert kk // 8 == 3 and kk // 3 == 8
    e2 = ejercicio(n + 1, '🚚', 'Resuelve el problema:',
                   problema('<b>4 camiones</b> iguales tardan <b>6 días</b> en llevar toda la arena de una obra. '
                            '¿Cuántos días tardarían <b>8 camiones</b>? ¿Y <b>3 camiones</b>?'))
    return e1 + e2


def r3_f6(n):
    items = [('Los grifos abiertos y lo que tarda en llenarse una piscina.', 'INVERSA'),
             ('Los kilómetros que recorre un coche y la gasolina que gasta.', 'DIRECTA'),
             ('Los amigos que se reparten una pizza y los trozos que le tocan a cada uno.', 'INVERSA'),
             ('Las entradas que compro y lo que pago.', 'DIRECTA')]
    assert len(items) == 4
    fila = ('<div class="x56-fila" style="display:flex;justify-content:space-between;align-items:center">'
            '<span>{}</span><span style="white-space:nowrap">{}</span></div>')
    cuerpo = mira(fila.format('Las horas que trabajo y lo que gano.', pills('DIRECTA', 'INVERSA', ok='DIRECTA')))
    cuerpo += ''.join(fila.format(t, pills('DIRECTA', 'INVERSA')) for t, _ in items)
    e1 = ejercicio(n, '🔁', '¿Es una relación <b>directa</b> o <b>inversa</b>? Rodea:', cuerpo)
    assert 6 * 10 % 4 == 0 and 6 * 10 // 4 == 15
    e2 = ejercicio(n + 1, '🖌️', 'Resuelve eligiendo la regla de tres adecuada:',
                   problema('<b>6 pintores</b> tardan <b>10 días</b> en pintar un colegio. Si trabajan todos igual, '
                            '¿cuántos días tardarían <b>4 pintores</b>?'))
    return e1 + e2


# ═════════════════════════ Operaciones combinadas con fracciones ═════════════════════════
def comb_f4(n):
    m = F(3, 4) - F(1, 2) * F(1, 3)
    assert m == F(7, 12)
    casos = [((F(2, 3), '+', F(1, 6), '×', F(3, 2)), F(2, 3) + F(1, 6) * F(3, 2)),
             ((F(4, 5), '−', F(3, 10), '÷', F(3, 2)), F(4, 5) - F(3, 10) / F(3, 2)),
             ((F(1, 3), '×', F(3, 4), '+', F(5, 8)), F(1, 3) * F(3, 4) + F(5, 8)),
             ((F(5, 6), '÷', F(5, 3), '−', F(1, 4)), F(5, 6) / F(5, 3) - F(1, 4))]
    assert [r for _, r in casos] == [F(11, 12), F(3, 5), F(7, 8), F(1, 4)]
    def expr(t):
        return f'{frq(t[0])} {t[1]} {frq(t[2])} {t[3]} {frq(t[4])}'
    cuerpo = mira(f'<div class="x56-fila">{fr(3, 4)} − {fr(1, 2)} × {fr(1, 3)} = {fr(3, 4)} − {fr(1, 6)} = '
                  f'{fr(9, 12)} − {fr(2, 12)} = {fr(7, 12, True)}</div>')
    cuerpo += '<div class="x56-grid">' + ''.join(
        f'<div style="border:1.5px solid #c7d6cc;border-radius:10px;padding:4px 10px;margin:3px 0">'
        f'<div class="x56-fila"><b>{"abcd"[i]})</b> {expr(t)} =</div>'
        f'<div style="height:44px"></div><div class="x56-fila">Resultado: {c(w=70)}</div></div>'
        for i, (t, _) in enumerate(casos)) + '</div>'
    e1 = ejercicio(n, '✏️', 'Calcula respetando el orden. Simplifica el resultado:', cuerpo)
    return e1


# ═════════════════════════ Operaciones con enteros ═════════════════════════
def oent_f2(n):
    assert -18 + 7 == -11
    casos = [(25, -9), (-31, -14), (-8, 26), (-40, 13), (6, -24), (-15, -15)]
    sol = [a + b for a, b in casos]
    assert sol == [16, -45, 18, -27, -18, -30]
    cuerpo = mira(f'<div class="x56-fila">(−18) + (+7) = {c("−11", 60)} &nbsp;(distinto signo: 18 − 7 = 11, '
                  'gana el signo del 18)</div>')
    cuerpo += grid([f'{par(a)} + {par(b)} = {c(w=60)}' for a, b in casos])
    e1 = ejercicio(n, '➕', 'Calcula:', cuerpo)
    assert -12 + 5 == -7
    e2 = ejercicio(n + 1, '🤿', 'Resuelve el problema:',
                   problema('Un buceador está a <b>12 m</b> bajo el nivel del mar y sube <b>5 m</b>. Escribe la suma '
                            'con números enteros. ¿A qué profundidad está ahora?'))
    return e1 + e2


def oent_f6(n):
    assert 5 + 3 - 9 == -1
    casos = [((-7, '+', -4, '−', -15), '−7 − 4 + 15', 4),
             ((12, '−', 20, '+', -3), '12 − 20 − 3', -11),
             ((-6, '−', -6, '+', 9), '−6 + 6 + 9', 9)]
    for (a, o1, b, o2, c_), _, r in casos:
        v = a + (b if o1 == '+' else -b)
        v = v + (c_ if o2 == '+' else -c_)
        assert v == r
    cuerpo = mira(f'<div class="x56-fila">(+5) − (−3) + (−9) = {c("5 + 3 − 9", 120)} = {c("−1", 50)}</div>')
    cuerpo += filas([f'{par(a)} {o1} {par(b)} {o2} {par(c_)} = {c(w=200)} = {c(w=60)}'
                     for (a, o1, b, o2, c_), _, _ in casos])
    e1 = ejercicio(n, '🧮', 'Quita los paréntesis y calcula:', cuerpo)
    assert -212 - (-287) == 75
    e2 = ejercicio(n + 1, '🏺', 'Resuelve el problema:',
                   problema('El sabio griego Arquímedes nació en el año <b>287 a. C.</b> y murió en el año '
                            '<b>212 a. C.</b> Escribe los dos años con números enteros. ¿Cuántos años vivió?'))
    return e1 + e2


# ═════════════════════════ Potencias y raíces ═════════════════════════
def pot_f1(n):
    assert F(3, 4) ** 2 == F(9, 16) and D('0.7') ** 2 == D('0.49')
    casos_f = [(5, 6, 2), (3, 2, 3)]
    casos_d = [('1.1', 2), ('0.5', 3)]
    assert [F(a, b) ** e for a, b, e in casos_f] == [F(25, 36), F(27, 8)]
    assert [D(x) ** e for x, e in casos_d] == [D('1.21'), D('0.125')]
    def pf(a, b, e):
        return f'({fr(a, b)}){sup(e)}'
    def prod(s, e):
        return ' × '.join([s] * e)
    ok = [[pf(3, 4, 2), prod(fr(3, 4), 2), fr(9, 16)], [f'0,7{sup(2)}', '0,7 × 0,7', '0,49']]
    rest = ([[pf(a, b, e), '<span style="display:inline-block;width:170px"></span>', ''] for a, b, e in casos_f] +
            [[f'{es(x)}{sup(e)}', '', ''] for x, e in casos_d])
    e1 = ejercicio(n, '🔢', 'Escribe la potencia como producto y calcúlala. Las dos primeras filas son el modelo:',
                   tabla(['Potencia', 'Producto', 'Resultado'], ok, rest))
    assert D('0.8') ** 2 == D('0.64')
    e2 = ejercicio(n + 1, '🟩', 'Resuelve el problema:',
                   problema('Una baldosa cuadrada mide <b>0,8 m</b> de lado. Escribe su área como una potencia y '
                            'calcúlala. (Área del cuadrado = lado × lado)'))
    return e1 + e2


def pot_f2(n):
    def ev(b, pasos):
        e = pasos[0]
        for op, k in zip(pasos[1::2], pasos[2::2]):
            e = e + k if op == '×' else e - k
        return e
    assert ev(5, [4, '×', 3, ':', 2]) == 5
    casos = [(2, [5, '×', 4, ':', 6]), (7, [8, ':', 5, '×', 2]), (3, [6, '×', 1, ':', 4]), (10, [7, ':', 3, ':', 2])]
    sol = [ev(b, p) for b, p in casos]
    assert sol == [3, 5, 3, 2]

    def ex(b, p):
        s = pot(b, p[0]) if p[0] != 1 else str(b)
        for op, k in zip(p[1::2], p[2::2]):
            s += f' {op} ' + (pot(b, k) if k != 1 else str(b))
        return s
    cuerpo = mira(f'<div class="x56-fila">{ex(5, [4, "×", 3, ":", 2])} = {pot(5, 7)} : {pot(5, 2)} = '
                  f'{c(pot(5, 5), 60)}</div>')
    cuerpo += grid([f'{ex(b, p)} = {c(w=70)}' for b, p in casos])
    e1 = ejercicio(n, '🧩', 'Escribe como una sola potencia. Opera de izquierda a derecha:', cuerpo)
    assert 10 ** 3 * 10 ** 2 == 10 ** 5 == 100000
    e2 = ejercicio(n + 1, '📦', 'Resuelve el problema:',
                   problema(f'En un almacén hay {pot(10, 3)} cajas y en cada caja hay {pot(10, 2)} bolígrafos. '
                            '¿Cuántos bolígrafos hay en total? Escríbelo como una sola potencia y como número.'))
    return e1 + e2


B = '6/matematicas/'
EXTRAS = {
    B + 'numeros/los-numeros-enteros/ficha-5.html': ent_f5,
    B + 'numeros/los-numeros-enteros/ficha-6.html': ent_f6,
    B + 'numeros/mcm-y-mcd/ficha-2.html': mcd_f2,
    B + 'numeros/mcm-y-mcd/ficha-3.html': mcm_f3,
    B + 'numeros/mcm-y-mcd/ficha-4.html': mcd_f4,
    B + 'numeros/mcm-y-mcd/ficha-6.html': mcm_f6,
    B + 'numeros/numeros-grandes-y-aproximacion/ficha-2.html': gr_f2,
    B + 'numeros/numeros-grandes-y-aproximacion/ficha-3.html': gr_f3,
    B + 'numeros/numeros-grandes-y-aproximacion/ficha-4.html': gr_f4,
    B + 'numeros/numeros-grandes-y-aproximacion/ficha-5.html': gr_f5,
    B + 'numeros/numeros-grandes-y-aproximacion/ficha-6.html': gr_f6,
    B + 'numeros/razon-y-proporcion/ficha-2.html': raz_f2,
    B + 'numeros/razon-y-proporcion/ficha-3.html': raz_f3,
    B + 'numeros/razon-y-proporcion/ficha-6.html': raz_f6,
    B + 'operaciones/la-regla-de-tres/ficha-1.html': r3_f1,
    B + 'operaciones/la-regla-de-tres/ficha-2.html': r3_f2,
    B + 'operaciones/la-regla-de-tres/ficha-3.html': r3_f3,
    B + 'operaciones/la-regla-de-tres/ficha-6.html': r3_f6,
    B + 'operaciones/operaciones-combinadas-con-fracciones/ficha-4.html': comb_f4,
    B + 'operaciones/operaciones-con-enteros/ficha-2.html': oent_f2,
    B + 'operaciones/operaciones-con-enteros/ficha-6.html': oent_f6,
    B + 'operaciones/potencias-y-raices/ficha-1.html': pot_f1,
    B + 'operaciones/potencias-y-raices/ficha-2.html': pot_f2,
}

if __name__ == '__main__':
    for k, f in EXTRAS.items():
        f(10)
    print('ok', len(EXTRAS))
