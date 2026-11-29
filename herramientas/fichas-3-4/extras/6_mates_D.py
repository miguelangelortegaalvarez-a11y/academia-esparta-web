"""Ejercicios nuevos para la última página de 23 fichas de 6º Mates (lote D).

Mismo estilo que extras56.py: todo se calcula aquí y se comprueba con assert.
"""
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import c, l, sup, mil, ejercicio, mira, problema  # noqa: E402

SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


# ───────────── ayudantes propios ─────────────
def tabla(cab, modelo, filas):
    th = ''.join(f'<th>{x}</th>' for x in cab)
    ok = '<tr class="ok">' + ''.join(f'<td>{x}</td>' for x in modelo) + '</tr>'
    resto = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in f) + '</tr>' for f in filas)
    return f'<table class="x56-tab"><tr>{th}</tr>{ok}{resto}</table>'


def grid(filas):
    return '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{f}</div>' for f in filas) + '</div>'


def filas(fs):
    return ''.join(f'<div class="x56-fila">{f}</div>' for f in fs)


def d(x):
    """Número con coma decimal y punto de millares en la parte entera."""
    x = round(float(x), 6)
    ent = int(abs(x))
    s = f'{x:.6f}'.rstrip('0').rstrip('.')
    dec_ = s.split('.')[1] if '.' in s else ''
    out = ('−' if x < 0 else '') + mil(ent)
    return out + (',' + dec_ if dec_ else '')


def fr(a, b, ok=False):
    col = 'color:#2e7d4f;' if ok else ''
    return (f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;'
            f'line-height:1.1;font-weight:700;margin:0 3px;{col}"><span style="padding:0 4px 2px">{a}</span>'
            f'<span style="border-top:2px solid currentColor;align-self:stretch"></span>'
            f'<span style="padding:2px 4px 0">{b}</span></span>')


def rod(x):
    return (f'<span style="display:inline-block;border:2px solid #2e7d4f;border-radius:50%;padding:0 8px;'
            f'line-height:1.4;color:#2e7d4f;font-weight:700">{x}</span>')


def sn(ok=None):
    """SÍ / NO para rodear; ok = 'SÍ' o 'NO' rodea la buena (modelo)."""
    a = rod('SÍ') if ok == 'SÍ' else '<b>SÍ</b>'
    b = rod('NO') if ok == 'NO' else '<b>NO</b>'
    return f'{a} &nbsp; {b}'


def pot(fact):
    """{2:3, 3:2} → '2³ × 3²' (bases de menor a mayor)."""
    return ' × '.join(str(p) + (str(e).translate(SUP) if e > 1 else '') for p, e in sorted(fact.items()))


def valor(fact):
    v = 1
    for p, e in fact.items():
        v *= p ** e
    return v


def factoriza(n):
    out, p = {}, 2
    while n > 1:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    return out


def primo(n):
    return n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))


def divisible(fa, fb):
    return all(fa.get(p, 0) >= e for p, e in fb.items())


def suma_ang(n):
    return (n - 2) * 180


# ───────────── Geometría ─────────────
def ang_f1(n):
    mod = (4, [80, 95, 110])
    assert suma_ang(4) - sum(mod[1]) == 75
    casos = [('Pentágono', 5, [100, 120, 95, 110]),
             ('Cuadrilátero', 4, [72, 118, 90]),
             ('Hexágono', 6, [130, 115, 125, 100, 140])]
    falta = [suma_ang(k) - sum(a) for _, k, a in casos]
    assert falta == [115, 80, 110]
    assert all(0 < x < 180 for x in falta)
    fmt = lambda a: ', '.join(f'{x}°' for x in a)
    e1 = ejercicio(n, '📐', 'Calcula el ángulo que falta en cada polígono. Primero escribe cuánto suman todos. La primera fila es el modelo:',
                   tabla(['Polígono', 'Ángulos que conoces', 'Suman todos', 'Ángulo que falta'],
                         ['Cuadrilátero', fmt(mod[1]), '360°', '360° − 285° = 75°'],
                         [(nom, fmt(a), '', '') for nom, _, a in casos]))
    reg = [('hexágono', 6), ('octógono', 8), ('decágono', 10), ('dodecágono', 12)]
    cada = [suma_ang(k) // k for _, k in reg]
    assert cada == [120, 135, 144, 150] and all(suma_ang(k) % k == 0 for _, k in reg)
    assert suma_ang(5) // 5 == 108
    cuerpo = mira(f'<div class="x56-fila">Pentágono regular → 540° : 5 = {c("108°", 70)}</div>')
    cuerpo += grid([f'{nom.capitalize()} regular → {c(w=80)}' for nom, _ in reg])
    e2 = ejercicio(n + 1, '🔷', 'En un polígono <b>regular</b> todos los ángulos son iguales. Divide la suma entre el número de ángulos:', cuerpo)
    return e1 + e2


def ang_f5(n):
    assert 360 // 10 == 36 and 180 - 36 == 144
    lados = [12, 20, 30, 36]
    ext = [360 // k for k in lados]
    assert ext == [30, 18, 12, 10] and all(360 % k == 0 for k in lados)
    inte = [180 - e for e in ext]
    assert inte == [150, 162, 168, 170]
    # no repetir lo que ya sale: 40°, 24°, 20° (ej. 3) ni triángulo, pentágono, hexágono, octógono (ej. 4)
    assert not set(ext) & {40, 24, 20}
    e1 = ejercicio(n, '📐', 'Completa la tabla de polígonos regulares. La primera fila es el modelo:',
                   tabla(['Nº de lados', 'Cada ángulo exterior', 'Cada ángulo interior'],
                         ['10', '360° : 10 = 36°', '180° − 36° = 144°'],
                         [(k, '', '') for k in lados]))
    giro = 15
    assert 360 // giro == 24 and 180 - giro == 165
    e2 = ejercicio(n + 1, '🤖', 'Resuelve el problema:',
                   problema('Un robot recorre el borde de un polígono regular. En cada esquina gira <b>15°</b> '
                            'y, al llegar al punto de salida, ha dado una vuelta completa. '
                            '¿Cuántos lados tiene el polígono? ¿Cuánto mide cada ángulo interior?'))
    return e1 + e2


def apot_f1(n):
    assert 360 // 4 == 90
    reg = [('Triángulo equilátero', 3), ('Pentágono regular', 5), ('Octógono regular', 8), ('Decágono regular', 10)]
    cen = [360 // k for _, k in reg]
    assert cen == [120, 72, 45, 36] and all(360 % k == 0 for _, k in reg)
    assert 60 not in cen  # el del hexágono ya sale en el ejercicio 3
    e1 = ejercicio(n, '🔺', 'El ángulo central es 360° entre el número de lados. Completa la tabla. La primera fila es el modelo:',
                   tabla(['Polígono', 'Nº de lados', 'Ángulo central'],
                         ['Cuadrado', '4', '360° : 4 = 90°'],
                         [(nom, '', '') for nom, _ in reg]))
    r = 60
    assert 6 * r == 360
    e2 = ejercicio(n + 1, '🪑', 'Resuelve el problema (recuerda el ejercicio 3):',
                   problema('Una mesa tiene forma de hexágono regular. Desde el centro hasta cada esquina hay <b>60 cm</b>. '
                            '¿Cuánto mide cada lado de la mesa? ¿Cuántos centímetros mide su borde entero?'))
    return e1 + e2


# ───────────── Medida: tiempo y velocidad ─────────────
def vel_f4(n):
    assert 250 / 2.5 == 100
    casos = [(270, '3 h', 3), (35, '30 min', 0.5), (120, '1 h 30 min', 1.5), (18, '45 min', 0.75)]
    v = [dk / t for dk, _, t in casos]
    assert v == [90, 70, 80, 24]
    cuerpo = mira(f'<div class="x56-fila">250 km en 2 h 30 min → 250 : 2,5 = {c("100", 50)} km/h</div>')
    cuerpo += grid([f'{dk} km en {ts} → {c(w=54)} km/h' for dk, ts, _ in casos])
    e1 = ejercicio(n, '🚗', 'Calcula la velocidad media:', cuerpo)
    t = 315 / 140
    assert t == 2.25  # 2 h 15 min → sale 9:15, llega 11:30
    e2 = ejercicio(n + 1, '🚆', 'Resuelve el problema:',
                   problema('Un tren sale a las <b>9:15</b> y recorre <b>315 km</b> a <b>140 km/h</b> sin parar. '
                            '¿Cuánto tarda? ¿A qué hora llega?'))
    return e1 + e2


def vel_f5(n):
    assert round(30 * 3.6, 6) == 108
    casos = [('Halcón en picado', '', 90), ('Persona andando', 5.4, ''),
             ('Avión al despegar', 288, ''), ('Delfín', '', 11)]
    for _, kmh, ms in casos:
        if kmh != '':
            assert round(kmh / 3.6, 6) in (1.5, 80)
        else:
            assert round(ms * 3.6, 6) in (324, 39.6)
    ya = {36, 90, 54, 18, 126, 12, 45, 40, 22, 28, 100, 8, 27, 60, 16, 340, 14, 50, 72, 20}
    assert not {324, 1.5, 288, 80, 39.6, 11, 5.4} & ya
    fil = [(nom, d(kmh) + ' km/h' if kmh != '' else c(w=80) + ' km/h', d(ms) + ' m/s' if ms != '' else c(w=80) + ' m/s')
           for nom, kmh, ms in casos]
    e1 = ejercicio(n, '🦅', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['¿Quién?', 'En km/h', 'En m/s'],
                         ['Tren', '30 × 3,6 = 108 km/h', '30 m/s'], fil))
    assert 270 / 3.6 == 75 and 75 * 60 == 4500
    e2 = ejercicio(n + 1, '🚄', 'Resuelve el problema:',
                   problema('Un tren de alta velocidad va a <b>270 km/h</b>. ¿A cuántos metros por segundo va? '
                            '¿Cuántos metros recorre en <b>1 minuto</b>?'))
    return e1 + e2


# ───────────── Medida: escalas ─────────────
def esc_f6(n):
    assert 250 * 4 == 1000  # 4 cm → 1.000 cm = 10 m
    casos = [(600, 5, None), (25000, 6, None), (80000, None, 4), (2500, None, 0.2)]
    # (escala, cm en el plano, km o m reales)
    assert 600 * 5 / 100 == 30                 # m
    assert 25000 * 6 / 100000 == 1.5           # km
    assert 4 * 100000 / 80000 == 5             # cm
    assert 200 * 100 / 2500 == 8               # 200 m → cm
    fil = [('1 : 600', '5 cm', c(w=70) + ' m'),
           ('1 : 25.000', '6 cm', c(w=70) + ' km'),
           ('1 : 80.000', c(w=70) + ' cm', '4 km'),
           ('1 : 2.500', c(w=70) + ' cm', '200 m')]
    e1 = ejercicio(n, '🗺️', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Escala', 'En el plano', 'En la realidad'],
                         ['1 : 250', '4 cm', '4 × 250 = 1.000 cm = 10 m'], fil))
    assert 4 * 50 == 200 and 3 * 50 == 150
    e2 = ejercicio(n + 1, '🛏️', 'Resuelve el problema:',
                   problema('En el plano de un dormitorio, a escala <b>1 : 50</b>, la cama mide <b>4 cm</b> de largo y <b>3 cm</b> de ancho. '
                            '¿Cuántos metros mide de largo y de ancho la cama de verdad?'))
    return e1 + e2


# ───────────── Medida: sistema métrico ─────────────
LON = ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm']
MAS = ['kg', 'hg', 'dag', 'g', 'dg', 'cg', 'mg']
CAP = ['kl', 'hl', 'dal', 'l', 'dl', 'cl', 'ml']


def esc_(a, b):
    for e in (LON, MAS, CAP):
        if a in e and b in e:
            return e.index(b) - e.index(a)
    raise ValueError((a, b))


def conv(x, a, b):
    k = esc_(a, b)
    return round(x * 10 ** k, 6)


def sm_f1(n):
    assert esc_('dam', 'dm') == 2
    casos = [('hl', 'cl'), ('dag', 'dg'), ('kl', 'dl'), ('m', 'mm')]
    ks = [esc_(a, b) for a, b in casos]
    assert ks == [4, 2, 4, 3]
    cuerpo = mira(f'<div class="x56-fila">1 dam = 10{sup(c(2, 26))} dm = {c("100", 70)} dm</div>')
    cuerpo += grid([f'1 {a} = 10{sup(c(w=26))} {b} = {c(w=80)} {b}' for a, b in casos])
    e1 = ejercicio(n, '🪜', 'Escribe la equivalencia como potencia de 10 y como número:', cuerpo)
    casos2 = [(72000, 'cm', 'hm'), (380, 'g', 'kg'), (5600, 'ml', 'dal'), (250000, 'mm', 'hm')]
    r = [conv(x, a, b) for x, a, b in casos2]
    assert r == [7.2, 0.38, 0.56, 2.5]
    assert [esc_(a, b) for _, a, b in casos2] == [-4, -3, -4, -5]
    assert conv(4500, 'm', 'km') == 4.5
    cuerpo = mira(f'<div class="x56-fila">4.500 m → km: sube 3 escalones → 4.500 : 10³ = {c("4,5", 60)} km</div>')
    cuerpo += filas([f'{mil(x)} {a} → {b}: sube {c(w=40)} escalones → {mil(x)} : 10{sup(c(w=26))} = {c(w=90)} {b}'
                     for x, a, b in casos2])
    e2 = ejercicio(n + 1, '⬆️', 'Para <b>subir</b> escalones se divide. Completa:', cuerpo)
    return e1 + e2


def sm_f3(n):
    assert 2 * 1000 + 4 * 100 + 7 == 2407
    casos = [('5 kg 3 hg 8 g', 'g', 5 * 1000 + 3 * 100 + 8),
             ('4 hl 6 dal 2 l', 'l', 4 * 100 + 6 * 10 + 2),
             ('7 m 9 cm', 'mm', 7 * 1000 + 9 * 10),
             ('1 kl 5 l', 'dl', 1 * 10000 + 5 * 10)]
    assert [x[2] for x in casos] == [5308, 462, 7090, 10050]
    cuerpo = mira(f'<div class="x56-fila">2 km 4 hm 7 m = 2.000 m + 400 m + 7 m = {c("2.407", 80)} m</div>')
    cuerpo += grid([f'{s} = {c(w=100)} {u}' for s, u, _ in casos])
    e1 = ejercicio(n, '🧩', 'Escribe en forma incompleja, en la unidad <b>más pequeña</b> que se indica:', cuerpo)
    assert 27 / 1.5 == 18
    e2 = ejercicio(n + 1, '🧵', 'Resuelve el problema:',
                   problema('Un rollo de cuerda mide <b>2 dam 7 m</b>. Se corta en trozos de <b>1 m 5 dm</b> cada uno. '
                            '¿Cuántos trozos salen?'))
    return e1 + e2


def sm_f4(n):
    mod = [('1,2 kg', 1.2), ('1.150 g', 1.15), ('12,5 hg', 1.25)]
    assert sorted(v for _, v in mod) == [1.15, 1.2, 1.25]
    it = [('1,6 l', 1.6), ('155 cl', conv(155, 'cl', 'l')), ('0,017 hl', conv(0.017, 'hl', 'l')),
          ('1.580 ml', conv(1580, 'ml', 'l'))]
    assert [v for _, v in it] == [1.6, 1.55, 1.7, 1.58]
    assert sorted(v for _, v in it) == [1.55, 1.58, 1.6, 1.7]
    cuerpo = mira('<div class="x56-fila">1,2 kg · 1.150 g · 12,5 hg → en kg: '
                  f'{c("1,15", 60)} &lt; {c("1,2", 60)} &lt; {c("1,25", 60)}</div>')
    cuerpo += (f'<div class="x56-fila">{" · ".join(s for s, _ in it)}</div>'
               f'<div class="x56-fila">En l: {c(w=90)} &lt; {c(w=90)} &lt; {c(w=90)} &lt; {c(w=90)}</div>')
    e1 = ejercicio(n, '🧃', 'Ordena de <b>menor a mayor</b>. Pásalas a litros y escribe en las cajas las medidas ya convertidas:', cuerpo)
    tot = 6 * 1.5 - 12 * 0.33
    assert round(tot, 6) == 5.04
    e2 = ejercicio(n + 1, '🛒', 'Resuelve el problema:',
                   problema('Ana compra un pack de <b>6 botellas de 1,5 l</b> de agua y otro de <b>12 latas de 33 cl</b> de zumo. '
                            '¿Cuántos litros más de agua que de zumo compra?'))
    return e1 + e2


def sm_f5(n):
    casos = [('Un folio pesa 5', 'g'), ('Una hormiga mide 4', 'mm'), ('Una taza de leche tiene 250', 'ml'),
             ('Málaga–Granada: unos 125', 'km'), ('Una sandía pesa 6', 'kg'), ('Un aula mide de alto 3', 'm')]
    assert len(casos) == 6
    cuerpo = mira(f'<div class="x56-fila">Una botella de agua grande tiene 1,5 {c("l", 50)}</div>')
    cuerpo += grid([f'{s} {c(w=50)}' for s, _ in casos])
    e1 = ejercicio(n, '📏', 'Escribe la unidad que falta: <b>km, m, mm, kg, g, l o ml</b>.', cuerpo)
    conv_ = [('0,6 l = 60 cl', conv(0.6, 'l', 'cl') == 60, ''),
             ('3.200 g = 32 kg', conv(3200, 'g', 'kg') == 32, '3,2 kg'),
             ('45 mm = 4,5 cm', conv(45, 'mm', 'cm') == 4.5, ''),
             ('7 hm = 70 m', conv(7, 'hm', 'm') == 70, '700 m')]
    assert [x[1] for x in conv_] == [True, False, True, False]
    assert conv(3200, 'g', 'kg') == 3.2 and conv(7, 'hm', 'm') == 700
    assert conv(2.5, 'km', 'm') == 2500
    e2 = ejercicio(n + 1, '🔍', 'Rodea BIEN o MAL. Si está mal, escribe la medida correcta. La primera fila es el modelo:',
                   tabla(['Conversión', '¿Está bien?', 'Si está mal, lo correcto'],
                         ['2,5 km = 250 m', f'BIEN &nbsp; {rod("MAL")}', '2.500 m'],
                         [(s, '<b>BIEN</b> &nbsp; <b>MAL</b>', '') for s, _, _ in conv_]))
    return e1 + e2


def sm_f6(n):
    def cmp(a, b):
        return '&gt;' if a > b else ('&lt;' if a < b else '=')
    assert conv(0.4, 'km', 'm') == 400 and conv(4000, 'dm', 'm') == 400
    casos = [('2,5 kg', '2.050 g', conv(2.5, 'kg', 'g'), 2050),
             ('0,07 hl', '700 cl', conv(0.07, 'hl', 'l'), conv(700, 'cl', 'l')),
             ('38 dam', '0,4 km', conv(38, 'dam', 'm'), conv(0.4, 'km', 'm')),
             ('1.200 mg', '0,12 dag', conv(1200, 'mg', 'g'), conv(0.12, 'dag', 'g'))]
    sig = [cmp(a, b) for _, _, a, b in casos]
    assert sig == ['&gt;', '=', '&lt;', '=']
    cuerpo = mira(f'<div class="x56-fila">0,4 km {c("=", 40)} 4.000 dm &nbsp;(400 m = 400 m)</div>')
    cuerpo += grid([f'{a} {c(w=40)} {b}' for a, b, _, _ in casos])
    e1 = ejercicio(n, '⚖️', 'Escribe &gt;, &lt; o =. Pasa antes las dos a la misma unidad:', cuerpo)
    assert 3250 / 13 == 250
    e2 = ejercicio(n + 1, '🍬', 'Resuelve el problema:',
                   problema('Para una fiesta se compran <b>3 kg 250 g</b> de caramelos y se reparten en <b>13 bolsas</b> iguales. '
                            '¿Cuántos gramos lleva cada bolsa?'))
    return e1 + e2


# ───────────── Medida: volumen, capacidad y masa ─────────────
def vol_f3(n):
    casos = [('2,5 l', 'cm³', 2500), ('60 cl', 'cm³', 600), ('7 hl', 'dm³', 700), ('0,04 m³', 'l', 40),
             ('1.200 cm³', 'dl', 12), ('8 dal', 'dm³', 80)]
    assert conv(2.5, 'l', 'ml') == 2500 and conv(60, 'cl', 'ml') == 600 and conv(7, 'hl', 'l') == 700
    assert 0.04 * 1000 == 40 and conv(1200, 'ml', 'dl') == 12 and conv(8, 'dal', 'l') == 80
    cuerpo = mira(f'<div class="x56-fila">5 dal = 50 l = {c("50", 60)} dm³</div>')
    cuerpo += grid([f'{a} = {c(w=80)} {u}' for a, u, _ in casos])
    e1 = ejercicio(n, '🧪', 'Completa. Pasa por la pareja más cercana:', cuerpo)
    v = 50 * 30 * 20
    assert v == 30000 and v / 1000 / 1.5 == 20
    e2 = ejercicio(n + 1, '🐠', 'Resuelve el problema:',
                   problema('Una pecera mide por dentro <b>50 cm</b> de largo, <b>30 cm</b> de ancho y <b>20 cm</b> de alto. '
                            '¿Cuántas botellas de <b>1,5 l</b> de agua hacen falta para llenarla?'))
    return e1 + e2


def vol_f4(n):
    casos = [('0,6 m³', 'kg', 600), ('450 cm³', 'g', 450), ('8 hl', 'kg', 800), ('25 cl', 'g', 250)]
    assert 0.6 * 1000 == 600 and conv(8, 'hl', 'l') == 800 and conv(25, 'cl', 'ml') == 250
    cuerpo = mira(f'<div class="x56-fila">2,5 dm³ de agua → 2,5 l → {c("2,5", 60)} kg</div>')
    cuerpo += grid([f'{a} de agua → {c(w=80)} {u}' for a, u, _ in casos])
    e1 = ejercicio(n, '💧', '¿Cuánto pesa esta agua? Da el resultado en la unidad que se indica:', cuerpo)
    assert 12 * 1000 == 12000
    e2 = ejercicio(n + 1, '🚚', 'Resuelve el problema:',
                   problema('Un camión cisterna puede llevar como máximo <b>12 t</b> de carga. '
                            '¿Cuántos litros de agua puede llevar como máximo? ¿Cuántos m³ son?'))
    return e1 + e2


# ───────────── Números: factores primos ─────────────
def fp_f1(n):
    def divs(k):
        return [x for x in range(1, k + 1) if k % x == 0]
    assert divs(21) == [1, 3, 7, 21]
    nums = [26, 45, 67, 38]
    dv = [divs(k) for k in nums]
    assert dv == [[1, 2, 13, 26], [1, 3, 5, 9, 15, 45], [1, 67], [1, 2, 19, 38]]
    ya = {51, 53, 91, 97, 85, 119, 23, 27, 29, 33, 37, 39, 41, 49, 57, 59, 61, 77, 31, 43, 47, 21}
    assert not set(nums) & ya
    e1 = ejercicio(n, '🔢', 'Escribe todos los divisores y rodea si es primo o compuesto. La primera fila es el modelo:',
                   tabla(['Número', 'Sus divisores', 'Es…'],
                         ['21', '1, 3, 7, 21', f'PRIMO &nbsp; {rod("COMPUESTO")}'],
                         [(k, '<span style="display:inline-block;min-width:230px"></span>', '<b>PRIMO</b> &nbsp; <b>COMPUESTO</b>')
                          for k in nums]))
    assert primo(37)
    e2 = ejercicio(n + 1, '⚽', 'Resuelve el problema:',
                   problema('En el patio hay <b>37 alumnos</b>. El profe quiere hacer equipos iguales, de más de un alumno, '
                            'sin que sobre nadie. ¿Puede hacerlo? ¿Por qué?'))
    return e1 + e2


def fp_f4(n):
    assert pot(factoriza(5 * 2 * 5 * 2 * 2)) == '2³ × 5²' and 5 * 2 * 5 * 2 * 2 == 200
    casos = [[3, 2, 3, 2], [7, 2, 7], [2, 11, 2, 3, 2]]
    res = []
    for fs in casos:
        v = 1
        for x in fs:
            v *= x
        res.append((pot(factoriza(v)), v))
    assert res == [('2² × 3²', 36), ('2 × 7²', 98), ('2³ × 3 × 11', 264)]
    cuerpo = mira(f'<div class="x56-fila">5 × 2 × 5 × 2 × 2 = {c("2³ × 5²", 110)} = {c("200", 70)}</div>')
    cuerpo += filas([f'{" × ".join(map(str, fs))} = {c(w=130)} = {c(w=90)}' for fs in casos])
    e1 = ejercicio(n, '🔀', 'Ordena los factores de menor a mayor, escríbelos con potencias y calcula el número:', cuerpo)
    pares = [((2, 5), (5, 2)), ((3, 3), (5, 2)), ((2, 4), (4, 2)), ((10, 2), (2, 7))]
    sig = []
    for (a, b), (x, y) in pares:
        u, v = a ** b, x ** y
        sig.append('&gt;' if u > v else ('&lt;' if u < v else '='))
    assert sig == ['&gt;', '&gt;', '=', '&lt;']
    assert 2 ** 3 < 3 ** 2
    sp = lambda a, b: f'{a}{str(b).translate(SUP)}'
    cuerpo = mira(f'<div class="x56-fila">2³ {c("&lt;", 40)} 3² &nbsp;(8 &lt; 9)</div>')
    cuerpo += grid([f'{sp(a, b)} {c(w=40)} {sp(x, y)}' for (a, b), (x, y) in pares])
    e2 = ejercicio(n + 1, '⚖️', 'Calcula cada potencia y escribe &gt;, &lt; o =:', cuerpo)
    return e1 + e2


def fp_f5(n):
    divs = [('6', {2: 1, 3: 1}), ('10', {2: 1, 5: 1}), ('18', {2: 1, 3: 2})]
    mod = {2: 1, 3: 1, 7: 1}
    assert [divisible(mod, f) for _, f in divs] == [True, False, False]
    nums = [{2: 2, 3: 1, 5: 1}, {3: 2, 5: 1, 7: 1}, {2: 1, 3: 2, 11: 1}]
    sol = [[divisible(x, f) for _, f in divs] for x in nums]
    assert sol == [[True, True, False], [False, False, False], [True, False, True]]
    # comprobación con el número calculado
    for x, s in zip(nums, sol):
        assert s == [valor(x) % int(k) == 0 for k, _ in divs]
    cab = ['Número', '¿Entre 6 = 2 × 3?', '¿Entre 10 = 2 × 5?', '¿Entre 18 = 2 × 3²?']
    e1 = ejercicio(n, '🧩', 'Sin calcular el número, rodea SÍ o NO. La primera fila es el modelo:',
                   tabla(cab, [pot(mod), sn('SÍ'), sn('NO'), sn('NO')],
                         [(pot(x), sn(), sn(), sn()) for x in nums]))
    m = {2: 3, 3: 2}
    assert valor(m) == 72 and divisible(m, {2: 2}) and not divisible(m, {3: 3})
    e2 = ejercicio(n + 1, '🃏', 'Resuelve el problema sin calcular el número de cromos:',
                   problema('Marta tiene <b>2³ × 3²</b> cromos. ¿Puede repartirlos en <b>4 sobres</b> iguales sin que sobre ninguno? '
                            '¿Y en <b>27 sobres</b>? Explica por qué.'))
    return e1 + e2


def fp_f6(n):
    assert 30 // (2 * 5) == 3
    casos = [('2² × □', 28, 7), ('3 × □²', 75, 5), ('2 × 3 × □', 66, 11), ('□² × 3', 12, 2)]
    for s, v, p in casos:
        assert primo(p)
        expr = s.replace('□', str(p)).replace('²', '**2').replace('×', '*')
        assert eval(expr) == v
    caja = '<span class="x56-c" style="min-width:40px"></span>'
    cuerpo = mira(f'<div class="x56-fila">2 × {c("3", 40)} × 5 = 30</div>')
    cuerpo += grid([s.replace('□', caja) + f' = {v}' for s, v, _ in casos])
    e1 = ejercicio(n, '🔎', 'Escribe el número primo que falta:', cuerpo)
    x = {2: 1, 3: 2, 5: 2}
    assert valor(x) == 450
    pr = [(9, {3: 2}), (4, {2: 2}), (25, {5: 2}), (30, {2: 1, 3: 1, 5: 1})]
    sol = [divisible(x, f) for _, f in pr]
    assert sol == [True, False, True, True]
    assert all(s == (450 % k == 0) for (k, _), s in zip(pr, sol))
    m = {2: 3, 5: 1}
    assert divisible(m, {2: 3})
    cuerpo = mira(f'<div class="x56-fila">2³ × 5 → ¿entre 8 = 2³? {sn("SÍ")} &nbsp;(tiene 2³)</div>')
    cuerpo += '<div class="x56-fila"><b>2 × 3² × 5²</b> es divisible entre…</div>'
    cuerpo += grid([f'…{k} = {pot(f)}? {sn()}' for k, f in pr])
    e2 = ejercicio(n + 1, '🧮', 'Sin calcular el número, rodea SÍ o NO:', cuerpo)
    return e1 + e2


# ───────────── Números: fracciones, decimales y % ─────────────
def fdp_f1(n):
    def orden(it):
        return [s for s, v in sorted(it, key=lambda t: t[1])]
    mod = [('0,3', F(3, 10)), (fr(1, 4), F(1, 4)), ('35 %', F(35, 100))]
    assert [v for _, v in sorted(mod, key=lambda t: t[1])] == [F(1, 4), F(3, 10), F(35, 100)]
    grupos = [[(fr(7, 20), F(7, 20)), ('0,3', F(3, 10)), ('32 %', F(32, 100))],
              [('0,6', F(6, 10)), (fr(13, 20), F(13, 20)), ('62 %', F(62, 100))],
              [('0,95', F(95, 100)), ('92 %', F(92, 100)), (fr(9, 10), F(9, 10))]]
    for g in grupos:
        assert len({v for _, v in g}) == 3
    assert [[v for _, v in sorted(g, key=lambda t: t[1])] for g in grupos] == [
        [F(3, 10), F(32, 100), F(7, 20)], [F(6, 10), F(62, 100), F(13, 20)], [F(9, 10), F(92, 100), F(95, 100)]]
    alto = 'height:auto;line-height:1.2;padding:2px 0;'
    cuerpo = mira(f'<div class="x56-fila">0,3 · {fr(1, 4)} · 35 % → '
                  f'<span class="x56-c ok" style="min-width:60px;{alto}">{fr(1, 4, True)}</span> &lt; {c("0,3", 60)} &lt; {c("35 %", 60)} '
                  '&nbsp;(0,25 &lt; 0,3 &lt; 0,35)</div>')
    cuerpo += filas([' · '.join(s for s, _ in g) + f' → {c(w=60)} &lt; {c(w=60)} &lt; {c(w=60)}' for g in grupos])
    e1 = ejercicio(n, '📊', 'Pasa todo a decimal en tu cabeza y ordena de <b>menor a mayor</b>:', cuerpo)
    assert F(9, 25) == F(36, 100) and gcd(9, 25) == 1
    e2 = ejercicio(n + 1, '👓', 'Resuelve el problema:',
                   problema('En una clase de <b>25 alumnos</b>, <b>9</b> llevan gafas. Escribe la parte de la clase que lleva gafas '
                            'como fracción, como decimal y como porcentaje.'))
    return e1 + e2


def fdp_f2(n):
    assert F(7, 25) == F(28, 100)
    casos = [(9, 20), (7, 125)]
    res = []
    for a, b in casos:
        for den in (10, 100, 1000):
            if den % b == 0:
                res.append((a * den // b, den, a / b))
                break
    assert res == [(45, 100, 0.45), (56, 1000, 0.056)]
    ya = {(5, 8), (7, 40), (9, 25), (11, 8), (1, 3), (5, 6), (7, 20), (13, 25), (4, 9), (3, 40), (3, 20), (9, 50),
          (7, 12), (9, 15), (5, 14), (7, 15), (1, 4), (3, 8), (1, 6)}
    assert not set(casos) & ya
    e1 = ejercicio(n, '✖️', 'Otra forma sin dividir: busca una fracción igual con denominador 10, 100 o 1.000. La primera fila es el modelo:',
                   tabla(['Fracción', 'Con denominador 10, 100 o 1.000', 'Decimal'],
                         [fr(7, 25, True), f'{fr(7, 25, True)} = {fr(28, 100, True)}', '0,28'],
                         [(fr(a, b), '', '') for a, b in casos]))
    per = [(1, 9), (7, 9), (2, 11), (5, 11)]
    rep = []
    for a, b in per:
        s = f'{a / b:.6f}'
        rep.append(s[2:4])
    assert rep == ['11', '77', '18', '45']
    cuerpo = mira(f'<div class="x56-fila">{fr(2, 3)} = 0,{rod("6")}66… &nbsp;→ se repite el <b>6</b></div>')
    cuerpo += grid([f'{fr(a, b)} = {c(w=110)}' for a, b in per])
    e2 = ejercicio(n + 1, '🔁', 'Divide, escribe el decimal con tres o cuatro cifras y «…», y rodea lo que se repite:', cuerpo)
    return e1 + e2


def fdp_f4(n):
    assert round(2.3 * 100, 6) == 230
    casos = [1.6, 0.007, 4, 1.05]
    pc = [round(x * 100, 6) for x in casos]
    assert pc == [160, 0.7, 400, 105]
    ya = {125, 350, 240, 0.5, 0.2, 150, 200, 110, 1.5, 250, 130, 90, 100, 0.9, 101, 99, 180, 0.3}
    assert not set(pc) & ya
    cuerpo = mira(f'<div class="x56-fila">2,3 = 2,3 × 100 = {c("230 %", 80)}</div>')
    cuerpo += grid([f'{d(x)} = {c(w=100)}' for x in casos])
    e1 = ejercicio(n, '🔁', 'Escribe cada decimal como porcentaje:', cuerpo)
    assert 2.25 * 80 == 180 and 0.004 * 2500 == 10
    e2 = ejercicio(n + 1, '🌳', 'Resuelve el problema:',
                   problema('Un árbol medía <b>80 cm</b> cuando lo plantaron. Ahora mide el <b>225 %</b> de lo que medía. '
                            '¿Cuántos centímetros mide ahora?'))
    return e1 + e2


def fdp_f6(n):
    mod = [('0,7', F(7, 10)), (fr(3, 5), F(3, 5)), ('65 %', F(65, 100))]
    assert sorted(v for _, v in mod) == [F(3, 5), F(65, 100), F(7, 10)]
    grupos = [[(fr(3, 8), F(3, 8)), ('0,4', F(4, 10)), ('35 %', F(35, 100))],
              [('130 %', F(130, 100)), ('1,2', F(12, 10)), (fr(5, 4), F(5, 4))]]
    for g in grupos:
        assert len({v for _, v in g}) == 3
    assert [[v for _, v in sorted(g, key=lambda t: t[1])] for g in grupos] == [
        [F(35, 100), F(3, 8), F(4, 10)], [F(12, 10), F(5, 4), F(130, 100)]]
    alto = 'height:auto;line-height:1.2;padding:2px 0;'
    cuerpo = mira(f'<div class="x56-fila">0,7 · {fr(3, 5)} · 65 % → '
                  f'<span class="x56-c ok" style="min-width:60px;{alto}">{fr(3, 5, True)}</span> &lt; {c("65 %", 60)} &lt; {c("0,7", 60)} '
                  '&nbsp;(0,6 &lt; 0,65 &lt; 0,7)</div>')
    cuerpo += filas([' · '.join(s for s, _ in g) + f' → {c(w=60)} &lt; {c(w=60)} &lt; {c(w=60)}' for g in grupos])
    e1 = ejercicio(n, '📊', 'Ordena de <b>menor a mayor</b>:', cuerpo)
    assert F(3, 8) * 480 == 180 and F(3, 8) * 100 == F(75, 2)
    e2 = ejercicio(n + 1, '🚌', 'Resuelve el problema:',
                   problema('Un colegio tiene <b>480 alumnos</b> y <b>' + fr(3, 8) + '</b> de ellos van en autobús. '
                            '¿Qué porcentaje de alumnos va en autobús? ¿Cuántos alumnos son?'))
    return e1 + e2


# ───────────── Números: enteros ─────────────
def recta(puntos, lo=-6, hi=6):
    """Recta numérica con rayitas; solo se rotulan lo, 0 y hi. puntos = [(letra, valor, color, borde)]."""
    W, x0, paso = 620, 30, 560 / (hi - lo)
    X = lambda v: x0 + (v - lo) * paso
    s = f'<svg width="{W}" height="86" viewBox="0 0 {W} 86" style="display:block;margin:6px auto">'
    s += f'<line x1="{x0 - 15}" y1="50" x2="{X(hi) + 15}" y2="50" stroke="#2f6fb5" stroke-width="2.5"/>'
    for v in range(lo, hi + 1):
        s += f'<line x1="{X(v)}" y1="42" x2="{X(v)}" y2="58" stroke="#2f6fb5" stroke-width="{3 if v == 0 else 1.8}"/>'
    for v in (lo, 0, hi):
        t = ('−' + str(-v)) if v < 0 else str(v)
        s += f'<text x="{X(v)}" y="78" text-anchor="middle" font-size="16" font-weight="700" fill="#1F3D2B">{t}</text>'
    for le, v, fill, st in puntos:
        s += (f'<circle cx="{X(v)}" cy="50" r="8" fill="{fill}" stroke="{st}" stroke-width="2"/>'
              f'<text x="{X(v)}" y="28" text-anchor="middle" font-size="17" font-weight="800" fill="{st}">{le}</text>')
    return s + '</svg>'


def ent_f1(n):
    pts = [('M', -4), ('A', -2), ('B', 3), ('C', -5), ('D', 5)]
    assert len({v for _, v in pts}) == 5 and all(v not in (-6, 0, 6) for _, v in pts)
    col = {'M': ('#cdeec8', '#3d8a37'), 'A': ('#cfe3fa', '#2f6fb5'), 'B': ('#fde9a8', '#b7791f'),
           'C': ('#fbd0cb', '#c0392b'), 'D': ('#e9d5ff', '#7e22ce')}
    svg = recta([(le, v, *col[le]) for le, v in pts])
    cuerpo = mira(f'<div class="x56-fila">El punto <b>M</b> está 4 rayitas a la izquierda del 0 → M = {c("−4", 50)}</div>')
    cuerpo += svg + grid([f'{le} = {c(w=60)}' for le, _ in pts[1:]])
    e1 = ejercicio(n, '📍', 'Cuenta las rayitas desde el 0 y escribe el número entero de cada punto:', cuerpo)
    nums = [('−6 °C en un termómetro', ''), ('+3.000 m en el mapa de una montaña', ''),
            ('−40 m en el mapa del mar', ''), ('−15 € en la cuenta del banco', '')]
    lin = '<span class="x56-l" style="display:inline-block;width:100%;min-width:0"></span>'
    cuerpo = mira('<div class="x56-fila">−3 en el botón de un ascensor → <span class="x56-l ok">el tercer sótano</span></div>')
    cuerpo += ''.join(f'<div class="x56-fila" style="display:flex;gap:8px;white-space:nowrap"><span>{s} →</span>{lin}</div>'
                      for s, _ in nums)
    e2 = ejercicio(n + 1, '💬', 'Escribe con palabras qué significa cada número:', cuerpo)
    return e1 + e2


def ent_f3(n):
    casos = [-25, 36, 0, -52]
    ya = {9, -3, 15, -20, 1, -48, -6, 11, -130, 7, -12, -9, -13}
    assert not set(casos) & ya
    op = [-x for x in casos]
    ab = [abs(x) for x in casos]
    assert op == [25, -36, 0, 52] and ab == [25, 36, 0, 52]
    m = lambda x: ('−' + str(-x)) if x < 0 else str(x)
    e1 = ejercicio(n, '🔢', 'Completa la tabla. La primera fila es el modelo:',
                   tabla(['Número', 'Su opuesto', 'Valor absoluto'],
                         ['−13', '13', '|−13| = 13'],
                         [(m(x), '', '') for x in casos]))
    pistas = [('Es positivo y su opuesto es −23.', 23), ('Es negativo y está a 16 pasos del 0.', -16),
              ('Su opuesto es 31.', -31), ('Su valor absoluto es 0.', 0)]
    assert -pistas[0][1] == -23 and abs(pistas[1][1]) == 16 and pistas[1][1] < 0
    assert -pistas[2][1] == 31 and abs(pistas[3][1]) == 0
    cuerpo = mira(f'<div class="x56-fila">Es negativo y su valor absoluto es 4. → {c("−4", 50)}</div>')
    cuerpo += filas([f'{p} → {c(w=60)}' for p, _ in pistas])
    e2 = ejercicio(n + 1, '🕵️', '¿Qué número es?', cuerpo)
    return e1 + e2


EXTRAS = {
    '6/matematicas/geometria/angulos-de-los-poligonos/ficha-1.html': ang_f1,
    '6/matematicas/geometria/angulos-de-los-poligonos/ficha-5.html': ang_f5,
    '6/matematicas/geometria/poligonos-regulares-y-apotema/ficha-1.html': apot_f1,
    '6/matematicas/medida/el-tiempo-y-la-velocidad/ficha-4.html': vel_f4,
    '6/matematicas/medida/el-tiempo-y-la-velocidad/ficha-5.html': vel_f5,
    '6/matematicas/medida/escalas-mapas-y-planos/ficha-6.html': esc_f6,
    '6/matematicas/medida/sistema-metrico-repaso/ficha-1.html': sm_f1,
    '6/matematicas/medida/sistema-metrico-repaso/ficha-3.html': sm_f3,
    '6/matematicas/medida/sistema-metrico-repaso/ficha-4.html': sm_f4,
    '6/matematicas/medida/sistema-metrico-repaso/ficha-5.html': sm_f5,
    '6/matematicas/medida/sistema-metrico-repaso/ficha-6.html': sm_f6,
    '6/matematicas/medida/volumen-capacidad-y-masa/ficha-3.html': vol_f3,
    '6/matematicas/medida/volumen-capacidad-y-masa/ficha-4.html': vol_f4,
    '6/matematicas/numeros/descomposicion-en-factores-primos/ficha-1.html': fp_f1,
    '6/matematicas/numeros/descomposicion-en-factores-primos/ficha-4.html': fp_f4,
    '6/matematicas/numeros/descomposicion-en-factores-primos/ficha-5.html': fp_f5,
    '6/matematicas/numeros/descomposicion-en-factores-primos/ficha-6.html': fp_f6,
    '6/matematicas/numeros/fracciones-decimales-y-porcentajes/ficha-1.html': fdp_f1,
    '6/matematicas/numeros/fracciones-decimales-y-porcentajes/ficha-2.html': fdp_f2,
    '6/matematicas/numeros/fracciones-decimales-y-porcentajes/ficha-4.html': fdp_f4,
    '6/matematicas/numeros/fracciones-decimales-y-porcentajes/ficha-6.html': fdp_f6,
    '6/matematicas/numeros/los-numeros-enteros/ficha-1.html': ent_f1,
    '6/matematicas/numeros/los-numeros-enteros/ficha-3.html': ent_f3,
}

if __name__ == '__main__':
    for k, f in EXTRAS.items():
        f(10)
    print('ok', len(EXTRAS))
