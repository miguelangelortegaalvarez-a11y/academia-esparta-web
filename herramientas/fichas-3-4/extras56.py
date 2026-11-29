"""Ejercicios NUEVOS para rellenar la última página de las fichas de 3º-6º (formato nuevo).

Norma de Miguel (29-nov-2026): si la ficha pasa a otra página y la última se queda casi vacía,
se rellena con ejercicios nuevos del mismo tema, SIEMPRE con una fila resuelta «Mira cómo se hace».
Todo lo que se imprime se calcula y se comprueba aquí con assert: si algo no cuadra, no se escribe.
Lo nuevo nunca añade páginas (se mide después con reparte.py + Chrome).

Uso: python3 extras56.py <ruta relativa a recursos/primaria> [...]
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2] / 'recursos' / 'primaria'

CSS = '''<style id="extras56">
.x56-mira-t{font-size:15px;font-weight:700;color:#1F3D2B;margin:2px 0 4px}
.x56-mira{border:1.5px dashed #9bb5a4;border-radius:10px;padding:6px 14px;margin-bottom:8px;background:#f7fbf8}
.x56-fila{display:block;font-size:18px;line-height:1.9;margin:4px 0}
.x56-fila .x56-c{margin:0 3px}
.x56-grid{display:grid;grid-template-columns:1fr 1fr;gap:4px 28px}
.x56-c{display:inline-block;min-width:54px;height:30px;border:1.5px solid #9bb5a4;border-radius:7px;vertical-align:middle;text-align:center;line-height:28px;font-weight:700}
.x56-c.ok,.x56-l.ok{color:#2e7d4f}
.x56-l{display:inline-block;border-bottom:1.5px solid #6f8a78;min-width:90px;height:1.25em;vertical-align:baseline;text-align:center;font-weight:700}
.x56-fila sup.x56-sup{font-size:.62em!important;vertical-align:super;line-height:0}
.x56-fila sup .x56-c{min-width:26px!important;width:26px;height:22px;line-height:20px;font-size:15px;border-radius:5px}
.x56-tab{border-collapse:separate;border-spacing:0;border:1.5px solid #c7d6cc;border-radius:10px;overflow:hidden;font-size:17px;margin:4px 0 6px}
.x56-tab th{background:#eef5f0;color:#1F3D2B;font-weight:800;padding:5px 14px;border-bottom:1.5px solid #c7d6cc}
.x56-tab td{padding:6px 14px;text-align:center;border-top:1px solid #dfe8e2;min-width:80px;height:30px}
.x56-tab tr.ok td{color:#2e7d4f;font-weight:700;background:#f7fbf8}
.x56-prob{font-size:17px;line-height:1.5;margin:2px 0 6px}
.x56-dos{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.x56-dos>div{border:1.5px solid #c7d6cc;border-radius:10px;padding:4px 10px;min-height:130px;font-size:14px;font-weight:800;color:#1F3D2B}
</style>
'''


def c(v=None, w=54):
    return f'<span class="x56-c{" ok" if v is not None else ""}" style="min-width:{w}px">{"" if v is None else v}</span>'


def l(v=None, w=90):
    return f'<span class="x56-l{" ok" if v is not None else ""}" style="min-width:{w}px">{"" if v is None else v}</span>'


def sup(x):
    return f'<sup class="x56-sup">{x}</sup>'


def mil(n):
    """Número con punto de millares (4.207); los de 4 cifras también, como en las fichas."""
    s = str(n)
    out = ''
    while len(s) > 3:
        out = '.' + s[-3:] + out
        s = s[:-3]
    return s + out


def dec(x):
    s = f'{x:g}'.replace('.', ',')
    return s


def ejercicio(num, emo, enunciado, cuerpo):
    return (f'<div class="ej-blq"><div class="mz"><div class="ej-block">'
            f'<div class="ej-enunciado"><span class="num">{num}.</span><span class="ej-emo">{emo}</span>'
            f'<span class="txt-flex"> {enunciado}</span></div>{cuerpo}</div></div></div>')


def mira(contenido):
    return f'<div class="x56-mira-t">Mira cómo se hace:</div><div class="x56-mira">{contenido}</div>'


def problema(texto):
    return (f'<div class="x56-prob">{texto}</div>'
            '<div class="x56-dos"><div>Datos</div><div>Operación</div><div>Solución</div></div>')


# ───────────────────────── 5º Mates ─────────────────────────
def div_f1(n):
    # múltiplos: completar la serie
    def serie(k, hasta):
        return [k * i for i in range(1, hasta + 1)]
    m = serie(5, 6)
    assert m == [5, 10, 15, 20, 25, 30]
    filas = ''
    for k, dados in [(8, 2), (11, 2), (14, 2), (20, 2)]:
        s = serie(k, 6)
        filas += ('<div class="x56-fila"><b>' + str(k) + ':</b> ' +
                  ', '.join(str(x) for x in s[:dados]) + ', ' + ', '.join(c() for _ in s[dados:]) + '</div>')
    e1 = ejercicio(n, '🧩', 'Completa los seis primeros múltiplos de cada número:',
                   mira('<div class="x56-fila"><b>5:</b> 5, 10, ' + ', '.join(c(x) for x in m[2:]) + '</div>') + filas)
    # el múltiplo más cercano
    def cerca(k, x):
        a = (x // k) * k
        b = a + k
        return a if x - a < b - x else b
    casos = [(7, 50), (9, 40), (12, 100), (15, 80)]
    for k, x in casos:
        r = cerca(k, x)
        assert r % k == 0 and abs(r - x) < k / 2
    assert cerca(5, 23) == 25
    cuerpo = mira(f'<div class="x56-fila">Múltiplo de <b>5</b> más cercano a <b>23</b> → {c(25)} &nbsp;(5 × 5 = 25)</div>')
    cuerpo += '<div class="x56-grid">' + ''.join(
        f'<div class="x56-fila">De <b>{k}</b> más cercano a <b>{x}</b> → {c()}</div>' for k, x in casos) + '</div>'
    e2 = ejercicio(n + 1, '🎯', 'Escribe el múltiplo más cercano al número:', cuerpo)
    return e1 + e2


def pot_f3(n):
    casos = [(80000, 8, 4), (600, 6, 2), (2000000, 2, 6), (90, 9, 1), (300000, 3, 5), (70000000, 7, 7)]
    for num, a, e in casos:
        assert a * 10 ** e == num
    assert 5 * 10 ** 3 == 5000
    cuerpo = mira(f'<div class="x56-fila">5.000 = 5 × 10{sup(c(3, 30))}</div>')
    cuerpo += '<div class="x56-grid">' + ''.join(
        f'<div class="x56-fila">{mil(num)} = {a} × 10{sup(c(w=30))}</div>' for num, a, e in casos) + '</div>'
    e1 = ejercicio(n, '🧩', 'Completa el exponente:', cuerpo)
    # ordenar de menor a mayor
    lst = [(3, 4), (9, 2), (1, 5), (6, 3)]
    vals = sorted(a * 10 ** e for a, e in lst)
    assert vals == [900, 6000, 30000, 100000]
    mod = sorted([4 * 10 ** 2, 2 * 10 ** 3, 7 * 10 ** 1])
    assert mod == [70, 400, 2000]
    cuerpo = mira(f'<div class="x56-fila">4 × 10{sup(2)} · 2 × 10{sup(3)} · 7 × 10{sup(1)} → '
                  f'{l("70", 60)} &lt; {l("400", 60)} &lt; {l("2.000", 70)}</div>')
    cuerpo += ('<div class="x56-fila">' + ' · '.join(f'{a} × 10{sup(e)}' for a, e in lst) + '</div>'
               f'<div class="x56-fila">{l(w=90)} &lt; {l(w=90)} &lt; {l(w=90)} &lt; {l(w=90)}</div>')
    e2 = ejercicio(n + 1, '🎯', 'Calcula cada número y ordénalos de <b>menor a mayor</b>:', cuerpo)
    return e1 + e2


def areas_f3(n):
    filas = [(10, 6), (7, 4), (15, 8), (9, 9)]
    mod = (8, 5, 20)
    assert mod[0] * mod[1] / 2 == mod[2]
    cab = '<tr><th>Base</th><th>Altura</th><th>Base × altura</th><th>Área (: 2)</th></tr>'
    ok = f'<tr class="ok"><td>8 cm</td><td>5 cm</td><td>40</td><td>20 cm²</td></tr>'
    resto = ''.join(f'<tr><td>{b} cm</td><td>{a} cm</td><td></td><td></td></tr>' for b, a in filas)
    e1 = ejercicio(n, '🧩', 'Completa la tabla de áreas de triángulos. La primera fila es el modelo:',
                   f'<table class="x56-tab">{cab}{ok}{resto}</table>')
    # problema
    b, a = 3, 4
    assert b * a / 2 == 6
    e2 = ejercicio(n + 1, '⛵', 'Resuelve el problema:',
                   problema('Una vela de barco tiene forma de triángulo, con <b>3 m</b> de base y <b>4 m</b> de altura. '
                            '¿Cuántos m² de tela hacen falta para hacerla?'))
    return e1 + e2


EXTRAS = {
    '5/matematicas/numeros/divisibilidad-multiplos-y-divisores/ficha-1.html': div_f1,
    '5/matematicas/operaciones/potencias-y-raiz-cuadrada/ficha-3.html': pot_f3,
    '5/matematicas/geometria/areas-de-figuras-planas/ficha-3.html': areas_f3,
}


def quitar(s):
    """Quita los ejercicios añadidos antes (para rehacerlos)."""
    s = re.sub(r'<style id="extras56">.*?</style>\n', '', s, flags=re.S)
    s = re.sub(r'<div class="ej-blq"><div class="mz"><div class="ej-block"><div class="ej-enunciado">(?:(?!<div class="ej-blq">).)*?x56-(?:(?!<div class="ej-blq">).)*?</div></div></div>(?=<div class="ej-blq">|<div class="(?:lema-pie|fin|cierre-v)|<footer)', '', s, flags=re.S)
    assert 'x56' not in s
    return s


def cargar():
    """Junta los ejercicios de este fichero y de los de herramientas/fichas-3-4/extras/*.py."""
    import importlib.util
    d = dict(EXTRAS)
    for m in sorted((Path(__file__).parent / 'extras').glob('*.py')):
        spec = importlib.util.spec_from_file_location(m.stem, m)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for k in mod.EXTRAS:
            assert k not in d, ('repetida', k)
        d.update(mod.EXTRAS)
    return d


def aplicar(rel, todos=None):
    f = RAIZ / rel
    s = f.read_text()
    if 'id="extras56"' in s:
        s = quitar(s)
    nums = [int(x) for x in re.findall(r'<span class="num">(\d+)\.</span>', s)]
    # si la ficha numera problemas sueltos (1., 2., 3., 4.), el ejercicio nuevo sigue después del último
    nums += [int(x) for x in re.findall(r'class="problema-num">(\d+)\.<', s)]
    n = max(nums) + 1
    html = (todos or EXTRAS)[rel](n)
    ult = s.rfind('<section class="pagina">')
    tail = s[ult:]
    m = re.search(r'<div class="(lema-pie|fin|cierre-v)[^"]*">', tail) or re.search(r'<footer class="pie">', tail)
    pos = ult + m.start()
    s = s[:pos] + html + s[pos:]
    s = s.replace('</head>', CSS + '</head>', 1)
    f.write_text(s)
    print('ok', rel, 'desde el ejercicio', n)


if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).parent))
    todos = cargar()
    for r in sys.argv[1:]:
        aplicar(r, todos)
