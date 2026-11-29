// node cdp.mjs <puerto> <trabajos.json> <salida.json>
// trabajos: [{file, js?, pdf?}] → abre cada fichero en Chrome headless, evalúa js y/o imprime PDF.
import { spawn } from 'child_process'; import fs from 'fs';
const [port, jobsf, outf] = process.argv.slice(2);
const jobs = JSON.parse(fs.readFileSync(jobsf, 'utf8'));
const prof = '/tmp/sexto/tmp/prof' + port;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless=new', '--remote-debugging-port=' + port, '--user-data-dir=' + prof, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
let list = null;
for (let i = 0; i < 40 && !list; i++) { await new Promise(r => setTimeout(r, 300)); try { list = await (await fetch('http://127.0.0.1:' + port + '/json')).json(); } catch (e) {} }
const ws = new WebSocket(list.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);
let id = 0; const pend = {}; const waiters = [];
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; } if (m.method === 'Page.loadEventFired') waiters.splice(0).forEach(f => f()); };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1000, height: 1200, deviceScaleFactor: 1, mobile: false });
const out = [];
for (const j of jobs) {
  const loaded = new Promise(r => waiters.push(r));
  await send('Page.navigate', { url: 'file://' + j.file }); await loaded;
  await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>new Promise(r=>setTimeout(r,150)))', awaitPromise: true });
  const o = { file: j.file };
  if (j.js) { const r = await send('Runtime.evaluate', { expression: j.js, returnByValue: true }); o.v = r.result.result ? r.result.result.value : null; if (r.result.exceptionDetails) o.err = JSON.stringify(r.result.exceptionDetails).slice(0, 400); }
  if (j.pdf) {
    await send('Emulation.setEmulatedMedia', { media: 'print' });
    const r = await send('Page.printToPDF', { printBackground: true, preferCSSPageSize: true, displayHeaderFooter: false, marginTop: 0, marginBottom: 0, marginLeft: 0, marginRight: 0 });
    fs.writeFileSync(j.pdf, Buffer.from(r.result.data, 'base64'));
    await send('Emulation.setEmulatedMedia', { media: '' });
  }
  out.push(o);
}
fs.writeFileSync(outf, JSON.stringify(out));
ws.close(); chrome.kill(); process.exit(0);
