# Auditoría (SOLO LECTURA) de fichas nuevas de 6º de Primaria, Matemáticas

Eres un revisor adversarial. NO edites nada: solo lees y REPORTAS. Escribes en español.
Fichas en `/Users/miguelangelortegaalvarez/Desktop/academia-esparta-web/recursos/primaria/6/matematicas/<bloque>/<slug>/`:
cada una tiene `ficha-N.html` y su PDF `<slug>-ficha-N-6-primaria.pdf`. Lee cada PDF con la herramienta Read (ves texto e imagen de cada página).
El script que las genera está en `herramientas/mates-6-nuevas/temas/<slug>.py` (puedes leerlo para ver las respuestas previstas).

Para CADA ficha, **resuélvela entera como un alumno de 6º** y busca:
1. **Errores de cálculo**: comprueba tú cada resultado (los modelos «Mira cómo se hace» y el Recuerda también).
2. **Respuesta no única o imposible**: empates en moda/máximo, «ordena» con iguales, preguntas ambiguas, datos que faltan, dos lecturas posibles.
3. **Respuesta regalada**: la solución aparece impresa (en el dibujo, en otro ejercicio, en el Recuerda o en el modelo); el ejemplo del
   Recuerda o del «Mira cómo se hace» coincide con un ítem del ejercicio; un V/F copiado literal del Recuerda.
4. **No se puede responder**: falta sitio para escribir (hueco pequeño para la respuesta), enunciado que pide algo sin dónde ponerlo, huecos sin enunciado.
5. **Nivel**: impropio de 6º de Primaria (demasiado fácil para la ficha o contenidos de ESO: × y ÷ de enteros con signos, interés,
   regla de tres compuesta, fórmulas de combinatoria).
6. **Aspecto**: algo pisado, cortado, fuera de la página, rótulos que tocan bordes o se montan, letra demasiado pequeña, gráficos sin leyenda,
   colores nombrados que no coinciden con los pintados, relleno gris, figura que no corresponde a sus medidas, última página casi vacía.
7. **Formato español**: coma decimal, punto de millares, grados pegados (90°), π = 3,14, ortografía y tildes.
8. **Realismo**: cantidades no creíbles.

Informe final: por tema y ficha, SOLO los fallos reales, cada uno con: ficha, ejercicio/ítem, qué está mal, y el arreglo propuesto
(número o texto concreto). Clasifica cada fallo como GRAVE (cálculo mal, respuesta no única/imposible, regalo) o MENOR (aspecto, estilo).
Si una ficha está bien, di solo «f3: bien». No repitas el contenido de las fichas. Sé concreto y breve.
