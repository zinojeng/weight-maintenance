"""版面引擎：每張投影片先排成一組「基本圖元」（方塊、文字、圖表、表格），
再由 out_pptx.py 與 out_html.py 各自輸出。座標單位為 px，畫布 1280 × 720（16:9）。
字級單位為 pt（HTML 端換算 px = pt × 4/3）。"""
import math
import os
import re
import unicodedata

from PIL import Image

W, H = 1280, 720
MX, CW = 56, 1168          # 左右邊界、內容寬度
TOP = 128                  # 內容區起點
BAND_Y, BAND_H = 596, 56   # 頁尾重點句
FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures')   # 原文圖表（見 figures/CREDITS.md）

PAL = dict(
    ink='13272B', paper='FFFFFF', white='FFFFFF', deep='0E3B43', mist='EEF4F3',
    teal='177A73', amber='DE9B1E', coral='C8472F', indigo='4C5FA5',
    slate='586A6E', line='C9D5D6',
    tealT='DCEEEB', amberT='FBF0D8', coralT='F8E2DC', indigoT='E2E6F3',
    tealL='5CCFC0', amberL='F4BD55', coralL='F2917A', amberD='8A5E08',
    deep2='185560', mut='A9C0C4',
)

# ---------- 文字寬度估算（用來排版與檢查溢出） ----------

def char_em(ch):
    if ch == ' ':
        return 0.34
    if unicodedata.east_asian_width(ch) in ('W', 'F'):
        return 1.0
    if ch in '—→↔':
        return 1.0
    if ch in '≥≤':
        return 0.8
    if ch in '−+=<>±×÷':
        return 0.60
    if ch.isdigit():
        return 0.56
    if ch in 'mwMW%':
        return 0.86
    if ch.isupper():
        return 0.68
    if ch in "il.,:;|!'()[]/·":
        return 0.30
    return 0.54


TOK = re.compile(r'(\*\*.+?\*\*|\{[A-Za-z0-9]+\|.+?\})')


def parse_runs(t):
    """`**粗體**` 與 `{色名|文字}` 兩種行內標記。回傳 [(文字, 粗體或None, 色名或None)]"""
    out = []
    for part in TOK.split(t):
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            out.append((part[2:-2], True, None))
        elif part.startswith('{') and '|' in part:
            c, x = part[1:-1].split('|', 1)
            out.append((x, None, c))
        else:
            out.append((part, None, None))
    return out


def plain(t):
    return ''.join(r[0] for r in parse_runs(t))


def text_px(t, size):
    return sum(char_em(c) for c in plain(t)) * size * 4 / 3


def est_lines(t, size, width):
    if not t:
        return 1
    return max(1, math.ceil(text_px(t, size) / max(1.0, width * 0.965)))


def norm_paras(paras, size, color, bold, align, lh):
    if isinstance(paras, (str, dict)):
        paras = [paras]
    out = []
    for p in paras:
        if isinstance(p, str):
            p = {'t': p}
        sz = p.get('size', size)
        q = dict(
            runs=parse_runs(p['t']), raw=p['t'], size=sz,
            color=p.get('color', color), bold=p.get('bold', bold),
            align=p.get('align', align), bullet=p.get('bullet', False),
            after=p.get('after', 0),
        )
        q['lh'] = p.get('lh', lh if (lh and sz == size) else round(sz * 1.38, 1))
        out.append(q)
    return out


def paras_height(paras, width):
    """估算一組段落的高度（px）"""
    h = 0
    for q in paras:
        wd = width - (q['size'] * 4 / 3 * 1.15 if q['bullet'] else 0)
        h += est_lines(q['raw'], q['size'], wd) * q['lh'] * 4 / 3 + q['after']
    return h


def P(t, **kw):
    d = dict(t=t)
    d.update(kw)
    return d


def B(t, **kw):
    """項目符號段落"""
    d = dict(t=t, bullet=True, after=kw.pop('after', 8))
    d.update(kw)
    return d


# ---------- 投影片與圖元 ----------

class Slide:
    def __init__(self, kind='light', layout='content', kicker='', title='',
                 source='', notes='', mins=0.0, section=''):
        self.kind, self.layout = kind, layout
        self.kicker, self.title, self.source = kicker, title, source
        self.notes, self.mins, self.section = notes.strip(), mins, section
        self.deep = self.view = ''   # 講稿的補充段落（深入說明、我的見解），由 insights.py 填入，不計入時間
        self.items = []
        self.cur_beat = None      # 設成整數後，之後加入的圖元都屬於這一拍（見 motion.py）
        self.cur_role = None      # 設成字串後，之後加入的圖元都用這種進場方式

    def add(self, **kw):
        if self.cur_beat is not None:
            kw.setdefault('b', self.cur_beat)
        if self.cur_role is not None:
            kw.setdefault('role', self.cur_role)
        self.items.append(kw)
        return kw

    def rect(self, x, y, w, h, fill='mist', r=0, stroke=None, sw=1):
        return self.add(t='rect', x=x, y=y, w=w, h=h, fill=fill, r=r, stroke=stroke, sw=sw)

    def oval(self, x, y, w, h, fill='teal'):
        return self.add(t='oval', x=x, y=y, w=w, h=h, fill=fill)

    def line(self, x1, y1, x2, y2, color='line', w=2, dash=False):
        return self.add(t='line', x1=x1, y1=y1, x2=x2, y2=y2, color=color, w=w, dash=dash)

    def image(self, x, y, w, h, src, alt=''):
        """放一張圖（等比例縮放、置中於指定框內）。src 是 figures/ 底下的檔名。"""
        path = os.path.join(FIG_DIR, src)
        with Image.open(path) as im:
            iw, ih = im.size
        k = min(w / iw, h / ih)
        dw, dh = iw * k, ih * k
        return self.add(t='image', x=x + (w - dw) / 2, y=y + (h - dh) / 2, w=dw, h=dh, path=path, alt=alt)

    def chev(self, x, y, w, h, fill='line'):
        return self.add(t='chev', x=x, y=y, w=w, h=h, fill=fill)

    def text(self, x, y, w, h, paras, size=16, color='ink', bold=False,
             align='l', valign='t', lh=None):
        ps = norm_paras(paras, size, color, bold, align, lh)
        return self.add(t='text', x=x, y=y, w=w, h=h, paras=ps, valign=valign)

    def chart(self, x, y, w, h, cats, series, fmt='{:+.1f}%', numfmt='+0.0"%";"−"0.0"%"',
              vmin=None, vmax=None, legend=False, alt=''):
        vals = [v for s in series for v in s['values']]
        lo, hi = min(0, min(vals)), max(0, max(vals))
        pad = (hi - lo) * 0.2
        if vmin is None:
            vmin = lo - (pad if lo < 0 else 0)
        if vmax is None:
            vmax = hi + (pad if hi > 0 else 0)
        return self.add(t='chart', x=x, y=y, w=w, h=h, cats=cats, series=series,
                        fmt=fmt, numfmt=numfmt, vmin=vmin, vmax=vmax, legend=legend, alt=alt)

    def table(self, x, y, colw, head, rows, head_h=54, row_h=52, size=15,
              head_fill='deep', head_color='white', col_fill=None, row_fill=None,
              align=None, head_size=None):
        n = len(colw)
        hf = head_fill if isinstance(head_fill, list) else [head_fill] * n
        hc = head_color if isinstance(head_color, list) else [head_color] * n
        return self.add(t='table', x=x, y=y, w=sum(colw), h=head_h + row_h * len(rows),
                        colw=colw, head=head, rows=rows, head_h=head_h, row_h=row_h,
                        size=size, head_size=head_size or size, head_fill=hf, head_color=hc,
                        col_fill=col_fill or {}, row_fill=row_fill or {},
                        align=align or (['l'] + ['c'] * (n - 1)))


# ---------- 常用版面元件 ----------

def badge(s, x, y, d, label, fill='teal', color='white', size=None):
    s.oval(x, y, d, d, fill=fill)
    s.text(x, y, d, d, label, size=size or round(d * 0.36, 1), color=color, bold=True,
           align='c', valign='m')


def chip(s, x, y, label, fill='tealT', color='deep', size=12.5, padx=13, bold=True):
    h = round(size * 4 / 3 * 1.85)
    w = round(text_px(label, size) * 1.04 + padx * 2)
    s.rect(x, y, w, h, fill=fill, r=h / 2)
    s.text(x, y, w, h, label, size=size, color=color, bold=bold, align='c', valign='m')
    return w, h


def chips_row(s, labels, x=MX, y=TOP, gap=10, **kw):
    cx, h = x, 0
    for lab in labels:
        w, h = chip(s, cx, y, lab, **kw)
        cx += w + gap
    return y + h


def band(s, text, y=BAND_Y, size=17, fill='deep', color='white', h=BAND_H):
    s.rect(MX, y, CW, h, fill=fill, r=12)
    s.text(MX + 24, y, CW - 48, h, text, size=size, color=color, bold=True, valign='m')


def card(s, x, y, w, h, head=None, body=None, num=None, tag=None, tag_fill='tealT',
         tag_color='deep', fill='mist', head_size=20, body_size=15.5, pad=22,
         head_color='deep', body_color='ink', num_fill='teal', num_color='white',
         gap=10):
    """圓角卡片：可選標籤、編號、標題與內文。回傳內文結束的 y。"""
    s.rect(x, y, w, h, fill=fill, r=14)
    cx, cy, cw = x + pad, y + pad, w - pad * 2
    if tag:
        _, th = chip(s, cx, cy, tag, fill=tag_fill, color=tag_color)
        cy += th + 12
    if head:
        hx, hw = cx, cw
        d = 34
        if num is not None:
            badge(s, cx, cy, d, str(num), fill=num_fill, color=num_color)
            hx, hw = cx + d + 12, cw - d - 12
        lh = round(head_size * 1.3, 1)
        hh = est_lines(head, head_size, hw) * lh * 4 / 3
        hh = max(hh, d if num is not None else 0)
        s.text(hx, cy, hw, hh, head, size=head_size, color=head_color, bold=True,
               valign='m' if num is not None else 't', lh=lh)
        cy += hh + gap
    if body:
        ps = norm_paras(body, body_size, body_color, False, 'l', None)
        bh = paras_height(ps, cw)
        s.add(t='text', x=cx, y=cy, w=cw, h=max(bh, 10), paras=ps, valign='t')
        cy += bh
    return cy


def tile(s, x, y, w, h, value, label, sub=None, color='deep', vsize=44, unit=None,
         fill='mist', pad=24):
    """大數字方塊"""
    s.rect(x, y, w, h, fill=fill, r=14)
    cx, cy, cw = x + pad, y + pad, w - pad * 2
    vh = vsize * 4 / 3 * 1.2
    val = value if unit is None else value
    s.text(cx, cy, cw, vh, val, size=vsize, color=color, bold=True, lh=round(vsize * 1.2, 1))
    cy += vh
    if unit:
        s.text(cx, cy, cw, 26, unit, size=15, color=color, bold=True)
        cy += 28
    cy += 10
    lh = est_lines(label, 17, cw) * 17 * 1.38 * 4 / 3
    s.text(cx, cy, cw, lh, label, size=17, color='ink', bold=True)
    cy += lh + 8
    if sub:
        ps = norm_paras(sub, 13.5, 'slate', False, 'l', None)
        s.add(t='text', x=cx, y=cy, w=cw, h=paras_height(ps, cw), paras=ps, valign='t')


def case_panel(s, x, y, w, h, label, name, facts, name_size=23):
    """左側深色病例欄"""
    s.rect(x, y, w, h, fill='deep', r=16)
    pad = 26
    _, ch = chip(s, x + pad, y + pad, label, fill='amberL', color='ink')
    cy = y + pad + ch + 16
    nh = est_lines(name, name_size, w - pad * 2) * name_size * 1.3 * 4 / 3
    s.text(x + pad, cy, w - pad * 2, nh, name, size=name_size, color='white', bold=True,
           lh=round(name_size * 1.3, 1))
    cy += nh + 16
    ps = norm_paras([B(f, after=10) for f in facts], 16, 'white', False, 'l', None)
    s.add(t='text', x=x + pad, y=cy, w=w - pad * 2, h=paras_height(ps, w - pad * 2),
          paras=ps, valign='t')


def figure(s, x, y, w, h, src, credit, alt='', pad=10):
    """原文圖表：白底細框＋下方出處與授權標示。回傳圖框底部的 y。"""
    ch = 20
    s.rect(x, y, w, h - ch - 4, fill='paper', r=8, stroke='line', sw=1)
    s.image(x + pad, y + pad, w - pad * 2, h - ch - 4 - pad * 2, src, alt=alt or credit)
    s.text(x, y + h - ch, w, ch, credit, size=10.5, color='slate', valign='m')
    return y + h


def xy_chart(s, x, y, w, h, series, xr, yr, xticks, yticks, xlab='', ylab='', vlines=(), shade=(),
             yfmt='{:g}', label_size=12.5, legend=True, zero=True):
    """用基本圖元畫折線圖（PowerPoint 與 HTML 完全一致）。
    series：dict(name, color, pts=[(x, y) 或 (x, y, 標籤, 標籤位置 't'/'b'/'r'/'l')], dash=False)
    vlines：[(x, 文字)]；shade：[(x0, x1, 填色, 文字)]"""
    lg = 30 if legend else 0
    px0, py0 = x + 58, y + lg + 22          # 繪圖區左上
    pw, ph = w - 58 - 18, h - lg - 22 - 50

    def X(v):
        return px0 + (v - xr[0]) / (xr[1] - xr[0]) * pw

    def Y(v):
        return py0 + (yr[1] - v) / (yr[1] - yr[0]) * ph

    for x0_, x1_, fill, lab in shade:
        s.rect(X(x0_), py0, X(x1_) - X(x0_), ph, fill=fill)
        if lab:
            s.text(X(x0_), py0 - 20, X(x1_) - X(x0_), 18, lab, size=11.5, color='slate', bold=True, align='c')
    for v in yticks:
        s.line(px0, Y(v), px0 + pw, Y(v), color='line', w=2.4 if (v == 0 and zero) else 0.8)
        s.text(x, Y(v) - 10, 50, 20, yfmt.format(v).replace('-', '−'), size=11.5, color='slate', align='r', valign='m')
    s.line(px0, py0, px0, py0 + ph, color='slate', w=1.2)
    for v in xticks:
        lab = v[1] if isinstance(v, tuple) else f'{v:g}'
        vx = X(v[0] if isinstance(v, tuple) else v)
        s.line(vx, py0 + ph, vx, py0 + ph + 5, color='slate', w=1.2)
        s.text(vx - 40, py0 + ph + 7, 80, 18, lab, size=11.5, color='slate', align='c')
    if xlab:
        s.text(px0, py0 + ph + 25, pw, 22, xlab, size=12, color='slate', align='c')
    if ylab:
        s.text(x, y + lg - 2, 320, 18, ylab, size=12, color='slate')
    for vx, lab in vlines:
        s.line(X(vx), py0, X(vx), py0 + ph, color='slate', w=1.4, dash=True)
        if lab:
            s.text(X(vx) - 90, py0 + ph - 20, 84, 18, lab, size=11, color='slate', align='r')
    lx = px0
    for se in series:
        pts = se['pts']
        for a, b in zip(pts, pts[1:]):
            s.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), color=se['color'], w=se.get('w', 3.2), dash=se.get('dash', False))
        for p_ in pts:
            r_ = se.get('r', 5.5)
            s.oval(X(p_[0]) - r_, Y(p_[1]) - r_, r_ * 2, r_ * 2, fill=se['color'])
            if len(p_) > 2 and p_[2]:
                pos = p_[3] if len(p_) > 3 else 'r'
                tw_ = text_px(p_[2], label_size) + 8
                bx = {'r': X(p_[0]) + 9, 'l': X(p_[0]) - 9 - tw_, 't': X(p_[0]) - tw_ / 2, 'b': X(p_[0]) - tw_ / 2}[pos]
                by = {'r': Y(p_[1]) - 10, 'l': Y(p_[1]) - 10, 't': Y(p_[1]) - 27, 'b': Y(p_[1]) + 8}[pos]
                s.text(bx, by, tw_, 20, p_[2], size=label_size, color=se.get('label_color', se['color']), bold=True,
                       align={'r': 'l', 'l': 'r', 't': 'c', 'b': 'c'}[pos], valign='m')
        if legend and se.get('name'):
            s.line(lx, y + 12, lx + 26, y + 12, color=se['color'], w=3.2, dash=se.get('dash', False))
            s.oval(lx + 8, y + 7, 10, 10, fill=se['color'])
            nw = text_px(se['name'], 12.5) + 10
            s.text(lx + 32, y + 2, nw, 20, se['name'], size=12.5, color='ink', valign='m')
            lx += 32 + nw + 16
    return X, Y


def forest(s, x, y, w, rows, xr, ticks, label_w=300, val_w=250, row_h=40, null=0, unit='', head=None,
           fmt='{:+.1f}'):
    """森林圖：rows = [(標籤, 估計值, 下限, 上限, 顏色[, 右側文字])]；估計值為 None 時當作小標題列。回傳底部 y。"""
    ax0, aw = x + label_w, w - label_w - val_w

    def X(v):
        return ax0 + (v - xr[0]) / (xr[1] - xr[0]) * aw

    top = y
    if head:
        s.text(x, y, label_w - 10, 22, head[0], size=12, color='slate', bold=True)
        s.text(ax0, y, aw, 22, head[1], size=12, color='slate', bold=True, align='c')
        s.text(ax0 + aw + 14, y, val_w - 14, 22, head[2], size=12, color='slate', bold=True)
        top = y + 26
    hh = row_h * len(rows)
    s.line(X(null), top, X(null), top + hh, color='slate', w=1.2, dash=True)
    for i, r in enumerate(rows):
        cy = top + i * row_h + row_h / 2
        if r[1] is None:
            s.text(x, cy - row_h / 2, w, row_h, r[0], size=13.5, color='deep', bold=True, valign='m')
            continue
        lab, est, lo, hi, col = r[:5]
        s.text(x, cy - row_h / 2, label_w - 10, row_h, lab, size=13.5, valign='m')
        s.line(X(lo), cy, X(hi), cy, color=col, w=2.6)
        s.rect(X(est) - 6, cy - 6, 12, 12, fill=col)
        txt = r[5] if len(r) > 5 else (fmt.format(est) + f'{unit}（{fmt.format(lo)} 至 {fmt.format(hi)}）').replace('-', '−')
        s.text(ax0 + aw + 14, cy - row_h / 2, val_w - 14, row_h, txt, size=13, valign='m')
    by = top + hh
    s.line(ax0, by, ax0 + aw, by, color='slate', w=1.2)
    for v in ticks:
        s.line(X(v), by, X(v), by + 5, color='slate', w=1.2)
        s.text(X(v) - 30, by + 6, 60, 18, f'{v:g}'.replace('-', '−'), size=11.5, color='slate', align='c')
    return by + 26


def check(deck):
    """列出估計會溢出的文字框"""
    warns = []
    for i, s in enumerate(deck, 1):
        if s.layout == 'content' and s.title:
            if text_px(s.title, 28) > CW * 0.98:
                warns.append(f'slide {i}: 標題可能換行 ({text_px(s.title, 28):.0f}px) {s.title}')
        if s.source and text_px('資料來源：' + s.source, 10) > (CW - 80) * 0.96:
            warns.append(f'slide {i}: 資料來源可能換行 ({text_px(s.source, 10):.0f}px)')
        for it in s.items:
            if it['t'] != 'text':
                continue
            need = paras_height(it['paras'], it['w'])
            if need > it['h'] + 4:
                warns.append(f"slide {i}: 文字高度 {need:.0f} > 框 {it['h']:.0f}｜{it['paras'][0]['raw'][:24]}")
            if it['x'] + it['w'] > W - 20 or it['y'] + it['h'] > H - 8:
                warns.append(f"slide {i}: 超出邊界｜{it['paras'][0]['raw'][:24]}")
    return warns
