"""Motor de fichas NUEVAS de 6º de Mates (formato nuevo: marco, Nunito, Recuerda verde, PDF).

Uso desde un tema:   python3 temas/<slug>.py [--puerto 99xx] [--solo N]
Cada tema define TEMA = Tema(...) y fichas con F = TEMA.ficha(n, titulo, emoji, nivel, desc).
  F.recuerda(html)            → caja Recuerda (opcional)
  F.ej(emoji, enunciado, cuerpo)   → ejercicio numerado
  F.extra(emoji, enunciado, cuerpo) → ejercicio de RELLENO (va al final, solo si cabe sin añadir página;
                                     se meten de uno en uno hasta llenar la última página 55-88 %)
  F.resp(*cadenas)            → respuestas tal como se escribirían: avisa si salen impresas en la ficha
Todo lo que se imprime se calcula en el tema y se comprueba con assert.
"""
import html as H
import json
import os
import re
import subprocess
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

WEB = Path('/Users/miguelangelortegaalvarez/Desktop/academia-esparta-web')
RAIZ = WEB / 'recursos' / 'primaria' / '6' / 'matematicas'
TMP = Path('/tmp/sexto/tmp')
BASE = 'https://academiaesparta.es/'

# ───────────────────────── formato de números ─────────────────────────
MENOS = '−'


def mil(n):
    """Entero con punto de millares (desde 4 cifras: 1.250)."""
    n = int(n)
    neg = n < 0
    s = str(abs(n))
    out = ''
    while len(s) > 3:
        out = '.' + s[-3:] + out
        s = s[:-3]
    return (MENOS if neg else '') + s + out


def num(x, nd=None):
    """Número en formato español: 1.234,5 · −3 · 0,25. nd = decimales fijos (2 para euros)."""
    if isinstance(x, Fraction):
        assert x.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 1000) or nd is not None, x
        x = Decimal(x.numerator) / Decimal(x.denominator)
    d = Decimal(str(x))
    if nd is not None:
        d = d.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)
    else:
        d = d.normalize()
    neg = d < 0
    d = abs(d)
    s = format(d, 'f')
    if '.' in s:
        e, f = s.split('.')
    else:
        e, f = s, ''
    r = mil(int(e)) + (',' + f if f else '')
    return (MENOS if neg else '') + r


def ent(n, signo=False):
    """Entero con signo matemático (−5; +5 si signo=True)."""
    if n > 0 and signo:
        return '+' + mil(n)
    return mil(n)


def euros(x):
    return num(x, 2) + ' €'


def grados(n):
    return f'{num(n)}°'


# ───────────────────────── piezas de HTML ─────────────────────────
def cj(v=None, w=58, ok=False):
    """Caja para escribir (v = contenido ya escrito, p. ej. en el modelo)."""
    cls = 'cj ok' if (v is not None and ok) else 'cj'
    return f'<span class="{cls}" style="min-width:{w}px">{"" if v is None else v}</span>'


def ok(v, w=58):
    """Caja resuelta (verde), para el «Mira cómo se hace»."""
    return cj(v, w, ok=True)


def ln(w=120, v=None):
    cls = 'ln ok' if v is not None else 'ln'
    return f'<span class="{cls}" style="min-width:{w}px">{"" if v is None else v}</span>'


def sup(x):
    return f'<sup>{x}</sup>'


def fr(n, d):
    """Fracción apilada."""
    return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'


def b(x):
    return f'<b>{x}</b>'


def nw(x):
    return f'<span class="nw">{x}</span>'


def grid(items, cols=2, cls=''):
    return f'<div class="g g{cols} {cls}">' + ''.join(f'<div class="it">{i}</div>' for i in items) + '</div>'


def fila(x):
    return f'<div class="fl">{x}</div>'


def tabla(cab, filas, cls='', anchos=None):
    th = ''.join(f'<th>{c}</th>' for c in cab) if cab else ''
    trs = ''
    for f in filas:
        if isinstance(f, dict):  # {'ok': True, 'c': [...]}
            trs += '<tr class="ok">' + ''.join(f'<td>{c}</td>' for c in f['c']) + '</tr>'
        else:
            trs += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return f'<table class="tb {cls}">' + (f'<tr>{th}</tr>' if th else '') + trs + '</table>'


def vf(items):
    """items = [(texto, True/False)]: comprueba que hay de los dos y que no alternan V,F,V,F."""
    vals = [v for _, v in items]
    assert True in vals and False in vals, 'V/F todo igual'
    if len(vals) >= 4:
        alterna = all(vals[i] != vals[i + 1] for i in range(len(vals) - 1))
        assert not alterna, 'V/F alterna'
    return '<div class="vf">' + ''.join(
        f'<div class="vf-it"><span>{t}</span><span class="pills"><span class="pv">V</span><span class="pv">F</span></span></div>'
        for t, _ in items) + '</div>'


def opciones(ops):
    """Opciones para rodear."""
    return '<div class="ops">' + ''.join(f'<span class="op">{o}</span>' for o in ops) + '</div>'


def mira(contenido):
    return f'<div class="mira-t">Mira cómo se hace:</div><div class="mira">{contenido}</div>'


def dos(alto=130):
    return (f'<div class="dos" style="min-height:{alto}px"><div>Datos</div><div>Operación</div><div>Solución</div></div>')


def problema(texto, letra=None, alto=130):
    l = f'<b class="pl">{letra})</b> ' if letra else ''
    return f'<div class="pb"><div class="pb-t">{l}{texto}</div>{dos(alto)}</div>'


def zona(alto=90, txt=''):
    return f'<div class="zona" style="min-height:{alto}px">{txt}</div>'


def lineas(n=2):
    return '<div class="lns">' + ''.join('<div class="lnr"></div>' for _ in range(n)) + '</div>'


# colores suaves (relleno, borde)
COL = [('#fbd0cb', '#c0392b'), ('#cdeec8', '#3d8a37'), ('#cfe3fa', '#2f6fb5'),
       ('#fde9a8', '#b7791f'), ('#e9d5ff', '#7e22ce'), ('#fed7aa', '#c2410c')]
COLN = {'rojo': COL[0], 'verde': COL[1], 'azul': COL[2], 'amarillo': COL[3], 'morado': COL[4], 'naranja': COL[5]}

# ───────────────────────── estilos ─────────────────────────
CSS_BASE = r'''<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&amp;display=swap" rel="stylesheet" />
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Nunito',sans-serif;color:#25302a;background:#e9e9e9;padding:1.5rem 0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4;margin:0}
@media print{body{background:#fff;padding:0}.pagina{box-shadow:none!important}}
.pagina{position:relative;width:21cm;height:29.7cm;padding:0 1.6cm 1.6cm;margin:0 auto;background:#fff;box-shadow:0 2px 14px rgba(0,0,0,.12);overflow:hidden}
.pagina+.pagina{margin-top:1.5rem}
@media print{.pagina+.pagina{margin-top:0}}
.banda{border-bottom:2.5px solid #000;padding:.18cm 0 5px;display:flex;justify-content:space-between;align-items:flex-start;color:#000}
.banda-logo{display:block;height:1.3cm;width:auto}
.banda-lema{font:13.3px Helvetica,Arial,sans-serif;color:#000;margin-top:6px;line-height:1.2}
.banda-d{text-align:right;padding-top:.4cm}
.pill{display:inline-block;font:700 13.3px Helvetica,Arial,sans-serif;color:#000;border:1.5px solid #000;border-radius:8px;padding:2px 9px;background:#fff}
.banda-c{display:block;font:10.7px Helvetica,Arial,sans-serif;color:#6E6E6E;margin-top:4px}
.datos{display:flex;justify-content:space-between;font:13.3px Helvetica,Arial,sans-serif;color:#000;margin:14px 0 8px}
.datos span{display:flex;gap:6px;align-items:flex-end}
.datos i{display:inline-block;width:190px;border-bottom:.6px solid #6E6E6E;height:12px}
.rotulo{display:flex;align-items:center;gap:8px;margin:2px 0 14px}
.rotulo span{font:400 13.3px Helvetica,Arial,sans-serif;color:#000;text-transform:uppercase}
.rotulo b{flex:1;border-top:1px solid #C9C2B6}
.pie{position:absolute;left:1.6cm;right:1.6cm;bottom:.8cm;display:flex;justify-content:space-between;font:10.7px Helvetica,Arial,sans-serif;color:#6E6E6E;border-top:.5px solid #C9C2B6;padding-top:5px}
.topbar{width:21cm;margin:0 auto 12px;display:flex;justify-content:space-between;align-items:center;font-family:sans-serif}
.back-btn,.pdf-btn{text-decoration:none;border-radius:999px;padding:8px 16px;font-weight:700;font-size:14px}
.back-btn{color:#1F3D2B;border:1.5px solid #1F3D2B;background:#fff}
.pdf-btn{color:#fff;background:#1F3D2B}
@media print{.topbar{display:none!important}}
/* ── contenido ── */
.mz{font-family:'Nunito',sans-serif;color:#25302a;font-size:15.5px;line-height:1.6}
.mz b,.mz strong{font-weight:800}
.ej-blq{margin-bottom:20px}
.tipo-badge{display:inline-flex;align-items:center;gap:8px;border:1.5px solid #25302a;border-radius:999px;padding:3px 16px;font-size:17px;font-weight:800;color:#1F3D2B;margin:4px 0 2px}
.recuerda{background:#eef5f0;border-left:6px solid #2e7d4f;border-radius:0 12px 12px 0;padding:10px 16px}
.recuerda-titulo{color:#2e7d4f;font-weight:800;text-transform:uppercase;letter-spacing:.6px;font-size:15px;margin-bottom:3px}
.rec-linea{font-size:15.5px;line-height:1.6;margin-bottom:3px}
.rec-linea:last-child{margin-bottom:0}
.rec-ej{display:inline-block;border:1.5px dashed #7fa58c;border-radius:6px;padding:0 8px;font-weight:700;background:#fff}
.ej-enunciado{font-size:17px;font-weight:700;color:#1F3D2B;display:flex;align-items:flex-start;gap:9px;margin:0 0 12px;line-height:1.45}
.ej-enunciado .num{display:inline-flex;align-items:center;justify-content:center;flex:none;width:26px;height:26px;border-radius:50%;background:#2e7d4f;color:#fff;font-size:15px;font-weight:800}
.ej-emo{font-family:'Apple Color Emoji','Segoe UI Emoji','Noto Color Emoji',sans-serif;font-size:19px;line-height:1.3;flex:none}
.txt-flex{flex:1 1 auto;min-width:0}
.cj{display:inline-block;min-width:58px;height:30px;border:1.5px solid #6f8a78;border-radius:7px;vertical-align:middle;text-align:center;line-height:27px;font-weight:700;padding:0 4px}
.cj.ok,.ln.ok{color:#2e7d4f}
.ln{display:inline-block;border-bottom:1.5px solid #6f8a78;height:1.3em;vertical-align:baseline;text-align:center;font-weight:700}
.nw{white-space:nowrap}
.g{display:grid;gap:10px 26px}
.g>*{min-width:0}
.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}.g4{grid-template-columns:repeat(4,1fr)}.g1{grid-template-columns:1fr}
.it{font-size:16px;line-height:1.9}
.fl{font-size:16px;line-height:1.9;margin:3px 0}
.tb{border-collapse:separate;border-spacing:0;border:1.5px solid #c7d6cc;border-radius:10px;overflow:hidden;font-size:16px;margin:2px auto 4px}
.tb th{background:#eef5f0;color:#1F3D2B;font-weight:800;padding:5px 12px;border-bottom:1.5px solid #c7d6cc;font-size:15.5px}
.tb td{padding:5px 12px;text-align:center;border-top:1px solid #dfe8e2;min-width:64px;height:34px}
.tb td+td,.tb th+th{border-left:1px solid #dfe8e2}
.tb tr.ok td{color:#2e7d4f;font-weight:700;background:#f7fbf8}
.tb.izq td:first-child{text-align:left}
.vf{display:flex;flex-direction:column;gap:7px}
.vf-it{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:16px}
.pills{display:flex;gap:6px;flex:none}
.pv{border:1.5px solid #6f8a78;border-radius:999px;padding:0 11px;font-size:15px;font-weight:800}
.ops{display:flex;flex-wrap:wrap;gap:8px 14px}
.op{border:1.5px solid #b9cdbf;border-radius:10px;padding:2px 12px;font-size:16px;background:#fff}
.mira-t{font-size:15.5px;font-weight:700;color:#1F3D2B;margin:2px 0 4px}
.mira{border:1.5px dashed #9bb5a4;border-radius:10px;padding:6px 14px;margin-bottom:10px;background:#f7fbf8}
.mira .ok,.mira .vok{color:#2e7d4f;font-weight:800}
.pb{margin-bottom:14px}
.pb:last-child{margin-bottom:0}
.pb-t{font-size:16px;line-height:1.55;margin-bottom:6px}
.pl{color:#1F3D2B}
.dos{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:10px}
.dos>div{border:1.5px solid #c7d6cc;border-radius:10px;padding:4px 10px;font-size:15px;font-weight:800;color:#1F3D2B}
.zona{border:1.5px solid #c7d6cc;border-radius:10px;padding:4px 10px;font-size:15px;color:#1F3D2B}
.lns{margin-top:4px}
.lnr{border-bottom:1.5px solid #6f8a78;height:34px}
.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.15;margin:0 2px;font-weight:700}
.fr>span:first-child{border-bottom:1.6px solid #25302a;padding:0 3px}
.mz sup{font-size:.68em;line-height:0}
.fig{display:flex;flex-wrap:wrap;justify-content:space-around;align-items:flex-end;gap:10px 18px}
.fig>div{text-align:center;font-size:15.5px}
.mz svg text{font-family:'Nunito',sans-serif;font-weight:700;fill:#25302a}
.cen{text-align:center}
.fin{display:flex;justify-content:center;align-items:center;gap:14px;font:700 24px Nunito,sans-serif;color:#1F3D2B;margin-top:6px;line-height:1.15}
.fin .e{font-family:'Apple Color Emoji','Segoe UI Emoji',sans-serif;font-size:30px}
'''


class Ficha:
    def __init__(self, tema, n, titulo, emoji, nivel, desc):
        self.tema, self.n, self.titulo, self.emoji, self.nivel, self.desc = tema, n, titulo, emoji, nivel, desc
        self.rec = None
        self.ejs = []
        self.extras = []
        self.resps = []
        self.css = ''

    def recuerda(self, *lineas):
        self.rec = lineas

    def ej(self, emo, enun, cuerpo):
        self.ejs.append((emo, enun, cuerpo))

    def extra(self, emo, enun, cuerpo):
        self.extras.append((emo, enun, cuerpo))

    def resp(self, *r):
        self.resps += [str(x) for x in r]

    def estilo(self, css):
        self.css += css

    # bloques HTML
    def bloques(self, k_extras):
        bl = []
        cab = f'<h1 class="tipo-badge">{self.emoji} {self.titulo}</h1>'
        if self.rec:
            rl = ''.join(f'<div class="rec-linea">{x}</div>' for x in self.rec)
            bl.append(f'<div class="ej-blq"><div class="mz">{cab}<div class="recuerda" style="margin-top:12px"><div class="recuerda-titulo">Recuerda</div>{rl}</div></div></div>')
        else:
            bl.append(f'<div class="ej-blq"><div class="mz">{cab}</div></div>')
        for i, (emo, enun, cuerpo) in enumerate(self.ejs + self.extras[:k_extras]):
            bl.append(f'<div class="ej-blq"><div class="mz"><div class="ej-block"><div class="ej-enunciado"><span class="num">§N§</span>'
                      f'<span class="ej-emo">{emo}</span><span class="txt-flex">{enun}</span></div>{cuerpo}</div></div></div>')
        bl.append('<div class="fin"><span class="e">⭐</span><span>¡Muy bien!</span><span class="e">🏆</span></div>')
        return bl

    # rutas
    @property
    def carpeta(self):
        return RAIZ / self.tema.bloque / self.tema.slug

    @property
    def html_path(self):
        return self.carpeta / f'ficha-{self.n}.html'

    @property
    def pdf_name(self):
        return f'{self.tema.slug}-ficha-{self.n}-6-primaria.pdf'

    def cabecera(self):
        t = self.tema
        url = f'{BASE}recursos/primaria/6/matematicas/{t.bloque}/{t.slug}/ficha-{self.n}.html'
        desc = f'{self.titulo}: {self.desc} — ficha {self.n} de {t.nombre} · Matemáticas 6º Primaria. Gratis y lista para imprimir en A4 · Academia Esparta.'
        e = H.escape
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "LearningResource", "name": f"{self.titulo} · Ficha {self.n}", "description": desc, "url": url,
             "learningResourceType": "worksheet", "educationalLevel": "6º de Primaria", "about": f"{t.bloque_nombre} · {t.nombre}",
             "inLanguage": "es", "isAccessibleForFree": True, "isFamilyFriendly": True, "educationalUse": "assignment",
             "publisher": {"@type": "EducationalOrganization", "name": "Academia Esparta", "url": BASE}, "typicalAgeRange": "11-12"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE},
                {"@type": "ListItem", "position": 2, "name": "Materiales", "item": BASE + "materiales.html"},
                {"@type": "ListItem", "position": 3, "name": "Fichas de Matemáticas de 6º de Primaria", "item": BASE + "recursos/primaria/6/matematicas/"},
                {"@type": "ListItem", "position": 4, "name": f"{self.titulo} · Ficha {self.n}", "item": url}]}]}
        return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=820" />
  <title>{e(t.nombre)} · {e(self.titulo)} · 6º Primaria</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Academia Esparta">
  <meta property="og:title" content="{e(self.titulo)} · Ficha {self.n} de {e(t.nombre)} · Matemáticas 6º Primaria">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}og-image.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{CSS_BASE}{self.tema.css}{self.css}</style>
</head>
<body>
<div class="topbar"><a class="back-btn" href="../../../../../../materiales.html">← Volver</a><a class="pdf-btn" href="{self.pdf_name}" target="_blank" rel="noopener" data-umami-event="pdf-ficha">📄 Descargar PDF para imprimir</a></div>
'''

    def sec_cab(self):
        t = self.tema
        return (f'<section class="pagina"><header class="banda"><div><img class="banda-logo" src="../../../../../../img-fichas/logo-esparta.png" alt="Academia Esparta">'
                f'<div class="banda-lema">El esfuerzo de hoy es el éxito de mañana</div></div><div class="banda-d"><span class="pill">Matemáticas · {t.corto}</span>'
                f'<span class="banda-c">6.º Primaria · Matemáticas</span></div></header><div class="datos"><span>Nombre: <i></i></span><span>Fecha: <i></i></span></div>'
                f'<div class="rotulo"><span>{t.corto}</span><b></b></div>')

    def pie(self, i, T):
        return f'<footer class="pie"><span>academiaesparta.es</span><span>Matemáticas · 6.º Primaria</span><span>Página {i} de {T}</span></footer></section>'

    def html(self, paginas):
        T = len(paginas)
        cuerpo = ''.join(self.sec_cab() + ''.join(p) + self.pie(i + 1, T) for i, p in enumerate(paginas))
        return self.cabecera() + cuerpo + '\n</body>\n</html>\n'


JS_MEDIR = """(() => { const p=document.querySelector('.pagina'); const pt=p.getBoundingClientRect().top; const pie=p.querySelector('.pie');
  const limite = 1122.52 - (p.getBoundingClientRect().bottom - pie.getBoundingClientRect().top) - 8;
  const ro = p.querySelector('.rotulo'); const ini = ro.getBoundingClientRect().bottom - pt + parseFloat(getComputedStyle(ro).marginBottom);
  const bl=[...p.querySelectorAll(':scope > .ej-blq, :scope > .fin')].map(b=>{const cs=getComputedStyle(b);
     return Math.ceil(b.getBoundingClientRect().height+parseFloat(cs.marginTop)+parseFloat(cs.marginBottom));});
  return {limite, ini, bl}; })()"""

JS_CONTROL = r"""(() => {
 const R={pags:[],sale:[],peque:[],pisa:[]};
 const ps=[...document.querySelectorAll('.pagina')];
 ps.forEach((p,i)=>{ const b=p.getBoundingClientRect(); const pie=p.querySelector('.pie').getBoundingClientRect();
   const top=p.querySelector('.rotulo').getBoundingClientRect().bottom;
   const bl=[...p.querySelectorAll(':scope > .ej-blq, :scope > .fin')];
   const fin=bl.length?Math.max(...bl.map(e=>e.getBoundingClientRect().bottom)):top;
   R.pags.push(Math.round(100*(fin-top)/(pie.top-top)));
   p.querySelectorAll('.ej-blq *, .fin').forEach(e=>{ const q=e.getBoundingClientRect(); if(!q.width) return;
     if(q.right>b.right-1.6*37.8+2 || q.left<b.left+1.6*37.8-2) R.sale.push('pág'+(i+1)+' '+(e.className.baseVal??e.className)+' «'+(e.textContent||'').trim().slice(0,30)+'»');
     if(q.bottom>pie.top-2) R.pisa.push('pág'+(i+1)+' '+(e.className.baseVal??e.className));});
   // letra mínima
   const w=document.createTreeWalker(p,NodeFilter.SHOW_TEXT); let n;
   while(n=w.nextNode()){ if(!n.textContent.trim()) continue; const e=n.parentElement; if(!e.closest('.ej-blq')) continue;
     if(e.closest('.ej-emo')) continue;
     let fs=parseFloat(getComputedStyle(e).fontSize);
     const svg=e.closest('svg');
     if(svg){ const vb=svg.viewBox.baseVal; const sc=(vb&&vb.width)?svg.getBoundingClientRect().width/vb.width:1; fs=fs*sc;
       if(fs<12.6) R.peque.push('pág'+(i+1)+' svg '+fs.toFixed(1)+' «'+n.textContent.trim().slice(0,20)+'»'); }
     else if(fs<15) R.peque.push('pág'+(i+1)+' '+fs.toFixed(1)+' «'+n.textContent.trim().slice(0,20)+'»'); }
 });
 // solapes de texto dentro de cada SVG
 document.querySelectorAll('.ej-blq svg').forEach(svg=>{ const t=[...svg.querySelectorAll('text')].map(x=>[x.getBoundingClientRect(),x.textContent]);
   for(let a=0;a<t.length;a++)for(let c=a+1;c<t.length;c++){const A=t[a][0],B=t[c][0];
     if(A.left<B.right-1&&B.left<A.right-1&&A.top<B.bottom-1&&B.top<A.bottom-1) R.pisa.push('svg texto pisado «'+t[a][1]+'» / «'+t[c][1]+'»');}});
 const TX=(el)=>{const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n,o=[];while(n=w.nextNode())o.push(n.textContent);return o.join(' ');};
 R.mira=[...document.querySelectorAll('.mira, .recuerda')].map(TX).join('\n');
 R.cuerpo=[...document.querySelectorAll('.pagina')].map(p=>{const c=p.cloneNode(true); c.querySelectorAll('.mira, .recuerda, svg, .pie, .banda').forEach(x=>x.remove()); return TX(c);}).join('\n');
 return R; })()"""


def cdp(puerto, trabajos):
    TMP.mkdir(parents=True, exist_ok=True)
    jf = TMP / f'jobs{puerto}.json'
    of = TMP / f'out{puerto}.json'
    jf.write_text(json.dumps(trabajos))
    if of.exists():
        of.unlink()
    r = subprocess.run(['node', str(Path(__file__).with_name('cdp.mjs')), str(puerto), str(jf), str(of)], capture_output=True, text=True, timeout=600)
    if not of.exists():
        raise RuntimeError('CDP falló: ' + r.stderr[-800:])
    return json.loads(of.read_text())


def empaquetar(hs, cap):
    pags = [[]]
    y = 0
    for i, h in enumerate(hs):
        # el título/Recuerda (bloque 0) nunca solo al pie: va con el ejercicio siguiente
        extra = hs[i + 1] if i == 0 and len(hs) > 1 else 0
        if y + h + extra > cap and pags[-1]:
            pags.append([])
            y = 0
        pags[-1].append(i)
        y += h
    return pags


def norm_num(s):
    return s.replace('−', '-').replace('\xa0', ' ')


def regalos(f, texto, mira):
    """Respuestas que salen impresas en la ficha (fuera del modelo) o en el modelo/Recuerda."""
    av = []
    for r in f.resps:
        rr = norm_num(r).strip()
        if len(re.sub(r'\D', '', rr)) < 2 and not re.search(r'[a-zA-Z]', rr):
            continue
        pat = r'(?<![\d,.\w])' + re.escape(rr) + r'(?![\d\w]|,\d)'
        if re.search(pat, norm_num(texto)):
            av.append(f'respuesta «{r}» impresa en la ficha')
        elif re.search(pat, norm_num(mira)):
            av.append(f'respuesta «{r}» impresa en el modelo/Recuerda')
    return av


class Tema:
    def __init__(self, bloque, slug, nombre, corto, clave, bloque_nombre, css=''):
        self.bloque, self.slug, self.nombre, self.corto, self.clave, self.bloque_nombre = bloque, slug, nombre, corto, clave, bloque_nombre
        self.css = css
        self.fichas = []

    def ficha(self, n, titulo, emoji, nivel, desc):
        f = Ficha(self, n, titulo, emoji, nivel, desc)
        self.fichas.append(f)
        return f

    def generar(self, puerto=9901, solo=None):
        fs = [f for f in self.fichas if solo is None or f.n in solo]
        tmpd = TMP / self.slug
        tmpd.mkdir(parents=True, exist_ok=True)
        for f in fs:
            f.carpeta.mkdir(parents=True, exist_ok=True)
        # 1) medir todos los bloques (con todos los extras) en una página sin altura fija
        trabajos = []
        for f in fs:
            bl = f.bloques(len(f.extras))
            h = f.cabecera().replace('</head>', '<style>.pagina{height:auto!important;min-height:0!important}</style></head>', 1)
            h += f.sec_cab() + ''.join(bl) + f.pie(1, 1) + '</body></html>'
            p = f.carpeta / f'_medir-{f.n}.html'
            p.write_text(h)
            trabajos.append({'file': str(p), 'js': JS_MEDIR})
        res = cdp(puerto, trabajos)
        for t in trabajos:
            os.remove(t['file'])
        # 2) repartir: el mayor nº de extras que no añade páginas y no pasa del 88 %
        for f, r in zip(fs, res):
            m = r['v']
            cap = m['limite'] - m['ini'] - 4
            hs = m['bl']  # [cab, ej..., extras..., fin]
            nb = 1 + len(f.ejs)
            FIN = len(hs) - 1
            ext = list(range(nb, nb + len(f.extras)))

            def plan(huecos_primero):
                pags = [[(j if j < nb else FIN) for j in pg] for pg in empaquetar(hs[:nb] + [hs[-1]], cap)]
                libres = list(ext)
                usados = {'h': 0, 'u': 0}

                def huecos():
                    for pg in pags[:-1]:
                        libre = cap - sum(hs[i] for i in pg)
                        while libres and hs[libres[0]] <= libre - 4:
                            e = libres.pop(0); pg.append(e); libre -= hs[e]; usados['h'] += 1

                def ultima():
                    ult = pags[-1]
                    while libres and sum(hs[i] for i in ult) + hs[libres[0]] <= 0.90 * cap:
                        e = libres.pop(0); ult.insert(len(ult) - 1, e); usados['u'] += 1
                if huecos_primero:
                    huecos(); ultima()
                else:
                    ultima(); huecos()
                return pags, sum(hs[i] for i in pags[-1]) / cap, usados

            pA = plan(True)
            pB = plan(False)
            pags, _, us = pA if (pA[1] >= 0.56 or len(pA[0]) == 1 and pA[1] >= pB[1]) else pB
            f._k, f._k_hueco = us['u'], us['h']
            todos = f.bloques(len(f.extras))
            assert len(todos) == len(hs)
            paginas = []
            nn = 0
            for pg in pags:
                pag = []
                for i in pg:
                    h = todos[i]
                    if '§N§' in h:
                        nn += 1
                        h = h.replace('§N§', str(nn))
                    pag.append(h)
                paginas.append(pag)
            f.html_path.write_text(f.html(paginas))
        # 3) control + PDF
        trabajos = [{'file': str(f.html_path), 'js': JS_CONTROL, 'pdf': str(f.carpeta / f.pdf_name)} for f in fs]
        res = cdp(puerto, trabajos)
        from pypdf import PdfReader
        informe = []
        todo_ok = True
        for f, r in zip(fs, res):
            v = r.get('v') or {}
            npdf = len(PdfReader(str(f.carpeta / f.pdf_name)).pages)
            nh = len(v.get('pags', []))
            avisos = []
            if npdf != nh:
                avisos.append(f'PDF {npdf} págs ≠ HTML {nh}')
            ult = v['pags'][-1]
            if ult < 55:
                avisos.append(f'última página al {ult} % (<55)')
            if ult > 90:
                avisos.append(f'última página al {ult} % (>90)')
            avisos += ['SALE ' + x for x in v.get('sale', [])[:5]]
            avisos += ['PISA ' + x for x in v.get('pisa', [])[:5]]
            avisos += ['LETRA ' + x for x in v.get('peque', [])[:5]]
            avisos += regalos(f, v.get('cuerpo', ''), v.get('mira', ''))
            if r.get('err'):
                avisos.append('JS ' + r['err'])
            if avisos:
                todo_ok = False
            informe.append(f"ficha-{f.n}: {nh} pág. llenado {v.get('pags')} extras {f._k}+{f._k_hueco}/{len(f.extras)}" + (''.join('\n    ⚠️ ' + a for a in avisos) if avisos else '  ✅'))
        print(f'== {self.slug}')
        print('\n'.join(informe))
        return todo_ok

    def registro(self):
        """Entrada para RECURSOS de materiales.html."""
        lines = [f"      'matematicas|6|{self.clave}|{self.nombre}': {{",
                 f"        ruta: 'recursos/primaria/6/matematicas/{self.bloque}/{self.slug}/',",
                 "        fichas: ["]
        for f in self.fichas:
            t = f.titulo.replace("'", "\\'")
            lines.append(f"          {{ num:{f.n}, archivo:'ficha-{f.n}.html', titulo:'{t}', emoji:'{f.emoji}', nivel:'{f.nivel}' }},")
        lines += ['        ]', '      },']
        return '\n'.join(lines)


def main(tema):
    args = sys.argv[1:]
    puerto = 9901
    solo = None
    if '--puerto' in args:
        puerto = int(args[args.index('--puerto') + 1])
    if '--solo' in args:
        solo = [int(x) for x in args[args.index('--solo') + 1].split(',')]
    if '--registro' in args:
        print(tema.registro())
        return
    ok = tema.generar(puerto, solo)
    sys.exit(0 if ok else 1)


NIV = {1: '⭐ Básico', 2: '⭐⭐ Medio', 3: '⭐⭐⭐ Medio-alto'}
