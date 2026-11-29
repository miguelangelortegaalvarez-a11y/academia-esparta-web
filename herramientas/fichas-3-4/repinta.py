#!/usr/bin/env python3
"""(29-nov-2026) «Repintado» de las fichas ANTIGUAS de 3.º a 6.º (Lengua y Mates) al formato nuevo, sin tocar el contenido.
Generalización de repinta3.py (curso y asignatura salen de la ruta).

Se conserva el interior de cada ejercicio (textos, preguntas, orden, sus piezas propias) y se cambia
todo lo de alrededor: marco de 1º-2º (logo, Nombre/Fecha, rótulo, pie «Página X de Y», botón PDF),
letra Nunito, «Recuerda»/cajas en verde claro con barra verde, bordes finos gris verdoso (nada de negro),
número del enunciado en círculo verde. El contenido se trocea en bloques (.ej-blq) para que
herramientas/revision-27nov/reparte.py lo reparta en páginas sin partir ejercicios.

La ficha ANTIGUA se guarda la primera vez en herramientas/fichas-3-4/antiguas/<ruta> (se vuelve a
generar siempre desde ahí: idempotente). Esa carpeta NO se sube (serían páginas duplicadas en la web):
si falta, se recupera del historial: git show 70a804f:<ruta> > antiguas/<ruta>.
Uso:  python3 herramientas/fichas-3-4/repinta.py recursos/primaria/<curso>/<asig>/.../<ficha>.html …
Después: reparte.py (SIN --unir: aquí el enunciado no es .ej), mates2.py --medir (letra ≥15 px) y PDF.
"""
import html as _html, os, re, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'herramientas', 'fichas-formato-nuevo'))
from chasis import trozos_primer_nivel

def _solo_marco(css):
    """Del estilo del piloto solo el marco: sus reglas de piezas (.op, .vf, .ops…) chocan con las fichas antiguas."""
    out = []
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    for m in re.finditer(r'(@media[^{]*\{(?:[^{}]*\{[^}]*\})*\s*\}|[^{}@]+\{[^}]*\}|@page[^{]*\{[^}]*\})', css):
        r = m.group(0); sel = r.split('{')[0].strip()
        if r.startswith('@') or re.match(r'^(:root|\*|body|\.pagina|\.banda|\.datos|\.rotulo|\.pie|\.pill|\.topbar|\.pdf-btn|\.back-btn)', sel):
            out.append(r)
    return '\n'.join(out)


PILOTO = _solo_marco(open(os.path.join(AQUI, 'estilo.css'), encoding='utf8').read())
FUENTE = ('<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&amp;display=swap" '
          'rel="stylesheet" />')
MARCO = """
.banda{border-bottom:2.5px solid #000;padding:.18cm 0 5px;align-items:flex-start;color:#000}
.banda-logo{display:block;height:1.3cm;width:auto}
.banda-lema{font:13.3px Helvetica,Arial,sans-serif;font-style:normal;color:#000;margin-top:6px;line-height:1.2}
.banda-d{padding-top:.4cm}
.pill{font:700 13.3px Helvetica,Arial,sans-serif;color:#000;border:1.5px solid #000;border-radius:8px;padding:2px 9px;background:#fff}
.banda-c{font:10.7px Helvetica,Arial,sans-serif;color:#6E6E6E;margin-top:4px}
.datos{font:13.3px Helvetica,Arial,sans-serif;color:#000}
.datos i{border-bottom:.6px solid #6E6E6E}
.rotulo span{font:400 13.3px Helvetica,Arial,sans-serif;color:#000;letter-spacing:0;text-transform:uppercase}
.rotulo b{border-top:1px solid #C9C2B6}
.pagina{padding-bottom:1.6cm!important}
.pie{position:absolute;left:1.6cm;right:1.6cm;bottom:.8cm;display:flex;justify-content:space-between;
     font:10.7px Helvetica,Arial,sans-serif;color:#6E6E6E;border-top:.5px solid #C9C2B6;padding-top:5px}
.topbar{width:21cm;margin:0 auto 12px;display:flex;justify-content:space-between;align-items:center;font-family:sans-serif}
.back-btn,.pdf-btn{text-decoration:none;border-radius:999px;padding:8px 16px;font-weight:700;font-size:14px}
.back-btn{color:#1F3D2B;border:1.5px solid #1F3D2B;background:#fff}.pdf-btn{color:#fff;background:#1F3D2B}
@media print{.topbar{display:none}}
"""
# el interior antiguo, repintado (va DESPUÉS del CSS antiguo)
INTERIOR = """
.mz{font-family:'Nunito',sans-serif;color:#25302a;font-size:15px;line-height:1.6}
.mz *:not(.ej-emo):not(.e):not(.esquema-arbol):not(.esquema-arbol *){font-family:'Nunito',sans-serif!important}
.mz .esquema-arbol,.mz .esquema-arbol *{font-family:'Courier New',monospace!important}
.mz b,.mz strong{font-weight:800}
/* títulos de ejercicio */
.mz .seccion-titulo,.mz .pregunta-enunciado,.mz .ej-titulo,.mz .instruccion,.mz .ej-enunciado,.mz .problema-enunciado{font-size:17px!important;font-weight:700!important;
  color:#1F3D2B;display:flex;align-items:flex-start;gap:9px;margin:6px 0 12px!important;line-height:1.45}
.mz :is(.seccion-titulo,.pregunta-enunciado,.ej-titulo,.instruccion,.ej-enunciado,.problema-cab,.problema-enunciado) > :is(.ej-n,.num,.problema-num){display:inline-flex!important;align-items:center;justify-content:center;flex:none;width:26px!important;height:26px!important;
  border-radius:50%!important;background:#2e7d4f!important;color:#fff!important;font-size:14px!important;font-weight:800!important;border:0!important}
/* cajas tipo Recuerda */
.mz [class*="recuerda"][class*="box"],.mz .def-box,.mz .recuerda,.mz .ficha-estudio-box,.mz .teoria-box{
  background:#eef5f0!important;border:0!important;border-left:6px solid #2e7d4f!important;border-radius:0 12px 12px 0!important;padding:10px 16px!important}
.mz [class*="recuerda-titulo"],.mz .def-cabecera{color:#2e7d4f!important;font-weight:800!important;text-transform:uppercase;letter-spacing:.6px;font-size:13px!important}
/* bordes: finos y gris verdoso en las CAJAS; las rayas con significado (cuentas, fracciones, cuadrículas) siguen oscuras */
.mz :is([class*="box"],[class*="item"],[class*="caja"],[class*="bloque"],[class*="chip"],.opcion,.problema,table,th){border-color:#b9cdbf!important}
.mz td{border-color:#9fb5a7!important}
.mz :is(.barra,.bar,.raya,.linea-op) {border-color:#222!important}
.mz .res{border-top-color:#222!important}
.mz :is(.cuad .c,.barra-frac .celda,.celda,.cel,.cuad100 .cc){border-color:#666!important}
.mz .cuad100 .cc.on{background:#a9cdf5!important}
.mz [class*="box"]:not([class*="recuerda"]),.mz [class*="bloque"],.mz [class*="item"]:not([class*="linea"]),.mz [class*="caja"],.mz .opcion,.mz [class*="chip"]{border-radius:10px}
.mz [class*="linea"],.mz .ln{border-color:#6f8a78!important;border-bottom-width:1.5px!important}
.mz .opcion,.mz [class*="chip"],.mz [class*="op-"]{background:#fff}
/* textos de lectura */
.mz [class*="texto"],.mz [class*="lectura"],.mz [class*="frag"]{line-height:1.75}
.ej-blq{margin-bottom:20px}
.pagina .mz svg:has(.geo){zoom:1!important}
.mz .analisis-mini{grid-template-columns:repeat(2,max-content 1fr)!important;column-gap:8px!important;row-gap:8px!important}
.mz .hueco-w{display:inline-block;min-width:70px;border-bottom:1.5px solid #6f8a78;height:1em;vertical-align:baseline}
.mz .page-break{display:none!important}
.mz .page-2-ref{display:none!important}
.mz .mini-tipo-resp{height:auto!important;min-height:30px;padding:2px 8px}
.mz .valor{top:-22px!important}.mz .grafico-eje-y{top:-30px!important}
.mz :is(.oracion-item,.col-prompt,.campo):has(> :is(.inline-resp,.hueco-w):last-child){display:flex;align-items:baseline;gap:6px}
.mz :is(.oracion-item,.col-prompt,.campo) > :is(.inline-resp,.hueco-w):last-child{flex:1}
.mz .arg-grid{grid-template-columns:max-content 1fr!important}
.mz .rima-cell{min-height:56px!important}
.mz :is(.ej-block,.pregunta-bloque) th{background:#eef5f0!important;color:#1F3D2B!important}
.mz .def-titulo{color:#2e7d4f!important;font-weight:800!important;text-transform:uppercase;letter-spacing:.6px}
.mz .campo em strong{min-width:0!important}
.mz table:not(.op-t):not(:has(tr.linea)) :is(td.vacio,td:empty){height:40px!important}
.mz tr.linea td{border-top-color:#222!important}
.mz [class*="caja"]:empty:not(.supcaja){border-color:#6f8a78!important}
.mz .supcaja{border-color:#222!important}
.mz .tdiv td:first-child{border-right-color:#222!important}
.mz .r3 td.h{border-bottom-color:#222!important}
.mz .supcaja{border-radius:3px!important}
.pagina .mz :is(.problema-enunciado,.ej-enunciado,.nb) b{font-size:inherit!important}
.mz .ej-enunciado:not(:has(> .num)){display:block!important}
.lema-pie{text-align:center;font:700 16px Nunito,sans-serif;color:#2e7d4f;margin-top:10px}
.mz tbody tr:only-child td.vacio{height:110px!important}
.mz .pregunta-enunciado:not(:has(> .num)){display:block!important}
.mz .pregunta-enunciado{margin-top:16px!important}
.mz .linea-resp:not(:empty){height:auto!important;border-bottom:0!important;display:flex;flex-wrap:wrap;gap:6px 14px;align-items:flex-end}
.pagina .mz .fila > .nota{font-size:11px!important;white-space:nowrap}
.mz .reloj-item,.mz .frase-fila{min-width:0;flex-wrap:wrap}
.mz .ej-emo{font-family:'Apple Color Emoji','Segoe UI Emoji','Noto Color Emoji',sans-serif!important;font-size:19px;line-height:1;flex:none}
.mz .frag-respuesta{margin-top:10px!important}
.mz .ej-titulo{text-transform:none!important;letter-spacing:0!important}
.mz .txt-flex{flex:1 1 auto;min-width:0}
.mz .frase-item{display:block!important}
.mz .problema-enunciado{display:block!important}
.mz .problema-enunciado > .problema-num{display:inline-flex!important;margin-right:6px;vertical-align:middle}
.mz [class*="blank"],.mz td{border-color:#8fa597!important}
.mz [class*="blank"]{border-bottom-width:1.5px!important}
.mz .blank{min-width:60px}
.mz .opciones{margin-bottom:14px!important}

.fin{display:flex;justify-content:center;align-items:center;gap:14px;font:700 24px Nunito,sans-serif;color:#1F3D2B;margin-top:14px}
.fin .e{font-family:'Apple Color Emoji','Segoe UI Emoji',sans-serif;font-size:30px}
"""
QUITAR_CSS = re.compile(r'(^|})\s*(html|body|\*|\.topbar|\.back-btn|\.print-btn|\.header|\.academia-nombre|\.ficha-ref|'
                        r'\.datos-alumno|\.dato|\.linea\b|\.separador|\.footer|@page|@media print)[^{]*\{[^}]*\}')
INICIA = re.compile(r'^<\w+[^>]*class="[^"]*\b(seccion-titulo|pregunta-enunciado|ej-titulo|instruccion|pregunta-bloque|pregunta|preguntas-label|titulo-principal|ej-block|ej-enunciado|problema\d?|ej|ejemplo|mini-texto)(?![-\w])')


EMOS = {  # emojis por tema (rotan por ejercicio)
    'tipos-textuales': '📚✍️🔎📝', 'idea-principal': '💡🔎📝🎯', 'inferencias': '🕵️🔎💭🧩',
    'vocabulario-en-contexto': '📖🔍💬✏️', 'velocidad-lectora': '⏱️📖🚀✏️', 'lectura-entonada': '🎭🗣️📖🎵',
    'sustantivo': '🏷️🐶🏠✏️', 'adjetivo': '🎨🌈✏️⭐', 'verbo': '🏃✏️⚡🎯', 'determinantes': '👉🔎✏️🧩',
    'familia-de-palabras': '🌳🌱🧩✏️', 'polisemia': '🔀💡✏️🧩', 'ortografia': '✏️📝🔤⭐'}


MATES = [False]


def emojis(html, tema):
    """Un emoji detrás del número de cada enunciado (como en 1º-2º)."""
    html = re.sub(r'<div class="preguntas-label">\s*(\d+)\.\s*', r'<div class="pregunta-enunciado"><span class="num">\1.</span> ', html)
    lista = [c for c in re.findall(r'\X', ''.join(lista))] if False else _graf(EMOS.get(tema) or ('🔢✏️🧮🎯⭐📐' if MATES[0] else '✏️📖🎯⭐🧩💡'))
    n = [0]
    def pon(m):
        e = lista[n[0] % len(lista)]; n[0] += 1
        return m.group(0) + f'<span class="ej-emo">{e}</span>'
    # solo en los ENUNCIADOS (no en los números de las frases de una lista)
    def en_enunciado(m):
        d = re.sub(r'<span class="(?:ej-n|num)">[^<]*</span>(?!\s*<span class="ej-emo">)', pon, m.group(0), count=1)
        # el resto del enunciado en UN solo hijo flex (si no, cada <strong> o etiqueta se va a su columna)
        k = d.find('</span>', d.find('class="ej-emo"')) + 7 if 'class="ej-emo"' in d else d.find('</span>', d.find('class="num"' if 'class="num"' in d else 'class="ej-n"')) + 7
        if k > 6 and 'txt-flex' not in d:
            d = d[:k] + '<span class="txt-flex">' + d[k:d.rindex('</div>')] + '</span></div>'
        return d
    html = re.sub(r'<div class="(?:seccion-titulo|pregunta-enunciado|instruccion|ej-enunciado)[^"]*">(?:(?!<div).)*?</div>', en_enunciado, html, flags=re.S)
    # «EJ 1 · Rodea…» → número en círculo + emoji
    def ejt(m):
        e = lista[n[0] % len(lista)]; n[0] += 1
        return f'<div class="ej-titulo"><span class="ej-n">{m.group(1)}</span><span class="ej-emo">{e}</span><span>{m.group(2)}</span>'
    html = re.sub(r'<div class="ej-titulo">\s*EJ\s*(\d+)\s*·\s*([^<]*)', ejt, html)
    return html


def _graf(t):
    """Trocea una cadena de emojis (algunos llevan selector de variante o ZWJ)."""
    out, cur = [], ''
    for ch in t:
        if cur and ord(ch) not in (0xFE0F, 0x200D) and not (cur.endswith('\u200d')):
            out.append(cur); cur = ''
        cur += ch
    if cur: out.append(cur)
    return out


def guardar_antigua(rel):
    dest = os.path.join(AQUI, 'antiguas', rel)
    if not os.path.exists(dest):
        os.makedirs(os.path.dirname(dest), exist_ok=True); shutil.copy(os.path.join(RAIZ, rel), dest)
    return open(dest, encoding='utf8').read()


def bloques(cuerpo):
    """Un bloque = un ejercicio (enunciado + lo suyo) o una caja de teoría. La lectura va con su título."""
    out = []; pegar = False
    for t in trozos_primer_nivel(cuerpo):
        if 'class="page-break"' in t[:60]: continue
        if re.match(r'^<\w+[^>]*class="[^"]*page-2-header', t): out.append(t); pegar = True; continue
        if pegar:
            out[-1] += '\n' + t
            pegar = not re.search(r'class="[^"]*(ej-enunciado|pregunta-enunciado|seccion-titulo|ej-titulo|esquema\b|preguntas-label|lectura-box)', t)
            continue
        caja = re.search(r'^<\w+[^>]*class="[^"]*(recuerda|def-box)', t)
        nuevo = (not out or INICIA.search(t[:200]) or caja
                 or re.search(r'^<\w+[^>]*class="[^"]*(recuerda|def-box)', out[-1]))
        sola = out and re.match(r'^<\w+[^>]*class="[^"]*(tipo-badge|lectura-label|titulo-principal)', out[-1]) and out[-1].count('<div') <= 1
        if nuevo and not sola: out.append(t)
        else: out[-1] += '\n' + t
    return out


FUERA_SEL = re.compile(r'^\s*(html|body|\*|\.topbar|\.back-btn|\.print-btn|\.header|\.academia-nombre|\.ficha-ref|'
                       r'\.datos-alumno|\.dato(?![-\w])|\.dato \.linea|\.separador|\.footer|\.wrapper)')


def css_util(css):
    """Reglas del CSS antiguo que sirven: fuera las del marco viejo y los @media print."""
    out, i = [], 0
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    while i < len(css):
        j = css.find('{', i)
        if j < 0: break
        sel = css[i:j].strip()
        if sel.startswith('@'):
            prof, k = 1, j + 1
            while prof and k < len(css):
                prof += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            if not sel.startswith('@media print') and not sel.startswith('@page'): out.append(css[i:k])
            i = k; continue
        k = css.find('}', j); cuerpo = css[j:k + 1]
        sels = [x for x in sel.split(',') if not FUERA_SEL.match(x)]
        if sels: out.append(','.join(sels) + cuerpo)
        i = k + 1
    return '\n'.join(out)


def piezas_cuerpo(b):
    """Elementos de primer nivel del cuerpo, sin el marco antiguo (se abre .wrapper)."""
    out = []
    for t in trozos_primer_nivel(b):
        cls = (re.match(r'<\w+[^>]*class="([^"]*)"', t) or [None, ''])[1]
        if re.search(r'(?<![\w-])(topbar|header|separador|footer)(?![\w-])', cls) or t.startswith('<hr') or t.startswith('<script'): continue
        if cls.split()[:1] and cls.split()[0] in ('wrapper', 'contenedor', 'ficha', 'preguntas-lista', 'preguntas', 'ejercicios', 'problemas'):
            inner = t[t.index('>') + 1:t.rindex('<')]; out += piezas_cuerpo(inner); continue
        # <div> sin clase que envuelve una pregunta o la lista de preguntas: abrirlo
        if re.match(r'^<div>', t):
            inner = t[t.index('>') + 1:t.rindex('<')]
            hijos = trozos_primer_nivel(inner)
            if hijos and re.match(r'^<\w+[^>]*class="[^"]*(pregunta-enunciado|preguntas-label)', hijos[0].strip()):
                out += hijos; continue
        # un ejercicio con una lista de problemas dentro: enunciado + cada problema por separado
        if re.match(r'^<div class="ej-block', t) and re.search(r'<div class="problemas\d?"', t):
            inner = t[t.index('>') + 1:t.rindex('<')]
            for x in trozos_primer_nivel(inner):
                if re.match(r'<div class="problemas\d?"', x):
                    out += trozos_primer_nivel(x[x.index('>') + 1:x.rindex('<')])
                else: out.append(x)
            continue
        out.append(t)
    return out


def repinta(rel):
    s = guardar_antigua(rel)
    prof = rel.count('/'); R = '../' * prof
    cab = s[:s.index('</head>')]
    cab = re.sub(r'<style\b.*?</style>\s*', '', cab, flags=re.S)
    cab = re.sub(r'<link[^>]*fonts\.g[^>]*>\s*', '', cab)
    cab = cab.rstrip() + '\n'
    viejo_css = css_util(''.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S)))
    b = s[s.index('<body'):]; b = b[b.index('>') + 1:b.rindex('</body>')]
    m = re.search(r'class="ficha-ref">(.*?)</span>', b, re.S)
    ref = _html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
    # la ficha antigua puede usar la clase «fin» (choca con el «¡Muy bien!» y con reparte.py)
    b = re.sub(r'class="fin"', 'class="cierre-v"', b)
    viejo_css = re.sub(r'\.fin(?![-\w])', '.cierre-v', viejo_css)
    piezas = piezas_cuerpo(b)
    lemas = [_html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'class="footer-msg"[^>]*>(.*?)</', b, re.S)]
    lemas = [x for x in lemas if x and not re.search(r'Ficha\s*\d+', x)]
    lema = re.sub(r'^[^\wáéíóúÁÉÍÓÚñÑ¡¿«"]+', '', lemas[-1]).strip() if lemas else ''
    if re.fullmatch(r'¡?(Buen trabajo|Bien hecho|Muy bien|Excelente trabajo|Sigue así|Así se hace)!?', lema, re.I): lema = ''
    partes = [p.strip() for p in ref.split('·')]
    asig = 'Matemáticas' if '/matematicas/' in rel else 'Lengua'
    tema = partes[-1] if partes else ''
    tema = re.sub(r'\s+—\s+', ' · ', tema)
    NOMBRES = {'tipos-textuales': 'Tipos textuales', 'idea-principal': 'Idea principal', 'inferencias': 'Inferencias',
               'vocabulario-en-contexto': 'Vocabulario en contexto', 'velocidad-lectora': 'Velocidad lectora',
               'lectura-entonada': 'Lectura entonada', 'sustantivo': 'El sustantivo', 'adjetivo': 'El adjetivo',
               'verbo': 'El verbo', 'determinantes': 'Determinantes', 'familia-de-palabras': 'Familia de palabras',
               'polisemia': 'Polisemia', 'ortografia': 'Ortografía',
               'mcm-y-mcd': 'mcm y mcd', 'fracciones-decimales-y-porcentajes': 'Fracciones, decimales y %'}
    nom = NOMBRES.get(rel.split('/')[-2])
    if not nom:   # el nombre bonito (con tildes) sale del ficha-ref; si no, de la carpeta
        cand = [x for x in partes[1:] if not re.search(r'Primaria|^\d|^Ficha\b|^Repaso', x)]
        nom = (cand[-1] if cand else rel.split('/')[-2].replace('-', ' ').capitalize()).split(' — ')[0]
    nom = re.sub(r'\s*\(\d+\)$', '', nom or '')
    if len(nom) > 32 and ' y ' in nom: nom = nom.split(' y ')[0]
    if nom and nom.lower().replace('el ', '') not in tema.lower():
        tema = nom + (' · Ficha de estudio' if 'estudio' in rel else '')
    tema_pill = nom or tema.split(' · ')[0]
    carpeta = rel.split('/')[-2]; nombre = os.path.splitext(rel.split('/')[-1])[0]
    curso = rel.split('/')[2]
    pdf = f'{carpeta}-{nombre}-{curso}-primaria.pdf'
    blq = ''.join(f'<div class="ej-blq"><div class="mz">{x}</div></div>' for x in bloques('\n'.join(piezas)))
    MATES[0] = '/matematicas/' in rel
    blq = emojis(blq, carpeta)
    blq = re.sub(r'(?<![_\w])_{3,}(?![_\w])', lambda m: f'<span class="hueco-w" style="min-width:{min(320, max(70, len(m.group(0)) * 9))}px"></span>', blq)
    blq = re.sub(r'(<[^>]*class="[^"]*tipo-badge[^"]*"[^>]*>.*?)\s*·\s*Ficha\s*\d+', r'\1', blq, flags=re.S)
    fin = (f'<div class="lema-pie">{lema}</div>' if lema else '') + '<div class="fin"><span class="e">⭐</span><span>¡Muy bien!</span><span class="e">🏆</span></div>'
    pagina = (f'<section class="pagina"><header class="banda"><div><img class="banda-logo" src="{R}img-fichas/logo-esparta.png" '
              f'alt="Academia Esparta"><div class="banda-lema">El esfuerzo de hoy es el éxito de mañana</div></div>'
              f'<div class="banda-d"><span class="pill">{asig} · {tema_pill}</span><span class="banda-c">{curso}.º Primaria · {asig}</span></div></header>'
              f'<div class="datos"><span>Nombre: <i></i></span><span>Fecha: <i></i></span></div>'
              f'<div class="rotulo"><span>{tema}</span><b></b></div>{blq}{fin}'
              f'<footer class="pie"><span>academiaesparta.es</span><span>{asig} · {curso}.º Primaria</span><span>Página 1 de 1</span></footer></section>')
    html = (cab.replace('width=device-width', 'width=820') + FUENTE + '\n'
            + f'<style>{PILOTO}</style>\n<style id="antiguo">{viejo_css}</style>\n<style id="marco-esparta">{MARCO}</style>\n'
            + f'<style id="repinta3">{INTERIOR}</style>\n</head>\n<body>\n'
            + f'<div class="topbar"><a class="back-btn" href="{R}materiales.html">← Volver</a>'
            + f'<a class="pdf-btn" href="{pdf}" target="_blank" rel="noopener" data-umami-event="pdf-ficha">📄 Descargar PDF para imprimir</a></div>\n'
            + pagina + '\n</body>\n</html>\n')
    open(os.path.join(RAIZ, rel), 'w', encoding='utf8').write(html)
    return pdf


if __name__ == '__main__':
    for f in sys.argv[1:]:
        rel = os.path.relpath(os.path.abspath(f), RAIZ); print(rel, '→', repinta(rel))
