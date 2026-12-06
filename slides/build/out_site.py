"""網站用的兩個頁面：首頁 index.html 與講稿頁 notes.html。

兩頁都是單一檔案、不載入外部資源；內容直接取自 deck，和簡報同步。
"""
import html

from engine import PAL

DECK_FILE = 'weight-maintenance-talk.html'
PPTX_FILE = 'weight-maintenance-talk.pptx'
PPTX_STATIC = 'weight-maintenance-talk-static.pptx'
REPO_URL = 'https://github.com/zinojeng/weight-maintenance'


def esc(t):
    return html.escape(t, quote=True)


def c(key):
    return '#' + PAL[key]


BASE_CSS = f"""
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:{c('paper')};color:{c('ink')};
 font-family:"PingFang TC","Noto Sans TC","Microsoft JhengHei","Heiti TC",system-ui,-apple-system,"Segoe UI",sans-serif;
 font-size:17px;line-height:1.75}}
a{{color:{c('teal')};text-underline-offset:3px}}
a:focus-visible,.btn:focus-visible{{outline:3px solid {c('amberL')};outline-offset:3px}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 28px}}
.hero{{background:{c('deep')};color:#fff}}
.kicker{{margin:0;color:{c('tealL')};font-weight:700;font-size:15px;letter-spacing:.04em}}
h1{{margin:10px 0 0;font-size:clamp(38px,6.4vw,60px);line-height:1.2;letter-spacing:.02em}}
h2{{margin:0 0 18px;font-size:24px;line-height:1.4;color:{c('deep')}}}
.btn{{display:inline-block;padding:12px 22px;border-radius:10px;font-weight:700;font-size:17px;text-decoration:none;
 color:#fff;background:rgba(255,255,255,.12)}}
.btn:hover{{background:rgba(255,255,255,.2)}}
.btn.primary{{background:{c('amberL')};color:{c('ink')}}}
.btn.primary:hover{{background:{c('amber')}}}
footer{{border-top:1px solid {c('line')};margin-top:56px;padding:26px 0 44px;color:{c('slate')};font-size:14.5px}}
"""


def page(title, desc, css, body):
    return f"""<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="{c('deep')}">
<style>{BASE_CSS}{css}</style>
</head>
<body>
{body}
</body>
</html>
"""


def sections(deck):
    """[(段落名稱, 分鐘, [(頁碼, slide), ...]), ...]"""
    out = []
    for i, s in enumerate(deck, 1):
        if not out or out[-1][0] != s.section:
            out.append([s.section, 0.0, []])
        out[-1][1] += s.mins
        out[-1][2].append((i, s))
    return out


HERO_SVG = f"""<svg class="art" viewBox="0 0 470 290" role="img" aria-label="減重達標之後的三條路：續用、降量、停藥">
<g fill="none" stroke-width="5" stroke-linecap="round">
<path d="M30 28 L230 258" stroke="#fff"/>
<path d="M230 258 L440 270" stroke="{c('tealL')}"/>
<path d="M230 258 L440 190" stroke="{c('amberL')}"/>
<path d="M230 258 L440 106" stroke="{c('coralL')}"/>
</g>
<circle cx="30" cy="28" r="9" fill="#fff"/><circle cx="230" cy="258" r="9" fill="#fff"/>
<circle cx="440" cy="270" r="8" fill="{c('tealL')}"/><circle cx="440" cy="190" r="8" fill="{c('amberL')}"/>
<circle cx="440" cy="106" r="8" fill="{c('coralL')}"/>
<g font-size="15" font-weight="700">
<text x="46" y="24" fill="{c('mut')}">治療前</text><text x="196" y="286" fill="{c('mut')}">達標</text>
<text x="384" y="92" fill="{c('coralL')}">停藥</text><text x="384" y="176" fill="{c('amberL')}">降量</text>
<text x="384" y="256" fill="{c('tealL')}">續用</text>
</g>
</svg>"""


def build_index(deck, path, title, subtitle, en_title, tagline):
    n_main = sum(1 for s in deck if s.mins)
    total = sum(s.mins for s in deck)
    n_opt = sum(1 for s in deck if getattr(s, 'optional', False))
    core = sum(s.mins for s in deck if not getattr(s, 'optional', False))
    toc = []
    for name, mins, slides in sections(deck):
        tag = f'<span class="min">約 {int(mins + 0.5)} 分</span>' if mins >= 1 else ''
        lis = ''.join(f'<li><a href="{DECK_FILE}#{i}"><b>{i}</b><span>{esc(s.title)}'
                      + ('<i class="opt">可略</i>' if getattr(s, 'optional', False) else '')
                      + '</span></a></li>' for i, s in slides)
        toc.append(f'<section class="sec"><h3>{esc(name)}{tag}</h3><ol>{lis}</ol></section>')
    css = f"""
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:28px;align-items:center;padding-top:72px;padding-bottom:64px}}
.sub{{margin:18px 0 0;font-size:clamp(20px,2.7vw,26px);line-height:1.5}}
.en{{margin:10px 0 0;color:{c('mut')};font-size:15px;line-height:1.5}}
.lead{{margin:26px 0 0;font-size:18px;max-width:32em}}
.actions{{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}}
.meta{{grid-column:1/-1;margin:0;color:{c('mut')};font-size:14px}}
.art{{width:100%;height:auto}}
main section.block{{padding-top:52px}}
.toc{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}}
.sec{{background:{c('mist')};border-radius:14px;padding:22px 24px 18px}}
.sec h3{{margin:0 0 10px;font-size:18.5px;color:{c('deep')};display:flex;justify-content:space-between;gap:12px;align-items:baseline}}
.min{{font-size:14px;font-weight:400;color:{c('slate')};white-space:nowrap}}
.sec ol{{list-style:none;margin:0;padding:0}}
.sec li a{{display:flex;gap:12px;padding:5px 0;color:{c('ink')};text-decoration:none;font-size:16px;line-height:1.55}}
.sec li a:hover{{color:{c('teal')};text-decoration:underline}}
.sec li b{{flex:0 0 1.7em;text-align:right;color:{c('teal')};font-variant-numeric:tabular-nums}}
.opt{{font-style:normal;font-size:12px;color:{c('slate')};border:1px solid {c('line')};border-radius:6px;padding:0 6px;margin-left:8px;white-space:nowrap}}
.keys{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}}
.keys li{{background:{c('mist')};border-radius:12px;padding:14px 18px;font-size:16px}}
kbd{{font:inherit;font-weight:700;color:{c('deep')};background:#fff;border:1px solid {c('line')};border-radius:6px;padding:1px 8px;margin-right:4px}}
.note p{{margin:0 0 12px;max-width:44em}}
.caution{{background:{c('amberT')};border-radius:12px;padding:16px 20px;margin-top:18px;max-width:46em}}
@media (max-width:860px){{
 .hero .wrap{{grid-template-columns:1fr;padding-top:48px;padding-bottom:44px}}
 .art{{max-width:340px}}
 .toc{{grid-template-columns:1fr}}
 .keys{{grid-template-columns:1fr 1fr}}
}}
@media (max-width:480px){{.keys{{grid-template-columns:1fr}}.wrap{{padding:0 20px}}}}
"""
    body = f"""<header class="hero"><div class="wrap">
<div>
<p class="kicker">肥胖照護 · 體重維持期</p>
<h1>{esc(title)}</h1>
<p class="sub">{esc(subtitle)}</p>
<p class="en">{esc(en_title)}</p>
<p class="lead">減重達標之後，應續用、降量、轉換口服或停藥？本演講依研究設計整理隨機試驗、延伸追蹤與 2026 年各年會的資料，交代估計目標、組間差與 95% 信賴區間，以及各項證據的限制。</p>
<div class="actions">
<a class="btn primary" href="{DECK_FILE}">開始簡報</a>
<a class="btn" href="notes.html">逐頁講稿</a>
<a class="btn" href="{PPTX_FILE}" download>下載 PowerPoint</a>
</div>
</div>
{HERO_SVG}
<p class="meta">{esc(tagline)}</p>
</div></header>
<main class="wrap">
<section class="block"><h2>內容大綱</h2>
<p style="margin:-8px 0 20px;color:{c('slate')}">共 {len(deck)} 張：主講 {n_main} 張，完整版約 {total:.0f} 分鐘；略過標示「可略」的 {n_opt} 張為精簡路徑，約 {core:.0f} 分鐘。另有備用頁、圖表授權與參考文獻。點任何一張可以直接跳到那一頁。</p>
<div class="toc">{''.join(toc)}</div>
</section>
<section class="block"><h2>簡報怎麼操作</h2>
<ul class="keys">
<li><kbd>←</kbd><kbd>→</kbd>換頁，手機可左右滑</li>
<li><kbd>B</kbd>逐步顯示：每按一次出現一段，再按 <kbd>B</kbd> 回到自動進場</li>
<li><kbd>M</kbd>動態：完整、節制、關閉三段切換</li>
<li><kbd>Z</kbd>或點一下原文圖：推近放大，再按一次拉回</li>
<li><kbd>N</kbd>打開這一張的講稿</li>
<li><kbd>S</kbd>講者視窗：計時、下一張</li>
<li><kbd>G</kbd>全部投影片總覽</li>
<li><kbd>F</kbd>全螢幕</li>
<li>工具列可列印或存成 PDF</li>
</ul>
<p style="margin:16px 0 0;color:{c('slate')};max-width:44em">PowerPoint 檔有換頁轉場與依段落淡入的進場動畫；想要沒有動畫的版本，下載<a href="{PPTX_STATIC}" download>靜態版 PowerPoint</a>。系統設定為「減少動態效果」時，線上簡報預設不播放動畫。</p>
</section>
<section class="block note"><h2>資料來源與使用說明</h2>
<p>投影片上的數值、分母與出處，都整理在公開的研究筆記裡：<a href="{REPO_URL}">{REPO_URL.replace('https://', '')}</a>。每張投影片下方列有來源，簡報末尾附圖表授權與參考文獻。</p>
<p>直接引用的原文圖表均來自授權允許再利用的開放取用文章，圖下標示出處與授權；其餘圖表依論文報告的數值重繪。標示 CC BY-NC-ND 的圖僅供非商業使用。</p>
<p>部分數字來自 2026 年的會議摘要與口頭報告，尚未經過完整同儕審查；正式論文發表後可能調整。</p>
<p class="caution">這份內容是給醫療專業人員的教育資料，不能取代對個別病人的臨床判斷，也不是給病人的用藥建議。三個病例是教學情境，不是真實病人。</p>
</section>
</main>
<footer><div class="wrap">{esc(title)}｜{esc(subtitle)}　·　<a href="{DECK_FILE}">簡報</a>　·　<a href="notes.html">講稿</a>　·　<a href="{REPO_URL}">GitHub</a></div></footer>"""
    desc = f'給內分泌與糖尿病專業人員的 {total:.0f} 分鐘學術演講：線上簡報、PowerPoint 與逐頁講稿。{subtitle}。'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(page(f'{title}｜{subtitle}', desc, css, body))


def build_notes(deck, path, title, subtitle):
    parts, cum = [], 0.0
    for name, mins, slides in sections(deck):
        parts.append(f'<h2>{esc(name)}</h2>')
        for i, s in slides:
            cum += s.mins
            tag = f'約 {s.mins:g} 分鐘，講完累計 {int(cum + 0.5)} 分' if s.mins else '備用／參考'
            if getattr(s, 'optional', False):
                tag += '｜精簡路徑可略過'
            paras = ''.join(f'<p>{esc(p.strip())}</p>' for p in s.notes.split('\n') if p.strip())
            src = f'<p class="src">資料來源：{esc(s.source)}</p>' if s.source else ''
            parts.append(f'<article id="s{i}"><h3><a href="{DECK_FILE}#{i}" title="打開這一張投影片">{i}</a>'
                         f'{esc(s.title)}</h3><p class="tag">{tag}</p>{paras}{src}</article>')
    total = sum(s.mins for s in deck)
    core = sum(s.mins for s in deck if not getattr(s, 'optional', False))
    n_chars = sum(len(s.notes.replace('\n', '')) for s in deck if s.mins)
    css = f"""
.hero .wrap{{padding-top:40px;padding-bottom:36px}}
h1{{font-size:clamp(28px,4.6vw,38px)}}
.sub{{margin:8px 0 0;color:{c('mut')};font-size:16px}}
.actions{{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}}
.btn{{padding:9px 18px;font-size:16px}}
main{{max-width:800px}}
.intro{{margin:30px 0 0;color:{c('slate')}}}
h2{{margin:48px 0 6px;padding-bottom:8px;border-bottom:2px solid {c('deep')}}}
article{{padding:22px 0 8px;border-bottom:1px solid {c('line')}}}
article:last-of-type{{border-bottom:0}}
h3{{margin:0;font-size:20px;line-height:1.5;color:{c('deep')};display:flex;gap:12px;align-items:baseline}}
h3 a{{flex:0 0 auto;min-width:2.1em;text-align:center;background:{c('teal')};color:#fff;border-radius:8px;
 font-size:15px;line-height:1.75;text-decoration:none;font-variant-numeric:tabular-nums}}
h3 a:hover{{background:{c('deep')}}}
.tag{{margin:4px 0 10px;color:{c('slate')};font-size:14.5px}}
article p{{margin:0 0 12px}}
.src{{color:{c('slate')};font-size:14px;line-height:1.6}}
@media print{{
 .hero{{background:none;color:{c('ink')}}} .actions{{display:none}} .sub{{color:{c('slate')}}}
 body{{font-size:11.5pt}} article{{break-inside:avoid}} h3 a{{background:none;color:{c('teal')};border:1px solid {c('teal')}}}
}}
"""
    body = f"""<header class="hero"><div class="wrap">
<p class="kicker">逐頁講稿</p>
<h1>{esc(title)}</h1>
<p class="sub">{esc(subtitle)}</p>
<div class="actions"><a class="btn primary" href="{DECK_FILE}">開始簡報</a><a class="btn" href="index.html">回首頁</a></div>
</div></header>
<main class="wrap">
<p class="intro">主講投影片共 {sum(1 for s in deck if s.mins)} 張，完整版預估 {total:.0f} 分鐘，講稿約 {n_chars:,} 字（約每分鐘 {n_chars / total:.0f} 字）；略過標示「精簡路徑可略過」的投影片約 {core:.0f} 分鐘。點頁碼可以打開那一張投影片。</p>
{''.join(parts)}
</main>
<footer><div class="wrap">{esc(title)}｜{esc(subtitle)}　·　<a href="index.html">首頁</a>　·　<a href="{DECK_FILE}">簡報</a>　·　<a href="{REPO_URL}">GitHub</a></div></footer>"""
    desc = f'{title}：{subtitle}。逐頁講稿，每張標示時間與資料來源。'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(page(f'逐頁講稿｜{title}', desc, css, body))
