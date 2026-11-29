# Encargo: temas nuevos de 6º de Primaria, Matemáticas (Academia Esparta)

Escribes en español. Web pública estática: `/Users/miguelangelortegaalvarez/Desktop/academia-esparta-web`.
Tu trabajo: escribir UN script por tema en `herramientas/mates-6-nuevas/temas/<slug>.py` usando el motor `herramientas/mates-6-nuevas/motor.py`
(léelo entero primero) y ejecutarlo hasta que todo salga ✅. El motor crea la página `ficha-N.html` y el PDF en
`recursos/primaria/6/matematicas/<bloque>/<slug>/`.

**Modelo a copiar:** `herramientas/mates-6-nuevas/temas/longitud-y-area-del-circulo.py` (tema ya hecho y aprobado). Mira su resultado:
lee con la herramienta Read los PDF de `recursos/primaria/6/matematicas/geometria/longitud-y-area-del-circulo/`.

## Prohibido
- NO tocar nada fuera de tus carpetas de tema y de tus scripts en herramientas/mates-6-nuevas/temas/. Otra sesión edita a la vez el resto de la web.
- NO tocar materiales.html, índices, git (nada de commit/add). NO modificar motor.py ni cdp.mjs (si necesitas algo, haz la función en tu script).
- Chrome: usa SOLO tu puerto: `python3 herramientas/mates-6-nuevas/temas/<slug>.py --puerto <TU_PUERTO>` (`--solo 2,3` para rehacer fichas sueltas).
- Nada de imágenes específicas inventadas: solo SVG sencillo propio. Si una ficha mejoraría con una imagen de Gemini, apúntalo en tu informe final (no la pongas).

## Cómo son las fichas
- 6 fichas por tema, de menos a más (NIV[1] básico en 1, NIV[2] en 2-4, NIV[3] en 5-6). La **6 es «Repaso»** (emoji 🏆).
- Cada ficha: título + emoji, `F.recuerda(...)` corto con UN ejemplo resuelto, 3-5 ejercicios `F.ej(...)` y **2-3 `F.extra(...)`**
  (ejercicios de relleno, cada uno con `mira(...)` «Mira cómo se hace» + ítems). El motor mete los extras que caben sin añadir página.
  Objetivo: la última página entre 55 y 88 %. Si sale <55, añade extras o ejercicios; nunca infles con huecos vacíos.
- Problemas siempre con `problema(texto, letra)` (Datos · Operación · Solución). Máximo 2 problemas por ejercicio.
- Emoji al inicio de cada enunciado (variados). Evita ⚠️ ⚖️ 🛞 🍰 (manchan o no se imprimen).
- Letra: no bajes de 15 px (el motor avisa «LETRA»). En SVG, rótulos `font-size` ≥ 13 con la escala 1 (width = ancho del viewBox).
- Colores: paleta `COL` del motor (relleno suave + borde a juego), rotando de una figura a otra; en gráficos de categorías puedes usar
  algo más vivo: #f7a39b, #a9cdf5, #b4e2ad, #fde68a, #d8b4fe, #fdba74. NUNCA gris de relleno ni las palabras «gris/sombreado»
  (di «coloreado»). Si el texto nombra colores (rojo, azul…), píntalos de verdad con esos colores. Leyenda del mismo color.
  Cotas y medidas (radio, altura…) en línea oscura #333, discontinua para la altura, rótulo sin tapar la figura.
  Contorno de figuras 2-3 px, stroke-linejoin round; cuadrículas finas #c7d6cc.
- Números en formato español: punto de millares (1.250) y coma decimal (3,14) → usa `num()`, `mil()`, `euros()`. Negativos con `−` (usa `ent()`/`num()`). Grados pegados: `90°`. π = 3,14.
- Divisiones: si alguna vez dibujas una división resuelta, como en España (raya vertical solo junto al divisor y horizontal debajo). Mejor evita dibujarlas.

## Normas de contenido (las más importantes)
- **Calcula TODO lo que se imprime en Python y compruébalo con `assert`** (usa `Decimal`/`Fraction`, nunca floats para dinero/decimales).
- **El ejemplo del Recuerda y los modelos «Mira cómo se hace» NUNCA coinciden con un ítem del ejercicio** (ni sus datos ni su resultado).
- Registra las respuestas con `F.resp('12,5', ...)` tal como se escribirían: el motor avisa si salen impresas (regalo). Arregla los avisos
  (cambia números) salvo que sea una coincidencia inevitable y lo justifiques en tu informe.
- **Respuesta única**: moda sin empates si se pide «la moda», máximos sin empates, «ordena» sin valores iguales, árboles/huecos con una sola
  solución. Nada regalado: la respuesta no puede estar en el dibujo ni en el Recuerda. Un V/F no se copia literal del Recuerda. Los V/F no
  alternan V,F,V,F (`vf()` lo comprueba) y la opción correcta no cae siempre en el mismo sitio.
- En «varios pasos», el resultado no puede salir con UNA operación entre dos datos.
- Realismo: cantidades creíbles (clases ≤ 25-28 alumnos, precios reales, temperaturas reales).
- Nivel 6º de Primaria (11-12 años). Decisiones de nivel fijadas: enteros solo sumar y restar (× y ÷ con signos → ESO); regla de tres
  simple directa E inversa (compuesta → ESO); porcentajes: IVA, descuentos y aumentos (interés → ESO); combinatoria con diagrama de árbol
  y regla del producto, sin fórmulas; π = 3,14; sin notación científica.
- Contexto de lo ya hecho en 6º (no repetir, apoyarse): lee `/Users/miguelangelortegaalvarez/Desktop/academia-esparta-web/.claude/contexto/mates-6.md`
  (busca con grep tu tema y los relacionados; no hace falta leerlo entero).

## Antes de terminar
1. Todas las fichas ✅ en la salida del motor.
2. **Mira TODAS las páginas de los 6 PDF de cada tema con Read** y busca: algo pisado, cortado, rótulos fuera de sitio, huecos sin
   enunciado, sitio de respuesta demasiado pequeño, figuras feas o descuadradas.
3. **Resuelve cada ficha como el alumno**: cada pregunta tiene respuesta única, sale del material que tiene delante y no está regalada.
4. Informe final (corto, en español) con: temas y fichas hechas (título de cada una), llenado final, y una lista de DUDAS/decisiones
   tuyas (nivel, contenidos que dejaste fuera, imágenes que pedirías a Gemini). No pegues código.
