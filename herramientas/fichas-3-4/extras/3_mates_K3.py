"""Ejercicios nuevos para la última página de 29 fichas de 3º Mates (lote K3).

Mismo estilo que extras56.py: todo se calcula aquí y se comprueba con assert.
Nivel 3º: números pequeños, frases cortas, un emoji en cada enunciado, divisiones sin casita.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, mil, ejercicio, mira, problema  # noqa: E402

AZ, AZB = '#cfe3fa', '#2f6fb5'
AM, AMB = '#fde9a8', '#b7791f'
VE = '#2e7d4f'


# ───────────── ayudantes propios ─────────────
def problema_cmp(texto):
    """Problema de comparar: la columna del medio se rotula «Comparo» (no hay operación)."""
    h = problema(texto)
    assert h.count('<div>Operación</div>') == 1
    return h.replace('<div>Operación</div>', '<div>Comparo</div>')


def fr(a, b, ok=False):
    col = f'color:{VE};' if ok else ''
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;'
            f'line-height:1.1;font-weight:700;margin:0 3px;{col}"><span style="padding:0 4px 2px">{a}</span>'
            f'<span style="border-top:2px solid currentColor;align-self:stretch"></span>'
            f'<span style="padding:2px 4px 0">{b}</span></span>')


def frh(v=None):
    if v is None:
        a = b = ''
        cls = 'x56-c'
    else:
        a, b = v
        cls = 'x56-c ok'
    caja = '<span class="{}" style="min-width:40px;height:26px;line-height:24px;margin:0">{}</span>'
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:2px 3px">'
            f'{caja.format(cls, a)}<span style="border-top:2px solid #333;width:46px;margin:3px 0"></span>'
            f'{caja.format(cls, b)}</span>')


def rod(x):
    return (f'<span style="display:inline-block;border:2px solid {VE};border-radius:50%;padding:0 8px;'
            f'line-height:1.4;color:{VE};font-weight:700">{x}</span>')


def grid(items, cols=2):
    return (f'<div class="x56-grid" style="grid-template-columns:repeat({cols},1fr)">' +
            ''.join(f'<div class="x56-fila">{x}</div>' for x in items) + '</div>')


def fila(x):
    return f'<div class="x56-fila">{x}</div>'


def barra(n, k, w=34):
    """Barra partida en n trozos iguales con k coloreados."""
    r = ''.join(f'<rect x="{1 + i * w}" y="1" width="{w}" height="28" fill="{AZ if i < k else "#fff"}" '
                f'stroke="{AZB}" stroke-width="1.5"/>' for i in range(n))
    return (f'<svg width="{n * w + 2}" height="30" viewBox="0 0 {n * w + 2} 30" '
            f'style="vertical-align:middle;margin:0 6px" aria-hidden="true">{r}</svg>')


def figura(celdas, lado=26):
    """Figura hecha de cuadraditos de color (celdas = lista de (fila, columna))."""
    f = max(a for a, _ in celdas) + 1
    co = max(b for _, b in celdas) + 1
    r = ''.join(f'<rect x="{1 + b * lado}" y="{1 + a * lado}" width="{lado}" height="{lado}" fill="{AM}" '
                f'stroke="{AMB}" stroke-width="1.5"/>' for a, b in celdas)
    return (f'<svg width="{co * lado + 2}" height="{f * lado + 2}" viewBox="0 0 {co * lado + 2} {f * lado + 2}" '
            f'style="vertical-align:middle" aria-hidden="true">{r}</svg>')


def renglon():
    return '<div class="x56-l" style="display:block;width:100%;height:30px;margin:8px 0"></div>'


def tabla(cab, ok, filas):
    th = ''.join(f'<th>{x}</th>' for x in cab)
    tok = '<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in ok) + '</tr>'
    tr = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas)
    return f'<table class="x56-tab"><tr>{th}</tr>{tok}{tr}</table>'


UN = ['', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce',
      'trece', 'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte',
      'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco', 'veintiséis', 'veintisiete',
      'veintiocho', 'veintinueve']
DE = ['', '', '', 'treinta', 'cuarenta', 'cincuenta', 'sesenta', 'setenta', 'ochenta', 'noventa']
CE = ['', 'ciento', 'doscientos', 'trescientos', 'cuatrocientos', 'quinientos', 'seiscientos', 'setecientos',
      'ochocientos', 'novecientos']


def letras(n):
    assert 0 < n < 10000
    m, r = divmod(n, 1000)
    p = []
    if m:
        p.append('mil' if m == 1 else UN[m] + ' mil')
    if r == 100:
        p.append('cien')
    elif r:
        cc, d = divmod(r, 100)
        if cc:
            p.append(CE[cc])
        if d:
            p.append(UN[d] if d < 30 else DE[d // 10] + (' y ' + UN[d % 10] if d % 10 else ''))
    return ' '.join(p)


assert letras(3250) == 'tres mil doscientos cincuenta' and letras(6007) == 'seis mil siete'

DEN = {2: ('medio', 'medios'), 3: ('tercio', 'tercios'), 4: ('cuarto', 'cuartos'), 5: ('quinto', 'quintos'),
       6: ('sexto', 'sextos'), 7: ('séptimo', 'séptimos'), 8: ('octavo', 'octavos'), 9: ('noveno', 'novenos'),
       10: ('décimo', 'décimos')}


def leer(a, b):
    return ('un ' + DEN[b][0]) if a == 1 else (UN[a] + ' ' + DEN[b][1])


assert leer(3, 4) == 'tres cuartos' and leer(1, 8) == 'un octavo'


def cifras(n):
    return [int(x) for x in f'{n:04d}']


# ───────────────────────── Medida · superficie ─────────────────────────
def sup_f5(n):
    figs = {
        'mod': [(0, 0), (0, 1), (0, 2), (1, 0)],
        'a': [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)],
        'b': [(0, 1), (1, 0), (1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (2, 4), (0, 2), (3, 2)],
        'c': [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 3), (2, 0), (2, 3), (3, 0), (3, 1), (3, 2), (3, 3)],
    }
    for k, v in figs.items():
        assert len(set(v)) == len(v)
    cnt = {k: len(v) for k, v in figs.items()}
    assert cnt == {'mod': 4, 'a': 9, 'b': 11, 'c': 12}
    # ninguna superficie repite las de la ficha (5, 6, 7, 8, 9 = 5 + 4, 10)
    cuerpo = mira(fila(f'{figura(figs["mod"], 20)} &nbsp; Tiene {c(4, 44)} cuadraditos'))
    cuerpo += ('<div style="display:flex;justify-content:space-around;align-items:flex-end;gap:20px;margin-top:6px">' +
               ''.join(f'<div style="text-align:center"><div style="font-weight:700;margin-bottom:4px">{k})</div>'
                       f'{figura(figs[k], 20)}<div class="x56-fila">Tiene {c(w=44)} cuadraditos</div></div>'
                       for k in 'abc') + '</div>')
    e1 = ejercicio(n, '🔍', 'Cuenta los cuadraditos. ¿Qué superficie tiene cada figura?', cuerpo)
    pares = [([(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)], [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0)]),
             ([(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)], [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (3, 1), (4, 1)]),
             ([(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4)], [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1)])]
    sols = []
    for a, b in pares:
        assert len(a) != len(b)
        sols.append('A' if len(a) > len(b) else 'B')
    assert [len(x) for p in pares for x in p] == [6, 5, 6, 7, 7, 8] and sols == ['A', 'B', 'B']
    m = pares[0]
    cuerpo = mira(fila(f'A {figura(m[0], 18)} &nbsp;&nbsp; B {figura(m[1], 18)} &nbsp; → Ocupa más la {rod("A")}'))
    cuerpo += ('<div style="display:flex;justify-content:space-around;align-items:center;gap:20px;margin-top:6px">' +
               ''.join(f'<div class="x56-fila">A {figura(a, 18)} &nbsp; B {figura(b, 18)}</div>' for a, b in pares[1:]) +
               '</div>')
    e2 = ejercicio(n + 1, '🎯', '¿Qué figura ocupa <b>más superficie</b>? Rodea A o B:', cuerpo)
    return e1 + e2


def ab_fila(a, b):
    return f'<div class="x56-fila">A {figura(a, 22)} &nbsp; B {figura(b, 22)} &nbsp; → &nbsp; <b>A</b> &nbsp; <b>B</b></div>'


# ───────────────────────── Comparar y ordenar ─────────────────────────
def comp_f1(n):
    mod = [3215, 3152, 3521]
    assert sorted(mod) == [3152, 3215, 3521]
    grupos = [[6408, 6840, 6084], [2971, 2917, 2719], [8035, 8350, 8305]]
    for g in grupos:
        assert len(set(g)) == 3 and sorted(g) != g
    cuerpo = mira(fila(' · '.join(mil(x) for x in mod) + ' → ' +
                       ' &lt; '.join(l(mil(x), 80) for x in sorted(mod))))
    cuerpo += ''.join(fila(' · '.join(mil(x) for x in g) + ' → ' + ' &lt; '.join(l(w=90) for _ in g)) for g in grupos)
    e1 = ejercicio(n, '📏', 'Ordena de <b>menor a mayor</b>:', cuerpo)
    huecos = [(5309, 5311), (7998, 8000), (6089, 6091), (1199, 1201)]
    for a, b in huecos:
        assert b - a == 2
    assert 2700 - 2699 == 1
    cuerpo = mira(fila(f'2.699 &lt; {c("2.700", 80)} &lt; 2.701'))
    cuerpo += grid([f'{mil(a)} &lt; {c(w=90)} &lt; {mil(b)}' for a, b in huecos])
    e2 = ejercicio(n + 1, '🧩', 'Escribe el número que va justo <b>en medio</b>:', cuerpo)
    return e1 + e2


# ───────────────────────── Fracciones ─────────────────────────
def fra_f1(n):
    items = [(3, 8), (4, 9)]
    usadas = {(1, 4), (2, 3), (5, 6), (1, 2), (3, 4), (2, 5), (1, 3), (1, 5), (3, 5)}
    assert not usadas & set(items) and (2, 7) not in usadas
    def f(a, b, ok=False):
        if ok:
            return fila(f'{barra(b, a, 26)} Partes iguales: {c(b, 40)} · Coloreadas: {c(a, 40)} → {frh((a, b))}')
        return fila(f'{barra(b, a, 26)} Partes iguales: {c(w=40)} · Coloreadas: {c(w=40)} → {frh()}')
    cuerpo = mira(f(2, 7, True)) + ''.join(f(a, b) for a, b in items)
    e1 = ejercicio(n, '🍫', 'Cuenta las partes y escribe la fracción <b>coloreada</b>:', cuerpo)
    sin = [(5, 1), (10, 7)]
    res = [(b - k, b) for b, k in sin]
    assert res == [(4, 5), (3, 10)] and not usadas & set(res)
    assert (7 - 3, 7) == (4, 7)
    cuerpo = mira(fila(f'{barra(7, 3, 26)} → sin colorear: {frh((4, 7))}'))
    cuerpo += ''.join(fila(f'{barra(b, k, 26)} → sin colorear: {frh()}') for b, k in sin)
    e2 = ejercicio(n + 1, '🎨', 'Ahora fíjate en la parte <b>SIN colorear</b>. ¿Qué fracción es?', cuerpo)
    return e1 + e2


def fra_f2(n):
    usadas = {(1, 2), (3, 4), (2, 5), (4, 6), (1, 8), (5, 10), (3, 5), (1, 3), (2, 7), (4, 9), (6, 8), (1, 4),
              (2, 3), (5, 6), (1, 10), (4, 5), (2, 6)}
    mod = (3, 7)
    tab = [((5, 9), True), ((7, 8), False), ((1, 9), False)]
    assert mod not in usadas and not usadas & {t for t, _ in tab}
    filas = []
    for (a, b), dada in tab:
        filas.append([fr(a, b), ''] if dada else ['', leer(a, b)])
    t = tabla(['Fracción', 'Se lee'], [fr(*mod, ok=True), leer(*mod)], filas)
    t = t.replace('<td></td>', '<td style="min-width:240px;height:40px"></td>')
    e1 = ejercicio(n, '📝', 'Completa la tabla. La fila verde es el modelo:', t)
    bars = [(3, 6), (7, 10)]
    assert not usadas & set(bars) and (2, 9) not in usadas and not set(bars) & {t for t, _ in tab}
    cuerpo = mira(fila(f'{barra(9, 2)} → {frh((2, 9))} se lee {l(leer(2, 9), 170)}'))
    cuerpo += ''.join(fila(f'{barra(b, a)} → {frh()} se lee {l(w=170)}') for a, b in bars)
    e2 = ejercicio(n + 1, '🍫', 'Escribe la fracción coloreada y cómo se lee:', cuerpo)
    return e1 + e2


def fra_f4(n):
    usadas = {(2, 8), (2, 6), (2, 10), (2, 4), (3, 9), (3, 6), (4, 8), (4, 12), (2, 14), (3, 12)}
    items = [(2, 16), (3, 15), (4, 24), (5, 10), (3, 18), (4, 16)]
    for d, t in items:
        assert t % d == 0 and (d, t) not in usadas
    assert 15 // 5 == 3
    cuerpo = mira(fila(f'{fr(1, 5)} de 15 → 15 : {c(5, 40)} = {c(3, 40)}'))
    cuerpo += grid([f'{fr(1, d)} de {t} → {t} : {c(w=40)} = {c(w=40)}' for d, t in items])
    e1 = ejercicio(n, '🍬', 'Calcula la fracción de cada cantidad. Reparte entre el denominador:', cuerpo)
    assert 20 // 4 == 5 and (4, 20) not in items
    e2 = ejercicio(n + 1, '🃏', 'Resuelve el problema:',
                   problema('Ana tiene <b>20 cromos</b>. Regala ' + fr(1, 4) + ' a su hermano. '
                            '¿Cuántos cromos regala?'))
    return e1 + e2


def fra_f5(n):
    mod = [2, 4, 1]
    assert sorted(mod, reverse=True) == [4, 2, 1]
    filas = [([3, 6, 1, 4], 8), ([9, 2, 5, 3], 10)]
    for nums, d in filas:
        assert len(set(nums)) == 4 and max(nums) < d
    cuerpo = mira(fila(' · '.join(fr(a, 5) for a in mod) + ' → ' +
                       ' &gt; '.join(fr(a, 5, True) for a in sorted(mod, reverse=True))))
    cuerpo += ''.join(fila(' · '.join(fr(a, d) for a in nums) + ' → ' + ' &gt; '.join(frh() for _ in nums))
                      for nums, d in filas)
    e1 = ejercicio(n, '📉', 'Ordena de <b>MAYOR a MENOR</b>:', cuerpo)
    assert 5 > 3
    e2 = ejercicio(n + 1, '🍕', 'Resuelve el problema:',
                   problema_cmp('Marta se come ' + fr(3, 8) + ' de una pizza. Leo se come ' + fr(5, 8) +
                            ' de otra pizza igual. ¿Quién come más pizza?'))
    return e1 + e2


def fra_f6(n):
    items = [(2, 6), (7, 10), (1, 8), (3, 7)]
    usadas = {(1, 4), (3, 4), (5, 6), (1, 3), (2, 4), (3, 5), (4, 6), (1, 2), (2, 5), (6, 8), (4, 5), (2, 3),
              (7, 8), (5, 8), (1, 6), (3, 7), (5, 5)}
    items = [(2, 6), (7, 10), (1, 8), (2, 9)]
    assert not usadas & set(items) and (4, 9) not in usadas
    cuerpo = mira(fila(f'cuatro novenos → {frh((4, 9))}'))
    cuerpo += grid([f'{leer(a, b)} → {frh()}' for a, b in items], 4)
    e1 = ejercicio(n, '✍️', 'Escribe con números:', cuerpo)
    cant = [(3, 21), (5, 20), (2, 12), (4, 28)]
    for d, t in cant:
        assert t % d == 0
    assert 18 // 2 == 9
    cuerpo = mira(fila(f'{fr(1, 2)} de 18 = {c(9, 40)} &nbsp;(18 : 2 = 9)'))
    cuerpo += grid([f'{fr(1, d)} de {t} = {c(w=40)}' for d, t in cant], 4)
    e2 = ejercicio(n + 1, '🍬', 'Calcula la fracción de cada cantidad:', cuerpo)
    return e1 + e2


# ───────────────────────── Números hasta 10.000 ─────────────────────────
def n10_f2(n):
    mod = 2618
    usados = {2345, 4070, 6500, 8009, 3210, 5800, 7004, 9990, 1500, 1050, 1005, 1550, 6302, 4085, 9110,
              4000, 3250, 6007, 5080}
    filas = [(7450, 'c'), (8091, 'l'), (3906, 'c'), (5702, 'l')]
    assert mod not in usados and not usados & {x for x, _ in filas}
    assert letras(8091) == 'ocho mil noventa y uno' and letras(5702) == 'cinco mil setecientos dos'
    cab = ['Con cifras', 'Con letra']
    tf = [[mil(x), ''] if k == 'c' else ['', letras(x)] for x, k in filas]
    t = tabla(cab, [mil(mod), letras(mod)], tf)
    t = t.replace('<td></td>', '<td style="min-width:110px;height:44px"></td>', 99)
    t = t.replace('<th>Con letra</th>', '<th style="min-width:380px">Con letra</th>')
    e1 = ejercicio(n, '📝', 'Completa la tabla. La fila verde es el modelo:', t)
    opc = [('seis mil ocho', [6800, 6080, 6008]), ('dos mil cuatrocientos', [2400, 2040, 2004]),
           ('nueve mil treinta', [9300, 9030, 9003])]
    for txt, ops in opc:
        assert sum(letras(x) == txt for x in ops) == 1
    assert letras(4060) == 'cuatro mil sesenta'
    cuerpo = mira(fila(f'cuatro mil sesenta → 4.600 &nbsp; {rod("4.060")} &nbsp; 4.006'))
    cuerpo += ''.join(fila(f'{txt} → ' + ' &nbsp;&nbsp; '.join(mil(x) for x in ops)) for txt, ops in opc)
    e2 = ejercicio(n + 1, '🔍', 'Rodea el número que se lee así:', cuerpo)
    return e1 + e2


ORD = {'UM': 1000, 'C': 100, 'D': 10, 'U': 1}


def n10_f3(n):
    mod = [(4, 'U'), (2, 'UM'), (9, 'D'), (1, 'C')]
    assert sum(a * ORD[o] for a, o in mod) == 2194
    items = [[(5, 'D'), (3, 'UM'), (8, 'U'), (6, 'C')], [(7, 'C'), (2, 'U'), (9, 'UM')],
             [(1, 'U'), (4, 'D'), (5, 'UM')], [(8, 'UM'), (3, 'D')]]
    sols = [sum(a * ORD[o] for a, o in it) for it in items]
    assert sols == [3658, 9702, 5041, 8030]
    txt = lambda it: ' + '.join(f'{a} {o}' for a, o in it)
    cuerpo = mira(fila(f'{txt(mod)} = {c("2.194", 90)}'))
    cuerpo += grid([f'{txt(it)} = {c(w=90)}' for it in items], 1)
    e1 = ejercicio(n, '🧩', '¡Las piezas están desordenadas! Escribe el número que forman:', cuerpo)
    assert 2 * 1000 + 5 * 100 + 7 == 2507
    e2 = ejercicio(n + 1, '🏫', 'Resuelve el problema:',
                   problema('En el cole han juntado <b>2 cajas de 1.000 tapones</b>, <b>5 bolsas de 100 tapones</b> '
                            'y <b>7 tapones sueltos</b>. ¿Cuántos tapones tienen?'))
    return e1 + e2


def n10_f4(n):
    assert 4999 + 1 == 5000
    adiv = [('Soy el número que va justo <b>antes</b> de 6.000.', 5999),
            ('Tengo 3 UM y todas mis demás cifras son 0.', 3000),
            ('Soy <b>10 más</b> que 7.290.', 7290 + 10),
            ('Soy <b>100 menos</b> que 9.050.', 9050 - 100)]
    assert [s for _, s in adiv] == [5999, 3000, 7300, 8950]
    cuerpo = mira(fila(f'Soy el número que va justo <b>después</b> de 4.999. → {c("5.000", 80)}'))
    cuerpo += ''.join(fila(f'{t} → {c(w=90)}') for t, _ in adiv)
    e1 = ejercicio(n, '🕵️', 'Adivina el número:', cuerpo)

    def desc(x):
        return ' + '.join(mil(v) for v in (d * p for d, p in zip(cifras(x), [1000, 100, 10, 1])) if v)
    casos = [(4703, ['4.000 + 70 + 3', '4.000 + 700 + 3', '4.000 + 700 + 30']),
             (9060, ['9.000 + 600', '9.000 + 6', '9.000 + 60']),
             (2009, ['2.000 + 9', '2.000 + 90', '2.000 + 900'])]
    for x, ops in casos:
        assert sum(o == desc(x) for o in ops) == 1
    assert desc(6080) == '6.000 + 80'
    cuerpo = mira(fila(f'6.080 → 6.000 + 800 &nbsp; {rod("6.000 + 80")}'))
    cuerpo += ''.join(fila(f'{mil(x)} → ' + ' &nbsp;&nbsp; '.join(ops)) for x, ops in casos)
    e2 = ejercicio(n + 1, '🎯', 'Rodea la descomposición correcta (¡cuidado con los ceros!):', cuerpo)
    return e1 + e2


def n10_f6(n):
    series = [(9000, 1000), (6040, 10), (3100, 100), (4002, 1)]
    filas = []
    for a, p in series:
        s = [a - p * i for i in range(4)]
        assert s[-1] > 0
        filas.append((p, s))
    assert [s[2:] for _, s in filas] == [[7000, 6000], [6020, 6010], [2900, 2800], [4000, 3999]]
    nom = {1000: '1.000 en 1.000', 100: '100 en 100', 10: '10 en 10', 1: '1 en 1'}
    cuerpo = mira(fila(f'De 100 en 100 hacia atrás: 5.300, 5.200, {c("5.100", 80)}, {c("5.000", 80)}'))
    cuerpo += ''.join(fila(f'De {nom[p]}: {mil(s[0])}, {mil(s[1])}, {c(w=90)}, {c(w=90)}') for p, s in filas)
    e1 = ejercicio(n, '⏪', 'Completa las series <b>hacia atrás</b>:', cuerpo)
    assert 3480 > 3408
    e2 = ejercicio(n + 1, '📚', 'Resuelve el problema:',
                   problema_cmp('La biblioteca del barrio tiene <b>3.480 libros</b> y la del cole tiene <b>3.408 libros</b>. '
                            '¿Cuál tiene más libros?'))
    return e1 + e2


# ───────────────────────── Valor posicional ─────────────────────────
def val(x, pos):
    return cifras(x)[pos] * [1000, 100, 10, 1][pos]


def vp_f1(n):
    def numero(pares):
        return sum(v for _, v in pares)
    mod = [(7, 70), (4, 4000), (1, 100), (3, 3)]
    assert numero(mod) == 4173
    items = [[(8, 800), (3, 3000), (6, 6), (2, 20)], [(1, 1), (9, 9000), (5, 50), (4, 400)],
             [(6, 60), (2, 200), (7, 7000), (8, 8)]]
    sols = [numero(p) for p in items]
    assert sols == [3826, 9451, 7268]
    for p in items + [mod]:
        for d, v in p:
            assert str(v).startswith(str(d)) and set(str(v)[1:]) <= {'0'}
    txt = lambda p: ', '.join(f'el {d} vale {mil(v)}' for d, v in p)
    cuerpo = mira(fila(f'{txt(mod)} → {c("4.173", 80)}'))
    cuerpo += ''.join(fila(f'{txt(p)} → {c(w=90)}') for p in items)
    e1 = ejercicio(n, '🧩', '¿Qué número es? Escríbelo:', cuerpo)
    casos = [(4, 400, [4125, 1425, 2154]), (9, 9000, [1497, 9135, 3590]), (5, 5, [5130, 1453, 2315])]
    for d, v, ops in casos:
        hits = [x for x in ops for p in range(4) if cifras(x)[p] == d and val(x, p) == v]
        assert len(hits) == 1
        assert all(cifras(x).count(d) == 1 for x in ops)
    m = [7234, 2374, 3427]
    assert [x for x in m if val(x, 2) == 70] == [2374]
    cuerpo = mira(fila(f'el 7 vale 70 → 7.234 &nbsp; {rod("2.374")} &nbsp; 3.427'))
    cuerpo += ''.join(fila(f'el {d} vale {mil(v)} → ' + ' &nbsp;&nbsp; '.join(mil(x) for x in ops))
                      for d, v, ops in casos)
    e2 = ejercicio(n + 1, '🔍', 'Rodea el número en el que la cifra vale lo que se dice:', cuerpo)
    return e1 + e2


def vp_f2(n):
    NOM = ['unidades de millar', 'centenas', 'decenas', 'unidades']
    mod = (4372, 2)
    assert cifras(4372)[2] == 7 and val(4372, 2) == 70
    items = [(2581, 1), (6049, 2), (9736, 0), (1854, 3)]
    usados = {7321, 5480, 2964, 8170, 4903, 6582, 5873, 2406, 9140, 3628, 4736, 8250, 1694, 5318,
              3500, 2080, 7001, 6420, 9300}
    assert not usados & {x for x, _ in items} and mod[0] not in usados
    cuerpo = mira(fila(f'En <b>4.372</b>, las <b>decenas</b>: cifra {c(7, 44)} · valor {c(70, 70)}'))
    cuerpo += ''.join(fila(f'En <b>{mil(x)}</b>, las <b>{NOM[p]}</b>: cifra {c(w=44)} · valor {c(w=80)}')
                      for x, p in items)
    e1 = ejercicio(n, '🔢', 'Escribe la <b>cifra</b> y su <b>valor</b>:', cuerpo)

    def mm(ds):
        s = sorted(ds, reverse=True)
        return int(''.join(map(str, s))), int(''.join(map(str, sorted(ds))))
    assert mm([2, 7, 4, 9]) == (9742, 2479)
    items = [[3, 8, 1, 5], [6, 9, 4, 2]]
    assert [mm(d) for d in items] == [(8531, 1358), (9642, 2469)]
    cuerpo = mira(fila(f'Con 2, 7, 4, 9 → mayor: {c("9.742", 80)} · menor: {c("2.479", 80)}'))
    cuerpo += ''.join(fila(f'Con {", ".join(map(str, d))} → mayor: {c(w=90)} · menor: {c(w=90)}') for d in items)
    e2 = ejercicio(n + 1, '🃏', 'Usa las cuatro cifras una vez para formar el número <b>mayor</b> y el <b>menor</b>:', cuerpo)
    return e1 + e2


def vp_f3(n):
    mod = [2, 300, 6000, 80]
    assert sum(mod) == 6382
    items = [[50, 8, 900, 4000], [700, 3000, 1], [60, 9000, 400], [3, 2000, 90]]
    assert [sum(i) for i in items] == [4958, 3701, 9460, 2093]
    txt = lambda it: ' + '.join(mil(x) for x in it)
    cuerpo = mira(fila(f'{txt(mod)} = {c("6.382", 80)}'))
    cuerpo += grid([f'{txt(it)} = {c(w=90)}' for it in items])
    e1 = ejercicio(n, '🧩', '¡Los sumandos están desordenados! Escribe el número:', cuerpo)
    assert 5 * 1000 + 3 * 10 + 8 == 5038
    e2 = ejercicio(n + 1, '🧱', 'Resuelve el problema:',
                   problema('Para hacer un castillo usamos <b>5 cajas de 1.000 piezas</b>, <b>3 bolsas de 10 piezas</b> '
                            'y <b>8 piezas sueltas</b>. ¿Cuántas piezas usamos?'))
    return e1 + e2


def vp_f4(n):
    P = {1000: '1.000', 100: '100', 10: '10', 1: '1'}
    mod = [(3, 1), (8, 100), (1, 1000), (6, 10)]
    assert sum(a * p for a, p in mod) == 1863
    items = [[(9, 100), (1, 10), (4, 1000), (6, 1)], [(2, 1), (5, 1000), (3, 100)], [(7, 10), (6, 1000), (8, 1)]]
    assert [sum(a * p for a, p in it) for it in items] == [4916, 5302, 6078]
    txt = lambda it: ' + '.join(f'{a}×{P[p]}' for a, p in it)
    cuerpo = mira(fila(f'{txt(mod)} = {c("1.863", 80)}'))
    cuerpo += ''.join(fila(f'{txt(it)} = {c(w=90)}') for it in items)
    e1 = ejercicio(n, '🔀', '¡Están desordenados! Escribe el número:', cuerpo)
    x = 6152
    assert sum(d * p for d, p in zip(cifras(x), [1000, 100, 10, 1])) == x
    def cajas(ok=None):
        v = cifras(ok) if ok else [None] * 4
        return ' + '.join(f'{c(v[i], 34)}×{P[p]}' for i, p in enumerate([1000, 100, 10, 1]))
    def sumas(ok=None):
        v = [d * p for d, p in zip(cifras(ok), [1000, 100, 10, 1])] if ok else [None] * 4
        return ' + '.join(c(mil(a) if a is not None else None, 66) for a in v)
    items2 = [3874, 8209]
    for y in items2:
        assert y not in (2473, 5816, 7250, 4609, 3582, 7406, 4836, 7192, 5748, 3960)
    cuerpo = mira(fila(f'<b>6.152</b> = {cajas(6152)}') + fila(f'<b>6.152</b> = {sumas(6152)}'))
    cuerpo += ''.join(fila(f'<b>{mil(y)}</b> = {cajas()}') + fila(f'<b>{mil(y)}</b> = {sumas()}') for y in items2)
    e2 = ejercicio(n + 1, '✌️', 'Descompón de las <b>dos formas</b>: con productos y con sumas:', cuerpo)
    return e1 + e2


def vp_f5(n):
    assert 7000 + 40 == 7040
    items = [[5000, 8], [9000, 70], [4000, 600, 3], [1000, 200, 50]]
    assert [sum(i) for i in items] == [5008, 9070, 4603, 1250]
    cuerpo = mira(fila(f'7.000 + 40 = {c("7.040", 80)}'))
    cuerpo += grid([' + '.join(mil(x) for x in it) + f' = {c(w=90)}' for it in items])
    e1 = ejercicio(n, '🧩', 'Escribe el número. ¡No olvides los ceros!', cuerpo)
    NOM = {1: 'centenas', 2: 'decenas', 3: 'unidades'}
    casos = [(3, [6710, 6071, 6107]), (1, [8093, 8930, 8390]), (2, [2405, 2450, 2045])]
    for p, ops in casos:
        assert sum(cifras(x)[p] == 0 for x in ops) == 1 and all(cifras(x).count(0) == 1 for x in ops)
    assert [x for x in [4508, 4058, 4580] if cifras(x)[2] == 0] == [4508]
    cuerpo = mira(fila(f'El 0 en las <b>decenas</b> → {rod("4.508")} &nbsp; 4.058 &nbsp; 4.580'))
    cuerpo += ''.join(fila(f'El 0 en las <b>{NOM[p]}</b> → ' + ' &nbsp;&nbsp; '.join(mil(x) for x in ops))
                      for p, ops in casos)
    e2 = ejercicio(n + 1, '🔍', 'Rodea el número que tiene el 0 donde se dice:', cuerpo)
    return e1 + e2


# ───────────────────────── División ─────────────────────────
def cyr(a, b):
    return divmod(a, b)


def dpu_f6(n):
    assert cyr(23, 5) == (4, 3)
    items = [(38, 6), (47, 5), (31, 7), (55, 8)]
    sols = [cyr(a, b) for a, b in items]
    assert sols == [(6, 2), (9, 2), (4, 3), (6, 7)] and all(r < b and r > 0 for (q, r), (a, b) in zip(sols, items))
    cuerpo = mira(fila(f'23 ÷ 5 = {c(4, 40)} y sobran {c(3, 40)} &nbsp;(5 × 4 = 20; 23 − 20 = 3)'))
    cuerpo += grid([f'{a} ÷ {b} = {c(w=40)} y sobran {c(w=40)}' for a, b in items])
    e1 = ejercicio(n, '🧠', 'Calcula con las tablas el cociente y el resto:', cuerpo)
    assert 65 % 5 == 0 and 65 // 5 == 13
    e2 = ejercicio(n + 1, '🌷', 'Resuelve el problema:',
                   problema('En el jardín plantamos <b>65 flores</b> en <b>5 filas</b> iguales. '
                            '¿Cuántas flores hay en cada fila?'))
    return e1 + e2


def platos(total, k, emo, ok=None):
    assert total % k == 0
    cada = total // k
    pl = ''.join(f'<span style="display:inline-block;border:1.5px solid {AMB};background:{AM};border-radius:12px;'
                 f'padding:2px 5px;margin:0 4px;font-size:14px;line-height:1.3;max-width:{min(cada, 6) * 19 + 12}px;'
                 f'vertical-align:middle">{emo * cada}</span>' for _ in range(k))
    if ok:
        res = f'{c(total, 40)} ÷ {c(k, 40)} = {c(cada, 40)}'
    else:
        res = f'{c(w=40)} ÷ {c(w=40)} = {c(w=40)}'
    return fila(f'{pl} &nbsp; → &nbsp; {res}')


def dcr_f1(n):
    usadas = {(8, 2), (9, 3), (10, 5), (12, 3), (8, 4), (10, 2), (15, 3), (12, 4), (20, 5), (14, 2), (18, 3), (6, 2)}
    items = [(6, 3, '🍓'), (15, 5, '🍪'), (12, 2, '🍬')]
    assert (16, 4) not in usadas and not usadas & {(a, b) for a, b, _ in items}
    cuerpo = mira(platos(16, 4, '🍎', True)) + ''.join(platos(a, b, e) for a, b, e in items)
    e1 = ejercicio(n, '🍽️', 'Mira cómo se ha repartido y escribe la división:', cuerpo)
    assert 21 % 3 == 0 and 21 // 3 == 7 and (21, 3) not in usadas
    e2 = ejercicio(n + 1, '🎈', 'Resuelve el problema:',
                   problema('Hay <b>21 globos</b> para repartir entre <b>3 niños</b> por igual. '
                            '¿Cuántos globos le tocan a cada niño?'))
    return e1 + e2


def grupos(total, g, emo, ok=False):
    assert total % g == 0
    if ok:
        dib = ''.join(f'<span style="display:inline-block;border:2px solid {VE};border-radius:14px;padding:0 4px;'
                      f'margin:0 3px;font-size:14px">{emo * g}</span>' for _ in range(total // g))
        res = f'{total} ÷ {g} = {c(total // g, 40)} grupos'
    else:
        dib = f'<span style="font-size:14px;letter-spacing:0">{emo * total}</span>'
        res = f'{total} ÷ {g} = {c(w=40)} grupos'
    return fila(f'Grupos de <b>{g}</b>: {dib} → {res}')


def dcr_f2(n):
    usadas = {(8, 2), (15, 5), (12, 4), (10, 2), (12, 3), (14, 2), (16, 4), (20, 5), (18, 2), (21, 3), (24, 4),
              (18, 3), (10, 5)}
    items = [(9, 3, '⭐'), (12, 2, '🍪'), (16, 8, '🐟')]
    assert (12, 6) not in usadas and not usadas & {(a, b) for a, b, _ in items}
    cuerpo = mira(grupos(12, 6, '🌸', True)) + ''.join(grupos(a, b, e) for a, b, e in items)
    e1 = ejercicio(n, '⭕', 'Rodea grupos iguales y escribe cuántos salen:', cuerpo)
    assert 30 // 6 == 5 and 30 % 6 == 0 and (30, 6) not in usadas
    e2 = ejercicio(n + 1, '🥚', 'Resuelve el problema:',
                   problema('Tengo <b>30 huevos</b> y los pongo en hueveras de <b>6</b>. ¿Cuántas hueveras lleno?'))
    return e1 + e2


def dcr_f3(n):
    usadas = {(10, 2), (10, 5), (12, 3), (12, 4), (20, 4), (20, 5), (18, 3), (24, 4), (35, 5), (16, 2), (28, 4),
              (30, 5), (27, 3), (40, 5), (18, 2), (32, 4), (35, 5), (16, 8), (21, 7), (24, 6), (14, 2), (14, 7)}
    mod = (3, 8)
    items = [(2, 6), (4, 9), (5, 9)]
    for a, b in [mod] + items:
        p = a * b
        assert (p, a) not in usadas and (p, b) not in usadas
    def f(a, b, ok=False):
        p = a * b
        if ok:
            return fila(f'{a} × {b} = {p} → {c(p, 40)} ÷ {c(a, 34)} = {c(b, 34)} &nbsp;·&nbsp; '
                        f'{c(p, 40)} ÷ {c(b, 34)} = {c(a, 34)}')
        return fila(f'{a} × {b} = {p} → {c(w=40)} ÷ {c(w=34)} = {c(w=34)} &nbsp;·&nbsp; '
                    f'{c(w=40)} ÷ {c(w=34)} = {c(w=34)}')
    cuerpo = mira(f(*mod, ok=True)) + ''.join(f(a, b) for a, b in items)
    e1 = ejercicio(n, '👨‍👩‍👧', 'Escribe las <b>dos divisiones</b> que salen de cada multiplicación:', cuerpo)
    assert 25 // 5 == 5 and (25, 5) not in usadas
    e2 = ejercicio(n + 1, '🍬', 'Resuelve el problema:',
                   problema('Tengo <b>25 caramelos</b> y los meto en <b>5 bolsas</b> iguales. '
                            '¿Cuántos caramelos van en cada bolsa?'))
    return e1 + e2


def dcr_f4(n):
    usadas = {(18, 6), (24, 4), (12, 3), (20, 4), (30, 6), (28, 7), (16, 2), (25, 5), (36, 6), (24, 3), (18, 3),
              (45, 5), (24, 6), (15, 3), (35, 5)}
    mod = (42, 7)
    items = [(27, 3), (32, 8), (14, 7), (48, 6)]
    assert mod not in usadas and not usadas & set(items)
    for a, b in [mod] + items:
        assert a % b == 0
    cab = ['División', 'Cociente', 'Prueba']
    ok = ['42 ÷ 7', '6', '6 × 7 = 42']
    filas = [[f'{a} ÷ {b}', '', f'{c(w=40)} × {b} = {a}'] for a, b in items]
    e1 = ejercicio(n, '🧪', 'Calcula el cociente y haz la prueba. La fila verde es el modelo:', tabla(cab, ok, filas))
    casos = [(30, 5, 6), (16, 4, 5), (18, 9, 2), (35, 7, 4)]
    res = [q * b == a for a, b, q in casos]
    assert res == [True, False, True, False]
    assert 6 * 3 != 21
    for a, b, q in casos:
        assert (a, b) not in usadas
    cuerpo = mira(fila(f'21 ÷ 3 = 6 → prueba: 6 × 3 = 18 → {rod("✗")} (no es 21)'))
    cuerpo += grid([f'{a} ÷ {b} = {q} → prueba: {c(w=40)} → ✓ &nbsp; ✗' for a, b, q in casos])
    e2 = ejercicio(n + 1, '🔎', 'Haz la prueba y rodea ✓ si está bien o ✗ si está mal:', cuerpo)
    return e1 + e2


def dcr_f6(n):
    usadas = {(13, 2), (17, 3), (23, 4), (19, 5), (15, 4)}
    assert cyr(26, 3) == (8, 2)
    items = [(22, 5), (29, 6), (15, 2), (31, 4)]
    assert not usadas & set(items)
    assert [cyr(a, b) for a, b in items] == [(4, 2), (4, 5), (7, 1), (7, 3)]
    cuerpo = mira(fila(f'26 ÷ 3 = {c(8, 40)} y resto {c(2, 40)} &nbsp;(3 × 8 = 24; 26 − 24 = 2)'))
    cuerpo += grid([f'{a} ÷ {b} = {c(w=40)} y resto {c(w=40)}' for a, b in items])
    e1 = ejercicio(n, '🧠', 'Completa el cociente y el resto:', cuerpo)
    assert cyr(27, 4) == (6, 3)
    e2 = ejercicio(n + 1, '🐟', 'Resuelve el problema:',
                   problema('Hay <b>27 peces</b> para repartir en <b>4 peceras</b> iguales. '
                            '¿Cuántos peces van en cada pecera y cuántos sobran?'))
    return e1 + e2


# ───────────────────────── Multiplicación por dos cifras ─────────────────────────
def renglones(a, b, ok=False):
    u, d = b % 10, b // 10
    r1, r2 = a * u, a * d * 10
    assert r1 + r2 == a * b
    if ok:
        return fila(f'<b>{a} × {b}</b> → {a} × {u} = {c(mil(r1), 70)} · {a} × {d * 10} = {c(mil(r2), 80)} · '
                    f'total {c(mil(a * b), 80)}')
    return fila(f'<b>{a} × {b}</b> → {a} × {u} = {c(w=80)} · {a} × {d * 10} = {c(w=90)} · total {c(w=90)}')


def sin_llevar(a, b):
    u, d = b % 10, b // 10
    r1, r2 = a * u, a * d
    ok = all(int(x) * u < 10 for x in str(a)) and all(int(x) * d < 10 for x in str(a))
    s = str(r1).zfill(5)
    t = str(r2 * 10).zfill(5)
    return ok and all(int(x) + int(y) < 10 for x, y in zip(s, t))


def m2_f1(n):
    usadas = {(21, 13), (12, 14), (13, 11), (32, 11), (11, 15), (21, 14), (31, 12), (23, 11), (41, 12), (12, 13),
              (23, 12)}
    mod = (13, 13)
    items = [(21, 22), (33, 12), (43, 11), (24, 12)]
    # resultados distintos entre sí (antes 21×22 y 42×11 daban los dos 462)
    assert len({x * y for x, y in items}) == len(items)
    assert mod not in usadas and not usadas & set(items)
    for a, b in [mod] + items:
        assert sin_llevar(a, b), (a, b)
    cuerpo = mira(renglones(*mod, ok=True)) + ''.join(renglones(a, b) for a, b in items)
    e1 = ejercicio(n, '🧮', 'Multiplica por partes: primero por las unidades, luego por las decenas, y suma:', cuerpo)
    assert sin_llevar(32, 12) and 32 * 12 == 384 and (32, 12) not in usadas
    e2 = ejercicio(n + 1, '🎭', 'Resuelve el problema:',
                   problema('En cada fila del teatro hay <b>32 butacas</b>. El teatro tiene <b>12 filas</b>. '
                            '¿Cuántas butacas hay en total?'))
    return e1 + e2


def m2_f2(n):
    usadas = {(47, 23), (36, 25), (58, 14), (27, 35), (64, 23), (45, 26), (38, 24), (53, 17), (46, 32), (29, 23),
              (37, 24)}
    mod = (26, 15)
    items = [(48, 13), (35, 24), (57, 16), (29, 34)]
    assert mod not in usadas and not usadas & set(items)
    assert [a * b for a, b in items] == [624, 840, 912, 986]
    cuerpo = mira(renglones(*mod, ok=True)) + ''.join(renglones(a, b) for a, b in items)
    e1 = ejercicio(n, '🧮', 'Multiplica por partes: primero por las unidades, luego por las decenas, y suma:', cuerpo)
    assert 36 * 18 == 648
    e2 = ejercicio(n + 1, '🍪', 'Resuelve el problema:',
                   problema('En una caja hay <b>36 galletas</b>. ¿Cuántas galletas hay en <b>18 cajas</b>?'))
    return e1 + e2


def m2_f3(n):
    usadas = {(124, 13), (231, 14), (312, 23), (143, 21), (222, 32), (132, 24), (213, 31), (124, 22), (321, 23),
              (142, 33), (213, 12)}
    mod = (121, 14)
    items = [(132, 12), (211, 23), (312, 13), (241, 12)]
    assert mod not in usadas and not usadas & set(items)
    assert [a * b for a, b in items] == [1584, 4853, 4056, 2892]
    cuerpo = mira(renglones(*mod, ok=True)) + ''.join(renglones(a, b) for a, b in items)
    e1 = ejercicio(n, '🧮', 'Multiplica por partes: primero por las unidades, luego por las decenas, y suma:', cuerpo)
    assert 112 * 14 == 1568
    e2 = ejercicio(n + 1, '📦', 'Resuelve el problema:',
                   problema('En cada caja van <b>112 lápices</b>. ¿Cuántos lápices hay en <b>14 cajas</b>?'))
    return e1 + e2


def m2_f4(n):
    usadas = {(240, 12), (302, 13), (130, 23), (104, 12), (320, 13), (201, 14), (230, 12), (103, 13), (140, 21),
              (305, 12), (203, 13)}
    mod = (120, 14)
    items = [(310, 12), (204, 13), (402, 21), (150, 13)]
    assert mod not in usadas and not usadas & set(items)
    assert [a * b for a, b in items] == [3720, 2652, 8442, 1950]
    for a, _ in [mod] + items:
        assert '0' in str(a)
    cuerpo = mira(renglones(*mod, ok=True)) + ''.join(renglones(a, b) for a, b in items)
    e1 = ejercicio(n, '🧮', 'Multiplica por partes. ¡Ojo con los ceros!', cuerpo)
    assert 205 * 12 == 2460
    e2 = ejercicio(n + 1, '🥤', 'Resuelve el problema:',
                   problema('Una máquina llena <b>205 botellas</b> cada hora. ¿Cuántas botellas llena en <b>12 horas</b>?'))
    return e1 + e2


def m2_f6(n):
    # la ficha numera los problemas 1-3 dentro del ejercicio 2: los nuevos van como 4 y 5
    # (antes eran 3 y 4, y salían dos «3.» seguidos: el problema 3 y el ejercicio nuevo)
    assert n == 4
    usadas = {(34, 12), (52, 23), (123, 13), (46, 21), (214, 12), (27, 14), (24, 13), (32, 15), (125, 12)}
    mod = (25, 13)
    items = [(43, 12), (36, 21), (112, 14), (54, 13)]
    assert mod not in usadas and not usadas & set(items)
    assert [a * b for a, b in items] == [516, 756, 1568, 702]
    cuerpo = mira(renglones(*mod, ok=True)) + ''.join(renglones(a, b) for a, b in items)
    e1 = ejercicio(n, '🧮', 'Multiplica por partes: primero por las unidades, luego por las decenas, y suma:', cuerpo)
    assert 35 * 16 == 560
    e2 = ejercicio(n + 1, '🥬', 'Resuelve el problema:',
                   problema('Un huerto tiene <b>16 filas</b> y en cada fila hay <b>35 lechugas</b>. '
                            '¿Cuántas lechugas hay en el huerto?'))
    return e1 + e2


# ───────────────────────── Propiedades y cálculo mental ─────────────────────────
def pc_f2(n):
    mod = [7, 5, 3, 4]
    assert (7 + 3) + (5 + 4) == 19
    items = [[3, 8, 7, 2], [9, 4, 1, 5], [6, 7, 4, 3], [2, 5, 8, 6]]
    sols = [sum(i) for i in items]
    assert sols == [20, 19, 20, 21]
    for it in items:
        assert any(it[i] + it[j] == 10 for i in range(4) for j in range(i + 1, 4))
    cuerpo = mira(fila(f'7 + 5 + 3 + 4 = (7 + 3) + (5 + 4) = 10 + 9 = {c(19, 44)}'))
    cuerpo += grid([' + '.join(map(str, it)) + f' = {c(w=50)}' for it in items])
    e1 = ejercicio(n, '🔟', 'Suma cuatro números. Busca las parejas que hacen 10:', cuerpo)
    items2 = [(25, 5, 6), (13, 7, 9), (18, 2, 5), (11, 9, 4)]
    for a, b, k in items2:
        assert (a + b) % 10 == 0
    assert [sum(i) for i in items2] == [36, 29, 25, 24]
    cuerpo = mira(fila(f'(16 + 4) + 7 = 20 + 7 = {c(27, 44)}'))
    cuerpo += grid([f'{a} + {b} + {k} = {c(w=50)}' for a, b, k in items2])
    e2 = ejercicio(n + 1, '🚀', 'Junta primero los dos que dan una decena exacta (20, 30…):', cuerpo)
    return e1 + e2


def pc_f3(n):
    mod = 9
    items = [2, 11, 15, 24]
    usados_x10 = {3, 7, 12, 20, 9, 5, 6}
    assert not set(items) & usados_x10
    cab = ['Número', '× 10', '× 100']
    ok = [str(mod), str(mod * 10), str(mod * 100)]
    filas = [[str(x), '', ''] for x in items]
    assert [mil(x * 100) for x in items] == ['200', '1.100', '1.500', '2.400']
    e1 = ejercicio(n, '🔢', 'Multiplica por 10 y por 100. La fila verde es el modelo:', tabla(cab, ok, filas))
    assert 25 * 10 == 250
    e2 = ejercicio(n + 1, '🍬', 'Resuelve el problema:',
                   problema('En cada bolsa hay <b>10 caramelos</b>. ¿Cuántos caramelos hay en <b>25 bolsas</b>?'))
    return e1 + e2


B = '3/matematicas/'
EXTRAS = {
    B + 'medida/superficie/ficha-5.html': sup_f5,
    B + 'numeros/comparar-y-ordenar/ficha-1.html': comp_f1,
    B + 'numeros/las-fracciones/ficha-1.html': fra_f1,
    B + 'numeros/las-fracciones/ficha-2.html': fra_f2,
    B + 'numeros/las-fracciones/ficha-4.html': fra_f4,
    B + 'numeros/las-fracciones/ficha-5.html': fra_f5,
    B + 'numeros/las-fracciones/ficha-6.html': fra_f6,
    B + 'numeros/numeros-hasta-10000/ficha-2.html': n10_f2,
    B + 'numeros/numeros-hasta-10000/ficha-3.html': n10_f3,
    B + 'numeros/numeros-hasta-10000/ficha-4.html': n10_f4,
    B + 'numeros/numeros-hasta-10000/ficha-6.html': n10_f6,
    B + 'numeros/valor-posicional-y-descomposicion/ficha-1.html': vp_f1,
    B + 'numeros/valor-posicional-y-descomposicion/ficha-2.html': vp_f2,
    B + 'numeros/valor-posicional-y-descomposicion/ficha-3.html': vp_f3,
    B + 'numeros/valor-posicional-y-descomposicion/ficha-4.html': vp_f4,
    B + 'numeros/valor-posicional-y-descomposicion/ficha-5.html': vp_f5,
    B + 'operaciones/division-por-una-cifra/ficha-6.html': dpu_f6,
    B + 'operaciones/la-division-concepto-y-reparto/ficha-1.html': dcr_f1,
    B + 'operaciones/la-division-concepto-y-reparto/ficha-2.html': dcr_f2,
    B + 'operaciones/la-division-concepto-y-reparto/ficha-3.html': dcr_f3,
    B + 'operaciones/la-division-concepto-y-reparto/ficha-4.html': dcr_f4,
    B + 'operaciones/la-division-concepto-y-reparto/ficha-6.html': dcr_f6,
    B + 'operaciones/multiplicacion-por-dos-cifras/ficha-1.html': m2_f1,
    B + 'operaciones/multiplicacion-por-dos-cifras/ficha-2.html': m2_f2,
    B + 'operaciones/multiplicacion-por-dos-cifras/ficha-3.html': m2_f3,
    B + 'operaciones/multiplicacion-por-dos-cifras/ficha-4.html': m2_f4,
    B + 'operaciones/multiplicacion-por-dos-cifras/ficha-6.html': m2_f6,
    B + 'operaciones/propiedades-y-calculo-mental/ficha-2.html': pc_f2,
    B + 'operaciones/propiedades-y-calculo-mental/ficha-3.html': pc_f3,
}
