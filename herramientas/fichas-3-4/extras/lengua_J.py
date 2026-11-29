"""Ejercicios nuevos para la última página: 6º Lengua (lote J) · subordinadas, polisemia,
textos discontinuos, narrativa y verbo avanzado.

Mismo estilo que extras56.py. Cada ejercicio lleva su modelo resuelto (fila verde o «Mira cómo se hace»)
con datos distintos a los de la ficha y su Recuerda.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa: E402,F401,F403
from extras56 import l, ejercicio, mira, problema  # noqa: E402


# ───────────── ayudantes propios ─────────────
def ren(h=30):
    return f'<div class="x56-l" style="display:block;width:100%;height:{h}px;margin:8px 0"></div>'


def tabla(cab, ok, filas, anchos=None):
    """Tabla de ancho completo; primera columna alineada a la izquierda. ok = filas modelo (verdes)."""
    anchos = anchos or [None] * len(cab)

    def td(x, i):
        st = 'padding:5px 10px;' + ('text-align:left;' if i == 0 else '')
        if anchos[i]:
            st += f'width:{anchos[i]};'
        return f'<td style="{st}">{x}</td>'
    h = '<tr>' + ''.join(f'<th style="padding:5px 10px">{x}</th>' for x in cab) + '</tr>'
    o = ''.join('<tr class="ok">' + ''.join(td(x, i) for i, x in enumerate(f)) + '</tr>' for f in ok)
    r = ''.join('<tr>' + ''.join(td(x, i) for i, x in enumerate(f)) + '</tr>' for f in filas)
    return f'<table class="x56-tab" style="width:100%;font-size:15.5px">{h}{o}{r}</table>'


def vacias(textos, n):
    return [[t] + [''] * (n - 1) for t in textos]


def fila(txt):
    return f'<div class="x56-fila">{txt}</div>'


def fila_resp(letra, txt, w=300):
    return fila(f'{letra}) {txt} → {l(w=w)}')


def ok(x):
    return f'<b style="color:#2e7d4f">{x}</b>'


def u(x):
    return f'<u>{x}</u>'


def nexo_en(oracion, nexo):
    assert nexo.lower() in oracion.lower(), (nexo, oracion)


# ───────────── Oración compuesta: subordinadas ─────────────
def sub_f1(n):
    modelo = ('Ana piensa algo.', 'Llegará tarde.', 'Ana piensa que llegará tarde.')
    items = [('Mis primos dicen algo.', 'Vendrán en verano.'),
             ('La profesora explicó algo.', 'El examen será oral.'),
             ]
    cuerpo = mira(fila(f'{modelo[0]} + {modelo[1]} → {ok(modelo[2])}'))
    for i, (a, b) in enumerate(items):
        cuerpo += fila(f'{"abc"[i]}) {a} + {b}') + ren(26)
    e1 = ejercicio(n, '🔗', 'Une las dos oraciones: cambia «algo» por <strong>que</strong> + la segunda oración:', cuerpo)

    filas = [('Llámame si necesitas algo.', 'Subordinada', 'si'),
             ('Abre la ventana o enciende el ventilador.', 'Coordinada', 'o'),
             ]
    for o, _, nx in filas:
        nexo_en(o, nx)
    e2 = ejercicio(n + 1, '🔎', '¿<strong>COORDINADA</strong> o <strong>SUBORDINADA</strong>? Copia también la palabra que une:',
                   tabla(['Oración', 'Coord. / Subord.', 'Palabra que une'],
                         [['Hace sol, pero sopla mucho viento.', 'Coordinada', 'pero']],
                         vacias([f[0] for f in filas], 3), [None, '210px', '150px']))
    return e1 + e2


def sub_f3(n):
    filas = [('Ana me preguntó si iría a su fiesta.', 'si', 'Sustantiva'),
             ('A pesar de que estaba cansada, Marta terminó la carrera.', 'a pesar de que', 'Concesiva')]
    for o, nx, _ in filas:
        nexo_en(o, nx)
    e1 = ejercicio(n, '📋', 'Escribe el <strong>nexo</strong> y el <strong>tipo de subordinada</strong>. La primera fila es el modelo:',
                   tabla(['Oración', 'Nexo', 'Tipo'],
                         [['Cenaremos después de que vuelva papá.', 'después de que', 'Adverbial de tiempo']],
                         vacias([f[0] for f in filas], 3), [None, '150px', '200px']))
    items = [('Aunque hace frío, saldremos a correr.', 'aunque'),
             ('Te lo repito para que no se te olvide.', 'para que'),
             ]
    for o, nx in items:
        nexo_en(o, nx)
    cuerpo = mira(fila(f'Lo hice <b>como</b> me dijiste. → Lo hice {ok("según")} me dijiste.'))
    cuerpo += ''.join(fila(f'{"abc"[i]}) {o}') + ren(26) for i, (o, _) in enumerate(items))
    e2 = ejercicio(n + 1, '🔄', 'Reescribe cada oración cambiando el nexo por <strong>otro del mismo tipo</strong> (mira la tabla de la página 1):', cuerpo)
    return e1 + e2


def sub_f4(n):
    filas = ['Mis amigos saben que me gusta el fútbol.',
             'No recuerdo si cerré la puerta.',
             'Me encanta que nieve en invierno.',
             'Juan preguntó si había pan.']
    e1 = ejercicio(n, '📋', 'Copia la <strong>subordinada sustantiva</strong> y su <strong>nexo</strong>. La primera fila es el modelo:',
                   tabla(['Oración', 'Subordinada sustantiva', 'Nexo'],
                         [['Me preguntó si tenía hermanos.', 'si tenía hermanos', 'si']],
                         vacias(filas, 3), [None, '240px', '90px']))
    items = [('Espero', 'llegues bien a casa.', 'que'),
             ('Me pregunto', 'lloverá mañana.', 'si'),
             ('Me alegra', 'estés aquí.', 'que'),
             ('Averigua', 'quedan entradas para el concierto.', 'si')]
    assert sorted(x[2] for x in items) == ['que', 'que', 'si', 'si']
    cuerpo = mira(fila(f'Pregúntale {l("si", 60)} quiere agua.'))
    cuerpo += '<div class="x56-grid">' + ''.join(
        fila(f'{"abcd"[i]}) {a} {l(w=60)} {b}') for i, (a, b, _) in enumerate(items)) + '</div>'
    e2 = ejercicio(n + 1, '✍️', 'Completa con el nexo <strong>que</strong> o <strong>si</strong>:', cuerpo)
    return e1 + e2


def sub_f6(n):
    items = [('He leído un libro.', 'El libro tiene muchos dibujos.'),
             ('Mi tía tiene una casa.', 'La casa está en la playa.'),
             ]
    cuerpo = mira(fila(f'Veo un gato. + El gato es negro. → {ok("Veo un gato que es negro.")}'))
    cuerpo += ''.join(fila(f'{"abc"[i]}) {a} + {b}') + ren(26) for i, (a, b) in enumerate(items))
    e1 = ejercicio(n, '🔗', 'Une las dos oraciones con <strong>que</strong> para formar una <strong>subordinada adjetiva</strong>:', cuerpo)
    adj = ['una calle ruidosa', 'un alumno trabajador']
    cuerpo = mira(fila(f'un niño <b>llorón</b> → un niño {ok("que llora mucho")}'))
    cuerpo += '<div class="x56-grid">' + ''.join(fila(f'{"ab"[i]}) {a} → {l(w=120)}') for i, a in enumerate(adj)) + '</div>'
    e2 = ejercicio(n + 1, '🔄', 'Al revés: cambia el <strong>adjetivo</strong> por una <strong>subordinada adjetiva</strong>:', cuerpo)
    return e1 + e2


def sub_f7(n):
    items = [('el tren que llega a las diez', 'el cual'),
             ('las niñas que cantan en el coro', 'las cuales'),
             ('los zapatos que me compré', 'los cuales'),
             ('la casa que tiene jardín', 'la cual')]
    forma = {('m', 's'): 'el cual', ('f', 's'): 'la cual', ('m', 'p'): 'los cuales', ('f', 'p'): 'las cuales'}
    art = {'el': ('m', 's'), 'la': ('f', 's'), 'los': ('m', 'p'), 'las': ('f', 'p')}
    for t, f in items + [('las flores que plantaste', 'las cuales')]:
        assert forma[art[t.split()[0]]] == f, (t, f)
    assert len({f for _, f in items}) == 4   # sale cada forma una vez
    cuerpo = mira(fila(f'las flores <b>que</b> plantaste → {ok("las cuales")}'))
    cuerpo += '<div class="x56-grid">' + ''.join(
        fila(f'{"abcd"[i]}) {t} → {l(w=110)}') for i, (t, _) in enumerate(items)) + '</div>'
    e1 = ejercicio(n, '🧩', '¿Qué forma de «el cual» concuerda con el antecedente? Escríbela (<strong>el cual, la cual, los cuales</strong> o <strong>las cuales</strong>):', cuerpo)
    filas = ['Me dijeron que había huelga de autobuses.',
             'El regalo que te traje es pequeño.',
             'Las fotos que hicimos salieron bien.']
    e2 = ejercicio(n + 1, '🔎', 'Escribe si el «que» es <strong>relativo</strong> o <strong>nexo de sustantiva</strong>, y su antecedente si lo tiene. La primera fila es el modelo:',
                   tabla(['Oración', 'Relativo / Nexo', 'Antecedente'],
                         [['El pastel que hiciste estaba riquísimo.', 'Relativo', 'pastel']],
                         vacias(filas, 3), [None, '170px', '140px']))
    return e1 + e2


def sub_f9(n):
    filas = [('Como no tenía hambre, no cené.', 'como', 'Causal'),
             ('Habla más alto a fin de que te oigan todos.', 'a fin de que', 'Final'),
             ]
    for o, nx, _ in filas:
        nexo_en(o, nx)
    e1 = ejercicio(n, '📋', 'Escribe el <strong>nexo</strong> y si la subordinada es <strong>CAUSAL</strong> o <strong>FINAL</strong>. La primera fila es el modelo:',
                   tabla(['Oración', 'Nexo', 'Causal / Final'],
                         [['Cogí el paraguas ya que estaba nublado.', 'ya que', 'Causal']],
                         vacias([f[0] for f in filas], 3), [None, '150px', '150px']))
    items = ['Llevo crema para que no me queme el sol.',
             'Bajé la música porque mi hermana dormía.',
             ]
    cuerpo = mira(fila(f'Encendí la luz porque estaba oscuro. → {ok("¿Por qué encendí la luz?")}'))
    cuerpo += ''.join(fila(f'{"abc"[i]}) {o}') + ren(26) for i, o in enumerate(items))
    e2 = ejercicio(n + 1, '❓', 'Escribe la pregunta (<strong>¿por qué…?</strong> o <strong>¿para qué…?</strong>) que responde la subordinada:', cuerpo)
    return e1 + e2


# ───────────── Polisemia: reto final (mismo texto) ─────────────
def pol_f10(n):
    # (un ejercicio de vocabulario del texto no cabía sin pasar de la página)
    cuerpo = mira(fila('«Salió de casa <b>con la cabeza llena de ideas</b>» → '
                       + ok('Iba pensando en muchas cosas a la vez.')))
    cuerpo += fila('«Tienes una hoja en blanco. Llénala bien.» →') + ren(26) + ren(26)
    e2 = ejercicio(n, '💭', 'El padre habla en sentido figurado. ¿Qué quiere decirle a Lucía con esta frase?', cuerpo)
    return e2


# ───────────── Textos discontinuos: billete de tren ─────────────
def dis_l10(n):
    filas = ['¿En qué coche viaja Lucía?', '¿A qué hora llega a Madrid?',
             '¿Cuántas piezas de equipaje puede llevar?']
    e1 = ejercicio(n, '🔍', 'Busca más datos en el <strong>billete</strong>. La primera fila es el modelo:',
                   tabla(['Pregunta', 'Respuesta'],
                         [['¿Cuál es el número del tren?', 'AVE 02184']],
                         vacias(filas, 2), [None, '260px']))
    vf = [('La tarifa Prémium incluye sala VIP.', 'V'),
          ('Con la tarifa Elige, anular el billete cuesta el 30 % del precio.', 'F'),
          ('Con la tarifa Básico se pueden llevar 2 piezas de equipaje.', 'F')]
    assert [x[1] for x in vf] == ['V', 'F', 'F']
    e2 = ejercicio(n + 1, '✅', 'Mira la tabla de <strong>condiciones de la tarifa</strong> y escribe <strong>V</strong> (verdadero) o <strong>F</strong> (falso). La primera fila es el modelo:',
                   tabla(['Afirmación', 'V / F'],
                         [['Con la tarifa Básico se puede cambiar el billete.', 'F']],
                         vacias([x[0] for x in vf], 2), [None, '90px']))
    precio = 4250  # céntimos
    coste = precio * 30 // 100
    assert precio * 30 % 100 == 0 and coste == 1275 and precio - coste == 2975
    e3 = ejercicio(n + 2, '💶', 'Resuelve con el billete y la tabla:',
                   problema('Al final, Lucía no puede viajar y <b>anula</b> su billete Promo. '
                            '¿Cuánto le cuesta anularlo? ¿Cuánto dinero le devuelven?'))
    return e1 + e2  # e3 (anular) no cabe sin pasar a otra página


# ───────────── Narrativa: «La cabaña del tío Antonio» ─────────────
def nar_l9(n):
    filas = ['tallando']
    e1 = ejercicio(n, '📖', 'Explica qué significan estas palabras <strong>en el cuento</strong>. La primera fila es el modelo:',
                   tabla(['Palabra', 'Significado en el texto'],
                         [['aldea', 'pueblo muy pequeño']],
                         vacias(filas, 2), ['190px', None]))
    hechos = ['Laura pregunta al tío Antonio si puede ir con él al bosque.',
              'El tío Antonio le regala el pajarito de madera.',
              'Laura sube sola por primera vez hasta la cabaña.',
              'El tío Antonio se levanta y echa a andar hacia los pinos.',
              'Laura aprende a distinguir el alcornoque del quejigo.']
    orden = [2, 5, 1, 3, 4]   # sube 1 · pregunta 2 · echa a andar 3 · aprende 4 · regala 5 (comprobado en el texto)
    assert sorted(orden) == [1, 2, 3, 4, 5]
    cuerpo = ''.join(fila((l('1', 40) if o == 1 else l(w=40)) + f' {h}') for h, o in zip(hechos, orden))
    e2 = ejercicio(n + 1, '🔢', 'Ordena los hechos del <strong>1</strong> al <strong>5</strong>. El primero ya está puesto:', cuerpo)
    cuerpo = mira(fila('¿Laura era una niña tímida? → '
                       + ok('Sí, porque preguntó «casi sin atreverse».')))
    cuerpo += fila('¿Por qué crees que el tío Antonio «sonrió por dentro»? Apóyate en el texto.') + ren(26) + ren(26)
    e3 = ejercicio(n + 2, '💭', 'Contesta y <strong>justifica</strong> con una expresión del cuento:', cuerpo)
    return e1 + e2 + e3


# ───────────── Verbo avanzado: perífrasis y pasiva ─────────────
def verbo_f1(n):
    filas = ['Sigo pensando en el viaje.', 'Tenemos que salir ya.',
             'Llevo leídas veinte páginas.']
    e1 = ejercicio(n, '📋', 'Copia la <strong>perífrasis</strong>, su <strong>auxiliar</strong> y la forma del <strong>verbo principal</strong>. La primera fila es el modelo:',
                   tabla(['Oración', 'Perífrasis', 'Auxiliar', 'Forma del principal'],
                         [['Vamos a cenar pronto.', 'vamos a cenar', 'vamos', 'infinitivo']],
                         vacias(filas, 4), [None, '170px', '110px', '150px']))
    items = [('Juego al ajedrez.', 'Estoy jugando al ajedrez.'),
             ('Escribimos un cuento.', 'Estamos escribiendo un cuento.')]
    cuerpo = mira(fila(f'Leo un libro. → {ok("Estoy leyendo un libro.")}'))
    cuerpo += ''.join(fila_resp('abc'[i], a, 340) for i, (a, _) in enumerate(items))
    e2 = ejercicio(n + 1, '🔄', 'Transforma cada oración con la perífrasis <strong>estar + gerundio</strong>:', cuerpo)
    return e1 + e2


def verbo_f2(n):
    filas = [('Empieza a llover.', 'Sí'), ('Bajó a abrir la puerta.', 'No'),
             ]
    e1 = ejercicio(n, '🔎', '¿Es <strong>PERÍFRASIS</strong> o son <strong>dos verbos sueltos</strong>? Explica qué significa el primer verbo. La primera fila es el modelo:',
                   tabla(['Oración', '¿Perífrasis?', '¿Por qué?'],
                         [['Subo a dormir la siesta.', 'No', '«subo» sí significa ir hacia arriba']],
                         vacias([f[0] for f in filas], 3), ['250px', '120px', None]))
    items = [('Vuelve a llover.', 'Vuelve del colegio.'),
             ('Echó a correr.', 'Echó la carta al buzón.')]
    cuerpo = mira(fila(f'«Anda buscando sus gafas» → {ok("perífrasis")} · «Anda por el parque» → {ok("no es perífrasis")}'))
    cuerpo += ''.join(fila(f'{"ab"[i]}) «{a}» → {l(w=160)} · «{b}» → {l(w=160)}') for i, (a, b) in enumerate(items))
    e2 = ejercicio(n + 1, '⚖️', 'Mismo verbo, distinto uso. Escribe <strong>perífrasis</strong> o <strong>no es perífrasis</strong>:', cuerpo)
    return e1 + e2


def verbo_f3(n):
    filas = ['Debes ponerte el casco.', 'El tren debe de estar a punto de llegar.',
             'Mi hermano debe de tener hambre.']
    e1 = ejercicio(n, '⚖️', '¿<strong>deber</strong> (obligación) o <strong>deber de</strong> (probabilidad)? La primera fila es el modelo:',
                   tabla(['Oración', 'Obligación / Probabilidad'],
                         [['Debe de hacer frío en la calle.', 'Probabilidad']],
                         vacias(filas, 2), [None, '230px']))
    items = ['Quizá venga mi primo.', 'A lo mejor nieva esta noche.', 'Es posible que el museo cierre pronto.']
    cuerpo = mira(fila(f'Quizá llueva mañana. → {ok("Puede llover mañana.")}'))
    cuerpo += ''.join(fila_resp('abc'[i], a, 300) for i, a in enumerate(items))
    e2 = ejercicio(n + 1, '🔄', 'Transforma con la perífrasis de posibilidad <strong>poder + infinitivo</strong>:', cuerpo)
    return e1 + e2


def verbo_f7(n):
    filas = ['Los deberes son corregidos por el profesor.',
             'Los árboles fueron plantados por los vecinos.']
    e1 = ejercicio(n, '📋', 'Copia el <strong>sujeto paciente</strong> y el <strong>complemento agente</strong>. La primera fila es el modelo:',
                   tabla(['Oración pasiva', 'Sujeto paciente', 'Complemento agente'],
                         [['El castillo fue construido por los romanos.', 'El castillo', 'por los romanos']],
                         vacias(filas, 3), [None, '170px', '190px']))
    items = ['La ventana fue rota por el balón.', 'Los platos son fregados por mi tío.',
             ]
    cuerpo = mira(fila(f'La tarta fue comida por los niños. → {ok("Los niños comieron la tarta.")}'))
    cuerpo += ''.join(fila_resp('abc'[i], a, 280) for i, a in enumerate(items))
    e2 = ejercicio(n + 1, '🔄', 'Al revés: convierte estas oraciones <strong>pasivas</strong> en <strong>activas</strong>:', cuerpo)
    return e1 + e2


L = '6/lengua/'
S = L + 'oracion-compuesta-subordinadas/'
V = L + 'verbo-avanzado/'
EXTRAS = {
    S + 'ficha-1.html': sub_f1,
    S + 'ficha-3.html': sub_f3,
    S + 'ficha-4.html': sub_f4,
    S + 'ficha-6.html': sub_f6,
    S + 'ficha-7.html': sub_f7,
    S + 'ficha-9.html': sub_f9,
    L + 'polisemia-homonimia-paronimia/ficha-10.html': pol_f10,
    L + 'textos-discontinuos/lectura-10.html': dis_l10,
    L + 'textos-literarios-narrativa/lectura-9.html': nar_l9,
    V + 'ficha-1.html': verbo_f1,
    V + 'ficha-2.html': verbo_f2,
    V + 'ficha-3.html': verbo_f3,
    V + 'ficha-7.html': verbo_f7,
}
