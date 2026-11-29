import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent))
from motor import *
from decimal import Decimal as D

PI = D('3.14')
T = Tema('geometria', 'longitud-y-area-del-circulo', 'Longitud y área del círculo', 'Longitud y área del círculo', 'GEOMETRIA', 'Geometría')


def L(r):  # longitud con radio
    return 2 * PI * D(str(r))


def A(r):
    return PI * D(str(r)) * D(str(r))


def circ(r_txt, d=False, tam=120, color=2, rot=''):
    """Círculo con radio (o diámetro) dibujado y rotulado."""
    fill, st = COL[color]
    c = tam / 2 + 4
    R = tam / 2
    W = tam + 8
    if d:
        linea = f'<line x1="{c-R}" y1="{c}" x2="{c+R}" y2="{c}" stroke="#25302a" stroke-width="2"/>'
        txt = f'<text x="{c}" y="{c-7}" text-anchor="middle" font-size="15">{r_txt}</text>'
    else:
        linea = f'<line x1="{c}" y1="{c}" x2="{c+R}" y2="{c}" stroke="#25302a" stroke-width="2"/>'
        txt = f'<text x="{c+R/2}" y="{c-7}" text-anchor="middle" font-size="15">{r_txt}</text>'
    return (f'<svg width="{W}" height="{W}" viewBox="0 0 {W} {W}"><circle cx="{c}" cy="{c}" r="{R}" fill="{fill}" stroke="{st}" stroke-width="2.5"/>'
            f'{linea}<circle cx="{c}" cy="{c}" r="3" fill="#25302a"/>{txt}</svg>')


def figs(items):
    return '<div class="fig">' + ''.join(f'<div>{s}<div>{t}</div></div>' for s, t in items) + '</div>'


# ───────── ficha 1 ─────────
F = T.ficha(1, 'La longitud de la circunferencia', '⭕', NIV[1], 'radio, diámetro y longitud de la circunferencia con L = 2 × π × r, usando π = 3,14')
assert L(6) == D('37.68')
F.recuerda(f'La <b>longitud</b> de la circunferencia es lo que mide su contorno: <b>L = 2 × π × r</b> (o <b>L = π × d</b>), con <b>π = 3,14</b>.',
           f'El diámetro es el doble del radio: <b>d = 2 × r</b>. &nbsp; Ejemplo: r = 6 cm → <span class="rec-ej">L = 2 × 3,14 × 6 = 37,68 cm</span>')
# 1. radio ↔ diámetro
filas = [('4 cm', None), (None, '18 m'), ('7,5 dm', None), (None, '25 cm'), ('12 mm', None)]
assert D('7.5') * 2 == 15 and D(25) / 2 == D('12.5')
cuerpo = tabla(['Radio', 'Diámetro'], [[r or '', dd or ''] for r, dd in filas], cls='')
F.resp('8 cm', '9 m', '15 dm', '12,5 cm', '24 mm')
F.ej('📏', 'Completa la tabla: el diámetro es el doble del radio.',
     f'<div style="display:flex;gap:30px;align-items:center;justify-content:center">{tabla(["Radio", "Diámetro"], [[r or "", dd or ""] for r, dd in filas])}'
     f'{circ("r", tam=110)}{circ("d", d=True, tam=110, color=1)}</div>')
# 2. longitud con el radio
rs = [5, 10, 3, 8, 2.5, 20]
res = [L(r) for r in rs]
assert res == [D('31.40'), D('62.80'), D('18.84'), D('50.24'), D('15.700'), D('125.60')]
F.resp(*[num(x) + ' cm' for x in res])
F.ej('🧮', 'Calcula la longitud de cada circunferencia (π = 3,14):',
     figs([(circ(f'{num(r)} cm', tam=118, color=i % 6), f'L = {cj(w=90)} cm') for i, r in enumerate(rs[:3])]) +
     '<div style="height:10px"></div>' +
     figs([(circ(f'{num(r)} cm', tam=118, color=(i + 3) % 6), f'L = {cj(w=90)} cm') for i, r in enumerate(rs[3:])]))
# 3. con el diámetro
ds = [4, 13, 30, 11]
rd = [PI * d for d in ds]
assert rd == [D('12.56'), D('40.82'), D('94.20'), D('34.54')]
F.resp('12,56', '40,82', '94,2', '34,54')
F.ej('✏️', 'Ahora te dan el <b>diámetro</b>. Calcula la longitud con L = π × d:',
     grid([f'd = {num(d)} m → L = 3,14 × {num(d)} = {cj(w=90)} m' for d in ds], 2))
# 4. problema
assert L(35) == D('219.80')
F.resp('219,8')
F.ej('🚲', 'Resuelve el problema:',
     problema('La rueda de una bicicleta tiene <b>35 cm</b> de radio. ¿Cuántos centímetros avanza la bicicleta en <b>una vuelta</b> de la rueda?'))
# extras
assert L(15) == D('94.20') and L(11) == D('69.08') and PI * 50 == D('157.00')
F.resp('69,08', '157')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'r = 7 cm → L = 2 × 3,14 × 7 = {ok("43,96", 80)} cm')) +
        grid([f'r = 11 dm → L = {cj(w=90)} dm', f'd = 50 cm → L = {cj(w=90)} cm'], 2))
assert L(7) == D('43.96')
assert L(40) == D('251.20')
F.extra('🎡', 'Resuelve el problema:', problema('Una noria tiene <b>40 m</b> de radio. ¿Cuántos metros recorre una cabina en una vuelta completa?'))
F.resp('251,2')

# ───────── ficha 2 ─────────
F = T.ficha(2, 'Del contorno al radio', '🔍', NIV[2], 'conocida la longitud de la circunferencia, hallar el diámetro (d = L : π) y el radio')
assert D('21.98') / PI == 7
F.recuerda('Si conoces la <b>longitud</b>, divide entre π para hallar el <b>diámetro</b>: <b>d = L : 3,14</b>. El radio es la mitad del diámetro.',
           'Ejemplo: L = 21,98 cm → d = 21,98 : 3,14 = 7 cm → <span class="rec-ej">r = 3,5 cm</span>')
casos = [('31,4', 10), ('62,8', 20), ('18,84', 6), ('47,1', 15), ('94,2', 30), ('12,56', 4)]
for l, d in casos:
    assert D(l.replace(',', '.')) / PI == d
F.resp('10', '20', '15', '30')
F.ej('🔍', 'Halla el diámetro y el radio de cada circunferencia:',
     tabla(['Longitud', 'Diámetro (L : 3,14)', 'Radio'], [[f'{l} cm', '', ''] for l, d in casos]))
# 2 completa la tabla mixta
filas = [('6 m', '', ''), ('', '16 m', ''), ('', '', '43,96 m'), ('0,5 m', '', '')]
assert L(6) == D('37.68') and PI * 16 == D('50.24') and D('43.96') / PI == 14 and L(D('0.5')) == D('3.14')
F.resp('50,24', '1 m')
F.ej('📋', 'Completa la tabla. Fíjate en el dato que te dan en cada fila:',
     tabla(['Radio', 'Diámetro', 'Longitud'], [list(f) for f in filas]))
# 3 problemas
assert D('125.6') / PI == 40 and D('20') / 2 == 10
assert D('282.6') / PI == 90
F.ej('🌳', 'Resuelve los problemas:',
     problema('Rodeamos el tronco de un árbol con una cuerda y mide <b>125,6 cm</b>. ¿Cuál es el diámetro del tronco?', 'a') +
     problema('Una pista circular de patinaje mide <b>282,6 m</b> de contorno. ¿Cuál es su <b>radio</b>?', 'b'))
F.resp('40 cm', '45 m')
# extra
assert D('34.54') / PI == 11 and D('78.5') / PI == 25
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'L = 15,7 m → d = 15,7 : 3,14 = {ok("5", 50)} m → r = {ok("2,5", 50)} m')) +
        grid([f'L = 34,54 m → d = {cj()} m → r = {cj()} m', f'L = 78,5 m → d = {cj()} m → r = {cj()} m'], 1))
assert D('15.7') / PI == 5

# ───────── ficha 3 ─────────
F = T.ficha(3, 'El área del círculo', '🍕', NIV[2], 'calcular el área del círculo con A = π × r × r, usando π = 3,14')
assert A(4) == D('50.24')
F.recuerda('El <b>área</b> del círculo es lo que mide su superficie: <b>A = π × r × r</b> (π × r²). El resultado va en unidades <b>cuadradas</b> (cm², m²…).',
           'Ejemplo: r = 4 cm → <span class="rec-ej">A = 3,14 × 4 × 4 = 3,14 × 16 = 50,24 cm²</span>')
rs = [3, 5, 10, 6, 2, 7]
ar = [A(r) for r in rs]
assert ar == [D('28.26'), D('78.50'), D('314.00'), D('113.04'), D('12.56'), D('153.86')]
F.resp('28,26', '78,5', '314', '113,04', '153,86')
F.ej('🧮', 'Calcula el área de cada círculo:',
     figs([(circ(f'{r} cm', tam=118, color=i % 6), f'A = {cj(w=90)} cm²') for i, r in enumerate(rs[:3])]) + '<div style="height:10px"></div>' +
     figs([(circ(f'{r} cm', tam=118, color=(i + 3) % 6), f'A = {cj(w=90)} cm²') for i, r in enumerate(rs[3:])]))
# 2 tabla r, r², A
rs2 = [9, 8, 20, 1.5]
F.resp('81', '254,34', '64', '200,96', '400', '1.256', '2,25', '7,065')
for r in rs2:
    _ = A(r)
assert A(9) == D('254.34') and A(8) == D('200.96') and A(20) == D('1256.00') and A(D('1.5')) == D('7.0650')
F.ej('📋', 'Completa la tabla:', tabla(['Radio', 'r × r', 'Área (π × r × r)'], [[f'{num(r)} m', '', ''] for r in rs2]))
# 3 ¿bien o mal?
F.ej('🤔', 'Ana dice que un círculo de radio 13 cm tiene un área de 3,14 × 26 = 81,64 cm². ¿Qué ha hecho mal? Calcula el área correcta.',
     lineas(1) + f'<div class="fl" style="margin-top:8px">Área correcta: {cj(w=100)} cm²</div>')
# extras
assert A(12) == D('452.16') and A(D('0.5')) == D('0.7850')
F.resp('452,16', '0,785')
assert A(13) == D('530.66') and PI * 26 == D('81.64')
F.resp('530,66')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'r = 11 cm → A = 3,14 × 11 × 11 = 3,14 × 121 = {ok("379,94", 80)} cm²')) +
        grid([f'r = 12 m → A = {cj(w=100)} m²', f'r = 0,5 m → A = {cj(w=100)} m²'], 2))
assert A(11) == D('379.94')
F.extra('🍕', 'Resuelve el problema:',
        problema('Una pizza tiene <b>30 cm</b> de diámetro. ¿Cuál es el área de la pizza?'))
assert A(15) == D('706.50')
F.resp('706,5')

# ───────── ficha 4 ─────────
F = T.ficha(4, 'Longitud y área: ¿qué me piden?', '🤔', NIV[2], 'distinguir cuándo se calcula la longitud y cuándo el área del círculo, y hallar ambas')
F.recuerda('<b>Longitud</b> (contorno: valla, cinta, borde) → <b>L = 2 × π × r</b>, en cm, m… &nbsp;·&nbsp; <b>Área</b> (superficie: pintar, cubrir, césped) → <b>A = π × r × r</b>, en cm², m²…',
           'Ojo: si te dan el <b>diámetro</b>, calcula antes el radio. &nbsp;Ejemplo: d = 2 m → r = 1 m → <span class="rec-ej">L = 6,28 m · A = 3,14 m²</span>')
sit = [('Poner una cinta alrededor de una tarta', 'L'), ('Pintar una diana redonda', 'A'), ('Sembrar césped en un jardín circular', 'A'),
       ('Vallar un estanque redondo', 'L'), ('Coser un borde a un mantel redondo', 'L'), ('Cubrir con papel la tapa de una lata', 'A')]
assert {s for _, s in sit} == {'L', 'A'}
F.ej('🎯', '¿Qué hay que calcular, la longitud (<b>L</b>) o el área (<b>A</b>)? Rodea:',
     '<div class="vf">' + ''.join(f'<div class="vf-it"><span>{t}</span><span class="pills"><span class="pv">L</span><span class="pv">A</span></span></div>' for t, _ in sit) + '</div>')
# 2 tabla L y A
filas = [(5, None), (None, 8), (10, None), (None, 14)]
vals = []
for r, d in filas:
    rr = r if r else d // 2
    vals.append((L(rr), A(rr)))
assert vals == [(D('31.40'), D('78.50')), (D('25.12'), D('50.24')), (D('62.80'), D('314.00')), (D('43.96'), D('153.86'))]
F.resp('25,12', '62,8', '43,96', '153,86')
F.ej('📋', 'Completa la tabla (las medidas en metros):',
     tabla(['Radio', 'Diámetro', 'Longitud', 'Área'], [[f'{r} m' if r else '', f'{d} m' if d else '', '', ''] for r, d in filas]))
# 3 problemas
assert L(6) == D('37.68') and A(6) == D('113.04')
assert A(D('1.5')) * 1 == D('7.0650')
F.ej('🌼', 'Resuelve los problemas:',
     problema('Un jardín redondo tiene <b>6 m</b> de radio. a) 1.º ¿Cuántos metros de valla hacen falta para rodearlo? 2.º ¿Cuántos m² de césped hay que sembrar?', 'a') +
     problema('Una alfombra redonda tiene <b>3 m</b> de diámetro. ¿Cuánto mide la superficie de la alfombra?', 'b'))
F.resp('37,68', '113,04', '7,065')
# extra
assert L(9) == D('56.52') and A(9) == D('254.34')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'd = 6 cm → r = {ok("3", 40)} cm → L = {ok("18,84", 70)} cm · A = {ok("28,26", 70)} cm²')) +
        fila(f'd = 18 cm → r = {cj(w=50)} cm → L = {cj(w=80)} cm · A = {cj(w=80)} cm²'))
assert L(3) == D('18.84') and A(3) == D('28.26')
F.resp('56,52')

# ───────── ficha 5 ─────────
F = T.ficha(5, 'Medio círculo, cuarto de círculo y corona', '🌗', NIV[3], 'área y perímetro del semicírculo y del cuarto de círculo, y área de la corona circular')


def semi(r_txt, color=3, tam=150):
    fill, st = COL[color]
    R = tam / 2
    W = tam + 10
    c = W / 2
    return (f'<svg width="{W}" height="{R+30}" viewBox="0 0 {W} {R+30}"><path d="M{c-R},{R+8} A{R},{R} 0 0 1 {c+R},{R+8} Z" fill="{fill}" stroke="{st}" stroke-width="2.5"/>'
            f'<line x1="{c}" y1="{R+8}" x2="{c+R}" y2="{R+8}" stroke="#25302a" stroke-width="2"/><circle cx="{c}" cy="{R+8}" r="3" fill="#25302a"/>'
            f'<text x="{c+R/2}" y="{R+26}" text-anchor="middle" font-size="15">{r_txt}</text></svg>')


def cuarto(r_txt, color=4, tam=110):
    fill, st = COL[color]
    W = tam + 20
    return (f'<svg width="{W}" height="{W}" viewBox="0 0 {W} {W}"><path d="M10,{tam+10} L10,10 A{tam},{tam} 0 0 1 {tam+10},{tam+10} Z" fill="{fill}" stroke="{st}" stroke-width="2.5"/>'
            f'<text x="{10+tam/2}" y="{tam+5}" text-anchor="middle" font-size="15">{r_txt}</text></svg>')


def corona(r1, r2, color=0, tam=140):
    """Corona: radios dibujados con R y r; las medidas van debajo, fuera del anillo."""
    fill, st = COL[color]
    W = tam + 10
    c = W / 2
    R = tam / 2
    r = R * r2 / r1
    return (f'<svg width="{W}" height="{W}" viewBox="0 0 {W} {W}"><circle cx="{c}" cy="{c}" r="{R}" fill="{fill}" stroke="{st}" stroke-width="2.5"/>'
            f'<circle cx="{c}" cy="{c}" r="{r}" fill="#fff" stroke="{st}" stroke-width="2.5"/>'
            f'<line x1="{c}" y1="{c}" x2="{c}" y2="{c-R}" stroke="#333" stroke-width="2"/><line x1="{c}" y1="{c}" x2="{c+r}" y2="{c}" stroke="#333" stroke-width="2"/>'
            f'<circle cx="{c}" cy="{c}" r="3" fill="#333"/><text x="{c-6}" y="{c-(R+r)/2+5}" text-anchor="end" font-size="15">R</text>'
            f'<text x="{c+r/2}" y="{c+18}" text-anchor="middle" font-size="15">r</text></svg>'
            f'<div style="font-weight:700">R = {r1} cm · r = {r2} cm</div>')


F.recuerda('<b>Semicírculo</b>: área = A del círculo : 2. &nbsp;<b>Cuarto de círculo</b>: área = A del círculo : 4.',
           '<b>Corona circular</b> (el anillo entre dos círculos): área = A del círculo grande − A del círculo pequeño.',
           'Ejemplo: semicírculo de r = 2 cm → <span class="rec-ej">A = 3,14 × 2 × 2 : 2 = 6,28 cm²</span>')
assert A(10) / 2 == D('157') and A(4) / 4 == D('12.56') and A(6) - A(4) == D('62.80')
F.resp('157', '12,56', '62,8')
F.ej('📐', 'Calcula el área de cada figura coloreada:',
     figs([(semi('10 cm', tam=140), f'A = {cj(w=90)} cm²'), (cuarto('4 cm', tam=100), f'A = {cj(w=90)} cm²'), (corona(6, 4, tam=130), f'A = {cj(w=90)} cm²')]))
# 2 perímetro semicírculo
assert L(10) / 2 + 20 == D('51.40')
assert L(4) / 2 + 8 == D('20.56')
F.resp('51,4', '20,56')
F.ej('✏️', 'El <b>perímetro de un semicírculo</b> es la mitad de la circunferencia <b>más</b> el diámetro. Calcula:',
     mira(fila(f'r = 3 cm → 2 × 3,14 × 3 : 2 = 9,42 → 9,42 + 6 = {ok("15,42", 70)} cm')) +
     grid([f'r = 10 cm → P = {cj(w=90)} cm', f'r = 4 cm → P = {cj(w=90)} cm'], 2))
assert L(3) / 2 + 6 == D('15.42')
# 3 problemas
assert A(5) - A(3) == D('50.24')
assert A(20) / 4 == D('314')
F.ej('🎯', 'Resuelve el problema:',
     problema('Una diana tiene un círculo exterior de <b>5 dm</b> de radio y uno interior de <b>3 dm</b> de radio. ¿Cuál es el área del anillo exterior (la corona)?'))
F.ej('💦', 'Resuelve el problema:',
     problema('Un aspersor riega un cuarto de círculo de <b>20 m</b> de radio. ¿Cuántos m² riega?'))
F.resp('50,24', '314')
# extras
assert A(8) / 2 == D('100.48') and A(10) - A(5) == D('235.50')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Semicírculo de r = 6 m → 3,14 × 36 : 2 = {ok("56,52", 70)} m²')) +
        grid([f'Semicírculo de r = 8 m → {cj(w=100)} m²', f'Corona de radios 10 m y 5 m → {cj(w=100)} m²'], 1))
assert A(6) / 2 == D('56.52')
F.resp('100,48', '235,5')

# ───────── ficha 6 ─────────
F = T.ficha(6, 'Repaso', '🏆', NIV[3], 'repaso de longitud de la circunferencia, área del círculo, semicírculo y corona')
F.ej('🎯', 'Verdadero o falso:',
     vf([('El diámetro es el doble del radio.', True),
         ('Si el radio se duplica, la longitud de la circunferencia también se duplica.', True),
         ('El área de un círculo se mide en cm, m, km…', False),
         ('Para calcular la longitud a partir del diámetro se hace π × d.', True),
         ('Si el radio se duplica, el área también se duplica.', False)]))
filas = [(7, None, None), (None, 24, None), (None, None, '6,28')]
assert L(7) == D('43.96') and A(7) == D('153.86') and L(12) == D('75.36') and A(12) == D('452.16') and D('6.28') / PI == 2 and A(1) == D('3.14')
F.resp('43,96', '153,86', '75,36', '452,16')
F.ej('📋', 'Completa la tabla (medidas en cm):',
     tabla(['Radio', 'Diámetro', 'Longitud', 'Área'], [[r or '', d or '', l or '', ''] for r, d, l in filas]))
assert A(4) / 2 == D('25.12') and A(8) - A(5) == D('122.46')
F.resp('25,12', '122,46')
F.ej('📐', 'Calcula el área de cada figura coloreada:',
     figs([(semi('4 cm', tam=130, color=1), f'A = {cj(w=90)} cm²'), (corona(8, 5, tam=130, color=2), f'A = {cj(w=90)} cm²')]))
assert L(D('0.4')) * 100 == D('251.200')
assert A(D('2.5')) == D('19.6250')
F.ej('🎡', 'Resuelve los problemas:',
     problema('La rueda de un carro tiene <b>40 cm</b> de radio. ¿Cuántos metros recorre el carro si la rueda da <b>100 vueltas</b>?', 'a') +
     problema('Queremos cubrir con una lona una piscina redonda de <b>5 m</b> de diámetro. ¿Cuántos m² de lona hacen falta como mínimo?', 'b'))
F.resp('251,2', '19,625')
assert L(25) == D('157.00')
F.extra('🧩', 'Completa como en el modelo:',
        mira(fila(f'Radio 9 cm → L = {ok("56,52", 70)} cm · A = {ok("254,34", 80)} cm²')) +
        fila(f'Radio 25 cm → L = {cj(w=90)} cm · A = {cj(w=100)} cm²'))
assert A(25) == D('1962.50')
F.resp('157', '1.962,5')

if __name__ == '__main__':
    main(T)
