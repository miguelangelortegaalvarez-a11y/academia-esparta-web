"""Ejercicios nuevos para la última página: 4º Mates · fracciones, decimales, millón, operaciones y problemas (lote H).

Mismo estilo que extras56.py: todo se calcula aquí y se comprueba con assert.
"""
import sys
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, mil, ejercicio, mira, problema  # noqa: E402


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


def es(x, nd=None):
    """Decimal con coma; nd = cifras decimales fijas. Parte entera con punto de millares."""
    x = D(str(x))
    s = f'{x:.{nd}f}' if nd is not None else format(x.normalize(), 'f')
    ent, _, dec_ = s.partition('.')
    return mil(int(ent)) + (',' + dec_ if dec_ else '')


def grid(items):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{x}</div>' for x in items) + '</div>'


def filas(items):
    return ''.join(f'<div class="x56-fila">{x}</div>' for x in items)


def tabla(cab, ok, resto):
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>'
    o = '<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in ok) + '</tr>'
    r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in fila) + '</tr>' for fila in resto)
    return f'<table class="x56-tab">{h}{o}{r}</table>'


def prob_hecho(texto, datos, op, sol):
    """Problema resuelto (modelo) con las tres columnas rellenas en verde."""
    caja = ('border:1.5px solid #c7d6cc;border-radius:10px;padding:4px 10px;font-size:14px;'
            'font-weight:800;color:#1F3D2B;background:#fff')
    val = 'display:block;font-size:16px;color:#2e7d4f;font-weight:700;margin-top:2px'
    return (f'<div class="x56-prob">{texto}</div>'
            '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px">'
            f'<div style="{caja}">Datos<span style="{val}">{datos}</span></div>'
            f'<div style="{caja}">Operación<span style="{val}">{op}</span></div>'
            f'<div style="{caja}">Solución<span style="{val}">{sol}</span></div></div>')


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
    assert 0 < n < 10 ** 6
    ml, u = divmod(n, 1000)
    p = []
    if ml:
        p.append('mil' if ml == 1 else _tres(ml, True) + ' mil')
    if u:
        p.append(_tres(u))
    return ' '.join(p)


assert letras(300040) == 'trescientos mil cuarenta'
assert letras(21009) == 'veintiún mil nueve'


# ───────────────────────── Fracciones y decimales ─────────────────────────
def fyd_f1(n):
    # completar hasta la unidad (10 décimas)
    assert D('0.3') + D('0.7') == 1
    casos = ['0.9', '0.4', '0.6', '0.1']
    for x in casos:
        assert 0 < 1 - D(x) < 1
    cuerpo = mira(f'<div class="x56-fila">0,3 + {c("0,7", 60)} = 1 &nbsp;(3 décimas + 7 décimas = 10 décimas)</div>')
    cuerpo += grid([f'{es(x)} + {c(w=60)} = 1' for x in casos])
    e1 = ejercicio(n, '🧩', '¿Cuántas décimas faltan para llegar a <b>1 unidad</b>? Escríbelo como decimal:', cuerpo)
    pizza, luis, ana = 10, 3, 4
    assert luis + ana == 7 and pizza - (luis + ana) == 3
    e2 = ejercicio(n + 1, '🍕', 'Resuelve el problema:',
                   problema('Una pizza está partida en <b>10 trozos iguales</b>. Luis se come <b>3 trozos</b> y Ana '
                            '<b>4 trozos</b>. ¿Qué parte de la pizza se han comido entre los dos? Escríbela como fracción '
                            'y como número decimal. ¿Qué parte queda?'))
    return e1 + e2


def fyd_f2(n):
    # palabras, fracción y decimal
    assert D(12) / 100 == D('0.12')
    filas_ = [('cuarenta y seis centésimas', None, None, 46), (None, fr(37, 100), None, 37),
              (None, None, '0,04', 4), ('noventa y una centésimas', None, None, 91)]
    resto = []
    for pal, f, d, k in filas_:
        assert k < 100
        if pal:
            assert pal.startswith(_tres(k)) or pal.startswith(_tres(k).replace('uno', 'una'))
        if d:
            assert D(d.replace(',', '.')) * 100 == k
        resto.append([pal or '', f or '', d or ''])
    ok = ['doce centésimas', fr(12, 100, True), '0,12']
    e1 = ejercicio(n, '🧩', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Se lee', 'Fracción', 'Decimal'], ok, resto))
    caja, rojos, azules = 100, 36, 41
    assert rojos + azules == 77 and D(77) / 100 == D('0.77')
    e2 = ejercicio(n + 1, '🖍️', 'Resuelve el problema:',
                   problema('En una caja hay <b>100 lápices</b> de colores: <b>36</b> son rojos y <b>41</b> son azules. '
                            '¿Qué parte de los lápices son rojos o azules? Escríbela como fracción y como número decimal.'))
    return e1 + e2


def fyd_f3(n):
    # rodear la fracción igual al decimal
    assert D(2) / 10 == D('0.2')
    casos = [('0.01', 1), ('0.52', 52), ('0.1', 1), ('0.04', 4)]
    items = []
    for d, k in casos:
        v = D(d)
        assert (D(k) / 10 == v) != (D(k) / 100 == v)  # una sola es correcta
        items.append(f'{es(d)} → &nbsp; {fr(k, 10)} &nbsp; o &nbsp; {fr(k, 100)}')
    cuerpo = mira(f'<div class="x56-fila">0,2 → &nbsp; {rod(fr(2, 10))} &nbsp; o &nbsp; {fr(2, 100)} &nbsp;(una cifra decimal: /10)</div>')
    cuerpo += grid(items)
    e1 = ejercicio(n, '🔍', 'Rodea la fracción que vale lo mismo que el número decimal:', cuerpo)
    tot, tiene = 100, 38
    assert D(tiene) / tot == D('0.38') and D(tot - tiene) / tot == D('0.62')
    e2 = ejercicio(n + 1, '📒', 'Resuelve el problema:',
                   problema('Un álbum tiene <b>100 cromos</b> y Lucas ya ha pegado <b>38</b>. Escribe la parte del álbum '
                            'que tiene pegada como fracción y como número decimal. ¿Qué parte le falta?'))
    return e1 + e2


def fyd_f5(n):
    def v(x):
        return D(x[0]) / D(x[1]) if isinstance(x, tuple) else D(x)

    def txt(x):
        return fr(*x) if isinstance(x, tuple) else es(x)
    mod = ['0.15', (2, 10), '0.05']
    assert sorted(mod, key=v, reverse=True) == [(2, 10), '0.15', '0.05']
    grupos = [['0.85', (9, 10), '0.8'], [(6, 10), '0.55', '0.65']]
    for g in grupos:
        assert len({v(x) for x in g}) == 3
    assert sorted(grupos[0], key=v, reverse=True) == [(9, 10), '0.85', '0.8']
    assert sorted(grupos[1], key=v, reverse=True) == ['0.65', (6, 10), '0.55']
    cuerpo = mira(f'<div class="x56-fila">0,15 · {fr(2, 10)} · 0,05 → {l(fr(2, 10, True), 60)} &gt; '
                  f'{l("0,15", 60)} &gt; {l("0,05", 60)} &nbsp;({fr(2, 10)} = 0,20)</div>')
    for i, g in enumerate(grupos):
        cuerpo += (f'<div class="x56-fila">{"ab"[i]}) ' + ' · '.join(txt(x) for x in g) + ' → '
                   + ' &gt; '.join(c(w=70) for _ in g) + '</div>')
    e1 = ejercicio(n, '🏁', 'Ordena de <b>MAYOR a MENOR</b>. Pasa todo a decimal primero:', cuerpo)
    assert D(7) / 10 > D('0.68')
    e2 = ejercicio(n + 1, '🚴', 'Resuelve el problema:',
                   problema(f'En una carrera, Inés ha recorrido {fr(7, 10)} del camino y Hugo, <b>0,68</b> del camino. '
                            '¿Quién va por delante? Explica cómo lo sabes.'))
    return e1 + e2


# ───────────────────────── Las fracciones ─────────────────────────
def frac_f5(n):
    from fractions import Fraction as F
    mod = [9, 5, 7]  # denominadores del modelo, con numerador 4
    assert sorted(mod, key=lambda d: F(4, d), reverse=True) == [5, 7, 9]
    grupos = [(1, [6, 3, 10, 4])]
    sol = [sorted(g, key=lambda d: F(a, d), reverse=True) for a, g in grupos]
    assert sol == [[3, 4, 6, 10]]
    cuerpo = mira(f'<div class="x56-fila">{fr(4, 9)} · {fr(4, 5)} · {fr(4, 7)} → {l(fr(4, 5, True), 50)} &gt; '
                  f'{l(fr(4, 7, True), 50)} &gt; {l(fr(4, 9, True), 50)}</div>')
    for i, (a, g) in enumerate(grupos):
        cuerpo += (f'<div class="x56-fila">Banco: ' + ' · '.join(fr(a, d) for d in g) + '</div>'
                   f'<div class="x56-fila">' + ' &gt; '.join(frh() for _ in g) + '</div>')
    e1 = ejercicio(n, '🏁', 'Igual numerador. Ordena de <b>MAYOR a MENOR</b>:', cuerpo)
    assert F(2, 6) > F(2, 8)
    e2 = ejercicio(n + 1, '🍕', 'Resuelve el problema:',
                   problema(f'Jaime se ha comido {fr(2, 8)} de una pizza y Sara, {fr(2, 6)} de otra pizza igual. '
                            '¿Quién ha comido más pizza? Explica por qué.'))
    return e1 + e2


def frac_f6(n):
    filas_ = [(3, 8, 40), (4, 5, 30)]
    resto = []
    for a, b, q in filas_:
        assert q % b == 0
        resto.append([fr(a, b), q, '', ''])
    assert 21 // 7 == 3 and 3 * 2 == 6
    ok = [fr(2, 7, True), 21, '21 ÷ 7 = 3', '3 × 2 = 6']
    e1 = ejercicio(n, '🧩', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Fracción', 'Cantidad', '÷ denominador', '× numerador'], ok, resto))
    p = 48
    assert p % 8 == 0 and p // 8 * 3 == 18 and p - 18 == 30
    e2 = ejercicio(n + 1, '🚆', 'Resuelve el problema:',
                   problema(f'En un tren van <b>48 pasajeros</b>. En la primera parada se bajan {fr(3, 8)} de los pasajeros. '
                            '¿Cuántos pasajeros se bajan? ¿Cuántos siguen en el tren?'))
    return e1 + e2


# ───────────────────────── Los números decimales ─────────────────────────
def dec_f1(n):
    assert D(3) + D('0.8') == D('3.8')
    preg = [('5.1', True), ('6.9', False), ('0.6', True), ('4.2', False)]
    items = []
    for x, dado in preg:
        e, d = divmod(D(x) * 10, 10)
        if dado:
            items.append(f'{es(x)} = {c(w=46)} unidades y {c(w=46)} décimas')
        else:
            items.append(f'{c(w=60)} = {int(e)} unidades y {int(d)} décimas')
    cuerpo = mira(f'<div class="x56-fila">3,8 = {c(3, 46)} unidades y {c(8, 46)} décimas</div>') + filas(items)
    e1 = ejercicio(n, '🧩', 'Completa la parte entera y la parte decimal:', cuerpo)
    casos = ['1.8', '6.2', '8.6', '7.3']
    for x in casos:
        a, b = D(x) - D('0.1'), D(x) + D('0.1')
        assert a % 1 != 0 and b % 1 != 0
    cuerpo = mira(f'<div class="x56-fila">{c("3,4", 60)} → 3,5 → {c("3,6", 60)}</div>')
    cuerpo += grid([f'{c(w=60)} → {es(x)} → {c(w=60)}' for x in casos])
    e2 = ejercicio(n + 1, '👣', 'Escribe el número que va justo <b>antes</b> y justo <b>después</b>, de décima en décima:', cuerpo)
    return e1 + e2


def dec_f2(n):
    assert D('0.8') * 10 == 8 and D('0.8') * 100 == 80
    casos = ['0.2', '0.9', '0.6']
    for x in casos:
        assert D(x) * 10 == int(D(x) * 10)
    cuerpo = mira(f'<div class="x56-fila">0,8 = {c(8, 46)} décimas = {c(80, 46)} centésimas</div>')
    cuerpo += filas([f'{es(x)} = {c(w=46)} décimas = {c(w=46)} centésimas' for x in casos])
    e1 = ejercicio(n, '🔁', 'Completa:', cuerpo)
    lec = {'0.09': 'nueve centésimas', '0.61': 'sesenta y una centésimas', '0.16': 'dieciséis centésimas'}
    for x, t in lec.items():
        k = int(D(x) * 100)
        assert t.split(' centésimas')[0] == _tres(k).replace('uno', 'una')
    assert _tres(48) == 'cuarenta y ocho'
    cuerpo = mira(f'<div class="x56-fila">0,48 → {l("cuarenta y ocho centésimas", 300)}</div>')
    cuerpo += filas([f'{es(x)} → {l(w=420)}' for x in lec])
    e2 = ejercicio(n + 1, '✍️', 'Escribe cómo se lee cada número:', cuerpo)
    return e1 + e2


def dec_f3(n):
    assert D(4) + D('0.3') + D('0.02') == D('4.32')
    sumas = [['6', '0.1', '0.07'], ['2', '0.08'], ['9', '0.5'], ['1', '0.4', '0.03']]
    for s in sumas:
        assert sum(D(x) for x in s) in (D('6.17'), D('2.08'), D('9.5'), D('1.43'))
    cuerpo = mira(f'<div class="x56-fila">4 + 0,3 + 0,02 = {c("4,32", 70)}</div>')
    cuerpo += grid([' + '.join(es(x) for x in s) + f' = {c(w=70)}' for s in sumas])
    e1 = ejercicio(n, '🧱', 'Junta las partes y escribe el número decimal:', cuerpo)

    def valor7(x):
        s = x.replace('.', '')
        ent = x.split('.')[0]
        i = s.index('7')
        return ['unidades', 'décimas', 'centésimas'][i - (len(ent) - 1)]
    casos = ['7.15', '2.57', '0.73', '4.07']
    assert [valor7(x) for x in casos] == ['unidades', 'centésimas', 'décimas', 'centésimas']
    assert valor7('3.72') == 'décimas'
    for x in casos:
        assert x.count('7') == 1
    cuerpo = mira(f'<div class="x56-fila">3,72 → el 7 vale {l("7 décimas", 160)}</div>')
    cuerpo += grid([f'{es(x)} → el 7 vale {l(w=160)}' for x in casos])
    e2 = ejercicio(n + 1, '🔎', '¿Qué vale la cifra <b>7</b> en cada número? Escribe unidades, décimas o centésimas:', cuerpo)
    return e1 + e2


def dec_f4(n):
    din = [(3, 60), (8, 5), (0, 90), (12, 40)]
    for e, ct in din:
        assert ct < 100
    assert es(D(4) + D(35) / 100, 2) == '4,35'
    cuerpo = mira(f'<div class="x56-fila">4 € y 35 céntimos = {c("4,35", 70)} €</div>')
    cuerpo += grid([(f'{e} € y {ct} céntimos' if e else f'{ct} céntimos') + f' = {c(w=70)} €' for e, ct in din])
    e1 = ejercicio(n, '💶', 'El dinero. Escríbelo en euros con decimales:', cuerpo)
    med = [(1, 35), (4, 8), (0, 72), (2, 15)]
    for m, cm in med:
        assert cm % 10 != 0  # una sola forma de escribirlo
    assert es(D(3) + D(45) / 100) == '3,45'
    cuerpo = mira(f'<div class="x56-fila">3 m y 45 cm = {c("3,45", 70)} m</div>')
    cuerpo += grid([(f'{m} m y {cm} cm' if m else f'{cm} cm') + f' = {c(w=70)} m' for m, cm in med])
    e2 = ejercicio(n + 1, '📏', 'La medida. Escríbelo en metros con decimales:', cuerpo)
    return e1 + e2


# ───────────────────────── Números hasta el millón ─────────────────────────
def mill_f4(n):
    pal = [502008, 700600, 430009, 800050]
    assert letras(300040) == 'trescientos mil cuarenta'
    cuerpo = mira(f'<div class="x56-fila">trescientos mil cuarenta → {c("300.040", 110)}</div>')
    cuerpo += filas([f'{letras(x)} → {c(w=200)}' for x in pal])
    e1 = ejercicio(n, '✍️', 'Escribe con cifras. ¡No olvides los ceros!', cuerpo)
    nums = [703020, 610007, 805300, 409060]
    for x in nums:
        partes = [int(d) * 10 ** i for i, d in enumerate(reversed(str(x))) if d != '0'][::-1]
        assert sum(partes) == x and len(partes) in (2, 3)
    assert 400000 + 50 == 400050
    cuerpo = mira(f'<div class="x56-fila">400.050 = {l("400.000 + 50", 200)}</div>')
    cuerpo += filas([f'{mil(x)} = {l(w=380)}' for x in nums])
    e2 = ejercicio(n + 1, '🧩', 'Descompón cada número en una suma (solo las cifras que no son cero):', cuerpo)
    return e1 + e2


# ───────────────────────── Operaciones ─────────────────────────
def div2_f6(n):
    mod = (25, 12, 3)
    assert mod[0] * mod[1] + mod[2] == 303 and mod[2] < mod[0]
    filas_ = [(30, 14, 9), (12, 20, 5), (40, 11, 0), (15, 16, 8)]
    resto = []
    for d, q, r in filas_:
        assert r < d
        resto.append([d, q, r, ''])
    sol = [d * q + r for d, q, r in filas_]
    assert sol == [429, 245, 440, 248]
    e1 = ejercicio(n, '🔁', 'Calcula el <b>dividendo</b>: divisor × cociente + resto. La primera fila es el modelo:',
                   tabla(['Divisor', 'Cociente', 'Resto', 'Dividendo'], [25, 12, 3, '25 × 12 + 3 = 303'], resto))
    h, cj = 650, 24
    assert divmod(h, cj) == (27, 2)
    e2 = ejercicio(n + 1, '🥚', 'Resuelve el problema:',
                   problema('En una granja han recogido <b>650 huevos</b> y los meten en cajas de <b>24</b>. '
                            '¿Cuántas cajas se llenan? ¿Cuántos huevos sobran?'))
    return e1 + e2


def mult_f2(n):
    assert 18 * 200 == 3600
    casos = [(23, 30), (14, 200), (120, 40), (9, 500)]
    sol = [a * b for a, b in casos]
    assert sol == [690, 2800, 4800, 4500]
    cuerpo = mira(f'<div class="x56-fila">18 × 200 = 18 × 2 y dos ceros = {c("3.600", 80)}</div>')
    cuerpo += grid([f'{mil(a)} × {mil(b)} = {c(w=90)}' for a, b in casos])
    e1 = ejercicio(n, '🧠', 'Calcula de cabeza: multiplica por la primera cifra y añade los ceros:', cuerpo)
    assert 24 * 100 == 2400 and 24 * 30 == 720
    e2 = ejercicio(n + 1, '🧃', 'Resuelve el problema:',
                   problema('En cada caja hay <b>24 zumos</b>. ¿Cuántos zumos hay en <b>100 cajas</b>? '
                            '¿Y en <b>30 cajas</b>?'))
    return e1 + e2


def mdd_f6(n):
    def row(x):
        x = D(x)
        return [es(x), es(x * 10), es(x * 100), es(x / 10)]
    assert row('3.8') == ['3,8', '38', '380', '0,38']
    casos = ['5.2', '1.5', '9.4']
    assert [row(x)[1:] for x in casos] == [['52', '520', '0,52'], ['15', '150', '0,15'], ['94', '940', '0,94']]
    e1 = ejercicio(n, '🧩', 'Mueve la coma y completa la tabla. La primera fila es el modelo:',
                   tabla(['Número', '× 10', '× 100', '÷ 10'], row('3.8'), [[es(x), '', '', ''] for x in casos]))
    assert D('8.4') / 4 == D('2.1')
    e2 = ejercicio(n + 1, '🧵', 'Resuelve el problema:',
                   problema('Una cuerda mide <b>8,4 m</b> y la cortamos en <b>4 trozos iguales</b>. '
                            '¿Cuánto mide cada trozo?'))
    return e1 + e2


def prop_f1(n):
    casos = [('(4 + 6) + 5 = 4 + (6 + 5)', 'asociativa'), ('12 × 1 = 12', 'elemento neutro'),
             ('9 + 14 = 14 + 9', 'conmutativa'), ('(5 × 2) × 3 = 5 × (2 × 3)', 'asociativa')]
    for ig, _ in casos:
        a, b = ig.replace('×', '*').split('=')
        assert eval(a) == eval(b)
    cuerpo = mira(f'<div class="x56-fila">3 × 8 = 8 × 3 → {l("conmutativa", 190)}</div>')
    cuerpo += filas([f'{ig} → {l(w=190)}' for ig, _ in casos])
    e1 = ejercicio(n, '🏷️', 'Escribe qué propiedad se ha usado: <b>conmutativa</b>, <b>asociativa</b> o <b>elemento neutro</b>:', cuerpo)
    sumas = [((8, 2), 9, '+'), ((5, 5), 7, '+'), ((2, 5), 8, '×'), ((5, 2), 9, '×')]
    out = []
    for (a, b), k, op in sumas:
        g = a + b if op == '+' else a * b
        assert g == 10
        out.append(f'{a} {op} {b} {op} {k} = {c(w=46)} {op} {k} = {c(w=54)}')
    assert 6 + 4 + 3 == 13
    cuerpo = mira(f'<div class="x56-fila">6 + 4 + 3 = {c(10, 46)} + 3 = {c(13)} &nbsp;(junto primero los que dan 10)</div>')
    cuerpo += grid(out)
    e2 = ejercicio(n + 1, '🎯', 'Calcula de la forma más fácil: junta primero los dos números que dan <b>10</b> (propiedad asociativa):', cuerpo)
    return e1 + e2


def prop_f2(n):
    casos = [(3, 14), (5, 32), (6, 21), (2, 45)]
    out = []
    for a, b in casos:
        d, u = divmod(b, 10)
        assert a * (d * 10) + a * u == a * b
        out.append(f'{a} × {b} = {a} × ({c(w=40)} + {c(w=40)}) = {c(w=50)} + {c(w=50)} = {c(w=54)}')
    assert 4 * 20 + 4 * 3 == 92
    cuerpo = mira(f'<div class="x56-fila">4 × 23 = 4 × ({c(20, 40)} + {c(3, 40)}) = {c(80, 50)} + {c(12, 50)} = {c(92)}</div>')
    cuerpo += filas(out)
    e1 = ejercicio(n, '🧠', 'Descompón el segundo número y calcula con la distributiva:', cuerpo)
    assert 8 * (10 + 6) == 128
    e2 = ejercicio(n + 1, '🎬', 'Resuelve el problema:',
                   problema('En un cine hay <b>8 filas</b>. En cada fila hay <b>10 butacas rojas</b> y <b>6 butacas azules</b>. '
                            '¿Cuántas butacas hay en total?'))
    return e1 + e2


def prop_f3(n):
    casos = [(3, 29, 30), (4, 18, 20), (6, 39, 40), (2, 98, 100)]
    out = []
    for a, b, r in casos:
        assert a * r - a * (r - b) == a * b
        out.append(f'{a} × {b} = {a} × ({c(w=46)} − {c(w=40)}) = {c(w=54)} − {c(w=40)} = {c(w=54)}')
    assert 5 * 20 - 5 * 1 == 95
    cuerpo = mira(f'<div class="x56-fila">5 × 19 = 5 × ({c(20, 46)} − {c(1, 40)}) = {c(100, 54)} − {c(5, 40)} = {c(95)}</div>')
    cuerpo += filas(out)
    e1 = ejercicio(n, '🧠', 'Piensa el número redondo de al lado y calcula con la distributiva:', cuerpo)
    assert 6 * (20 - 2) == 108
    e2 = ejercicio(n + 1, '🍫', 'Resuelve el problema:',
                   problema('Una caja llena tiene <b>20 bombones</b>, pero a cada una de las <b>6 cajas</b> que hay en la '
                            'mesa le faltan <b>2 bombones</b>. ¿Cuántos bombones hay en total?'))
    return e1 + e2


def prop_f6(n):
    casos = [(7, 8, '+', 2), (4, 9, '−', 4), (9, 3, '+', 7)]
    out = []
    for a, b, op, k in casos:
        izq = a * b + a * k if op == '+' else a * b - a * k
        der = a * (b + k if op == '+' else b - k)
        assert izq == der
        out.append(f'{a} × {b} {op} {a} × {k} = {a} × {c(w=80)} = {c(w=54)}')
    assert 6 * 4 + 6 * 6 == 6 * (4 + 6) == 60
    cuerpo = mira(f'<div class="x56-fila">6 × 4 + 6 × 6 = 6 × {c("(4 + 6)", 80)} = {c(60)}</div>')
    cuerpo += filas(out)
    e1 = ejercicio(n, '🧲', 'Saca el factor común y calcula:', cuerpo)
    assert 5 * 9 + 5 * 11 == 5 * (9 + 11) == 100
    e2 = ejercicio(n + 1, '👕', 'Resuelve el problema (usa el factor común):',
                   problema('Lucía compra <b>5 camisetas</b> a <b>9 €</b> cada una y <b>5 pantalones</b> a <b>11 €</b> '
                            'cada uno. ¿Cuánto paga en total?'))
    return e1 + e2


def srd_f5(n):
    def red(x):
        x = D(x)
        assert x % 1 != D('0.5')
        return int(x.quantize(D(1), rounding='ROUND_HALF_UP'))
    casos = [('6.8', '+', '3.1'), ('15.8', '−', '7.1'), ('9.7', '+', '4.4'), ('11.6', '−', '3.3')]
    resto = []
    for a, op, b in casos:
        est = red(a) + red(b) if op == '+' else red(a) - red(b)
        ex = D(a) + D(b) if op == '+' else D(a) - D(b)
        assert abs(est - ex) < 1
        resto.append([f'{es(a)} {op} {es(b)}', '', ''])
    assert red('4.9') + red('2.2') == 7 and D('4.9') + D('2.2') == D('7.1')
    e1 = ejercicio(n, '🧩', 'Estima primero y después calcula el resultado exacto. La primera fila es el modelo:',
                   tabla(['Operación', 'Estimo (≈)', 'Exacto'], ['4,9 + 2,2', '5 + 2 = 7', '7,1'], resto))
    lib, est_, paga = D('8.95'), D('4.30'), 20
    assert lib + est_ == D('13.25') and paga - (lib + est_) == D('6.75')
    e2 = ejercicio(n + 1, '📚', 'Resuelve el problema:',
                   problema('Luis compra un libro de <b>8,95 €</b> y un estuche de <b>4,30 €</b>. Paga con un billete de '
                            '<b>20 €</b>. ¿Cuánto le han costado las dos cosas? ¿Cuánto le devuelven?'))
    return e1 + e2


# ───────────────────────── Problemas de suma y resta ─────────────────────────
def _probs(n, modelo, nuevos):
    txt, a, op, b, unidad, datos = modelo
    r = a + b if op == '+' else a - b
    assert r > 0
    cuerpo = mira(prob_hecho(txt, datos, f'{mil(a)} {op} {mil(b)} = {mil(r)}', unidad.format(mil(r))))
    out = ''
    for i, (emo, t) in enumerate(nuevos):
        out += ejercicio(n + i, emo, 'Mira el modelo y resuelve el problema nuevo:', (cuerpo if i == 0 else '') + problema(t))
    return out


def pss_f1(n):
    assert 1326 + 1158 == 2484 and 3150 - 1786 == 1364 and 2087 + 1649 == 3736
    return _probs(n, ('Un museo recibió <b>1.326</b> visitantes el sábado y <b>1.158</b> el domingo. '
                      '¿Cuántos visitantes recibió el fin de semana?', 1326, '+', 1158, 'Recibió {} visitantes.', 'sábado: 1.326<br>domingo: 1.158'),
                  [('🍅', 'En un huerto había <b>3.150</b> tomates y ya se han recogido <b>1.786</b>. '
                          '¿Cuántos tomates quedan por recoger?')])


def pss_f2(n):
    assert 13580 + 2645 == 16225 and 45120 - 37865 == 7255
    return _probs(n, ('Un pueblo tenía <b>13.580</b> habitantes y han llegado <b>2.645</b> más. '
                      '¿Cuántos habitantes tiene ahora?', 13580, '+', 2645, 'Tiene {} habitantes.', 'tenía: 13.580<br>llegan: 2.645'),
                  [('🚆', 'Un tren ha llevado <b>45.120</b> viajeros este mes y <b>37.865</b> el mes pasado. '
                          '¿Cuántos viajeros más ha llevado este mes?')])


def pss_f3(n):
    assert 412300 + 25480 == 437780 and 563215 - 278946 == 284269
    return _probs(n, ('Una ciudad tenía <b>412.300</b> habitantes y en diez años ha ganado <b>25.480</b>. '
                      '¿Cuántos habitantes tiene ahora?', 412300, '+', 25480, 'Tiene {} habitantes.', 'tenía: 412.300<br>gana: 25.480'),
                  [('💻', 'Una biblioteca digital tiene <b>563.215</b> libros y <b>278.946</b> son cuentos. '
                          '¿Cuántos libros no son cuentos?')])


def pss_f4(n):
    assert 70200 - 35618 == 34582 and 80000 - 46729 == 33271
    return _probs(n, ('Un almacén tenía <b>70.200</b> botellas y ha vendido <b>35.618</b>. '
                      '¿Cuántas botellas le quedan?', 70200, '−', 35618, 'Le quedan {} botellas.', 'tenía: 70.200<br>vende: 35.618'),
                  [('🏃', 'Para una carrera se hicieron <b>80.000</b> dorsales y ya se han repartido <b>46.729</b>. '
                          '¿Cuántos dorsales quedan por repartir?')])


_B = '4/matematicas/'
EXTRAS = {
    _B + 'numeros/fracciones-y-decimales/ficha-1.html': fyd_f1,
    _B + 'numeros/fracciones-y-decimales/ficha-2.html': fyd_f2,
    _B + 'numeros/fracciones-y-decimales/ficha-3.html': fyd_f3,
    _B + 'numeros/fracciones-y-decimales/ficha-5.html': fyd_f5,
    _B + 'numeros/las-fracciones/ficha-5.html': frac_f5,
    _B + 'numeros/las-fracciones/ficha-6.html': frac_f6,
    _B + 'numeros/los-numeros-decimales/ficha-1.html': dec_f1,
    _B + 'numeros/los-numeros-decimales/ficha-2.html': dec_f2,
    _B + 'numeros/los-numeros-decimales/ficha-3.html': dec_f3,
    _B + 'numeros/los-numeros-decimales/ficha-4.html': dec_f4,
    _B + 'numeros/numeros-hasta-el-millon/ficha-4.html': mill_f4,
    _B + 'operaciones/division-por-dos-cifras/ficha-6.html': div2_f6,
    _B + 'operaciones/multiplicacion-por-dos-y-tres-cifras/ficha-2.html': mult_f2,
    _B + 'operaciones/multiplicar-y-dividir-decimales/ficha-6.html': mdd_f6,
    _B + 'operaciones/propiedades-y-distributiva/ficha-1.html': prop_f1,
    _B + 'operaciones/propiedades-y-distributiva/ficha-2.html': prop_f2,
    _B + 'operaciones/propiedades-y-distributiva/ficha-3.html': prop_f3,
    _B + 'operaciones/propiedades-y-distributiva/ficha-6.html': prop_f6,
    _B + 'operaciones/sumar-y-restar-decimales/ficha-5.html': srd_f5,
    _B + 'problemas/problemas-suma-y-resta/ficha-1.html': pss_f1,
    _B + 'problemas/problemas-suma-y-resta/ficha-2.html': pss_f2,
    _B + 'problemas/problemas-suma-y-resta/ficha-3.html': pss_f3,
    _B + 'problemas/problemas-suma-y-resta/ficha-4.html': pss_f4,
}
