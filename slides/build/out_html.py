"""把版面圖元輸出成單一 HTML 簡報檔（不依賴任何外部資源，可離線開啟）。"""
import base64
import html
import json

from engine import PAL, W, H, MX, CW

TITLE_BOX = {'content': (MX, 46, CW, 62), 'title': (MX, 160, 660, 122), 'section': (MX, 296, 1100, 78)}
TITLE_SIZE = {'content': 28, 'title': 72, 'section': 40}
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


def av(it):
    """動態用的 class、屬性與延遲變數（節拍規劃見 motion.py）"""
    if 'b' not in it:
        return '', '', ''
    dur = f";--u:{it['du']}ms" if 'du' in it else ''
    return (f" a a-{it['role']}", f' data-b="{it["b"]}" data-d="{it["d"]}" data-r="{it["r"]}"',
            f";--d:{it['d']}ms;--r:{it['r']}ms{dur}")


def r_text(it):
    ps = []
    for q in it['paras']:
        st = (f"font-size:{px(q['size'])}px;line-height:{px(q['lh'])}px;color:{c(q['color'])};"
              f"text-align:{TALIGN[q['align']]};font-weight:{700 if q['bold'] else 400};"
              f"margin-bottom:{q['after']}px")
        cls = ' class="b"' if q['bullet'] else ''
        ps.append(f'<p{cls} style="{st}">{runs_html(q["runs"], q["color"])}</p>')
    ac, aa, avar = av(it)
    return (f'<div class="t{ac}"{aa} style="{box(it)};justify-content:{JUST[it["valign"]]}{avar}">'
            f'{"".join(ps)}</div>')


def r_rect(it):
    st = f"{box(it)};background:{c(it['fill'])};border-radius:{it.get('r', 0):.1f}px"
    if it.get('stroke'):
        st += f";border:{it['sw']}px solid {c(it['stroke'])}"
    ac, aa, avar = av(it)
    return f'<div class="r{ac}"{aa} style="{st}{avar}"></div>'


def r_oval(it):
    ac, aa, avar = av(it)
    return f'<div class="r{ac}"{aa} style="{box(it)};background:{c(it["fill"])};border-radius:50%{avar}"></div>'


def r_chev(it):
    ac, aa, avar = av(it)
    return f'<div class="r chev{ac}"{aa} style="{box(it)};background:{c(it["fill"])}{avar}"></div>'


def r_line(it):
    dash = f' stroke-dasharray="{it["w"] * 3:g} {it["w"] * 3:g}"' if it.get('dash') else ''
    ac, aa, avar = av(it)
    return (f'<svg class="ln{ac}"{aa} style="{avar.lstrip(";")}" viewBox="0 0 {W} {H}" aria-hidden="true">'
            f'<line pathLength="1" x1="{it["x1"]:.1f}" y1="{it["y1"]:.1f}" '
            f'x2="{it["x2"]:.1f}" y2="{it["y2"]:.1f}" stroke="{c(it["color"])}" stroke-width="{it["w"]}" '
            f'stroke-linecap="{"butt" if it.get("dash") else "round"}"{dash}/></svg>')


def r_image(it):
    ext = it['path'].rsplit('.', 1)[-1].lower()
    mime = 'image/jpeg' if ext in ('jpg', 'jpeg') else 'image/png'
    with open(it['path'], 'rb') as f:
        data = base64.b64encode(f.read()).decode('ascii')
    ac, aa, avar = av(it)
    return (f'<img class="im{ac}"{aa} style="{box(it)}{avar}" alt="{html.escape(it.get("alt", ""), quote=True)}" '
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
    k = 0
    for ci, cat in enumerate(it['cats']):
        gx = ci * gw + (gw - inner) / 2
        for si, s in enumerate(it['series']):
            v = s['values'][ci]
            col = (s.get('colors') or [s.get('color')] * ncat)[ci]
            bx = gx + si * (inner / nser) + (3 if nser > 1 else 0)
            yv = ypos(v)
            by, bh = (yv, zero - yv) if v >= 0 else (zero, yv - zero)
            bh = max(bh, 2)
            parts.append(f'<div class="bar{"" if v >= 0 else " neg"}" style="left:{bx:.1f}px;top:{by:.1f}px;'
                         f'width:{bw:.1f}px;height:{bh:.1f}px;background:{c(col)};--i:{k}"></div>')
            ly = by - 27 if v >= 0 else by + bh + 3
            parts.append(f'<div class="vl" style="left:{bx - 30:.1f}px;top:{ly:.1f}px;width:{bw + 60:.1f}px;--i:{k}">'
                         f'{fmt_val(it["fmt"], v)}</div>')
            k += 1
        parts.append(f'<div class="cl" style="left:{ci * gw + 4:.1f}px;top:{top + plot_h + 8:.1f}px;'
                     f'width:{gw - 8:.1f}px">{esc(cat)}</div>')
    parts.append(f'<div class="zl" style="left:0;top:{zero:.1f}px;width:{w}px"></div>')
    alt = esc(it.get('alt', ''))
    ac, aa, avar = av(it)
    return (f'<div class="ch{ac}"{aa} role="img" aria-label="{alt}" style="left:{x0}px;top:{y0}px;width:{w}px;'
            f'height:{h}px{avar}">{"".join(parts)}</div>')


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
        trs.append(f'<tr style="height:{it["row_h"]}px;--i:{ri + 1}">{"".join(tds)}</tr>')
    ac, aa, avar = av(it)
    return (f'<table class="tb{ac}"{aa} style="left:{it["x"]}px;top:{it["y"]}px;width:{it["w"]}px{avar}">'
            f'<colgroup>{cols}</colgroup><thead><tr style="height:{it["head_h"]}px;--i:0">{"".join(ths)}</tr></thead>'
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
    auto = ' data-auto="1"' if getattr(s, 'autoplay', False) else ''
    return (f'<section class="{cls}" data-n="{n}" data-nb="{getattr(s, "nb", 0)}"{auto} '
            f'data-sec="{html.escape(s.section, quote=True)}" aria-label="第 {n} 張：{esc(s.title)}">'
            f'{"".join(parts)}</section>')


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

/* ───────── 動態 ─────────
   只有在程式替投影片加上 .anim 時才生效；列印、總覽縮圖與講者視窗一律是完成後的靜態畫面。
   曲線與時間的出處見 build/MOTION.md。位置與縮放只用 transform，不動 left／top／width。 */
:root{--out:cubic-bezier(.16,1,.3,1);--quint:cubic-bezier(.22,1,.36,1);--inout:cubic-bezier(.86,0,.14,1);
 --draw:cubic-bezier(.65,0,.35,1);--pop:cubic-bezier(.34,1.45,.64,1)}
.slide.anim.auto .a{--t:var(--d)}
.slide.anim.step .a{--t:var(--r)}
.slide.anim .a:not(.in){opacity:0;pointer-events:none}
.slide.anim.step .a:not(.in){transition:opacity .16s linear}
.slide.anim .a.in{animation:a-rise .56s var(--out) var(--t) both}
.slide.anim .a-fade.in{animation-name:a-fade;animation-duration:.42s;animation-timing-function:linear}
.slide.anim .a-pop.in{animation-name:a-pop;animation-duration:.36s;animation-timing-function:var(--pop)}
.slide.anim .a-dot.in{animation-name:a-dot;animation-duration:.3s}
.slide.anim .a-img.in{animation-name:a-img;animation-duration:.8s}
.slide.anim .a-barx.in{animation-name:a-barx;animation-duration:.6s;transform-origin:0 50%}
.slide.anim .a-barxr.in{animation-name:a-barx;animation-duration:.6s;transform-origin:100% 50%}
.slide.anim .a-bary.in{animation-name:a-bary;animation-duration:.6s;transform-origin:50% 100%}
.slide.anim .a-wipe.in{animation-name:a-wipe;animation-duration:.62s;animation-timing-function:var(--quint)}
.slide.anim .a-live.in{animation:a-fade 1.2s linear var(--t) both,drift 16s ease-in-out 1.2s infinite alternate}
.slide.anim .a-draw.in{animation:none;opacity:1}
.slide.anim .a-draw.in line{stroke-dasharray:1;animation:a-draw .75s var(--draw) var(--t) both}
.slide.anim .a-trace.in{animation:none;opacity:1}
.slide.anim .a-trace.in line{stroke-dasharray:1;animation:a-draw var(--u,150ms) linear var(--t) both}
.slide.anim .a-table.in{animation:none;opacity:1}
.slide.anim .a-table.in tr{animation:a-row .5s var(--out) calc(var(--t) + var(--i) * 36ms) both}
.slide.anim .a-chart.in{animation:a-fade .3s linear var(--t) both}
.slide.anim .a-chart.in .bar{transform-origin:50% 100%;animation:a-bary .5s var(--out) calc(var(--t) + 150ms + var(--i) * 120ms) both}
.slide.anim .a-chart.in .bar.neg{transform-origin:50% 0}
.slide.anim .a-chart.in .vl{animation:a-fade .3s linear calc(var(--t) + 520ms + var(--i) * 120ms) both}
.slide.anim h1{overflow:hidden}
.slide.anim h1>span{display:block;animation:a-mask .7s var(--quint) 40ms both}
.slide.anim.L-title h1>span,.slide.anim.L-section h1>span{animation-duration:.95s;animation-delay:.18s}
.slide.anim .a.seen,.slide.anim .a.seen *,.slide.anim.still h1>span{animation:none!important}
.num{font-variant-numeric:tabular-nums}
@keyframes a-rise{from{opacity:0;transform:translate3d(0,12px,0)}to{opacity:1;transform:none}}
@keyframes a-fade{from{opacity:0}to{opacity:1}}
@keyframes a-pop{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:none}}
@keyframes a-dot{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
@keyframes a-img{from{opacity:0;transform:scale(.975);filter:blur(5px)}to{opacity:1;transform:none;filter:blur(0)}}
@keyframes a-barx{from{opacity:0;transform:scaleX(0)}12%{opacity:1}to{opacity:1;transform:none}}
@keyframes a-bary{from{opacity:0;transform:scaleY(0)}12%{opacity:1}to{opacity:1;transform:none}}
@keyframes a-wipe{from{opacity:0;clip-path:inset(0 100% 0 0)}8%{opacity:1}to{opacity:1;clip-path:inset(0 0 0 0)}}
@keyframes a-draw{from{stroke-dashoffset:1;opacity:0}5%{opacity:1}to{stroke-dashoffset:0;opacity:1}}
@keyframes a-row{from{opacity:0;transform:translate3d(0,8px,0)}to{opacity:1;transform:none}}
@keyframes a-mask{from{transform:translate3d(0,115%,0)}to{transform:none}}
@keyframes drift{from{transform:translate3d(0,0,0) scale(1)}to{transform:translate3d(-10px,-6px,0) scale(1.025)}}
/* 換頁：舊的一張淡出並略為位移，新的一張同時開始進場 */
.slide.out{display:block;z-index:5;pointer-events:none;animation:s-out .2s cubic-bezier(.7,0,.84,0) both}
.slide.out.back{animation-name:s-outb}
@keyframes s-out{to{opacity:0;transform:translate3d(-18px,0,0)}}
@keyframes s-outb{to{opacity:0;transform:translate3d(18px,0,0)}}
/* 節制模式：每一拍只做短淡入，不位移、不描線、不跳數字 */
body.calm .slide.anim .a.in:not(.seen){animation:a-fade .24s linear var(--t) both!important}
body.calm .slide.anim .a.in *{animation:none!important}
body.calm .slide.anim .a-draw.in line,body.calm .slide.anim .a-trace.in line{stroke-dasharray:none}
body.calm .slide.anim h1>span{animation:a-fade .24s linear both}
body.calm .slide.out{animation-name:s-fade}
@keyframes s-fade{to{opacity:0}}
/* 關閉：逐步顯示仍可用，但每一拍直接出現 */
body.off .slide.anim .a.in,body.off .slide.anim .a.in *,body.off .slide.anim h1>span{animation:none!important}
body.off .slide.anim .a,body.off .slide .im,body.off .scrim{transition:none!important}
/* 原文圖：點一下推近，再點一下拉回 */
.slide .im{cursor:zoom-in;transition:transform .5s var(--inout),box-shadow .5s var(--inout)}
.slide .im.zoomed{z-index:41;cursor:zoom-out;background:#fff;box-shadow:0 30px 90px rgba(0,0,0,.5)}
.scrim{left:0;top:0;width:1280px;height:720px;background:rgba(7,29,34,.84);opacity:0;transition:opacity .4s;z-index:40;cursor:zoom-out}
.scrim.on{opacity:1}
.mini .im{cursor:inherit}

/* 控制列 */
#hud{position:fixed;left:0;right:0;bottom:0;height:44px;display:flex;align-items:center;gap:10px;padding:0 14px;
 background:rgba(7,29,34,.82);color:#cfe1e3;font-size:14px;transition:opacity .3s;z-index:20}
#hud.idle{opacity:0;pointer-events:none}
#hud button{font:inherit;color:inherit;background:rgba(255,255,255,.1);border:0;border-radius:8px;padding:6px 12px;cursor:pointer}
#hud button:hover,#hud button:focus-visible{background:rgba(255,255,255,.22);outline:none}
#hud .sp{flex:1}
#hud .keys{opacity:.7;font-size:13px}
#hud button,#cnt{white-space:nowrap}
@media (max-width:1560px){#hud .keys{display:none}}
@media (max-width:820px){#sec{display:none}}
@media (max-width:640px){
 #hud{gap:6px;padding:0 8px;font-size:13px}
 #hud button{padding:6px 9px}
 #b-pres,#b-proj,#b-full,#b-step,#b-motion{display:none}
}
#bar{position:fixed;left:0;right:0;bottom:0;height:4px;display:flex;gap:3px;z-index:21;pointer-events:none}
#bar span{position:relative;height:100%;background:rgba(255,255,255,.14);overflow:hidden;border-radius:2px}
#bar i{position:absolute;left:0;top:0;bottom:0;width:100%;background:#5CCFC0;transform-origin:0 50%;transform:scaleX(0);transition:transform .45s cubic-bezier(.16,1,.3,1)}
#sec{opacity:.85;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:34vw}
#hud button.onb{background:#5CCFC0;color:#06262b}
#notes{position:fixed;left:0;right:0;bottom:0;height:var(--nh,34vh);background:#0c2a31;color:#e8f1f2;z-index:15;display:none;
 padding:18px 28px 60px;overflow:auto;font-size:var(--ns,20px);line-height:1.75;border-top:2px solid #5CCFC0}
#notes h2{margin:0 0 8px;padding-right:330px;font-size:15px;font-weight:700;color:#5CCFC0;letter-spacing:.04em}
#notes p,#pv-notes p{margin:0 0 .55em}
#notes h3,#pv-notes h3{margin:1.1em 0 .35em;font-size:max(13px,.62em);font-weight:700;letter-spacing:.08em;color:#F2B84B}
#notes h3 i,#pv-notes h3 i{font-style:normal;font-weight:400;letter-spacing:0;color:#A9C0C4;margin-left:.8em}
#notes .x,#pv-notes .x{color:#d3e2e4}
body.noextra #notes .x,body.noextra #notes h3,body.noextra #pv-notes .x,body.noextra #pv-notes h3{display:none}
body.notes #notes{display:block}
/* 講稿工具：字級、補充段落、講稿區高度 */
.fz{display:flex;align-items:center;gap:6px;font-size:13px;color:#A9C0C4;white-space:nowrap}
.fz button{font:inherit;font-size:14px;color:#e8f1f2;background:rgba(255,255,255,.1);border:0;border-radius:8px;padding:4px 10px;cursor:pointer}
.fz button:hover,.fz button:focus-visible{background:rgba(255,255,255,.22);outline:none}
.fz button.onb{background:#5CCFC0;color:#06262b}
.fz button:disabled{opacity:.35;cursor:default}
.fz select{font:inherit;font-size:14px;color:#e8f1f2;background:rgba(255,255,255,.1);border:0;border-radius:8px;padding:4px 6px;cursor:pointer;font-variant-numeric:tabular-nums}
.fz select:hover,.fz select:focus-visible{background:rgba(255,255,255,.22);outline:none}
.fz select option{color:#10262b;background:#fff}
#notes-tools{position:fixed;right:18px;bottom:calc(var(--nh,34vh) - 40px);z-index:16;display:none;
 background:#0c2a31;padding:2px 0 2px 12px}
body.notes #notes-tools{display:flex}
@media (max-width:640px){     /* 小螢幕：工具列占講稿區頂端一整列 */
 #notes{padding:50px 18px 60px}
 #notes h2{padding-right:0}
 #notes-tools{left:0;right:0;justify-content:flex-end;padding:4px 12px}
}
/* 提示訊息 */
#tip{position:fixed;left:50%;top:22px;transform:translate(-50%,-12px);max-width:min(760px,92vw);z-index:60;
 background:#06262b;color:#fff;border:1px solid #5CCFC0;border-radius:12px;padding:12px 20px;font-size:16px;line-height:1.6;
 opacity:0;pointer-events:none;transition:opacity .25s,transform .25s}
#tip.on{opacity:1;transform:translate(-50%,0)}
#grid{position:fixed;left:0;top:0;right:0;bottom:0;overflow:auto;background:#071d22;z-index:30;display:none;padding:24px;
 grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;align-content:start}
body.grid #grid{display:grid}
.thumb{position:relative;display:block;width:100%;aspect-ratio:16/9;border:2px solid transparent;border-radius:8px;overflow:hidden;cursor:pointer;background:#fff;padding:0}
.thumb.cur{border-color:#5CCFC0}
.thumb .mini{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0;pointer-events:none}
.thumb .mini .slide{display:block}
.thumb em{position:absolute;right:6px;bottom:4px;font-style:normal;font-size:12px;background:rgba(7,29,34,.75);color:#fff;border-radius:6px;padding:1px 7px}

/* 講者視窗 */
body.presenter #viewport,body.presenter #hud,body.presenter #bar,body.presenter #notes,body.presenter #notes-tools{display:none!important}
#pv{display:none}
body.presenter #pv{position:fixed;left:0;top:0;right:0;bottom:0;display:grid;grid-template-columns:3fr 2fr;grid-template-rows:auto auto 1fr;
 gap:14px 18px;padding:16px 18px;background:#071d22;color:#e8f1f2}
#pv .top{grid-column:1/3;display:flex;align-items:center;gap:8px 14px;font-size:18px;flex-wrap:wrap}
#pv .top b{font-size:30px;font-variant-numeric:tabular-nums;color:#5CCFC0}
#pv .top button{font:inherit;font-size:15px;color:inherit;background:rgba(255,255,255,.1);border:0;border-radius:8px;padding:6px 12px;cursor:pointer;white-space:nowrap}
#pv .top button:hover,#pv .top button:focus-visible{background:rgba(255,255,255,.22);outline:none}
#pv .top button.onb{background:#5CCFC0;color:#06262b}
#pv .top .fz button{font-size:14px;padding:5px 10px}
#pv .top .fz button:not(.onb){color:#e8f1f2}      /* 不沿用「字級」標籤的灰色，否則看起來像停用 */
#pv .top .fz select{padding:5px 6px}
#pv .top .gap{flex:1}
#pv .frame{position:relative;aspect-ratio:16/9;overflow:hidden;border-radius:8px;background:#fff}
#pv .frame .mini{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0}
#pv .frame .mini .slide{display:block}
#pv .lab{font-size:13px;color:#A9C0C4;margin-bottom:6px;letter-spacing:.04em}
#pv .side{display:flex;flex-direction:column;min-height:0}
#pv-notes{grid-column:1/3;overflow:auto;font-size:var(--ns,24px);line-height:1.75;padding:6px 4px 30px;border-top:1px solid #185560}
#pv-notes h2{font-size:15px;color:#5CCFC0;margin:10px 0 6px}
/* 講稿優先：左欄疊放「目前」與「下一張」，右欄整欄是講稿 */
body.presenter.nf #pv{grid-template-columns:minmax(220px,25%) 1fr;grid-template-rows:auto auto auto 1fr}
body.nf #pv .cur{grid-column:1;grid-row:2}
body.nf #pv .nxt{grid-column:1;grid-row:3}
body.nf #pv-notes{grid-column:2;grid-row:2/5;border-top:0;border-left:1px solid #185560;padding:0 8px 40px 24px}
body.nf #pv-notes h2{margin-top:0}
@media (max-width:760px){
 body.presenter.nf #pv{grid-template-columns:1fr 1fr;grid-template-rows:auto auto 1fr}
 body.nf #pv .cur{grid-column:1;grid-row:2} body.nf #pv .nxt{grid-column:2;grid-row:2}
 body.nf #pv-notes{grid-column:1/3;grid-row:3;border-left:0;border-top:1px solid #185560;padding:8px 4px 30px}
}

@media print{
 @page{size:1280px 720px;margin:0}
 html,body{background:#fff;height:auto}
 #hud,#bar,#notes,#notes-tools,#tip,#grid,#pv{display:none!important}
 #viewport{position:static;overflow:visible}
 #stage{position:static;transform:none!important;width:auto;height:auto}
 .slide .a,.slide .a *,.slide h1>span{animation:none!important;opacity:1!important}
 .slide{display:block!important;position:relative;page-break-after:always;break-after:page;
  -webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""

JS = r"""
(function(){
const NOTES = JSON.parse(document.getElementById('notes-data').textContent);
const slides = [...document.querySelectorAll('#stage > .slide')];
const stage = document.getElementById('stage'), hud = document.getElementById('hud');
const bar = document.getElementById('bar'), cnt = document.getElementById('cnt'), secEl = document.getElementById('sec');
const notesEl = document.getElementById('notes'), grid = document.getElementById('grid');
const presenter = new URLSearchParams(location.search).has('presenter');
const store = {
  get(k, d){ try{ return localStorage.getItem(k) || d; }catch(e){ return d; } },
  set(k, v){ try{ localStorage.setItem(k, v); }catch(e){} }
};
const LEVELS = ['full','calm','off'], LEVEL_NAME = {full:'完整', calm:'節制', off:'關閉'};
let cur = -1, pw = null, t0 = null, idleTimer = null;
let motion = store.get('wm-motion', matchMedia('(prefers-reduced-motion: reduce)').matches ? 'off' : 'full');
if(!LEVELS.includes(motion)) motion = 'full';
let stepMode = store.get('wm-step', '0') === '1';
let beat = 0;              // 逐步模式：目前這張已顯示幾拍
let stepTxt = '';          // 講者視窗：主視窗回報的逐步進度
let outEl = null, outTimer = null, zoomEl = null, scrimEl = null, counts = [];
/* 講稿的字級、補充段落與講稿區高度；主視窗與講者視窗各記各的字級 */
const SIZES = [14,16,18,20,22,24,28,32,36,42,48,56], HEIGHTS = [34,50,66];
const FS_KEY = presenter ? 'wm-pv-size' : 'wm-notes-size', FS_DEF = presenter ? 24 : (innerWidth <= 640 ? 18 : 20);
let fs = parseInt(store.get(FS_KEY, FS_DEF), 10); if(!SIZES.includes(fs)) fs = FS_DEF;
let nh = parseInt(store.get('wm-notes-h', 34), 10); if(!HEIGHTS.includes(nh)) nh = 34;
let extra = store.get('wm-notes-extra', '1') === '1';       // 是否顯示「深入說明」與「我的見解」
let nf = store.get('wm-pv-layout', 'notes') !== 'slides';   // 講者視窗：講稿優先
let scr = null, mainFs = false, tipTimer = null;

/* ── 段落進度列：每段一格，格寬依張數比例 ── */
const SECS = [];
slides.forEach((s,i)=>{
  const name = s.dataset.sec || '', last = SECS[SECS.length-1];
  if(last && last.name === name) last.n++; else SECS.push({name, from:i, n:1});
});
SECS.forEach(g=>{
  const sp = document.createElement('span'); sp.style.flex = g.n + ' 1 0';
  g.fill = document.createElement('i'); sp.appendChild(g.fill); bar.appendChild(sp);
});
function track(){
  let name = '';
  SECS.forEach(g=>{
    const p = cur < g.from ? 0 : cur >= g.from + g.n ? 1 : (cur - g.from + 1) / g.n;
    g.fill.style.transform = `scaleX(${p})`;
    if(cur >= g.from && cur < g.from + g.n) name = g.name;
  });
  secEl.textContent = name;
}

/* ── 節拍與進場 ── */
const parts = s => [...s.querySelectorAll('.a')];
const beatCache = new WeakMap();
function beatsOf(s){      // 這張投影片內容節拍的編號（由小到大，不含頁首的第 0 拍）
  if(!beatCache.has(s)) beatCache.set(s, s.dataset.auto ? [] :      // 封面與分段頁不分段，一律自動進場
    [...new Set(parts(s).map(a=>+a.dataset.b))].filter(b=>b>0).sort((a,b)=>a-b));
  return beatCache.get(s);
}
function cancelCounts(){ counts.forEach(stop=>stop()); counts = []; }
function countUp(el, delay){
  // 數字由 0 走到定值：value = target × (1 − (1 − p)^4)，不超過定值，結束時還原成原字串
  const tn = (function find(n){
    for(const c of n.childNodes){
      if(c.nodeType === 3 && c.nodeValue.trim()) return c;
      const r = c.nodeType === 1 ? find(c) : null; if(r) return r;
    }
    return null;
  })(el);
  if(!tn) return;
  const full = tn.nodeValue, m = full.trim().match(/^([+−-]?)(\d[\d,]*(?:\.\d+)?)([^\d]*)$/);
  if(!m) return;
  const target = parseFloat(m[2].replace(/,/g,'')), dec = (m[2].split('.')[1] || '').length, comma = m[2].includes(',');
  const fmt = v => {
    let [a, b] = v.toFixed(dec).split('.');
    if(comma) a = a.replace(/\B(?=(\d{3})+$)/g, ',');
    return m[1] + a + (b ? '.' + b : '') + m[3];
  };
  const dur = 900; let id = 0, start = null, done = false, guard = 0;
  const stop = ()=>{ if(done) return; done = true; cancelAnimationFrame(id); clearTimeout(guard); tn.nodeValue = full; };
  const tick = now => {
    if(done) return;
    if(start === null) start = now + delay;
    const p = Math.max(0, (now - start) / dur);
    if(p >= 1){ stop(); return; }
    tn.nodeValue = fmt(target * (1 - Math.pow(1 - p, 4)));
    id = requestAnimationFrame(tick);
  };
  tn.nodeValue = fmt(0);
  id = requestAnimationFrame(tick);
  guard = setTimeout(stop, delay + dur + 500);   // 分頁在背景時 rAF 不跑，仍保證回到定值
  counts.push(stop);
}
function reveal(s, pred, auto){
  parts(s).forEach(a=>{
    if(a.classList.contains('in') || !pred(+a.dataset.b)) return;
    a.classList.add('in');
    if(motion === 'full' && a.classList.contains('a-num')) countUp(a, +(auto ? a.dataset.d : a.dataset.r));
  });
}
function clearSlide(s){
  s.classList.remove('anim','auto','step','still','out','back');
  parts(s).forEach(a=>a.classList.remove('in','seen'));
}
function settle(s){       // 逐步模式下直接顯示完成畫面，不重播進場
  s.classList.add('anim','step','still');
  parts(s).forEach(a=>a.classList.add('in','seen'));
  beat = beatsOf(s).length;
}
function enter(s, dir){   // dir > 0：播放進場；dir < 0：往回翻，直接顯示完成畫面
  clearSlide(s);
  beat = beatsOf(s).length;
  if(presenter) return;
  if(stepMode && !s.dataset.auto){
    if(dir < 0){ settle(s); return; }
    s.classList.add('anim','step'); beat = 0; reveal(s, b=>b===0, false);
  }else if(motion !== 'off' && dir > 0){
    s.classList.add('anim','auto'); reveal(s, ()=>true, true);
  }
}
function finishOut(){ clearTimeout(outTimer); if(outEl){ clearSlide(outEl); outEl = null; } }

/* ── 原文圖推近 ── */
function zoom(img){
  if(zoomEl){ unzoom(); return; }
  const x = parseFloat(img.style.left), y = parseFloat(img.style.top), w = parseFloat(img.style.width), h = parseFloat(img.style.height);
  const k = Math.min(1216 / w, 656 / h, 3);
  img.classList.add('seen');             // 停掉進場動畫，transform 才交給推近用
  scrimEl = document.createElement('div'); scrimEl.className = 'scrim'; slides[cur].appendChild(scrimEl);
  zoomEl = img;
  img.getBoundingClientRect();           // 先讓瀏覽器記下起點
  scrimEl.classList.add('on'); img.classList.add('zoomed');
  img.style.transform = `translate(${640 - (x + w/2)}px,${360 - (y + h/2)}px) scale(${k})`;
}
function unzoom(now){
  if(!zoomEl) return;
  const img = zoomEl, sc = scrimEl; zoomEl = scrimEl = null;
  img.style.transform = ''; sc.classList.remove('on');
  const done = ()=>{ img.classList.remove('zoomed'); sc.remove(); };
  if(now || motion === 'off') done(); else setTimeout(done, 520);
}
function zoomMain(){
  if(zoomEl){ unzoom(); return; }
  const s = slides[cur];
  const ims = [...s.querySelectorAll('.im')].filter(im=>!s.classList.contains('anim') || im.classList.contains('in'));
  if(!ims.length) return;
  ims.sort((a,b)=>b.offsetWidth*b.offsetHeight - a.offsetWidth*a.offsetHeight);
  zoom(ims[0]);
}

const E = t => String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function noteHtml(i){
  const n = NOTES[i];
  const head = n.mins ? `第 ${i+1} 張｜約 ${n.mins} 分鐘｜講完累計 ${n.cum} 分` : `第 ${i+1} 張｜備用／參考`;
  const ps = (t, c) => t.split('\n').filter(Boolean).map(p=>`<p${c}>${E(p)}</p>`).join('');
  const more = (label, t) => t ? `<h3>${label}<i>補充，不計入時間</i></h3>` + ps(t, ' class="x"') : '';
  return `<h2>${head}　${E(n.title)}</h2>` + ps(n.text, '') + more('深入說明', n.deep) + more('我的見解', n.view);
}
function tools(){         // 把字級、高度、補充段落與講者視窗版面的設定套到畫面上
  const root = document.documentElement.style;
  root.setProperty('--ns', fs + 'px'); root.setProperty('--nh', nh + 'vh');
  document.body.classList.toggle('noextra', !extra);
  document.querySelectorAll('select[data-fz]').forEach(o=>{ o.value = fs; });
  document.querySelectorAll('[data-act="extra"]').forEach(b=>{ b.classList.toggle('onb', extra); b.setAttribute('aria-pressed', extra ? 'true' : 'false'); });
  document.querySelectorAll('[data-act="smaller"]').forEach(b=>{ b.disabled = fs === SIZES[0]; });
  document.querySelectorAll('[data-act="larger"]').forEach(b=>{ b.disabled = fs === SIZES[SIZES.length-1]; });
  if(presenter){
    document.body.classList.toggle('nf', nf);
    document.getElementById('pv-layout').textContent = '版面：' + (nf ? '講稿優先' : '投影片優先');
    const b = document.getElementById('pv-fs');
    b.classList.toggle('onb', mainFs); b.textContent = mainFs ? '結束全螢幕' : '投影片全螢幕';
  }else{
    document.getElementById('b-full').classList.toggle('onb', !!document.fullscreenElement);
  }
}
function setSize(d){
  const i = SIZES.indexOf(fs) + d;
  if(i < 0 || i >= SIZES.length) return;
  fs = SIZES[i]; store.set(FS_KEY, fs); tools();
}
function pickSize(v){      // 由選單直接選一個字級
  v = parseInt(v, 10);
  if(!SIZES.includes(v)) return;
  fs = v; store.set(FS_KEY, fs); tools();
}
function keyOf(e){         // 中文輸入法或全形模式下 e.key 不是英文字母與半形符號，改看實體按鍵
  const k = e.key || '', c = e.code || '';
  if(k === '＋') return '+';
  if(k === '－' || k === '−') return '-';
  if(k.length === 1 && k.charCodeAt(0) < 128) return k;
  if(k.length > 1 && k !== 'Process' && k !== 'Unidentified' && k !== 'Dead') return k;    // ArrowRight、Escape 等
  if(/^Key[A-Z]$/.test(c)) return c.slice(3).toLowerCase();
  if(c === 'Minus' || c === 'NumpadSubtract') return '-';
  if(c === 'Equal' || c === 'NumpadAdd') return '+';
  if(c === 'Space') return ' ';
  return k;
}
function cycleHeight(){ nh = HEIGHTS[(HEIGHTS.indexOf(nh) + 1) % HEIGHTS.length]; store.set('wm-notes-h', nh); tools(); fit(); }
function toggleExtra(){ extra = !extra; store.set('wm-notes-extra', extra ? '1' : '0'); tools(); }
function toggleLayout(){ nf = !nf; store.set('wm-pv-layout', nf ? 'notes' : 'slides'); tools(); minis(); }
function tip(msg, ms){
  const el = document.getElementById('tip');
  el.textContent = msg; el.classList.add('on');
  clearTimeout(tipTimer); tipTimer = setTimeout(()=>el.classList.remove('on'), ms || 6500);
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
  const c = slides[i].cloneNode(true);    // 縮圖一律是完成後的靜態畫面
  c.classList.remove('anim','auto','step','still','out','back'); c.classList.add('on');
  c.querySelectorAll('.a').forEach(a=>a.classList.remove('in','seen','zoomed'));
  c.querySelectorAll('.scrim').forEach(x=>x.remove());
  c.querySelectorAll('.im').forEach(x=>{ x.style.transform = ''; });
  m.appendChild(c); target.appendChild(m);
  m.style.transform = `scale(${target.clientWidth/1280})`;
}
function minis(){ mini(document.getElementById('pv-cur'), cur); mini(document.getElementById('pv-next'), cur+1); }
function ui(){
  const s = slides[cur], nb = beatsOf(s).length;
  cnt.textContent = (cur+1) + ' / ' + slides.length + (stepMode && !presenter && nb ? `　段 ${beat}/${nb}` : '');
  const bs = document.getElementById('b-step'), bm = document.getElementById('b-motion');
  bs.classList.toggle('onb', stepMode); bs.setAttribute('aria-pressed', stepMode ? 'true' : 'false');
  bm.textContent = '動態：' + LEVEL_NAME[motion];
  document.body.classList.toggle('calm', motion === 'calm');
  document.body.classList.toggle('off', motion === 'off');
}
function post(){
  if(presenter || !pw || pw.closed) return;
  const nb = beatsOf(slides[cur]).length;
  pw.postMessage({wm:'goto', i:cur, st: stepMode && nb ? `逐步 ${beat}/${nb}` : '', fs: !!document.fullscreenElement}, '*');
}
function show(i, silent, dir){
  i = Math.max(0, Math.min(slides.length-1, i));
  const prev = cur;
  if(i !== prev){
    unzoom(true); cancelCounts(); finishOut();
    cur = i;
    const old = slides[prev], nw = slides[i];
    if(old){
      old.classList.remove('on');
      if(motion !== 'off' && !presenter && !document.body.classList.contains('grid')){
        old.classList.add('out'); if(dir < 0) old.classList.add('back');
        outEl = old; outTimer = setTimeout(finishOut, 260);
      }else clearSlide(old);
    }
    nw.classList.add('on');
    enter(nw, dir === undefined ? 1 : dir);
  }
  ui(); track();
  if(i !== prev){ notesEl.innerHTML = noteHtml(cur); notesEl.scrollTop = 0; }
  try{ history.replaceState(null,'','#'+(cur+1)); }catch(e){}
  if(presenter){
    if(i !== prev){
      minis();
      const pn = document.getElementById('pv-notes'); pn.innerHTML = noteHtml(cur); pn.scrollTop = 0;
    }
    if(!silent) stepTxt = '';
    document.getElementById('pv-cnt').textContent = (cur+1) + ' / ' + slides.length + (stepTxt ? '　' + stepTxt : '');
    if(!silent && window.opener && !window.opener.closed) window.opener.postMessage({wm:'goto', i:cur}, '*');
  }else if(!silent) post();
}
function next(){
  if(zoomEl){ unzoom(); return; }
  const s = slides[cur], bs = beatsOf(s);
  if(stepMode && !presenter && beat < bs.length){
    const b = bs[beat++]; reveal(s, x=>x===b, false); ui(); post(); return;
  }
  show(cur+1, false, 1);
}
function prev(){
  if(zoomEl){ unzoom(); return; }
  const s = slides[cur], bs = beatsOf(s);
  if(stepMode && !presenter && beat > 0){
    const b = bs[--beat];
    parts(s).forEach(a=>{ if(+a.dataset.b === b) a.classList.remove('in','seen'); });
    cancelCounts(); ui(); post(); return;
  }
  show(cur-1, false, -1);
}
function nav(d){          // 講者視窗的換頁交給主視窗決定（逐步模式下可能只是多顯示一拍）
  if(presenter && window.opener && !window.opener.closed) window.opener.postMessage({wm:'nav', d}, '*');
  else if(d > 0) next(); else prev();
}
function toggleStep(){
  stepMode = !stepMode; store.set('wm-step', stepMode ? '1' : '0');
  const s = slides[cur];
  unzoom(true); cancelCounts(); clearSlide(s);
  if(stepMode) settle(s); else beat = beatsOf(s).length;
  ui(); post();
}
function cycleMotion(){
  motion = LEVELS[(LEVELS.indexOf(motion) + 1) % LEVELS.length]; store.set('wm-motion', motion);
  const s = slides[cur];
  unzoom(true); cancelCounts(); finishOut(); ui();
  if(stepMode){ clearSlide(s); settle(s); } else enter(s, 1);   // 切換後重播目前這張，讓差別看得見
  ui();
}
function toggleNotes(){ document.body.classList.toggle('notes'); fit(); }
function toggleGrid(){
  const on = document.body.classList.toggle('grid');
  if(on){
    unzoom(true); cancelCounts();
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
function openPresenter(on){   // on：講者視窗要放的螢幕（ScreenDetailed）；沒有就由瀏覽器決定位置
  const place = on && on.availWidth;
  if(pw && !pw.closed){
    try{ if(place){ pw.moveTo(on.availLeft, on.availTop); pw.resizeTo(on.availWidth, on.availHeight); } pw.focus(); }catch(e){}
    post(); return pw;
  }
  pw = window.open(location.href.split('#')[0].split('?')[0] + '?presenter#' + (cur+1), 'wm-presenter',
    place ? `left=${on.availLeft},top=${on.availTop},width=${on.availWidth},height=${on.availHeight}` : 'width=1200,height=800');
  return pw;
}
function fullscreen(target){   // target：要全螢幕的螢幕（ScreenDetailed），省略就是視窗所在的螢幕。回傳是否成功
  if(document.fullscreenElement){ document.exitFullscreen(); return Promise.resolve(true); }
  const el = document.documentElement;
  if(!el.requestFullscreen) return Promise.resolve(false);
  let p;
  try{ p = el.requestFullscreen(target && target.availWidth ? {screen: target} : undefined); }catch(e){ return Promise.resolve(false); }
  return Promise.resolve(p).then(()=>true, ()=>false);
}

/* ── 投影：投影片在另一個螢幕全螢幕，講者視窗留在講者面前 ──
   用 Window Management API（Chromium 系瀏覽器，需要「視窗管理」權限）。
   沒有這個 API、只有一個螢幕或權限被拒時，退回「開講者視窗＋提示手動全螢幕」。 */
async function getScreens(){
  if(scr || !('getScreenDetails' in window)) return scr;
  try{ scr = await window.getScreenDetails(); }catch(e){ scr = null; }
  return scr;
}
const sameScreen = (a, b) => a === b || (a.left === b.left && a.top === b.top && a.width === b.width && a.height === b.height);
function pickScreens(sd){     // {show: 投影片用的螢幕, me: 講者面前的螢幕}；不足兩個螢幕時回傳 null
  if(!sd || !sd.screens || sd.screens.length < 2) return null;
  const all = [...sd.screens], here = sd.currentScreen;
  const inner = all.find(s=>s.isInternal);      // 筆電自己的螢幕留給講者
  const show = inner ? (all.find(s=>!s.isInternal && !sameScreen(s, here)) || all.find(s=>!s.isInternal))
                     : all.find(s=>!sameScreen(s, here));
  return show ? {show, me: inner || here} : null;
}
async function project(){
  if(document.fullscreenElement){ document.exitFullscreen(); return; }     // 再按一次：結束全螢幕
  const sd = await getScreens(), pick = pickScreens(sd);
  if(!pick){
    const w = openPresenter();
    tip((sd ? '只偵測到一個螢幕。接上投影機並設成「延伸桌面」（不是鏡像）後再按 P。'
            : '這個瀏覽器不能自動安排兩個螢幕，或沒有取得「視窗管理」權限。')
      + (w ? '講者視窗已開啟：' : '講者視窗被瀏覽器擋下，請按 S 開啟；')
      + '把這個投影片視窗拖到投影螢幕後按 F 全螢幕，講者視窗留在你面前。', 14000);
    return;
  }
  // 順序不能換：先在投影螢幕全螢幕，再開講者視窗；同一次按鍵瀏覽器才會兩個都放行
  if(!await fullscreen(pick.show)){
    tip('已取得螢幕資訊，請再按一次 P。（瀏覽器要求全螢幕必須緊接在按鍵之後。）', 9000);
    return;
  }
  if(!openPresenter(pick.me)) tip('講者視窗被瀏覽器擋下：請允許這個網站開啟彈出式視窗，再按 S。', 12000);
}
function askFs(){             // 講者視窗：請投影片視窗進入或結束全螢幕
  const o = window.opener;
  if(!o || o.closed){ tip('找不到投影片視窗：請回到投影片視窗，重新按 S 或 P。'); return; }
  // 把這次按鍵的「可以全螢幕」資格轉交給投影片視窗（capability delegation）；不支援時改由對方提示
  try{ o.postMessage({wm:'fs'}, {targetOrigin: location.origin, delegate: 'fullscreen'}); }
  catch(e){ o.postMessage({wm:'fs'}, '*'); }
}
addEventListener('message', e=>{
  const d = e.data; if(!d || !d.wm) return;
  if(location.protocol !== 'file:' && e.origin !== location.origin) return;
  if(presenter){
    if(d.wm === 'goto'){ stepTxt = d.st || ''; mainFs = !!d.fs; show(d.i, true); tools(); }
    else if(d.wm === 'tip') tip(d.t, 12000);
    return;
  }
  if(e.source && e.source !== window) pw = e.source;   // 主視窗重新整理後仍能回報給講者視窗
  if(d.wm === 'goto') show(d.i, true);
  else if(d.wm === 'nav'){ if(d.d > 0) next(); else prev(); post(); }
  else if(d.wm === 'hello') post();
  else if(d.wm === 'fs'){
    if(document.fullscreenElement){ document.exitFullscreen(); return; }
    let target = null;                                  // 講者視窗所在螢幕以外的那一個
    try{
      if(scr && pw){
        const x = pw.screenX + 40, y = pw.screenY + 40;
        target = [...scr.screens].find(s=>!(x >= s.left && x < s.left + s.width && y >= s.top && y < s.top + s.height)) || null;
      }
    }catch(err){}
    fullscreen(target).then(ok=>{
      if(!ok && pw && !pw.closed) pw.postMessage({wm:'tip', t:'瀏覽器不允許由另一個視窗啟動全螢幕。請點一下投影片視窗，再按 F（兩個螢幕時按 P）。'}, '*');
    });
  }
});
document.addEventListener('fullscreenchange', ()=>{ if(!presenter){ tools(); post(); } });
addEventListener('keydown', e=>{
  if(e.metaKey || e.ctrlKey || e.altKey) return;
  if(e.target && e.target.tagName === 'SELECT') return;      // 字級選單開著時，方向鍵留給選單
  const k = keyOf(e);
  if(document.body.classList.contains('grid') && k !== 'g' && k !== 'G' && k !== 'Escape') return;
  if(k==='ArrowRight'||k==='PageDown'||k===' '||k==='Enter'||k==='ArrowDown'){ e.preventDefault(); nav(1); }
  else if(k==='ArrowLeft'||k==='PageUp'||k==='Backspace'||k==='ArrowUp'){ e.preventDefault(); nav(-1); }
  else if(k==='Home') show(0);
  else if(k==='End') show(slides.length-1);
  else if(k==='n'||k==='N'){ if(!presenter) toggleNotes(); }
  else if(k==='g'||k==='G'){ if(!presenter) toggleGrid(); }
  else if(k==='s'||k==='S'){ if(!presenter) openPresenter(); }
  else if(k==='b'||k==='B'){ if(!presenter) toggleStep(); }
  else if(k==='m'||k==='M'){ if(!presenter) cycleMotion(); }
  else if(k==='z'||k==='Z'){ if(!presenter) zoomMain(); }
  else if(k==='f'||k==='F') fullscreen();
  else if(k==='p'||k==='P'){ if(presenter) askFs(); else project(); }
  else if(k==='l'||k==='L'){ if(presenter) toggleLayout(); }
  else if(k==='-'||k==='_'||k==='='||k==='+'){
    if(presenter || document.body.classList.contains('notes')) setSize(k==='-'||k==='_' ? -1 : 1);
    else tip('講稿字級：先按 N 打開講稿區，再按 −／＋，或用講稿區右上角的選單。', 4200);
  }
  else if(k==='Escape'){ if(zoomEl) unzoom(); else document.body.classList.remove('grid'); }
});
addEventListener('resize', ()=>{ fit(); if(presenter) minis(); if(document.body.classList.contains('grid')) sizeGrid(); });
addEventListener('beforeprint', ()=>{ unzoom(true); cancelCounts(); });
document.addEventListener('visibilitychange', ()=>{ if(document.hidden) cancelCounts(); });
const ACT = {smaller: ()=>setSize(-1), larger: ()=>setSize(1), extra: toggleExtra, height: cycleHeight};
document.querySelectorAll('[data-act]').forEach(b=>{ b.onclick = e=>{ e.stopPropagation(); ACT[b.dataset.act](); }; });
document.querySelectorAll('select[data-fz]').forEach(s=>{
  s.innerHTML = SIZES.map(v=>`<option value="${v}">${v} px</option>`).join('');
  s.onclick = e=>e.stopPropagation();
  s.onchange = ()=>{ pickSize(s.value); s.blur(); };      // 選完把焦點還給投影片，方向鍵才會換頁
});
if(!presenter){
  document.getElementById('viewport').addEventListener('click', e=>{
    if(zoomEl){ unzoom(); return; }
    const im = e.target.closest ? e.target.closest('.slide.on .im') : null;
    if(im){ zoom(im); return; }
    if(e.clientX < innerWidth*0.3) prev(); else next();
  });
  let sx = null;
  addEventListener('touchstart', e=>{ sx = e.touches[0].clientX; }, {passive:true});
  addEventListener('touchend', e=>{ if(sx===null) return; const dx = e.changedTouches[0].clientX - sx; if(Math.abs(dx)>50){ if(dx<0) next(); else prev(); } sx = null; });
  const wake = ()=>{ hud.classList.remove('idle'); clearTimeout(idleTimer); idleTimer = setTimeout(()=>hud.classList.add('idle'), 2600); };
  addEventListener('mousemove', wake); addEventListener('keydown', wake); wake();
  const on = (id, fn)=>{ document.getElementById(id).onclick = e=>{ e.stopPropagation(); fn(); }; };
  on('b-prev', prev); on('b-next', next); on('b-step', toggleStep); on('b-motion', cycleMotion);
  on('b-notes', toggleNotes); on('b-grid', toggleGrid); on('b-pres', openPresenter); on('b-full', fullscreen);
  on('b-proj', project); on('b-print', ()=>print());
  // 已經給過「視窗管理」權限時先把螢幕資訊備好，按 P 才不必等
  if(navigator.permissions && 'getScreenDetails' in window){
    try{ navigator.permissions.query({name:'window-management'}).then(st=>{ if(st.state === 'granted') getScreens(); }, ()=>{}); }catch(e){}
  }
}else{
  document.body.classList.add('presenter');
  document.title = '講者視窗｜' + document.title;
  const clock = document.getElementById('pv-clock');
  document.getElementById('pv-reset').onclick = ()=>{ t0 = Date.now(); };
  document.getElementById('pv-prev').onclick = ()=>nav(-1);
  document.getElementById('pv-next-b').onclick = ()=>nav(1);
  document.getElementById('pv-layout').onclick = toggleLayout;
  document.getElementById('pv-fs').onclick = askFs;
  if(window.opener && !window.opener.closed) window.opener.postMessage({wm:'hello'}, '*');   // 請主視窗回報目前的頁次與狀態
  t0 = Date.now();
  setInterval(()=>{ const s = Math.floor((Date.now()-t0)/1000); clock.textContent = String(Math.floor(s/60)).padStart(2,'0') + ':' + String(s%60).padStart(2,'0'); }, 500);
}
const start = parseInt((location.hash||'').slice(1), 10);
tools(); fit(); show(isNaN(start) ? 0 : start-1, true);
})();
"""


def build_html(deck, path, title, subtitle):
    total = len(deck)
    body = '\n'.join(slide_html(s, i, total) for i, s in enumerate(deck, 1))
    notes, cum = [], 0.0
    for s in deck:
        cum += s.mins
        notes.append(dict(title=s.title, mins=(f'{s.mins:g}' if s.mins else ''), cum=str(int(cum + 0.5)), text=s.notes,
                          deep=getattr(s, 'deep', ''), view=getattr(s, 'view', '')))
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
<div id="notes-tools" class="fz"><span>字級</span><button data-act="smaller" aria-label="縮小講稿字級" title="縮小（−）">A−</button><select data-fz aria-label="講稿字級" title="直接選字級"></select><button data-act="larger" aria-label="放大講稿字級" title="放大（＋）">A＋</button><button data-act="extra" aria-pressed="true" title="顯示或隱藏「深入說明」與「我的見解」">補充</button><button data-act="height" title="講稿區高度：三段切換">高度</button></div>
<div id="tip" role="status"></div>
<div id="grid"></div>
<div id="hud">
 <button id="b-prev" aria-label="上一張">←</button><span id="cnt"></span><button id="b-next" aria-label="下一張">→</button>
 <span id="sec"></span>
 <span class="sp"></span>
 <span class="keys">← → 換頁　B 逐步　M 動態　Z 放大圖　N 講稿　S 講者視窗　P 投影　G 總覽　F 全螢幕</span>
 <button id="b-step" aria-pressed="false" title="逐步顯示：每按一次出現一段（B）">逐步</button><button id="b-motion" title="動態：完整／節制／關閉（M）">動態</button>
 <button id="b-notes" title="這一張的講稿（N）；打開後可調字級">講稿</button><button id="b-pres" title="另開講者視窗：講稿、計時、下一張（S）">講者視窗</button><button id="b-proj" title="投影：投影片在另一個螢幕全螢幕，講者視窗留在這裡（P）">投影</button><button id="b-grid">總覽</button>
 <button id="b-full">全螢幕</button><button id="b-print" title="列印或另存 PDF">列印</button>
</div>
<div id="bar"></div>
<div id="pv">
 <div class="top"><b id="pv-clock">00:00</b><button id="pv-reset">計時歸零</button><span id="pv-cnt"></span>
  <span class="gap"></span>
  <span class="fz"><span>字級</span><button data-act="smaller" aria-label="縮小講稿字級" title="縮小（−）">A−</button><select data-fz aria-label="講稿字級" title="直接選字級"></select><button data-act="larger" aria-label="放大講稿字級" title="放大（＋）">A＋</button><button data-act="extra" aria-pressed="true" title="顯示或隱藏「深入說明」與「我的見解」">補充</button></span>
  <button id="pv-layout" title="切換版面：講稿優先或投影片優先（L）">版面</button><button id="pv-fs" title="讓投影片視窗進入或結束全螢幕（P）">投影片全螢幕</button>
  <button id="pv-prev">← 上一張</button><button id="pv-next-b">下一張 →</button></div>
 <div class="side cur"><div class="lab">目前</div><div class="frame" id="pv-cur"></div></div>
 <div class="side nxt"><div class="lab">下一張</div><div class="frame" id="pv-next"></div></div>
 <div id="pv-notes"></div>
</div>
<script type="application/json" id="notes-data">{notes_json}</script>
<script>{JS}</script>
</body>
</html>
"""
    with open(path, 'w', encoding='utf-8') as f:
        f.write(doc)
