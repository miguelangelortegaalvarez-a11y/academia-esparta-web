"""Ejercicios nuevos para la última página de las fichas de 5º Mates · Números (lote A).

Mismo estilo que extras56.py: todo se calcula aquí y se comprueba con assert.
"""
import sys
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, sup, mil, ejercicio, mira, problema  # noqa: E402


# ───────────── ayudantes propios (estilos en línea, no tocan el CSS común) ─────────────
def fr(a, b, ok=False):
    col = 'color:#2e7d4f;' if ok else ''
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;'
            f'line-height:1.1;font-weight:700;margin:0 3px;{col}"><span style="padding:0 4px 2px">{a}</span>'
            f'<span style="border-top:2px solid currentColor;align-self:stretch"></span>'
            f'<span style="padding:2px 4px 0">{b}</span></span>')


def frh():
    caja = '<span class="x56-c" style="min-width:40px;height:24px;line-height:22px;margin:0"></span>'
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 3px">'
            f'{caja}<span style="border-top:2px solid #333;width:46px;margin:3px 0"></span>{caja}</span>')


def rod(x):
    return (f'<span style="display:inline-block;border:2px solid #2e7d4f;border-radius:50%;padding:0 8px;'
            f'line-height:1.4;color:#2e7d4f;font-weight:700">{x}</span>')


def dc(x, nd=None):
    """Decimal con coma (nd = cifras decimales fijas)."""
    s = (f'{x:.{nd}f}' if nd is not None else f'{x:g}')
    return s.replace('.', ',')


def simp(a, b):
    g = gcd(a, b)
    return a // g, b // g


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primo(n):
    return n > 1 and divisores(n) == [1, n]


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


def letras(n):
    assert 0 < n < 10 ** 9
    mi, rest = divmod(n, 10 ** 6)
    ml, u = divmod(rest, 1000)
    p = []
    if mi:
        p.append('un millón' if mi == 1 else _tres(mi, True) + ' millones')
    if ml:
        p.append('mil' if ml == 1 else _tres(ml, True) + ' mil')
    if u:
        p.append(_tres(u))
    return ' '.join(p)


assert letras(347052618) == 'trescientos cuarenta y siete millones cincuenta y dos mil seiscientos dieciocho'
assert letras(25000417) == 'veinticinco millones cuatrocientos diecisiete'
assert letras(21001000) == 'veintiún millones mil'

ORD = ['CMM', 'DMM', 'UMM', 'CM', 'DM', 'UM', 'C', 'D', 'U']


def cifra_de(n, orden):
    return (n // 10 ** (8 - ORD.index(orden))) % 10


def desc_ordenes(n):
    s = str(n).zfill(9)
    return ' + '.join(f'{d} {o}' for d, o in zip(s, ORD) if d != '0')


def red(n, paso):
    return ((n + paso // 2) // paso) * paso


def grid(items):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{x}</div>' for x in items) + '</div>'


# ───────────────────────── Divisibilidad ─────────────────────────
def div_f2(n):
    assert divisores(12) == [1, 2, 3, 4, 6, 12]
    casos = [16, 30, 42, 50]
    for k in casos:
        assert k not in (18, 20, 28, 36, 45)
    sol = {k: divisores(k) for k in casos}
    assert sol[16] == [1, 2, 4, 8, 16] and sol[30] == [1, 2, 3, 5, 6, 10, 15, 30]
    cuerpo = mira(f'<div class="x56-fila"><b>12</b> = 1 × 12 = 2 × 6 = 3 × 4 → divisores: '
                  f'{l("1, 2, 3, 4, 6, 12", 200)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">Divisores de <b>{k}</b>: {l(w=330)}</div>' for k in casos)
    e1 = ejercicio(n, '🔍', 'Escribe <b>todos</b> los divisores de cada número:', cuerpo)
    al, eq = 24, 6
    assert al % 5 == 4 and al % eq == 0 and al // eq == 4
    e2 = ejercicio(n + 1, '⚽', 'Resuelve el problema:',
                   problema('En el patio hay <b>24 niños</b> y el monitor quiere hacer equipos iguales sin que sobre nadie. '
                            '¿Puede hacer equipos de <b>5</b>? ¿Y de <b>6</b>? Si los hace de 6, ¿cuántos equipos salen?'))
    return e1 + e2


def div_f3(n):
    casos = [(72, 9), (65, 5), (84, 12), (99, 11)]
    for m, d in casos:
        assert m % d == 0
    assert 42 % 7 == 0 and 42 // 7 == 6
    cuerpo = mira(f'<div class="x56-fila"><b>42</b> es múltiplo de <b>7</b> porque 7 × {c(6, 46)} = 42</div>')
    cuerpo += ''.join(f'<div class="x56-fila"><b>{m}</b> es múltiplo de <b>{d}</b> porque {d} × {c(w=46)} = {m}</div>'
                      for m, d in casos)
    e1 = ejercicio(n, '🔁', 'Completa la multiplicación que lo demuestra:', cuerpo)
    h, caja = 108, 12
    assert h % caja == 0 and h // caja == 9
    e2 = ejercicio(n + 1, '🥚', 'Resuelve el problema:',
                   problema('En cada caja caben <b>12 huevos</b>. En la granja han recogido <b>108 huevos</b>. '
                            '¿Es 108 múltiplo de 12? ¿Cuántas cajas se llenan sin que sobre ningún huevo?'))
    return e1 + e2


def div_f4(n):
    def sig(x, k):
        return (x // k + 1) * k
    assert sig(80, 3) == 81
    casos = [(250, 3), (461, 5), (1000, 10), (619, 3)]
    sol = [sig(x, k) for x, k in casos]
    assert sol == [252, 465, 1010, 621]
    cuerpo = mira(f'<div class="x56-fila">El primer número <b>mayor que 80</b> divisible por <b>3</b> → {c(81)} '
                  f'&nbsp;(8 + 1 = 9)</div>')
    cuerpo += ''.join(f'<div class="x56-fila">El primer número mayor que <b>{mil(x)}</b> divisible por <b>{k}</b> → {c(w=64)}</div>' for x, k in casos)
    e1 = ejercicio(n, '🔎', 'Escribe el <b>primer número mayor</b> que el dado que sea divisible por el que se indica:', cuerpo)
    car = 138
    assert sum(int(d) for d in str(car)) == 12 and car % 3 == 0 and car // 3 == 46
    e2 = ejercicio(n + 1, '🍬', 'Resuelve el problema:',
                   problema('Pedro tiene <b>138 caramelos</b> y quiere meterlos en bolsas de <b>3</b> sin que sobre ninguno. '
                            'Usa el criterio del 3: ¿puede hacerlo? Comprueba dividiendo: ¿cuántas bolsas llena?'))
    return e1 + e2


def div_f6(n):
    def primos(a, b):
        return [x for x in range(a + 1, b) if primo(x)]
    assert primos(10, 20) == [11, 13, 17, 19]
    casos = [(20, 30), (40, 60), (70, 90)]
    sol = [primos(a, b) for a, b in casos]
    assert sol == [[23, 29], [41, 43, 47, 53, 59], [71, 73, 79, 83, 89]]
    for s in sol:
        assert not set(s) & {31, 67}  # no repetir los primos de la ficha
    cuerpo = mira(f'<div class="x56-fila">Entre <b>10</b> y <b>20</b> → {l("11, 13, 17, 19", 200)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">Entre <b>{a}</b> y <b>{b}</b> → {l(w=330)}</div>' for a, b in casos)
    e1 = ejercicio(n, '🔢', 'Escribe todos los <b>números primos</b> que hay entre los dos números:', cuerpo)
    al = 119
    g = [d for d in divisores(al) if 1 < d < 10]
    assert g == [7] and al // 7 == 17
    e2 = ejercicio(n + 1, '🚌', 'Resuelve el problema:',
                   problema('Al campamento van <b>119 alumnos</b> y se quieren hacer grupos iguales, sin que sobre nadie, '
                            'de más de 1 y menos de 10 alumnos. ¿De cuántos alumnos será cada grupo? ¿Cuántos grupos salen?'))
    return e1 + e2


# ───────────────────────── Fracciones ─────────────────────────
def frac_eq_f2(n):
    assert simp(16, 24) == (2, 3)
    casos = [(20, 32), (27, 45), (35, 49), (48, 60)]
    sol = [simp(a, b) for a, b in casos]
    assert sol == [(5, 8), (3, 5), (5, 7), (4, 5)]
    for (a, b), (x, y) in zip(casos, sol):
        assert (x, y) != (a, b)
    cuerpo = mira(f'<div class="x56-fila">{fr(20, 30)} = {fr(10, 15)} = {fr(2, 3, True)} &nbsp;(÷2 y luego ÷5)</div>')
    cuerpo += grid([f'{fr(a, b)} = {frh()}' for a, b in casos])
    e1 = ejercicio(n, '✂️', 'Escribe la <b>fracción irreducible</b> de cada una:', cuerpo)
    grupos = [[(8, 12), (7, 10), (6, 14)], [(9, 15), (10, 22), (11, 15)], [(13, 20), (12, 16), (15, 25)],
              [(14, 35), (18, 27), (16, 21)]]
    for g in grupos:
        assert sum(gcd(a, b) == 1 for a, b in g) == 1
    mod = [(6, 9), (5, 9), (4, 10)]
    assert [gcd(a, b) == 1 for a, b in mod] == [False, True, False]
    cuerpo = mira(f'<div class="x56-fila">{fr(6, 9)} &nbsp; {rod(fr(5, 9))} &nbsp; {fr(4, 10)}</div>')
    cuerpo += grid([' &nbsp; '.join(fr(a, b) for a, b in g) for g in grupos])
    e2 = ejercicio(n + 1, '🎯', 'En cada grupo hay <b>una sola</b> fracción irreducible. Rodéala:', cuerpo)
    return e1 + e2


def fyd_f2(n):
    assert simp(45, 100) == (9, 20)
    casos = [('0,8', 8, 10), ('0,12', 12, 100), ('0,05', 5, 100), ('0,125', 125, 1000)]
    sol = [simp(a, b) for _, a, b in casos]
    assert sol == [(4, 5), (3, 25), (1, 20), (1, 8)]
    cuerpo = mira(f'<div class="x56-fila">0,45 = {fr(45, 100, True)} = {fr(9, 20, True)} &nbsp;(÷5)</div>')
    cuerpo += grid([f'{d} = {frh()} = {frh()}' for d, _, _ in casos])
    e1 = ejercicio(n, '✂️', 'Pasa a fracción decimal y después a fracción irreducible:', cuerpo)
    tot = 25
    assert simp(4, 10) == (2, 5) and tot * 2 // 5 == 10 and tot * 4 % 10 == 0
    e2 = ejercicio(n + 1, '👓', 'Resuelve el problema:',
                   problema('En una clase de <b>25 alumnos</b>, <b>0,4</b> de ellos llevan gafas. Escribe esa parte como '
                            'fracción irreducible. ¿Cuántos alumnos llevan gafas?'))
    return e1 + e2


def fyd_f6(n):
    filas = [((3, 5), None), (None, 0.35), ((7, 4), None)]
    assert 1 / 4 == 0.25
    cab = '<tr><th>Fracción irreducible</th><th>Número decimal</th></tr>'
    ok = f'<tr class="ok"><td>{fr(1, 4, True)}</td><td>0,25</td></tr>'
    resto = ''
    for f, d in filas:
        if f:
            v = f[0] / f[1]
            assert gcd(*f) == 1 and round(v, 3) == v
            resto += f'<tr><td>{fr(*f)}</td><td></td></tr>'
        else:
            k = 1000
            a, b = simp(round(d * k), k)
            assert a / b == d
            resto += f'<tr><td></td><td>{dc(d)}</td></tr>'
    assert simp(35, 100) == (7, 20) and 7 / 4 == 1.75 and 3 / 5 == 0.6
    e1 = ejercicio(n, '🧩', 'Completa la tabla. La primera fila es el modelo:',
                   f'<table class="x56-tab">{cab}{ok}{resto}</table>')
    pag = 200
    assert 3 / 5 < 0.65 and pag * 3 // 5 == 120 and round(pag * 0.65) == 130
    e2 = ejercicio(n + 1, '📚', 'Resuelve el problema:',
                   problema(f'Ana ha leído {fr(3, 5)} de un libro de <b>200 páginas</b> y Juan, <b>0,65</b> del mismo libro. '
                            '¿Quién ha leído más? ¿Cuántas páginas ha leído cada uno?'))
    return e1 + e2


# ───────────────────────── Decimales ─────────────────────────
def dec_f5(n):
    grupos = [[5.07, 5.1, 5.071], [0.45, 0.405, 0.5], [9.9, 9.09, 9.099], [1.333, 1.33, 1.3]]
    txt = [['5,07', '5,1', '5,071'], ['0,45', '0,405', '0,5'], ['9,9', '9,09', '9,099'], ['1,333', '1,33', '1,3']]
    for g, t in zip(grupos, txt):
        assert [float(x.replace(',', '.')) for x in t] == g and len(set(g)) == 3
    assert min(3.2, 3.19, 3.201) == 3.19
    cuerpo = mira(f'<div class="x56-fila">3,2 &nbsp; {rod("3,19")} &nbsp; 3,201</div>')
    cuerpo += grid([' &nbsp; &nbsp; '.join(t) for t in txt])
    e1 = ejercicio(n, '🔍', 'Rodea el <b>menor</b> de cada grupo:', cuerpo)
    s = {'Ana': 3.45, 'Bea': 3.5, 'Carla': 3.405}
    orden = sorted(s, key=s.get, reverse=True)
    assert orden == ['Bea', 'Ana', 'Carla']
    e2 = ejercicio(n + 1, '🏃', 'Resuelve el problema:',
                   problema('En salto de longitud, Ana ha saltado <b>3,45 m</b>, Bea <b>3,5 m</b> y Carla <b>3,405 m</b>. '
                            '¿Quién ha saltado más? Ordena los saltos de mayor a menor.'))
    return e1 + e2


def dec_f6(n):
    casos = [('12,38', 12), ('7,51', 8), ('0,49', 0), ('19,96', 20)]
    for t, r in casos:
        assert round(float(t.replace(',', '.'))) == r
    assert round(3.72) == 4
    cuerpo = mira(f'<div class="x56-fila">3,72 € → {c("4 €", 64)} &nbsp;(la décima es 7, y 7 ≥ 5: sube)</div>')
    cuerpo += grid([f'{t} € → {c(w=64)}' for t, _ in casos])
    e1 = ejercicio(n, '🛒', 'Redondea cada precio al <b>euro</b> (a la unidad):', cuerpo)
    nums = ['2,3', '2,033', '2,303', '2,33', '2,03']
    v = [float(x.replace(',', '.')) for x in nums]
    assert len(set(v)) == 5 and sorted(v, reverse=True) == [2.33, 2.303, 2.3, 2.033, 2.03]
    assert sorted([0.6, 0.066, 0.66], reverse=True) == [0.66, 0.6, 0.066]
    cuerpo = mira(f'<div class="x56-fila">0,6 · 0,066 · 0,66 → {l("0,66", 60)} &gt; {l("0,6", 60)} &gt; {l("0,066", 60)}</div>')
    cuerpo += (f'<div class="x56-fila">{" · ".join(nums)}</div>'
               f'<div class="x56-fila">{" &gt; ".join(l(w=80) for _ in nums)}</div>')
    e2 = ejercicio(n + 1, '⭐', 'Ordena de <b>mayor a menor</b>:', cuerpo)
    return e1 + e2


# ───────────────────────── Porcentajes ─────────────────────────
def por_f3(n):
    pcs = [50, 25, 75, 10, 20]
    cab = '<tr><th>Cantidad</th>' + ''.join(f'<th>{p} %</th>' for p in pcs) + '</tr>'
    mod = [40 * p // 100 for p in pcs]
    assert mod == [20, 10, 30, 4, 8]
    ok = '<tr class="ok"><td>40</td>' + ''.join(f'<td>{x}</td>' for x in mod) + '</tr>'
    filas = [120, 200, 80]
    for q in filas:
        assert all(q * p % 100 == 0 for p in pcs) and q != 160
    resto = ''.join(f'<tr><td>{q}</td>' + '<td></td>' * len(pcs) + '</tr>' for q in filas)
    e1 = ejercicio(n, '🧩', 'Completa la tabla de cabeza. La primera fila es el modelo:',
                   f'<table class="x56-tab">{cab}{ok}{resto}</table>')
    pr, d = 60, 25
    assert pr * d // 100 == 15 and pr - 15 == 45
    e2 = ejercicio(n + 1, '🧥', 'Resuelve el problema:',
                   problema('Una chaqueta cuesta <b>60 €</b> y tiene un descuento del <b>25 %</b>. '
                            '¿Cuántos euros te descuentan? ¿Cuánto pagas al final?'))
    return e1 + e2


def por_f6(n):
    assert 50 * 30 // 100 == 15
    casos = [(20, 45), (35, 200), (12, 50), (80, 150)]
    sol = []
    for p, q in casos:
        assert q * p % 100 == 0
        sol.append(q * p // 100)
    assert sol == [9, 70, 6, 120]
    cuerpo = mira(f'<div class="x56-fila">30 % de 50 = 50 × 30 : 100 = {c(15)}</div>')
    cuerpo += grid([f'{p} % de {q} = {c(w=64)}' for p, q in casos])
    e1 = ejercicio(n, '🧮', 'Calcula multiplicando por el % y dividiendo entre 100:', cuerpo)
    pr, d = 240, 15
    assert pr * d % 100 == 0 and pr * d // 100 == 36 and pr - 36 == 204
    e2 = ejercicio(n + 1, '🚲', 'Resuelve el problema:',
                   problema('Una bicicleta cuesta <b>240 €</b> y la rebajan un <b>15 %</b>. '
                            '¿Cuántos euros la rebajan? ¿Cuánto cuesta ahora?'))
    return e1 + e2


# ───────────────────────── Números hasta los millones ─────────────────────────
def mill_f1(n):
    mod_n, mod_o = 914253687, 'UMM'
    assert cifra_de(mod_n, mod_o) == 4
    casos = [(836472159, 'DMM'), (507318246, 'CM'), (290645813, 'UM'), (761029384, 'D')]
    sol = [cifra_de(x, o) for x, o in casos]
    assert sol == [3, 3, 5, 8]
    cuerpo = mira(f'<div class="x56-fila">En <b>{mil(mod_n)}</b>, la cifra de las <b>{mod_o}</b> es {c(4, 46)}</div>')
    cuerpo += grid([f'En <b>{mil(x)}</b>, las <b>{o}</b>: {c(w=46)}' for x, o in casos])
    e1 = ejercicio(n, '🔎', 'Escribe la cifra que ocupa el orden que se indica:', cuerpo)
    nums = [48217903, 900450120, 6301258]
    assert mil(271604835) == '271.604.835'
    cuerpo = mira(f'<div class="x56-fila">271604835 → {l(mil(271604835), 150)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{x} → {l(w=170)}</div>' for x in nums)
    e2 = ejercicio(n + 1, '✏️', 'Separa las clases con puntos, de tres en tres empezando por la derecha:', cuerpo)
    return e1 + e2


def mill_f2(n):
    mod = 6005300
    assert letras(mod) == 'seis millones cinco mil trescientos'
    casos = [81200015, 409030000, 12000700]
    for x in casos:
        letras(x)
    assert letras(81200015) == 'ochenta y un millones doscientos mil quince'
    cuerpo = mira(f'<div class="x56-fila">{mil(mod)} → <span style="color:#2e7d4f;font-weight:700">{letras(mod)}</span></div>')
    cuerpo += ''.join(f'<div class="x56-fila">{mil(x)} → {l(w=480)}</div>' for x in casos)
    e1 = ejercicio(n, '🔤', 'Escribe con letra cómo se lee cada número:', cuerpo)
    textos = ['setecientos cuatro millones noventa mil', 'treinta y un millones ocho', 'cinco millones trescientos mil once']
    vals = [704090000, 31000008, 5300011]
    for t, v in zip(textos, vals):
        assert letras(v) == t
    assert letras(19400000) == 'diecinueve millones cuatrocientos mil'
    cuerpo = mira(f'<div class="x56-fila">diecinueve millones cuatrocientos mil → {c(mil(19400000), 200)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{t} → {c(w=200)}</div>' for t in textos)
    e2 = ejercicio(n + 1, '✏️', 'Escribe con cifras:', cuerpo)
    return e1 + e2


def mill_f3(n):
    mod = 27415300
    assert str(mod).count('7') == 1
    casos = [735120064, 418970250, 562307481, 8241076]
    sol = []
    for x in casos:
        s = str(x)
        assert s.count('7') == 1
        sol.append(7 * 10 ** (len(s) - 1 - s.index('7')))
    assert sol == [700000000, 70000, 7000, 70]
    cuerpo = mira(f'<div class="x56-fila">En <b>{mil(mod)}</b> el 7 vale {c(mil(7000000), 200)}</div>')
    cuerpo += grid([f'En <b>{mil(x)}</b> → {c(w=200)}' for x in casos])
    e1 = ejercicio(n, '🔍', '¿Cuánto vale la cifra <b>7</b> en cada número?', cuerpo)
    mod_s = [200000000, 60000000, 8000, 90]
    assert sum(mod_s) == 260008090
    casos2 = [[300000000, 5000000, 40000, 600, 2], [80000000, 1000000, 900000, 30, 4], [600000000, 7000, 500]]
    sol2 = [sum(s) for s in casos2]
    assert sol2 == [305040602, 81900034, 600007500]
    cuerpo = mira(f'<div class="x56-fila">{" + ".join(mil(x) for x in mod_s)} = {c(mil(260008090), 200)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{" + ".join(mil(x) for x in s)} = {c(w=200)}</div>' for s in casos2)
    e2 = ejercicio(n + 1, '🧩', 'Escribe el número que se forma con cada suma:', cuerpo)
    return e1 + e2


def mill_f4(n):
    assert 8 * 10 ** 6 + 6 == 8000006
    casos = [('doscientos millones cuarenta', 200000040, [200040, 200000040, 200000400]),
             ('treinta millones nueve mil', 30009000, [30009000, 30900000, 3009000]),
             ('un millón cien', 1000100, [1100, 1000100, 1100000]),
             ('quinientos millones setenta mil', 500070000, [500700000, 570000, 500070000])]
    for t, v, opc in casos:
        assert letras(v) == t and opc.count(v) == 1 and len(set(opc)) == 3
    cuerpo = mira(f'<div class="x56-fila">ocho millones seis → 8.006 &nbsp; {rod("8.000.006")} &nbsp; 8.600.000</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{t} → ' + ' &nbsp; &nbsp; '.join(mil(x) for x in opc) + '</div>'
                      for t, _, opc in casos)
    e1 = ejercicio(n, '⭕', 'Rodea el número que está bien escrito con cifras:', cuerpo)
    assert desc_ordenes(50300007) == '5 DMM + 3 CM + 7 U'
    casos2 = [900060000, 4000802, 30005100]
    sol2 = [desc_ordenes(x) for x in casos2]
    assert sol2 == ['9 CMM + 6 DM', '4 UMM + 8 C + 2 U', '3 DMM + 5 UM + 1 C']
    cuerpo = mira(f'<div class="x56-fila">50.300.007 = {l("5 DMM + 3 CM + 7 U", 210)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{mil(x)} = {l(w=260)}</div>' for x in casos2)
    e2 = ejercicio(n + 1, '✏️', 'Descompón nombrando solo los órdenes que valen algo:', cuerpo)
    return e1 + e2


def mill_f5(n):
    mod = [5300000, 53000000, 5030000]
    assert max(mod) == 53000000
    grupos = [[70400000, 7040000, 70040000], [123456000, 123465000, 123446000], [9900000, 10100000, 9990000]]
    for g in grupos:
        assert len(set(g)) == 3
    assert [max(g) for g in grupos] == [70400000, 123465000, 10100000]
    cuerpo = mira(f'<div class="x56-fila">5.300.000 &nbsp; {rod("53.000.000")} &nbsp; 5.030.000</div>')
    cuerpo += ''.join('<div class="x56-fila">' + ' &nbsp; &nbsp; '.join(mil(x) for x in g) + '</div>' for g in grupos)
    e1 = ejercicio(n, '🔍', 'Rodea el <b>mayor</b> de cada grupo:', cuerpo)
    return e1  # con el problema se pasaba del 85 %


def mill_f6(n):
    assert 12 * 10 ** 6 + 30 * 10 ** 3 == 12030000 and letras(12030000) == 'doce millones treinta mil'
    textos = ['ochocientos millones cuatrocientos mil', 'cincuenta millones seis', 'tres millones doscientos mil cien',
              'ciento diecinueve millones']
    vals = [800400000, 50000006, 3200100, 119000000]
    for t, v in zip(textos, vals):
        assert letras(v) == t
    cuerpo = mira(f'<div class="x56-fila">doce millones treinta mil → {c("12.030.000", 200)}</div>')
    cuerpo += ''.join(f'<div class="x56-fila">{t} → {c(w=200)}</div>' for t in textos)
    e1 = ejercicio(n, '✏️', 'Escribe con cifras:', cuerpo)
    assert red(15712000, 10 ** 6) == 16000000
    casos = [8499999, 230500000, 99600000, 4051300]
    sol = [red(x, 10 ** 6) for x in casos]
    assert sol == [8000000, 231000000, 100000000, 4000000]
    cuerpo = mira(f'<div class="x56-fila">15.712.000 → {c("16.000.000", 200)}</div>')
    cuerpo += grid([f'{mil(x)} → {c(w=200)}' for x in casos])
    e2 = ejercicio(n + 1, '🎯', 'Redondea cada número al <b>millón</b>:', cuerpo)
    return e1 + e2


B = '5/matematicas/numeros/'
EXTRAS = {
    B + 'divisibilidad-multiplos-y-divisores/ficha-2.html': div_f2,
    B + 'divisibilidad-multiplos-y-divisores/ficha-3.html': div_f3,
    B + 'divisibilidad-multiplos-y-divisores/ficha-4.html': div_f4,
    B + 'divisibilidad-multiplos-y-divisores/ficha-6.html': div_f6,
    B + 'fracciones-equivalentes-y-comun-denominador/ficha-2.html': frac_eq_f2,
    B + 'fracciones-y-decimales/ficha-2.html': fyd_f2,
    B + 'fracciones-y-decimales/ficha-6.html': fyd_f6,
    B + 'los-decimales-hasta-milesimas/ficha-5.html': dec_f5,
    B + 'los-decimales-hasta-milesimas/ficha-6.html': dec_f6,
    B + 'los-porcentajes/ficha-3.html': por_f3,
    B + 'los-porcentajes/ficha-6.html': por_f6,
    B + 'numeros-hasta-los-millones/ficha-1.html': mill_f1,
    B + 'numeros-hasta-los-millones/ficha-2.html': mill_f2,
    B + 'numeros-hasta-los-millones/ficha-3.html': mill_f3,
    B + 'numeros-hasta-los-millones/ficha-4.html': mill_f4,
    B + 'numeros-hasta-los-millones/ficha-5.html': mill_f5,
    B + 'numeros-hasta-los-millones/ficha-6.html': mill_f6,
}

if __name__ == '__main__':
    for k, f in EXTRAS.items():
        f(20)
    print('ok', len(EXTRAS))
