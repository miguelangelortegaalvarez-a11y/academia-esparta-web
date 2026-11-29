"""Ejercicios nuevos para la última página · Lengua 4º (acentuación, conjugación, la h, prefijos y sufijos)
y Lengua 5º (acentuación, análisis morfológico, fuentes fiables, campos semánticos, connotación). Lote K5.

Mismo estilo que extras56.py. Los assert comprueban que lo nuevo no repite ítems de la ficha ni del
Recuerda, que las tildes cumplen las reglas (sílabas escritas a mano y comprobadas), que las formas
verbales salen del conjugador y que las citas de las lecturas están literalmente en el texto.
"""
import re
import sys
import html as _html
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import ejercicio, mira, RAIZ  # noqa: E402


# ───────────── ayudantes propios ─────────────
def texto(rel):
    """Texto de la ficha SIN lo añadido por extras56."""
    s = (RAIZ / rel).read_text()
    s = re.sub(r'<style id="extras56">.*?</style>\n', '', s, flags=re.S)
    s = re.sub(r'<div class="ej-blq"><div class="mz"><div class="ej-block">(?:(?!<div class="ej-blq">).)*?x56-.*?</div></div></div>(?=<div class="ej-blq">|<div class="(?:lema-pie|fin|cierre-v)|<footer)', '', s, flags=re.S)
    s = re.sub(r'<(style|script|head)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', _html.unescape(s)).lower()


def nuevo(rel, *cosas):
    t = texto(rel)
    for x in cosas:
        assert not re.search(r'(?<!\w)' + re.escape(x.lower()) + r'(?!\w)', t), ('ya está en la ficha', rel, x)


def cita(rel, *frases):
    t = texto(rel)
    for x in frases:
        assert re.sub(r'\s+', ' ', x.lower()) in t, ('no está en el texto', rel, x)


def unicos(xs):
    assert len(xs) == len(set(xs)), xs


def tabla(cab, ok, filas, anchos=None):
    P = 'padding:4px 12px;height:28px;'
    th = ''.join(f'<th style="padding:4px 12px">{h}</th>' for h in cab)
    w = anchos or [None] * len(cab)

    def tds(f, verde=False):
        out = ''
        for i, v in enumerate(f):
            st = P + (f'width:{w[i]}px;' if w[i] else '') + ('text-align:left;' if i == 0 else '')
            out += f'<td style="{st}">{v}</td>'
        return out
    okr = '<tr class="ok">' + tds(ok) + '</tr>'
    rs = ''.join('<tr>' + tds(f) + '</tr>' for f in filas)
    return f'<table class="x56-tab" style="width:100%;font-size:15px"><tr>{th}</tr>{okr}{rs}</table>'


def renglon(h=30):
    return f'<div class="x56-l" style="display:block;width:100%;height:{h}px;margin:8px 0"></div>'


def hueco(w=160):
    return f'<span class="x56-l" style="min-width:{w}px"></span>'


def ok(t):
    return f'<span class="x56-l ok" style="min-width:0;padding:0 6px">{t}</span>'


def op(t):
    return (f'<span style="display:inline-block;padding:1px 10px;margin:0 3px;'
            f'border:1.5px solid #b9cdbf;border-radius:999px">{t}</span>')


def op_ok(t):
    return (f'<span style="display:inline-block;padding:1px 10px;margin:0 3px;'
            f'border:2px solid #2e7d4f;color:#2e7d4f;font-weight:700;border-radius:999px">{t}</span>')


def fila(t, extra=''):
    return f'<div class="x56-fila" style="font-size:15px;line-height:1.8{extra}">{t}</div>'


def grid(filas):
    return '<div class="x56-grid">' + ''.join(filas) + '</div>'


ABC = 'abcdefghij'


# ───────────── tildes: reglas generales ─────────────
TILDES = 'áéíóú'


def sin_tilde(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def tipo(sils, t):
    """t = índice de la sílaba tónica (0 = primera). Devuelve aguda / llana / esdrújula."""
    desde_final = len(sils) - t
    return {1: 'aguda', 2: 'llana'}.get(desde_final, 'esdrújula')


def comprueba(sils, t):
    """Comprueba que la palabra (sílabas con su tilde) cumple la regla general y devuelve el tipo."""
    pal = ''.join(sils)
    tp = tipo(sils, t)
    acaba = sin_tilde(pal)[-1] in 'aeiouns'
    debe = (tp == 'aguda' and acaba) or (tp == 'llana' and not acaba) or tp == 'esdrújula'
    lleva = any(ch in TILDES for ch in pal)
    assert lleva == debe, (pal, tp)
    if lleva:
        assert any(ch in TILDES for ch in sils[t]), ('tilde fuera de la tónica', pal)
    return tp


def S(txt):
    """'pe-LO-ta' → (['pe','lo','ta'], 1)."""
    p = txt.split('-')
    t = [i for i, x in enumerate(p) if x.upper() == x and x.lower() != x]
    assert len(t) == 1, txt
    return [x.lower() for x in p], t[0]


# ───────────── conjugador regular ─────────────
PERS = ['yo', 'tú', 'él', 'nosotros', 'vosotros', 'ellos']
TERM = {
    'presente': {'ar': 'o as a amos áis an', 'er': 'o es e emos éis en', 'ir': 'o es e imos ís en'},
    'pps': {'ar': 'é aste ó amos asteis aron', 'er': 'í iste ió imos isteis ieron', 'ir': 'í iste ió imos isteis ieron'},
    'imperfecto': {'ar': 'aba abas aba ábamos abais aban', 'er': 'ía ías ía íamos íais ían', 'ir': 'ía ías ía íamos íais ían'},
}


def conj(inf, tiempo, p):
    if tiempo == 'futuro':
        return inf + 'é ás á emos éis án'.split()[p]
    return inf[:-2] + TERM[tiempo][inf[-2:]].split()[p]


def analiza(forma, verbos):
    """Todas las (verbo, tiempo, persona) que dan esa forma."""
    return [(v, t, p) for v in verbos for t in ('presente', 'pps', 'imperfecto', 'futuro')
            for p in range(6) if conj(v, t, p) == forma]


assert conj('hablar', 'futuro', 3) == 'hablaremos' and conj('vivir', 'imperfecto', 0) == 'vivía'
assert conj('comer', 'pps', 1) == 'comiste' and conj('cantar', 'presente', 4) == 'cantáis'


# ═════════════════════════ 4º · ACENTUACIÓN ═════════════════════════
R4A = '4/lengua/acentuacion/'


def ac4_f1(n):
    rel = R4A + 'ficha-1.html'
    mod = S('pe-LO-ta')
    items = ['ven-TA-na', 'pan-ta-LÓN']
    for x in [mod] + [S(i) for i in items]:
        comprueba(*x)
    nuevo(rel, 'pelota', *[''.join(S(i)[0]) for i in items])
    t1 = tabla(['Palabra', 'Sílabas', 'N.º de sílabas', 'Sílaba tónica'],
               ['pelota', 'pe-lo-ta', '3', 'lo'],
               [(''.join(S(i)[0]), '', '', '') for i in items], [None, 190, 130, 130])
    e1 = ejercicio(n, '🧩', 'Divide en sílabas, cuenta cuántas tiene y escribe la <strong>sílaba tónica</strong>. La primera fila es el modelo:', t1)

    lugar = {'aguda': 'última', 'llana': 'penúltima', 'esdrújula': 'antepenúltima'}
    m2 = S('bo-TÓN')
    assert lugar[comprueba(*m2)] == 'última'
    it2 = ['ma-LE-ta', 'PÁ-ja-ro', 'jar-DÍN', 'PLÁ-ta-no']
    sol = [lugar[comprueba(*S(i))] for i in it2]
    assert sorted(set(sol)) == ['antepenúltima', 'penúltima', 'última']
    nuevo(rel, 'botón', *[''.join(S(i)[0]) for i in it2])
    cuerpo = mira(fila(f'botón → bo-<b>tón</b> → la {ok("última")}'))
    cuerpo += grid([fila(f'{ABC[i]}) {"".join(S(x)[0])} → la {hueco(130)}') for i, x in enumerate(it2)])
    e2 = ejercicio(n + 1, '🎯', '¿Dónde está la sílaba tónica? Cuenta desde el final y escribe <strong>última</strong>, <strong>penúltima</strong> o <strong>antepenúltima</strong>:', cuerpo)
    return e1 + e2


def ac4_f3(n):
    rel = R4A + 'ficha-3.html'
    mod = (S('a-ZÚ-car'), 'azucar')
    items = [('CÉS-ped', 'cesped'), ('LU-nes', 'lunes'), ('ÁN-gel', 'angel'),
             ('di-BU-jo', 'dibujo'), ('Ú-til', 'util'), ('vo-LU-men', 'volumen')]
    assert comprueba(*mod[0]) == 'llana'
    for s, sin in items:
        sl = S(s)
        assert comprueba(*sl) == 'llana' and sin_tilde(''.join(sl[0])) == sin
    sol = [any(c in TILDES for c in ''.join(S(s)[0])) for s, _ in items]
    assert sol.count(True) == 3 and sol.count(False) == 3
    nuevo(rel, 'azúcar', 'azucar', *[x for _, x in items], *[''.join(S(s)[0]) for s, _ in items])
    t1 = tabla(['Palabra', 'Termina en…', '¿Lleva tilde?', 'Escríbela bien'],
               ['azucar', 'r', 'sí', 'azúcar'],
               [(sin, '', '', '') for _, sin in items], [None, 130, 130, 170])
    e1 = ejercicio(n, '🔍', 'Todas son <strong>llanas</strong>. Mira en qué letra terminan y decide si llevan tilde. La primera fila es el modelo:', t1)

    frases = [('Mi primo es muy agil y habil.', ['ágil', 'hábil']),
              ('Mi perro tiene un caracter muy docil.', ['carácter', 'dócil'])]
    for f, pals in frases:
        for p in pals:
            assert sin_tilde(p) in f
    for s in ['Á-gil', 'HÁ-bil', 'DÉ-bil', 'ca-RÁC-ter', 'DÓ-cil', 'FÓ-sil']:
        assert comprueba(*S(s)) == 'llana'
    nuevo(rel, 'fósil', 'ágil', 'hábil', 'débil', 'carácter', 'dócil')
    cuerpo = mira(fila(f'El fosil es muy antiguo. → El {ok("fósil")} es muy antiguo.'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {f}') + renglon(26) for i, (f, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '✍️', 'Copia la frase poniendo la tilde a las palabras llanas que la necesitan:', cuerpo)
    return e1   # e2 no cabe sin pasar de página


def ac4_f4(n):
    rel = R4A + 'ficha-4.html'
    items = ['LÁM-pa-ra', 'BRÚ-ju-la', 'ÚL-ti-mo', 'CÁS-ca-ra']
    for x in ['PLÁ-ta-no'] + items:
        assert comprueba(*S(x)) == 'esdrújula'
    pal = [''.join(S(x)[0]) for x in items]
    nuevo(rel, 'plátano', 'platano', *pal, *[sin_tilde(p) for p in pal])
    t1 = tabla(['Sin tilde', 'Sílabas (rodea la tónica)', 'Escríbela bien'],
               ['platano', '<span style="border:2px solid #2e7d4f;border-radius:50%;padding:0 5px">pla</span>-ta-no', 'plátano'],
               [(sin_tilde(p), '', '') for p in pal], [None, 240, 190])
    e1 = ejercicio(n, '✏️', 'Divide en sílabas, busca la tónica y escribe la palabra esdrújula con su tilde. La primera fila es el modelo:', t1)

    grupos = [(['pelota', 'helicoptero', 'zapato'], 'he-li-CÓP-te-ro'),
              (['ventana', 'oceano', 'comida'], 'o-CÉ-a-no'),
              (['plato', 'relampago', 'nube'], 're-LÁM-pa-go'),
              (['mesa', 'camara', 'lunes'], 'CÁ-ma-ra')]
    for g, b in grupos:
        sl = S(b)
        assert comprueba(*sl) == 'esdrújula' and sin_tilde(''.join(sl[0])) in g
        # las otras dos son llanas sin tilde: ya están bien escritas
        assert all(not any(c in TILDES for c in w) for w in g)
    assert comprueba(*S('LÁ-gri-ma')) == 'esdrújula'
    nuevo(rel, 'lágrima', 'helicóptero', 'océano', 'relámpago', 'cámara', 'pelota', 'lunes', 'nube')
    cuerpo = mira(fila(f'tomate · lagrima · cama → {ok("lágrima")}'))
    cuerpo += grid([fila(f'{ABC[i]}) {" · ".join(g)} → {hueco(130)}') for i, (g, _) in enumerate(grupos)])
    e2 = ejercicio(n + 1, '🎯', 'En cada grupo hay <strong>una</strong> esdrújula escrita sin tilde. Encuéntrala y escríbela bien:', cuerpo)
    return e1   # e2 no cabe sin pasar de página


def ac4_f5(n):
    rel = R4A + 'ficha-5.html'
    mod = S('sar-TÉN')
    assert comprueba(*mod) == 'aguda'
    items = ['a-ZÚ-car', 'MÁ-qui-na', 'ra-TÓN', 'na-RIZ', 'JO-ven', 'a-de-MÁS']
    tps = [comprueba(*S(x)) for x in items]
    assert sorted(set(tps)) == ['aguda', 'esdrújula', 'llana']
    pal = [''.join(S(x)[0]) for x in items]
    nuevo(rel, 'sartén', *pal, *[sin_tilde(p) for p in pal])
    t1 = tabla(['Palabra', 'Sílabas', 'Tipo', 'Escríbela bien'],
               ['sarten', 'sar-ten', 'aguda (en n)', 'sartén'],
               [(sin_tilde(p), '', '', '') for p in pal], [None, 170, 150, 170])
    e1 = ejercicio(n, '🧩', 'Separa en sílabas, di de qué tipo es y escríbela con tilde si le corresponde. La primera fila es el modelo:', t1)

    frases = [('El sabado comimos melon.', ['sábado', 'melón']),
              ('El arbitro pito una falta.', ['árbitro', 'pitó'])]
    for s in ['SÁ-ba-do', 'me-LÓN', 'via-ja-RÉ', 'au-to-BÚS', 'ÁR-bi-tro', 'pi-TÓ', 'le-ÓN', 'so-FÁ']:
        comprueba(*S(s))
    for f, ps in frases:
        for p in ps:
            assert sin_tilde(p) in f
    nuevo(rel, 'león', 'sofá', 'sábado', 'melón', 'viajaré', 'autobús', 'árbitro', 'pitó')
    cuerpo = mira(fila(f'El leon duerme en el sofa. → {ok("El león duerme en el sofá.")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {f}') + renglon(26) for i, (f, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '✍️', 'A cada frase le faltan <strong>dos tildes</strong>. Cópiala bien escrita:', cuerpo)
    return e1   # e2 no cabe sin pasar de página


# ═════════════════════════ 4º · CONJUGACIÓN ═════════════════════════
R4C = '4/lengua/conjugacion-regular/'


def cj4_f5(n):
    rel = R4C + 'ficha-5.html'
    P = {'yo': 0, 'tú': 1, 'él': 2, 'nosotros': 3, 'ellas': 5}
    mod = ('saltar', 'tú')
    items = [('escribir', 'yo'), ('correr', 'nosotros'), ('mirar', 'ellas'), ('abrir', 'él')]
    T = ['presente', 'pps', 'imperfecto', 'futuro']
    ok_f = [f'<b>saltar</b> ({mod[1]})'] + [conj('saltar', t, P[mod[1]]) for t in T]
    assert ok_f[1:] == ['saltas', 'saltaste', 'saltabas', 'saltarás']
    for v, p in items:
        _ = [conj(v, t, P[p]) for t in T]
    assert [conj('correr', t, 3) for t in T] == ['corremos', 'corrimos', 'corríamos', 'correremos']
    nuevo(rel, 'saltar', 'escribir', 'correr', 'mirar', 'abrir')
    t1 = tabla(['Verbo', 'Presente', 'Pret. perf. simple', 'Imperfecto', 'Futuro'], ok_f,
               [(f'<b>{v}</b> ({p})', '', '', '', '') for v, p in items], [None, 120, 140, 125, 125])
    e1 = ejercicio(n, '📋', 'Conjuga cada verbo en la persona indicada en los <strong>4 tiempos</strong>. La primera fila es el modelo:', t1)

    m = ('Pinto un cuadro.', 'futuro', 'Pintaré un cuadro.')
    assert conj('pintar', 'presente', 0) == 'pinto' and conj('pintar', 'futuro', 0) == 'pintaré'
    frases = [('Leo un cuento.', 'pret. imperfecto', conj('leer', 'imperfecto', 0)),
              ('Mis primos bailan en la fiesta.', 'pret. perf. simple', conj('bailar', 'pps', 5))]
    assert [f[2] for f in frases] == ['leía', 'bailaron']
    assert conj('leer', 'presente', 0) == 'leo' and conj('bailar', 'presente', 5) == 'bailan' and conj('subir', 'presente', 3) == 'subimos'
    nuevo(rel, 'pintar', 'leer', 'bailar', 'subir')
    cuerpo = mira(fila(f'{m[0]} <i>({m[1]})</i> → {ok(m[2])}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {f} <i>({t})</i>') + renglon(26) for i, (f, t, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '🔄', 'Escribe la oración cambiando el verbo al tiempo que se indica:', cuerpo)
    return e1   # e2 no cabe sin pasar de página


def cj4_f6(n):
    rel = R4C + 'ficha-6.html'
    VERBOS = ['aprender', 'subir', 'lavar', 'romper', 'correr']
    nombre_t = {'presente': 'presente', 'pps': 'pret. perf. simple', 'imperfecto': 'pret. imperfecto', 'futuro': 'futuro'}
    pn = ['1.ª sing.', '2.ª sing.', '3.ª sing.', '1.ª plural', '2.ª plural', '3.ª plural']
    cj = {'ar': '1.ª (-ar)', 'er': '2.ª (-er)', 'ir': '3.ª (-ir)'}
    formas = ['subiréis', 'lavaron', 'rompes', 'corrías']
    for f in ['aprendíamos'] + formas:
        assert len(analiza(f, VERBOS)) == 1, f   # una sola respuesta posible
    v, t, p = analiza('aprendíamos', VERBOS)[0]
    okf = ['aprendíamos', v, nombre_t[t], pn[p], cj[v[-2:]]]
    assert okf[1:] == ['aprender', 'pret. imperfecto', '1.ª plural', '2.ª (-er)']
    nuevo(rel, *formas, 'aprendíamos')
    t1 = tabla(['Forma', 'Verbo', 'Tiempo', 'Persona y nº', 'Conjugación'], okf,
               [(f'<b>{f}</b>', '', '', '', '') for f in formas], [None, 110, 150, 115, 110])
    e1 = ejercicio(n, '🔍', 'Haz el <strong>análisis completo</strong> de cada forma verbal. La primera fila es el modelo:', t1)

    m = ('El año pasado', 'viajar', 'pret. perf. simple, nosotros', 'a Sevilla.', conj('viajar', 'pps', 3))
    assert m[4] == 'viajamos'
    frases = [('Ayer tú', 'barrer', 'pret. perf. simple', 'la cocina.', conj('barrer', 'pps', 1)),
              ('De pequeña, mi tía', 'trabajar', 'imperfecto', 'en una granja.', conj('trabajar', 'imperfecto', 2)),
              ('El próximo verano vosotros', 'aprender', 'futuro', 'a nadar.', conj('aprender', 'futuro', 4))]
    assert [f[4] for f in frases] == ['barriste', 'trabajaba', 'aprenderéis']
    nuevo(rel, 'viajar', 'barrer', 'trabajar', 'aprender')
    cuerpo = mira(fila(f'«{m[0]} <i>({m[1]}, {m[2]})</i> {m[3]}» → {ok(m[4])}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) «{a} <i>({v}, {t})</i> {b}» → {hueco(170)}') for i, (a, v, t, b, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '🎯', 'Escribe la forma correcta del verbo:', cuerpo)
    return e1 + e2


# ═════════════════════════ 4º · LA H ═════════════════════════
def h4_f2(n):
    rel = '4/lengua/ortografia/ficha-2.html'
    items = [('', 'elado', 'h', 'helado'), ('la ', 'arina', 'h', 'harina'), ('una ', 'uva', '', 'uva'),
             ('la almo', 'ada', 'h', 'almohada'), ('el ', 'uerto', 'h', 'huerto'), ('un ', 'oso', '', 'oso'),
             ]
    for a, b, h, w in items:
        assert ((a.split() or [''])[-1] if not a.endswith(' ') else '') + h + b.split()[0] == w
    pal = [w for *_, w in items]
    assert sum(1 for x in items if not x[2]) == 2
    nuevo(rel, 'zanahoria', 'isla', *pal)

    def hu(v=None):
        return (f'<span class="x56-c{" ok" if v else ""}" style="min-width:34px;height:26px;line-height:24px">'
                f'{v or ""}</span>')
    cuerpo = mira(fila(f'la zana{hu("h")}oria &nbsp;·&nbsp; la {hu("✗")}isla &nbsp;(<i>isla</i> no lleva h)'))
    cuerpo += grid([fila(f'{ABC[i]}) {a}{hu()}{b}') for i, (a, b, _, _) in enumerate(items)])
    e1 = ejercicio(n, '✏️', 'Escribe <strong>h</strong> en el hueco si la palabra la lleva; si no la lleva, pon una ✗:', cuerpo)

    frases = [('a) ', 'muchos libros en la estantería.', 'Hay'),
              ('b) Deja la mochila ', ', junto a la puerta.', 'ahí'),
              ('c) Vamos ', ' quién llega primero.', 'a ver'),
              ('d) Mañana va a ', ' una fiesta en el cole.', 'haber')]
    unicos([f[2] for f in frases])
    nuevo(rel, 'qué susto', 'estantería', 'llega primero')
    cuerpo = mira(fila(f'¡{ok("Ay")}, qué susto me has dado!'))
    cuerpo += ''.join(fila(f'{a}{hueco(110)}{b}' if b.startswith(',') else f'{a}{hueco(110)} {b}'.replace('  ', ' ')) for a, b, _ in frases)
    e2 = ejercicio(n + 1, '🎯', 'Completa con <strong>hay</strong>, <strong>ay</strong>, <strong>ahí</strong>, <strong>a ver</strong> o <strong>haber</strong> (cada una sale una vez):', cuerpo)
    return e1 + e2


# ═════════════════════════ 4º · PREFIJOS Y SUFIJOS ═════════════════════════
R4P = '4/lengua/prefijos-sufijos/'


def ps4_f1(n):
    rel = R4P + 'ficha-1.html'
    items = [('correcto', 'in', 'incorrecto'), ('prudente', 'im', 'imprudente'), ('tapar', 'des', 'destapar'),
             ('obediente', 'des', 'desobediente')]
    for base, pre, r in items:
        assert r == pre + base
        assert (pre == 'im') == (base[0] in 'pb') or pre == 'des'
    nuevo(rel, 'improbable', *[r for *_, r in items])
    cuerpo = mira(fila(f'probable → {ok("improbable")} &nbsp;(<i>im-</i> porque empieza por <i>p</i>)'))
    cuerpo += grid([fila(f'{ABC[i]}) {b} → {hueco(150)}') for i, (b, _, _) in enumerate(items)])
    e1 = ejercicio(n, '🔄', 'Escribe la palabra contraria con <strong>des-</strong>, <strong>in-</strong> o <strong>im-</strong>:', cuerpo)

    defs = [('calentar', 'recalentar'), ('abrir', 'reabrir'), ('construir', 'reconstruir'), ('llenar', 'rellenar')]
    for b, r in defs:
        assert r == 're' + b
    nuevo(rel, 'repintar', *[r for _, r in defs])
    cuerpo = mira(fila(f'volver a pintar → {ok("repintar")}'))
    cuerpo += grid([fila(f'{ABC[i]}) volver a {b} → {hueco(140)}') for i, (b, _) in enumerate(defs)])
    e2 = ejercicio(n + 1, '🔁', 'Escribe la palabra con <strong>re-</strong> que significa:', cuerpo)
    return e1 + e2


def ps4_f2(n):
    rel = R4P + 'ficha-2.html'
    items = ['bimotor', 'subacuático', 'preestreno', 'trimestre']
    nuevo(rel, 'antimosquitos', *items)
    t1 = tabla(['Palabra', 'Prefijo', '¿Qué significa?'],
               ['antimosquitos', 'anti-', 'contra los mosquitos'],
               [(p, '', '') for p in items], [180, 110, None])
    e1 = ejercicio(n, '🔍', 'Escribe el <strong>prefijo</strong> y lo que significa la palabra. La primera fila es el modelo:', t1)

    frases = [('Una lanza con tres puntas es un', 'dente.', 'tri'),
              ('Me lavo el pelo con champú', 'caspa.', 'anti'),
              ('Con la regla vamos a', 'rayar el título.', 'sub')]
    nuevo(rel, 'subjefe', 'tridente', 'anticaspa', 'biplano', 'subrayar')
    cuerpo = mira(fila(f'La persona que ayuda al jefe y manda un poco menos es el {ok("sub")}jefe.'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {a} {hueco(60)}{b}') for i, (a, b, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '✏️', 'Completa con <strong>sub-</strong>, <strong>pre-</strong>, <strong>bi-</strong>, <strong>tri-</strong> o <strong>anti-</strong>:', cuerpo)
    return e1 + e2


def ps4_f3(n):
    rel = R4P + 'ficha-3.html'
    items = [('toca la guitarra', 'guitarrista'), ('vende fruta', 'frutero / frutera'),
             ('cuida los dientes', 'dentista'), ('reparte las cartas', 'cartero / cartera')]
    nuevo(rel, 'relojero', 'guitarrista', 'frutero', 'dentista', 'cartero', 'taxista')
    cuerpo = mira(fila(f'Persona que arregla relojes → {ok("relojero / relojera")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) Persona que {d} → {hueco(170)}') for i, (d, _) in enumerate(items))
    e1 = ejercicio(n, '👷', 'Escribe el nombre del oficio con <strong>-ero/-era</strong> o <strong>-ista</strong>:', cuerpo)

    pares = [('educar', 'educación'), ('cruel', 'crueldad'), ('votar', 'votación'), ('amable', 'amabilidad')]
    assert sum(1 for _, r in pares if r.endswith('ción')) == 2
    nuevo(rel, 'explicación', 'felicidad', *[r for _, r in pares])
    cuerpo = mira(fila(f'explicar → {ok("explicación")} &nbsp;·&nbsp; feliz → {ok("felicidad")}'))
    cuerpo += grid([fila(f'{ABC[i]}) {b} → {hueco(150)}') for i, (b, _) in enumerate(pares)])
    e2 = ejercicio(n + 1, '🧩', 'Forma el nombre con <strong>-ción</strong> o con <strong>-dad</strong>:', cuerpo)
    return e1 + e2


def ps4_f4(n):
    rel = R4P + 'ficha-4.html'
    items = [('Que tiene mucho orgullo', 'orgulloso'), ('Que se puede reciclar', 'reciclable'),
             ('Propio del otoño', 'otoñal'), ('Que tiene la barriga grande', 'barrigudo')]
    nuevo(rel, 'arenoso', *[r for _, r in items])
    cuerpo = mira(fila(f'Que tiene mucha arena → {ok("arenoso")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {d} → {hueco(170)}') for i, (d, _) in enumerate(items))
    e1 = ejercicio(n, '✏️', 'Escribe el adjetivo con <strong>-oso</strong>, <strong>-able/-ible</strong>, <strong>-al</strong> o <strong>-udo</strong>:', cuerpo)

    filas = [('cabezudo', '-udo', 'cabeza'), ('deseable', '-able', 'desear'), ('semanal', '-al', 'semana')]
    nuevo(rel, 'ruidoso', *[f[0] for f in filas])
    t2 = tabla(['Adjetivo', 'Sufijo', 'Palabra de la que viene'], ['ruidoso', '-oso', 'ruido'],
               [(f[0], '', '') for f in filas], [None, 150, 240])
    e2 = ejercicio(n + 1, '🔍', 'Escribe el <strong>sufijo</strong> y la palabra de la que viene. La primera fila es el modelo:', t2)
    return e1 + e2


# ═════════════════════════ 5º · ACENTUACIÓN COMPLETA ═════════════════════════
R5A = '5/lengua/acentuacion-completa/'


def ac5_f1(n):
    rel = R5A + 'ficha-1.html'
    items = ['to-MA-te', 'gi-ra-SOL', 'pi-RÁ-mi-de', 'e-le-FAN-te']
    for x in ['pe-LO-ta'] + items:
        comprueba(*S(x))
    pal = [''.join(S(x)[0]) for x in items]
    nuevo(rel, 'pelota', *pal)
    t1 = tabla(['Palabra', 'Sílabas', 'N.º de sílabas', 'Sílaba tónica'],
               ['pelota', 'pe-lo-ta', '3', 'lo'],
               [(p, '', '', '') for p in pal], [None, 200, 130, 130])
    e1 = ejercicio(n, '✏️', 'Separa en sílabas, cuenta cuántas tiene y escribe la <strong>sílaba tónica</strong>. La primera fila es el modelo:', t1)

    trios = [['PÚ-bli-co', 'pu-BLI-co', 'pu-bli-CÓ'],
             ['PRÁC-ti-co', 'prac-TI-co', 'prac-ti-CÓ'],
             ['LÍ-mi-te', 'li-MI-te', 'li-mi-TÉ'],
             ['NÚ-me-ro', 'nu-ME-ro', 'nu-me-RÓ']]
    mod = ['CÉ-le-bre', 'ce-LE-bre', 'ce-le-BRÉ']
    for tr in trios + [mod]:
        assert [comprueba(*S(x)) for x in tr] == ['esdrújula', 'llana', 'aguda']
    nuevo(rel, 'célebre', *[''.join(S(x)[0]) for tr in trios for x in tr])

    def lin(tr, resp=False):
        sl = [S(x) for x in tr]
        pals = ' · '.join(''.join(s) for s, _ in sl)
        r = ' · '.join(ok(s[t]) if resp else hueco(50) for s, t in sl)
        return pals, r
    a, b = lin(mod, True)
    cuerpo = mira(fila(f'{a} → {b}'))
    cuerpo += grid([fila(f'{ABC[i]}) {lin(tr)[0]} →<br>{lin(tr)[1]}') for i, tr in enumerate(trios)])
    e2 = ejercicio(n + 1, '🎯', 'Lee en voz alta: ¡la sílaba tónica cambia el significado! Escribe la tónica de cada palabra:', cuerpo)
    return e1 + e2


def ac5_f2(n):
    rel = R5A + 'ficha-2.html'
    items = ['ma-ri-QUI-ta', 'es-TU-che', 'au-to-BÚS', 'mur-CIÉ-la-go']
    for x in ['cal-ce-TÍN'] + items:
        comprueba(*S(x))
    pal = [''.join(S(x)[0]) for x in items]
    nuevo(rel, 'calcetín', *pal)
    t1 = tabla(['Palabra', 'Sílabas', 'Tónica', 'Átonas'],
               ['calcetín', 'cal-ce-tín', 'tín', 'cal, ce'],
               [(p, '', '', '') for p in pal], [None, 190, 100, 170])
    e1 = ejercicio(n, '🧩', 'Separa en sílabas y escribe la sílaba <strong>tónica</strong> y las <strong>átonas</strong>. La primera fila es el modelo:', t1)

    # (antes: separar y subrayar palabras en negrita, que repetía el ej. 4 de la ficha)
    mod = [('Aguda', 'can-CIÓN', 'aguda'), ('Llana', 'ven-TA-na', 'llana'), ('Esdrújula', 'MÚ-si-ca', 'esdrújula')]
    for _, x, tipo in mod:
        assert comprueba(*S(x)) == tipo
    nuevo(rel, *[''.join(S(x)[0]) for _, x, _ in mod])

    def subr(x):
        sl, t = S(x)
        return '-'.join(f'<span style="text-decoration:underline;text-decoration-thickness:2px">{y}</span>' if k == t else y
                        for k, y in enumerate(sl))
    cuerpo = mira(fila(' &nbsp;·&nbsp; '.join(f'{a}: {ok(subr(x))}' for a, x, _ in mod)))
    cuerpo += ''.join(fila(f'{ABC[i]}) {a}: {hueco(260)}') for i, (a, _, _) in enumerate(mod))
    e2 = ejercicio(n + 1, '🎯', 'Escribe una palabra <strong>aguda</strong> (tónica en la última sílaba), una <strong>llana</strong> '
                   '(en la penúltima) y una <strong>esdrújula</strong> (en la antepenúltima), separadas en sílabas y con la tónica '
                   'subrayada. No copies las del modelo:', cuerpo)
    return e1 + e2


def ac5_f7(n):
    rel = R5A + 'ficha-7.html'
    DIP = ['ai', 'au', 'ei', 'eu', 'oi', 'ou', 'ia', 'ie', 'io', 'iu', 'ua', 'ue', 'ui', 'uo']
    items = [('cau-sa', 'au'), ('sue-lo', 'ue'), ('ra-dio', 'io'), ('boi-na', 'oi')]
    for s, d in items + [('nie-ve', 'ie')]:
        assert d in DIP and sum(1 for x in s.split('-') if d in x) == 1
    unicos([d for _, d in items])
    pal = [s.replace('-', '') for s, _ in items]
    nuevo(rel, 'nieve', *pal)
    t1 = tabla(['Palabra', 'Sílabas', 'Diptongo'], ['nieve', 'nie-ve', 'ie'],
               [(p, '', '') for p in pal], [None, 220, 160])
    e1 = ejercicio(n, '🔗', 'Separa en sílabas y escribe las dos vocales del <strong>diptongo</strong>. La primera fila es el modelo:', t1)

    items2 = ['a-CUÁ-ti-co', 'HUÉR-fa-no', 'JAU-la', 'es-ta-CIÓN']
    tps = {}
    for x in ['lec-CIÓN'] + items2:
        tps[x] = comprueba(*S(x))
    pal2 = [''.join(S(x)[0]) for x in items2]
    assert sum(1 for p in pal2 if any(c in TILDES for c in p)) == 3
    nuevo(rel, 'lección', *pal2, *[sin_tilde(p) for p in pal2])
    t2 = tabla(['Palabra', 'Sílabas', 'Tipo', 'Escríbela bien'],
               ['leccion', 'lec-cion', 'aguda (en n)', 'lección'],
               [(sin_tilde(p), '', '', '') for p in pal2], [None, 170, 150, 170])
    e2 = ejercicio(n + 1, '✏️', 'Todas tienen diptongo. Sepáralas, di de qué tipo son y escríbelas con tilde si la necesitan:', t2)
    return e1 + e2


# ═════════════════════════ 5º · ANÁLISIS MORFOLÓGICO ═════════════════════════
def mo5_f10(n):
    rel = '5/lengua/analisis-morfologico/ficha-10.html'
    nuevo(rel, 'esta tarde', 'nuestra vecina', 'alegres', 'siempre')
    cuerpo = mira(fila('<i>Esta tarde llueve.</i> → <b>Esta</b> = ' + ok('det. demostrativo, fem., sing.')) +
                  fila('<b>llueve</b> = ' + ok('verbo llover, 2ª conj., 3ª pers. sing., presente, indicativo')))
    cuerpo += fila('<b>Nuestra vecina canta siempre canciones alegres.</b>', ';margin-top:6px')
    filas = ['Nuestra', 'vecina', 'canta', 'siempre', 'canciones', 'alegres']
    cuerpo += ''.join(fila(f'<b>{p}</b> = {hueco(560)}') for p in filas)
    e1 = ejercicio(n, '🔬', 'Analiza morfológicamente cada palabra de la oración:', cuerpo)
    return e1


# ═════════════════════════ 5º · BÚSQUEDA DE INFORMACIÓN FIABLE ═════════════════════════
R5B = '5/lengua/busqueda-informacion-fiable/'


def bi5_l1(n):
    rel = R5B + 'lectura-1.html'
    exp = ['cuida lo que cuenta', 'Lo primero que la delata es el autor',
           'si cita de dónde ha sacado los datos']
    cita(rel, 'puede haberse quedado anticuado', *exp)
    t1 = tabla(['Expresión del texto', '¿Qué significa aquí?'],
               ['«puede haberse quedado <b>anticuado</b>»', 'que ya es viejo y no está al día'],
               [(f'«{e}»', '') for e in exp], [330, None])
    e1 = ejercicio(n, '📖', 'Explica qué significan estas expresiones <strong>en el texto</strong>. La primera fila es el modelo:', t1)

    q_mod = 'No tienes que creerte todo lo primero que aparece.'
    q = 'Tener prisa por encontrar la respuesta es lo que hace que copiemos cualquier dato.'
    cita(rel, q_mod, q)
    cuerpo = mira(fila(f'«{q_mod}» → {ok("Sí, porque lo primero puede ser un anuncio o un vídeo sin autor.")}'))
    cuerpo += fila(f'«{q}»') + renglon(26) + renglon(26)
    e2 = ejercicio(n + 1, '💬', '¿Estás de acuerdo con esta frase del texto? Responde <strong>sí</strong> o <strong>no</strong> y explica por qué:', cuerpo)

    cita(rel, 'un anuncio de tortugas de juguete', 'un texto sobre dinosaurios de 1980')
    cuerpo = mira(fila('¿Por qué habla el texto de «un texto sobre dinosaurios de 1980»? → ' +
                       ok('Para enseñar que un texto viejo puede tener datos anticuados.')))
    cuerpo += fila('¿Por qué crees que entre los resultados aparece «un anuncio de tortugas de juguete»?') + renglon(26) + renglon(26)
    e3 = ejercicio(n + 2, '🤔', 'Piensa y contesta:', cuerpo)
    return e1 + e2


def bi5_l3(n):
    rel = R5B + 'lectura-3.html'
    cita(rel, 'revisan mucho antes de publicar', 'son lentos', 'son rápidas y se actualizan',
         'hay que mirar bien quién las firma', 'cuando quieres ver algo en movimiento',
         'un vídeo con muchas visualizaciones no es por eso más cierto')
    t1 = tabla(['Fuente', 'Lo bueno (según el texto)', 'Lo que hay que vigilar'],
               ['📖 Libros y enciclopedias', 'revisan mucho antes de publicar', 'son lentos'],
               [('🌐 Webs', '', ''), ('🎬 Vídeos', '', '')], [190, None, None])
    e1 = ejercicio(n, '📋', 'Completa con lo que dice el texto de cada tipo de fuente. La primera fila es el modelo:', t1)

    exp = ['Cada tipo de fuente tiene su superpoder', 'suelen ser sólidos', 'la información gana fuerza']
    cita(rel, 'Si se contradicen', *exp)
    t2 = tabla(['Expresión del texto', '¿Qué significa aquí?'],
               ['«Si se <b>contradicen</b>…»', 'si dicen cosas opuestas'],
               [(f'«{e}»', '') for e in exp], [330, None])
    e2 = ejercicio(n + 1, '📖', 'Explica qué significan estas expresiones <strong>en el texto</strong>. La primera fila es el modelo:', t2)

    cita(rel, 'te da datos que ningún libro tiene')
    cuerpo = mira(fila('¿Por qué el texto dice que las webs de cualquiera «depende»? → ' +
                       ok('Porque unas son serias y otras no: hay que ver quién las firma.')))
    cuerpo += fila('¿Por qué una entrevista a tu abuela «te da datos que ningún libro tiene»?') + renglon(26) + renglon(26)
    e3 = ejercicio(n + 2, '🤔', 'Piensa y contesta:', cuerpo)
    cita(rel, 'las de cualquiera, depende')
    return e1 + e2


def bi5_l5(n):
    rel = R5B + 'lectura-5.html'
    hechos = ['La profesora le explica que el nombre, solo, no basta.',
              'Hugo encuentra dos textos sobre el sistema solar.',
              'El texto pone el ejemplo de la abuela y el colegio de los años 60.',
              'Hugo le pregunta a su profesora cuál se cree.']
    orden = [2, 1, 4, 3]
    cita(rel, 'ha encontrado dos textos sobre el sistema solar', 'Hugo le pregunta a su profesora cuál se cree',
         'el nombre, solo, no basta', 'cómo era el colegio en los años 60')
    assert sorted(orden) == [1, 2, 3, 4]

    def cas(v=None):
        return (f'<span class="x56-c{" ok" if v else ""}" style="min-width:34px;height:26px;line-height:24px">'
                f'{v or ""}</span>')
    cuerpo = ''.join(fila(f'{cas("1" if o == 1 else None)} {h}') for h, o in zip(hechos, orden))
    e1 = ejercicio(n, '🔢', 'Numera los hechos del <strong>1 al 4</strong> en el orden en que los cuenta el texto. El 1 ya está puesto:', cuerpo)

    cita(rel, 'sabe de estrellas, no necesariamente de cómo se cuece la paella',
         '@galaxyfan2010 quizá sabe muchísimo o quizá nada', 'aunque no haya hecho ninguna carrera', 'la mejor autoridad')
    cuerpo = mira(fila('¿Por qué Antonio López no es la mejor autoridad sobre la paella? → ' +
                       ok('Porque es astrofísico: sabe de estrellas, no de cocina.')))
    cuerpo += fila('a) ¿Por qué no podemos saber si @galaxyfan2010 sabe del tema?') + renglon(26)
    cuerpo += fila('b) ¿Por qué la abuela puede ser «la mejor autoridad» sobre el colegio aunque no haya hecho una carrera?') + renglon(26)
    e2 = ejercicio(n + 1, '🤔', 'Piensa y contesta con tus palabras:', cuerpo)

    pals = [('página de internet donde la gente escribe mensajes y opina', 'foro'),
            ('estudios que se hacen en la universidad', 'carrera'),
            ('tal vez, a lo mejor', 'quizá')]
    cita(rel, 'astrofísico', *[p for _, p in pals])
    cuerpo = mira(fila(f'persona que estudia el universo → {ok("astrofísico")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {d} → {hueco(150)}') for i, (d, _) in enumerate(pals))
    e3 = ejercicio(n + 2, '🔎', 'Busca en el texto la palabra que significa:', cuerpo)
    return e1 + e2


# ═════════════════════════ 5º · CAMPOS SEMÁNTICOS ═════════════════════════
R5C = '5/lengua/campos-semanticos/'


def cs5_f10(n):
    rel = R5C + 'ficha-10.html'
    pal = ['zapato', 'fruta', 'escuela', 'lluvia']
    nuevo(rel, 'marinero', *pal)
    t1 = tabla(['Palabra', 'Familia léxica', 'Campo semántico'], ['mar', 'marinero', 'playa'],
               [(p, '', '') for p in pal], [None, 230, 230])
    e1 = ejercicio(n, '🧩', 'Escribe una palabra de su <strong>familia léxica</strong> y otra de su <strong>campo semántico</strong>. La primera fila es el modelo:', t1)

    items = [('El <b>banco</b> del parque está recién pintado.', ['asiento', 'lugar del dinero'], 'asiento'),
             ('Es <b>fácil</b> que llueva mañana.', ['sencillo', 'probable'], 'probable'),
             ('Se me ha roto una <b>hoja</b> del cuaderno.', ['página', 'parte de una planta'], 'página')]
    for f, ops, b in items:
        assert b in ops
    nuevo(rel, 'adinerada', 'recién pintado', 'que llueva')
    cuerpo = mira(fila(f'La sopa está muy <b>rica</b>. → {op_ok("sabrosa")} {op("adinerada")}', ';line-height:2.1'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {f} → ' + ' '.join(op(o) for o in ops), ';line-height:2.1') for i, (f, ops, _) in enumerate(items))
    e2 = ejercicio(n + 1, '🎯', 'Contexto y matiz: rodea el sinónimo que encaja en cada frase:', cuerpo)
    return e1 + e2


def cs5_f5(n):
    rel = R5C + 'ficha-5.html'
    grupos = [('cobre · hierro · madera · oro', 'madera', 'metales'),
              ('España · Francia · Málaga · Italia', 'Málaga', 'países'),
              ('cuchara · tenedor · plato · cuchillo', 'plato', 'cubiertos'),
              ('Júpiter · Marte · Luna · Venus', 'Luna', 'planetas')]
    for g, i, _ in grupos:
        assert i in g.split(' · ')
    nuevo(rel, 'enero', 'metales', 'países', 'cubiertos', 'planetas', 'madera')
    t1 = tabla(['Grupo', 'Intruso', 'Hiperónimo'],
               ['lunes · martes · enero · jueves', 'enero', 'días de la semana'],
               [(g, '', '') for g, *_ in grupos], [None, 130, 190])
    e1 = ejercicio(n, '🕵️', 'Tacha el <strong>intruso</strong> (el que no es del grupo) y escribe el <strong>hiperónimo</strong> de los otros tres:', t1)

    nuevo(rel, 'transporte', 'barco', 'velero', 'edificio', 'juego', 'planta')
    cuerpo = mira(fila(f'transporte → {ok("barco")} → {ok("velero")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {p} → {hueco(160)} → {hueco(160)}') for i, p in enumerate(['edificio', 'juego', 'planta']))
    e2 = ejercicio(n + 1, '🪜', 'Baja un escalón y luego otro: escribe un <strong>hipónimo</strong> y después un hipónimo de ese hipónimo:', cuerpo)
    return e1 + e2


def cs5_f8(n):
    rel = R5C + 'ficha-8.html'
    items = [('férreo', 'hierro'), ('insular', 'isla'), ('nasal', 'nariz'), ('digital', 'dedo')]
    banco = sorted(p for _, p in items)
    nuevo(rel, 'fluvial', 'río', *[c for c, _ in items], *banco)
    cuerpo = mira(fila(f'fluvial → {ok("río")}'))
    cuerpo += fila('Elige entre: <b>' + ' · '.join(banco) + '</b>')
    cuerpo += grid([fila(f'{ABC[i]}) {c} → {hueco(130)}') for i, (c, _) in enumerate(items)])
    e1 = ejercicio(n, '🔗', 'Escribe la palabra <strong>patrimonial</strong> («de la calle») de la misma familia que cada palabra culta:', cuerpo)

    frases = [('Durante el eclipse', '(luna)', 'lunar', ', la Luna se oscurece.'),
              ('Mi abuelo tiene un problema', '(oído)', 'auditivo', 'y lleva audífono.'),
              ('La enfermera me midió el ritmo', '(corazón)', 'cardiaco', '.')]
    nuevo(rel, 'dental', 'lunar', 'auditivo', 'cardiaco', 'cardíaco')
    cuerpo = mira(fila(f'Hoy me toca la revisión {ok("dental")} <i>(diente)</i>.'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {a} {hueco(140)} <i>{p}</i> {b}'.replace('</i> .', '</i>.').replace('</i> ,', '</i>,')) for i, (a, p, _, b) in enumerate(frases))
    e2 = ejercicio(n + 1, '✏️', 'Completa con una palabra <strong>culta</strong> de la familia de la palabra entre paréntesis:', cuerpo)
    return e1 + e2


# ═════════════════════════ 5º · CONNOTACIÓN Y DENOTACIÓN ═════════════════════════
R5D = '5/lengua/connotacion-y-denotacion/'


def cd5_f10(n):
    rel = R5D + 'ficha-10.html'
    # Ni frases hechas del texto (las pide el ej. 1 d) ni personificaciones como modelo (las pide el ej. 1 b):
    # se explica el sentido de palabras sueltas, citadas sin la frase entera.
    pal = [('perezosa', 'la mañana'), ('curioso', 'el niño')]
    cita(rel, 'una canción antigua', 'se despertó perezosa', 'un niño curioso')
    t1 = tabla(['Palabra del texto', '¿Qué quiere decir?'],
               ['«<b>antigua</b>» (la canción)', 'muy vieja, de hace muchos años'],
               [(f'«<b>{p}</b>» ({q})', '') for p, q in pal], [330, None])
    e1 = ejercicio(n, '📖', 'Explica con tus palabras qué quiere decir cada palabra en el texto. La primera fila es el modelo:', t1)

    # modelo literal: no es figura ni frase hecha
    cita(rel, 'doña Marta vendía sus naranjas', 'aunque después le dio un beso')
    cuerpo = mira(fila('¿Qué vende doña Marta en la plaza? → ' +
                       ok('Naranjas: «doña Marta vendía sus naranjas».')))
    cuerpo += fila('¿Qué siente de verdad la abuela por Pedro, aunque le riña? Justifícalo con una frase del texto.') + renglon(26) + renglon(26)
    e2 = ejercicio(n + 1, '🤔', 'Piensa y contesta:', cuerpo)
    return e1 + e2


def cd5_f2(n):
    rel = R5D + 'ficha-2.html'
    pal = ['serpiente', 'invierno', 'desierto', 'búho']
    nuevo(rel, 'paloma', *pal)
    t1 = tabla(['Palabra', 'Denotación (literal)', 'Connotación (matiz)'],
               ['paloma', 'un tipo de ave', 'paz'],
               [(p, '', '') for p in pal], [None, 250, 220])
    e1 = ejercicio(n, '💭', 'Escribe la <strong>denotación</strong> y una <strong>connotación</strong> de cada palabra. La primera fila es el modelo:', t1)

    frases = [('La <b>nieve</b> cubrió el tejado.', 'D'), ('Tus manos están de <b>hielo</b>.', 'C'),
              ('Mi casa es mi <b>castillo</b>.', 'C'), ('Visitamos un <b>castillo</b> medieval.', 'D')]
    assert [d for _, d in frases].count('C') == 2
    nuevo(rel, 'ratón de biblioteca', 'nieve', 'hielo', 'castillo')
    cuerpo = mira(fila(f'Ese niño es un <b>ratón</b> de biblioteca. → {ok("C")} → {ok("lee muchísimo")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {f} → {hueco(40)} → {hueco(250)}') for i, (f, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '🎯', 'Escribe <strong>D</strong> o <strong>C</strong>. Si es C, escribe el matiz que aporta (si es D, deja la raya en blanco):', cuerpo)
    return e1 + e2


def cd5_f3(n):
    rel = R5D + 'ficha-3.html'
    frases = [('Compré pan en la panadería.', 'P'), ('Mi hermana es un terremoto.', 'F'),
              ('Ayer hubo un terremoto en Granada.', 'P'), ('Se me cayó el alma a los pies.', 'F')]
    assert [x for _, x in frases].count('F') == 2
    nuevo(rel, 'pan comido', 'terremoto', 'panadería', 'alma a los pies')
    t1 = tabla(['Frase', 'P / F', 'Si es F, ¿qué quiere decir?'],
               ['Ese examen fue pan comido.', 'F', 'que fue muy fácil'],
               [(f, '', '') for f, _ in frases], [None, 70, 240])
    e1 = ejercicio(n, '🔄', 'Escribe <strong>P</strong> (propio) o <strong>F</strong> (figurado) y, si es figurado, explica qué quiere decir:', t1)

    items = ['La <b>flor</b> del jardín huele muy bien.', 'La <b>llave</b> abre la puerta.']
    nuevo(rel, 'corazón de hielo', 'congelador', 'flor del jardín', 'puente', 'llave')
    cuerpo = mira(fila(f'El <b>hielo</b> está en el congelador. → {ok("Tiene un corazón de hielo.")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {f} →') + renglon(26) for i, f in enumerate(items))
    e2 = ejercicio(n + 1, '✍️', 'Escribe otra frase con la palabra en negrita usada en sentido <strong>figurado</strong>:', cuerpo)
    return e1 + e2


def cd5_f6(n):
    rel = R5D + 'ficha-6.html'
    items = ['Tus ojos son dos luceros.', 'La carretera es una serpiente.',
             'Mi hermano pequeño es un terremoto.', 'Sus manos son hielo.']
    nuevo(rel, 'espejo', 'luceros', 'serpiente', 'terremoto', 'hielo')
    t1 = tabla(['Metáfora', 'Lo real', 'La imagen', '¿En qué se parecen?'],
               ['El mar es un espejo.', 'el mar', 'un espejo', 'brilla y refleja la luz'],
               [(m, '', '', '') for m in items], [None, 110, 110, 200])
    e1 = ejercicio(n, '🔍', 'En cada metáfora, escribe lo <strong>real</strong>, la <strong>imagen</strong> y en qué se parecen. La primera fila es el modelo:', t1)

    sim = ['Las olas son caballos blancos.', 'La nieve es una manta blanca.']
    nuevo(rel, 'música', 'caballos blancos', 'monstruo', 'manta blanca')
    cuerpo = mira(fila(f'Su risa es música. → {ok("Su risa es como música.")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {s} →') + renglon(26) for i, s in enumerate(sim))
    e2 = ejercicio(n + 1, '🔁', 'Al revés: convierte cada metáfora en un <strong>símil</strong> (añade <strong>como</strong>):', cuerpo)
    return e1 + e2


def cd5_f7(n):
    rel = R5D + 'ficha-7.html'
    items = ['La lluvia cae sobre el tejado.', 'Las flores se mueven con el viento.']
    nuevo(rel, 'se queja', 'lluvia', 'coche', 'flores')
    cuerpo = mira(fila(f'La puerta hace ruido al abrirse. → {ok("La puerta se queja al abrirse.")}'))
    cuerpo += ''.join(fila(f'{ABC[i]}) {s} →') + renglon(26) for i, s in enumerate(items))
    e1 = ejercicio(n, '🎭', 'Convierte cada frase en una <strong>personificación</strong> cambiando el verbo por uno humano:', cuerpo)

    filas = [('El perro ladraba en el jardín.', 'No', '—'), ('Las montañas vigilaban el valle.', 'Sí', 'vigilaban'),
             ('La lámpara iluminaba el salón.', 'No', '—'), ('La tormenta gritaba en la noche.', 'Sí', 'gritaba')]
    assert [x[1] for x in filas].count('Sí') == 2
    nuevo(rel, 'volcán', 'montañas', 'lámpara', 'tormenta', 'ladraba')
    t2 = tabla(['Frase', '¿Personificación?', 'Verbo humano'],
               ['El volcán dormía desde hacía siglos.', 'Sí', 'dormía'],
               [(f, '', '') for f, *_ in filas], [None, 150, 150])
    e2 = ejercicio(n + 1, '🔎', '¿Hay personificación? Escribe <strong>Sí</strong> o <strong>No</strong> y, si la hay, copia el verbo humano:', t2)
    return e1 + e2


EXTRAS = {
    R4A + 'ficha-1.html': ac4_f1,
    R4A + 'ficha-3.html': ac4_f3,
    R4A + 'ficha-4.html': ac4_f4,
    R4A + 'ficha-5.html': ac4_f5,
    R4C + 'ficha-5.html': cj4_f5,
    R4C + 'ficha-6.html': cj4_f6,
    '4/lengua/ortografia/ficha-2.html': h4_f2,
    R4P + 'ficha-1.html': ps4_f1,
    R4P + 'ficha-2.html': ps4_f2,
    R4P + 'ficha-3.html': ps4_f3,
    R4P + 'ficha-4.html': ps4_f4,
    R5A + 'ficha-1.html': ac5_f1,
    R5A + 'ficha-2.html': ac5_f2,
    R5A + 'ficha-7.html': ac5_f7,
    '5/lengua/analisis-morfologico/ficha-10.html': mo5_f10,
    R5B + 'lectura-1.html': bi5_l1,
    R5B + 'lectura-3.html': bi5_l3,
    R5B + 'lectura-5.html': bi5_l5,
    R5C + 'ficha-10.html': cs5_f10,
    R5C + 'ficha-5.html': cs5_f5,
    R5C + 'ficha-8.html': cs5_f8,
    R5D + 'ficha-10.html': cd5_f10,
    R5D + 'ficha-2.html': cd5_f2,
    R5D + 'ficha-3.html': cd5_f3,
    R5D + 'ficha-6.html': cd5_f6,
    R5D + 'ficha-7.html': cd5_f7,
}
