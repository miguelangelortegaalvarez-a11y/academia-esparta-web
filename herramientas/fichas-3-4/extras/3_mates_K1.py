"""Ejercicios nuevos para la última página: 3º Mates · estadística y geometría (lote K1).

Mismo estilo que extras56.py: todo lo que se imprime se calcula aquí y se comprueba con assert.

⚠️ Las fichas de geometría de 3º numeran los ejercicios SIN punto («1», no «1.»): extras56.py no
encuentra el número y no puede con ellas. Para esas se aplica con este mismo fichero:
    python3 herramientas/fichas-3-4/extras/3_mates_K1.py <ruta relativa a recursos/primaria> [...]
(las de estadística, con extras56.py como siempre; este fichero también sirve para ellas).
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, ejercicio, mira, problema  # noqa: E402
import extras56  # noqa: E402


def ejercicio(num, emo, enunciado, cuerpo):  # noqa: F811
    """extras56.ejercicio + marca x56 en el enunciado: así quitar() lo encuentra aunque el cuerpo no lleve clases x56."""
    h = extras56.ejercicio(num, emo, enunciado, cuerpo)
    assert h.count('<span class="txt-flex">') == 1
    return h.replace('<span class="txt-flex">', '<span class="txt-flex x56-e">')

COL = [('#fbd0cb', '#c0392b'), ('#cfe3fa', '#2f6fb5'), ('#cdeec8', '#3d8a37'),
       ('#fde9a8', '#b7791f'), ('#e9d5ff', '#7e22ce'), ('#fed7aa', '#c2410c')]
LINEA = '#b9d3c1'
TINTA = '#1F3D2B'
HORA, MINUTO = '#d64541', '#2f6fd6'


# ───────────────────────── ayudantes ─────────────────────────
def ejercicio_g(num, emo, enunciado, cuerpo):
    """Como extras56.ejercicio, pero con el número sin punto (así numeran las fichas de geometría de 3º)."""
    return (f'<div class="ej-blq"><div class="mz"><div class="ej-block">'
            f'<div class="ej-enunciado"><span class="num">{num}</span><span class="ej-emo">{emo}</span>'
            f'<span class="txt-flex x56-e"> {enunciado}</span></div>{cuerpo}</div></div></div>')


def T(t, x, y, size=13, anchor='middle', fill=TINTA):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="700" text-anchor="{anchor}" '
            f'fill="{fill}" font-family="Nunito,sans-serif">{t}</text>')


def svg(w, h, inner, extra=''):
    return f'<svg viewBox="0 0 {w} {h}" style="width:{w}px;height:{h}px;vertical-align:middle{extra}">{inner}</svg>'


def tabla(cab, modelos, filas, extra=''):
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>'
    o = ''.join('<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in modelos)
    r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas)
    return f'<table class="x56-tab"{extra}>{h}{o}{r}</table>'


def fila(x):
    return f'<div class="x56-fila">{x}</div>'


def lado(a, b, gap=28):
    return (f'<div style="display:flex;gap:{gap}px;align-items:center;justify-content:center;margin:4px 0">'
            f'{a}{b}</div>')


def pill(t, ok=False):
    if ok:
        return (f'<span style="display:inline-block;border:2.5px solid #2e7d4f;color:#2e7d4f;border-radius:16px;'
                f'padding:0 9px;margin:0 3px;font-size:15px;font-weight:800;line-height:1.5">{t}</span>')
    return (f'<span style="display:inline-block;border:1.5px solid #9bb5a4;border-radius:16px;padding:0 9px;'
            f'margin:0 3px;font-size:15px;font-weight:700;line-height:1.5">{t}</span>')


def rodea(opts, ok=None):
    assert ok is None or ok in opts
    return ''.join(pill(o, o == ok) for o in opts)


def preg(txt, w=200, op=False):
    return fila(f'{txt} ' + ('Operación: ' if op else '') + l(w=w))


def cols(items, n=2, gap=24):
    return (f'<div style="display:grid;grid-template-columns:repeat({n},1fr);gap:6px {gap}px">'
            + ''.join(f'<div>{x}</div>' for x in items) + '</div>')


def figs(items, w=150):
    """Fila de dibujos con su rótulo / respuesta debajo."""
    cel = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:{w}px">'
                  f'{d}<div style="font-size:16px;text-align:center">{t}</div></div>' for d, t in items)
    return f'<div style="display:flex;justify-content:space-around;align-items:flex-end;margin:6px 0 4px">{cel}</div>'


# ───────────── gráficos ─────────────
def barras(datos, paso, tope, dibujar=None, w=340, h=214, titulo=None):
    """Gráfico de barras. dibujar = índices de las barras que se pintan (None = todas)."""
    assert tope % paso == 0 and all(v % paso == 0 and 0 < v <= tope for _, v in datos)
    izq, arr, abj = 36, 12, 28
    pw, ph = w - izq - 10, h - arr - abj
    k = tope // paso
    u = ph / k
    y0 = arr + ph
    s = ''
    for i in range(1, k + 1):
        y = y0 - i * u
        s += f'<line x1="{izq}" y1="{y:.1f}" x2="{w - 6}" y2="{y:.1f}" stroke="{LINEA}" stroke-width="1"/>'
    slot = pw / len(datos)
    bw = min(40, slot * 0.55)
    for j, (nom, v) in enumerate(datos):
        cx = izq + slot * (j + 0.5)
        if dibujar is None or j in dibujar:
            f, st = COL[j % len(COL)]
            hh = v / paso * u
            s += (f'<rect x="{cx - bw / 2:.1f}" y="{y0 - hh:.1f}" width="{bw:.1f}" height="{hh:.1f}" '
                  f'fill="{f}" stroke="{st}" stroke-width="1.8"/>')
        s += T(nom, cx, y0 + 18, 13)
    s += f'<line x1="{izq}" y1="{arr - 4}" x2="{izq}" y2="{y0}" stroke="{TINTA}" stroke-width="2"/>'
    s += f'<line x1="{izq}" y1="{y0}" x2="{w - 6}" y2="{y0}" stroke="{TINTA}" stroke-width="2"/>'
    for i in range(0, k + 1):
        s += T(i * paso, izq - 6, y0 - i * u + 4.5, 13, 'end')
    g = svg(w, h, s)
    if titulo:
        g = f'<div style="text-align:center;font-weight:800;font-size:15px;color:{TINTA}">{titulo}</div>' + g
    return f'<div>{g}</div>'


def lineal(datos, paso, tope, w=350, h=214, titulo=None):
    assert tope % paso == 0 and all(v % paso == 0 and 0 <= v <= tope for _, v in datos)
    izq, arr, abj = 36, 12, 28
    pw, ph = w - izq - 14, h - arr - abj
    k = tope // paso
    u = ph / k
    y0 = arr + ph
    s = ''
    slot = pw / len(datos)
    pts = []
    for j, (nom, v) in enumerate(datos):
        cx = izq + slot * (j + 0.5)
        pts.append((cx, y0 - v / paso * u))
        s += f'<line x1="{cx:.1f}" y1="{arr}" x2="{cx:.1f}" y2="{y0}" stroke="{LINEA}" stroke-width="1"/>'
        s += T(nom, cx, y0 + 18, 13)
    for i in range(1, k + 1):
        y = y0 - i * u
        s += f'<line x1="{izq}" y1="{y:.1f}" x2="{w - 6}" y2="{y:.1f}" stroke="{LINEA}" stroke-width="1"/>'
    s += f'<line x1="{izq}" y1="{arr - 4}" x2="{izq}" y2="{y0}" stroke="{TINTA}" stroke-width="2"/>'
    s += f'<line x1="{izq}" y1="{y0}" x2="{w - 6}" y2="{y0}" stroke="{TINTA}" stroke-width="2"/>'
    for i in range(0, k + 1):
        s += T(i * paso, izq - 6, y0 - i * u + 4.5, 13, 'end')
    s += ('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) +
          '" fill="none" stroke="#2f6fb5" stroke-width="3" stroke-linejoin="round"/>')
    s += ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fbd0cb" stroke="#c0392b" stroke-width="2"/>'
                 for x, y in pts)
    g = svg(w, h, s)
    if titulo:
        g = f'<div style="text-align:center;font-weight:800;font-size:15px;color:{TINTA}">{titulo}</div>' + g
    return f'<div>{g}</div>'


def palotes(k):
    """Recuento con palotes: grupos de 5 (4 de pie y el 5.º cruzado)."""
    s, x = '', 4
    for g in range(k // 5):
        for i in range(4):
            s += f'<line x1="{x + i * 7}" y1="4" x2="{x + i * 7}" y2="24" stroke="{TINTA}" stroke-width="2.2"/>'
        s += f'<line x1="{x - 3}" y1="20" x2="{x + 24}" y2="8" stroke="{TINTA}" stroke-width="2.2"/>'
        x += 38
    for i in range(k % 5):
        s += f'<line x1="{x + i * 7}" y1="4" x2="{x + i * 7}" y2="24" stroke="{TINTA}" stroke-width="2.2"/>'
    x += 7 * (k % 5)
    return svg(max(x, 10), 28, s)


# ───────────── probabilidad ─────────────
BOLA = {'r': '🔴', 'a': '🔵', 'v': '🟢', 'm': '🟡'}
RUL = {'azul': COL[1], 'verde': COL[2], 'amarillo': COL[3]}


def bolsa(bolas, nombre=None):
    b = ''.join(f'<span>{BOLA[x]}</span>' for x in bolas)
    cab = (f'<div style="font-size:14px;font-weight:800;color:{TINTA};text-align:center">{nombre}</div>'
           if nombre else '')
    return (f'<div>{cab}<div style="width:132px;min-height:74px;box-sizing:border-box;margin:0 auto;border:2px solid #b7791f;'
            f'background:#fde9a8;border-radius:16px 16px 42px 42px;display:flex;flex-wrap:wrap;'
            f'justify-content:center;align-content:center;gap:1px;padding:8px 10px;font-size:20px;'
            f'line-height:1.15">{b}</div></div>')


def ruleta(sectores, r=46):
    cx = cy = r + 4
    s = ''
    nsec = len(sectores)
    for i, col in enumerate(sectores):
        a1 = math.radians(-90 + 360 * i / nsec)
        a2 = math.radians(-90 + 360 * (i + 1) / nsec)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        f, st = RUL[col]
        s += (f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f} Z" fill="{f}" '
              f'stroke="#6f8a78" stroke-width="1.4"/>')
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TINTA}" stroke-width="2"/>'
    s += (f'<line x1="{cx}" y1="{cy}" x2="{cx + 22}" y2="{cy - 22}" stroke="{TINTA}" stroke-width="3" '
          f'stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="4" fill="{TINTA}"/>')
    return svg(2 * r + 8, 2 * r + 8, s)


def cuenta(sectores):
    d = {}
    for x in sectores:
        d[x] = d.get(x, 0) + 1
    return d


def mas(d):
    m = max(d.values())
    ks = [k for k, v in d.items() if v == m]
    assert len(ks) == 1
    return ks[0]


def menos(d):
    m = min(d.values())
    ks = [k for k, v in d.items() if v == m]
    assert len(ks) == 1
    return ks[0]


# ───────────── geometría ─────────────
def reloj(h, r=40):
    """Reloj en punto: horaria ROJA en su sitio (h + 0/60), minutera AZUL arriba."""
    cx = cy = r + 4
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fde9a8" stroke="#b7791f" stroke-width="2.2"/>'
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x1, y1 = cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a)
        x2, y2 = cx + (r - 1) * math.cos(a), cy + (r - 1) * math.sin(a)
        s += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#b7791f" '
              f'stroke-width="{2.4 if i % 3 == 0 else 1.4}"/>')
    m = 0
    am = math.radians(m * 6 - 90)
    s += (f'<line x1="{cx}" y1="{cy}" x2="{cx + (r - 8) * math.cos(am):.1f}" y2="{cy + (r - 8) * math.sin(am):.1f}" '
          f'stroke="{MINUTO}" stroke-width="3" stroke-linecap="round"/>')
    ah = math.radians(((h % 12) + m / 60) * 30 - 90)
    s += (f'<line x1="{cx}" y1="{cy}" x2="{cx + (r - 19) * math.cos(ah):.1f}" y2="{cy + (r - 19) * math.sin(ah):.1f}" '
          f'stroke="{HORA}" stroke-width="4.5" stroke-linecap="round"/>')
    for k, t in ((0, '12'), (3, '3'), (6, '6'), (9, '9')):
        a = math.radians(k * 30 - 90)
        s += (f'<text x="{cx + (r - 14) * math.cos(a):.1f}" y="{cy + (r - 14) * math.sin(a) + 4.5:.1f}" font-size="12" '
              f'font-weight="800" text-anchor="middle" fill="{TINTA}" stroke="#fde9a8" stroke-width="3.5" '
              f'paint-order="stroke" font-family="Nunito,sans-serif">{t}</text>')
    s += f'<circle cx="{cx}" cy="{cy}" r="3" fill="{TINTA}"/>'
    return svg(2 * r + 8, 2 * r + 8, s)


def grados_reloj(h):
    g = (h % 12) * 30
    return min(g, 360 - g)


def clase(g):
    return 'agudo' if 0 < g < 90 else 'recto' if g == 90 else 'obtuso' if g < 180 else 'llano'


def angulo(g, rot=0, L=50, w=124, h=96):
    """Ángulo de g grados: un lado en la dirección rot y el otro girado g grados (hacia arriba)."""
    if g == 180:
        cx, cy = w / 2, h - 24
    elif g > 90:
        cx, cy = w / 2 + 8, h - 18
    else:
        cx, cy = 26, h - 18
    a1, a2 = math.radians(rot), math.radians(rot + g)
    p1 = (cx + L * math.cos(a1), cy - L * math.sin(a1))
    p2 = (cx + L * math.cos(a2), cy - L * math.sin(a2))
    s = (f'<line x1="{cx}" y1="{cy}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="#2f6fb5" stroke-width="2.6" stroke-linecap="round"/>'
         f'<line x1="{cx}" y1="{cy}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#2f6fb5" stroke-width="2.6" stroke-linecap="round"/>')
    if g == 90:
        q = 13
        u = (math.cos(a1), -math.sin(a1))
        v = (math.cos(a2), -math.sin(a2))
        s += (f'<path d="M{cx + q * u[0]:.1f},{cy + q * u[1]:.1f} L{cx + q * (u[0] + v[0]):.1f},{cy + q * (u[1] + v[1]):.1f} '
              f'L{cx + q * v[0]:.1f},{cy + q * v[1]:.1f}" fill="none" stroke="#c0392b" stroke-width="1.8"/>')
    else:
        r = 16
        e1 = (cx + r * math.cos(a1), cy - r * math.sin(a1))
        e2 = (cx + r * math.cos(a2), cy - r * math.sin(a2))
        big = 1 if g > 180 else 0
        s += (f'<path d="M{e1[0]:.1f},{e1[1]:.1f} A{r},{r} 0 {big} 0 {e2[0]:.1f},{e2[1]:.1f}" fill="none" '
              f'stroke="#c0392b" stroke-width="1.8"/>')
    s += f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{TINTA}"/>'
    for x, y in (p1, p2):
        assert -1 <= x <= w + 1 and -1 <= y <= h + 1, (g, rot, x, y)
    return svg(w, h, s)


def pol(pts, k=0):
    f, st = COL[k % len(COL)]
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{f}" stroke="{st}" stroke-width="2.4" stroke-linejoin="round"/>'


def regular(nl, r, cx, cy, rot=-90):
    return [(cx + r * math.cos(math.radians(rot + 360 * i / nl)), cy + r * math.sin(math.radians(rot + 360 * i / nl)))
            for i in range(nl)]


def angulos_int(p):
    out = []
    for i in range(len(p)):
        a, b, c_ = p[i - 1], p[i], p[(i + 1) % len(p)]
        u = (a[0] - b[0], a[1] - b[1])
        v = (c_[0] - b[0], c_[1] - b[1])
        cos = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
        out.append(round(math.degrees(math.acos(max(-1, min(1, cos)))), 3))
    return out


def contar(p, tipo):
    gs = angulos_int(p)
    # nada de ángulos dudosos: lejos de 90° salvo los rectos exactos
    assert all(abs(g - 90) < 1e-6 or abs(g - 90) > 12 for g in gs), gs
    return sum(1 for g in gs if clase(90 if abs(g - 90) < 1e-6 else g) == tipo)


def circ(r=40, extra='', w=None):
    w = w or 2 * r + 12
    cx = cy = r + 6
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#cfe3fa" stroke="#2f6fb5" stroke-width="2.4"/>' + extra
    return svg(w, 2 * r + 12, s)


def seg(p, q, col='#c0392b', sw=3):
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{col}" '
            f'stroke-width="{sw}" stroke-linecap="round"/>')


def punto(p, col=TINTA, r=3.2):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{col}"/>'


def en_circ(r, grados, cx=None):
    cx = r + 6 if cx is None else cx
    a = math.radians(grados)
    return (cx + r * math.cos(a), r + 6 - r * math.sin(a))


def cuadricula(cols_, rows, celdas, t=22):
    w, h = cols_ * t, rows * t
    s = ''
    for (x, y) in celdas:
        s += f'<rect x="{x * t}" y="{y * t}" width="{t}" height="{t}" fill="#cdeec8"/>'
    for i in range(cols_ + 1):
        s += f'<line x1="{i * t}" y1="0" x2="{i * t}" y2="{h}" stroke="{LINEA}" stroke-width="1"/>'
    for j in range(rows + 1):
        s += f'<line x1="0" y1="{j * t}" x2="{w}" y2="{j * t}" stroke="{LINEA}" stroke-width="1"/>'
    for (x, y) in celdas:
        for dx, dy, x1, y1, x2, y2 in ((0, -1, 0, 0, 1, 0), (0, 1, 0, 1, 1, 1), (-1, 0, 0, 0, 0, 1), (1, 0, 1, 0, 1, 1)):
            if (x + dx, y + dy) not in celdas:
                s += (f'<line x1="{(x + x1) * t}" y1="{(y + y1) * t}" x2="{(x + x2) * t}" y2="{(y + y2) * t}" '
                      f'stroke="#3d8a37" stroke-width="2.6" stroke-linecap="round"/>')
    return f'<svg viewBox="-2 -2 {w + 4} {h + 4}" style="width:{w + 4}px;height:{h + 4}px">{s}</svg>'


def perim_celdas(celdas):
    return sum(1 for (x, y) in celdas for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + dx, y + dy) not in celdas)


def rect_celdas(a, b, x0=0, y0=0):
    return {(x0 + i, y0 + j) for i in range(a) for j in range(b)}


# ═════════════════ Gráficos de barras ═════════════════
def _leer_barras(n, emo, intro, cat, cant, datos, paso, tope, titulo):
    th = tabla([cat, cant], [(datos[0][0], datos[0][1])], [(d, '') for d, _ in datos[1:]])
    return ejercicio(n, emo, intro + ' Léelo y <b>completa la tabla</b>. La primera fila es el modelo:',
                     lado(barras(datos, paso, tope, titulo=titulo), th))


def _preguntas(n, emo, intro, modelo, items):
    cuerpo = mira(fila(modelo)) + ''.join(items)
    return ejercicio(n, emo, intro, cuerpo)


def barras_f1(n):
    d = [('Patos', 4), ('Vacas', 7), ('Ovejas', 2), ('Caballos', 5)]
    v = dict(d)
    assert min(v, key=v.get) == 'Ovejas' and sorted(v.values())[0] < sorted(v.values())[1]
    assert v['Vacas'] - v['Patos'] == 3 and v['Caballos'] - v['Ovejas'] == 3
    assert v['Patos'] + v['Caballos'] == 9 and sum(v.values()) == 18
    # que no se repitan los datos del ejercicio 1 (8, 5, 3, 6) ni del Recuerda (3, 5)
    e1 = _leer_barras(n, '🐄', 'Este gráfico muestra los <b>animales</b> que vio la clase en la granja.',
                      'Animal', 'Cantidad', d, 1, 8, 'Animales de la granja')
    e2 = _preguntas(n + 1, '✏️', '<b>Responde</b> mirando el gráfico de la granja:',
                    f'¿Cuántas vacas hay <b>más que</b> patos? → {l("7 − 4 = 3", 130)}',
                    [preg('a) ¿De qué animal hay <b>MENOS</b>?', 180),
                     preg('b) ¿Cuántos caballos hay <b>más que</b> ovejas?', op=True),
                     preg('c) ¿Cuántos patos y caballos hay <b>juntos</b>?', op=True),
                     preg('d) ¿Cuántos animales hay <b>EN TOTAL</b>?', op=True)])
    return e1 + e2


def barras_f2(n):
    d = [('Pelota', 5), ('Muñeca', 4), ('Coche', 7), ('Puzle', 2)]
    v = dict(d)
    assert max(v, key=v.get) == 'Coche'
    assert v['Coche'] - v['Muñeca'] == 3 and v['Pelota'] - v['Puzle'] == 3
    assert v['Muñeca'] + v['Puzle'] == 6 and sum(v.values()) == 18
    th = tabla(['Juguete', 'Niños'], [], [(a, b) for a, b in d])
    e1 = ejercicio(n, '🧸', 'En la tabla están los <b>juguetes favoritos</b> de la clase. <b>Dibuja</b> cada barra '
                   'hasta su número. La barra de la pelota ya está hecha: es el modelo.',
                   lado(th, barras(d, 1, 8, dibujar={0}, titulo='Juguetes favoritos')))
    e2 = _preguntas(n + 1, '✏️', 'Mira el gráfico que has dibujado y <b>responde</b>:',
                    f'¿Cuántos niños prefieren el coche <b>más que</b> la muñeca? → {l("7 − 4 = 3", 130)}',
                    [preg('a) ¿Qué juguete gusta a <b>MÁS</b> niños?', 180),
                     preg('b) ¿Cuántos niños prefieren la pelota <b>más que</b> el puzle?', op=True),
                     preg('c) ¿Cuántos niños han votado <b>EN TOTAL</b>?', op=True)])
    return e1 + e2


def barras_f3(n):
    d = [('3.º A', 10), ('3.º B', 6), ('3.º C', 14), ('3.º D', 8)]
    v = dict(d)
    assert min(v, key=v.get) == '3.º B'
    assert v['3.º C'] - v['3.º D'] == 6 and v['3.º A'] - v['3.º B'] == 4
    assert v['3.º B'] + v['3.º D'] == 14 and sum(v.values()) == 38
    e1 = _leer_barras(n, '📚', 'Este gráfico muestra los <b>libros</b> que leyó cada clase. ¡Ojo, el eje va '
                      'de <b>2 en 2</b>!', 'Clase', 'Libros', d, 2, 16, 'Libros leídos')
    e2 = _preguntas(n + 1, '✏️', '<b>Responde</b> mirando el gráfico de los libros:',
                    f'¿Cuántos libros leyó 3.º C <b>más que</b> 3.º D? → {l("14 − 8 = 6", 130)}',
                    [preg('a) ¿Qué clase leyó <b>MENOS</b> libros?', 180),
                     preg('b) ¿Cuántos libros leyó 3.º A <b>más que</b> 3.º B?', op=True),
                     preg('c) ¿Cuántos libros leyeron 3.º B y 3.º D <b>juntos</b>?', op=True),
                     preg('d) ¿Cuántos libros se leyeron <b>EN TOTAL</b>?', op=True)])
    return e1 + e2


def barras_f5(n):
    d = [('Eva', 12), ('Hugo', 4), ('Nora', 8), ('Iker', 10)]
    v = dict(d)
    assert min(v, key=v.get) == 'Hugo'
    assert v['Eva'] - v['Nora'] == 4 and v['Iker'] - v['Hugo'] == 6
    assert v['Hugo'] + v['Nora'] == 12 and sum(v.values()) == 34 and v['Iker'] // 2 == 5
    th = tabla(['Niño', 'Canicas'], [], [(a, b) for a, b in d])
    e1 = ejercicio(n, '🔵', 'Estas son las <b>canicas</b> de cada niño. El eje va de <b>2 en 2</b>: <b>dibuja</b> '
                   'cada barra hasta su número. La barra de Eva ya está hecha: es el modelo.',
                   lado(th, barras(d, 2, 14, dibujar={0}, titulo='Canicas')))
    e2 = _preguntas(n + 1, '✏️', 'Mira el gráfico que has dibujado y <b>calcula</b>:',
                    f'¿Cuántas canicas tiene Eva <b>más que</b> Nora? → {l("12 − 8 = 4", 130)}',
                    [preg('a) ¿Quién tiene <b>MENOS</b> canicas?', 180),
                     preg('b) ¿Cuántas canicas tiene Iker <b>más que</b> Hugo?', op=True),
                     preg('c) ¿Cuántos <b>cuadraditos</b> sube la barra de Iker?', 120)])
    return e1 + e2


def barras_f6(n):
    v = {'Rosa': 5, 'Tulipán': 8, 'Margarita': 6, 'Clavel': 3}   # datos del ejercicio 4 de la ficha
    assert max(v, key=v.get) == 'Tulipán'
    assert v['Margarita'] - v['Clavel'] == 3 and v['Tulipán'] - v['Clavel'] == 5
    assert v['Rosa'] + v['Margarita'] == 11 and sum(v.values()) == 22
    return _preguntas(n, '🌷', 'Mira el gráfico de las <b>flores</b> que has dibujado y <b>responde</b>:',
                      f'¿Cuántas margaritas hay <b>más que</b> claveles? → {l("6 − 3 = 3", 130)}',
                      [preg('a) ¿De qué flor hay <b>MÁS</b>?', 180),
                       preg('b) ¿Cuántos tulipanes hay <b>más que</b> claveles?', op=True),
                       preg('c) ¿Cuántas rosas y margaritas hay <b>juntas</b>?', op=True),
                       preg('d) ¿Cuántas flores hay <b>EN TOTAL</b> en el jardín?', op=True)])


# ═════════════════ Gráficos lineales ═════════════════
def tramo(a, b):
    return 'sube' if b > a else 'baja' if b < a else 'se mantiene'


def lin_f1(n):
    d = [('Lun', 3), ('Mar', 6), ('Mié', 6), ('Jue', 2), ('Vie', 5)]
    v = [x for _, x in d]
    largos = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes']
    th = tabla(['Día', 'Pájaros'], [(largos[0], v[0])], [(x, '') for x in largos[1:]])
    e1 = ejercicio(n, '🐦', 'Pablo contó los <b>pájaros</b> que vinieron al comedero cada día. Lee el gráfico y '
                   '<b>completa la tabla</b>. La primera fila es el modelo:',
                   lado(lineal(d, 1, 7, titulo='Pájaros en el comedero'), th))
    assert tramo(v[0], v[1]) == 'sube'
    sol = [tramo(v[i], v[i + 1]) for i in (1, 2, 3)]
    assert sol == ['se mantiene', 'baja', 'sube']
    assert v[4] - v[3] == 3
    items = [preg(f'{"abc"[i - 1]}) Del {largos[i].lower()} al {largos[i + 1].lower()}, la línea', 170)
             for i in (1, 2, 3)]
    items.append(preg('d) ¿Cuántos pájaros más vinieron el viernes que el jueves?', op=True))
    e2 = _preguntas(n + 1, '📈', 'Escribe si la línea <b>sube</b>, <b>baja</b> o <b>se mantiene</b> '
                    '(va recta), y responde:', f'Del lunes al martes, la línea {l("sube", 130)}', items)
    return e1 + e2


def lin_f3(n):
    d = [('Lun', 6), ('Mar', 10), ('Mié', 8), ('Jue', 14), ('Vie', 12)]
    v = dict(d)
    largos = {'Lun': 'Lunes', 'Mar': 'Martes', 'Mié': 'Miércoles', 'Jue': 'Jueves', 'Vie': 'Viernes'}
    th = tabla(['Día', 'Helados'], [('Lunes', 6)], [(largos[k], '') for k, _ in d[1:]])
    e1 = ejercicio(n, '🍦', 'El gráfico muestra los <b>helados</b> que vendió un puesto cada día. ¡Cada cuadradito '
                   'vale <b>2</b>! Léelo y <b>completa la tabla</b>. La primera fila es el modelo:',
                   lado(lineal(d, 2, 16, titulo='Helados vendidos'), th))
    assert v['Mar'] - v['Lun'] == 4
    assert min(v, key=v.get) == 'Lun' and v['Jue'] - v['Mié'] == 6
    assert tramo(v['Jue'], v['Vie']) == 'baja' and v['Mié'] + v['Jue'] == 22
    e2 = _preguntas(n + 1, '✏️', '<b>Responde</b> mirando el gráfico de los helados:',
                    f'¿Cuántos helados más se vendieron el martes que el lunes? → {l("10 − 6 = 4", 130)}',
                    [preg('a) ¿Qué día se vendieron <b>MENOS</b> helados?', 170),
                     preg('b) ¿Cuántos helados más se vendieron el jueves que el miércoles?', op=True),
                     preg('c) ¿Cuántos helados se vendieron el miércoles y el jueves <b>juntos</b>?', op=True)])
    return e1 + e2


def lin_f6(n):
    v = {'lunes': 3, 'martes': 5, 'miércoles': 4, 'jueves': 7, 'viernes': 6}   # datos del ejercicio 4
    assert tramo(v['lunes'], v['martes']) == 'sube'
    assert tramo(v['martes'], v['miércoles']) == 'baja' and tramo(v['miércoles'], v['jueves']) == 'sube'
    assert max(v, key=v.get) == 'jueves' and v['jueves'] - v['lunes'] == 4 and sum(v.values()) == 25
    return _preguntas(n, '📖', 'Mira el gráfico de los <b>libros</b> que has dibujado y <b>responde</b>:',
                      f'Del lunes al martes, ¿la línea sube o baja? → {l("sube", 110)} (de 3 a 5)',
                      [preg('a) Del martes al miércoles, ¿la línea sube o baja?', 140),
                       preg('b) Del miércoles al jueves, ¿la línea sube o baja?', 140),
                       preg('c) ¿Qué día se leyeron <b>MÁS</b> libros?', 170),
                       preg('d) ¿Cuántos libros más se leyeron el jueves que el lunes?', op=True),
                       preg('e) ¿Cuántos libros se leyeron <b>EN TOTAL</b> en la semana?', op=True)])


# ═════════════════ Pictogramas ═════════════════
def picto_f3(n):
    filas = [('Manzanas', '🍎', 4), ('Plátanos', '🍌', 6), ('Peras', '🍐', 2), ('Naranjas', '🍊', 7)]
    for _, _, k in filas:
        assert k * 5 <= 35
    ico = lambda e, k: f'<span style="font-size:22px;letter-spacing:2px">{e * k}</span>'
    nom, e, k = filas[0]
    assert k * 5 == 20
    tab = tabla(['Fruta', 'Pictograma', 'Dibujos × 5', 'Cantidad'],
                [(nom, ico(e, k), f'{k} × 5', k * 5)],
                [(a, ico(b, x), '', '') for a, b, x in filas[1:]], ' style="margin:4px auto 6px"')
    e1 = ejercicio(n, '🍎', 'El pictograma muestra las <b>frutas</b> que vendió la frutería. <b>Cada dibujo vale 5 kilos.</b> '
                   'Completa la tabla. La primera fila es el modelo:', tab)
    casos = [40, 45, 50, 60]
    assert all(x % 5 == 0 for x in casos) and 25 // 5 == 5
    assert not set(casos) & {5 * x for _, _, x in filas} and 15 not in casos   # ni el Recuerda (15)
    cuerpo = mira(fila(f'25 kilos → 25 : 5 = {c("5", 44)} dibujos')) + cols(
        [fila(f'{x} kilos → {c(w=44)} dibujos') for x in casos])
    e2 = ejercicio(n + 1, '✏️', 'Si cada dibujo vale <b>5</b>, ¿cuántos dibujos hay que poner? (Cuenta de 5 en 5.)', cuerpo)
    return e1 + e2


# ═════════════════ Probabilidad ═════════════════
SPI = ['SEGURO', 'POSIBLE', 'IMPOSIBLE']


def spi_bolsa(bolas, color):
    t = sum(1 for b in bolas if b == color)
    return 'SEGURO' if t == len(bolas) else 'IMPOSIBLE' if t == 0 else 'POSIBLE'


def _frases(n, emo, modelo, items):
    m_txt, m_ok = modelo
    cuerpo = mira(fila(f'{m_txt} {rodea(SPI, m_ok)}'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {t} {rodea(SPI)}') for i, (t, _) in enumerate(items))
    return ejercicio(n, emo, 'Rodea si cada cosa es <b>SEGURO</b>, <b>POSIBLE</b> o <b>IMPOSIBLE</b>:', cuerpo)


def prob_f1(n):
    mod = 'rrrr'
    bols = ['aaaa', 'raraa', 'rrrrr']
    sol = [spi_bolsa(b, 'r') for b in bols]
    assert spi_bolsa(mod, 'r') == 'SEGURO' and sol == ['IMPOSIBLE', 'POSIBLE', 'SEGURO']
    cel = [(bolsa(mod, 'Modelo'), rodea(['S', 'P', 'I'], 'S'))]
    cel += [(bolsa(b, f'Bolsa {chr(68 + i)}'), rodea(['S', 'P', 'I'])) for i, b in enumerate(bols)]
    e1 = ejercicio(n, '🔴', 'Sacar una bola <b>ROJA</b> 🔴, ¿es <b>S</b> (seguro), <b>P</b> (posible) o <b>I</b> '
                   '(imposible)? Rodea. La primera bolsa es el modelo:', figs(cel, w=150))
    items = [('Al lanzar una moneda saldrá cara.', 'POSIBLE'),
             ('Si suelto una piedra, caerá al suelo.', 'SEGURO'),
             ('Un perro aprenderá a volar.', 'IMPOSIBLE'),
             ('Este verano iré a la playa.', 'POSIBLE')]
    e2 = _frases(n + 1, '🌈', ('Una gallina hablará como una persona.', 'IMPOSIBLE'), items)
    return e1 + e2


def _bolsas_rodea(n, emo, enun, modelo, bols, opciones, regla):
    mb, mok = modelo
    assert regla(mb) == mok
    cel = [(bolsa(mb, 'Modelo'), rodea(opciones(mb), mok))]
    for i, b in enumerate(bols):
        regla(b)
        cel.append((bolsa(b, f'Bolsa {chr(65 + i)}'), rodea(opciones(b))))
    return ejercicio(n, emo, enun, figs(cel, w=165))


NOMBRE = {'r': 'ROJA', 'a': 'AZUL', 'v': 'VERDE', 'm': 'AMARILLA'}


def _ops(b, igual=False):
    o = []
    for x in b:
        if NOMBRE[x] not in o:
            o.append(NOMBRE[x])
    o = sorted(o, key=lambda t: list(NOMBRE.values()).index(t))
    return o + (['IGUAL'] if igual else [])


def _mas_bolsa(b, igual=False):
    d = cuenta(b)
    m = max(d.values())
    ks = [k for k, v in d.items() if v == m]
    if len(ks) > 1:
        assert igual
        return 'IGUAL'
    return NOMBRE[ks[0]]


def prob_f2(n):
    e1 = _bolsas_rodea(n, '🎯', 'Rodea el color que es <b>MÁS PROBABLE</b> sacar de cada bolsa. La primera es el modelo:',
                       ('rrarrar', 'ROJA'), ['raaraaa', 'vvvmvvv', 'mamamaa'],
                       _ops, _mas_bolsa)
    assert [_mas_bolsa(b) for b in ['raaraaa', 'vvvmvvv', 'mamamaa']] == ['AZUL', 'VERDE', 'AZUL']
    mod = ['verde', 'verde', 'amarillo', 'verde', 'verde', 'amarillo']
    rus = [['azul', 'azul', 'azul', 'amarillo', 'azul', 'azul', 'azul', 'amarillo'],
           ['verde', 'verde', 'azul', 'verde', 'verde', 'verde'],
           ['amarillo', 'amarillo', 'verde', 'amarillo']]
    assert menos(cuenta(mod)) == 'amarillo'
    sol = [menos(cuenta(r)) for r in rus]
    assert sol == ['amarillo', 'azul', 'verde']
    op = lambda r: [x.upper() for x in sorted(set(r))]
    cel = [(ruleta(mod), rodea(op(mod), 'AMARILLO'))] + [(ruleta(r), rodea(op(r))) for r in rus]
    e2 = ejercicio(n + 1, '🎡', 'Al girar la flecha, ¿en qué color es <b>MENOS PROBABLE</b> que pare? Rodea. '
                   'La primera ruleta es el modelo:', figs(cel, w=165))
    return e1 + e2


def prob_f3(n):
    bols = ['raaraaa', 'vmvmvmvm', 'rrrrarr']
    sol = [_mas_bolsa(b, True) for b in bols]
    assert sol == ['AZUL', 'IGUAL', 'ROJA']
    e1 = _bolsas_rodea(n, '⚖️', 'Rodea el color más probable. Si es <b>igual</b>, rodea <b>IGUAL</b>. '
                       'La primera bolsa es el modelo:', ('rrraaa', 'IGUAL'), bols,
                       lambda b: _ops(b, True), lambda b: _mas_bolsa(b, True))
    mod = ['azul', 'amarillo', 'azul', 'amarillo']
    rus = [['verde', 'azul', 'verde', 'azul', 'verde', 'azul'],
           ['azul', 'azul', 'azul', 'amarillo', 'azul', 'amarillo'],
           ['verde', 'amarillo'] * 4]
    igual = lambda r: len(set(cuenta(r).values())) == 1
    assert igual(mod) and [igual(r) for r in rus] == [True, False, True]
    op = ['SÍ, igual', 'NO']
    cel = [(ruleta(mod), rodea(op, 'SÍ, igual'))] + [(ruleta(r), rodea(op)) for r in rus]
    e2 = ejercicio(n + 1, '🎡', '¿Es <b>igual de probable</b> que la flecha pare en un color o en el otro? Rodea. '
                   'La primera ruleta es el modelo:', figs(cel, w=165))
    return e1 + e2


DADO = range(1, 7)


def prob_f4(n):
    casos = [('Un número <b>menor que 3</b>', lambda x: x < 3),
             ('Un número <b>mayor que 2</b>', lambda x: x > 2),
             ('El número <b>6</b>', lambda x: x == 6),
             ('Un número <b>del 2 al 5</b>', lambda x: 2 <= x <= 5)]
    mod = [x for x in DADO if x > 4]
    assert mod == [5, 6]
    sol = [[x for x in DADO if f(x)] for _, f in casos]
    assert [len(s) for s in sol] == [2, 4, 1, 4]
    tab = tabla(['Quiero sacar…', 'Caras que valen', '¿Cuántas?'],
                [('Un número <b>mayor que 4</b>', '5, 6', 2)],
                [(t, '', '') for t, _ in casos], ' style="margin:4px auto 6px"')
    e1 = ejercicio(n, '🎲', 'Tiras un dado (del 1 al 6). Escribe las <b>caras</b> que valen y <b>cuántas</b> son. '
                   'La primera fila es el modelo:', tab)

    def cual(fa, fb):
        a = sum(1 for x in DADO if fa(x))
        b = sum(1 for x in DADO if fb(x))
        return 'A' if a > b else 'B' if b > a else 'IGUAL'
    pares = [('un 1', lambda x: x == 1, 'un número mayor que 2', lambda x: x > 2),
             ('un número par', lambda x: x % 2 == 0, 'un 4', lambda x: x == 4),
             ('un 3', lambda x: x == 3, 'un 5', lambda x: x == 5)]
    assert cual(lambda x: x == 6, lambda x: x < 6) == 'B'
    assert [cual(fa, fb) for _, fa, _, fb in pares] == ['B', 'A', 'IGUAL']
    cuerpo = mira(fila(f'<b>A</b>: sacar un 6 · <b>B</b>: sacar un número menor que 6 → {rodea(["A", "B", "IGUAL"], "B")}'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) <b>A</b>: sacar {ta} · <b>B</b>: sacar {tb} → {rodea(["A", "B", "IGUAL"])}')
                      for i, (ta, _, tb, _) in enumerate(pares))
    e2 = ejercicio(n + 1, '🤔', '¿Qué es <b>MÁS probable</b> con el dado, A o B? Si es igual, rodea <b>IGUAL</b>:', cuerpo)
    return e1 + e2


def prob_f5(n):
    mod = ['azul', 'azul', 'amarillo', 'azul', 'verde', 'amarillo']
    rus = [['verde', 'verde', 'azul', 'verde', 'amarillo', 'verde', 'amarillo', 'verde'],
           ['amarillo', 'azul', 'amarillo', 'verde', 'amarillo', 'azul'],
           ['azul', 'amarillo', 'azul', 'verde', 'azul', 'amarillo', 'azul', 'azul']]
    assert (mas(cuenta(mod)), menos(cuenta(mod))) == ('azul', 'verde')
    sol = [(mas(cuenta(r)), menos(cuenta(r))) for r in rus]
    assert sol == [('verde', 'azul'), ('amarillo', 'verde'), ('azul', 'verde')]
    for r in rus:
        assert len(cuenta(r)) == 3
    cel = [(ruleta(mod), f'Más: {l("azul", 84)}<br>Menos: {l("verde", 84)}')]
    cel += [(ruleta(r), f'Más: {l(w=84)}<br>Menos: {l(w=84)}') for r in rus]
    e1 = ejercicio(n, '🎡', 'Giras cada ruleta <b>muchas veces</b>. ¿En qué color parará <b>más veces</b>? '
                   '¿Y <b>menos veces</b>? La primera ruleta es el modelo:', figs(cel, w=165))
    bols = ['vvvvvm', 'rrraaa', 'raaaaa']
    sol = [_mas_bolsa(b, True) for b in bols]
    assert sol == ['VERDE', 'IGUAL', 'AZUL']
    e2 = _bolsas_rodea(n + 1, '🔮', 'Sacas una bola, miras el color y la <b>devuelves</b>. Lo haces muchas veces. '
                       '¿Qué color saldrá más veces? Si saldrán más o menos igual, rodea <b>IGUAL</b>. La primera '
                       'bolsa es el modelo:', ('rrrrma', 'ROJA'), bols,
                       lambda b: _ops(b, True), lambda b: _mas_bolsa(b, True))
    return e1 + e2


def prob_f6(n):
    items = [('Al sacar una carta de la baraja, será un as.', 'POSIBLE'),
             ('Si dejo un helado al sol, se derretirá.', 'SEGURO'),
             ('Mi gato hablará por teléfono.', 'IMPOSIBLE'),
             ('Mañana veré un arcoíris.', 'POSIBLE')]
    e1 = _frases(n, '🌦️', ('Un elefante cabrá en mi mochila.', 'IMPOSIBLE'), items)
    bols = ['avvvvv', 'rmrmrm', 'aaaaar']
    sol = [_mas_bolsa(b, True) for b in bols]
    assert sol == ['VERDE', 'IGUAL', 'AZUL']
    e2 = _bolsas_rodea(n + 1, '🎯', '¿Qué color es <b>MÁS PROBABLE</b> sacar? Si es igual, rodea <b>IGUAL</b>. '
                       'La primera bolsa es el modelo:', ('rrrrav', 'ROJA'), bols,
                       lambda b: _ops(b, True), lambda b: _mas_bolsa(b, True))
    return e1 + e2


# ═════════════════ Tablas de datos ═════════════════
def tablas_f1(n):
    d = [('Rojo', 7), ('Azul', 9), ('Verde', 4), ('Amarillo', 6)]
    tot = sum(x for _, x in d)
    assert tot == 26
    tab = tabla(['Color', 'Recuento', 'Número'],
                [(d[0][0], palotes(d[0][1]), d[0][1])],
                [(a, palotes(x), '') for a, x in d[1:]] + [('<b>TOTAL</b>', '', '')], ' style="margin:4px auto 6px"')
    e1 = ejercicio(n, '🎒', 'Han contado los <b>colores de las mochilas</b> de la clase. Lee el recuento, escribe el '
                   '<b>número</b> y suma el <b>TOTAL</b>. La primera fila es el modelo:', tab)
    v = dict(d)
    assert max(v, key=v.get) == 'Azul' and v['Rojo'] - v['Verde'] == 3 and v['Amarillo'] + v['Verde'] == 10
    return e1


def tablas_f2(n):
    datos = 'B M Z B Y M B Z M B Y B M Z B'.split()
    nom = [('B', 'Bocadillo'), ('M', 'Manzana'), ('Z', 'Zumo'), ('Y', 'Yogur')]
    cnt = {k: datos.count(k) for k, _ in nom}
    assert cnt == {'B': 6, 'M': 4, 'Z': 3, 'Y': 2} and sum(cnt.values()) == len(datos) == 15
    lista = ('<div style="font-size:21px;font-weight:800;letter-spacing:4px;text-align:center;margin:4px 0">'
             + '&nbsp; '.join(datos) + '</div><div style="text-align:center;font-size:15px;margin-bottom:4px">'
             + ' · '.join(f'<b>{k}</b> = {v}' for k, v in nom) + '</div>')
    tab = tabla(['Merienda', 'Recuento', 'Número'],
                [(nom[0][1], palotes(cnt['B']), cnt['B'])],
                [(v, '', '') for _, v in nom[1:]] + [('<b>TOTAL</b>', '', '')], ' style="margin:4px auto 6px"')
    return ejercicio(n, '🥪', 'Esto es lo que trajeron de <b>merienda</b> los niños de 3.º. Haz el <b>recuento</b> con '
                     'palotes, escribe el número y el <b>TOTAL</b>. La primera fila es el modelo:', lista + tab)


def tablas_f3(n):
    cab = ['', 'Cuentos', 'Cómics', 'Poesía', 'TOTAL']
    ninos, ninas = [6, 4, 3], [5, 7, 2]
    assert sum(ninos) == 13 and sum(ninas) == 14
    assert [a + b for a, b in zip(ninos, ninas)] == [11, 11, 5] and sum(ninos + ninas) == 27
    tab = tabla(cab, [('<b>Niños</b>', *ninos, sum(ninos))],
                [('<b>Niñas</b>', *ninas, ''), ('<b>TOTAL</b>', '', '', '', '')], ' style="margin:4px auto 6px"')
    e1 = ejercicio(n, '📚', 'Estos son los <b>libros</b> que han leído los niños y las niñas de 3.º. Completa los '
                   '<b>TOTALES</b>. La fila de los niños es el modelo:', tab)
    # casillas que faltan (ninguna coincide con la tabla del ejercicio 3: 20, 9, 7, 15, 18, 17, 35)
    boc, zum = (9, 7), (8, 5)
    assert boc[0] + boc[1] == 16 and zum[0] + zum[1] == 13 and 16 + 13 == 29
    assert boc[0] + zum[0] == 17 and boc[1] + zum[1] == 12
    assert 12 - 5 == 7
    tab2 = tabla(['', 'Lunes', 'Martes', 'TOTAL'], [],
                 [('<b>Bocadillos</b>', 9, '', 16), ('<b>Zumos</b>', '', 5, 13), ('<b>TOTAL</b>', '', '', 29)],
                 ' style="margin:4px auto 6px"')
    cuerpo = mira(fila(f'Si el TOTAL es <b>12</b> y una casilla tiene <b>5</b>, la otra es 12 − 5 = {c("7", 44)}')) + tab2
    e2 = ejercicio(n + 1, '🥤', 'Completa las casillas que faltan de la tabla de la <b>cantina</b> usando los totales:', cuerpo)
    return e1 + e2


def tablas_f4(n):
    d = [('Marta', 8), ('Pablo', 11), ('Lucía', 6), ('Hugo', 9)]
    v = dict(d)
    assert v['Hugo'] - v['Marta'] == 1
    assert max(v, key=v.get) == 'Pablo' and min(v, key=v.get) == 'Lucía'
    assert v['Marta'] + v['Lucía'] == 14 and sum(v.values()) == 34 and v['Lucía'] * 2 == 12
    tab = tabla(['Niño', 'Cestas'], [], d)
    preguntas = (mira(fila(f'¿Cuántas cestas recogió Hugo <b>más que</b> Marta? → {l("9 − 8 = 1", 120)}'))
                 + preg('a) ¿Quién recogió <b>MÁS</b> cestas?', 150)
                 + preg('b) ¿Y quién recogió <b>MENOS</b>?', 150)
                 + preg('c) ¿Cuántas cestas recogieron Marta y Lucía <b>juntas</b>?', op=True)
                 + preg('d) ¿Cuántas cestas recogieron <b>EN TOTAL</b>?', op=True)
                 + preg('e) Cada cesta pesa <b>2 kilos</b>. ¿Cuántos kilos recogió Lucía?', op=True))
    return ejercicio(n, '🍓', 'Estas son las <b>cestas de fresas</b> que recogió cada niño. Mira la tabla y '
                     '<b>responde</b>:', f'<div style="display:flex;gap:22px;align-items:flex-start">'
                     f'<div style="flex:0 0 auto">{tab}</div><div style="flex:1">{preguntas}</div></div>')


def tablas_f6(n):
    sab, dom = (14, 9), (12, 16)
    assert sum(sab) == 23 and sum(dom) == 28
    choc, fre = sab[0] + dom[0], sab[1] + dom[1]
    assert (choc, fre) == (26, 25) and choc + fre == 51
    tab = tabla(['', 'Chocolate', 'Fresa', 'TOTAL'], [('<b>Sábado</b>', *sab, sum(sab))],
                [('<b>Domingo</b>', *dom, ''), ('<b>TOTAL</b>', '', '', '')], ' style="margin:4px auto 6px"')
    e1 = ejercicio(n, '🍦', 'Completa los <b>TOTALES</b> de la tabla de <b>helados vendidos</b>. '
                   'La fila del sábado es el modelo:', tab)
    assert dom[1] - sab[1] == 7 and sum(dom) > sum(sab) and choc > fre and sab[1] * 2 == 18
    e2 = _preguntas(n + 1, '✏️', 'Mira la tabla de los helados y <b>responde</b>:',
                    f'¿Cuántos helados de fresa más se vendieron el domingo que el sábado? → {l("16 − 9 = 7", 130)}',
                    [preg('a) ¿Qué día se vendieron más helados?', 160),
                     preg('b) ¿De qué sabor se vendieron más helados entre los dos días?', 160),
                     preg('c) ¿Cuántos helados se vendieron <b>EN TOTAL</b>?', op=True),
                     preg('d) Cada helado cuesta <b>2 €</b>. ¿Cuánto dinero se sacó con los de fresa del sábado?', op=True)])
    return e1 + e2


# ═════════════════ Circunferencia y círculo ═════════════════
def circ_f2(n):
    r = 40
    O = (r + 6, r + 6)

    def con_puntos(ps):
        ex = ''
        for t, p in ps:
            ex += punto(p, TINTA, 3.4) + T(t, p[0] + 9, p[1] + 5, 14)
        return circ(r, ex, w=2 * r + 24)
    mod = [('A', (O[0] - 20, O[1] - 16)), ('B', O), ('C', (O[0] + 14, O[1] + 24))]
    casos = [[('A', (O[0] + 18, O[1] - 18)), ('B', (O[0] - 22, O[1] + 18)), ('C', O)],
             [('A', O), ('B', (O[0] + 22, O[1] + 10)), ('C', (O[0] - 8, O[1] - 28))],
             [('A', (O[0] - 26, O[1] - 4)), ('B', (O[0] + 8, O[1] + 26)), ('C', (O[0] + 22, O[1] - 20))]]
    casos[2][1] = ('B', O)
    sol = [next(t for t, p in cs if p == O) for cs in casos]
    assert next(t for t, p in mod if p == O) == 'B' and sol == ['C', 'A', 'B']
    for cs in [mod] + casos:
        for t, p in cs:
            dd = math.dist(p, O)
            assert dd == 0 or 16 <= dd <= r - 8, (t, dd)
    cel = [(con_puntos(mod), f'Centro: {c("B", 40)}')] + [(con_puntos(cs), f'Centro: {c(w=40)}') for cs in casos]
    e1 = ejercicio_g(n, '📍', '¿Qué punto es el <b>CENTRO</b> de cada circunferencia? Escribe la letra. '
                     'La primera es el modelo:', figs(cel, w=150))
    casos2 = [5, 2, 6, 9]
    assert 3 not in casos2 and 4 not in casos2   # ni el modelo ni el ejercicio 3 (4 cm)
    cuerpo = mira(fila(f'Un radio mide <b>3 cm</b> → otro radio de la misma circunferencia mide {c("3", 44)} cm'))
    cuerpo += cols([fila(f'Un radio mide <b>{x} cm</b> → otro mide {c(w=44)} cm') for x in casos2])
    e2 = ejercicio_g(n + 1, '📏', 'Todos los radios de una circunferencia <b>miden lo mismo</b>. Completa:', cuerpo)
    return e1 + e2


def circ_f3(n):
    mod = (4, 8)
    casos = [('r', 2), ('r', 9), ('d', 24), ('d', 30)]
    sol = [2 * x if k == 'r' else x // 2 for k, x in casos]
    assert sol == [4, 18, 12, 15] and all(x % 2 == 0 for k, x in casos if k == 'd')
    pares = {(2, 4), (9, 18), (12, 24), (15, 30)}
    ficha = {(3, 6), (6, 12), (10, 20), (7, 14), (8, 16), (5, 10)}
    assert not pares & ficha and mod not in ficha | pares
    cab = ['Radio', 'Diámetro', 'Cómo se calcula']
    filas = [(f'{x} cm', '', '') if k == 'r' else ('', f'{x} cm', '') for k, x in casos]
    e1 = ejercicio_g(n, '⭕', 'Completa la tabla. Recuerda: diámetro = 2 × radio y radio = diámetro ÷ 2. '
                     'La primera fila es el modelo:',
                     tabla(cab, [('4 cm', '8 cm', '2 × 4 = 8')], filas, ' style="margin:4px auto 6px"'))
    assert 2 * 30 == 60
    e2 = ejercicio_g(n + 1, '🚲', 'Resuelve el problema:',
                     problema('La rueda de la bici de Pablo tiene un <b>radio de 30 cm</b>. '
                              '¿Cuánto mide el <b>diámetro</b> de la rueda?'))
    return e1 + e2


def circ_f4(n):
    r = 40
    O = (r + 6, r + 6)

    def tipo(p, q):
        en = lambda z: abs(math.dist(z, O) - r) < 1e-6
        if en(p) and en(q):
            # distancia del centro a la recta
            num = abs((q[0] - p[0]) * (p[1] - O[1]) - (p[0] - O[0]) * (q[1] - p[1]))
            return 'diámetro' if num / math.dist(p, q) < 1e-6 else 'cuerda'
        if p == O and en(q):
            return 'radio'
        raise AssertionError
    mod = (O, en_circ(r, 30))
    casos = [(en_circ(r, 200), en_circ(r, 290)), (en_circ(r, 60), en_circ(r, 240)),
             (O, en_circ(r, 250)), (en_circ(r, 160), en_circ(r, 40))]
    sol = [tipo(*s) for s in casos]
    assert tipo(*mod) == 'radio' and sol == ['cuerda', 'diámetro', 'radio', 'cuerda']

    def dib(s):
        ex = seg(s[0], s[1]) + punto(O, TINTA, 3.4) + T('O', O[0] + 8, O[1] + 14, 12)
        return circ(r, ex)
    cel = [(dib(mod), l('radio', 100))] + [(dib(s), l(w=100)) for s in casos]
    e1 = ejercicio_g(n, '🔍', 'Escribe si la línea roja es un <b>radio</b>, un <b>diámetro</b> o una <b>cuerda</b>. '
                     'La primera es el modelo:', figs(cel, w=130))
    items = ['La línea que va del <b>centro</b> de una rueda hasta el borde es un',
             'El borde curvo de un trozo de pizza es un',
             'Un corte recto de la tarta que <b>no</b> pasa por el centro es una']
    sol2 = ['radio', 'arco', 'cuerda']
    assert len(items) == len(sol2)
    cuerpo = mira(fila(f'Partimos una pizza justo por la mitad: el corte pasa por el centro. Es un {l("diámetro", 110)}'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {t} {l(w=130)}.') for i, t in enumerate(items))
    e2 = ejercicio_g(n + 1, '🍕', 'Completa con <b>radio</b>, <b>diámetro</b>, <b>cuerda</b> o <b>arco</b>:', cuerpo)
    return e1 + e2


# ═════════════════ El perímetro ═════════════════
def per_f3(n):
    casos = [('Cuadrado', 'lado 10 cm', 4 * 10), ('Cuadrado', 'lado 9 cm', 4 * 9),
             ('Rectángulo', '8 cm y 3 cm', 8 + 3 + 8 + 3), ('Rectángulo', '10 cm y 4 cm', 10 + 4 + 10 + 4)]
    assert [x for *_, x in casos] == [40, 36, 22, 28]
    # ninguna medida de la ficha (cuadrados 4, 6, 8, 5, 7, 3; rectángulos 6×3, 7×4, 9×2, 5×5, 8×5)
    assert 4 * 2 == 8
    e1 = ejercicio_g(n, '📐', 'Calcula el <b>perímetro</b> de cada figura. La primera fila es el modelo:',
                     tabla(['Figura', 'Medidas', 'Operación', 'Perímetro'],
                           [('Cuadrado', 'lado 2 cm', '4 × 2', '8 cm')],
                           [(a, b, '', '') for a, b, _ in casos], ' style="margin:4px auto 6px"'))
    assert 12 + 8 + 12 + 8 == 40
    e2 = ejercicio_g(n + 1, '🖼️', 'Resuelve el problema:',
                     problema('Un <b>marco de fotos rectangular</b> mide <b>12 cm</b> de largo y <b>8 cm</b> de ancho. '
                              '¿Cuántos centímetros de cinta hacen falta para rodearlo?'))
    return e1 + e2


def per_f6(n):
    mod = rect_celdas(3, 1)
    assert perim_celdas(mod) == 8
    figuras = [rect_celdas(3, 3),
               rect_celdas(3, 1) | {(1, 1), (1, 2)},          # T
               {(0, 2), (1, 2), (2, 2), (1, 1), (2, 1), (2, 0)},  # escalera
               rect_celdas(5, 1, 0, 1)]
    sol = [perim_celdas(f) for f in figuras]
    assert sol == [12, 12, 12, 12]
    figuras[0] = rect_celdas(2, 3)
    figuras[3] = rect_celdas(4, 2, 0, 1) - {(3, 1)}
    sol = [perim_celdas(f) for f in figuras]
    assert sol == [10, 12, 12, 12]
    # distintas de la ficha (rectángulo 4×2 y la figura de 3×4 con hueco)
    cel = [(cuadricula(4, 3, mod), f'P = {c("8", 44)} u')] + [(cuadricula(4, 3, f), f'P = {c(w=44)} u') for f in figuras]
    e1 = ejercicio_g(n, '🟩', 'Cuenta los laditos del <b>borde</b> de cada figura (en unidades, <b>u</b>). '
                     'La primera es el modelo:', figs(cel, w=120))
    tri = (7, 5, 6)
    pen = (4, 4, 4, 4, 4)
    assert sum(tri) == 18 and sum(pen) == 20
    e2 = ejercicio_g(n + 1, '🏡', 'Resuelve el problema:',
                     problema('Un jardín tiene forma de <b>pentágono</b> con sus <b>5 lados iguales</b>. Cada lado mide '
                              '<b>4 m</b>. ¿Cuántos metros de valla hacen falta para rodearlo?'))
    return e1 + e2


# ═════════════════ Los ángulos ═════════════════
def _relojes(n, emo, enun, modelo_h, horas, pregunta, opciones, mod_ok):
    def ok(h):
        return pregunta(grados_reloj(h))
    assert ok(modelo_h) == mod_ok
    sol = [ok(h) for h in horas]
    cel = [(reloj(modelo_h), f'Las {modelo_h}:00<br>{rodea(opciones, mod_ok) if opciones else l(mod_ok, 100)}')]
    cel += [(reloj(h), f'Las {h}:00<br>{rodea(opciones) if opciones else l(w=100)}') for h in horas]
    return ejercicio_g(n, emo, enun, figs(cel, w=128)), sol


def _figs_contar(n, emo, enun, modelo, figuras, tipo, mod_sol):
    mp, mk = modelo
    assert contar(mp, tipo) == mod_sol
    sol = [contar(p, tipo) for p, _ in figuras]
    cel = [(svg(100, 96, pol(mp, mk)), f'Modelo: {c(mod_sol, 40)}')]
    cel += [(svg(100, 96, pol(p, k)), c(w=40)) for p, k in figuras]
    return ejercicio_g(n, emo, enun, figs(cel, w=125)), sol


def ang_f1(n):
    e1, sol = _relojes(n, '🕘', 'Mira las agujas de cada reloj. ¿Forman un <b>ángulo recto</b>? Rodea <b>SÍ</b> o '
                       '<b>NO</b>. (Puedes comprobarlo con la escuadra.) El primero es el modelo:',
                       9, [3, 1, 6, 4], lambda g: 'SÍ' if g == 90 else 'NO', ['SÍ', 'NO'], 'SÍ')
    assert sol == ['SÍ', 'NO', 'NO', 'NO']
    tri = [(14, 84), (86, 84), (14, 22)]
    rect = [(8, 28), (92, 28), (92, 76), (8, 76)]
    casa = [(18, 90), (82, 90), (82, 50), (50, 6), (18, 50)]
    trap = [(12, 84), (90, 84), (56, 24), (12, 24)]
    hexa = regular(6, 42, 50, 50, rot=0)
    e2, sol2 = _figs_contar(n + 1, '🔷', '¿Cuántos <b>ángulos rectos</b> tiene cada figura? Escribe el número. '
                            'La primera es el modelo:', (tri, 0), [(rect, 1), (casa, 2), (trap, 3), (hexa, 4)],
                            'recto', 1)
    assert sol2 == [4, 2, 2, 0]
    return e1 + e2


def ang_f2(n):
    e1, sol = _relojes(n, '🕐', '¿Las agujas forman un <b>ángulo agudo</b> (más cerrado que el recto)? Rodea '
                       '<b>SÍ</b> o <b>NO</b>. El primero es el modelo:',
                       1, [2, 4, 3, 11], lambda g: 'SÍ' if 0 < g < 90 else 'NO', ['SÍ', 'NO'], 'SÍ')
    assert sol == ['SÍ', 'NO', 'NO', 'SÍ']
    mod = (40, 10)
    casos = [(90, 0), (25, 20), (60, 5), (90, 20)]
    sol2 = [clase(g) for g, _ in casos]
    assert clase(mod[0]) == 'agudo' and sol2 == ['recto', 'agudo', 'agudo', 'recto']
    cel = [(angulo(*mod), l('agudo', 90))] + [(angulo(g, r), l(w=90)) for g, r in casos]
    e2 = ejercicio_g(n + 1, '📐', 'Escribe debajo si cada ángulo es <b>agudo</b> o <b>recto</b>. '
                     'El primero es el modelo:', figs(cel, w=130))
    return e1 + e2


def ang_f3(n):
    e1, sol = _relojes(n, '🕓', '¿Las agujas forman un <b>ángulo obtuso</b> (más abierto que el recto)? Rodea '
                       '<b>SÍ</b> o <b>NO</b>. El primero es el modelo:',
                       4, [5, 2, 8, 9], lambda g: 'SÍ' if 90 < g < 180 else 'NO', ['SÍ', 'NO'], 'SÍ')
    assert sol == ['SÍ', 'NO', 'SÍ', 'NO']
    trap = [(10, 80), (90, 80), (68, 26), (32, 26)]
    hexa = regular(6, 42, 50, 50, rot=0)
    rect = [(8, 28), (92, 28), (92, 76), (8, 76)]
    pent = regular(5, 44, 50, 52)
    rombo = [(50, 10), (82, 50), (50, 90), (18, 50)]
    rombo = [(8, 50), (50, 30), (92, 50), (50, 70)]
    e2, sol2 = _figs_contar(n + 1, '🔶', '¿Cuántos <b>ángulos obtusos</b> tiene cada figura? Escribe el número. '
                            'La primera es el modelo:', (trap, 0), [(hexa, 1), (rect, 2), (pent, 3), (rombo, 4)],
                            'obtuso', 2)
    assert sol2 == [6, 0, 5, 2]
    return e1 + e2


def ang_f4(n):
    e1, sol = _relojes(n, '🕑', 'Escribe si las agujas forman un ángulo <b>agudo</b>, <b>recto</b>, <b>obtuso</b> o '
                       '<b>llano</b>. El primero es el modelo:',
                       2, [6, 9, 5, 1], lambda g: clase(g), None, 'agudo')
    assert sol == ['llano', 'recto', 'obtuso', 'agudo']
    mod = [(30, 1), (150, 3), (90, 2)]
    casos = [(120, 0), (180, 0), (45, 10), (90, 0)]
    ordenados = sorted(range(4), key=lambda i: casos[i][0])
    pos = [ordenados.index(i) + 1 for i in range(4)]
    assert pos == [3, 4, 1, 2] and len({g for g, _ in casos}) == 4
    assert [p for _, p in mod] == [sorted(g for g, _ in mod).index(g) + 1 for g, _ in mod]
    m = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center">{angulo(g, 0)}{c(p, 40)}</div>'
                for g, p in mod)
    cuerpo = mira(f'<div style="display:flex;gap:26px;justify-content:center">{m}</div>')
    cuerpo += figs([(angulo(g, r), c(w=40)) for g, r in casos], w=140)
    e2 = ejercicio_g(n + 1, '🔢', 'Numera los ángulos del <b>más cerrado (1)</b> al <b>más abierto (4)</b>:', cuerpo)
    return e1 + e2


E = '3/matematicas/estadistica/'
G = '3/matematicas/geometria/'
EXTRAS = {
    E + 'graficos-de-barras/ficha-1.html': barras_f1,
    E + 'graficos-de-barras/ficha-2.html': barras_f2,
    E + 'graficos-de-barras/ficha-3.html': barras_f3,
    E + 'graficos-de-barras/ficha-5.html': barras_f5,
    E + 'graficos-de-barras/ficha-6.html': barras_f6,
    E + 'graficos-lineales/ficha-1.html': lin_f1,
    E + 'graficos-lineales/ficha-3.html': lin_f3,
    E + 'graficos-lineales/ficha-6.html': lin_f6,
    E + 'pictogramas/ficha-3.html': picto_f3,
    E + 'probabilidad/ficha-1.html': prob_f1,
    E + 'probabilidad/ficha-2.html': prob_f2,
    E + 'probabilidad/ficha-3.html': prob_f3,
    E + 'probabilidad/ficha-4.html': prob_f4,
    E + 'probabilidad/ficha-5.html': prob_f5,
    E + 'probabilidad/ficha-6.html': prob_f6,
    E + 'tablas-de-datos/ficha-1.html': tablas_f1,
    E + 'tablas-de-datos/ficha-2.html': tablas_f2,
    E + 'tablas-de-datos/ficha-3.html': tablas_f3,
    E + 'tablas-de-datos/ficha-4.html': tablas_f4,
    E + 'tablas-de-datos/ficha-6.html': tablas_f6,
    G + 'circunferencia-y-circulo/ficha-2.html': circ_f2,
    G + 'circunferencia-y-circulo/ficha-3.html': circ_f3,
    G + 'circunferencia-y-circulo/ficha-4.html': circ_f4,
    G + 'el-perimetro/ficha-3.html': per_f3,
    G + 'el-perimetro/ficha-6.html': per_f6,
    G + 'los-angulos/ficha-1.html': ang_f1,
    G + 'los-angulos/ficha-2.html': ang_f2,
    G + 'los-angulos/ficha-3.html': ang_f3,
    G + 'los-angulos/ficha-4.html': ang_f4,
}


def aplicar(rel):
    """Igual que extras56.aplicar, pero admite números de ejercicio sin punto («1» además de «1.»)."""
    f = extras56.RAIZ / rel
    s = f.read_text()
    if 'id="extras56"' in s:
        s = extras56.quitar(s)
    nums = [int(x) for x in re.findall(r'<span class="num">(\d+)\.?</span>', s)]
    nums += [int(x) for x in re.findall(r'class="problema-num">(\d+)\.<', s)]
    n = max(nums) + 1
    html = EXTRAS[rel](n)
    ult = s.rfind('<section class="pagina">')
    tail = s[ult:]
    m = re.search(r'<div class="(lema-pie|fin|cierre-v)[^"]*">', tail) or re.search(r'<footer class="pie">', tail)
    pos = ult + m.start()
    s = s[:pos] + html + s[pos:]
    s = s.replace('</head>', extras56.CSS + '</head>', 1)
    f.write_text(s)
    print('ok', rel, 'desde el ejercicio', n)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        for r in sys.argv[1:]:
            aplicar(r)
    else:
        for k, fn in EXTRAS.items():
            fn(5)
        print('ok', len(EXTRAS))
