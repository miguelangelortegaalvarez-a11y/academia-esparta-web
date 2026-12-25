// Abre páginas de la web EN LOCAL con Chrome escondido, en móvil y ordenador. Solo mira: no pulsa ni envía nada.
//   node .claude/skills/verify/mirar.mjs [página.html …]     sin páginas = las tocadas y sin publicar (máx. 12)
//   --raiz CARPETA → otra copia de la web (versiones antiguas)
import { readFileSync, writeFileSync, mkdtempSync, mkdirSync, statSync, rmSync } from 'fs';
import { join, dirname, normalize, extname } from 'path';
import { tmpdir } from 'os';
import { fileURLToPath } from 'url';
import { execFileSync, spawn } from 'child_process';
import { createServer } from 'http';

const args = process.argv.slice(2), iR = args.indexOf('--raiz');
const RAIZ = iR >= 0 ? args.splice(iR, 2)[1] : join(dirname(fileURLToPath(import.meta.url)), '../../..');
let paginas = args.filter(a => !a.startsWith('--'));
if (!paginas.length) {
  const g = (...a) => execFileSync('git', ['-C', RAIZ, ...a, '-z'], { encoding: 'utf8', maxBuffer: 1e9 }).split('\0').filter(Boolean);
  const t = [...new Set([...g('diff', '--name-only', '--diff-filter=d', 'origin/main'), ...g('ls-files', '-o', '--exclude-standard')])].filter(f => f.endsWith('.html') && !/^(_pendiente|herramientas|juegos)\//.test(f));
  paginas = t.length <= 12 ? t : Array.from({ length: 12 }, (_, i) => t[Math.floor(i * t.length / 12)]);
  if (t.length > 12) console.log(`👀 Hay ${t.length} páginas tocadas: miro 12 repartidas. Las demás NO se han abierto.`);
}
if (!paginas.length) { console.log('No hay páginas tocadas. Dime cuáles: node …/mirar.mjs index.html'); process.exit(0); }

const TIPO = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.pdf': 'application/pdf', '.mp3': 'audio/mpeg', '.m4a': 'audio/mp4' };
const srv = createServer((q, r) => {
  try {
    let f = normalize(join(RAIZ, decodeURIComponent(q.url.split('?')[0])));
    if (!f.startsWith(RAIZ)) throw 0;
    if (statSync(f).isDirectory()) f = join(f, 'index.html');
    r.writeHead(200, { 'content-type': TIPO[extname(f).toLowerCase()] || 'application/octet-stream' }).end(readFileSync(f));
  } catch { r.writeHead(404).end(); }
}).listen(0, '127.0.0.1');
await new Promise(r => srv.once('listening', r));
const base = `http://127.0.0.1:${srv.address().port}/`;

const salida = join(tmpdir(), 'web-capturas'); rmSync(salida, { recursive: true, force: true }); mkdirSync(salida);
const perfil = mkdtempSync(join(tmpdir(), 'web-chrome-'));
// Chrome va unido a este programa por un cable (pipe): si el programa muere, aunque sea de golpe, Chrome se cierra solo
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--remote-debugging-pipe', `--user-data-dir=${perfil}`, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: ['ignore', 'ignore', 'ignore', 'pipe', 'pipe'] });
const ws = { send: t => chrome.stdio[3].write(t + '\0'), onmessage: () => {} };
chrome.stdio[3].on('error', () => {});
let trozos = [];
chrome.stdio[4].on('data', d => {
  for (let i; (i = d.indexOf(0)) >= 0; d = d.subarray(i + 1)) { trozos.push(d.subarray(0, i)); const t = Buffer.concat(trozos).toString(); trozos = []; ws.onmessage({ data: t }); }
  if (d.length) trozos.push(d);
});
// Cerrar SIEMPRE lo abierto, solo lo nuestro: al acabar, al fallar, con Ctrl+C o si se atasca
let cerrando = false;
const cerrar = () => { if (cerrando) return; cerrando = true; chrome.kill('SIGKILL'); srv.close(); srv.closeAllConnections?.(); try { rmSync(perfil, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); } catch { /* lo limpia el Mac */ } };
process.on('exit', cerrar);
for (const x of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(x, () => process.exit(130));
chrome.on('error', e => { console.log('❌ Chrome no arranca: ' + e.message); process.exit(1); });
chrome.on('exit', () => { if (!cerrando) { console.log('❌ Chrome se ha cerrado a medias'); process.exit(1); } });
setTimeout(() => { console.log('❌ Atascado: lo corto a los 4 minutos'); process.exit(1); }, 240000).unref();
let n = 0; const espera = new Map(); const oyentes = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { const p = espera.get(m.id); espera.delete(m.id); m.error ? p.no(new Error(m.error.message)) : p.ok(m.result); } else oyentes.get(m.sessionId)?.(m); };
const pausa = ms => new Promise(r => setTimeout(r, ms));

// Lo que se ejecuta dentro de la página: recorrerla entera y medir
const MEDIR = `(async()=>{
  const H=()=>document.documentElement.scrollHeight;
  for(let y=0;y<Math.min(H(),40000);y+=innerHeight*.8){scrollTo({top:y,behavior:'instant'});await new Promise(r=>setTimeout(r,120));}
  scrollTo({top:0,behavior:'instant'});await new Promise(r=>setTimeout(r,500));
  const W=document.documentElement.clientWidth, sale=[];
  // Se perdona lo que está dentro de algo que se desliza o de una ventanita propia; si quien recorta es una sección
  // de lado a lado, el texto queda cortado de verdad aunque la página no se mueva
  const recorta=e=>{for(let p=e.parentElement;p&&p!==document.body&&p!==document.documentElement;p=p.parentElement){const c=getComputedStyle(p),q=p.getBoundingClientRect();if(c.position==='fixed'||/auto|scroll/.test(c.overflowX))return true;if(c.overflowX!=='visible'&&q.left>=-2&&q.right<=W+2&&q.width<W-8)return true;}return false;};
  for(const e of document.body.querySelectorAll('*')){
    if(e.closest('svg')&&e.tagName!=='svg')continue;
    const propio=[...e.childNodes].some(t=>t.nodeType===3&&t.textContent.trim())||/^(IMG|svg|TABLE|INPUT|BUTTON|IFRAME)$/.test(e.tagName);
    if(!propio||e.closest('[aria-hidden=true]'))continue;
    const r=e.getBoundingClientRect(),s=getComputedStyle(e);
    if(r.width<2||r.height<2||s.visibility==='hidden'||+s.opacity===0||s.position==='fixed')continue;
    if((r.right>W+2||r.left<-2)&&!recorta(e))sale.push(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+' «'+(e.textContent||e.alt||'').trim().replace(/\\s+/g,' ').slice(0,40)+'» '+Math.round(Math.max(r.right-W,-r.left))+' px');
  }
  return {ancho:W,total:document.documentElement.scrollWidth,sale:sale.slice(0,5),nSale:sale.length,
    rotas:[...document.images].filter(i=>i.complete&&!i.naturalWidth&&(i.currentSrc||i.getAttribute('src'))).map(i=>i.getAttribute('src')),
    vacia:document.body.innerText.trim().length<20,alto:H()};
})()`;

let mal = 0;
try {
  // Seis a la vez: rápido y sin ahogar el Mac
  const cola = paginas.flatMap(p => [[p, 'móvil', 360, 780, true], [p, 'ordenador', 1280, 800, false]]);
  await Promise.all(Array.from({ length: 6 }, async () => { for (let t; (t = cola.shift());) {
    const [p, nombre, w, h, movil] = t;
    const { targetId } = await new Promise((ok, no) => { espera.set(++n, { ok, no }); ws.send(JSON.stringify({ id: n, method: 'Target.createTarget', params: { url: 'about:blank' } })); });
    const { sessionId } = await new Promise((ok, no) => { espera.set(++n, { ok, no }); ws.send(JSON.stringify({ id: n, method: 'Target.attachToTarget', params: { targetId, flatten: true } })); });
    const pide = (method, params = {}) => new Promise((ok, no) => { espera.set(++n, { ok, no }); ws.send(JSON.stringify({ id: n, method, params, sessionId })); });
    const err = new Set(); let cargada; const carga = new Promise(r => cargada = r);
    const nuestro = u => !u || (u.startsWith(base) && !u.endsWith('/favicon.ico'));
    oyentes.set(sessionId, m => {
      const q = m.params;
      if (m.method === 'Page.loadEventFired') cargada();
      if (m.method === 'Runtime.exceptionThrown') err.add('Error de código: ' + (q.exceptionDetails.exception?.description || q.exceptionDetails.text).split('\n')[0]);
      if (m.method === 'Runtime.consoleAPICalled' && q.type === 'error') err.add('Consola: ' + q.args.map(a => a.value ?? a.description).join(' ').slice(0, 200));
      if (m.method === 'Log.entryAdded' && q.entry.level === 'error' && nuestro(q.entry.url)) err.add('Consola: ' + q.entry.text.slice(0, 160) + ' ' + (q.entry.url || ''));
      if (m.method === 'Network.responseReceived' && q.response.status >= 400 && nuestro(q.response.url)) err.add(`No carga (${q.response.status}): ${q.response.url.replace(base, '')}`);
    });
    for (const d of ['Page', 'Runtime', 'Log', 'Network']) await pide(d + '.enable');
    await pide('Network.setBlockedURLs', { urls: ['*umami.academiaesparta.es*'] });   // no ensuciar las visitas
    await pide('Emulation.setFocusEmulationEnabled', { enabled: true });               // que las animaciones corran en todas
    await pide('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: movil ? 2 : 1, mobile: movil });
    const nav = await pide('Page.navigate', { url: base + p.split('/').map(encodeURIComponent).join('/') });
    if (nav.errorText) err.add('No abre: ' + nav.errorText);
    await Promise.race([carga, pausa(20000).then(() => err.add('Tarda más de 20 s en cargar'))]);
    await pausa(900);
    const r = (await pide('Runtime.evaluate', { expression: MEDIR, awaitPromise: true, returnByValue: true })).result.value;
    if (!r) err.add('No se ha podido medir la página');
    else {
      if (r.vacia) err.add('Página casi vacía');
      if (r.total > r.ancho + 2) err.add(`La página se mueve hacia los lados: ${r.total - r.ancho} px de más`);
      if (r.nSale) err.add(`Se sale por un lado (${r.nSale}): ${r.sale.join(' | ')}`);
      if (r.rotas.length) err.add('Imágenes rotas: ' + [...new Set(r.rotas)].slice(0, 5).join(', '));
    }
    const foto = join(salida, p.replace(/\.html$/, '').replace(/\//g, '_') + (movil ? '-movil' : '-ordenador') + '.png');
    // Pantalla a pantalla y todo junto en una lámina (de golpe, la portada se estira y sale negra)
    const vh = await pide('Runtime.evaluate', { expression: 'innerHeight' }).then(x => x.result.value), alto = r?.alto || vh;
    const cuantas = Math.min(Math.ceil(alto / vh), 24), tiras = [];
    for (let i = 0; i < cuantas; i++) {
      await pide('Runtime.evaluate', { expression: `scrollTo({top:${i * vh},behavior:'instant'})` }); await pausa(250);
      tiras.push((await pide('Page.captureScreenshot', { format: 'jpeg', quality: 70 })).data);
    }
    if (alto / vh > 24) console.log(`👀 ${p} · ${nombre}: es larguísima, la lámina enseña solo las 24 primeras pantallas`);
    const an = movil ? 260 : 620, col = Math.min(movil ? 6 : 3, cuantas);
    await pide('Page.navigate', { url: 'about:blank' });
    await pide('Emulation.setDeviceMetricsOverride', { width: col * (an + 10) + 10, height: 600, deviceScaleFactor: 1, mobile: false });
    const lam = await pide('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async()=>{document.body.style.cssText='margin:0;padding:10px;background:#999;display:grid;gap:10px;align-items:start;grid-template-columns:repeat(${col},${an}px)';for(const d of ${JSON.stringify(tiras)}){const i=new Image();i.style.width='100%';i.src='data:image/jpeg;base64,'+d;await i.decode();document.body.append(i);}return document.body.scrollHeight})()` });
    const { data } = await pide('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: col * (an + 10) + 10, height: lam.result.value, scale: 1 } });
    writeFileSync(foto, Buffer.from(data, 'base64'));
    if (err.size) mal++;
    console.log(`${err.size ? '❌' : '✅'} ${p} · ${nombre}${[...err].map(e => '\n     ' + e).join('')}`);
    await new Promise((ok, no) => { espera.set(++n, { ok, no: ok }); ws.send(JSON.stringify({ id: n, method: 'Target.closeTarget', params: { targetId } })); });
  } }));
} finally { cerrar(); }
console.log(`\nCapturas (hay que MIRARLAS): ${salida}`);
process.exitCode = mal ? 1 : 0;
