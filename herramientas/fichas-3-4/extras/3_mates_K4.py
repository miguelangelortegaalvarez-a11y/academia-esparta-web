"""Ejercicios nuevos para la última página: 3º Mates · cálculo mental, sumas y restas llevando y problemas (lote K4)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extras56 import *  # noqa

VERDE = '#2e7d4f'


def fmt(x, puntos):
    return mil(x) if puntos else str(x)


def modelo(texto, datos, oper, sol):
    """Problema resuelto: enunciado + Datos · Operación · Solución rellenos (en verde)."""
    caja = ('border:1.5px solid #c7d6cc;border-radius:10px;padding:4px 10px;font-size:14px;font-weight:800;'
            'color:#1F3D2B;background:#fff')
    val = f'display:block;font-size:16px;font-weight:700;color:{VERDE};line-height:1.45;margin-top:2px'
    return mira(f'<div class="x56-prob">{texto}</div>'
                '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px">'
                f'<div style="{caja}">Datos<span style="{val}">{datos}</span></div>'
                f'<div style="{caja}">Operación<span style="{val}">{oper}</span></div>'
                f'<div style="{caja}">Solución<span style="{val}">{sol}</span></div></div>')


UNO = {'on': False}


def solo1(f):
    """La ficha ya llena media página: solo el modelo + un problema (con dos pasaría a otra página)."""
    def g(n):
        UNO['on'] = True
        try:
            return f(n)
        finally:
            UNO['on'] = False
    return g


def problema2(texto, alto=112):
    return (f'<div class="x56-prob">{texto}</div>'
            f'<div class="x56-dos">' + ''.join(f'<div style="min-height:{alto}px">{x}</div>'
                                              for x in ('Datos', 'Operación', 'Solución')) + '</div>')


def prob(n, emo, m, p1, p2=None, emo2='✏️'):
    """Ejercicio n: modelo + problema nuevo; ejercicio n+1 (opcional): otro problema."""
    out = ejercicio(n, emo, 'Fíjate en el modelo y resuelve el problema:', modelo(*m) + problema2(p1))
    if p2 and not UNO['on']:
        out += ejercicio(n + 1, emo2, 'Resuelve este otro problema:', problema2(p2))
    return out


# ───────────── Operaciones ─────────────
def calc_f4(n):
    # truco del 9 (sumar y restar)
    assert 73 + 10 - 1 == 73 + 9 == 82
    casos = [(26, '+'), (58, '+'), (81, '−'), (45, '−')]
    for a, s in casos:
        assert (a + 10 - 1 == a + 9) if s == '+' else (a - 10 + 1 == a - 9)
    filas = ''.join(
        f'<div class="x56-fila">{a} {s} 9 = {a} {s} 10 {"−" if s == "+" else "+"} 1 = {c()}</div>' for a, s in casos)
    e1 = ejercicio(n, '🪄', 'Más truco del 9. Completa el camino:',
                   mira(f'<div class="x56-fila">73 + 9 = 73 + 10 − 1 = {c(82)}</div>') + '<div class="x56-grid">' + filas + '</div>')
    # número que falta con decenas y centenas completas
    assert 30 + 40 == 70
    casos2 = [(50, None, 80), (None, 20, 90), (200, None, 900), (800, '−', 300)]
    filas = []
    for a, b, r in casos2:
        if b == '−':
            assert a - 500 == r
            filas.append(f'{a} − {c()} = {r}')
        elif a is None:
            assert 70 + b == r
            filas.append(f'{c()} + {b} = {r}')
        else:
            assert r - a in (30, 700)
            filas.append(f'{a} + {c()} = {r}')
    e2 = ejercicio(n + 1, '🔎', 'Escribe el número que falta:',
                   mira(f'<div class="x56-fila">30 + {c(40)} = 70</div>') +
                   '<div class="x56-grid">' + ''.join(f'<div class="x56-fila">{x}</div>' for x in filas) + '</div>')
    return e1 + e2


def op(a, s, b, r=None):
    da, db = str(a), str(b)
    w = max(len(da), len(db), len(str(r)) if r is not None else 0)
    cls = 'op op4' if w == 4 else 'op'
    def fila(pre, d, estilo=''):
        d = d.rjust(w)
        return (f'<div class="fila"{estilo}><span class="signo">{pre}</span>' +
                ''.join(f'<span>{"" if ch == " " else ch}</span>' for ch in d) + '</div>')
    h = fila('', da) + fila(s, db) + '<div class="fila"><span></span><div class="barra" style="height:4px"></div></div>'
    if r is not None:
        h += fila('', str(r), f' style="color:{VERDE}"')
    else:
        h += '<div class="fila" style="height:30px"></div>'
    return f'<div class="{cls}">{h}</div>'


def llev_f6(n):
    # n = 4: el ejercicio 2 numera sus problemas 1-3 dentro; se sigue con el 4 para no repetir «3.» en la página
    assert 567 + 285 == 852
    ops = [(539, '+', 274), (812, '−', 356), (648, '+', 177), (930, '−', 462)]
    for a, s, b in ops:
        r = a + b if s == '+' else a - b
        assert 100 <= r <= 999
    assert 539 % 10 + 274 % 10 >= 10 and 648 % 10 + 177 % 10 >= 10   # llevan
    assert 812 % 10 < 356 % 10 and 930 % 10 < 462 % 10                 # llevan en la resta
    cuerpo = mira('<div style="display:flex;justify-content:center">' + op(567, '+', 285, 852) + '</div>')
    cuerpo += ('<div class="sumas-grid" style="grid-template-columns:repeat(4,1fr)">' +
               ''.join(op(a, s, b) for a, s, b in ops) + '</div>')
    e1 = ejercicio(n, '🔢', 'Resuelve las operaciones. ¡Ojo con las llevadas!', cuerpo)
    assert 1425 - 1168 == 257
    e2 = ejercicio(n + 1, '🚂', 'Resuelve el problema:',
                   problema('Un tren lleva <b>1.425</b> pasajeros. En una estación bajan <b>1.168</b>. '
                            '¿Cuántos pasajeros siguen en el tren?'))
    return e1 + e2


# ───────────── Problemas de división ─────────────
def div_f1(n):
    assert 32 // 4 == 8 and 32 % 4 == 0
    assert 27 // 3 == 9 and 27 % 3 == 0
    assert 40 // 8 == 5 and 40 % 8 == 0
    return prob(n, '🧐',
                ('Hay <b>32</b> pegatinas para repartir entre <b>4</b> niños por igual. ¿Cuántas le tocan a cada uno?',
                 '32 pegatinas<br>4 niños', '32 ÷ 4 = 8', 'A cada niño le tocan 8 pegatinas.'),
                '🍪 Hay <b>27</b> galletas para repartir en <b>3</b> platos por igual. ¿Cuántas galletas van en cada plato?',
                '🖍️ Con <b>40</b> rotuladores se hacen paquetes de <b>8</b>. ¿Cuántos paquetes se pueden hacer?')


def div_f2(n):
    assert 64 // 8 == 8 and 64 % 8 == 0
    assert 81 // 9 == 9 and 81 % 9 == 0
    assert 75 // 5 == 15 and 75 % 5 == 0
    return prob(n, '🧐',
                ('Se guardan <b>64</b> canicas en bolsas de <b>8</b>. ¿Cuántas bolsas se llenan?',
                 '64 canicas<br>8 en cada bolsa', '64 ÷ 8 = 8', 'Se llenan 8 bolsas.'),
                '🎈 Hay <b>81</b> globos para repartir entre <b>9</b> niños por igual. ¿Cuántos globos le tocan a cada uno?',
                '🍓 Se reparten <b>75</b> fresas en <b>5</b> cuencos por igual. ¿Cuántas fresas van en cada cuenco?')


def div_f3(n):
    assert 186 // 3 == 62 and 186 % 3 == 0
    assert 245 // 5 == 49 and 245 % 5 == 0
    assert 132 // 4 == 33 and 132 % 4 == 0
    return prob(n, '🧐',
                ('Hay <b>186</b> canicas para meter en <b>3</b> bolsas por igual. ¿Cuántas canicas van en cada bolsa?',
                 '186 canicas<br>3 bolsas', '186 ÷ 3 = 62', 'En cada bolsa van 62 canicas.'),
                '🚌 Van <b>245</b> niños de excursión en <b>5</b> autobuses, con los mismos niños en cada uno. '
                '¿Cuántos niños van en cada autobús?',
                '🌻 Un jardinero planta <b>132</b> flores en <b>4</b> filas iguales. ¿Cuántas flores hay en cada fila?')


def div_f4(n):
    assert divmod(35, 4) == (8, 3)
    assert divmod(58, 6) == (9, 4)
    assert divmod(67, 8) == (8, 3)
    return prob(n, '🧐',
                ('Se meten <b>35</b> cromos en sobres de <b>4</b>. ¿Cuántos sobres se llenan y cuántos cromos sobran?',
                 '35 cromos<br>4 en cada sobre', '35 ÷ 4 = 8<br>resto 3', 'Se llenan 8 sobres y sobran 3 cromos.'),
                '🍬 Hay <b>58</b> caramelos para repartir entre <b>6</b> niños por igual. '
                '¿Cuántos le tocan a cada uno y cuántos sobran?',
                '🪑 Se colocan <b>67</b> sillas en filas de <b>8</b>. ¿Cuántas filas se completan y cuántas sillas sobran?')


def div_f5(n):
    assert 36 // 4 == 9 and 36 % 4 == 0
    assert 52 // 2 == 26 and 52 % 2 == 0
    assert 57 // 3 == 19 and 57 % 3 == 0
    return prob(n, '🧐',
                ('Hay <b>36</b> pasteles y se vende la <b>cuarta parte</b>. ¿Cuántos pasteles se venden?',
                 '36 pasteles<br>la cuarta parte', '36 ÷ 4 = 9', 'Se venden 9 pasteles.'),
                '📒 Lucía tiene <b>52</b> pegatinas y regala la <b>mitad</b>. ¿Cuántas pegatinas regala?',
                '🕊️ En un parque hay <b>57</b> palomas y se van volando la <b>tercera parte</b>. ¿Cuántas palomas se van?')


# ───────────── Dos operaciones ─────────────
def dos_f1(n):
    assert 52 + 19 == 71 and 71 - 23 == 48
    assert 86 - 29 == 57 and 57 + 17 == 74
    assert 135 + 48 == 183 and 183 - 66 == 117
    return prob(n, '🧐',
                ('Luis tenía <b>52</b> canicas, gana <b>19</b> y luego pierde <b>23</b>. ¿Cuántas canicas tiene ahora?',
                 'Tenía 52<br>Gana 19<br>Pierde 23', '52 + 19 = 71<br>71 − 23 = 48', 'Luis tiene 48 canicas.'),
                '🚂 En un tren van <b>86</b> personas. En una estación bajan <b>29</b> y suben <b>17</b>. '
                '¿Cuántas personas van ahora en el tren?',
                '🐟 Una tienda tiene <b>135</b> peces, compra <b>48</b> y vende <b>66</b>. ¿Cuántos peces tiene al final?')


def dos_f2(n):
    assert 3 * 8 == 24 and 24 + 5 == 29
    assert 7 * 5 == 35 and 35 - 9 == 26
    assert 9 * 6 == 54 and 54 + 12 == 66
    return prob(n, '🧐',
                ('Hay <b>3</b> estuches con <b>8</b> rotuladores cada uno y <b>5</b> rotuladores sueltos. '
                 '¿Cuántos rotuladores hay en total?',
                 '3 estuches de 8<br>5 sueltos', '3 × 8 = 24<br>24 + 5 = 29', 'Hay 29 rotuladores.'),
                '🧁 Hay <b>7</b> bandejas con <b>5</b> magdalenas cada una y nos comemos <b>9</b>. '
                '¿Cuántas magdalenas quedan?',
                '🎭 Un teatro tiene <b>9</b> filas de <b>6</b> butacas y <b>12</b> butacas más en el palco. '
                '¿Cuántas butacas tiene en total?')


def dos_f3(n):
    assert 29 + 27 == 56 and 56 // 7 == 8 and 56 % 7 == 0
    assert 19 + 23 == 42 and 42 // 6 == 7 and 42 % 6 == 0
    assert 70 - 16 == 54 and 54 // 9 == 6 and 54 % 9 == 0
    return prob(n, '🧐',
                ('Tengo <b>29</b> cromos y mi primo <b>27</b>. Los juntamos y los metemos en <b>7</b> sobres iguales. '
                 '¿Cuántos cromos van en cada sobre?',
                 '29 y 27 cromos<br>7 sobres', '29 + 27 = 56<br>56 ÷ 7 = 8', 'En cada sobre van 8 cromos.'),
                '🍓 Recogemos <b>19</b> fresas por la mañana y <b>23</b> por la tarde. Las repartimos en <b>6</b> cuencos '
                'por igual. ¿Cuántas fresas van en cada cuenco?',
                '🎈 Había <b>70</b> globos; explotan <b>16</b> y el resto se reparte en <b>9</b> bolsas iguales. '
                '¿Cuántos globos van en cada bolsa?')


def dos_f5(n):
    assert 6 * 12 == 72 and 72 - 15 == 57
    assert 45 - 13 == 32 and 32 // 8 == 4 and 32 % 8 == 0
    assert 56 // 7 == 8 and 8 - 3 == 5
    return prob(n, '🧐',
                ('Compro <b>6</b> paquetes de <b>12</b> cromos y regalo <b>15</b>. ¿Cuántos cromos me quedan?',
                 '6 paquetes de 12<br>Regalo 15', '6 × 12 = 72<br>72 − 15 = 57', 'Me quedan 57 cromos.'),
                '🧃 En una fiesta hay <b>45</b> zumos. Se beben <b>13</b> y los demás se reparten entre <b>8</b> mesas '
                'por igual. ¿Cuántos zumos van en cada mesa?',
                '🍬 Reparto <b>56</b> caramelos entre <b>7</b> amigos por igual y cada uno se come <b>3</b>. '
                '¿Cuántos caramelos le quedan a cada amigo?')


# ───────────── Problemas mixtos ─────────────
def mix_f1(n):
    assert 4 * 9 == 36
    assert 300 - 176 == 124
    assert 63 // 9 == 7 and 63 % 9 == 0
    return prob(n, '🧐',
                ('En una caja hay <b>4</b> filas con <b>9</b> bombones cada una. ¿Cuántos bombones hay?',
                 '4 filas<br>9 en cada fila', '4 × 9 = 36', 'Hay 36 bombones.'),
                '🚆 Un tren tiene <b>300</b> plazas y hay <b>176</b> ocupadas. ¿Cuántas plazas quedan libres?',
                '⭐ Se reparten <b>63</b> pegatinas entre <b>9</b> niños por igual. ¿Cuántas le tocan a cada uno?')


def mix_f2(n):
    assert 238 + 195 == 433
    assert 9 * 4 == 36
    assert 260 - 137 == 123
    return prob(n, '🧐',
                ('Un tren lleva <b>238</b> personas y otro <b>195</b>. ¿Cuántas personas llevan entre los dos?',
                 '238 personas<br>195 personas', '238 + 195 = 433', 'Llevan 433 personas.'),
                '🚗 En un aparcamiento hay <b>9</b> coches y cada uno tiene <b>4</b> ruedas. ¿Cuántas ruedas hay en total?',
                '📕 Un libro tiene <b>260</b> páginas y Pedro ha leído <b>137</b>. ¿Cuántas páginas le faltan por leer?')


def mix_f3(n):
    assert 1350 - 425 == 925
    assert 136 * 4 == 544
    assert 186 // 6 == 31 and 186 % 6 == 0
    return prob(n, '🧐',
                ('Una granja tiene <b>1350</b> gallinas y vende <b>425</b>. ¿Cuántas gallinas le quedan?',
                 '1350 gallinas<br>Vende 425', '1350 − 425 = 925', 'Le quedan 925 gallinas.'),
                '✈️ Un avión lleva <b>136</b> pasajeros en cada viaje. ¿Cuántos pasajeros lleva en <b>4</b> viajes?',
                '🍬 Se reparten <b>186</b> caramelos en <b>6</b> bolsas por igual. ¿Cuántos caramelos van en cada bolsa?')


def mix_f4(n):
    assert divmod(45, 7) == (6, 3)
    assert 25 * 13 == 325
    assert 400 - 165 == 235
    return prob(n, '🧐',
                ('Hay <b>45</b> rotuladores para repartir entre <b>7</b> niños por igual. '
                 '¿Cuántos le tocan a cada uno y cuántos sobran?',
                 '45 rotuladores<br>7 niños', '45 ÷ 7 = 6<br>resto 3', 'A cada niño le tocan 6 y sobran 3.'),
                '🏫 En cada clase hay <b>25</b> alumnos. ¿Cuántos alumnos hay en <b>13</b> clases?',
                '🧶 Un ovillo tiene <b>400</b> cm de lana y Ana usa <b>165</b> cm. ¿Cuántos centímetros de lana quedan?')


def mix_f5(n):
    assert 1325 + 1548 == 2873
    assert 132 * 3 == 396
    assert divmod(87, 6) == (14, 3)
    return prob(n, '🧐',
                ('Un tren llevó <b>1325</b> personas el lunes y <b>1548</b> el martes. ¿Cuántas personas llevó en total?',
                 '1325 el lunes<br>1548 el martes', '1325 + 1548 = 2873', 'Llevó 2873 personas.'),
                '🍎 Un frutero coloca <b>132</b> manzanas en cada caja. ¿Cuántas manzanas hay en <b>3</b> cajas?',
                '🧸 Hay <b>87</b> peluches para colocar en <b>6</b> estantes por igual. '
                '¿Cuántos van en cada estante y cuántos sobran?')


# ───────────── Problemas de multiplicación ─────────────
def mul_f1(n):
    assert 13 * 5 == 65 and 24 * 3 == 72 and 21 * 4 == 84
    return prob(n, '🧐',
                ('Un sobre tiene <b>13</b> cromos. ¿Cuántos cromos hay en <b>5</b> sobres?',
                 '13 cromos<br>5 sobres', '13 × 5 = 65', 'En 5 sobres hay 65 cromos.'),
                '🍩 Cada caja tiene <b>24</b> rosquillas. ¿Cuántas rosquillas hay en <b>3</b> cajas?',
                '🚗 Un aparcamiento tiene <b>4</b> plantas con <b>21</b> coches en cada una. ¿Cuántos coches hay?')


def mul_f2(n):
    assert 17 * 4 == 68 and 18 * 5 == 90 and 12 * 8 == 96
    return prob(n, '🧐',
                ('Una bolsa lleva <b>17</b> canicas. ¿Cuántas canicas hay en <b>4</b> bolsas?',
                 '17 canicas<br>4 bolsas', '17 × 4 = 68', 'En 4 bolsas hay 68 canicas.'),
                '🍪 Una caja trae <b>18</b> galletas. ¿Cuántas galletas hay en <b>5</b> cajas?',
                '🌷 Cada maceta tiene <b>12</b> flores. ¿Cuántas flores hay en <b>8</b> macetas?')


def mul_f3(n):
    assert 132 * 3 == 396 and 145 * 5 == 725 and 216 * 4 == 864
    return prob(n, '🧐',
                ('Un tren lleva <b>132</b> personas en cada viaje. ¿Cuántas personas lleva en <b>3</b> viajes?',
                 '132 personas<br>3 viajes', '132 × 3 = 396', 'Lleva 396 personas.'),
                '🥛 Una granja da <b>145</b> litros de leche al día. ¿Cuántos litros da en <b>5</b> días?',
                '📮 Un cartero reparte <b>216</b> cartas al día. ¿Cuántas cartas reparte en <b>4</b> días?')


def mul_f4(n):
    assert 18 * 2 == 36 and 8 * 7 == 56 and 15 * 3 == 45
    # la ficha ya usa 6×8=48, 9×7=63, 26×2, 17×3 y 14×5: el nuevo no repite ningún resultado
    assert not {56, 45, 36} & {6 * 8, 9 * 7, 26 * 2, 17 * 3, 14 * 5}
    return prob(n, '🧐',
                ('Luis tiene <b>18</b> canicas y Ana tiene el <b>doble</b>. ¿Cuántas canicas tiene Ana?',
                 'Luis: 18<br>Ana: el doble', '18 × 2 = 36', 'Ana tiene 36 canicas.'),
                '🍅 En un huerto hay <b>8</b> filas con <b>7</b> tomateras en cada fila. ¿Cuántas tomateras hay?',
                '🎣 Leo pescó <b>15</b> peces y su tío pescó el <b>triple</b>. ¿Cuántos peces pescó su tío?')


def mul_f5(n):
    assert 24 * 11 == 264 and 12 * 15 == 180 and 22 * 16 == 352
    return prob(n, '🧐',
                ('Una caja tiene <b>24</b> lápices. ¿Cuántos lápices hay en <b>11</b> cajas?',
                 '24 lápices<br>11 cajas', '24 × 11 = 264', 'En 11 cajas hay 264 lápices.'),
                '🧃 Un pack trae <b>12</b> zumos. ¿Cuántos zumos hay en <b>15</b> packs?',
                '🎭 Un teatro tiene <b>22</b> filas con <b>16</b> butacas cada una. ¿Cuántas butacas tiene?')


# ───────────── Problemas de suma y resta ─────────────
def sr_f1(n):
    assert 265 - 137 == 128 and 167 + 145 == 312 and 300 - 128 == 172
    return prob(n, '🧐',
                ('En un tren van <b>265</b> personas y en una estación bajan <b>137</b>. ¿Cuántas personas quedan en el tren?',
                 '265 personas<br>Bajan 137', '265 − 137 = 128', 'Quedan 128 personas.'),
                '🍎 Una frutería tiene <b>167</b> manzanas rojas y <b>145</b> verdes. ¿Cuántas manzanas tiene en total?',
                '🎈 En una fiesta había <b>300</b> globos y explotan <b>128</b>. ¿Cuántos globos quedan?')


def sr_f2(n):
    assert 263 + 179 == 442 and 304 - 186 == 118 and 147 + 168 == 315
    return prob(n, '🧐',
                ('Una granja tiene <b>263</b> ovejas y <b>179</b> cabras. ¿Cuántos animales tiene en total?',
                 '263 ovejas<br>179 cabras', '263 + 179 = 442', 'Tiene 442 animales.'),
                '📚 Un libro tiene <b>304</b> páginas y he leído <b>186</b>. ¿Cuántas páginas me faltan?',
                '🚲 En una carrera corren <b>147</b> niños y <b>168</b> niñas. ¿Cuántos corren en total?')


def sr_f3(n):
    assert 2450 + 1375 == 3825 and 3600 - 1845 == 1755 and 1475 + 2160 == 3635
    return prob(n, '🧐',
                ('Un museo recibió <b>2.450</b> visitas en mayo y <b>1.375</b> en junio. ¿Cuántas visitas recibió en total?',
                 '2.450 en mayo<br>1.375 en junio', '2.450 + 1.375 = 3.825', 'Recibió 3.825 visitas.'),
                '🚆 Un tren tiene que recorrer <b>3.600</b> km y ya ha recorrido <b>1.845</b>. ¿Cuántos km le faltan?',
                '🎪 Un circo vendió <b>1.475</b> entradas el viernes y <b>2.160</b> el sábado. ¿Cuántas entradas vendió en total?')


def sr_f4(n):
    assert 312 - 187 == 125 and 185 - 96 == 89 and 245 - 168 == 77
    return prob(n, '🧐',
                ('Pedro tiene <b>312</b> cromos y Luis <b>187</b>. ¿Cuántos cromos más tiene Pedro?',
                 'Pedro: 312<br>Luis: 187', '312 − 187 = 125', 'Pedro tiene 125 cromos más.'),
                '🎮 Un juego cuesta <b>185 €</b> y Leo tiene ahorrados <b>96 €</b>. ¿Cuánto dinero le falta?',
                '🗼 Una torre mide <b>245</b> m y otra <b>168</b> m. ¿Cuántos metros más mide la primera?')


def sr_f5(n):
    assert 1350 + 975 == 2325 and 2000 - 765 == 1235 and 345 + 186 == 531
    return prob(n, '🧐',
                ('En un concierto hubo <b>1.350</b> personas y en otro <b>975</b>. ¿Cuántas personas hubo en total?',
                 '1.350 personas<br>975 personas', '1.350 + 975 = 2.325', 'Hubo 2.325 personas.'),
                '🏊 Una piscina tenía <b>2.000</b> litros de agua y se vacían <b>765</b>. ¿Cuántos litros quedan?',
                '🥖 Una panadería hizo <b>345</b> barras por la mañana y <b>186</b> por la tarde. '
                '¿Cuántas barras hizo en total?')


P = '3/matematicas/problemas/'
EXTRAS = {
    '3/matematicas/operaciones/propiedades-y-calculo-mental/ficha-4.html': calc_f4,
    '3/matematicas/operaciones/sumas-y-restas-llevando/ficha-6.html': llev_f6,
    P + 'problemas-division/ficha-1.html': solo1(div_f1),
    P + 'problemas-division/ficha-2.html': div_f2,
    P + 'problemas-division/ficha-3.html': solo1(div_f3),
    P + 'problemas-division/ficha-4.html': solo1(div_f4),
    P + 'problemas-division/ficha-5.html': div_f5,
    P + 'problemas-dos-operaciones/ficha-1.html': solo1(dos_f1),
    P + 'problemas-dos-operaciones/ficha-2.html': solo1(dos_f2),
    P + 'problemas-dos-operaciones/ficha-3.html': solo1(dos_f3),
    P + 'problemas-dos-operaciones/ficha-5.html': dos_f5,
    P + 'problemas-mixtos/ficha-1.html': solo1(mix_f1),
    P + 'problemas-mixtos/ficha-2.html': mix_f2,
    P + 'problemas-mixtos/ficha-3.html': mix_f3,
    P + 'problemas-mixtos/ficha-4.html': mix_f4,
    P + 'problemas-mixtos/ficha-5.html': mix_f5,
    P + 'problemas-multiplicacion/ficha-1.html': mul_f1,
    P + 'problemas-multiplicacion/ficha-2.html': mul_f2,
    P + 'problemas-multiplicacion/ficha-3.html': mul_f3,
    P + 'problemas-multiplicacion/ficha-4.html': mul_f4,
    P + 'problemas-multiplicacion/ficha-5.html': mul_f5,
    P + 'problemas-suma-y-resta/ficha-1.html': solo1(sr_f1),
    P + 'problemas-suma-y-resta/ficha-2.html': sr_f2,
    P + 'problemas-suma-y-resta/ficha-3.html': sr_f3,
    P + 'problemas-suma-y-resta/ficha-4.html': sr_f4,
    P + 'problemas-suma-y-resta/ficha-5.html': sr_f5,
}
