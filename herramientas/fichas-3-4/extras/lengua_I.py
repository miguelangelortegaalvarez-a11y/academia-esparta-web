"""Ejercicios nuevos para la última página · Lengua 6º (análisis SN+SV, subtexto, léxico, coordinadas)
y Lengua 3º (tipos textuales). Lote I.

Mismo estilo que extras56.py. En Lengua no hay cálculos: los assert comprueban que lo nuevo
no repite palabras/frases que ya están en la ficha (ítems, Recuerda) y que cada clave es única.
"""
import re
import sys
import html as _html
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import ejercicio, mira, RAIZ  # noqa: E402


# ───────────── ayudantes propios ─────────────
def texto(rel):
    """Texto de la ficha SIN lo añadido por extras56 (para comprobar que no repetimos)."""
    s = (RAIZ / rel).read_text()
    s = re.sub(r'<style id="extras56">.*?</style>\n', '', s, flags=re.S)
    s = re.sub(r'<div class="ej-blq"><div class="mz"><div class="ej-block">(?:(?!<div class="ej-blq">).)*?x56-.*?</div></div></div>(?=<div class="ej-blq">|<div class="(?:lema-pie|fin|cierre-v)|<footer)', '', s, flags=re.S)
    s = re.sub(r'<(style|script|head)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', _html.unescape(s)).lower()


def nuevo(rel, *cosas):
    t = texto(rel)
    for x in cosas:
        assert not re.search(r'(?<!\w)' + re.escape(x.lower()), t), ('ya está en la ficha', rel, x)


def unicos(xs):
    assert len(xs) == len(set(xs)), xs


def tabla(cab, ok, filas, anchos=None):
    P = 'padding:4px 12px;height:26px;'
    th = ''.join(f'<th style="padding:4px 12px">{h}</th>' for h in cab)
    okr = '<tr class="ok">' + ''.join(f'<td style="{P}">{v}</td>' for v in ok) + '</tr>'
    w = anchos or [None] * len(cab)
    largo = any(len(re.sub('<[^>]+>', '', str(f[0]))) > 24 for f in filas + [ok])
    if largo:   # frases: alineadas a la izquierda en la 1.ª columna
        okr = okr.replace(f'<td style="{P}">', f'<td style="{P}text-align:left">', 1)
    rs = ''
    for f in filas:
        rs += '<tr>' + ''.join(
            f'<td style="{P}{"min-width:" + str(w[i]) + "px;" if w[i] else ""}{"text-align:left" if largo and i == 0 else ""}">{v}</td>'
            for i, v in enumerate(f)) + '</tr>'
    return f'<table class="x56-tab" style="width:100%;font-size:15px">{th and "<tr>" + th + "</tr>"}{okr}{rs}</table>'


def renglon(h=30):
    return f'<div class="x56-l" style="display:block;width:100%;height:{h}px;margin:8px 0"></div>'


def hueco(w=220):
    return f'<span class="x56-l" style="min-width:{w}px"></span>'


def ok(t):
    return f'<span class="x56-l ok" style="min-width:0;padding:0 6px">{t}</span>'


def op(t):
    return (f'<span class="opcion" style="display:inline-block;padding:2px 10px;margin:0 4px;'
            f'border:1.5px solid #b9cdbf;border-radius:999px">{t}</span>')


def op_ok(t):
    return (f'<span class="opcion" style="display:inline-block;padding:2px 10px;margin:0 4px;'
            f'border:2px solid #2e7d4f!important;color:#2e7d4f;font-weight:700;border-radius:999px">{t}</span>')


def fila(t, extra=''):
    return f'<div class="x56-fila" style="font-size:15px{extra}">{t}</div>'


def ej3(num, emo, enun, cuerpo, ficha=False):
    """Ejercicio con la cabecera de las fichas de 3º (número en círculo en ficha-1; «N.» en lecturas)."""
    if ficha:
        cab = (f'<div class="seccion-titulo"><span class="ej-n">{num}</span><span class="ej-emo">{emo}</span>'
               f'<span class="txt-flex"> {enun}</span></div>')
    else:
        cab = (f'<div class="pregunta-enunciado"><span class="num">{num}.</span><span class="ej-emo">{emo}</span>'
               f'<span class="txt-flex"> {enun}</span></div>')
    return (f'<div class="ej-blq"><div class="mz"><div class="ej-block"><div class="ej-enunciado">{cab}</div>'
            f'{cuerpo}</div></div></div>')


def rodea_fila(pal, ops, buena=None):
    cuerpo = ' '.join(op_ok(o) if o == buena else op(o) for o in ops)
    return fila(f'<b>{pal}</b> → {cuerpo}', ';line-height:2.1')


# ───────────────────────── 6º · Análisis SN+SV ─────────────────────────
R_SN = '6/lengua/analisis-sintactico-sn-sv/'


def sn_f2(n):
    rel = R_SN + 'ficha-2.html'
    # 1) SN sujeto y estructura
    filas = [('Mi abuela cocina muy bien.', 'DET + N'),
             ('Pedro juega al tenis.', 'N'),
             ('Aquellas casas blancas son nuevas.', 'DET + N + ADY'),
             ('Peces dorados nadan en la pecera.', 'N + ADY')]
    nuevo(rel, 'Los pájaros pequeños', 'Mi abuela', 'Pedro', 'Aquellas casas', 'Peces dorados')
    unicos([f[1] for f in filas])
    t1 = tabla(['Oración', 'SN sujeto', 'Estructura'],
               ['Los pájaros pequeños cantan.', 'Los pájaros pequeños', 'DET + N + ADY'],
               [(o, '', '') for o, _ in filas], [None, 190, 150])
    e1 = ejercicio(n, '🔍', 'Escribe el <strong>SN sujeto</strong> de cada oración y su <strong>estructura</strong>:', t1)
    # 2) ordenar palabras DET + N + ADY
    items = [('antiguo · castillo · el', 'el castillo antiguo'),
             ('nueva · bicicleta · una', 'una bicicleta nueva'),
             ('pequeños · estos · perros', 'estos perros pequeños')]
    nuevo(rel, 'la puerta verde', *[r for _, r in items])
    for desord, r in items:
        assert sorted(desord.split(' · ')) == sorted(r.split())
    t2 = tabla(['Palabras', 'SN ordenado (DET + N + ADY)', 'Núcleo'],
               ['verde · puerta · la', 'la puerta verde', 'puerta'],
               [(d, '', '') for d, _ in items], [None, 230, 110])
    e2 = ejercicio(n + 1, '🧩', 'Ordena las palabras para formar un SN <strong>DET + N + ADY</strong> y escribe su núcleo:', t2)
    return e1 + e2


def sn_f4(n):
    rel = R_SN + 'ficha-4.html'
    items = [('unas gafas oscuras', 'oscuras', 'adjetivo'),
             ('la taza de café', 'de café', 'SPrep'),
             ('mi prima Ana', 'Ana', 'sustantivo')]

    nuevo(rel, 'la casa de piedra', *[i[0] for i in items])
    t1 = tabla(['SN', 'Adyacente', 'Tipo de ADY'], ['la casa de piedra', 'de piedra', 'SPrep'],
               [(s, '', '') for s, _, _ in items], [None, 170, 170])
    e1 = ejercicio(n, '🔍', 'Escribe el <strong>adyacente</strong> de cada SN y di de qué tipo es (adjetivo, SPrep u otro sustantivo):', t1)
    items2 = [('vuestro perro grande', 'vuestro', 'posesivo'),
              ('cinco lápices de colores', 'cinco', 'numeral')]

    nuevo(rel, 'unos zapatos nuevos', *[i[0] for i in items2])
    unicos([i[2] for i in items2])
    t2 = tabla(['SN', 'Determinante', 'Tipo'], ['unos zapatos nuevos', 'unos', 'artículo'],
               [(s, '', '') for s, _, _ in items2], [None, 160, 170])
    e2 = ejercicio(n + 1, '🧩', 'Escribe el <strong>determinante</strong> de cada SN y su tipo:', t2)
    return e1 + e2


def sn_f9(n):
    rel = R_SN + 'ficha-9.html'
    items = [('Escribimos una carta.', 'escribimos', '1ª pl', '(Nosotros)'),
             ('Pintáis la valla.', 'pintáis', '2ª pl', '(Vosotros)'),
             ('Saltan a la comba.', 'saltan', '3ª pl', '(Ellos / Ellas)')]

    nuevo(rel, 'Bailaste', *[i[0] for i in items])
    t1 = tabla(['Oración', 'Verbo', 'Persona', 'Sujeto omitido'],
               ['Bailaste en la fiesta.', 'bailaste', '2ª sg', '(Tú)'],
               [(o, '', '', '') for o, *_ in items], [None, 120, 90, 150])
    e1 = ejercicio(n, '🔍', 'Escribe el verbo, su <strong>persona</strong> y el <strong>sujeto omitido</strong>:', t1)
    pedidos = [('(Yo)', 'cantar'), ('(Vosotros)', 'comer'), ('(Ella)', 'dormir')]
    nuevo(rel, 'Juegan en el patio')
    cuerpo = mira(fila(f'<b>(Ellos)</b> + jugar → {ok("Juegan en el patio.")}'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) <b>{s}</b> + {v} →') + renglon(26) for i, (s, v) in enumerate(pedidos))
    e2 = ejercicio(n + 1, '🧩', 'Escribe una oración con el verbo en la persona indicada, <strong>sin escribir el sujeto</strong>:', cuerpo)
    return e1 + e2


# ───────────────────────── 6º · Intención del autor ─────────────────────────
def subtexto_l10(n):
    rel = '6/lengua/intencion-autor-subtexto/lectura-10.html'
    t = texto(rel)
    for frase in ['cerró la mochila con un golpe seco', 'sin levantar la vista',
                  'cuando todo iba bien y nada iba bien al mismo tiempo', 'mañana empezaba el curso',
                  'otra reunión más con la tutora, otra promesa de la profe, y al final lo mismo de siempre',
                  'para qué.', 'lo había decidido durante el verano']:
        assert frase in t, frase
    t1 = tabla(['Detalle del texto', 'Lo que sugiere (subtexto)'],
               ['«Mateo cerró la mochila con un golpe seco.»', 'Está disgustado porque mañana vuelve a clase y no quiere ir.'],
               [('«Él se sentó a la mesa sin levantar la vista.»', ''),
                ('La voz de la madre «cuando todo iba bien y nada iba bien al mismo tiempo».', '')], [260, 330])
    e1 = ejercicio(n, '🔍', 'Explica qué sugiere cada <strong>detalle</strong> del texto, aunque no lo diga directamente:', t1)
    cuerpo = mira(fila('¿Qué frase dice cuándo empieza el curso? → ' + ok('«Mañana empezaba el curso.»')))
    cuerpo += fila('¿Qué frases explican <b>por qué</b> Mateo ha decidido no contarle nada a su madre este año? <b>Cópialas.</b>') + renglon() + renglon()
    e2 = ejercicio(n + 1, '🧩', 'Busca en el texto lo que responde a la pregunta y <strong>cópialo</strong>:', cuerpo)
    return e1 + e2


# ───────────────────────── 6º · Léxico: cultismos y prefijos ─────────────────────────
R_LX = '6/lengua/lexico-cultismos-prefijos/'


def lx_f1(n):
    rel = R_LX + 'ficha-1.html'
    items = [('pleno', 'lleno'), ('dígito', 'dedo'), ('vital', 'vida')]
    nuevo(rel, 'paterno', 'pleno', 'dígito', 'vital')
    unicos([p for _, p in items])
    t1 = tabla(['Cultismo', 'Palabra patrimonial'], ['paterno', 'padre'], [(c_, '') for c_, _ in items], [None, 220])
    e1 = ejercicio(n, '🔍', 'Escribe la <strong>palabra patrimonial</strong> que forma pareja con cada cultismo:', t1)
    frases = [('noche / nocturno', 'El búho es un ave ___.', 'nocturna'),
              ('mano / manual', 'Me lavo las ___ antes de comer.', 'manos'),
              ('luna / lunar', 'Los astronautas pisaron la superficie ___.', 'lunar')]
    nuevo(rel, 'placas solares', 'nocturn', 'manual', 'lunar')
    cuerpo = mira(fila('(sol / solar) Las placas ' + ok('solares') + ' dan electricidad.'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) ({p}) ' + f.replace('___', hueco(140)), ';line-height:2')
                      for i, (p, f, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '🧩', 'Completa cada oración con la palabra adecuada de la pareja (patrimonial o cultismo):', cuerpo)
    return e1 + e2


def lx_f2(n):
    rel = R_LX + 'ficha-2.html'
    items = [('digitum', 'dedo', None, 'dígito'), ('clavem', None, 'clave', 'llave'),
             ('operam', 'obra', None, 'ópera')]
    nuevo(rel, 'plenum', 'digitum', 'clavem', 'operam', 'calidum', 'dígito', 'llave', 'ópera', 'caldo', 'cálido')
    banco = sorted(r for *_, r in items)
    t1 = tabla(['Palabra latina', 'Patrimonial', 'Cultismo'], ['plenum', 'lleno', 'pleno'],
               [(la, p or '', c_ or '') for la, p, c_, _ in items], [None, 170, 170])
    e1 = ejercicio(n, '🔍', 'Completa cada doblete con una palabra del recuadro: <strong>' + ' · '.join(banco) + '</strong>', t1)
    nuevo(rel, 'nocturn', 'lleno')
    cuerpo = mira(fila('<b>noche / nocturno</b> → ' + ok('Esta noche hay tormenta.') + ' · '
                       + ok('El búho es un ave nocturna.')))
    cuerpo += fila('<b>lleno</b>:') + renglon(22) + fila('<b>pleno</b>:') + renglon(22)
    e2 = ejercicio(n + 1, '🧩', 'Escribe una oración con cada palabra de la pareja <b>lleno / pleno</b>: una de uso cotidiano y otra culta:', cuerpo)
    return e1 + e2


def lx_f3(n):
    rel = R_LX + 'ficha-3.html'
    items = [('la huella <b>del dedo</b>', 'digital'), ('la temperatura <b>del cuerpo</b>', 'corporal'),
             ('el agua <b>de lluvia</b>', 'pluvial'), ('el amor <b>de padre</b>', 'paterno')]
    nuevo(rel, 'nocturno', 'digital', 'corporal', 'pluvial', 'paterno', 'huella', 'temperatura', 'paseo')
    banco = sorted(c_ for _, c_ in items)
    cuerpo = mira(fila('un paseo <b>de noche</b> → un paseo ' + ok('nocturno')))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {e} → {hueco(200)}', ';line-height:1.8') for i, (e, _) in enumerate(items))
    e1 = ejercicio(n, '🔍', 'Cambia lo destacado por el <strong>cultismo</strong> del doblete. Usa: <strong>'
                   + ' · '.join(banco) + '</strong>', cuerpo)
    fr = [('Mallorca es una <b>isla</b> preciosa.', 'P', 'insular'),
          ('El agua es <b>vital</b> para las plantas.', 'C', 'vida'),
          ('Me rompí un <b>hueso</b> del brazo.', 'P', 'óseo')]
    nuevo(rel, 'mensual', 'isla', 'vital', 'hueso', 'óseo', 'insular')
    cuerpo = mira(fila('Pagamos una cuota <b>mensual</b>. → ' + ok('C') + ' · pareja: ' + ok('mes')))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {f} → {hueco(60)} · pareja: {hueco(140)}', ';line-height:2')
                      for i, (f, _, _) in enumerate(fr))
    e2 = ejercicio(n + 1, '🧩', 'Indica si la palabra en negrita es patrimonial (P) o cultismo (C) y escribe su pareja '
                   '(<strong>insular · vida · óseo</strong>):', cuerpo)
    return e1 + e2


def lx_f4(n):
    rel = R_LX + 'ficha-4.html'
    items = [('Copia de un papel que hace una máquina con luz', 'foto-', 'fotocopia'),
             ('Avión que puede posarse en el agua', 'hidro-', 'hidroavión'),
             ('Trabajo que se hace a distancia, desde casa', 'tele-', 'teletrabajo')]
    nuevo(rel, 'geólogo', *[w for *_, w in items])
    for d, p, w in items:
        assert w.startswith(p[:-1])
    t1 = tabla(['Definición', 'Prefijo', 'Palabra'], ['Persona que estudia la Tierra', 'geo-', 'geólogo'],
               [(d, p, '') for d, p, _ in items], [None, 80, 190])
    e1 = ejercicio(n, '🔍', 'Escribe la palabra que corresponde a cada definición:', t1)
    grupos = [(['teléfono', 'telaraña', 'telescopio'], 'telaraña'),
              (['biografía', 'bicicleta', 'biólogo'], 'bicicleta'),
              (['hidrografía', 'hierro', 'hidratación'], 'hierro')]
    for g, intr in grupos:
        assert intr in g
    cuerpo = mira(fila(' '.join(op_ok(w) if w == 'gemelo' else op(w) for w in ['geología', 'gemelo', 'geometría'])
                       + ' → <b>gemelo</b> no lleva <b>geo-</b> (tierra)', ';line-height:2.1'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) ' + ' '.join(op(w) for w in g), ';line-height:2.1')
                      for i, (g, _) in enumerate(grupos))
    e2 = ejercicio(n + 1, '🧩', 'Rodea en cada grupo la palabra que <strong>no lleva</strong> el prefijo griego:', cuerpo)
    return e1 + e2


def lx_f5(n):
    rel = R_LX + 'ficha-5.html'
    items = [('___ondas (ondas muy pequeñas)', 'microondas'),
             ('___arrugas (crema contra las arrugas)', 'antiarrugas'),
             ('___servicio (cada uno se sirve a sí mismo)', 'autoservicio'),
             ('___sensible (que siente demasiado)', 'hipersensible')]
    nuevo(rel, 'autoadhesivo', *[w for _, w in items])
    cuerpo = mira(fila(ok('auto') + 'adhesivo (que se pega solo) → ' + ok('autoadhesivo')))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {d.replace("___", hueco(70))} → {hueco(170)}', ';line-height:2')
                      for i, (d, _) in enumerate(items))
    e1 = ejercicio(n, '🔍', 'Escribe el prefijo que falta (hiper-, hipo-, anti-, auto-, micro-) y la palabra completa:', cuerpo)
    frases = [('La cantante firmó un ___ a cada fan.', 'autógrafo'),
              ('Le dieron un ___ contra el veneno de la serpiente.', 'antídoto')]
    nuevo(rel, 'microchip', *[w for _, w in frases])
    cuerpo = mira(fila('El veterinario le puso un ' + ok('microchip') + ' al perro para identificarlo.'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) ' + f.replace('___', hueco(170)), ';line-height:2')
                      for i, (f, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '🧩', 'Completa con una palabra del recuadro: <strong>'
                   + ' · '.join(sorted(w for _, w in frases)) + '</strong>', cuerpo)
    return e1 + e2


def lx_f6(n):
    rel = R_LX + 'ficha-6.html'
    items = [('Autobús que va de una ciudad a otra', 'interurbano'),
             ('Héroe con poderes por encima de lo normal', 'superhéroe'),
             ('Trazar una raya por debajo de una palabra', 'subrayar'),
             ('Sonidos tan agudos que están más allá de lo que oímos', 'ultrasonidos')]
    nuevo(rel, 'subdirector', *[w for _, w in items])
    t1 = tabla(['Definición', 'Palabra'], ['Persona que está por debajo del director', 'subdirector'],
               [(d, '') for d, _ in items], [None, 200])
    e1 = ejercicio(n, '🔍', 'Escribe la palabra con prefijo latino que corresponde a cada definición:', t1)
    fr = [('Hicimos un viaje <b>intercontinental</b> en avión.', 'inter-', 'entre'),
          ('Superpón las dos hojas para calcar el dibujo.', 'super-', 'encima'),
          ('Me han regalado un móvil <b>ultrafino</b>.', 'ultra-', 'más allá')]
    nuevo(rel, 'subacuático', 'intercontinental', 'superpón', 'ultrafino')
    fr[1] = ('<b>Superpón</b> las dos hojas para calcar el dibujo.', 'super-', 'encima')
    cuerpo = mira(fila('El buzo llevaba un traje <b>subacuático</b>. → prefijo ' + ok('sub-') + ' · significa ' + ok('debajo')))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {f} → prefijo {hueco(80)} · significa {hueco(130)}', ';line-height:2')
                      for i, (f, _, _) in enumerate(fr))
    e2 = ejercicio(n + 1, '🧩', 'Escribe el prefijo latino de la palabra en negrita y su significado:', cuerpo)
    return e1 + e2


def lx_f8(n):
    rel = R_LX + 'ficha-8.html'
    items = [('ludo', 'lugar donde se guardan juguetes', 'ludoteca'),
             ('zoo', 'estudio de los animales', 'zoología'),
             ('cali', 'escritura con letra bonita', 'caligrafía')]
    nuevo(rel, 'cronómetro', *[w for *_, w in items])
    t1 = tabla(['Inicio', 'Pista', 'Palabra completa'], ['crono', 'aparato que mide el tiempo', 'cronómetro'],
               [(i, p, '') for i, p, _ in items], [None, None, 190])
    e1 = ejercicio(n, '🔍', 'Añade la raíz final adecuada (-logía, -grafía, -metro, -teca) y escribe la palabra:', t1)
    frases = [('Me rompí el brazo y el médico me hizo una ___.', 'radiografía'),
              ('Gritó tanto en el partido que al día siguiente tenía ___: no le salía la voz.', 'afonía'),
              ('El Museo del Prado es una famosa ___, un lugar donde se guardan cuadros.', 'pinacoteca')]
    nuevo(rel, 'pluviómetro', *[w for _, w in frases])
    cuerpo = mira(fila('Para medir la lluvia que cae se usa un ' + ok('pluviómetro') + '.'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) ' + f.replace('___', hueco(160)), ';line-height:2')
                      for i, (f, _) in enumerate(frases))
    e2 = ejercicio(n + 1, '🧩', 'Completa con una palabra del recuadro: <strong>'
                   + ' · '.join(sorted(w for _, w in frases)) + '</strong>', cuerpo)
    return e1 + e2


def lx_f9(n):
    rel = R_LX + 'ficha-9.html'
    items = ['fotómetro', 'autodefensa', 'microcirugía', 'sismología']
    nuevo(rel, 'fonoteca', *items)
    t1 = tabla(['Palabra', 'Piezas', 'Significado'],
               ['fonoteca', 'fono (sonido) + teca (lugar)', 'lugar donde se guardan grabaciones'],
               [(w, '', '') for w in items], [None, 210, 250])
    e1 = ejercicio(n, '🔍', 'Descompón cada palabra en sus piezas y deduce su <strong>significado</strong>:', t1)
    piezas = ['<b>-metro</b> (medida)', '<b>geo-</b> (tierra)', '<b>-teca</b> (lugar donde se guarda)']
    nuevo(rel, 'autorretrato', 'autoservicio')
    cuerpo = mira(fila('<b>auto-</b> (uno mismo) → ' + ok('autorretrato') + ' · ' + ok('autoservicio')))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {p} → {hueco(170)} · {hueco(170)}', ';line-height:2')
                      for i, p in enumerate(piezas))
    e2 = ejercicio(n + 1, '🧩', 'Escribe <strong>dos palabras</strong> que lleven cada pieza:', cuerpo)
    return e1 + e2


# ───────────────────────── 6º · Coordinadas ─────────────────────────
def coord_f1(n):
    rel = '6/lengua/oracion-compuesta-coordinadas/ficha-1.html'
    items = [('Mi gata duerme en el sofá.', 'duerme', '—', 'simple'),
             ('Quería salir, pero llovía.', 'quería, llovía', 'pero', 'compuesta'),
             ('¿Vienes al cine o te quedas en casa?', 'vienes, quedas', 'o', 'compuesta'),
             ('Mi hermano llegó corriendo a casa.', 'llegó', '—', 'simple')]
    nuevo(rel, 'Pablo friega', *[i[0] for i in items])
    t1 = tabla(['Oración', 'Verbos conjugados', 'Nexo', 'Simple / compuesta'],
               ['Pablo friega los platos y Ana los seca.', 'friega, seca', 'y', 'compuesta'],
               [(o, '', '', '') for o, *_ in items], [None, 150, 60, 130])
    e1 = ejercicio(n, '🔍', 'Escribe los verbos conjugados y el nexo, y di si la oración es <strong>simple</strong> o <strong>compuesta</strong>:', t1)
    fr = ['Ayer fuimos al cine, pero no había entradas.',
          'Puedes leer un cuento o puedes ver una película.',
          'El tren salió puntual y llegó a las diez.']
    nuevo(rel, 'Marta estudia', *fr)
    cuerpo = mira(fila('Marta estudia historia <b style="color:#2e7d4f">/</b> ' + op_ok('y') + ' su hermano juega al fútbol.', ';line-height:2.1'))
    cuerpo += ''.join(fila(f'{chr(97 + i)}) {f}', ';line-height:2.1') for i, f in enumerate(fr))
    e2 = ejercicio(n + 1, '🧩', 'Separa las dos proposiciones con una barra ( / ) y rodea el <strong>nexo</strong>:', cuerpo)
    return e1 + e2


# ───────────────────────── 3º · Tipos textuales ─────────────────────────
R_TT = '3/lengua/tipos-textuales/'


def tt_f1(n):
    rel = R_TT + 'ficha-1.html'
    n = 4   # la ficha numera sus ejercicios 1-3 con círculo; los «N.» son de los ítems del 3
    items = [('El león tiene una melena larga y dorada.', 'descriptivo'),
             ('—Hola, ¿cómo estás? —Muy bien, gracias.', 'dialogado'),
             ('Había una vez un dragón que tenía miedo del fuego.', 'narrativo'),
             ('La Tierra tarda un año en dar una vuelta al Sol.', 'expositivo')]
    nuevo(rel, 'Mezcla la harina', 'melena', 'dragón', 'Hola, ¿cómo', 'tarda un año')
    unicos([t for _, t in items] + ['instructivo'])
    t1 = tabla(['Frase', 'Tipo de texto'], ['Mezcla la harina con dos huevos.', 'instructivo'],
               [(f, '') for f, _ in items], [None, 170])
    e1 = ej3(n, '🧩', 'Lee cada frase y escribe qué tipo de texto es.', t1, ficha=True)
    cuerpo = mira(fila('<b>Instructivo</b> → ' + ok('Lava la fruta antes de comerla.')))
    cuerpo += fila('a) <b>Descriptivo</b> →') + renglon(26) + fila('b) <b>Narrativo</b> →') + renglon(26)
    e2 = ej3(n + 1, '✍️', 'Escribe una frase de cada tipo de texto.', cuerpo, ficha=True)
    return e1 + e2


def tt_desc(n):
    rel = R_TT + 'lectura-descriptivo.html'
    t = texto(rel)
    for w in ['sociables', 'larguísimas', 'flexible', 'graznido de un pato', 'curvado hacia abajo']:
        assert w in t, w
    cuerpo = mira(rodea_fila('«sociables»', ['les gusta estar juntos', 'son muy grandes', 'vuelan alto'],
                             'les gusta estar juntos'))
    cuerpo += rodea_fila('a) «larguísimas»', ['muy cortas', 'muy largas', 'muy gordas'])
    cuerpo += rodea_fila('b) «flexible»', ['se dobla con facilidad', 'es muy duro', 'es de color rojo'])
    e1 = ej3(n, '🔤', '¿Qué significa cada palabra en el texto? Rodea la opción correcta.', cuerpo)
    fr = [('Los flamencos viven solos.', 'F'), ('Su pico está curvado hacia abajo.', 'V'),
          ('Hacen sonidos parecidos a los de un pato.', 'V'), ('Tienen las patas muy cortas.', 'F')]
    t1 = tabla(['Frase', 'V o F'], ['El flamenco tiene el cuello muy flexible.', 'V'], [(f, '') for f, _ in fr], [None, 90])
    e2 = ej3(n + 1, '✅', 'Escribe <b>V</b> si es verdadero o <b>F</b> si es falso.', t1)
    return e1 + e2


def tt_dial(n):
    rel = R_TT + 'lectura-dialogado.html'
    t = texto(rel)
    citas = [('¡Eso es verdad!', 'Laura'), ('¡Me parece genial!', 'Laura'),
             ('Hay muchísimas cosas interesantes', 'Iván'),
             ('¿has pensado ya sobre qué hacemos el trabajo de clase?', 'Iván')]
    for q, _ in citas + [('¿Y tú?', '')]:
        assert q.lower() in t, q
    t1 = tabla(['Lo que se dice', '¿Quién lo dice?'], ['«¿Y tú?»', 'Laura'],
               [(f'«{q[0] + q[1].upper() + q[2:] if q[0] == "¿" else q}»', '') for q, _ in citas], [None, 150])
    e1 = ej3(n, '🗣️', '¿Quién lo dice? Escribe <b>Laura</b> o <b>Iván</b>.', t1)
    for w in ['exclamó', 'propuso', 'aceptó', 'confirmó']:
        assert w in t, w
    cuerpo = mira(rodea_fila('«exclamó»', ['dijo con fuerza', 'dijo muy bajito', 'se calló'], 'dijo con fuerza'))
    cuerpo += rodea_fila('a) «propuso»', ['dio una idea', 'se enfadó', 'se fue'])
    cuerpo += rodea_fila('b) «aceptó»', ['dijo que sí', 'dijo que no', 'preguntó'])
    e2 = ej3(n + 1, '🔤', '¿Qué significa cada palabra? Rodea la opción correcta.', cuerpo)
    return e1 + e2


def tt_expo(n):
    rel = R_TT + 'lectura-expositivo.html'
    t = texto(rel)
    for w in ['cenizas', 'extintos', 'japón', 'se separan o chocan', 'fértiles', 'emergen', 'abundan']:
        assert w in t, w
    fr = [('Los volcanes extintos pueden entrar en erupción.', 'F'),
          ('En Japón hay volcanes.', 'V'),
          ('Hay volcanes donde las placas de la Tierra chocan.', 'V'),
          ('Un volcán activo nunca volverá a entrar en erupción.', 'F')]
    t1 = tabla(['Frase', 'V o F'], ['De un volcán salen cenizas.', 'V'], [(f, '') for f, _ in fr], [None, 90])
    e1 = ej3(n, '✅', 'Escribe <b>V</b> si es verdadero o <b>F</b> si es falso.', t1)
    cuerpo = mira(rodea_fila('«abertura»', ['agujero', 'montaña', 'fuego'], 'agujero'))
    cuerpo += rodea_fila('a) «fértiles»', ['buenos para las plantas', 'muy secos', 'muy fríos'])
    cuerpo += rodea_fila('b) «emergen»', ['salen fuera', 'se esconden', 'se rompen'])
    cuerpo += rodea_fila('c) «abundan»', ['hay muchos', 'hay pocos', 'no hay'])
    e2 = ej3(n + 1, '🔤', '¿Qué significa cada palabra en el texto? Rodea la opción correcta.', cuerpo)
    return e1 + e2


def tt_inst(n):
    rel = R_TT + 'lectura-instructivo.html'
    t = texto(rel)
    for w in ['llena la maceta', 'haz un pequeño hoyo', 'coloca la semilla', 'riega con un chorrito', 'pon la maceta']:
        assert w in t, w
    t1 = tabla(['Paso', '¿Qué hay que hacer?'], ['1', 'Llenar la maceta con tierra.'],
               [(str(i), '') for i in range(2, 6)], [60, 420]).replace('height:26px', 'height:36px')
    e1 = ej3(n, '🔢', 'Escribe qué hay que hacer en cada paso.', t1)
    fr = [('La semilla se deja encima de la tierra, sin taparla.', 'F'),
          ('Hay que echar mucha agua hasta empapar la tierra.', 'F'),
          ('Los primeros brotes salen en pocos días.', 'V')]
    t2 = tabla(['Frase', 'V o F'], ['La maceta tiene que ser pequeña.', 'V'], [(f, '') for f, _ in fr], [None, 90])
    e2 = ej3(n + 1, '✅', 'Escribe <b>V</b> si es verdadero o <b>F</b> si es falso.', t2)
    return e1 + e2


def tt_narr(n):
    rel = R_TT + 'lectura-narrativo.html'
    t = texto(rel)
    for w in ['escuchó un crujido', 'se arrodilló despacio', 'rozarle la zapatilla', 'sonrisa enorme', 'corazón latiendo']:
        assert w in t, w
    orden = ['Carlos entra en el bosque con su linterna.', 'Escucha un crujido entre los arbustos.',
             'Se arrodilla y espera sin moverse.', 'El animal le roza la zapatilla.', 'Vuelve a casa con una sonrisa.']
    mostrar = [orden[0], orden[3], orden[1], orden[4], orden[2]]
    t1 = '<table class="x56-tab" style="width:100%"><tr><th>Nº</th><th>Lo que pasa</th></tr>'
    for f in mostrar:
        cls = ' class="ok"' if f == orden[0] else ''
        t1 += f'<tr{cls}><td style="min-width:60px">{"1" if f == orden[0] else ""}</td><td style="text-align:left">{f}</td></tr>'
    t1 += '</table>'
    e1 = ej3(n, '🔢', 'Ordena lo que pasa en el cuento. Escribe 2, 3, 4 y 5.', t1)
    cuerpo = mira(rodea_fila('Al oír el crujido, Carlos está…', ['nervioso', 'aburrido', 'dormido'], 'nervioso'))
    cuerpo += rodea_fila('a) Al volver a casa, Carlos está…', ['triste', 'contento', 'enfadado'])
    cuerpo += rodea_fila('b) Al principio, el animal está…', ['asustado', 'dormido', 'enfadado'])
    e2 = ej3(n + 1, '😊', '¿Cómo se sienten? Rodea la opción correcta.', cuerpo)
    return e1 + e2


EXTRAS = {
    R_SN + 'ficha-2.html': sn_f2,
    R_SN + 'ficha-4.html': sn_f4,
    R_SN + 'ficha-9.html': sn_f9,
    '6/lengua/intencion-autor-subtexto/lectura-10.html': subtexto_l10,
    R_LX + 'ficha-1.html': lx_f1,
    R_LX + 'ficha-2.html': lx_f2,
    R_LX + 'ficha-3.html': lx_f3,
    R_LX + 'ficha-4.html': lx_f4,
    R_LX + 'ficha-5.html': lx_f5,
    R_LX + 'ficha-6.html': lx_f6,
    R_LX + 'ficha-8.html': lx_f8,
    R_LX + 'ficha-9.html': lx_f9,
    '6/lengua/oracion-compuesta-coordinadas/ficha-1.html': coord_f1,
    R_TT + 'ficha-1.html': tt_f1,
    R_TT + 'lectura-descriptivo.html': tt_desc,
    R_TT + 'lectura-dialogado.html': tt_dial,
    R_TT + 'lectura-expositivo.html': tt_expo,
    R_TT + 'lectura-instructivo.html': tt_inst,
    R_TT + 'lectura-narrativo.html': tt_narr,
}
