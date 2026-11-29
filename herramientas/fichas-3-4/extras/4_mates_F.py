"""Ejercicios nuevos para la última página de fichas de 4º de Mates: Estadística y Circunferencia (lote F).

Mismo estilo que extras56.py: todo se calcula aquí y se comprueba con assert.
Algunas funciones preparan un ejercicio de reserva que NO se devuelve (no cabía sin pasar del 85 %).
"""
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, ejercicio, mira, problema  # noqa: E402

# colores suaves (relleno, borde)
ROJO = ('#fbd0cb', '#c0392b')
VERDE = ('#cdeec8', '#3d8a37')
AZUL = ('#cfe3fa', '#2f6fb5')
AMAR = ('#fde9a8', '#b7791f')
MORA = ('#e9d5ff', '#7e22ce')
NARA = ('#fed7aa', '#c2410c')
BLANCO = ('#ffffff', '#1F3D2B')
F = "font-family:Nunito,sans-serif;font-weight:700"


def tabla(cab, modelo, filas):
    th = ''.join(f'<th>{x}</th>' for x in cab)
    ok = ('<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in modelo) + '</tr>') if modelo else ''
    resto = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas)
    return f'<table class="x56-tab">{f"<tr>{th}</tr>"}{ok}{resto}</table>'


def grid(filas):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{f}</div>' for f in filas) + '</div>'


def fila(x):
    return f'<div class="x56-fila">{x}</div>'


def frac(a, b):
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;'
            f'line-height:1.1;font-weight:800;margin:0 3px;font-size:.9em"><span>{a}</span>'
            f'<span style="border-top:2px solid currentColor;padding:0 4px">{b}</span></span>')


def fc(a=None, b=None):
    """Hueco para escribir una fracción (o la fracción resuelta, en verde)."""
    ok = a is not None
    col = '#2e7d4f' if ok else '#25302a'
    caja = ('display:inline-block;width:34px;height:24px;border:1.5px solid #9bb5a4;border-radius:5px;'
            'text-align:center;line-height:22px;font-weight:800;font-size:16px')
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;'
            f'gap:2px;margin:2px 4px;color:{col}"><span style="{caja}">{"" if a is None else a}</span>'
            f'<span style="width:40px;border-top:2px solid {col}"></span>'
            f'<span style="{caja}">{"" if b is None else b}</span></span>')


def leyenda(items):
    return ('<div style="display:flex;gap:18px;justify-content:center;font-size:14px;font-weight:700;margin:2px 0">' +
            ''.join(f'<span><span style="display:inline-block;width:14px;height:14px;background:{f};border:1.5px solid {s};'
                    f'border-radius:3px;vertical-align:middle;margin-right:5px"></span>{n}</span>' for n, (f, s) in items)
            + '</div>')


def barras(titulo, cats, series, paso, maxv, ancho=380):
    """Gráfico de barras (simples o dobles). series = [(nombre, valores, color)]. Cada cuadradito vale `paso`."""
    for _, vals, _ in series:
        assert all(v % paso == 0 and 0 <= v <= maxv for v in vals)
    alto, x0, y0, top = 180, 40, 190, 10
    h = (y0 - top) / (maxv / paso)
    sv = ''
    for i in range(int(maxv / paso) + 1):
        y = y0 - i * h
        sv += f'<line x1="{x0}" y1="{y:.1f}" x2="{ancho - 10}" y2="{y:.1f}" stroke="#cfe0d4" stroke-width="1"/>'
        sv += f'<text x="{x0 - 7}" y="{y + 4:.1f}" text-anchor="end" style="{F}" font-size="11">{i * paso}</text>'
    ng = len(cats)
    gw = (ancho - 10 - x0) / ng
    bw = 30
    ns = len(series)
    for j, cat in enumerate(cats):
        cx = x0 + gw * (j + .5)
        for k, (_, vals, (fi, st)) in enumerate(series):
            bx = cx - ns * bw / 2 + k * bw
            bh = vals[j] / paso * h
            sv += f'<rect x="{bx:.1f}" y="{y0 - bh:.1f}" width="{bw - 2}" height="{bh:.1f}" fill="{fi}" stroke="{st}" stroke-width="1.6"/>'
        sv += f'<text x="{cx:.1f}" y="{y0 + 17}" text-anchor="middle" style="{F}" font-size="12">{cat}</text>'
    sv += (f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{y0}" stroke="#1F3D2B" stroke-width="2"/>'
           f'<line x1="{x0}" y1="{y0}" x2="{ancho - 10}" y2="{y0}" stroke="#1F3D2B" stroke-width="2"/>')
    ley = leyenda([(n, col) for n, _, col in series]) if ns > 1 else ''
    return (f'<div style="text-align:center;margin:2px 0 4px"><div style="font-weight:800;font-size:14px">{titulo}</div>'
            f'<svg viewBox="0 0 {ancho} {alto + 34}" style="width:{ancho}px;height:{alto + 34}px">{sv}</svg>{ley}</div>')


def lineas(titulo, cats, vals, paso, maxv, col=AZUL, ancho=380):
    assert all(v % paso == 0 and 0 <= v <= maxv for v in vals)
    alto, x0, y0, top = 180, 40, 190, 10
    h = (y0 - top) / (maxv / paso)
    sv = ''
    for i in range(int(maxv / paso) + 1):
        y = y0 - i * h
        sv += f'<line x1="{x0}" y1="{y:.1f}" x2="{ancho - 10}" y2="{y:.1f}" stroke="#cfe0d4" stroke-width="1"/>'
        sv += f'<text x="{x0 - 7}" y="{y + 4:.1f}" text-anchor="end" style="{F}" font-size="11">{i * paso}</text>'
    gw = (ancho - 10 - x0) / len(cats)
    pts = [(x0 + gw * (j + .5), y0 - v / paso * h) for j, v in enumerate(vals)]
    sv += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col[1]}" stroke-width="2.5"/>'
    for (x, y), cat in zip(pts, cats):
        sv += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{col[0]}" stroke="{col[1]}" stroke-width="2"/>'
        sv += f'<text x="{x:.1f}" y="{y0 + 17}" text-anchor="middle" style="{F}" font-size="12">{cat}</text>'
    sv += (f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{y0}" stroke="#1F3D2B" stroke-width="2"/>'
           f'<line x1="{x0}" y1="{y0}" x2="{ancho - 10}" y2="{y0}" stroke="#1F3D2B" stroke-width="2"/>')
    return (f'<div style="text-align:center;margin:2px 0 4px"><div style="font-weight:800;font-size:14px">{titulo}</div>'
            f'<svg viewBox="0 0 {ancho} {alto + 34}" style="width:{ancho}px;height:{alto + 34}px">{sv}</svg></div>')


def tarta(partes, tam=110, textos=None):
    """Círculo dividido en len(partes) partes iguales; cada parte con su color (relleno, borde) o BLANCO."""
    k = len(partes)
    r, cx = 46, 60
    sv = ''
    for i, (fi, _) in enumerate(partes):
        a1 = -math.pi / 2 + 2 * math.pi * i / k
        a2 = -math.pi / 2 + 2 * math.pi * (i + 1) / k
        x1, y1 = cx + r * math.cos(a1), cx + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cx + r * math.sin(a2)
        big = 1 if k == 1 else 0
        if k == 1:
            sv += f'<circle cx="{cx}" cy="{cx}" r="{r}" fill="{fi}"/>'
        else:
            sv += f'<path d="M{cx},{cx} L{x1:.2f},{y1:.2f} A{r},{r} 0 {big} 1 {x2:.2f},{y2:.2f} Z" fill="{fi}" stroke="#1F3D2B" stroke-width="1.3"/>'
        if textos:
            am = (a1 + a2) / 2
            sv += (f'<text x="{cx + 30 * math.cos(am):.1f}" y="{cx + 30 * math.sin(am) + 5:.1f}" text-anchor="middle" '
                   f'style="{F}" font-size="14">{textos[i]}</text>')
    sv += f'<circle cx="{cx}" cy="{cx}" r="{r}" fill="none" stroke="#1F3D2B" stroke-width="2.2"/>'
    return f'<svg viewBox="0 0 120 120" style="width:{tam}px;height:{tam}px;vertical-align:middle">{sv}</svg>'


def bolsa(bolas, tam=120, grande=False):
    """Bolsa con bolas de color (lista de pares relleno/borde)."""
    n = len(bolas)
    por = 3 if n <= 9 else 4
    sv = ('<path d="M37,17 Q33,9 45,7 M73,17 Q77,9 65,7" fill="none" stroke="#b7791f" stroke-width="1.8"/>'
          '<ellipse cx="55" cy="28" rx="21" ry="6.5" fill="#fff8e6" stroke="#b7791f" stroke-width="2.3"/>'
          '<path d="M35,29 Q14,46 17,82 Q20,120 55,122 Q90,120 93,82 Q96,46 75,29" fill="#fff8e6" stroke="#b7791f" stroke-width="2.5"/>')
    filas = [bolas[i:i + por] for i in range(0, n, por)]
    rr = 8.3 if por == 3 else 7.4
    dy = 20 if por == 3 else 17.5
    if grande:
        rr, dy = 11.5, 26
    y = (98 if grande else 112) - (len(filas) - 1) * dy
    for fl in filas:
        w = (len(fl) - 1) * (2 * rr + 3)
        for j, (fi, st) in enumerate(fl):
            x = 55 - w / 2 + j * (2 * rr + 3)
            sv += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr}" fill="{fi}" stroke="{st}" stroke-width="2"/>'
        y += dy
    return f'<svg viewBox="0 0 110 130" style="width:{tam}px;height:{tam * 130 / 110:.0f}px;vertical-align:middle">{sv}</svg>'


def palotes(n):
    s = ''
    for _ in range(n // 5):
        s += ('<svg viewBox="0 0 36 30" style="width:34px;height:28px;vertical-align:middle">'
              + ''.join(f'<line x1="{x}" y1="4" x2="{x}" y2="26" stroke="#1F3D2B" stroke-width="2.4"/>' for x in (5, 13, 21, 29))
              + '<line x1="1" y1="23" x2="33" y2="7" stroke="#1F3D2B" stroke-width="2.4"/></svg>')
    for _ in range(n % 5):
        s += ('<svg viewBox="0 0 10 30" style="width:10px;height:28px;vertical-align:middle">'
              '<line x1="5" y1="4" x2="5" y2="26" stroke="#1F3D2B" stroke-width="2.4"/></svg>')
    return f'<span style="display:inline-block;min-width:110px">{s}</span>'


def lista(xs):
    return '&nbsp;&nbsp;'.join(str(x) for x in xs)


def modas(xs):
    cnt = Counter(xs)
    m = max(cnt.values())
    if m == 1:
        return []
    return sorted(k for k, v in cnt.items() if v == m)


def rango(xs):
    return max(xs) - min(xs)


def centro(html):
    return f'<div style="display:flex;justify-content:center;align-items:center;gap:26px;margin:4px 0">{html}</div>'


# ───────────── Gráficos de barras y lineales ─────────────
def gbl_f3(n):
    cats = ['Viernes', 'Sábado', 'Domingo', 'Lunes']
    vals = [70, 90, 60, 30]
    g = barras('Entradas vendidas en el cine', cats, [('Entradas', vals, AZUL)], 10, 100)
    e1 = ejercicio(n, '🎬', 'Cada cuadradito vale <b>10</b>. Lee el gráfico y completa la tabla. La primera fila es el modelo:',
                   centro(g + tabla(['Día', 'Entradas'], ['Viernes', 70], [(d, '') for d in cats[1:]])))
    # ¿cuánto vale cada cuadradito?
    casos = [(0, 10, 20, 30), (0, 25, 50, 75), (0, 100, 200, 300), (0, 50, 100, 150)]
    for e in casos:
        assert all(e[i + 1] - e[i] == e[1] for i in range(3))
    assert (0, 2, 4, 6)[1] == 2
    cuerpo = mira(fila(f'Eje: 0, 2, 4, 6… → cada cuadradito vale {c(2)}'))
    cuerpo += grid([f'Eje: {", ".join(str(x) for x in e)}… → {c()}' for e in casos])
    e2 = ejercicio(n + 1, '🔍', 'Mira los números del eje y escribe cuánto vale <b>cada cuadradito</b>:', cuerpo)
    assert vals[1] + vals[2] == 150
    e3 = ejercicio(n + 2, '🍿', 'Resuelve el problema con el gráfico del ejercicio ' + str(n) + ':',
                   problema('¿Cuántas entradas se vendieron en total entre el <b>sábado</b> y el <b>domingo</b>?'))
    return e1 + e2


def gbl_f6(n):
    cats = ['Sem 1', 'Sem 2', 'Sem 3', 'Sem 4', 'Sem 5']
    vals = [5, 10, 20, 25, 30]
    crec = [vals[i + 1] - vals[i] for i in range(4)]
    assert crec == [5, 10, 5, 5] and crec.count(max(crec)) == 1
    g = lineas('Altura de una planta (cm)', cats, vals, 5, 35, VERDE)
    e1 = ejercicio(n, '🌱', 'Gráfico lineal. Cada cuadradito vale <b>5</b>. Lee el gráfico y completa la tabla. La primera fila es el modelo:',
                   centro(g + tabla(['Semana', 'Altura'], ['Semana 1', '5 cm'],
                                    [(f'Semana {i}', '') for i in range(2, 6)])) +
                   fila(f'¿Entre qué dos semanas creció <b>más</b> la planta? {l(w=220)}'))
    assert vals[-1] - vals[0] == 25
    e2 = ejercicio(n + 1, '📏', 'Resuelve el problema con el gráfico de la planta:',
                   problema('¿Cuántos centímetros creció la planta desde la <b>semana 1</b> hasta la <b>semana 5</b>?'))
    return e1 + e2


# ───────────── Gráficos de sectores ─────────────
def sec_f2(n):
    casos = [(3, 8, AZUL), (1, 3, ROJO), (4, 6, VERDE), (5, 10, AMAR)]
    for a, b, _ in casos:
        assert 0 < a < b
    tartas = ''.join(
        f'<div style="text-align:center">{tarta([col] * a + [BLANCO] * (b - a), 104)}<br>{fc()}</div>'
        for a, b, col in casos)
    cuerpo = mira(centro(tarta([MORA] * 2 + [BLANCO] * 3, 84) +
                         f'<span style="font-size:17px">5 partes iguales, 2 coloreadas → {fc(2, 5)}</span>'))
    cuerpo += f'<div style="display:flex;justify-content:space-around;margin-top:4px">{tartas}</div>'
    e1 = ejercicio(n, '🍕', 'Escribe la fracción de la parte <b>coloreada</b> de cada círculo:', cuerpo)
    assert 8 - 3 - 2 == 3
    e2 = ejercicio(n + 1, '⚽', 'Resuelve el problema:',
                   problema('Un gráfico de sectores está dividido en <b>8 partes iguales</b>. El fútbol ocupa <b>3 partes</b> '
                            'y el baloncesto <b>2 partes</b>. El resto es para la natación. ¿Qué fracción del círculo ocupa la natación?'))
    return e1 + e2


def sec_f4(n):
    datos = [('Cuentos', 5), ('Cómics', 3), ('Poesía', 2)]
    assert sum(x for _, x in datos) == 10
    sw = f'<span style="display:inline-block;width:34px;height:20px;background:{AZUL[0]};border:1.5px solid {AZUL[1]};border-radius:4px"></span>'
    tab = ('<table class="x56-tab"><tr><th>Libro</th><th>Fracción</th><th>Color</th></tr>' +
           f'<tr class="ok"><td>Cuentos</td><td>{frac(5, 10)}</td><td>{sw}</td></tr>' +
           ''.join(f'<tr><td>{nm}</td><td>{frac(k, 10)}</td><td></td></tr>' for nm, k in datos[1:]) + '</table>')
    cuerpo = centro(tab + tarta([AZUL] * 5 + [BLANCO] * 5, 140))
    e1 = ejercicio(n, '📚', 'Libros que prefieren los alumnos de 4º. Colorea el círculo de <b>10 partes</b> con un color para cada libro y pinta igual su casilla. Los cuentos ya están hechos como modelo:', cuerpo)
    casos = [((3, 8), (4, 8), 8), ((5, 10), (2, 10), 10)]
    sols = []
    for (a, _), (b, _), d in casos:
        sols.append(d - a - b)
        assert d - a - b > 0
    assert sols == [1, 3]
    cuerpo = mira(fila(f'{frac(1, 3)} + {frac(1, 3)} + {fc(1, 3)} → todo el círculo coloreado'))
    cuerpo += grid([f'{frac(a, d)} + {frac(b, d)} + {fc()}' for (a, _), (b, _), d in casos])
    e2 = ejercicio(n + 1, '🧩', 'Escribe la fracción que falta para que <b>no quede ninguna parte sin colorear</b>:', cuerpo)
    return e1 + e2


def de(a, b, t):
    assert t % b == 0
    return t // b * a


def sec_f5(n):
    casos = [(1, 3, 27), (3, 4, 16), (2, 5, 30), (1, 6, 42)]
    res = [de(*x) for x in casos]
    assert res == [9, 12, 12, 7]
    assert de(1, 4, 36) == 9
    cuerpo = mira(fila(f'{frac(1, 4)} de 36 → 36 : 4 = {c(9)}'))
    cuerpo += grid([f'{frac(a, b)} de {t} → {c(w=70)}' for a, b, t in casos])
    e1 = ejercicio(n, '🔢', 'Calcula la fracción de cada cantidad:', cuerpo)
    datos = [('Fútbol', 1, 2, ROJO), ('Baloncesto', 1, 4, AZUL), ('Tenis', 1, 8, VERDE), ('Natación', 1, 8, AMAR)]
    cant = [de(a, b, 40) for _, a, b, _ in datos]
    assert cant == [20, 10, 5, 5] and sum(cant) == 40
    partes = [ROJO] * 4 + [AZUL] * 2 + [VERDE] + [AMAR]
    g = (f'<div style="text-align:center">{tarta(partes, 130)}'
         + leyenda([(nm, col) for nm, _, _, col in datos[:2]]) + leyenda([(nm, col) for nm, _, _, col in datos[2:]]) + '</div>')
    tab = tabla(['Deporte', 'Fracción', 'Cantidad'], ['Fútbol', frac(1, 2), 20],
                [(nm, frac(a, b), '') for nm, a, b, _ in datos[1:]] + [('<b>TOTAL</b>', '—', '<b>40</b>')])
    e2 = ejercicio(n + 1, '🏅', 'Han elegido deporte <b>40 alumnos</b>. Calcula cuántos eligieron cada uno. La primera fila es el modelo:',
                   centro(g + tab))
    assert 30 - de(2, 3, 30) == 10
    e3 = ejercicio(n + 2, '☀️', 'Resuelve el problema:',
                   problema('En una clase de <b>30 niños</b>, a ' + frac(2, 3) + ' les gusta más el verano. '
                            '¿A cuántos niños <b>no</b> les gusta más el verano?'))
    return e1 + e2


def sec_f6(n):
    casos = [(1, 4, 44), (3, 8, 16), (2, 3, 12), (1, 5, 35)]
    res = [de(*x) for x in casos]
    assert res == [11, 6, 8, 7]
    assert de(3, 4, 20) == 15 and 20 // 4 == 5 and 5 * 3 == 15
    assert not any((a, b) == (3, 4) or t == 20 for a, b, t in casos)   # el modelo no choca con los ítems
    cuerpo = mira(fila(f'{frac(3, 4)} de 20 → 20 : 4 = 5 → 5 × 3 = {c(15)}'))
    cuerpo += grid([f'{frac(a, b)} de {t} → {c(w=70)}' for a, b, t in casos])
    e1 = ejercicio(n, '🔢', 'Calcula la fracción de cada cantidad:', cuerpo)
    assert 8 - 4 - 1 == 3 and de(3, 8, 24) == 9
    assert (3, 8, 24) not in casos
    e2 = ejercicio(n + 1, '🎨', 'Resuelve el problema:',
                   problema('Un círculo está dividido en <b>8 partes iguales</b>: el rojo ocupa ' + frac(4, 8) + ' y el azul ' +
                            frac(1, 8) + '. El resto es verde. ¿Qué fracción ocupa el verde? Si el gráfico es de <b>24 niños</b>, '
                            '¿cuántos niños eligieron el verde?'))
    return e1 + e2


# ───────────── Moda y rango ─────────────
def moda_f1(n):
    casos = [[2, 5, 5, 1, 5, 2, 7], [10, 12, 10, 15, 12, 10], ['perro', 'gato', 'perro', 'pez', 'gato', 'perro'],
             [0, 1, 1, 3, 1, 0, 2]]
    sols = [modas(x) for x in casos]
    assert sols == [[5], [10], ['perro'], [1]]
    m = [9, 6, 9, 2, 9, 6]
    assert modas(m) == [9]
    cuerpo = mira(fila(f'{lista(m)} → Moda = {c(9)}'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {lista(x)} → Moda = {c(w=90)}') for i, x in enumerate(casos))
    e1 = ejercicio(n, '🔍', 'Escribe la <b>moda</b> de cada lista:', cuerpo)

    def unica(base, objetivo):
        sol = [x for x in range(0, 21) if modas(base + [x]) == [objetivo]]
        return sol
    items = [([5, 5, 2, 2], 2), ([7, 9, 9, 7, 1], 7), ([4, 4, 6, 6, 8, 8], 8), ([10, 12, 12, 10], 12)]
    for b, o in items:
        assert unica(b, o) == [o], (b, o)
    assert unica([3, 3, 8, 8], 3) == [3]
    cuerpo = mira(fila(f'Moda = 3 → 3&nbsp;&nbsp;3&nbsp;&nbsp;8&nbsp;&nbsp;8&nbsp;&nbsp;{c(3)}'))
    cuerpo += grid([f'Moda = {o} → {lista(b)}&nbsp;&nbsp;{c()}' for b, o in items])
    e2 = ejercicio(n + 1, '🧩', 'Escribe el número que falta para que la lista tenga la <b>moda</b> que se pide:', cuerpo)
    v = [5, 6, 5, 7, 5, 6, 8]
    assert modas(v) == [5] and sum(v) == 42
    e3 = ejercicio(n + 2, '💧', 'Resuelve el problema:',
                   problema('Ana ha apuntado los vasos de agua que bebe cada día de la semana: <b>5, 6, 5, 7, 5, 6 y 8</b>. '
                            '¿Cuál es la moda? ¿Cuántos vasos bebió en toda la semana?'))
    return e1 + e2


def txt_modas(ms):
    if not ms:
        return 'no hay moda'
    return ' y '.join(str(x) for x in ms)


def moda_f3(n):
    casos = [[1, 3, 1, 3, 5], [10, 20, 30, 40], [8, 4, 8, 6, 4, 8], [7, 2, 2, 9, 7, 5]]
    sols = [txt_modas(modas(x)) for x in casos]
    assert sols == ['1 y 3', 'no hay moda', '8', '2 y 7']
    m = [5, 2, 5, 7, 2]
    assert txt_modas(modas(m)) == '2 y 5'
    cuerpo = mira(fila(f'{lista(m)} → {c("2 y 5", 140)}'))
    cuerpo += grid([f'{chr(97 + i)}) {lista(x)} → {c(w=140)}' for i, x in enumerate(casos)])
    e1 = ejercicio(n, '🔍', 'Escribe la moda o las modas. Si no hay, escribe <b>no hay moda</b>:', cuerpo)
    items = [([8, 8, 2], [2, 8]), ([3, 3, 5], [3, 5]), ([10, 4, 4], [4, 10]), ([2, 2, 2, 5, 5], [2, 5])]
    for b, o in items:
        sol = [x for x in range(0, 21) if modas(b + [x]) == o]
        assert len(sol) == 1, (b, sol)
    assert [x for x in range(21) if modas([4, 4, 9] + [x]) == [4, 9]] == [9]
    cuerpo = mira(fila(f'Modas = 4 y 9 → 4&nbsp;&nbsp;4&nbsp;&nbsp;9&nbsp;&nbsp;{c(9)}'))
    cuerpo += grid([f'Modas = {o[0]} y {o[1]} → {lista(b)}&nbsp;&nbsp;{c()}' for b, o in items])
    e2 = ejercicio(n + 1, '🧩', 'Escribe el número que falta para que la lista tenga <b>dos modas</b>:', cuerpo)
    return e1 + e2


def moda_f4(n):
    casos = [[23, 17, 31, 26], [9, 15, 6, 12, 10], [105, 98, 120, 101]]
    sols = [rango(x) for x in casos]
    assert sols == [14, 9, 22]
    m = [6, 13, 9, 4]
    assert rango(m) == 9
    filas = [(f'{lista(x)}', '', '', '') for x in casos]
    e1 = ejercicio(n, '📏', 'Calcula el <b>rango</b> de cada lista. La primera fila es el modelo:',
                   tabla(['Lista de datos', 'Mayor', 'Menor', 'Rango'], [lista(m), 13, 4, '13 − 4 = 9'], filas))
    alt = [132, 145, 128, 139]
    assert rango(alt) == 17
    e2 = ejercicio(n + 1, '📐', 'Resuelve el problema:',
                   problema('Cuatro amigos miden <b>132 cm</b>, <b>145 cm</b>, <b>128 cm</b> y <b>139 cm</b>. '
                            '¿Cuál es el rango de sus alturas?'))
    return e1 + e2


def moda_f5(n):
    m = [3, 8, 3, 5, 3, 10]
    assert modas(m) == [3] and rango(m) == 7
    casos = [[4, 7, 4, 12, 9, 4], [15, 11, 15, 20, 13, 15], [30, 26, 33, 26, 28]]
    sols = [(modas(x), rango(x)) for x in casos]
    assert sols == [([4], 8), ([15], 9), ([26], 7)]
    e1 = ejercicio(n, '🔢', 'Halla la <b>moda</b> y el <b>rango</b> de cada lista. La primera fila es el modelo:',
                   tabla(['Lista de datos', 'Moda', 'Rango'], [lista(m), 3, '10 − 3 = 7'],
                         [(lista(x), '', '') for x in casos]))
    p = [7, 9, 7, 10, 6, 7, 9]
    assert modas(p) == [7] and rango(p) == 4
    e2 = ejercicio(n + 1, '🏆', 'Resuelve el problema:',
                   problema('En un concurso, las puntuaciones de un equipo fueron <b>7, 9, 7, 10, 6, 7 y 9</b>. '
                            '¿Cuál es la moda? ¿Cuál es el rango?'))
    return e1 + e2


def moda_f6(n):
    m = [12, 9, 12, 16, 12]
    assert modas(m) == [12] and rango(m) == 7
    casos = [[5, 8, 5, 11, 7], [26, 30, 24, 30, 27, 30], [3, 9, 6, 9, 2, 9, 4]]
    sols = [(modas(x), rango(x)) for x in casos]
    assert sols == [([5], 6), ([30], 6), ([9], 7)]
    e1 = ejercicio(n, '🔢', 'Halla la <b>moda</b> y el <b>rango</b> de cada lista. La primera fila es el modelo:',
                   tabla(['Lista de datos', 'Moda', 'Rango'], [lista(m), 12, '16 − 9 = 7'],
                         [(lista(x), '', '') for x in casos]))
    t = [18, 22, 19, 22, 25, 17, 22]
    assert modas(t) == [22] and rango(t) == 8
    e2 = ejercicio(n + 1, '🌡️', 'Resuelve el problema:',
                   problema('Estas son las temperaturas máximas de una semana: <b>18, 22, 19, 22, 25, 17 y 22 ºC</b>. '
                            '¿Cuál es la moda? ¿Cuál es el rango?'))
    return e1


# ───────────── Probabilidad ─────────────
COLS8 = [ROJO, AZUL, VERDE, AMAR, MORA, NARA, AZUL, VERDE]


def ruleta_num(k):
    return tarta([COLS8[i % len(COLS8)] for i in range(k)], 132, [str(i + 1) for i in range(k)])


def prob_f1(n):
    nums = range(1, 9)
    suc = [('Sacar un número <b>par</b>', lambda x: x % 2 == 0), ('Sacar un número <b>mayor que 5</b>', lambda x: x > 5),
           ('Sacar un número <b>menor que 9</b>', lambda x: x < 9)]
    fav = [sum(1 for x in nums if f(x)) for _, f in suc]
    assert fav == [4, 3, 8]
    e1 = ejercicio(n, '🎡', 'Giras esta ruleta de <b>8 sectores iguales</b>. Cuenta los casos de cada suceso. La primera fila es el modelo:',
                   centro(ruleta_num(8) + tabla(['Suceso', 'Casos favorables', 'Casos posibles'],
                                                ['Sacar un <b>2</b>', 1, 8], [(s, '', '') for s, _ in suc])))
    bol = [ROJO] * 3 + [AZUL] * 2 + [VERDE] * 4
    cnt = {'roja': 3, 'azul': 2, 'verde': 4, 'amarilla': 0}
    assert len(bol) == 9 and cnt['roja'] + cnt['azul'] == 5
    filas = [('Sacar <b>amarilla</b>', '', ''), ('Sacar <b>roja o azul</b>', '', '')]
    e2 = ejercicio(n + 1, '🛍️', 'Sacas una bola <b>sin mirar</b> de esta bolsa. Cuenta los casos de cada suceso. La primera fila es el modelo:',
                   centro(bolsa(bol, 130) + tabla(['Suceso', 'Casos favorables', 'Casos posibles'],
                                                  ['Sacar <b>azul</b>', 2, 9], filas)))
    return e1 + e2


def prob_f2(n):
    bol = [ROJO] * 5 + [AZUL] * 3 + [VERDE] * 2
    assert len(bol) == 10
    filas = [('Sacar <b>roja</b>', fc()), ('Sacar <b>azul</b>', fc()), ('Sacar <b>roja o azul</b>', fc())]
    assert 5 + 3 == 8
    e1 = ejercicio(n, '🛍️', 'Sacas una bola <b>sin mirar</b>. Escribe la probabilidad de cada suceso. La primera fila es el modelo:',
                   centro(bolsa(bol, 130) + tabla(['Suceso', 'Probabilidad'], ['Sacar <b>verde</b>', fc(2, 10)], filas)))
    casos = [(1, 6), (5, 8), (3, 4)]
    tartas = ''.join(f'<div style="text-align:center">{tarta([AZUL] * a + [AMAR] * (b - a), 100)}<br>{fc()}</div>'
                     for a, b in casos)
    cuerpo = mira(centro(tarta([AZUL] * 2 + [AMAR] * 3, 80) +
                         f'<span style="font-size:17px">2 sectores azules de 5 → {fc(2, 5)}</span>'))
    cuerpo += f'<div style="display:flex;justify-content:space-around">{tartas}</div>'
    e2 = ejercicio(n + 1, '🎡', 'Escribe la probabilidad de que cada ruleta se pare en <b>azul</b>:', cuerpo)
    assert 4 + 3 + 5 == 12
    e3 = ejercicio(n + 1, '✏️', 'Resuelve el problema:',
                   problema('En una caja hay <b>4 lápices rojos</b>, <b>3 verdes</b> y <b>5 azules</b>. Sacas uno sin mirar. '
                            '¿Qué probabilidad hay de sacar un lápiz <b>verde</b>?'))
    return e1 + e3


def prob_f3(n):
    items = [('Sacar una bola roja de una bolsa con <b>solo bolas rojas</b>', 'seguro'),
             ('Sacar un <b>6</b> al lanzar un dado', 'posible'),
             ('Sacar una bola verde de una bolsa con bolas <b>rojas y azules</b>', 'imposible'),
             ('Sacar un número <b>mayor que 0</b> al lanzar un dado', 'seguro')]
    assert all(1 <= x <= 6 for x in range(1, 7)) and all(x > 0 for x in range(1, 7))
    cuerpo = mira(fila(f'Sacar un <b>0</b> al lanzar un dado → {c("imposible", 140)}'))
    cuerpo += ''.join(fila(f'{t} → {c(w=140)}') for t, _ in items)
    e1 = ejercicio(n, '🎲', 'Escribe si cada suceso es <b>seguro</b>, <b>posible</b> o <b>imposible</b>:', cuerpo)
    casos = [(1, 5), (4, 5), (7, 8), (2, 10)]
    sol = ['0' if a / b < .5 else '1' for a, b in casos]
    for a, b in casos:
        assert a / b != .5
    assert sol == ['0', '1', '1', '0']
    cuerpo = mira(fila(f'{frac(1, 6)} → está más cerca del {c(0, 50)}'))
    cuerpo += grid([f'{frac(a, b)} → más cerca del {c(w=50)}' for a, b in casos])
    e2 = ejercicio(n + 1, '📍', 'Escribe si cada probabilidad está más cerca del <b>0</b> (imposible) o del <b>1</b> (seguro):', cuerpo)
    return e1 + e2


def prob_f4(n):
    casos = [(3, 5, 8), (2, 2, 5), (7, 4, 10), (1, 3, 4)]
    sig = ['<' if a < b else '>' if a > b else '=' for a, b, _ in casos]
    assert sig == ['<', '=', '>', '<']
    cuerpo = mira(fila(f'{frac(4, 6)} {c("&gt;", 40)} {frac(2, 6)}'))
    cuerpo += grid([f'{frac(a, d)} {c(w=40)} {frac(b, d)}' for a, b, d in casos])
    e1 = ejercicio(n, '⚖️', 'Compara estas probabilidades con <b>&gt;</b>, <b>&lt;</b> o <b>=</b>:', cuerpo)
    bol = [ROJO] * 2 + [AZUL] * 5 + [VERDE]
    assert len(bol) == 8
    orden = sorted([('verde', 1), ('roja', 2), ('azul', 5)], key=lambda x: x[1])
    assert [x[0] for x in orden] == ['verde', 'roja', 'azul']
    tab = tabla(['Color', 'Probabilidad'], ['Verde', fc(1, 8)], [('Roja', fc()), ('Azul', fc())])
    cuerpo = centro(bolsa(bol, 130) + tab)
    cuerpo += fila(f'Ordena de <b>menos</b> a <b>más</b> probable: {l(w=100)} &lt; {l(w=100)} &lt; {l(w=100)}')
    e2 = ejercicio(n + 1, '🛍️', 'Sacas una bola sin mirar. Escribe la probabilidad de cada color. La primera fila es el modelo:', cuerpo)
    return e1 + e2


def prob_f5(n):
    casos = [4, 1, 6, 0]
    nombres = {4: f'que sacar roja sea {frac(4, 6)}', 1: f'que sacar roja sea {frac(1, 6)}', 6: 'que sacar roja sea <b>seguro</b>',
               0: 'que sacar roja sea <b>imposible</b>'}
    bolsas = ''.join(f'<div style="text-align:center;font-size:14px;font-weight:700;width:150px">{bolsa([BLANCO] * 6, 112, True)}<br>{nombres[k]}</div>'
                     for k in casos)
    cuerpo = mira(centro(bolsa([ROJO] * 3 + [BLANCO] * 3, 80, True) +
                         f'<span style="font-size:17px">que sacar roja sea {frac(3, 6)} → 3 bolas rojas de 6</span>'))
    cuerpo += f'<div style="display:flex;justify-content:space-around">{bolsas}</div>'
    e1 = ejercicio(n, '🖍️', 'Cada bolsa tiene <b>6 bolas</b>. Colorea de <b>rojo</b> las que hagan falta para que se cumpla lo que se pide:', cuerpo)
    items = [(10, 7, 10, f'que sacar roja sea {frac(7, 10)}'), (5, 5, 5, 'que sacar roja sea <b>seguro</b>')]
    for tot, r, _, _ in items:
        assert 0 <= r <= tot
    cuerpo = mira(fila(f'Bolsa de <b>8 bolas</b>, que sacar roja sea {frac(3, 8)} → {c(3, 44)} rojas y {c(5, 44)} azules'))
    cuerpo += ''.join(fila(f'Bolsa de <b>{t} bolas</b>, {txt} → {c(w=44)} rojas y {c(w=44)} azules') for t, _, _, txt in items)
    e2 = ejercicio(n + 1, '🎯', 'Escribe cuántas bolas <b>rojas</b> y cuántas <b>azules</b> tienes que meter en cada bolsa:', cuerpo)
    return e1 + e2


def prob_f6(n):
    bol = [ROJO] * 4 + [AZUL] + [VERDE] * 3
    assert len(bol) == 8
    filas = [('Sacar <b>roja</b>', '', '', fc()), ('Sacar <b>verde</b>', '', '', fc()), ('Sacar <b>amarilla</b>', '', '', fc())]
    e1 = ejercicio(n, '🛍️', 'Sacas una bola <b>sin mirar</b>. Completa la tabla. La primera fila es el modelo:',
                   centro(bolsa(bol, 130) + tabla(['Suceso', 'Favorables', 'Posibles', 'Probabilidad'],
                                                  ['Sacar <b>azul</b>', 1, 8, fc(1, 8)], filas)))
    assert 6 > 2
    e2 = ejercicio(n + 1, '🍬', 'Resuelve el problema:',
                   problema('En un bote hay <b>6 caramelos de fresa</b> y <b>2 de limón</b>. Sacas uno sin mirar. '
                            '¿Qué probabilidad hay de sacar uno de fresa? ¿Y de limón? ¿Qué es más probable?'))
    return e1 + e2


# ───────────── Tablas y frecuencia ─────────────
def tf_f1(n):
    casos = [9, 13, 4, 16]
    assert 7 == 5 + 2
    cuerpo = mira(fila(f'{palotes(7)} → frecuencia {c(7)}'))
    cuerpo += grid([f'{palotes(k)} → {c()}' for k in casos])
    e1 = ejercicio(n, '✋', 'Escribe la <b>frecuencia</b> que indica cada recuento:', cuerpo)
    datos = list('PBMPCPBMPBPC')
    nombres = {'P': 'Pelota', 'B': 'Bici', 'M': 'Muñeca', 'C': 'Coche'}
    cnt = Counter(datos)
    assert cnt == {'P': 5, 'B': 3, 'M': 2, 'C': 2} and len(datos) == 12
    cuerpo = (f'<div class="x56-fila" style="text-align:center;letter-spacing:2px">{lista(datos)}</div>'
              '<div style="text-align:center;font-size:14px">P = Pelota · B = Bici · M = Muñeca · C = Coche</div>')
    cuerpo += centro(tabla(['Juguete', 'Recuento', 'Frecuencia'], ['Pelota', palotes(5), 5],
                           [(nombres[k], '<span style="display:inline-block;width:110px"></span>', '') for k in 'BMC']
                           + [('<b>TOTAL</b>', '—', '')]))
    e2 = ejercicio(n, '🧸', 'Juguete favorito de 12 niños. Haz el recuento, escribe la frecuencia y el <b>TOTAL</b>. La primera fila es el modelo:', cuerpo)
    return e2


def acum(xs):
    out, s = [], 0
    for x in xs:
        s += x
        out.append(s)
    return out


def tf_f3(n):
    meses = ['Enero', 'Febrero', 'Marzo']
    fr = [6, 8, 5]
    assert acum(fr) == [6, 14, 19]
    assert acum([3, 4, 2]) == [3, 7, 9]
    cuerpo = mira(fila(f'Frecuencias 3, 4, 2 → acumuladas {c(3, 40)} {c(7, 40)} {c(9, 40)} &nbsp;(3 + 4 = 7; 7 + 2 = 9)'))
    cuerpo += centro(tabla(['Mes', 'Frecuencia', 'Frecuencia acumulada'], None,
                           [(m, f, '') for m, f in zip(meses, fr)] + [('<b>TOTAL</b>', '', '—')]))
    e1 = ejercicio(n, '📖', 'Libros que ha leído Sergio cada mes. Completa la <b>frecuencia acumulada</b> y el <b>TOTAL</b>:', cuerpo)
    v = [12, 15, 9]
    assert acum(v) == [12, 27, 36]
    e2 = ejercicio(n + 1, '🍦', 'Resuelve el problema:',
                   problema('Una heladería vendió <b>12 helados</b> el lunes, <b>15</b> el martes y <b>9</b> el miércoles. '
                            '¿Cuántos helados llevaba vendidos al acabar el martes? ¿Y al acabar el miércoles?'))
    return e1 + e2


def tf_f6(n):
    filas = [('Lunes', 14, 8), ('Martes', 11, 16)]
    tot = [(a + b) for _, a, b in filas]
    col = [sum(f[1] for f in filas), sum(f[2] for f in filas)]
    assert tot == [22, 27] and col == [25, 24] and sum(tot) == sum(col) == 49
    cab = '<tr><th></th><th>Cuentos</th><th>Cómics</th><th>TOTAL</th></tr>'
    f1 = '<tr><td><b>Lunes</b></td><td>14</td><td>8</td><td style="color:#2e7d4f;font-weight:800;background:#f7fbf8">22</td></tr>'
    f2 = '<tr><td><b>Martes</b></td><td>11</td><td>16</td><td></td></tr>'
    f3 = '<tr><td><b>TOTAL</b></td><td></td><td></td><td></td></tr>'
    cuerpo = (f'<div style="font-size:14px;margin:0 0 4px">El total del lunes ya está hecho como modelo: 14 + 8 = 22.</div>'
              + centro(f'<table class="x56-tab">{cab}{f1}{f2}{f3}</table>'))
    e1 = ejercicio(n, '📚', 'Libros prestados en la biblioteca, en una tabla de <b>doble entrada</b>. Completa todos los totales:', cuerpo)
    assert 14 + 11 == 25
    e2 = ejercicio(n + 1, '🔎', 'Resuelve el problema con la tabla de los libros:',
                   problema('¿Cuántos <b>cuentos</b> se prestaron entre el lunes y el martes? ¿Se prestaron más cuentos o más cómics?'))
    return e1


# ───────────── Circunferencia y círculo ─────────────
def rd(casos):
    out = []
    for t, v in casos:
        out.append(v * 2 if t == 'r' else v // 2)
        if t == 'd':
            assert v % 2 == 0
    return out


def circ_f1(n):
    casos = [('r', 8), ('d', 18), ('r', 20), ('d', 60)]
    assert rd(casos) == [16, 9, 40, 30]

    def txt(t, v):
        return (f'Radio {v} cm → diámetro {c(w=60)} cm' if t == 'r' else f'Diámetro {v} cm → radio {c(w=60)} cm')
    cuerpo = mira(fila(f'Radio 6 cm → diámetro {c(12, 60)} cm &nbsp;(2 × 6 = 12)'))
    cuerpo += grid([txt(t, v) for t, v in casos])
    e1 = ejercicio(n, '⭕', 'Calcula lo que falta. Recuerda: el diámetro es el <b>doble</b> del radio y el radio es la <b>mitad</b> del diámetro:', cuerpo)
    items = ['Un aro de gimnasia', 'Una galleta redonda', 'El borde de un plato', 'Una moneda']
    sol = ['circunferencia', 'círculo', 'circunferencia', 'círculo']
    assert len(items) == len(sol)
    cuerpo = mira(fila(f'Un anillo → {c("circunferencia", 170)} &nbsp;(solo es la línea)'))
    cuerpo += grid([f'{x} → {c(w=135)}' for x in items])
    e2 = ejercicio(n + 1, '🍪', 'Escribe si cada objeto se parece a una <b>circunferencia</b> (solo la línea) o a un <b>círculo</b> (toda la figura):', cuerpo)
    assert 30 * 2 == 60
    e3 = ejercicio(n + 2, '🚲', 'Resuelve el problema:',
                   problema('El radio de la rueda de una bicicleta mide <b>30 cm</b>. ¿Cuánto mide su diámetro?'))
    return e1 + e2


def tarta_lisa(partes, tam):
    """Como tarta(), pero los radios solo se ven donde cambia el color (un sector, no partes iguales)."""
    sv = tarta(partes, tam).replace('stroke-width="1.3"', 'stroke-width="0"')
    k = len(partes)
    rad = ''
    for i in range(k):
        if partes[i] != partes[i - 1]:
            a = -math.pi / 2 + 2 * math.pi * i / k
            rad += (f'<line x1="60" y1="60" x2="{60 + 46 * math.cos(a):.2f}" y2="{60 + 46 * math.sin(a):.2f}" '
                    'stroke="#1F3D2B" stroke-width="2"/>')
    return sv.replace('</svg>', rad + '</svg>')


def circ_f3(n):
    casos = [(1, 2, 'semicírculo', AZUL), (1, 6, 'sector circular', VERDE), (3, 8, 'sector circular', AMAR)]
    ej2 = {(1, 4), (1, 2), (1, 3)}   # fracciones que ya pide el ej. 2 de la ficha
    assert not {(a, b) for a, b, *_ in casos[1:]} & ej2 and (3, 4) not in ej2
    tartas = ''.join(
        f'<div style="text-align:center">{tarta([col] * a + [BLANCO] * (b - a), 104)}'
        f'<br>{c(w=150)}<br>{fc()} <span style="font-size:14px;font-weight:700">del círculo</span></div>'
        for a, b, _, col in casos)
    mod = tarta([ROJO] * 3 + [BLANCO], 80)
    cuerpo = mira(centro(mod + f'<span style="font-size:17px">{c("sector circular", 150)} · {fc(3, 4)} del círculo</span>'))
    cuerpo += f'<div style="display:flex;justify-content:space-around">{tartas}</div>'
    e1 = ejercicio(n, '🥧', 'Escribe el nombre de la parte <b>coloreada</b> (semicírculo o sector circular) y qué fracción del círculo es:', cuerpo)
    assert 8 - 3 == 5
    e2 = ejercicio(n + 1, '🍕', 'Resuelve el problema:',
                   problema('Una pizza redonda se corta en <b>8 sectores iguales</b>. Luis se come <b>3</b>. '
                            '¿Qué fracción de la pizza queda?'))
    return e1


def circ_f6(n):
    casos = [('r', 7), ('d', 20), ('r', 11), ('d', 32)]
    assert rd(casos) == [14, 10, 22, 16]

    def txt(t, v):
        return (f'Radio {v} cm → diámetro {c(w=60)} cm' if t == 'r' else f'Diámetro {v} cm → radio {c(w=60)} cm')
    cuerpo = mira(fila(f'Diámetro 10 cm → radio {c(5, 60)} cm &nbsp;(10 : 2 = 5)'))
    cuerpo += grid([txt(t, v) for t, v in casos])
    e1 = ejercicio(n, '⭕', 'Calcula el radio o el diámetro que falta:', cuerpo)
    items = ['Una pulsera', 'Una tapa de bote', 'El borde de un reloj redondo', 'Un posavasos redondo']
    sol = ['circunferencia', 'círculo', 'circunferencia', 'círculo']
    assert len(items) == len(sol)
    cuerpo = mira(fila(f'Un aro de baloncesto → {c("circunferencia", 170)} &nbsp;(solo es la línea)'))
    cuerpo += grid([f'{x} → {c(w=135)}' for x in items])
    e2 = ejercicio(n + 1, '🔍', 'Escribe si cada objeto se parece a una <b>circunferencia</b> (solo la línea) o a un <b>círculo</b> (toda la figura):', cuerpo)
    assert 120 // 2 == 60
    e3 = ejercicio(n + 2, '🍽️', 'Resuelve el problema:',
                   problema('Una mesa redonda mide <b>120 cm</b> de diámetro. ¿Cuánto mide su radio?'))
    return e1 + e2


B = '4/matematicas/estadistica/'
EXTRAS = {
    B + 'graficos-de-barras-y-lineales/ficha-3.html': gbl_f3,
    B + 'graficos-de-barras-y-lineales/ficha-6.html': gbl_f6,
    B + 'graficos-de-sectores/ficha-2.html': sec_f2,
    B + 'graficos-de-sectores/ficha-4.html': sec_f4,
    B + 'graficos-de-sectores/ficha-5.html': sec_f5,
    B + 'graficos-de-sectores/ficha-6.html': sec_f6,
    B + 'moda-y-rango/ficha-1.html': moda_f1,
    B + 'moda-y-rango/ficha-3.html': moda_f3,
    B + 'moda-y-rango/ficha-4.html': moda_f4,
    B + 'moda-y-rango/ficha-5.html': moda_f5,
    B + 'moda-y-rango/ficha-6.html': moda_f6,
    B + 'probabilidad/ficha-1.html': prob_f1,
    B + 'probabilidad/ficha-2.html': prob_f2,
    B + 'probabilidad/ficha-3.html': prob_f3,
    B + 'probabilidad/ficha-4.html': prob_f4,
    B + 'probabilidad/ficha-5.html': prob_f5,
    B + 'probabilidad/ficha-6.html': prob_f6,
    B + 'tablas-y-frecuencia/ficha-1.html': tf_f1,
    B + 'tablas-y-frecuencia/ficha-3.html': tf_f3,
    B + 'tablas-y-frecuencia/ficha-6.html': tf_f6,
    '4/matematicas/geometria/circunferencia-y-circulo/ficha-1.html': circ_f1,
    '4/matematicas/geometria/circunferencia-y-circulo/ficha-3.html': circ_f3,
    '4/matematicas/geometria/circunferencia-y-circulo/ficha-6.html': circ_f6,
}

if __name__ == '__main__':
    for k, fn in EXTRAS.items():
        fn(1)
    print('ok', len(EXTRAS))
