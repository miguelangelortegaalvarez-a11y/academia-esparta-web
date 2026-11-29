import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent))
from motor import *
from decimal import Decimal as D
import math

PI = D('3.14')
_problema = problema


def problema(texto, letra=None, alto=130):
    """Como el del motor, pero sin partir «15 cm» entre dos renglones."""
    texto = re.sub(r'<b>([^<\s]+) ([^<\s]+)</b>', lambda m: f'<b>{m.group(1)}&nbsp;{m.group(2)}</b>', texto)
    return _problema(texto, letra, alto)
T = Tema('problemas', 'problemas-de-geometria-y-medida', 'Problemas de geometría y medida', 'Problemas de geometría y medida',
         'PROBLEMAS', 'Resolución de problemas')

OSC = '#333'


def tw(t):  # ancho aproximado de un rótulo de 15 px
    return len(t) * 8.6


def txt(x, y, t, anc='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anc}" font-size="15" stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{t}</text>'


def cota_h(x1, x2, y, lab, abajo=True):
    ty = y + 18 if abajo else y - 7
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{OSC}" stroke-width="1.5"/>'
            f'<line x1="{x1}" y1="{y-5}" x2="{x1}" y2="{y+5}" stroke="{OSC}" stroke-width="1.5"/>'
            f'<line x1="{x2}" y1="{y-5}" x2="{x2}" y2="{y+5}" stroke="{OSC}" stroke-width="1.5"/>' + txt((x1 + x2) / 2, ty, lab))


def cota_v(x, y1, y2, lab, dcha=True):
    tx = x + 8 if dcha else x - 8
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{OSC}" stroke-width="1.5"/>'
            f'<line x1="{x-5}" y1="{y1}" x2="{x+5}" y2="{y1}" stroke="{OSC}" stroke-width="1.5"/>'
            f'<line x1="{x-5}" y1="{y2}" x2="{x+5}" y2="{y2}" stroke="{OSC}" stroke-width="1.5"/>'
            + txt(tx, (y1 + y2) / 2 + 5, lab, 'start' if dcha else 'end'))


def svg(w, h, cuerpo):
    return f'<svg width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">{cuerpo}</svg>'


def poly(pts, color):
    f, s = COL[color]
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{f}" stroke="{s}" stroke-width="2.5" stroke-linejoin="round"/>'


def rect_fig(w, h, lw, lh, color=0):
    x0, y0 = 8, 8
    c = poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color)
    c += cota_h(x0, x0 + w, y0 + h + 14, lw) + cota_v(x0 + w + 14, y0, y0 + h, lh)
    return svg(x0 + w + 24 + tw(lh), y0 + h + 40, c)


def tri_fig(b, h, a, lb, lh, li=None, ld=None, color=1):
    """Triángulo base b px, altura h px, vértice a px desde la izquierda; altura discontinua."""
    x0 = 12 + (tw(li) if li else 0)
    y0 = 10
    A, B, C = (x0, y0 + h), (x0 + b, y0 + h), (x0 + a, y0)
    c = poly([A, B, C], color)
    c += f'<line x1="{C[0]}" y1="{C[1]}" x2="{C[0]}" y2="{A[1]}" stroke="{OSC}" stroke-width="1.8" stroke-dasharray="6 4"/>'
    c += f'<polyline points="{C[0]},{A[1]-10} {C[0]+10},{A[1]-10} {C[0]+10},{A[1]}" fill="none" stroke="{OSC}" stroke-width="1.3"/>'
    c += txt(C[0] + 6, y0 + h * 0.8, lh, 'start')
    c += cota_h(A[0], B[0], y0 + h + 14, lb)
    if li:
        c += txt((A[0] + C[0]) / 2 - 8, (A[1] + C[1]) / 2, li, 'end')
    if ld:
        c += txt((B[0] + C[0]) / 2 + 8, (B[1] + C[1]) / 2, ld, 'start')
    W = x0 + b + 14 + (tw(ld) if ld else 0)
    return svg(W, y0 + h + 40, c)


def reg_fig(n, R, ll, la, color=2):
    """Polígono regular con el lado de abajo horizontal y la apotema discontinua."""
    cx = R + 14
    cy = R + 10
    pts = []
    for k in range(n):
        t = math.radians(90 + 180 / n + 360 * k / n)
        pts.append((cx + R * math.cos(t), cy + R * math.sin(t)))
    ap = R * math.cos(math.pi / n)
    c = poly(pts, color)
    c += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+ap:.1f}" stroke="{OSC}" stroke-width="1.8" stroke-dasharray="6 4"/>'
    c += f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{OSC}"/>'
    c += txt(cx - 6, cy + ap * 0.35 + 5, la, 'end')
    yb = cy + ap
    c += txt(cx, yb + 19, ll)
    return svg(2 * cx + tw(la) / 2, yb + 28, c)


def l_fig(sc, W, H, w_top, h_der, color=3):
    """Figura en L: ancho total W, alto H, arriba w_top de ancho; a la derecha baja h_der."""
    x0, y0 = 46, 10
    pts = [(x0, y0), (x0 + w_top * sc, y0), (x0 + w_top * sc, y0 + (H - h_der) * sc), (x0 + W * sc, y0 + (H - h_der) * sc),
           (x0 + W * sc, y0 + H * sc), (x0, y0 + H * sc)]
    c = poly(pts, color)
    c += cota_h(x0, x0 + W * sc, y0 + H * sc + 14, f'{num(W)} m')
    c += cota_v(x0 - 14, y0, y0 + H * sc, f'{num(H)} m', dcha=False)
    c += cota_h(x0, x0 + w_top * sc, y0 - 0 + 0, '', abajo=False) if False else ''
    c += txt(x0 + w_top * sc / 2, y0 + 20, f'{num(w_top)} m')
    c += txt(x0 + W * sc + 8, y0 + (H - h_der / 2) * sc + 5, f'{num(h_der)} m', 'start')
    return svg(x0 + W * sc + 14 + tw(f'{num(h_der)} m'), y0 + H * sc + 40, c)


def rect_semi_fig(sc, w, h, color=4):
    x0 = 10
    r = w * sc / 2
    y0 = 10 + r
    f, s = COL[color]
    W, Hh = w * sc, h * sc
    c = (f'<path d="M{x0},{y0} A{r},{r} 0 0 1 {x0+W},{y0} L{x0+W},{y0+Hh} L{x0},{y0+Hh} Z" fill="{f}" stroke="{s}" stroke-width="2.5" stroke-linejoin="round"/>'
         f'<line x1="{x0}" y1="{y0}" x2="{x0+W}" y2="{y0}" stroke="{s}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    c += cota_h(x0, x0 + W, y0 + Hh + 14, f'{num(w)} m') + cota_v(x0 + W + 14, y0, y0 + Hh, f'{num(h)} m')
    return svg(x0 + W + 24 + tw(f'{num(h)} m'), y0 + Hh + 40, c)


def cuad_hueco_fig(sc, l, r, color=5):
    x0, y0 = 10, 10
    L = l * sc
    f, s = COL[color]
    c = poly([(x0, y0), (x0 + L, y0), (x0 + L, y0 + L), (x0, y0 + L)], color)
    cx, cy = x0 + L / 2, y0 + L / 2
    c += f'<circle cx="{cx}" cy="{cy}" r="{r*sc}" fill="#fff" stroke="{s}" stroke-width="2.5"/>'
    c += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*sc}" y2="{cy}" stroke="{OSC}" stroke-width="1.8"/><circle cx="{cx}" cy="{cy}" r="2.5" fill="{OSC}"/>'
    c += txt(cx + 14, cy - 8, f'{num(r)} m')
    c += cota_h(x0, x0 + L, y0 + L + 14, f'{num(l)} m') + cota_v(x0 + L + 14, y0, y0 + L, f'{num(l)} m')
    return svg(x0 + L + 24 + tw(f'{num(l)} m'), y0 + L + 40, c)


def caja_fig(a, b, c_, la, lb, lc, color=2):
    """Ortoedro en perspectiva caballera: a = largo (px), b = fondo (px, se dibuja a la mitad en diagonal), c_ = alto."""
    f, s = COL[color]
    dx, dy = b * 0.5, -b * 0.4
    x0, y0 = 10, 14 - dy
    P = lambda x, y: (x0 + x, y0 + y)
    fr = [P(0, 0), P(a, 0), P(a, c_), P(0, c_)]
    top = [P(0, 0), P(dx, dy), P(a + dx, dy), P(a, 0)]
    lat = [P(a, 0), P(a + dx, dy), P(a + dx, c_ + dy), P(a, c_)]
    cu = ''
    for pts, op in ((fr, 1), (top, .75), (lat, .55)):
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        cu += f'<polygon points="{p}" fill="{f}" fill-opacity="{op}" stroke="{s}" stroke-width="2.2" stroke-linejoin="round"/>'
    cu += cota_h(x0, x0 + a, y0 + c_ + 14, la)
    cu += cota_v(x0 + a + dx + 12, y0 + dy, y0 + c_ + dy, lc)
    cu += txt(x0 + a + dx / 2 + 8, y0 + c_ + dy / 2 + 22, lb, 'start')
    return svg(x0 + a + dx + 22 + max(tw(lc), tw(lb)), y0 + c_ + 40, cu)




def mini(modelo, items):
    """Extra corto en un solo renglón: el modelo resuelto en su caja punteada y los ítems al lado."""
    return ('<div class="fl" style="display:flex;flex-wrap:wrap;gap:6px 24px;align-items:center">'
            f'<span class="mira" style="margin:0;padding:1px 12px">Mira: {modelo}</span>' + ''.join(f'<span>{i}</span>' for i in items) + '</div>')

def figs(items):
    return '<div class="fig">' + ''.join(f'<div>{s}<div>{t}</div></div>' for s, t in items) + '</div>'


def pa_pills(sit):
    return '<div class="vf">' + ''.join(f'<div class="vf-it"><span>{t}</span><span class="pills"><span class="pv">P</span><span class="pv">A</span></span></div>' for t, _ in sit) + '</div>'


def dd(s):
    return D(s.replace(',', '.'))


# ═════════ ficha 1 ═════════
F = T.ficha(1, 'Perímetro y área', '📐', NIV[1], 'problemas de perímetro y área de rectángulos, cuadrados y triángulos, con dibujo acotado')
assert 2 * (9 + 5) == 28 and 9 * 5 == 45
F.recuerda('El <b>perímetro</b> es la suma de los lados (vallas, rodapiés, cenefas) y va en m, cm… El <b>área</b> es la superficie (suelo, pintura, césped) y va en m², cm²…',
           '<b>Rectángulo</b>: A = base × altura &nbsp;·&nbsp; <b>Triángulo</b>: A = base × altura : 2. &nbsp; Ejemplo: huerto de 9 m por 5 m → <span class="rec-ej">P = 28 m · A = 45 m²</span>')
sit = [('Poner rodapié alrededor de una habitación', 'P'), ('Comprar losetas para el suelo de la cocina', 'A'), ('Pintar una pared del salón', 'A'),
       ('Rodear un campo de fútbol con una cinta', 'P'), ('Cubrir de césped un jardín', 'A'), ('Coser una cenefa en el borde de un mantel', 'P')]
F.ej('🎯', '¿Qué hay que calcular, el perímetro (<b>P</b>) o el área (<b>A</b>)? Rodea:', pa_pills(sit))
# figuras
assert 2 * (13 + 7) == 40 and 13 * 7 == 91
assert 4 * 8 == 32 and 8 * 8 == 64
assert 13 + 14 + 15 == 42 and 14 * 12 // 2 == 84 and 5 ** 2 + 12 ** 2 == 13 ** 2 and 9 ** 2 + 12 ** 2 == 15 ** 2
F.resp('40', '91', '32', '64', '42', '84')
caja2 = lambda u: f'<div class="fl">P = {cj(w=64)} {u}</div><div class="fl">A = {cj(w=64)} {u}²</div>'
F.ej('📏', 'Calcula el perímetro y el área de cada figura:',
     figs([(rect_fig(13 * 11, 7 * 11, '13 cm', '7 cm', 0), caja2('cm')),
           (rect_fig(8 * 11, 8 * 11, '8 cm', '8 cm', 3), caja2('cm')),
           (tri_fig(14 * 9, 12 * 9, 5 * 9, '14 cm', '12 cm', '13 cm', '15 cm', 1), caja2('cm'))]))
assert 2 * (18 + 11) == 58 and 5 * 6 // 2 == 15
F.resp('58', '15')
F.ej('🏡', 'Resuelve los problemas:',
     problema('Un patio rectangular mide <b>18 m</b> de largo y <b>11 m</b> de ancho. ¿Cuántos metros de valla hacen falta para rodearlo?', 'a') +
     problema('La vela de un barco es un triángulo de <b>5 m</b> de base y <b>6 m</b> de altura. ¿Cuántos m² de tela tiene?', 'b'))
assert 4 * 4 * 23 == 368 and 3 * 2 * (25 + 10) == 210
F.resp('368', '210')
F.ej('🏊', 'Resuelve los problemas (dos pasos):',
     problema('El suelo de una cocina cuadrada mide <b>4 m</b> de lado. Cada m² de baldosas cuesta <b>23 €</b>. ¿Cuánto cuestan las baldosas de toda la cocina?', 'a') +
     problema('Una piscina rectangular mide <b>25 m</b> de largo y <b>10 m</b> de ancho. Un socorrista da <b>3 vueltas</b> andando alrededor de la piscina, pegado al borde. ¿Cuántos metros recorre?', 'b'))
# extras
assert 2 * (11 + 4) == 30 and 11 * 4 == 44
assert 2 * (20 + 9) == 58 and 20 * 9 == 180 and 4 * 17 == 68 and 17 * 17 == 289
F.resp('180', '68', '289')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Rectángulo de 11 m por 4 m → P = 11 + 4 + 11 + 4 = {ok("30", 50)} m · A = 11 × 4 = {ok("44", 50)} m²')) +
        fila(f'Rectángulo de 20 cm por 9 cm → P = {cj(w=64)} cm · A = {cj(w=64)} cm²') +
        fila(f'Cuadrado de 17 m de lado → P = {cj(w=64)} m · A = {cj(w=64)} m²'))
assert 80 * 45 / 2 == 1800
F.resp('1.800')
F.extra('🪧', 'Resuelve el problema:',
        problema('Un cartel triangular tiene <b>80 cm</b> de base y <b>45 cm</b> de altura. ¿Cuántos cm² de papel hacen falta para forrarlo por delante?'))
assert D('4.5') * D('3.2') == D('14.40')
F.resp('14,4')
F.extra('🛏️', 'Resuelve el problema:',
        problema('Un dormitorio rectangular mide <b>4,5 m</b> de largo y <b>3,2 m</b> de ancho. ¿Cuántos m² de moqueta hacen falta para cubrir el suelo?'))

assert 10 * 7 / 2 == 35 and 12 * 9 / 2 == 54 and 14 * 9 / 2 == 63
F.resp('54', '63')
F.extra('📐', 'Área de triángulos (base × altura : 2). Completa como en el modelo:',
        mini(f'10 y 7 → {ok("35", 44)}', [f'12 y 9 → {cj(w=60)}', f'14 y 9 → {cj(w=60)}']))
F.extras.insert(0, F.extras.pop())  # corto: primero, para tapar el hueco de la pág. 1

# ═════════ ficha 2 ═════════
F = T.ficha(2, 'Polígonos regulares y círculo', '🛑', NIV[2], 'problemas de perímetro y área de polígonos regulares con la apotema y del círculo, con π = 3,14')
assert 6 * 8 == 48 and 48 * D('6.9') / 2 == D('165.6')
F.recuerda('<b>Polígono regular</b>: P = nº de lados × lado · <b>A = P × apotema : 2</b>. &nbsp; <b>Círculo</b>: L = 2 × 3,14 × r · A = 3,14 × r × r.',
           'Ejemplo: hexágono de 8 cm de lado y 6,9 cm de apotema → P = 48 cm → <span class="rec-ej">A = 48 × 6,9 : 2 = 165,6 cm²</span>')
a1 = 5 * 12 * D('8.3') / 2
a2 = 8 * 5 * D(6) / 2
a3 = 6 * 14 * D('12.1') / 2
assert (a1, a2, a3) == (D('249'), D('120'), D('508.2'))
# apotemas reales (redondeadas a la décima)
assert round(12 / (2 * math.tan(math.pi / 5)), 1) == 8.3 and round(5 / (2 * math.tan(math.pi / 8)), 0) == 6 and round(14 / (2 * math.tan(math.pi / 6)), 1) == 12.1
F.resp('249', '120', '508,2')
F.ej('⬡', 'Calcula el área de cada polígono regular:',
     figs([(reg_fig(5, 76, '12 cm', '8,3 cm', 2), f'A = {cj(w=86)} cm²'),
           (reg_fig(8, 72, '5 cm', '6 cm', 4), f'A = {cj(w=86)} cm²'),
           (reg_fig(6, 72, '14 cm', '12,1 cm', 1), f'A = {cj(w=86)} cm²')]))
assert 6 * 60 * 52 / 2 == 9360 and 8 * 25 == 200
F.resp('9.360', '200')
F.ej('🪑', 'Resuelve el problema:',
     problema('Una mesa tiene forma de hexágono regular de <b>60 cm</b> de lado y <b>52 cm</b> de apotema. ¿Cuántos cm² mide su superficie?'))
F.ej('🛑', 'Resuelve el problema:',
     problema('Una señal de STOP es un octógono regular de <b>25 cm</b> de lado. ¿Cuántos centímetros de cinta hacen falta para rodear su borde?'))
assert PI * 6 * 6 == D('113.04') and PI * 60 * 25 == D('4710.00') and D('4710') / 100 == D('47.1')
F.resp('113,04', '47,1')
F.ej('🎠', 'Resuelve los problemas:',
     problema('La plataforma redonda de un tiovivo tiene <b>6 m</b> de radio. ¿Cuántos m² de suelo ocupa?', 'a') +
     problema('La rueda de una carretilla mide <b>60 cm</b> de diámetro. ¿Cuántos <b>metros</b> avanza la carretilla en <b>25 vueltas</b> de la rueda?', 'b', alto=150))
# extras
assert 4 * 6 * D(3) / 2 == 36 and 5 * 20 * D('13.8') / 2 == D('690') and 8 * 10 * D('12.1') / 2 == D('484')
F.resp('690', '484')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Cuadrado de 6 cm de lado y 3 cm de apotema → P = 24 cm → A = 24 × 3 : 2 = {ok("36", 50)} cm²')) +
        fila(f'Pentágono de 20 m de lado y 13,8 m de apotema → A = {cj(w=86)} m²') +
        fila(f'Octógono de 10 cm de lado y 12,1 cm de apotema → A = {cj(w=86)} cm²'))
assert 2 * PI * 15 == D('94.20') and PI * 15 * 15 == D('706.50')
F.resp('94,2', '706,5')
F.extra('⛲', 'Resuelve el problema:',
        problema('Una plaza redonda tiene <b>15 m</b> de radio. a) ¿Cuántos metros de banco corrido hacen falta para rodearla? b) ¿Cuántos m² hay que pavimentar?', alto=150))
assert D('37.68') / PI == 12
F.extra('🦆', 'Resuelve el problema:',
        problema('El borde de un estanque redondo mide <b>37,68 m</b>. ¿Cuál es su radio?'))

assert 8 * 9 == 72 and 10 * 7 == 70 and D(87) / 6 == D('14.5')
F.resp('70', '14,5')
F.extra('📏', 'Polígonos regulares: perímetro o lado. Completa como en el modelo:',
        mini(f'octógono, lado 9 → P = {ok("72", 44)}', [f'decágono, lado 7 → P = {cj(w=60)}', f'hexágono, P = 87 → lado = {cj(w=60)}']))
F.extras.insert(0, F.extras.pop())  # corto: primero, para tapar el hueco de la pág. 1

# ═════════ ficha 3 ═════════
F = T.ficha(3, 'Figuras compuestas', '🧩', NIV[2], 'área y perímetro de figuras compuestas: partirlas en rectángulos, triángulos y semicírculos, o restar el hueco; problemas de dos y tres pasos')
assert 10 * 6 + 10 * 3 // 2 == 75
F.recuerda('Para el área de una <b>figura compuesta</b>, pártela en figuras conocidas y <b>suma</b> sus áreas, o calcula la figura entera y <b>resta</b> el hueco.',
           'Ejemplo: un rectángulo de 10 m por 6 m con un triángulo encima (10 m de base y 3 m de altura) → 60 + 15 = <span class="rec-ej">75 m²</span>')
aL = 12 * 9 - 5 * 4
aS = 8 * 5 + PI * 4 * 4 / 2
aH = 10 * 10 - PI * 3 * 3
assert (aL, aS, aH) == (88, D('65.12'), D('71.74'))
F.resp('88', '65,12', '71,74')
F.ej('🧮', 'Calcula el área de cada figura coloreada (pártela o resta el hueco):',
     figs([(l_fig(11, 12, 9, 7, 5, 3), f'a) A = {cj(w=80)} m²'),
           (rect_semi_fig(13, 8, 5, 4), f'b) A = {cj(w=80)} m²'),
           (cuad_hueco_fig(12, 10, 3, 5), f'c) A = {cj(w=80)} m²')]))
pL = 2 * (12 + 9)
pS = 8 + 5 + 5 + PI * 8 / 2
assert pL == 42 and pS == D('30.56')
F.resp('42', '30,56')
F.ej('✏️', 'Ahora calcula el <b>perímetro</b> de las figuras a) y b) del ejercicio 1. Pista: en a) halla primero los lados que no tienen medida.',
     grid([f'a) P = {cj(w=86)} m', f'b) P = {cj(w=86)} m'], 2))
g = 20 * 15 - PI * 2 * 2
assert g == D('287.44')
pared = 5 * 3 - D('2') * D('0.8')
assert pared == D('13.4') and math.ceil(pared / 6) == 3 and pared / 6 > 2
F.resp('287,44', '13,4')
F.ej('🌱', 'Resuelve el problema:',
     problema('Un jardín rectangular de <b>20 m</b> por <b>15 m</b> tiene en el centro una fuente redonda de <b>2 m</b> de radio. El resto se cubre de césped. ¿Cuántos m² de césped hacen falta?', alto=150))
F.ej('🖌️', 'Resuelve el problema:',
     problema('Hay que pintar una pared de <b>5 m</b> de largo y <b>3 m</b> de alto que tiene una puerta de <b>2 m</b> de alto y <b>0,8 m</b> de ancho. Con un bote se pintan <b>6 m²</b>. ¿Cuántos botes hay que comprar?', alto=150))
# extras
assert 6 * 4 + 3 * 2 == 30 and 7 * 5 + 4 * 3 == 47 and 9 * 6 + 5 * 2 == 64
F.resp('47', '64')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Sala en L partida en rectángulos de 6 m por 4 m y de 3 m por 2 m → 24 + 6 = {ok("30", 50)} m²')) +
        fila(f'Rectángulos de 7 m por 5 m y de 4 m por 3 m → A = {cj(w=80)} m²') +
        fila(f'Rectángulos de 9 m por 6 m y de 5 m por 2 m → A = {cj(w=80)} m²'))
assert 30 * 25 - 20 * 15 == 450
F.resp('450')
F.extra('🖼️', 'Resuelve el problema:',
        problema('Un marco de fotos mide <b>30 cm</b> por <b>25 cm</b> por fuera, y el hueco de la foto mide <b>20 cm</b> por <b>15 cm</b>. ¿Cuántos cm² de madera tiene el marco?'))
v = 120 * 100 + PI * 60 * 60 / 2
assert v == D('17652')
F.resp('17.652')
F.extra('🪟', 'Resuelve el problema:',
        problema('Una ventana es un rectángulo de <b>120 cm</b> de ancho y <b>100 cm</b> de alto con un semicírculo encima del mismo ancho. ¿Cuántos cm² de cristal tiene?', alto=150))

# ═════════ ficha 4 ═════════
F = T.ficha(4, 'Volumen y capacidad', '📦', NIV[2], 'volumen de ortoedros y cubos, paso a litros (1 dm³ = 1 l) y problemas de llenar acuarios, piscinas y depósitos')
assert 5 * 4 * 2 == 40
F.recuerda('<b>Ortoedro</b>: V = largo × ancho × alto · <b>Cubo</b>: V = arista × arista × arista.',
           '<b>1 dm³ = 1 l</b> · 1 m³ = 1.000 l · 1 cm³ = 1 ml. &nbsp; Ejemplo: caja de 5 dm × 4 dm × 2 dm → <span class="rec-ej">V = 40 dm³ = 40 l</span>')
assert 7 * 4 * 3 == 84 and 5 ** 3 == 125 and 8 * 5 * D('2.5') == 100
F.resp('84', '125', '100')
F.ej('📦', 'Calcula el volumen de cada cuerpo:',
     figs([(caja_fig(7 * 16, 4 * 16, 3 * 16, '7 cm', '4 cm', '3 cm', 2), f'V = {cj(w=70)} cm³'),
           (caja_fig(5 * 16, 5 * 16, 5 * 16, '5 cm', '5 cm', '5 cm', 0), f'V = {cj(w=70)} cm³'),
           (caja_fig(8 * 14, 5 * 14, 35, '8 dm', '5 dm', '2,5 dm', 3), f'V = {cj(w=70)} dm³')]))
conv = [('3 m³', 'l', '3.000'), ('450 cm³', 'l', '0,45'), ('7.500 l', 'm³', '7,5'), ('0,8 m³', 'l', '800'), ('2.500 ml', 'dm³', '2,5')]
assert 3 * 1000 == 3000 and D(450) / 1000 == D('0.45') and D(7500) / 1000 == D('7.5') and D('0.8') * 1000 == 800 and D(2500) / 1000 == D('2.5')
F.resp(*[r for _, _, r in conv])
F.ej('🔁', 'Completa los cambios de unidad:', grid([f'{a} = {cj(w=80)} {u}' for a, u, _ in conv], 3))
assert 60 * 30 * 40 == 72000 and 72000 / 1000 == 72
pis = 10 * 6 * D('1.5') * 1000
assert pis == 90000 and pis / 500 == 180 and 180 // 60 == 3
F.resp('72', '90.000', '180')
F.ej('🐠', 'Resuelve el problema:',
     problema('Un acuario mide <b>60 cm</b> de largo, <b>30 cm</b> de ancho y <b>40 cm</b> de alto. ¿Cuántos litros de agua caben?', alto=150))
F.ej('🏊', 'Resuelve el problema:',
     problema('Una piscina mide <b>10 m</b> de largo, <b>6 m</b> de ancho y <b>1,5 m</b> de hondo. Se llena con una manguera que echa <b>500 l</b> por minuto. ¿Cuántas horas tarda en llenarse?', alto=150))
assert (40 // 10) * (30 // 10) * (20 // 10) == 24
F.resp('24')
F.ej('🧊', 'Resuelve el problema:',
     problema('En una caja de <b>40 cm</b> × <b>30 cm</b> × <b>20 cm</b> metemos cubos de <b>1 dm</b> de arista. ¿Cuántos cubos caben como máximo?'))
# extras
assert 3 * 2 * 1 == 6 and 4 * 2 * D('0.5') == 4 and D('1.5') * 1 * D('1.2') == D('1.8')
F.resp('4.000', '1,8', '1.800')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Depósito de 3 m × 2 m × 1 m → V = {ok("6", 40)} m³ = {ok("6.000", 70)} l')) +
        fila(f'Depósito de 4 m × 2 m × 0,5 m → V = {cj(w=60)} m³ = {cj(w=80)} l') +
        fila(f'Depósito de 1,5 m × 1 m × 1,2 m → V = {cj(w=60)} m³ = {cj(w=80)} l'))
assert 5 * 5 * 10 == 250 and 2000 // 250 == 8
F.resp('250')
F.extra('🧃', 'Resuelve el problema:',
        problema('Un brik de zumo mide <b>5 cm</b> × <b>5 cm</b> × <b>10 cm</b>. a) ¿Cuántos ml de zumo caben? b) ¿Cuántos briks hacen falta para tener <b>2 litros</b>?', alto=150))

# ═════════ ficha 5 ═════════
F = T.ficha(5, 'Escalas, velocidad y tiempo', '🗺️', NIV[3], 'problemas de varios pasos con escalas de mapas y planos, velocidad, distancia y tiempo, y cambios de unidades')
assert 90 * D('2.5') == 225
F.recuerda('Escala <b>1 : 50.000</b> → 1 cm del mapa son 50.000 cm = 500 m de la realidad.',
           '<b>distancia = velocidad × tiempo</b> · tiempo = distancia : velocidad. &nbsp; Ejemplo: a 90 km/h durante 2 h 30 min (2,5 h) → <span class="rec-ej">90 × 2,5 = 225 km</span>')
# 1 tabla mapa 1:200.000 → 1 cm = 2 km
filas = [('3 cm', ''), ('8,5 cm', ''), ('', '24 km'), ('', '5 km')]
assert 3 * 2 == 6 and D('8.5') * 2 == 17 and D(24) / 2 == 12 and D(5) / 2 == D('2.5')
F.resp('17', '12')
F.ej('🗺️', 'Un mapa está a escala <b>1 : 200.000</b>. Completa la tabla (pista: ¿cuántos km son 1 cm?):',
     tabla(None, [['<b>En el mapa</b>'] + [m for m, _ in filas], ['<b>En la realidad</b>'] + [r for _, r in filas]], cls='izq'))
assert 6 * 1 == 6 and D('4.5') * 1 == D('4.5') and 6 * D('4.5') == 27
km = 6 * D('2.5')
assert km == 15 and km / 20 == D('0.75')
F.resp('27', '45 min', '45 minutos')
F.ej('🏠', 'Resuelve el problema:',
     problema('En un plano a escala <b>1 : 100</b>, un salón rectangular mide <b>6 cm</b> de largo y <b>4,5 cm</b> de ancho. ¿Cuál es el área real del salón en m²?', alto=150))
F.ej('🚲', 'Resuelve el problema:',
     problema('Dos pueblos están a <b>6 cm</b> en un mapa a escala <b>1 : 250.000</b>. Si vamos en bici a <b>20 km/h</b>, ¿cuántos minutos tardamos?', alto=150))
h = D(420) / 120
assert h == D('3.5')  # 3 h 30 min → 9:15 + 3:30 = 12:45
assert D(4) / (D(20) / 60) == 12
F.resp('12:45', '12 km/h')
F.ej('🚆', 'Resuelve los problemas:',
     problema('Un tren sale a las <b>9:15</b> y recorre <b>420 km</b> a <b>120 km/h</b>. ¿A qué hora llega?', 'a', alto=150) +
     problema('Laura corre <b>4 km</b> en <b>20 minutos</b>. ¿A qué velocidad va, en km/h?', 'b'))
# extras
assert 25000 // 100 == 250 and 40000 // 100 == 400 and 1500000 // 100000 == 15
F.resp('400')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Escala 1 : 25.000 → 1 cm son 25.000 cm = {ok("250", 50)} m')) +
        grid([f'Escala 1 : 40.000 → 1 cm son {cj(w=70)} m', f'Escala 1 : 1.500.000 → 1 cm son {cj(w=70)} km'], 1))
dist = 100 * D('2.25')
assert dist == 225 and dist * 6 / 100 == D('13.5')
F.resp('13,5')
F.extra('🚗', 'Resuelve el problema:',
        problema('Un coche viaja <b>2 h 15 min</b> a <b>100 km/h</b> y gasta <b>6 litros</b> de gasolina cada 100 km. ¿Cuántos litros gasta en el viaje?', alto=150))
assert 3 * 100 / 60 == 5
F.extra('🐌', 'Resuelve el problema:',
        problema('Un caracol avanza <b>3 m</b> cada hora. ¿Cuántos <b>centímetros</b> avanza en un minuto?'))

# ═════════ ficha 6 ═════════
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de problemas de perímetro, área, volumen, capacidad, escalas y velocidad')
F.ej('🎯', 'Verdadero o falso:',
     vf([('Si duplicamos el lado de un cuadrado, su perímetro también se duplica.', True),
         ('Si duplicamos el lado de un cuadrado, su área también se duplica.', False),
         ('En un cubo de 1 m de arista caben 1.000 litros.', True),
         ('A 60 km/h se recorre 1 km cada minuto.', True),
         ('En un mapa a escala 1 : 10.000, 1 cm son 10 km.', False)]))


def casa_fig(sc, w, h, ht, color=1):
    x0, y0 = 10, 10
    W, Hh, Ht = w * sc, h * sc, ht * sc
    pts = [(x0, y0 + Ht), (x0 + W / 2, y0), (x0 + W, y0 + Ht), (x0 + W, y0 + Ht + Hh), (x0, y0 + Ht + Hh)]
    c = poly(pts, color)
    c += f'<line x1="{x0}" y1="{y0+Ht}" x2="{x0+W}" y2="{y0+Ht}" stroke="{COL[color][1]}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    c += f'<line x1="{x0+W/2}" y1="{y0}" x2="{x0+W/2}" y2="{y0+Ht}" stroke="{OSC}" stroke-width="1.8" stroke-dasharray="6 4"/>'
    c += txt(x0 + W / 2 + 6, y0 + Ht * 0.7, f'{num(ht)} m', 'start')
    c += cota_h(x0, x0 + W, y0 + Ht + Hh + 14, f'{num(w)} m') + cota_v(x0 + W + 14, y0 + Ht, y0 + Ht + Hh, f'{num(h)} m')
    return svg(x0 + W + 24 + tw(f'{num(h)} m'), y0 + Ht + Hh + 40, c)


aC = 12 * 7 + D(12 * 5) / 2
aS2 = 14 * 10 - PI * 5 * 5 / 2
assert aC == 114 and aS2 == D('100.75')
F.resp('114', '100,75')


def rect_menos_semi(sc, w, h, r, color=2):
    x0, y0 = 10, 10
    W, Hh, R = w * sc, h * sc, r * sc
    f, s = COL[color]
    cx = x0 + W / 2
    c = (f'<path d="M{x0},{y0} L{x0+W},{y0} L{x0+W},{y0+Hh} L{cx+R},{y0+Hh} A{R},{R} 0 0 0 {cx-R},{y0+Hh} L{x0},{y0+Hh} Z" '
         f'fill="{f}" stroke="{s}" stroke-width="2.5" stroke-linejoin="round"/>')
    c += f'<line x1="{cx-R}" y1="{y0+Hh}" x2="{cx+R}" y2="{y0+Hh}" stroke="{OSC}" stroke-width="1.8"/><circle cx="{cx}" cy="{y0+Hh}" r="2.5" fill="{OSC}"/>'
    c += txt(cx, y0 + Hh - 7 - 0, '') + txt(cx, y0 + Hh + 18, f'diámetro {num(2*r)} m')
    c += cota_h(x0, x0 + W, y0 - 0 + Hh + 36, f'{num(w)} m') + cota_v(x0 + W + 14, y0, y0 + Hh, f'{num(h)} m')
    return svg(x0 + W + 24 + tw(f'{num(h)} m'), y0 + Hh + 62, c)


F.ej('🧮', 'Calcula el área de cada figura coloreada:',
     figs([(casa_fig(11, 12, 7, 5, 1), f'A = {cj(w=86)} m²'),
           (rect_menos_semi(11, 14, 10, 5, 2), f'A = {cj(w=86)} m²')]))
dep = 2 * 2 * 2 * 1000
assert dep == 8000 and dep / 40 == 200 and 200 == 3 * 60 + 20
cam = 120 * 80 * 15
assert cam == 144000
F.resp('8.000', '200', '3 h 20 min', '144.000', '9.600')
F.ej('💧', 'Resuelve el problema:',
     problema('Un depósito con forma de cubo de <b>2 m</b> de arista está lleno de agua. Se vacía con un grifo que saca <b>40 litros</b> por minuto. ¿Cuánto tiempo tarda en vaciarse? Dalo en horas y minutos.', alto=150))
F.ej('🌾', 'Resuelve el problema:',
     problema('Un terreno rectangular de <b>120 m</b> por <b>80 m</b> se vende a <b>15 €</b> el m². ¿Cuánto cuesta el terreno?'))
lago = PI * 1
assert 2 * 50000 == 100000 and lago == D('3.14')
moto = D(72000) / 60
assert moto == 1200
F.resp('3,14', '1.200')
F.ej('🏍️', 'Resuelve los problemas:',
     problema('En un mapa a escala <b>1 : 50.000</b>, un lago redondo mide <b>2 cm</b> de diámetro. ¿Cuántos kilómetros mide el contorno real del lago?', 'a', alto=150) +
     problema('Una moto va a <b>72 km/h</b>. ¿Cuántos <b>metros</b> recorre en un minuto?', 'b'))
# extras
assert 6 * D('2.5') * 1 == 15 and 8 * D('3.5') * 2 == 56
F.resp('56', '56.000')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Ortoedro de 6 m × 2,5 m × 1 m → V = {ok("15", 40)} m³ = {ok("15.000", 76)} l')) +
        fila(f'Ortoedro de 8 m × 3,5 m × 2 m → V = {cj(w=60)} m³ = {cj(w=90)} l'))
assert 3 * D('2.4') * 4 == D('28.8')
F.resp('28,8')
F.extra('🧱', 'Resuelve el problema:',
        problema('Una habitación cuadrada de <b>3 m</b> de lado tiene <b>2,4 m</b> de alto. ¿Cuántos m² de pared hay que pintar si no hay puertas ni ventanas?'))

if __name__ == '__main__':
    main(T)
