"""把版面圖元輸出成單一 HTML 簡報檔（不依賴任何外部資源，可離線開啟）。"""
import base64
import html
import json

from engine import PAL, W, H, MX, CW

TITLE_BOX = {'content': (MX, 46, CW, 62), 'title': (MX, 196, 620, 92), 'section': (MX, 296, 1100, 78)}
TITLE_SIZE = {'content': 28, 'title': 52, 'section': 38}
JUST = {'t': 'flex-start', 'm': 'center', 'b': 'flex-end'}
TALIGN = {'l': 'left', 'c': 'center', 'r': 'right'}


def px(pt):
    return round(pt * 4 / 3, 2)


def c(key):
    return '#' + PAL[key]


def esc(t):
    return html.escape(t, quote=False)


def runs_html(runs, base_color):
    out = []
    for txt, b, col in runs:
        t = esc(txt)
        if col:
            t = f'<span style="color:{c(col)}">{t}</span>'
        if b:
            t = f'<b>{t}</b>'
        out.append(t)
    return ''.join(out)


def box(it):
    return f"left:{it['x']:.1f}px;top:{it['y']:.1f}px;width:{it['w']:.1f}px;height:{it['h']:.1f}px"


def r_text(it):
    ps = []
    for q in it['paras']:
        st = (f"font-size:{px(q['size'])}px;line-height:{px(q['lh'])}px;color:{c(q['color'])};"
              f"text-align:{TALIGN[q['align']]};font-weight:{700 if q['bold'] else 400};"
              f"margin-bottom:{q['after']}px")
        cls = ' class="b"' if q['bullet'] else ''
        ps.append(f'<p{cls} style="{st}">{runs_html(q["runs"], q["color"])}</p>')
    return f'<div class="t" style="{box(it)};justify-content:{JUST[it["valign"]]}">{"".join(ps)}</div>'


def r_rect(it):
    st = f"{box(it)};background:{c(it['fill'])};border-radius:{it.get('r', 0):.1f}px"
    if it.get('stroke'):
        st += f";border:{it['sw']}px solid {c(it['stroke'])}"
    return f'<div class="r" style="{st}"></div>'


def r_oval(it):
    return f'<div class="r" style="{box(it)};background:{c(it["fill"])};border-radius:50%"></div>'


def r_chev(it):
    return f'<div class="r chev" style="{box(it)};background:{c(it["fill"])}"></div>'


def r_line(it):
    dash = f' stroke-dasharray="{it["w"] * 3:g} {it["w"] * 3:g}"' if it.get('dash') else ''
    return (f'<svg class="ln" viewBox="0 0 {W} {H}" aria-hidden="true"><line x1="{it["x1"]:.1f}" y1="{it["y1"]:.1f}" '
            f'x2="{it["x2"]:.1f}" y2="{it["y2"]:.1f}" stroke="{c(it["color"])}" stroke-width="{it["w"]}" '
            f'stroke-linecap="{"butt" if it.get("dash") else "round"}"{dash}/></svg>')


def r_image(it):
    ext = it['path'].rsplit('.', 1)[-1].lower()
    mime = 'image/jpeg' if ext in ('jpg', 'jpeg') else 'image/png'
    with open(it['path'], 'rb') as f:
        data = base64.b64encode(f.read()).decode('ascii')
    return (f'<img class="im" style="{box(it)}" alt="{html.escape(it.get("alt", ""), quote=True)}" '
            f'src="data:{mime};base64,{data}">')


def fmt_val(fmt, v):
    return fmt.format(v).replace('-', '−')


def r_chart(it):
    x0, y0, w, h = it['x'], it['y'], it['w'], it['h']
    legend_h = 34 if it['legend'] else 0
    cat_h = 50
    top = 26 + legend_h
    plot_h = h - top - cat_h
    vmin, vmax = it['vmin'], it['vmax']

    def ypos(v):
        return top + (vmax - v) / (vmax - vmin) * plot_h

    zero = ypos(0)
    ncat, nser = len(it['cats']), len(it['series'])
    gw = w / ncat
    inner = gw * (0.62 if nser == 1 else 0.74)
    bw = inner / nser - (6 if nser > 1 else 0)
    parts = []
    if it['legend']:
        items = ''.join(
            f'<span><i style="background:{c(s.get("color") or s["colors"][0])}"></i>{esc(s["name"])}</span>'
            for s in it['series'])
        parts.append(f'<div class="lg" style="left:0;top:0;width:{w}px">{items}</div>')
    for ci, cat in enumerate(it['cats']):
        gx = ci * gw + (gw - inner) / 2
        for si, s in enumerate(it['series']):
            v = s['values'][ci]
            col = (s.get('colors') or [s.get('color')] * ncat)[ci]
            bx = gx + si * (inner / nser) + (3 if nser > 1 else 0)
            yv = ypos(v)
            by, bh = (yv, zero - yv) if v >= 0 else (zero, yv - zero)
            bh = max(bh, 2)
            parts.append(f'<div class="bar" style="left:{bx:.1f}px;top:{by:.1f}px;width:{bw:.1f}px;'
                         f'height:{bh:.1f}px;background:{c(col)}"></div>')
            ly = by - 27 if v >= 0 else by + bh + 3
            parts.append(f'<div class="vl" style="left:{bx - 30:.1f}px;top:{ly:.1f}px;width:{bw + 60:.1f}px">'
                         f'{fmt_val(it["fmt"], v)}</div>')
        parts.append(f'<div class="cl" style="left:{ci * gw + 4:.1f}px;top:{top + plot_h + 8:.1f}px;'
                     f'width:{gw - 8:.1f}px">{esc(cat)}</div>')
    parts.append(f'<div class="zl" style="left:0;top:{zero:.1f}px;width:{w}px"></div>')
    alt = esc(it.get('alt', ''))
    return (f'<div class="ch" role="img" aria-label="{alt}" style="left:{x0}px;top:{y0}px;width:{w}px;'
            f'height:{h}px">{"".join(parts)}</div>')


def cell_html(text, size, color, bold):
    out = []
    for i, line in enumerate(text.split('\n')):
        from engine import parse_runs
        if i == 0:
            st = f'font-size:{px(size)}px;font-weight:{700 if bold else 400};color:{c(color)}'
        else:
            col = 'slate' if color == 'ink' else color
            st = f'font-size:{px(max(11, size - 4.5))}px;font-weight:400;color:{c(col)}'
        out.append(f'<div style="{st}">{runs_html(parse_runs(line), color) or "&nbsp;"}</div>')
    return ''.join(out)


def r_table(it):
    cols = ''.join(f'<col style="width:{w}px">' for w in it['colw'])
    ths = []
    for ci, h_ in enumerate(it['head']):
        al = TALIGN[it['align'][ci] if ci else 'l']
        ths.append(f'<th style="background:{c(it["head_fill"][ci])};text-align:{al}">'
                   f'{cell_html(h_, it["head_size"], it["head_color"][ci], True)}</th>')
    trs = []
    for ri, row in enumerate(it['rows']):
        tds = []
        for ci, val in enumerate(row):
            fill = it['row_fill'].get(ri) or it['col_fill'].get(ci) or 'paper'
            bold = ci == 0 and '**' not in val and '\n' not in val
            tds.append(f'<td style="background:{c(fill)};text-align:{TALIGN[it["align"][ci]]}">'
                       f'{cell_html(val, it["size"], "ink", bold)}</td>')
        trs.append(f'<tr style="height:{it["row_h"]}px">{"".join(tds)}</tr>')
    return (f'<table class="tb" style="left:{it["x"]}px;top:{it["y"]}px;width:{it["w"]}px">'
            f'<colgroup>{cols}</colgroup><thead><tr style="height:{it["head_h"]}px">{"".join(ths)}</tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table>')


RENDER = dict(text=r_text, rect=r_rect, oval=r_oval, chev=r_chev, line=r_line, chart=r_chart, table=r_table,
              image=r_image)


def slide_html(s, n, total):
    dark = s.kind == 'dark'
    x, y, w, h = TITLE_BOX[s.layout]
    tcol = c('white') if dark else c('deep')
    jc = 'center' if s.layout == 'content' else 'flex-start'
    parts = []
    if s.kicker:
        parts.append(f'<div class="kicker" style="color:{c("tealL" if dark else "teal")}">{esc(s.kicker)}</div>')
    parts.append(f'<h1 style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{px(TITLE_SIZE[s.layout])}px;'
                 f'color:{tcol};justify-content:{jc}"><span>{esc(s.title)}</span></h1>')
    parts += [RENDER[it['t']](it) for it in s.items]
    if s.source:
        parts.append(f'<div class="src" style="color:{c("mut" if dark else "slate")}">資料來源：{esc(s.source)}</div>')
    if s.layout != 'title':
        parts.append(f'<div class="pg" style="color:{c("mut" if dark else "slate")}">{n}</div>')
    cls = f'slide {s.kind} L-{s.layout}'
    return f'<section class="{cls}" data-n="{n}" aria-label="第 {n} 張：{esc(s.title)}">{"".join(parts)}</section>'


CSS = r"""
*{box-sizing:border-box}
html,body{margin:0;height:100%;background:#071d22;color:#13272B;
 font-family:"PingFang TC","Noto Sans TC","Microsoft JhengHei","Heiti TC",system-ui,-apple-system,"Segoe UI",sans-serif;
 -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
#viewport{position:fixed;left:0;top:0;right:0;bottom:0;overflow:hidden}
#stage{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0}
.slide{position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden;display:none;background:#fff}
.slide.on{display:block}
.slide.dark{background:#0E3B43}
.slide>*{position:absolute;margin:0}
.slide h1{display:flex;flex-direction:column;font-weight:700;line-height:1.22;letter-spacing:.01em}
.kicker{left:56px;top:26px;font-size:15.3px;font-weight:700;letter-spacing:.04em}
.src{left:56px;top:674px;width:1088px;font-size:13.3px;line-height:18px}
.pg{right:56px;top:676px;font-size:13.3px;font-variant-numeric:tabular-nums}
.t{display:flex;flex-direction:column}
.t p{margin:0}
.t p:last-child{margin-bottom:0!important}
.t p.b{position:relative;padding-left:1.15em}
.t p.b::before{content:"•";position:absolute;left:.25em}
.ln{left:0;top:0;width:1280px;height:720px;pointer-events:none;overflow:visible}
.chev{clip-path:polygon(0 0,45% 0,100% 50%,45% 100%,0 100%,55% 50%)}
.ch>*{position:absolute}
.ch .bar{border-radius:3px 3px 0 0}
.ch .vl{text-align:center;font-size:20px;font-weight:700;line-height:24px;white-space:nowrap;font-variant-numeric:tabular-nums}
.ch .cl{text-align:center;font-size:17.3px;line-height:22px;color:#13272B}
.ch .zl{height:1.5px;background:#586A6E}
.ch .lg{display:flex;gap:26px;justify-content:center;font-size:17.3px;line-height:24px}
.ch .lg span{position:static;display:inline-flex;align-items:center;gap:8px}
.ch .lg i{position:static;display:inline-block;width:14px;height:14px;border-radius:3px}
.im{position:absolute;display:block}
.tb{border-collapse:collapse;table-layout:fixed}
.tb th,.tb td{padding:3px 12px;vertical-align:middle;line-height:1.25;font-variant-numeric:tabular-nums}
.tb td{border-bottom:1px solid #C9D5D6}
.tb th:first-child{border-top-left-radius:10px}.tb th:last-child{border-top-right-radius:10px}

/* 控制列 */
#hud{position:fixed;left:0;right:0;bottom:0;height:44px;display:flex;align-items:center;gap:10px;padding:0 14px;
 background:rgba(7,29,34,.82);color:#cfe1e3;font-size:14px;transition:opacity .3s;z-index:20}
#hud.idle{opacity:0;pointer-events:none}
#hud button{font:inherit;color:inherit;background:rgba(255,255,255,.1);border:0;border-radius:8px;padding:6px 12px;cursor:pointer}
#hud button:hover,#hud button:focus-visible{background:rgba(255,255,255,.22);outline:none}
#hud .sp{flex:1}
#hud .keys{opacity:.7;font-size:13px}
#hud button,#cnt{white-space:nowrap}
@media (max-width:980px){#hud .keys{display:none}}
@media (max-width:640px){
 #hud{gap:6px;padding:0 8px;font-size:13px}
 #hud button{padding:6px 9px}
 #b-pres,#b-full{display:none}
 #notes{font-size:17px;padding:14px 18px 60px}
}
#bar{position:fixed;left:0;bottom:0;height:3px;background:#5CCFC0;z-index:21;transition:width .2s}
#notes{position:fixed;left:0;right:0;bottom:0;height:34vh;background:#0c2a31;color:#e8f1f2;z-index:15;display:none;
 padding:18px 28px 60px;overflow:auto;font-size:20px;line-height:1.75;border-top:2px solid #5CCFC0}
#notes h2{margin:0 0 8px;font-size:15px;font-weight:700;color:#5CCFC0;letter-spacing:.04em}
#notes p{margin:0 0 .55em}
body.notes #notes{display:block}
#grid{position:fixed;left:0;top:0;right:0;bottom:0;overflow:auto;background:#071d22;z-index:30;display:none;padding:24px;
 grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;align-content:start}
body.grid #grid{display:grid}
.thumb{position:relative;display:block;width:100%;aspect-ratio:16/9;border:2px solid transparent;border-radius:8px;overflow:hidden;cursor:pointer;background:#fff;padding:0}
.thumb.cur{border-color:#5CCFC0}
.thumb .mini{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0;pointer-events:none}
.thumb .mini .slide{display:block}
.thumb em{position:absolute;right:6px;bottom:4px;font-style:normal;font-size:12px;background:rgba(7,29,34,.75);color:#fff;border-radius:6px;padding:1px 7px}

/* 講者視窗 */
body.presenter #viewport,body.presenter #hud,body.presenter #bar,body.presenter #notes{display:none}
#pv{display:none}
body.presenter #pv{position:fixed;left:0;top:0;right:0;bottom:0;display:grid;grid-template-columns:3fr 2fr;grid-template-rows:auto auto 1fr;
 gap:14px 18px;padding:16px 18px;background:#071d22;color:#e8f1f2}
#pv .top{grid-column:1/3;display:flex;align-items:center;gap:18px;font-size:18px}
#pv .top b{font-size:30px;font-variant-numeric:tabular-nums;color:#5CCFC0}
#pv .top button{font:inherit;font-size:15px;color:inherit;background:rgba(255,255,255,.1);border:0;border-radius:8px;padding:6px 12px;cursor:pointer}
#pv .frame{position:relative;aspect-ratio:16/9;overflow:hidden;border-radius:8px;background:#fff}
#pv .frame .mini{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0}
#pv .frame .mini .slide{display:block}
#pv .lab{font-size:13px;color:#A9C0C4;margin-bottom:6px;letter-spacing:.04em}
#pv .side{display:flex;flex-direction:column;min-height:0}
#pv-notes{grid-column:1/3;overflow:auto;font-size:24px;line-height:1.75;padding:6px 4px 30px;border-top:1px solid #185560}
#pv-notes p{margin:0 0 .55em}
#pv-notes h2{font-size:15px;color:#5CCFC0;margin:10px 0 6px}

@media print{
 @page{size:1280px 720px;margin:0}
 html,body{background:#fff;height:auto}
 #hud,#bar,#notes,#grid,#pv{display:none!important}
 #viewport{position:static;overflow:visible}
 #stage{position:static;transform:none!important;width:auto;height:auto}
 .slide{display:block!important;position:relative;page-break-after:always;break-after:page;
  -webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""

JS = r"""
(function(){
const NOTES = JSON.parse(document.getElementById('notes-data').textContent);
const slides = [...document.querySelectorAll('#stage > .slide')];
const stage = document.getElementById('stage'), hud = document.getElementById('hud');
const bar = document.getElementById('bar'), cnt = document.getElementById('cnt');
const notesEl = document.getElementById('notes'), grid = document.getElementById('grid');
const presenter = new URLSearchParams(location.search).has('presenter');
let cur = 0, pw = null, t0 = null, idleTimer = null;

function noteHtml(i){
  const n = NOTES[i];
  const head = n.mins ? `第 ${i+1} 張｜約 ${n.mins} 分鐘｜講完累計 ${n.cum} 分` : `第 ${i+1} 張｜備用／參考`;
  return `<h2>${head}　${n.title}</h2>` + n.text.split('\n').filter(Boolean).map(p=>`<p>${p}</p>`).join('');
}
function fit(){
  const vw = innerWidth, vh = innerHeight - (document.body.classList.contains('notes') ? notesEl.offsetHeight : 0);
  const k = Math.min(vw/1280, vh/720);
  stage.style.transform = `translate(${(vw-1280*k)/2}px,${(vh-720*k)/2}px) scale(${k})`;
}
function mini(target, i){
  target.innerHTML = '';
  if(i < 0 || i >= slides.length){ target.style.background = '#0c2a31'; return; }
  target.style.background = '#fff';
  const m = document.createElement('div'); m.className = 'mini';
  const c = slides[i].cloneNode(true); c.classList.add('on'); m.appendChild(c); target.appendChild(m);
  m.style.transform = `scale(${target.clientWidth/1280})`;
}
function show(i, silent){
  cur = Math.max(0, Math.min(slides.length-1, i));
  slides.forEach((s,k)=>s.classList.toggle('on', k===cur));
  cnt.textContent = (cur+1) + ' / ' + slides.length;
  bar.style.width = ((cur+1)/slides.length*100) + '%';
  notesEl.innerHTML = noteHtml(cur);
  notesEl.scrollTop = 0;
  try{ history.replaceState(null,'','#'+(cur+1)); }catch(e){}
  if(presenter){
    mini(document.getElementById('pv-cur'), cur);
    mini(document.getElementById('pv-next'), cur+1);
    const pn = document.getElementById('pv-notes'); pn.innerHTML = noteHtml(cur); pn.scrollTop = 0;
    document.getElementById('pv-cnt').textContent = (cur+1) + ' / ' + slides.length;
    if(!silent && window.opener && !window.opener.closed) window.opener.postMessage({wm:'goto', i:cur}, '*');
  }else if(!silent && pw && !pw.closed){
    pw.postMessage({wm:'goto', i:cur}, '*');
  }
}
function toggleNotes(){ document.body.classList.toggle('notes'); fit(); }
function toggleGrid(){
  const on = document.body.classList.toggle('grid');
  if(on){
    grid.innerHTML = '';
    slides.forEach((s,i)=>{
      const b = document.createElement('button'); b.className = 'thumb' + (i===cur?' cur':'');
      b.setAttribute('aria-label','跳到第 '+(i+1)+' 張');
      b.onclick = ()=>{ document.body.classList.remove('grid'); show(i); };
      const em = document.createElement('em'); em.textContent = i+1;
      grid.appendChild(b); mini(b, i); b.appendChild(em);
    });
    sizeGrid();
    const c = grid.querySelector('.cur'); if(c) c.scrollIntoView({block:'center'});
  }
}
function sizeGrid(){
  // 縮圖高度直接算出來，不依賴 aspect-ratio 在格線裡的行為
  grid.querySelectorAll('.thumb').forEach(b=>{
    const w = b.clientWidth;
    b.style.height = (w*9/16 + (b.offsetWidth - w)) + 'px';
    const m = b.querySelector('.mini'); if(m) m.style.transform = `scale(${w/1280})`;
  });
}
function openPresenter(){
  pw = window.open(location.href.split('#')[0].split('?')[0] + '?presenter#' + (cur+1), 'wm-presenter', 'width=1200,height=800');
}
function fullscreen(){
  if(document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen && document.documentElement.requestFullscreen();
}
addEventListener('message', e=>{ if(e.data && e.data.wm==='goto') show(e.data.i, true); });
addEventListener('keydown', e=>{
  if(e.metaKey || e.ctrlKey || e.altKey) return;
  const k = e.key;
  if(document.body.classList.contains('grid') && k !== 'g' && k !== 'G' && k !== 'Escape') return;
  if(k==='ArrowRight'||k==='PageDown'||k===' '||k==='Enter'||k==='ArrowDown'){ e.preventDefault(); show(cur+1); }
  else if(k==='ArrowLeft'||k==='PageUp'||k==='Backspace'||k==='ArrowUp'){ e.preventDefault(); show(cur-1); }
  else if(k==='Home') show(0);
  else if(k==='End') show(slides.length-1);
  else if(k==='n'||k==='N'){ if(!presenter) toggleNotes(); }
  else if(k==='g'||k==='G'){ if(!presenter) toggleGrid(); }
  else if(k==='s'||k==='S'){ if(!presenter) openPresenter(); }
  else if(k==='f'||k==='F') fullscreen();
  else if(k==='Escape') document.body.classList.remove('grid');
});
addEventListener('resize', ()=>{ fit(); if(presenter) show(cur, true); if(document.body.classList.contains('grid')) sizeGrid(); });
if(!presenter){
  document.getElementById('viewport').addEventListener('click', e=>{
    show(cur + (e.clientX < innerWidth*0.3 ? -1 : 1));
  });
  let sx = null;
  addEventListener('touchstart', e=>{ sx = e.touches[0].clientX; }, {passive:true});
  addEventListener('touchend', e=>{ if(sx===null) return; const dx = e.changedTouches[0].clientX - sx; if(Math.abs(dx)>50) show(cur + (dx<0?1:-1)); sx = null; });
  const wake = ()=>{ hud.classList.remove('idle'); clearTimeout(idleTimer); idleTimer = setTimeout(()=>hud.classList.add('idle'), 2600); };
  addEventListener('mousemove', wake); addEventListener('keydown', wake); wake();
  document.getElementById('b-prev').onclick = e=>{ e.stopPropagation(); show(cur-1); };
  document.getElementById('b-next').onclick = e=>{ e.stopPropagation(); show(cur+1); };
  document.getElementById('b-notes').onclick = e=>{ e.stopPropagation(); toggleNotes(); };
  document.getElementById('b-grid').onclick = e=>{ e.stopPropagation(); toggleGrid(); };
  document.getElementById('b-pres').onclick = e=>{ e.stopPropagation(); openPresenter(); };
  document.getElementById('b-full').onclick = e=>{ e.stopPropagation(); fullscreen(); };
  document.getElementById('b-print').onclick = e=>{ e.stopPropagation(); print(); };
}else{
  document.body.classList.add('presenter');
  document.title = '講者視窗｜' + document.title;
  const clock = document.getElementById('pv-clock');
  document.getElementById('pv-reset').onclick = ()=>{ t0 = Date.now(); };
  document.getElementById('pv-prev').onclick = ()=>show(cur-1);
  document.getElementById('pv-next-b').onclick = ()=>show(cur+1);
  t0 = Date.now();
  setInterval(()=>{ const s = Math.floor((Date.now()-t0)/1000); clock.textContent = String(Math.floor(s/60)).padStart(2,'0') + ':' + String(s%60).padStart(2,'0'); }, 500);
}
const start = parseInt((location.hash||'').slice(1), 10);
fit(); show(isNaN(start) ? 0 : start-1, true);
})();
"""


def build_html(deck, path, title, subtitle):
    total = len(deck)
    body = '\n'.join(slide_html(s, i, total) for i, s in enumerate(deck, 1))
    notes, cum = [], 0.0
    for s in deck:
        cum += s.mins
        notes.append(dict(title=s.title, mins=(f'{s.mins:g}' if s.mins else ''), cum=str(int(cum + 0.5)), text=s.notes))
    notes_json = json.dumps(notes, ensure_ascii=False).replace('</', '<\\/')
    doc = f"""<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}｜{esc(subtitle)}</title>
<style>{CSS}</style>
</head>
<body>
<div id="viewport"><div id="stage">
{body}
</div></div>
<div id="notes" aria-live="polite"></div>
<div id="grid"></div>
<div id="hud">
 <button id="b-prev" aria-label="上一張">←</button><span id="cnt"></span><button id="b-next" aria-label="下一張">→</button>
 <span class="sp"></span>
 <span class="keys">← → 換頁　N 講稿　S 講者視窗　G 總覽　F 全螢幕</span>
 <button id="b-notes">講稿</button><button id="b-pres">講者視窗</button><button id="b-grid">總覽</button>
 <button id="b-full">全螢幕</button><button id="b-print">列印／存 PDF</button>
</div>
<div id="bar"></div>
<div id="pv">
 <div class="top"><b id="pv-clock">00:00</b><button id="pv-reset">計時歸零</button><span id="pv-cnt"></span>
  <span style="flex:1"></span><button id="pv-prev">← 上一張</button><button id="pv-next-b">下一張 →</button></div>
 <div class="side"><div class="lab">目前</div><div class="frame" id="pv-cur"></div></div>
 <div class="side"><div class="lab">下一張</div><div class="frame" id="pv-next"></div></div>
 <div id="pv-notes"></div>
</div>
<script type="application/json" id="notes-data">{notes_json}</script>
<script>{JS}</script>
</body>
</html>
"""
    with open(path, 'w', encoding='utf-8') as f:
        f.write(doc)
