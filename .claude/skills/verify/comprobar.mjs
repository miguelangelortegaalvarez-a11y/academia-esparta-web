// Comprobador de la web (solo lee, no cambia nada).
//   node .claude/skills/verify/comprobar.mjs                → toda la web por dentro (segundos)
//   node .claude/skills/verify/comprobar.mjs --fuera        → enlaces a otras webs (solo informa)
//   node .claude/skills/verify/comprobar.mjs --publicado index.html …  → ¿la web real es ya la de HEAD?
//   --raiz CARPETA  → mirar otra copia de la web (para probar versiones antiguas)
import { readFileSync, readdirSync, existsSync, mkdtempSync, mkdirSync, writeFileSync, copyFileSync, rmSync } from 'fs';
import { join, dirname, posix } from 'path';
import { tmpdir } from 'os';
import { fileURLToPath } from 'url';
import { execFileSync } from 'child_process';

// ── Datos de la academia: si uno cambia DE VERDAD, se cambia aquí y en toda la web a la vez ──
const DATOS = {
  dominio: 'https://academiaesparta.es',
  telefono: '659407023',
  correo: 'academiaesparta2012@gmail.com',
  inscripcion: 'https://shadow.academiaesparta.es/inscripcion',
  calle: 'Rafael Quintana Rosado 8',
  cp: '29620',
  horas: ['16:00-22:00', '16:00-20:00', '9:00-14:00'],   // clases L-J, clases V, atención
  desde: '2009',
};

const args = process.argv.slice(2);
const iR = args.indexOf('--raiz');
const RAIZ = iR >= 0 ? args[iR + 1] : join(dirname(fileURLToPath(import.meta.url)), '../../..');
const git = (...a) => execFileSync('git', ['-C', RAIZ, ...a], { encoding: 'utf8', maxBuffer: 1e9, stdio: ['ignore', 'pipe', 'ignore'] });
const lista = (...a) => git(...a, '-z').split('\0').filter(Boolean);

// ── ¿Está publicada ya la versión nueva? ──
if (args.includes('--publicado')) {
  let mal = 0;
  for (const p of args.filter(a => !a.startsWith('--'))) {
    const r = await fetch(`${DATOS.dominio}/${p}?v=${Date.now()}`, { signal: AbortSignal.timeout(15000) }).catch(e => ({ status: e.message }));
    const igual = r.status === 200 && Buffer.from(await r.arrayBuffer()).equals(execFileSync('git', ['-C', RAIZ, 'show', `HEAD:${p}`], { maxBuffer: 1e9 }));
    if (!igual) mal++;
    console.log(igual ? `✅ ${p}: publicada y es la nueva` : `❌ ${p}: ${r.status === 200 ? 'todavía sale la versión anterior' : 'no abre (' + r.status + ')'}`);
  }
  process.exit(mal ? 1 : 0);
}

// ── Ficheros. Lista exacta: el Mac perdona mayúsculas (Foto.JPG = foto.jpg), la web publicada NO ──
const conGit = existsSync(join(RAIZ, '.git'));
const andar = d => readdirSync(join(RAIZ, d), { withFileTypes: true }).flatMap(e => e.isDirectory() ? andar(posix.join(d, e.name)) : [posix.join(d, e.name)]);
const enDisco = f => existsSync(join(RAIZ, f));
const guardados = new Set(conGit ? lista('ls-files').filter(enDisco) : andar(''));
const sinGuardar = new Set(conGit ? lista('ls-files', '-o', '--exclude-standard') : []);
const existe = f => guardados.has(f) || sinGuardar.has(f);
const FUERA_DE_WEB = /^(_pendiente|herramientas|juegos|interno|\.claude)\/|^google\w+\.html$/;
const paginas = [...guardados, ...sinGuardar].filter(f => f.endsWith('.html') && !FUERA_DE_WEB.test(f));
const leer = f => readFileSync(join(RAIZ, f), 'utf8');

const fallos = new Map(), avisos = new Map(), externos = new Map();
const apunta = (m, que, donde) => { if (!m.has(que)) m.set(que, new Set()); m.get(que).add(donde); };
const deco = s => s.replace(/&amp;/g, '&').replace(/&#0?39;/g, "'").replace(/&quot;/g, '"');

const anclas = new Map();
const idsDe = f => {
  if (!anclas.has(f)) anclas.set(f, new Set([...leer(f).matchAll(/\b(?:id|name)\s*=\s*\\?["']([^"'\\]+)/g)].map(m => m[1])));
  return anclas.get(f);
};

function mirarEnlace(pag, crudo, tipo) {
  let u = deco(crudo.trim());
  if (!u || /^(data:|javascript:|blob:|about:|#$)/i.test(u) || /\$\{|^\s*['"+]/.test(u)) return;
  if (/^(tel:|mailto:|whatsapp:)/i.test(u)) return;                 // se miran en «datos»
  if (u.startsWith('//')) u = 'https:' + u;
  if (/^https?:/i.test(u)) {
    const propio = u.replace(/^https?:\/\/(www\.)?academiaesparta\.es(?=[\/#?]|$)/i, '');
    if (propio === u) { if (tipo !== 'script') apunta(externos, u, pag); return; }
    u = propio || '/';
  }
  let [ruta, ancla] = u.split('#');
  ruta = ruta.split('?')[0];
  try { ruta = decodeURIComponent(ruta); ancla = ancla && decodeURIComponent(ancla); } catch { /* se queda como está */ }
  let f = ruta === '' ? pag : ruta.startsWith('/') ? posix.normalize(ruta.slice(1) || '.') : posix.normalize(posix.join(posix.dirname(pag), ruta));
  if (f === '.' || f.endsWith('/')) f = f === '.' ? 'index.html' : f + 'index.html';
  if (!existe(f)) {
    if (existe(f + '/index.html')) f += '/index.html';
    else if (existe(f + '.html')) f += '.html';                      // GitHub Pages lo abre igual
    else return apunta(fallos, `No existe: ${f}${enDisco(f) ? '  (en el Mac sí: mayúsculas distintas, o git lo ignora)' : ''}`, pag);
  }
  if (sinGuardar.has(f)) apunta(avisos, `Acuérdate de meterlo en el commit: ${f}`, pag);
  if (ancla && f.endsWith('.html') && ancla !== 'top' && !idsDe(f).has(ancla)) apunta(fallos, `Ancla que no lleva a ningún sitio: ${f}#${ancla}`, pag);
}

// ── 1 · Enlaces, imágenes, audios y PDF de cada página ──
const NUMEROS_DE_THREE = new Set(['939524096', '947912704']); // constantes de Three.js (0x38000000 y 0x38800000) que parecen teléfonos
const RUTA_EN_CODIGO = /["'`]((?:\.{0,2}\/)*[\w\-./]+\.(?:html|pdf|png|jpe?g|webp|svg|gif|m4a|mp3|json|woff2|css|js))(?:\?[^"'`]*)?["'`]/gi;
for (const p of paginas) {
  const html = leer(p).replace(/<!--[\s\S]*?-->/g, '');
  const sinCodigo = html.replace(/url\(\s*"data:[^"]*"\s*\)|url\(\s*'data:[^']*'\s*\)/gi, '').replace(/(<script\b[^>]*>)[\s\S]*?<\/script>/gi, '$1');
  const codigo = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map(m => m[1]).join('\n').replace(/\\\//g, '/');
  for (const m of sinCodigo.matchAll(/\s(href|src|poster|data-src)\s*=\s*(?:"([^"]*)"|'([^']*)')/gi)) mirarEnlace(p, m[2] ?? m[3], 'html');
  for (const m of sinCodigo.matchAll(/\ssrcset\s*=\s*"([^"]*)"/gi)) m[1].split(',').forEach(s => mirarEnlace(p, s.trim().split(/\s+/)[0], 'html'));
  for (const m of sinCodigo.matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/gi)) mirarEnlace(p, m[1], 'html');
  for (const m of sinCodigo.matchAll(/(?:property|name)="(?:og:image|og:url|twitter:image)"\s+content="([^"]*)"/gi)) mirarEnlace(p, m[1], 'html');
  for (const m of codigo.matchAll(RUTA_EN_CODIGO)) if (m[1].includes('/')) mirarEnlace(p, m[1], 'script');
  for (const m of codigo.matchAll(/https:\/\/academiaesparta\.es[^"'`\s<\\]*/g)) mirarEnlace(p, m[0], 'script');

  // ── 2 · Datos de la academia ──
  const todo = deco(html);
  const mal = (que, v) => apunta(fallos, `${que} distinto: «${v}»`, p);
  for (const m of todo.matchAll(/["'(]tel:([+\d][^"')]*)/g)) if (m[1].replace(/\D/g, '').replace(/^34(?=\d{9}$)/, '') !== DATOS.telefono) mal('Teléfono', m[1]);
  for (const m of todo.matchAll(/(?:wa\.me\/|whatsapp\.com\/send\/?\?phone=|whatsapp:\/\/send\?phone=)(\+?\d*)/g)) if (m[1].replace('+', '') !== '34' + DATOS.telefono) mal('WhatsApp', m[1]);
  for (const m of todo.matchAll(/mailto:([^"'?]+)/g)) if (m[1] !== DATOS.correo) mal('Correo', m[1]);
  for (const m of todo.matchAll(/(?:https?:\/\/)?[a-z.]*\.academiaesparta\.es\/inscripcion(?!-servicios)[^\s"'<)]*/g)) if (!DATOS.inscripcion.endsWith(m[0].replace(/^https?:\/\//, '').replace(/[.,;]$/, ''))) mal('Dirección de inscripción', m[0]);
  if (!p.startsWith('recursos/')) for (const m of todo.matchAll(/(?<![\d.\-\/])(?:\+34 ?)?([679]\d{2}(?: ?\d{3} ?\d{3}| ?\d{2} ?\d{2} ?\d{2}))(?![\d.])/g)) if (m[1].replace(/ /g, '') !== DATOS.telefono && !NUMEROS_DE_THREE.has(m[0])) mal('Teléfono', m[0]);
  for (const m of todo.matchAll(/(?<![^\s,"'(>])[^\s,"'(>]*[ +]Quintana[^<",·)]{0,18}/g)) if (!m[0].replace(/\+/g, ' ').replace('Rosado, 8', 'Rosado 8').includes(DATOS.calle)) mal('Calle', m[0]);
  for (const m of todo.matchAll(/(\d{5}) Torremolinos|"postalCode":\s*"(\d+)"/g)) if ((m[1] ?? m[2]) !== DATOS.cp) mal('Código postal', m[1] ?? m[2]);
  if (!p.startsWith('recursos/')) for (const m of todo.matchAll(/(\d{1,2}:\d{2})(?:\s*h)?\s*(?:–|-|a(?: las)?)\s*(\d{1,2}:\d{2})/g)) if (!DATOS.horas.includes(`${m[1].replace(/^0/, '')}-${m[2]}`)) mal('Horario', m[0]);
  for (const m of todo.matchAll(/(?:academia|foundingDate|torremolinos)[^<.]{0,40}?(?:desde|foundingDate"?:\s*")\s*(?:el año |el )?(20[01]\d)/gi)) if (m[1] !== DATOS.desde) mal('Año de inicio', m[0]);
  const can = todo.match(/<link[^>]*rel="canonical"[^>]*href="([^"]+)"/);
  const suya = `${DATOS.dominio}/${p.replace(/(^|\/)index\.html$/, '$1')}`;
  if (can && can[1].startsWith(DATOS.dominio) && can[1] !== suya) apunta(fallos, 'La dirección que la página declara a Google (canonical) no es la suya', `${p} → ${can[1]}`);
}
// CSS sueltos
for (const f of guardados) if (f.endsWith('.css') && !FUERA_DE_WEB.test(f)) for (const m of leer(f).matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/gi)) mirarEnlace(f, m[1], 'html');
// Cifras que tienen que ser la misma en todas partes
const textos = [...paginas.filter(p => !p.startsWith('recursos/')), ...(existe('llms.txt') ? ['llms.txt'] : [])];
for (const [que, re] of [['reseñas de Google', /(\d+)\+? reseñas|"reviewCount":\s*"?(\d+)/g], ['nota de Google', /"ratingValue":\s*"?([\d.,]+)|(\d,\d) ?(?:★|·|de 5|\/5)/g], ['número de fichas', /más de (\d\.?\d{3}) fichas/gi]]) {
  const v = new Map();
  for (const p of textos) for (const m of leer(p).matchAll(re)) apunta(v, (m[1] ?? m[2]).replace(/^(\d)\.(\d)$/, '$1,$2'), p);
  if (v.size > 1) apunta(fallos, `No coincide el dato «${que}»`, [...v].map(([k, d]) => `${k} (${[...d].join(', ')})`).join('  ≠  '));
}
if (existe('llms.txt')) for (const m of leer('llms.txt').matchAll(/https?:\/\/[^\s)>\]]+/g)) mirarEnlace('llms.txt', m[0].replace(/[.,;]$/, ''), 'html');

// ── 3 · Catálogo de fichas: Materiales, índices y buscador al día ──
if (existe('materiales.html') && existe('generar-indices-recursos.mjs')) {
  const mat = leer('materiales.html');
  const objeto = n => { const i = mat.indexOf(`const ${n} = {`); if (i < 0) return {}; const d = mat.indexOf('{', i); let k = 0, j = d; for (; j < mat.length; j++) { if (mat[j] === '{') k++; else if (mat[j] === '}' && !--k) break; } return (0, eval)('(' + mat.slice(d, j + 1) + ')'); };
  const REC = objeto('RECURSOS'), ASIG = objeto('ASIGNATURAS'), LET = objeto('LETRAS_INFO');
  const registradas = new Set();
  for (const [clave, r] of Object.entries(REC)) {
    const [a, c, b, s] = clave.split('|');
    if (!ASIG[a]?.curriculum?.[c]?.bloques?.[b]?.subBloques?.includes(s)) apunta(fallos, 'Tema con fichas que NO sale en Materiales (el nombre no coincide con el del menú)', clave);
    for (const f of r.fichas) for (const x of [f.archivo, f.interactiva].filter(Boolean)) { registradas.add(r.ruta + x); mirarEnlace('materiales.html', r.ruta + x, 'html'); }
    if (r.vista === 'letras') r.fichas.forEach(f => LET[f.archivo] && mirarEnlace('materiales.html', r.ruta + LET[f.archivo].pdf, 'html'));
    if (r.vista === 'vf') r.fichas.forEach(f => mirarEnlace('materiales.html', r.ruta + (r.pdfPre || 'comprension-') + f.archivo.replace('_opciones', '').replace('.html', '') + '-1-primaria.pdf', 'html'));
  }
  for (const p of paginas) if (/^recursos\/primaria\//.test(p) && !p.endsWith('index.html') && !registradas.has(p)) apunta(avisos, 'Ficha que existe pero no está en Materiales ni en el buscador', p);

  // El generador de la casa se ejecuta en una carpeta temporal y se compara: aquí no se toca nada
  const tmp = mkdtempSync(join(tmpdir(), 'web-indices-'));
  try {
    for (const f of ['materiales.html', 'generar-indices-recursos.mjs']) copyFileSync(join(RAIZ, f), join(tmp, f));
    const indices = new Set(Object.keys(REC).map(k => k.split('|')).map(([a, c]) => `recursos/primaria/${c}/${a}/index.html`));
    indices.forEach(i => mkdirSync(join(tmp, dirname(i)), { recursive: true }));
    try { execFileSync(process.execPath, [join(tmp, 'generar-indices-recursos.mjs')], { stdio: 'ignore' }); } catch { /* sale con 1: en la carpeta temporal no están las fichas */ }
    for (const f of [...indices, 'buscador-fichas.json']) {
      if (!existsSync(join(tmp, f))) { if (f !== 'buscador-fichas.json' || existe(f)) apunta(fallos, 'El generador de índices ha fallado', f); }
      else if (!existe(f) || leer(f) !== readFileSync(join(tmp, f), 'utf8')) apunta(fallos, 'Sin actualizar (falta pasar: node generar-indices-recursos.mjs)', f);
    }
  } finally { rmSync(tmp, { recursive: true, force: true }); }
}

// ── 4 · Lo tocado y sin publicar: ficha cambiada con su PDF viejo ──
if (conGit) {
  const tocados = new Set([...lista('diff', '--name-only', '--diff-filter=d', 'origin/main'), ...sinGuardar]);
  for (const p of tocados) if (/^recursos\/.*\.html$/.test(p) && !p.endsWith('index.html'))
    for (const m of leer(p).matchAll(/class="pdf-btn"[^>]*href="([^"]+\.pdf)"/g))
      if (!tocados.has(posix.join(posix.dirname(p), m[1]))) apunta(avisos, 'Ficha cambiada pero su PDF es el de antes (¿hay que rehacerlo?)', p);
}

// ── Enlaces a otras webs: aparte, solo informa, nunca da la prueba por fallada ──
if (args.includes('--fuera')) {
  const urls = [...externos.keys()].filter(u => !/^https:\/\/(wa\.me|fonts\.(googleapis|gstatic)\.com\/?$)/.test(u));
  console.log(`Enlaces a otras webs: ${urls.length}`);
  const cola = [...urls];
  await Promise.all(Array.from({ length: 6 }, async () => {
    for (let u; (u = cola.pop());) {
      const r = await fetch(u, { headers: { 'user-agent': 'Mozilla/5.0' }, signal: AbortSignal.timeout(15000) }).catch(e => ({ status: e.cause?.code || e.name }));
      r.body?.cancel?.();
      const d = [...externos.get(u)];
      if (r.status === 404 || r.status === 410 || typeof r.status === 'string') console.log(`❌ ${r.status}  ${u}  (en ${d[0]}${d.length > 1 ? ` y ${d.length - 1} más` : ''})`);
      else if (r.status >= 400) console.log(`👀 ${r.status}  ${u}  (esa web no deja mirarlo así: abrirlo a mano)`);
    }
  }));
  process.exit(0);
}

const pinta = (m, icono) => { for (const [q, d] of m) { const l = [...d]; console.log(`${icono} ${q}\n     en ${l.slice(0, 4).join('\n        ')}${l.length > 4 ? `\n        … y ${l.length - 4} más` : ''}`); } };
pinta(fallos, '❌'); pinta(avisos, '👀');
console.log(`\n${fallos.size ? '❌' : '✅'} ${paginas.length} páginas miradas · ${fallos.size} fallos · ${avisos.size} avisos`);
process.exitCode = fallos.size ? 1 : 0;
