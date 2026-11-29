"""Piezas SVG compartidas por los temas de estadística de 6º (barras, líneas, sectores, pictogramas, palotes).
No es un tema: no genera fichas por sí mismo."""
import math
import sys
import random

# colores vivos de categorías (relleno, borde) y nombre
VIVO = [('#f7a39b', '#c0392b', 'rojo'), ('#a9cdf5', '#2f6fb5', 'azul'), ('#b4e2ad', '#3d8a37', 'verde'),
        ('#fde68a', '#b7791f', 'amarillo'), ('#d8b4fe', '#7e22ce', 'morado'), ('#fdba74', '#c2410c', 'naranja')]
LINEA = '#c7d6cc'
EJE = '#333'
FS = 14
_uid = [0]


def uid():
    _uid[0] += 1
    return f'e{_uid[0]}'


def t(x, y, s, anchor='middle', fs=FS, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{fs}" {extra}>{s}</text>'


def _ancho(s, fs=FS):
    return len(str(s)) * fs * 0.56


def leyenda_svg(items, x, y, fs=FS, sep=18):
    """items = [(relleno, borde, texto)] en horizontal a partir de (x, y). Devuelve (svg, ancho)."""
    out = ''
    cx = x
    for fill, st, txt in items:
        out += f'<rect x="{cx:.1f}" y="{y - 11:.1f}" width="14" height="14" rx="3" fill="{fill}" stroke="{st}" stroke-width="1.8"/>'
        out += t(cx + 20, y, txt, 'start', fs)
        cx += 20 + _ancho(txt, fs) + sep
    return out, cx - x - sep


def ejes(cats, ymax, paso, titulo, ey, ex, W=560, H=300, izq=62, abajo=52, arriba=56, marcas_cada=1, ymin=0):
    """Ejes con cuadrícula horizontal cada `paso` y números cada `paso*marcas_cada`. Devuelve (svg, geometría)."""
    x0, x1 = izq, W - 14
    y0, y1 = H - abajo, arriba
    n = len(cats)
    sx = (x1 - x0) / n
    sy = (y0 - y1) / ymax
    o = ''
    k = 0
    v = 0
    while v <= ymax + 1e-9:
        y = y0 - v * sy
        o += f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{LINEA}" stroke-width="1"/>'
        if k % marcas_cada == 0:
            o += t(x0 - 8, y + 5, _fmt(v + ymin), 'end')
        v += paso
        k += 1
    o += f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1 - 6}" stroke="{EJE}" stroke-width="2"/>'
    o += f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{EJE}" stroke-width="2"/>'
    for i, c in enumerate(cats):
        o += t(x0 + sx * (i + .5), y0 + 20, c)
    o += t((x0 + x1) / 2, y0 + 42, ex, extra='font-style="italic"')
    o += t(16, (y0 + y1) / 2, ey, extra=f'font-style="italic" transform="rotate(-90 16 {(y0 + y1) / 2:.1f})"')
    o += t(W / 2, 20, titulo, fs=15, extra='font-weight="800"')
    return o, dict(x0=x0, x1=x1, y0=y0, y1=y1, sx=sx, sy=sy, W=W, H=H)


def _fmt(v):
    v = round(v, 4)
    if v == int(v):
        return str(int(v)).replace('-', '−')
    return str(v).replace('.', ',').replace('-', '−')


def barras(cats, series, ymax, paso, titulo, ey, ex, W=560, H=300, vacio=False, marcas_cada=1):
    """series = [(nombre, idx_color, valores)]. Con una serie, barras de un color; con varias, barras agrupadas.
    Siempre lleva leyenda (bajo el título)."""
    o, g = ejes(cats, ymax, paso, titulo, ey, ex, W, H, marcas_cada=marcas_cada)
    ns = len(series)
    if not vacio:
        bw = g['sx'] * (0.56 if ns == 1 else 0.76) / ns
        for si, (nom, ci, vals) in enumerate(series):
            fill, st, _ = VIVO[ci]
            for i, v in enumerate(vals):
                assert v <= ymax
                x = g['x0'] + g['sx'] * (i + .5) - bw * ns / 2 + bw * si
                h = v * g['sy']
                o += f'<rect x="{x:.1f}" y="{g["y0"] - h:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{fill}" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>'
    items = [(VIVO[ci][0], VIVO[ci][1], nom) for nom, ci, _ in series]
    lg, lw = leyenda_svg(items, 0, 0)
    o += f'<g transform="translate({(W - lw) / 2:.1f},42)">{lg}</g>'
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>'


def lineas(cats, series, ymax, paso, titulo, ey, ex, W=560, H=300, ymin=0, vacio=False, marcas_cada=1):
    """series = [(nombre, idx_color, valores)]. Puntos en el centro de cada categoría."""
    o, g = ejes(cats, ymax - ymin, paso, titulo, ey, ex, W, H, marcas_cada=marcas_cada, ymin=ymin)
    if not vacio:
        for nom, ci, vals in series:
            fill, st, _ = VIVO[ci]
            pts = [(g['x0'] + g['sx'] * (i + .5), g['y0'] - (v - ymin) * g['sy']) for i, v in enumerate(vals)]
            o += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{st}" stroke-width="3" stroke-linejoin="round"/>'
            for x, y in pts:
                o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{fill}" stroke="{st}" stroke-width="2"/>'
    items = [(VIVO[ci][0], VIVO[ci][1], nom) for nom, ci, _ in series]
    lg, lw = leyenda_svg(items, 0, 0)
    o += f'<g transform="translate({(W - lw) / 2:.1f},42)">{lg}</g>'
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>'


def _pt(cx, cy, r, ang):
    a = math.radians(ang - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def sectores(items, r=96, rotulo=None, titulo=None, W=None):
    """items = [(nombre, grados, idx_color, rótulo_dentro_o_None)]. 0° arriba, sentido horario. Leyenda a la derecha."""
    assert abs(sum(g for _, g, _, _ in items) - 360) < 1e-9, 'los sectores no suman 360'
    lw = max(_ancho(n) for n, *_ in items) + 30
    W = W or int(2 * r + 40 + lw + 10)
    if titulo:
        W = max(W, int(_ancho(titulo, 15) * 1.05) + 10)
    top = 30 if titulo else 8
    H = int(max(2 * r + top + 12, top + 26 * len(items) + 10))
    cx, cy = r + 12, top + r + 4
    o = ''
    a = 0
    for nom, g, ci, rot in items:
        fill, st, _ = VIVO[ci]
        x1, y1 = _pt(cx, cy, r, a)
        x2, y2 = _pt(cx, cy, r, a + g)
        large = 1 if g > 180 else 0
        o += f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 1 {x2:.1f},{y2:.1f} Z" fill="{fill}" stroke="{st}" stroke-width="2.2" stroke-linejoin="round"/>'
        a += g
    a = 0
    for nom, g, ci, rot in items:
        if rot:
            assert g >= 30, f'sector de {g}° demasiado pequeño para rótulo'
            x, y = _pt(cx, cy, r * 0.62, a + g / 2)
            o += t(x, y + 5, rot)
        a += g
    lx = 2 * r + 40
    ly = cy - 26 * len(items) / 2 + 14
    for i, (nom, g, ci, rot) in enumerate(items):
        fill, st, _ = VIVO[ci]
        y = ly + 26 * i
        o += f'<rect x="{lx}" y="{y - 12:.1f}" width="16" height="16" rx="3" fill="{fill}" stroke="{st}" stroke-width="1.8"/>'
        o += t(lx + 23, y + 1, nom, 'start')
    if titulo:
        o += t(W / 2, 18, titulo, fs=15, extra='font-weight="800"')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>'


def circulo_marcas(r=110, cada=10, titulo=None):
    """Círculo vacío con marcas cada `cada` grados (largas cada 30°) y el primer radio dibujado hacia arriba."""
    top = 30 if titulo else 8
    W = 2 * r + 60
    H = 2 * r + top + 48
    cx, cy = W / 2, top + r + 24
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{EJE}" stroke-width="2.2"/>'
    for g in range(0, 360, cada):
        lg = 12 if g % 30 == 0 else 6
        x1, y1 = _pt(cx, cy, r, g)
        x2, y2 = _pt(cx, cy, r - lg, g)
        o += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{EJE}" stroke-width="{1.6 if lg > 6 else 1.1}"/>'
    for g in (0, 90, 180, 270):
        x, y = _pt(cx, cy, r + 15, g)
        o += t(x, y + 5, f'{g}°', fs=13)
    o += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r}" stroke="{EJE}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="3" fill="{EJE}"/>'
    if titulo:
        o += t(W / 2, 18, titulo, fs=15, extra='font-weight="800"')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{o}</svg>'


# ───────── iconos para pictogramas (con medio icono) ─────────
def _icono(tipo, x, y, s, ci):
    fill, st, _ = VIVO[ci]
    if tipo == 'libro':
        return (f'<rect x="{x + 2}" y="{y + 2}" width="{s - 4}" height="{s - 4}" rx="3" fill="{fill}" stroke="{st}" stroke-width="2"/>'
                f'<line x1="{x + 8}" y1="{y + 3}" x2="{x + 8}" y2="{y + s - 3}" stroke="{st}" stroke-width="2"/>')
    if tipo == 'persona':
        return (f'<circle cx="{x + s / 2}" cy="{y + s * .28}" r="{s * .2}" fill="{fill}" stroke="{st}" stroke-width="2"/>'
                f'<path d="M{x + s * .15},{y + s - 2} Q{x + s * .15},{y + s * .52} {x + s / 2},{y + s * .52} Q{x + s * .85},{y + s * .52} {x + s * .85},{y + s - 2} Z" fill="{fill}" stroke="{st}" stroke-width="2" stroke-linejoin="round"/>')
    if tipo == 'manzana':
        return (f'<circle cx="{x + s / 2}" cy="{y + s * .58}" r="{s * .38}" fill="{fill}" stroke="{st}" stroke-width="2"/>'
                f'<line x1="{x + s / 2}" y1="{y + s * .22}" x2="{x + s * .58}" y2="{y + 2}" stroke="{st}" stroke-width="2"/>')
    # balón / círculo
    return f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s * .42}" fill="{fill}" stroke="{st}" stroke-width="2"/>'


def iconos(n2, tipo='libro', ci=0, s=30, gap=6):
    """n2 = número de MEDIOS iconos (7 → 3 iconos y medio)."""
    enteros, medio = divmod(n2, 2)
    W = max(1, enteros + medio) * (s + gap)
    o = ''
    for i in range(enteros):
        o += _icono(tipo, i * (s + gap), 0, s, ci)
    if medio:
        cid = uid()
        x = enteros * (s + gap)
        o += f'<clipPath id="{cid}"><rect x="{x}" y="0" width="{s / 2}" height="{s}"/></clipPath><g clip-path="url(#{cid})">{_icono(tipo, x, 0, s, ci)}</g>'
    return f'<svg width="{W}" height="{s}" viewBox="0 0 {W} {s}" style="vertical-align:middle">{o}</svg>'


def pictograma(filas, tipo, ci, valor_txt, titulo, s=30):
    """filas = [(categoría, medios_iconos)] → tabla HTML con leyenda «icono = valor»."""
    trs = ''.join(f'<tr><td style="text-align:left;font-weight:700">{c}</td><td style="text-align:left;min-width:330px">{iconos(n, tipo, ci, s) if n else ""}</td></tr>'
                  for c, n in filas)
    ley = f'<div class="cen" style="margin-top:4px;font-size:16px"><b>Leyenda:</b> {iconos(2, tipo, ci, s)} = {valor_txt}</div>'
    return f'<div class="cen" style="font-weight:800;font-size:16px;margin-bottom:4px">{titulo}</div><table class="tb">{trs}</table>{ley}'


def palotes(n, alto=26):
    """Recuento con palotes en grupos de cinco (cuatro y uno cruzado)."""
    o = ''
    x = 2
    g, r = divmod(n, 5)
    for _ in range(g):
        for k in range(4):
            o += f'<line x1="{x + k * 7}" y1="3" x2="{x + k * 7}" y2="{alto - 3}" stroke="#25302a" stroke-width="2"/>'
        o += f'<line x1="{x - 3}" y1="{alto - 6}" x2="{x + 24}" y2="5" stroke="#25302a" stroke-width="2"/>'
        x += 38
    for k in range(r):
        o += f'<line x1="{x + k * 7}" y1="3" x2="{x + k * 7}" y2="{alto - 3}" stroke="#25302a" stroke-width="2"/>'
    W = (x + (r - 1) * 7 + 4) if r else (x - 38 + 28)
    W = max(W, 10)
    return f'<svg width="{W}" height="{alto}" viewBox="0 0 {W} {alto}" style="vertical-align:middle">{o}</svg>'


def barajar(recuento, semilla):
    """recuento = {valor: veces} → lista desordenada (determinista) que cuadra con el recuento."""
    l = [k for k, v in recuento.items() for _ in range(v)]
    random.Random(semilla).shuffle(l)
    from collections import Counter
    assert Counter(l) == Counter(recuento)
    return l


def unica_max(d):
    """Comprueba que el máximo de un dict es único y lo devuelve."""
    m = max(d.values())
    ks = [k for k, v in d.items() if v == m]
    assert len(ks) == 1, f'empate en el máximo: {ks}'
    return ks[0]


def unica_min(d):
    m = min(d.values())
    ks = [k for k, v in d.items() if v == m]
    assert len(ks) == 1, f'empate en el mínimo: {ks}'
    return ks[0]


# ───────── control propio de regalos (el del motor lee innerText de un nodo suelto y no separa celdas de tabla) ─────────
from html.parser import HTMLParser


class _Texto(HTMLParser):
    VACIOS = {'br', 'img', 'meta', 'link', 'input', 'hr'}

    def __init__(self):
        super().__init__()
        self.pila = []  # True si el elemento está excluido
        self.cuerpo, self.modelo = [], []
        self.dentro_body = False

    def handle_starttag(self, tag, attrs):
        if tag == 'body':
            self.dentro_body = True
        if tag in self.VACIOS:
            self.cuerpo.append(' ')
            return
        cls = dict(attrs).get('class', '') or ''
        excl = tag in ('svg', 'script', 'style', 'title') or any(c in cls.split() for c in ('mira', 'recuerda'))
        modelo = any(c in cls.split() for c in ('mira', 'recuerda'))
        self.pila.append((excl, modelo))
        self.cuerpo.append(' ')

    def handle_endtag(self, tag):
        if tag in self.VACIOS:
            return
        if self.pila:
            self.pila.pop()
        self.cuerpo.append(' ')

    def handle_data(self, d):
        if not self.dentro_body:
            return
        if any(e for e, _ in self.pila):
            if any(m for _, m in self.pila):
                self.modelo.append(' ' + d + ' ')
            return
        self.cuerpo.append(d)


def control_regalos(tema, solo=None):
    import motor
    avisos = []
    for f in tema.fichas:
        if solo and f.n not in solo:
            continue
        p = _Texto()
        p.feed(f.html_path.read_text())
        txt = ' '.join(''.join(p.cuerpo).split())
        mod = ' '.join(''.join(p.modelo).split())
        for a in motor.regalos(f, txt, mod):
            avisos.append(f'ficha-{f.n}: {a}')
    return avisos


def principal(tema):
    import motor
    args = sys.argv[1:]
    puerto = int(args[args.index('--puerto') + 1]) if '--puerto' in args else 9901
    solo = [int(x) for x in args[args.index('--solo') + 1].split(',')] if '--solo' in args else None
    if '--registro' in args:
        print(tema.registro())
        return
    ok = tema.generar(puerto, solo)
    av = control_regalos(tema, solo)
    for a in av:
        print('    ⚠️ (control propio) ' + a)
    if not av:
        print('control propio de regalos: ✅')
    sys.exit(0 if ok and not av else 1)
