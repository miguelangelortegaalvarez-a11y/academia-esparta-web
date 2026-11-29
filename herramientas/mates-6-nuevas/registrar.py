"""Inserta en RECURSOS de materiales.html las entradas de los 15 temas nuevos de 6º (tras 'Polígonos regulares y apotema')."""
import importlib.util, re, sys
from pathlib import Path
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] if 'temas' in __file__ else __import__('pathlib').Path(__file__).resolve().parent)); sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / 'temas'))
WEB = Path('/Users/miguelangelortegaalvarez/Desktop/academia-esparta-web')
ORDEN = ['longitud-y-area-del-circulo', 'cuerpos-euler-y-areas', 'volumen-de-prismas-y-cilindros', 'coordenadas-con-negativos',
         'variables-y-frecuencias', 'graficos-estadisticos', 'media-mediana-moda-y-rango', 'combinatoria-sencilla', 'probabilidad',
         'problemas-con-enteros', 'problemas-de-mcm-y-mcd', 'problemas-de-regla-de-tres', 'problemas-de-porcentajes',
         'problemas-de-geometria-y-medida', 'problemas-mixtos']
p = WEB / 'materiales.html'
s = p.read_text(encoding='utf-8')
bloques = []
for slug in ORDEN:
    spec = importlib.util.spec_from_file_location(slug.replace('-', '_'), str(__import__('pathlib').Path(__file__).resolve().parent / 'temas' / f'{slug}.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    T = [v for v in vars(m).values() if v.__class__.__name__ == 'Tema'][0]
    clave = f"'matematicas|6|{T.clave}|{T.nombre}'"
    assert clave not in s, ('ya está', clave)
    i6 = s.rfind('"6": {', 0, s.index("const { useState }")); asig = s[i6:s.index("const { useState }")]
    assert f'"{T.nombre}"' in asig, ('no está en ASIGNATURAS', T.nombre)
    assert len(T.fichas) == 6
    for f in T.fichas:
        assert (f.carpeta / f'ficha-{f.n}.html').exists() and (f.carpeta / f.pdf_name).exists()
    bloques.append(T.registro())
ancla = "      'matematicas|6|GEOMETRIA|Polígonos regulares y apotema': {"
i = s.index(ancla)
j = s.index('\n      },\n', i) + len('\n      },\n')
s = s[:j] + '\n'.join(bloques) + '\n' + s[j:]
p.write_text(s, encoding='utf-8')
print('añadidos', len(bloques))
