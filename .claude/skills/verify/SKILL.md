---
name: verify
description: COMPROBAR un cambio de la web academiaesparta.es antes de decir «hecho» y antes de cada commit. Usar SIEMPRE que se haya tocado una página, una ficha, una imagen, un enlace, el catálogo de Materiales o un dato de la academia, y cuando Miguel diga «compruébalo», «pruébalo», «comprobar», «¿seguro que funciona?», «¿se ve bien en el móvil?». No hace falta si solo se toca la memoria o una nota.
---

# ✅ Comprobar la web antes de decir «hecho»

Aquí el push YA publica: se comprueba **antes**.

**1 · Una línea antes de probar:** qué tiene que pasar y qué no. Sale de lo que pidió Miguel, no del código.

**2 · Toda la web por dentro** (5 segundos, siempre entera: borrar un fichero rompe otras páginas):
```bash
node .claude/skills/verify/comprobar.mjs
```
Enlaces, imágenes, audios, PDF y anclas que no existen (también por mayúsculas: el Mac las perdona, la web no) · teléfono, WhatsApp, correo, inscripción, dirección, horario, año y reseñas iguales en todas partes · Materiales, índices y buscador al día. Con un ❌ nuevo se para y se arregla.
- Si un dato de la academia cambia de verdad, se cambia también en `DATOS`, arriba del comprobador.
- Si dice «Sin actualizar»: `node generar-indices-recursos.mjs` y `node anadir-seo-fichas.mjs`, y repetir.
- Enlaces a otras webs: añadir `--fuera`. Solo informa; que falle otra web no para nada.

**3 · Abrir lo tocado** en móvil y ordenador (12 páginas, menos de 1 minuto):
```bash
node .claude/skills/verify/mirar.mjs            # las tocadas; o las que se le digan: index.html …
```
Avisa de errores, imágenes rotas y cosas que se salen por los lados. **Luego hay que MIRAR las capturas**: el programa no sabe si algo ha quedado feo o tapado. Si se tocó un botón, menú o juego, pulsarlo además en el navegador de Claude.

**4 · Si son fichas,** además: PDF rehecho si cambió la ficha, y mirar sus hojas (normas en `.claude/contexto/formato-nuevo.md`). Que los ejercicios estén bien se repasa aparte: esto no lo ve.

**5 · Después de publicar** (con su «sí»), a los 1-2 minutos:
```bash
node .claude/skills/verify/comprobar.mjs --publicado index.html
```
y abrir la página real en el navegador de Claude. Si los permisos lo tienen bloqueado (así estaba el 25-dic), no buscar otro camino: decirle a Miguel que la abra él. Si a los 10 minutos sale la versión anterior, mirar el despliegue de Pages.

**6 · Decírselo a Miguel**, corto, con captura si cambia algo que se ve:
```
✅ El botón de WhatsApp abre el número bueno en las 18 páginas
❌ …                      (si algo falla, se dice)
👀 No he podido probar: iPhone de verdad (Safari), impresora
```
Lo que no se ha podido probar se dice SIEMPRE.

## Si sale un error
De lo que acabo de tocar → se arregla y se repite desde el paso 2. De otra cosa → se le cuenta a Miguel y no se toca sin su OK.

## Al acabar, SIEMPRE, también si la prueba falla
Cerrar todo lo que abrí (navegador oculto, servidor local), por su número de proceso, nunca `pkill`/`killall`. `mirar.mjs` cierra lo suyo solo, aunque se corte a medias.

## ⛔ Prohibido
- Enviar formularios, inscripciones o WhatsApp «para probar».
- Cambiar la prueba, o `DATOS`, para que salga bien. Decir «debería funcionar».
- Commit o push sin su «sí». Nunca `git add -A`.
- Escribir aquí nada privado: esta carpeta es pública (el repositorio y la web la enseñan).
