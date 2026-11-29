"""Ejercicios nuevos para la última página: 5º Lengua (lote K6) · hecho y opinión, lectura crítica,
inferencias, noticia local, frases hechas, predicado verbal, puntuación y tildes diacríticas.

Mismo estilo que extras56.py. Cada ejercicio lleva su modelo resuelto (fila verde o «Mira cómo se hace»)
con datos distintos a los de la ficha y su Recuerda. En las lecturas, toda cita se comprueba con assert
contra el texto de la propia ficha.
"""
import html as _html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import RAIZ, ejercicio, mira  # noqa: E402

VERDE = '#2e7d4f'


# ───────────── ayudantes propios ─────────────
def ren(h=30):
    return f'<div class="x56-l" style="display:block;width:100%;height:{h}px;margin:8px 0"></div>'


def ok(x):
    return f'<b style="color:{VERDE}">{x}</b>'


def fila(txt):
    return f'<div class="x56-fila" style="font-size:16.5px">{txt}</div>'


def tabla(cab, modelo, filas, anchos, alto=34):
    """Tabla de ancho completo; primera columna a la izquierda. modelo = fila verde resuelta."""
    def td(x, i):
        st = f'padding:5px 10px;height:{alto}px;' + ('text-align:left;' if i == 0 else '')
        if anchos[i]:
            st += f'width:{anchos[i]};'
        return f'<td style="{st}">{x}</td>'
    h = '<tr>' + ''.join(f'<th style="padding:5px 10px">{x}</th>' for x in cab) + '</tr>'
    o = '<tr class="ok">' + ''.join(td(x, i) for i, x in enumerate(modelo)) + '</tr>'
    r = ''.join('<tr>' + ''.join(td(x, i) for i, x in enumerate(f)) + '</tr>' for f in filas)
    return f'<table class="x56-tab" style="width:100%;font-size:15.5px">{h}{o}{r}</table>'


_cache = {}


def texto(rel):
    """Texto de la lectura (lo que hay antes de «— Texto de N palabras —»), sin etiquetas."""
    if rel not in _cache:
        s = (RAIZ / rel).read_text()
        s = re.sub(r'<(style|script|head)[^>]*>.*?</\1>', '', s, flags=re.S)
        s = re.sub(r'<[^>]+>', ' ', s)
        s = _html.unescape(s)
        s = re.sub(r'\s+', ' ', s)
        i = s.find('Texto de ')
        assert i > 0, rel
        _cache[rel] = s[:i]
    return _cache[rel]


def en_texto(rel, *citas):
    t = texto(rel)
    for c_ in citas:
        assert c_ in t, (rel, c_)


def ficha_txt(rel):
    from extras56 import quitar
    s = (RAIZ / rel).read_text()
    if 'id="extras56"' in s:
        s = quitar(s)
    s = re.sub(r'<(style|script|head)[^>]*>.*?</\1>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', _html.unescape(s))


def no_en_ficha(rel, *frases):
    """Los ítems nuevos y el modelo no pueden estar ya en la ficha (ni en su Recuerda)."""
    t = ficha_txt(rel).lower()
    for f in frases:
        assert f.lower() not in t, (rel, f)


# ───────────── lecturas: dos plantillas ─────────────
def vocab(rel, n, emo, modelo, items):
    """Vocabulario en contexto. modelo = (palabra, significado); items = palabras. Todas literales."""
    en_texto(rel, modelo[0], *items)
    for w in items:
        assert w != modelo[0]
    return ejercicio(n, emo, '¿Qué significan en el texto estas palabras? Vuelve a leer la frase donde aparecen. '
                     'La primera fila es el modelo:',
                     tabla(['En el texto', 'Qué significa'],
                           [f'«{modelo[0]}»', modelo[1]],
                           [[f'«{w}»', ''] for w in items], [None, '62%'], 38))


def datos(rel, n, emo, enun, modelo, items):
    """Preguntas que se contestan con un dato del texto. modelo = (pregunta, respuesta, cita);
    items = [(pregunta, cita literal que contiene la respuesta)]."""
    en_texto(rel, modelo[2], *[c_ for _, c_ in items])
    return ejercicio(n, emo, enun,
                     tabla(['Pregunta', 'Respuesta (búscala en el texto)'],
                           [modelo[0], modelo[1]],
                           [[q, ''] for q, _ in items], [None, '52%'], 38))


# ───────────── Hecho vs opinión ─────────────
L = '5/lengua/hecho-vs-opinion/'


def hv3(n):
    r = L + 'lectura-3.html'
    a = vocab(r, n, '📚', ('espectadores', 'Personas que van a ver el partido.'),
              ['recortó distancias', 'sentenció', 'prometedor'])
    b = datos(r, n + 1, '🔎', 'Contesta con un <strong>dato</strong> del texto (los datos son hechos):',
              ('¿Quién marcó el primer gol?', 'Hugo Rincón.', 'obra de Hugo Rincón'),
              [('¿En qué estadio se jugó el partido?', 'La Rosaleda'),
               ('¿En qué minuto marcó el Granada?', 'en el minuto 56'),
               ('¿Quién marcó el tercer gol del Málaga?', 'Yáñez sentenció')])
    return a + b


def hv4(n):
    r = L + 'lectura-4.html'
    a = vocab(r, n, '📚', ('cazos', 'Recipientes de cocina con mango para calentar o cocinar.'),
              ['receta original', 'textura', 'cremosa'])
    b = datos(r, n + 1, '🔎', 'Contesta con un <strong>dato</strong> del texto (los datos son hechos):',
              ('¿De quién era la receta original?', 'De la madre de la abuela.', 'venía de su madre'),
              [('¿Cuánto tiempo tarda la abuela en hacerlas?', 'una hora y media'),
               ('¿En qué aceite las fríe?', 'aceite de oliva'),
               ('¿Cuántas personas son en la familia?', 'somos seis')])
    return a + b


def hv5(n):
    r = L + 'lectura-5.html'
    a = vocab(r, n, '📚', ('avenida', 'Calle ancha e importante de una ciudad.'),
              ['inauguró', 'tramo', 'Atentamente'])
    b = datos(r, n + 1, '🔎', 'Contesta con un <strong>dato</strong> de la carta:',
              ('¿En qué avenida está el carril bici?', 'En la avenida del Sol.', 'avenida del Sol'),
              [('¿A quién va dirigida la carta?', 'Estimado director'),
               ('¿Quién la firma?', 'María, alumna de 6º Primaria'),
               ('¿Para qué dice María que les sirve el carril?', 'ir al instituto sin miedo a los coches')])
    return a + b


def hv7(n):
    r = L + 'lectura-7.html'
    a = vocab(r, n, '📚', ('apasionante', 'Que emociona e interesa mucho.'),
              ['comarca', 'pasarela', 'desfiladero'])
    b = datos(r, n + 1, '🔎', 'Contesta con un <strong>dato</strong> de la crónica:',
              ('¿Cómo se llama el guía?', 'Antonio.', 'El guía, Antonio'),
              [('¿Qué día de la semana fue la excursión?', 'El pasado martes'),
               ('¿A qué hora llegaron al Caminito del Rey?', 'llegamos a las 10:00'),
               ('¿Dónde comieron?', 'Comimos en un mirador')])
    return a + b


def hv8(n):
    r = L + 'lectura-8.html'
    a = vocab(r, n, '📚', ('crujientes', 'Que hacen ruido al morderlos.'),
              ['porción', 'rinden', 'precio recomendado'])
    b = datos(r, n + 1, '🔎', 'Contesta con un <strong>dato</strong> del anuncio (lo que sí se puede comprobar):',
              ('¿Qué vitaminas llevan los cereales?', 'B1, B2 y B6.', 'vitaminas B1, B2 y B6'),
              [('¿Qué porcentaje de trigo contienen?', 'un 20% de trigo'),
               ('¿Cuánto cuesta la caja?', '3,75 euros'),
               ('¿En qué país se venden?', 'supermercados de toda España')])
    return a + b


def hv9(n):
    r = L + 'lectura-9.html'
    a = vocab(r, n, '📚', ('prioricen', 'Que elijan primero, que den más importancia.'),
              ['facturó', 'perjudicial', 'cooperativos'])
    b = datos(r, n + 1, '🔎', 'Contesta con lo que dice el texto:',
              ('¿Qué edad tienen los chicos del estudio?', 'Entre 9 y 14 años.', 'entre 9 y 14 años'),
              [('¿Quién hizo el estudio de 2024?', 'Ministerio de Cultura'),
               ('¿Qué reduce jugar más de tres horas seguidas?', 'reduce la concentración'),
               ('¿Qué asignaturas enseñan algunos videojuegos?', 'matemáticas, geografía o historia')])
    return a + b


def hv10(n):
    r = L + 'lectura-10.html'
    a = vocab(r, n, '📚', ('rendimiento académico', 'Los resultados que se consiguen en los estudios.'),
              ['horas lectivas', 'entró en vigor'])
    b = datos(r, n + 1, '🔎', 'Contesta con lo que dice el texto:',
              ('¿Quiénes apoyan cada vez más la medida, según el autor?', 'Cada vez más padres.',
               'cada vez más padres apoyan la medida'),
              [('¿Para qué necesitan el móvil los niños, según el autor?', 'sino para distraerse'),
               ('¿Para qué usan el móvil los chicos, según el autor?', 'para chatear, ver vídeos o jugar')])
    return a + b


# ───────────── Inferencias avanzadas ─────────────
def inf9(n):
    r = '5/lengua/inferencias-avanzadas/lectura-9.html'
    en_texto(r, 'sin levantar la vista del periódico', 'escurriendo agua por todas partes',
             'convertidas en dos esponjas marrones', 'lo miró de arriba abajo')
    a = ejercicio(n, '📚', '¿Qué quieren decir estas expresiones del texto? La primera fila es el modelo:',
                  tabla(['Expresión del texto', 'Qué quiere decir'],
                        ['«sin levantar la vista del periódico»', 'Sin dejar de leer, sin mirar a Diego.'],
                        [['«escurriendo agua por todas partes»', ''],
                         ['«las zapatillas convertidas en dos esponjas marrones»', ''],
                         ['«lo miró de arriba abajo»', '']], [None, '50%'], 38))
    en_texto(r, 'Diego sonrió y se fue silbando', 'mirando las nubes negras',
             'aquello que tantas veces le había oído')
    b = ejercicio(n + 1, '🕵️', 'Contesta <strong>Sí</strong> o <strong>No</strong> y copia la <strong>pista</strong> '
                  'del texto que te lo dice:',
                  tabla(['Pregunta', 'Sí / No', 'Pista del texto'],
                        ['¿Le preocupó a Diego el comentario de su madre?', 'No',
                         '«Diego sonrió y se fue silbando»'],
                        [['¿Sabía la madre que iba a llover?', '', ''],
                         ['¿Era la primera vez que la abuela decía aquella frase?', '', '']],
                        [None, '70px', '42%'], 44))
    return a + b


# ───────────── Lectura crítica ─────────────
C = '5/lengua/lectura-critica/'


def lc1(n):
    r = C + 'lectura-1.html'
    a = vocab(r, n, '📚', ('jornada', 'Día dedicado a una actividad.'),
              ['voluntarios', 'colaboración', 'tablón'])
    b = datos(r, n + 1, '🔎', 'Contesta con un <strong>dato</strong> de la carta del AMPA:',
              ('¿Dónde será la limpieza?', 'En el parque de la Almazara.', 'en el parque de la Almazara'),
              [('¿A qué hora empieza?', 'Empezaremos a las 10:00'),
               ('¿Qué habrá para los voluntarios al terminar?', 'habrá zumos y bocadillos'),
               ('¿Hasta cuándo hay que apuntarse?', 'apuntaos antes del jueves')])
    return a + b


def lc2(n):
    r = C + 'lectura-2.html'
    a = vocab(r, n, '📚', ('eternos', 'Que duran para siempre.'),
              ['vertiginosos', 'adrenalina', 'imbatible'])
    citas = ['tan increíble que se te cortará la respiración', 'La hamburguesa más rica del planeta',
             'Cada minuto en AquaExtreme es una aventura de película', 'quédate en casa aburrido para siempre']
    en_texto(r, 'Una experiencia inolvidable que cambiará tu vida para siempre', *citas)
    b = ejercicio(n + 1, '🔎', 'Copia del anuncio la <strong>exageración</strong> que dice cada cosa:',
                  tabla(['Lo que exagera', 'Exageración copiada del anuncio'],
                        ['La experiencia', '«Una experiencia inolvidable que cambiará tu vida para siempre»'],
                        [['El tobogán «Volcán»', ''], ['La hamburguesa', ''],
                         ['Cada minuto en el parque', '']], [None, '66%'], 38))
    return a + b


def lc3(n):
    r = C + 'lectura-3.html'
    items = ['Nadie aprende nada haciéndolos en casa por la tarde.',
             'ninguno se preocupa por el tiempo libre que necesitamos.']
    en_texto(r, 'Yo, por ejemplo, los hago siempre con desgana', *[i.rstrip('.') for i in items])
    a = ejercicio(n, '✏️', 'Copia la <strong>palabra pista</strong> y escribe la frase de forma más justa. '
                  'La primera fila es el modelo:',
                  tabla(['Frase del texto', 'Pista', 'Frase más justa'],
                        ['«Yo, por ejemplo, los hago siempre con desgana.»', 'siempre', 'Yo, a veces, los hago con desgana.'],
                        [[f'«{i}»', '', ''] for i in items], [None, '90px', '40%'], 36))
    en_texto(r, 'los hago siempre con desgana', 'Hablé con mi prima de Madrid',
             'ningún colegio del mundo está haciendo bien las cosas')
    cuerpo = mira(fila('¿Basta con que el autor haga los deberes con desgana para decir que <i>todos</i> los niños '
                       'los odian? → ' + ok('No, porque lo que le pasa a una persona no tiene por qué pasarles a todas.')))
    cuerpo += fila('El autor habló con su prima de Madrid y dice que «ningún colegio del mundo está haciendo bien '
                   'las cosas». ¿Basta con hablar con una prima para saberlo? ¿Por qué?') + ren(30)
    b = ejercicio(n + 1, '🤔', 'Piensa como un lector crítico y razona tu respuesta:', cuerpo)
    return a + b


def lc4(n):
    r = C + 'lectura-4.html'
    en_texto(r, 'despertad', 'desastre', 'drama escolar', 'escándalo')
    a = ejercicio(n, '💬', 'Cambia estas palabras del folleto por otras <strong>más neutras</strong>. '
                  'La primera fila es el modelo:',
                  tabla(['Palabra del folleto', 'Palabra neutra'],
                        ['«despertad»', 'prestad atención'],
                        [['«desastre»', ''], ['«drama escolar»', ''], ['«escándalo»', '']], [None, '55%'], 38))
    b = datos(r, n + 1, '🔎', 'Busca los pocos <strong>datos reales</strong> que da el folleto:',
              ('¿Qué llevan las mochilas, según el folleto?', 'Libros pesados.', 'llena de libros pesados'),
              [('¿Cómo se llama la empresa que escribe el folleto?', 'Nuestra empresa, MochiSafe'),
               ('¿Cuánto cuesta la mochila que vende?', 'por solo 49,99 €'),
               ('¿Dónde se repartió el folleto?', 'repartido en la salida del colegio')])
    return a + b


def lc5(n):
    r = C + 'lectura-5.html'
    a = vocab(r, n, '📚', ('sesión', 'El rato que dedicas a estudiar de una vez.'),
              ['motive', 'deslizan', 'resistentes'])
    veces = texto(r).count('EstudiaFácil')
    assert veces == 3, veces
    b = datos(r, n + 1, '🔎', 'Contesta buscando en el texto:',
              ('¿Cómo son los bolígrafos que recomienda?', 'De gel.', 'bolígrafos EstudiaFácil de gel'),
              [('¿Cuántas veces aparece el nombre de la marca?', 'EstudiaFácil'),
               ('¿Qué tres cosas tienen los cuadernos?', 'rayas suaves, tapas resistentes y vienen con pegatinas'),
               ('¿Qué dice el texto que pasará con tu rincón de estudio?', 'cambiará para siempre')])
    return a + b


def lc10(n):
    r = C + 'lectura-10.html'
    a = vocab(r, n, '📚', ('método', 'Manera ordenada de hacer algo.'),
              ['revelar', 'pack', 'plazas'])
    items = ['es el único capaz de convertir a cualquier niño en un auténtico genio en solo tres semanas',
             'Es una catástrofe educativa sin precedentes',
             'tu hijo perderá su oportunidad única en la vida']
    en_texto(r, 'se quedan atrás para siempre', *items)
    b = ejercicio(n + 1, '✏️', 'Reescribe cada frase del correo como la diría un texto <strong>honesto</strong>, '
                  'sin exagerar ni meter miedo:',
                  tabla(['Frase del correo', 'Cómo la diría un texto honesto'],
                        ['«se quedan atrás para siempre»', 'pueden necesitar algo más de ayuda'],
                        [[f'«{i}»', ''] for i in items], [None, '50%'], 44))
    return a + b


# ───────────── Noticia local ─────────────
def per8(n):
    r = '5/lengua/textos-periodisticos/lectura-8.html'
    a = datos(r, n, '🔎', 'Contesta con un <strong>dato</strong> de la noticia:',
              ('¿Qué colegios participaron?', 'Príncipe Felipe, María Zambrano y Virgen del Carmen.',
               'Príncipe Felipe, María Zambrano y Virgen del Carmen'),
              [('¿Quién organizó la actividad?', 'organizada por el Ayuntamiento'),
               ('¿Cuánto tiempo duró la recogida?', 'en apenas tres horas'),
               ('¿Qué recibió cada niño?', 'una bolsa, unos guantes y un cartel')])
    b = vocab(r, n + 1, '📚', ('colaboración', 'Ayuda de otras personas o grupos.'),
              ['un ejército de chalecos amarillos', 'trimestre', 'municipio'])
    return a + b


# ───────────── Frases hechas y refranes ─────────────
def con8(n):
    r = '5/lengua/connotacion-y-denotacion/ficha-8.html'
    hechas = ['Dar en el clavo', 'Estar hecho polvo', 'No pegar ojo']
    no_en_ficha(r, 'tomar el pelo', *hechas)
    a = ejercicio(n, '💬', 'Escribe qué significa cada <strong>frase hecha</strong>. La primera fila es el modelo:',
                  tabla(['Frase hecha', 'Significado'], ['Tomar el pelo', 'Burlarse de alguien, engañarlo en broma.'],
                        [[h, ''] for h in hechas], [None, '60%'], 36))
    refr = [('Perro ladrador,', 'poco mordedor.'), ('Ojos que no ven,', 'corazón que no siente.')]
    no_en_ficha(r, 'al mal tiempo', *[x + ' ' + y for x, y in refr])
    finales = sorted(y for _, y in refr)
    cuerpo = fila('Finales: ' + ' · '.join(f'<b>«{x}»</b>' for x in finales))
    cuerpo += mira(fila(f'Al mal tiempo, {ok("buena cara.")} → Enseña: {ok("hay que ponerse contento aunque las cosas vayan mal.")}'))
    for i, (x, _) in enumerate(refr):
        cuerpo += fila(f'{"abc"[i]}) {x} {l(w=200)} → Enseña:') + ren(26)
    b = ejercicio(n + 1, '📜', 'Completa cada <strong>refrán</strong> con su final y explica qué enseña:', cuerpo)
    return a + b


# ───────────── Predicado verbal ─────────────
def ora5(n):
    r = '5/lengua/oracion-simple/ficha-5.html'
    ors = [('Mis vecinos', 'pasean al perro por la mañana.'),
           ('Las hojas', 'caen en otoño.')]
    mod = ('La lluvia', 'moja las calles.', 'moja')
    no_en_ficha(r, mod[0] + ' ' + mod[1], *[a + ' ' + b for a, b in ors])
    a = ejercicio(n, '✂️', 'Separa el <strong>sujeto</strong> y el <strong>predicado verbal</strong> y escribe el '
                  '<strong>núcleo</strong>. La primera fila es el modelo:',
                  tabla(['Oración', 'Sujeto', 'Predicado verbal', 'Núcleo'],
                        [f'{mod[0]} {mod[1]}', mod[0], mod[1], mod[2]],
                        [[f'{a} {b}', '', '', ''] for a, b in ors], [None, '120px', '200px', '80px'], 40))
    verbos = [('Mi tía viaja a Roma en verano.', 'viaja', 'viajar'),
              ('Nosotros comimos paella el domingo.', 'comimos', 'comer'),
              ('Tú escribes cuentos muy bonitos.', 'escribes', 'escribir')]
    for o, v, _ in verbos:
        assert v in o.split() or v + '.' in o.split()
    no_en_ficha(r, 'Los alumnos escuchan la explicación', *[o for o, _, _ in verbos])
    b = ejercicio(n + 1, '🔎', 'Escribe el <strong>núcleo</strong> del predicado y su <strong>infinitivo</strong>:',
                  tabla(['Oración', 'Núcleo', 'Infinitivo'],
                        ['Los alumnos escuchan la explicación.', 'escuchan', 'escuchar'],
                        [[o, '', ''] for o, _, _ in verbos], [None, '140px', '140px'], 36))
    return a + b


# ───────────── Panorama de la puntuación ─────────────
def pun1(n):
    r = '5/lengua/puntuacion-avanzada/ficha-1.html'
    hueco = l(w=40)
    items = [(f'Compré lápices{hueco} gomas y una regla.', 'coma'),
             (f'Traje lo necesario{hueco} toalla, gorra y crema.', 'dos puntos'),
             (f'¿A qué hora sale el tren{hueco}', 'cierre de interrogación')]
    no_en_ficha(r, 'Compré lápices', 'Traje lo necesario', 'A qué hora sale el tren', 'Cuánto ha llovido')
    a = ejercicio(n, '✒️', 'Escribe en el hueco el <strong>signo</strong> que falta y su nombre. '
                  'La primera fila es el modelo:',
                  tabla(['Oración', 'Nombre del signo'],
                        [f'¡Cuánto ha llovido{l("!", 40)}', 'cierre de exclamación'],
                        [[o, ''] for o, _ in items], [None, '45%'], 38))
    frases = ['necesito tres cosas papel tijeras y pegamento',
              'Luis dijo vuelvo enseguida']
    no_en_ficha(r, 'has visto mi estuche', *frases)
    cuerpo = mira(fila(f'has visto mi estuche → {ok("¿Has visto mi estuche?")}'))
    for i, f in enumerate(frases):
        cuerpo += fila(f'{"abc"[i]}) {f}') + ren(26)
    b = ejercicio(n + 1, '🔧', 'Escribe cada oración con la <strong>mayúscula</strong> y los <strong>signos</strong> '
                  'que le faltan:', cuerpo)
    return a + b


# ───────────── Tildes diacríticas ─────────────
T = '5/lengua/tildes-diacriticas/'


def completa(rel, n, modelo, items, pares):
    """Tabla «elige con o sin tilde». modelo/items = (frase con ___, par, respuesta)."""
    no_en_ficha(rel, *[f.replace('___ ', '').replace(' ___', '') for f, _, _ in [modelo] + items])
    for f, par, resp in [modelo] + items:
        assert f.count('___') == 1
        assert resp in par.split('/'), (f, resp)
    assert sorted({p for _, p, _ in [modelo] + items}) == sorted(pares)

    def frase(f, par, r=None):
        if r and re.match(r'^[¿¡—]*___', f.split('—')[-1] if f.startswith('—') else f):
            r = r[0].upper() + r[1:]
        return f.replace('___', l(r, 70) if r else l(w=70)) + f' <span style="color:#6f8a78">({par})</span>'
    return ejercicio(n, '✏️', 'Completa con la palabra <strong>con tilde</strong> o <strong>sin tilde</strong>. '
                     'Fíjate en la pareja que va entre paréntesis:',
                     mira(fila(frase(*modelo[:2], modelo[2]))) +
                     ''.join(fila(f'{"abcdefgh"[i]}) ' + frase(f, p)) for i, (f, p, _) in enumerate(items)))


def corrige(rel, n, modelo, items, w=None):
    """Frases con una tilde mal puesta o que falta: se reescribe la frase entera."""
    no_en_ficha(rel, modelo[0], *[a for a, _ in items])
    for mal, bien in [modelo] + items:
        dif = [(a, b) for a, b in zip(mal, bien) if a != b]
        assert len(mal) == len(bien) and len(dif) >= 1, (mal, bien)
    cuerpo = mira(fila(f'{modelo[0]} → {ok(modelo[1])}'))
    for i, (mal, _) in enumerate(items):
        cuerpo += fila(f'{"abcd"[i]}) {mal}') + ren(26)
    return ejercicio(n, '🔧', 'Cada frase tiene <strong>una tilde mal</strong> (sobra o falta). '
                     'Escríbela bien:', cuerpo)


def til2(n):
    r = T + 'ficha-2.html'
    a = completa(r, n, ('Mañana jugaré con ___.', 'él/el', 'él'),
                 [('¿Vienes ___ también a la excursión?', 'tú/tu', 'tú'),
                  ('Guarda ___ abrigo en el armario.', 'tú/tu', 'tu'),
                  ('___ autobús llega a las ocho.', 'él/el', 'el'),
                  ('Me lo contó ___ ayer por la tarde.', 'él/el', 'él')], ['tú/tu', 'él/el'])
    b = corrige(r, n + 1, ('Tú gorra es azul.', 'Tu gorra es azul.'),
                [('El me ayudó con los deberes.', 'Él me ayudó con los deberes.'),
                 ('¿Quieres venir tu al parque?', '¿Quieres venir tú al parque?'),
])
    return a + b


def til3(n):
    r = T + 'ficha-3.html'
    a = completa(r, n, ('¿Vendrás a ___ fiesta?', 'mí/mi', 'mi'),
                 [('Mis padres confían en ___.', 'mí/mi', 'mí'),
                  ('___ terminas pronto, jugamos al parchís.', 'sí/si', 'si'),
                  ('—¿Te gusta el helado? —___, mucho.', 'sí/si', 'sí'),
                  ('Marta habla mucho de ___ misma.', 'sí/si', 'sí')], ['mí/mi', 'sí/si'])
    b = corrige(r, n + 1, ('Si, claro que te ayudo.', 'Sí, claro que te ayudo.'),
                [('No te olvides de mi.', 'No te olvides de mí.'),
                 ('Sí llegas tarde, avísame.', 'Si llegas tarde, avísame.'),
])
    return a + b


def til4(n):
    r = T + 'ficha-4.html'
    a = completa(r, n, ('El perro ___ rasca la oreja.', 'sé/se', 'se'),
                 [('No ___ dónde dejé las gafas.', 'sé/se', 'sé'),
                  ('¡___ puntual, por favor!', 'sé/se', 'sé'),
                  ('Pídele que te ___ su número.', 'dé/de', 'dé'),
                  ('Me regalaron una taza ___ porcelana.', 'dé/de', 'de')], ['sé/se', 'dé/de'])
    b = corrige(r, n + 1, ('Yo se nadar a crol.', 'Yo sé nadar a crol.'),
                [('Quiero un bocadillo dé queso.', 'Quiero un bocadillo de queso.'),
                 ('Espero que el árbitro de la señal.', 'Espero que el árbitro dé la señal.'),
])
    return a + b


def til5(n):
    r = T + 'ficha-5.html'
    a = completa(r, n, ('___ veo mañana en clase.', 'té/te', 'te'),
                 [('Este ___ de menta está muy rico.', 'té/te', 'té'),
                  ('¿___ ayudo con la mochila?', 'té/te', 'te'),
                  ('Hoy hace ___ calor que ayer.', 'más/mas', 'más'),
                  ('Quería ir, ___ estaba enfermo.', 'más/mas', 'mas'),
], ['té/te', 'más/mas'])
    b = corrige(r, n + 1, ('¿Quieres mas sopa?', '¿Quieres más sopa?'),
                [('Té quiero mucho.', 'Te quiero mucho.'),
                 ('Seis mas tres son nueve.', 'Seis más tres son nueve.'),
])
    return a + b


def til6(n):
    r = T + 'ficha-6.html'
    a = completa(r, n, ('Dile a ___ que venga.', 'él/el', 'él'),
                 [('¿Quieres ___ zumo?', 'más/mas', 'más'),
                  ('Yo no ___ nadar.', 'sé/se', 'sé'),
                  ('¿___ apetece un helado?', 'té/te', 'te'),
                  ('Ese regalo es para ___.', 'mí/mi', 'mí'),
                  ('Ojalá me ___ tiempo a terminar.', 'dé/de', 'dé'),
                  ('___ mañana hace sol, iremos a la playa.', 'sí/si', 'si'),
                  ('___ hermano juega al tenis.', 'tú/tu', 'tu')],
                 ['él/el', 'más/mas', 'sé/se', 'té/te', 'mí/mi', 'dé/de', 'sí/si', 'tú/tu'])
    frases = [('Quiero que el me de mas tiempo.', 'Quiero que él me dé más tiempo.', 3),
]
    mod = ('El sabe que tu lo harás.', 'Él sabe que tú lo harás.', 2)
    no_en_ficha(r, mod[0], *[f for f, _, _ in frases])
    for mal, bien, k in [mod] + frases:
        assert len(mal) == len(bien) and sum(a != b for a, b in zip(mal, bien)) == k, (mal, bien)
    cuerpo = mira(fila(f'«{mod[0]}» (faltan {mod[2]}) → {ok(mod[1])}'))
    for i, (mal, _, k) in enumerate(frases):
        cuerpo += fila(f'{"ab"[i]}) «{mal}» (faltan {k})') + ren(26)
    b = ejercicio(n + 1, '🔧', 'Faltan <strong>tildes diacríticas</strong>. Reescribe cada frase bien:', cuerpo)
    return a + b


def til7(n):
    r = T + 'ficha-7.html'
    a = completa(r, n, ('¿___ te ha regalado esa pulsera?', 'quién/quien', 'quién'),
                 [('¡___ susto me has dado!', 'qué/que', 'qué'),
                  ('La niña ___ canta es mi prima.', 'qué/que', 'que'),
                  ('¿___ de los dos es tu hermano?', 'cuál/cual', 'cuál'),
                  ('Ese es el chico con ___ juego al tenis.', 'quién/quien', 'quien'),
                  ('¿___ te pasa?', 'qué/que', 'qué'),
], ['quién/quien', 'qué/que', 'cuál/cual'])
    b = corrige(r, n + 1, ('El libro qué me prestaste es genial.', 'El libro que me prestaste es genial.'),
                [('Mi abuela, quién vive en Granada, cocina muy bien.', 'Mi abuela, quien vive en Granada, cocina muy bien.'),
                 ('¿Cual es tu color favorito?', '¿Cuál es tu color favorito?'),
])
    return a + b


def til8(n):
    r = T + 'ficha-8.html'
    a = completa(r, n, ('Ponlo ___ estaba antes.', 'donde/dónde', 'donde'),
                 [('¿___ llegaste anoche?', 'cuando/cuándo', 'cuándo'),
                  ('Me llamó ___ salía del colegio.', 'cuando/cuándo', 'cuando'),
                  ('¿___ has aparcado la bici?', 'donde/dónde', 'dónde'),
                  ('¡___ me duele la cabeza!', 'cuanto/cuánto', 'cuánto'),
                  ('¿___ habéis venido, en tren o en coche?', 'como/cómo', 'cómo')],
                 ['donde/dónde', 'cuando/cuándo', 'como/cómo', 'cuanto/cuánto'])
    b = corrige(r, n + 1, ('Iré dónde tú vayas.', 'Iré donde tú vayas.'),
                [('¿Cuanto pesa tu mochila?', '¿Cuánto pesa tu mochila?'),
                 ('Llámame cuándo llegues.', 'Llámame cuando llegues.'),
])
    return a + b


EXTRAS = {
    '5/lengua/connotacion-y-denotacion/ficha-8.html': con8,
    L + 'lectura-10.html': hv10,
    L + 'lectura-3.html': hv3,
    L + 'lectura-4.html': hv4,
    L + 'lectura-5.html': hv5,
    L + 'lectura-7.html': hv7,
    L + 'lectura-8.html': hv8,
    L + 'lectura-9.html': hv9,
    '5/lengua/inferencias-avanzadas/lectura-9.html': inf9,
    C + 'lectura-1.html': lc1,
    C + 'lectura-10.html': lc10,
    C + 'lectura-2.html': lc2,
    C + 'lectura-3.html': lc3,
    C + 'lectura-4.html': lc4,
    C + 'lectura-5.html': lc5,
    '5/lengua/oracion-simple/ficha-5.html': ora5,
    '5/lengua/puntuacion-avanzada/ficha-1.html': pun1,
    '5/lengua/textos-periodisticos/lectura-8.html': per8,
    T + 'ficha-2.html': til2,
    T + 'ficha-3.html': til3,
    T + 'ficha-4.html': til4,
    T + 'ficha-5.html': til5,
    T + 'ficha-6.html': til6,
    T + 'ficha-7.html': til7,
    T + 'ficha-8.html': til8,
}
