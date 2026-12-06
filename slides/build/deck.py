"""簡報內容：減重達標之後——GLP-1／GIP 治療時代的體重維持與代謝健康管理。
對象是內分泌與糖尿病專業人員，採學術報告規格：每個試驗交代設計、族群、終點、估計目標、
組間差與 95% CI，以及限制。

數字取自本 repo 的 README.md、evidence.md、maintenance-decisions.md、conference-2026.md、
endo-2026-mtp27.md、additional-topics.md、trials-comparison.zh-TW.md、metabolic-trajectories.zh-TW.md，
並回查本機的原文全文。
原文圖表：授權允許再利用者直接引用原圖（figures/，出處見 figures/CREDITS.md）；
保留所有權利的文章則依原文數據重繪。"""
from engine import (Slide, P, B, MX, CW, TOP, BAND_Y, badge, chip, chips_row, band, card,
                    tile, case_panel, est_lines, norm_paras, paras_height, text_px,
                    figure, xy_chart, forest)

PACE = 245      # 講稿換算時間的語速（字／分鐘）；各張的時間一律由講稿字數換算
TALK_MIN = 148  # 完整版主講投影片的預估總長（分鐘）；build.py 會核對
CORE_MIN = 95   # 精簡路徑（略過 OPTIONAL 所列投影片）的預估總長（分鐘）
# 精簡路徑可略過的投影片（以標題開頭比對）；講稿與網站目錄會標示
OPTIONAL = (
    '真實世界：', '維持期的治療目標', 'SURMOUNT-4：撤藥後心代謝指標',
    'STEP 5：', '降量後心代謝指標', '尚無隨機試驗驗證的給藥方式', 'F 組｜Look AHEAD',
    '過度減重與攝食不足', 'S-LiTE 停治後一年', '病例 C｜', '再強化治療的時機', '與病人討論維持期',
    '十個指標領域', '先量到不代表先發生', '各指標未必同向', '血糖回升時，胰島素分泌', '發炎是原因、結果',
    '要比較各指標的先後', 'SURMOUNT-4 分層曲線',
    'MAINTAIN 詳解｜主要終點的修訂', 'MAINTAIN 詳解｜每 100 位', 'MAINTAIN 詳解｜救援前與三種分析',
    'MAINTAIN 詳解｜食慾量表', 'MAINTAIN 詳解｜誰適合降為 5 mg', 'MAINTAIN 詳解｜耐受度',
    '肌肉專題｜用藥期間減去多少', '肌肉專題｜其他撤藥研究',
)
TITLE = '減重達標之後'
SUBTITLE = 'GLP-1／GIP 治療時代的體重維持與代謝健康管理'
EN_TITLE = 'Beyond Weight Loss: Maintaining Weight and Metabolic Health in the Incretin Era'
TAGLINE = f'內分泌與糖尿病專業人員｜完整版約 {TALK_MIN} 分鐘，精簡路徑約 {CORE_MIN} 分鐘｜證據整理至 2026 年 12 月，含 ADA、EASD、ENDO 2026'

SEC0 = '開場'
SEC1 = '一｜停藥後的歷程與機轉'
SEC2 = '二｜維持策略的隨機試驗'
SEC3 = '三｜糖尿病與心代謝'
SECM = '四｜代謝變化：指標與時序'
SEC4 = '五｜體組成、功能與生活介入'
SEC5 = '六｜臨床應用'
SEC6 = '備用與參考文獻'

ARM_HEAD = dict(head_fill=['deep', 'teal', 'amber', 'coral'],
                head_color=['white', 'white', 'ink', 'white'])

# 右上角的證據類型標籤
EV = {'rct': ('隨機對照試驗', 'teal', 'white'), 'ext': ('試驗延伸追蹤', 'amber', 'ink'),
      'posthoc': ('事後分析', 'amber', 'ink'), 'obs': ('觀察性研究', 'coral', 'white'),
      'guide': ('臨床指引', 'indigo', 'white'), 'conf': ('會議報告｜未經同儕審查', 'slate', 'white'),
      'review': ('證據整理', 'deep', 'white'), 'case': ('教學情境', 'amber', 'ink'),
      'mix': ('多項研究', 'deep', 'white')}


def ev_tag(s, kind, extra=''):
    lab, fill, col = EV[kind]
    if extra:
        lab = f'{lab}｜{extra}'
    w = round(text_px(lab, 11.5) * 1.04 + 24)
    chip(s, MX + CW - w, 20, lab, fill=fill, color=col, size=11.5, padx=12)


SEGMENTS = [('一', '停藥後的歷程與機轉'), ('二', '維持策略的隨機試驗'), ('三', '糖尿病與心代謝'),
            ('四', '代謝變化：指標與時序'), ('五', '體組成與生活型態介入'), ('六', '臨床應用')]


def path(s, pts, color, w=5, start=0, seg_ms=140):
    """折線（近似曲線）：各段依序描出。start 是這條線在所屬節拍內的起始時間（ms）。回傳描完的時間。"""
    for k in range(len(pts) - 1):
        it = s.line(pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], color=color, w=w)
        it.update(role='trace', dl=start + k * seg_ms, du=seg_ms)
    return start + (len(pts) - 1) * seg_ms


def divider(no, title, sub, notes, section):
    """分段頁：三點主題、段落編號與時間、大字標題、右上的大編號，以及「現在講到哪一段」的進度列"""
    s = Slide(kind='dark', layout='section', title=title, notes=notes, mins=0.2, section=section)
    s.autoplay = True                     # 逐步模式下這一張仍自動進場，不必多按
    idx = [k for k, _ in SEGMENTS].index(no)
    s.cur_beat = 1
    s.text(864, 66, 360, 210, f'{idx + 1:02d}', size=150, color='deep2', bold=True, align='r', valign='b',
           lh=150).update(role='live')
    for i, c in enumerate(['tealL', 'amberL', 'coralL']):
        s.oval(MX + i * 24, 226, 14, 14, fill=c).update(role='pop', dl=120 + i * 90)
    it = s.text(MX, 258, 760, 26, f'第 {no} 段', size=15, color='tealL', bold=True)
    it.update(dl=300)
    s.seg_labels = [(it, f'第 {no} 段｜約 {{}} 分鐘', section)]   # 分鐘數在 build_deck 結尾依各張 mins 填入
    s.cur_beat = 2
    s.text(MX, 392, 1060, 70, sub, size=20, color='mut').update(da=260)
    gap = 14
    bw = (CW - gap * (len(SEGMENTS) - 1)) / len(SEGMENTS)
    for i, (_, name) in enumerate(SEGMENTS):
        x = MX + i * (bw + gap)
        fill = 'teal' if i < idx else ('amberL' if i == idx else 'deep2')
        s.rect(x, 566, bw, 5, fill=fill, r=2.5).update(role='barx', da=420, dl=i * 70)
        s.text(x, 580, bw, 20, name, size=11.5, color='white' if i == idx else 'mut',
               bold=i == idx).update(da=420, dl=i * 70 + 60)
    return s


def set_text(item, t):
    """改寫已建立的單段文字圖元，沿用原本的字級、顏色與粗細"""
    q = item['paras'][0]
    item['paras'] = norm_paras(t, q['size'], q['color'], q['bold'], q['align'], None)


def trial_card(s, x, y, w, h, tag, tag_fill, name, value, vcolor, label, sub, sub_size=14):
    """並排比較用的試驗卡片：名稱、設計標籤、一個主要數字與兩行說明"""
    pad = 22
    s.rect(x, y, w, h, fill='mist', r=14)
    s.text(x + pad, y + 16, 300, 34, name, size=20, color='deep', bold=True, valign='m')
    tag_w = round(text_px(tag, 12.5) * 1.04 + 26)
    chip(s, x + w - pad - tag_w, y + 18, tag, fill=tag_fill, color='deep')
    s.text(x + pad, y + 58, w - pad * 2, 44, value, size=27, color=vcolor, bold=True, valign='m', lh=33)
    s.text(x + pad, y + 106, w - pad * 2, 26, label, size=14.5, color='ink', bold=True)
    s.text(x + pad, y + 138, w - pad * 2, h - 138 - 12, sub, size=sub_size, color='slate')


def card_stack(s, x, y, w, total_h, items, gap=12, head_size=18, body_size=15, pad=20, fill='mist'):
    """直向堆疊卡片：依內容估計每張需要的高度，剩餘空間平均分配。
    items：(標題, 內文[, 標籤, 標籤底色])。回傳每張多分到的高度；負值表示放不下。"""
    cw = w - pad * 2
    need = []
    for it in items:
        hh = est_lines(it[0], head_size, cw) * round(head_size * 1.3, 1) * 4 / 3
        bh = paras_height(norm_paras(it[1], body_size, 'ink', False, 'l', None), cw)
        th = (round(12.5 * 4 / 3 * 1.85) + 12) if len(it) > 2 else 0
        need.append(pad * 2 + th + hh + 6 + bh)
    extra = (total_h - gap * (len(items) - 1) - sum(need)) / len(items)
    if extra < 0:
        print(f'⚠ card_stack 放不下（少 {-extra * len(items):.0f}px）：{items[0][0]}')
    cy = y
    for it, n in zip(items, need):
        h = n + max(extra, 0)
        card(s, x, cy, w, h, head=it[0], body=it[1], tag=it[2] if len(it) > 2 else None,
             tag_fill=it[3] if len(it) > 3 else 'tealT', head_size=head_size, body_size=body_size,
             pad=pad, gap=6, fill=fill)
        cy += h + gap
    return extra


def kv_table(s, x, y, w, rows, kw=150, row_h=34, size=14, head=None):
    """兩欄的「項目｜內容」小表，用在試驗設計與族群摘要。回傳底部 y。"""
    if head:
        s.rect(x, y, w, 34, fill='deep', r=8)
        s.text(x + 14, y, w - 28, 34, head, size=14.5, color='white', bold=True, valign='m')
        y += 40
    for i, (k, v) in enumerate(rows):
        n = max(1, est_lines(v, size, w - kw - 24))
        hh = max(row_h, n * size * 1.38 * 4 / 3 + 10)
        if i % 2 == 0:
            s.rect(x, y, w, hh, fill='mist', r=6)
        s.text(x + 12, y, kw - 12, hh, k, size=size, color='deep', bold=True, valign='m')
        s.text(x + kw + 8, y, w - kw - 20, hh, v, size=size, valign='m')
        y += hh + 2
    return y


def fact_rows(s, x, y, w, rows, row_h=100, vw=190, vsize=32, dsize=16):
    for i, (val, col, desc) in enumerate(rows):
        ry = y + i * row_h
        s.text(x, ry, vw, row_h, val, size=vsize, color=col, bold=True, valign='m',
               lh=round(vsize * 1.2, 1))
        s.text(x + vw + 16, ry, w - vw - 16, row_h, desc, size=dsize, valign='m')
        if i < len(rows) - 1:
            s.line(x, ry + row_h, x + w, ry + row_h, color='line', w=1)


def think_do(s, think, do, x=466, w=758, y=TOP, h=440, heads=('證據與判讀', '處置')):
    cw = (w - 20) / 2
    size = 16
    card(s, x, y, cw, h, head=heads[0], body=[B(t, after=12) for t in think],
         tag=None, head_size=20, body_size=size, fill='mist')
    s.rect(x + cw + 20, y, cw, h, fill='tealT', r=14)
    s.text(x + cw + 42, y + 22, cw - 44, 36, heads[1], size=20, color='deep', bold=True)
    cy = y + 22 + 46
    for i, t in enumerate(do, 1):
        th = max(30, est_lines(t, size, cw - 44 - 40) * size * 1.38 * 4 / 3)
        badge(s, x + cw + 42, cy, 28, str(i), fill='teal', size=12)
        s.text(x + cw + 42 + 40, cy, cw - 44 - 40, th, t, size=size, valign='m' if th <= 32 else 't')
        cy += th + 14


def flow_box(s, x, y, w, h, head, lines, fill='mist', head_size=16.5, size=13.5):
    """試驗流程圖用的方塊：一行標題＋數行說明"""
    s.rect(x, y, w, h, fill=fill, r=12)
    s.text(x + 14, y + 8, w - 28, 30, head, size=head_size, color='deep', bold=True, valign='m')
    s.text(x + 14, y + 42, w - 28, h - 46, [P(t, after=3) for t in lines], size=size)


def arm_box(s, x, y, w, h, label, n, fill, color):
    s.rect(x, y, w, h, fill=fill, r=10)
    s.text(x + 14, y, w - 96, h, label, size=15.5, color=color, bold=True, valign='m')
    s.text(x + w - 92, y, 80, h, n, size=14, color=color, align='r', valign='m')


# ═════════════════════ 資訊圖元件（SURMOUNT-MAINTAIN 詳解、肌肉專題共用） ═════════════════════
ARM3 = (('續用 MTD', 'teal', 'white'), ('降為 5 mg', 'amber', 'ink'), ('改為安慰劑', 'coral', 'white'))
ARM_NUM = ('teal', 'amberD', 'coral')      # 各組數字用的文字色（amber 在白底上對比不足，改用深色）


def cap(s, x, y, w, t, size=12.5, color='slate', align='l'):
    """區塊小標"""
    s.text(x, y, w, 22, t, size=size, color=color, bold=True, valign='m', align=align)


def big(s, x, y, w, value, size=40, color='deep', align='l'):
    """大數字。回傳底部 y。"""
    h = round(size * 4 / 3 * 1.16)
    s.text(x, y, w, h, value, size=size, color=color, bold=True, align=align, valign='m',
           lh=round(size * 1.16, 1))
    return y + h


def dots(s, x, y, n_on, color, d=17, gap=6.4, off='line'):
    """10 × 10 圖示陣列：由下往上、由左往右著色 n_on 格。回傳邊長。"""
    for i in range(100):
        r, c = divmod(i, 10)
        s.oval(x + c * (d + gap), y + (9 - r) * (d + gap), d, d, fill=color if i < n_on else off)
    return 10 * (d + gap) - gap


def note_list(s, x, y, w, items, head_size=15, body_size=13, gap=13):
    """不加外框的條列：標題＋內文，以細線分隔。回傳底部 y。"""
    for i, (h_, b_) in enumerate(items):
        lh = round(head_size * 1.3, 1)
        hh = est_lines(h_, head_size, w) * lh * 4 / 3
        s.text(x, y, w, hh, h_, size=head_size, color='deep', bold=True, lh=lh)
        y += hh + 4
        ps = norm_paras(b_, body_size, 'ink', False, 'l', None)
        bh = paras_height(ps, w)
        s.add(t='text', x=x, y=y, w=w, h=bh, paras=ps, valign='t')
        y += bh + gap
        if i < len(items) - 1:
            s.line(x, y, x + w, y, color='line', w=1)
            y += gap
    return y


def legend_row(s, x, y, items, size=12.5, gap=18):
    """色塊圖例：items = [(色名, 文字)]。回傳右端 x。"""
    for col, lab in items:
        s.rect(x, y + 5, 12, 12, fill=col, r=3)
        w = round(text_px(lab, size) * 1.06 + 10)
        s.text(x + 18, y, w, 24, lab, size=size, color='ink', valign='m')
        x += 18 + w + gap
    return x


# ═════════════════════ SURMOUNT-MAINTAIN 詳解 ═════════════════════
def maintain_detail():
    """依 surmount-maintain.zh-TW.md 撰寫；數值回查 Lancet 正文、Appendix 1–2、設計論文與 ObesityWeek、ESC 報告。"""
    S = []
    LAN = 'Horn DB, et al. Lancet 2026'

    # ───────────────────────── 1 由 441 人到四種分母 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜由 441 人到四種分母：每個數字數的是誰', mins=1.5, section=SEC2,
              source=f'{LAN}；Figure 2、Tables 1–3 與正文｜Horn DB, et al. Obesity 2025（設計論文；doi:10.1002/oby.70014）',
              notes="""
接下來用幾張投影片，把 SURMOUNT-MAINTAIN 拆開來讀。先從分母開始，因為同一篇論文裡至少有四種。
最上面一列是開始用藥的 441 人，全部接受開放標籤的 tirzepatide 60 週。第二列是第 60 週隨機分派的 378 人：續用最大耐受劑量 140 人、降為 5 毫克 144 人、安慰劑 94 人。灰色的一段是沒有進入隨機期的 63 人，其中 18 人的原因是不良事件。
第三列是安全性分析，條件是在維持期至少接受一次分派的試驗藥，共 372 人，這是 Table 3 的分母。第四列是療效分析族群，另外排除誤納入者，共 370 人，Table 2 的主要與次要終點都用這個族群。最後一列是平台者的終點。第 48 到 60 週體重變化小於 5% 的人，三組是 118、120 與 80 人，共 318 人；Table 2「保留至少八成減重」列出的分母，是其中在第 112 週有數值的 116、118 與 76 人，共 310 人。
有兩點要記住。第一，平台是分層因子與次群的定義，不是入選條件；還在減重的人同樣可以進入隨機比較。第二，導入期的篩選會限制外推的對象：這項試驗回答的是「已經耐受高劑量、並且減重至少 5% 的人，接下來怎麼選」。在這群人之間，三種策略仍然由隨機分派決定，組間比較是成立的。
378 人中有 345 人完成試驗；但完成試驗、持續原方案與達到體重目標是三件事，接受救援的人仍然可以完成追蹤。""")
    ev_tag(s, 'rct', '受試者流程與分析族群')
    bx, sc, bh = 300, 440 / 441, 34
    legend_row(s, bx, TOP - 4, [(c, n) for n, c, _ in ARM3] + [('line', '未進入隨機期')])
    rows = [('開始用藥', '第 0 週｜開放標籤導入期', 441, None,
             '2.5 mg 起始，每 4 週調升 2.5 mg 至最大耐受劑量（MTD，10 或 15 mg）。基線平均 113.8 kg、BMI 40.1 kg/m²。'),
            ('隨機分派', '第 60 週｜3:3:2，雙盲', 378, (140, 144, 94),
             '須已耐受 ≥10 mg 且減重 ≥5%。63 人未進入隨機期，其中 18 人的原因為不良事件。'),
            ('安全性分析', '至少接受一次分派的試驗藥', 372, (139, 142, 91),
             'Table 3 的分母；不含救援之後的事件。'),
            ('療效分析', 'mITT；另排除誤納入者', 370, (138, 142, 90),
             'Table 2 主要與次要終點的分析族群。'),
            ('平台者終點', '達平台且第 112 週有數值', 310, (116, 118, 76),
             '第 48→60 週體重變化 <5% 者共 318 人（118｜120｜80）；Table 2「保留 ≥80%」的分母是其中第 112 週有數值的 310 人。')]
    y0, rh = 162, 86
    for i, (h_, sub, n, parts, note) in enumerate(rows):
        y = y0 + i * rh
        s.text(MX, y - 10, 236, 32, h_, size=17, color='deep', bold=True, valign='m')
        s.text(MX, y + 20, 236, 22, sub, size=12.5, color='slate', valign='m')
        if parts is None:
            s.rect(bx, y, n * sc, bh, fill='deep', r=6)
        else:
            cx = bx
            for (_, col, tc), k in zip(ARM3, parts):
                s.rect(cx, y, k * sc - 3, bh, fill=col, r=6)
                s.text(cx, y, k * sc - 3, bh, str(k), size=14, color=tc, bold=True, align='c', valign='m')
                cx += k * sc
            if n == 378:
                s.rect(cx, y, 63 * sc - 3, bh, fill='line', r=6)
                s.text(cx, y, 63 * sc - 3, bh, '63', size=13, color='slate', bold=True, align='c', valign='m')
        s.text(bx + 441 * sc + 14, y - 3, 70, bh + 6, str(n), size=24, color='deep', bold=True, valign='m', lh=28)
        s.text(836, y - 18, 388, 70, note, size=12.5, valign='m')
        if i < len(rows) - 1:
            s.line(MX, y + 60, MX + CW, y + 60, color='line', w=1)
    band(s, '完成試驗 345/378 人；「完成試驗」「持續原方案」「達到體重目標」是三件事，各有各的分母。')
    S.append(s)

    # ───────────────────────── 2 主要終點的修訂 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜主要終點的修訂：分母、起點與研究問題都不同', mins=1.4, section=SEC2,
              source=f'{LAN}；Appendix 1（protocol 修訂紀錄、SAP）｜Horn DB, Obesity 2025｜ClinicalTrials.gov NCT06047548（2026-12-06 查閱）',
              notes="""
這一張說明為什麼同一項試驗在不同文件裡，主要終點並不相同。
2025 年發表的設計論文，主要終點是已達平台者平均保留多少原減重量。2025 年 12 月 5 日的 amendment c，把修正治療策略估計目標列為主要分析，並取消保留率原訂的 0% 到 100% 上下限。2026 年 1 月 20 日的 amendment d，把原來的關鍵次要終點，也就是第 0 到 112 週的體重變化百分比，升為主要終點；平台者的保留率改列關鍵次要終點。作者在修訂表中說明，理由是讓結果比較容易解讀與溝通。
1 月 20 日同時是試驗登錄上的研究完成日；附錄所收的統計分析計畫，日期是 2 月 17 日。今年 12 月 6 日查閱時，ClinicalTrials.gov 的頁面最後更新於 3 月 25 日，主要終點仍然列為平台者的平均保留率。
下方的表把兩個終點並排。分析對象不同：一個只算已達平台者，一個是全分析族群。起算點不同：一個以第 60 週已經減去的重量為分母，一個以治療前的體重為分母。回答的問題也不同。
判讀上有兩點。第一，文件可以核實修訂的內容與日期，但實際的揭盲日無法由這些日期確定。第二，正式推論以最終計畫書、統計分析計畫與發表版本為準；兩個終點的結果方向一致，建議並列閱讀，而不是只引用其中一個。""")
    ev_tag(s, 'rct', '計畫書與登錄紀錄')
    ty = 200
    s.line(MX, ty, MX + CW, ty, color='line', w=3)
    nodes = [(168, '2025 年', '設計論文', 'Obesity 2025。主要終點：平台者平均保留的原減重量', 'slate'),
             (206, '2025-12-05', 'Amendment c', '修正治療策略估計目標列為主要分析；取消保留率 0–100% 的上下限', 'amber'),
             (250, '2026-01-20', 'Amendment d', '第 0→112 週體重變化升為主要終點；平台者保留率改列關鍵次要。同日為登錄的研究完成日', 'coral'),
             (150, '2026-02-17', '統計分析計畫', '附錄所收版本的日期', 'slate'),
             (196, '2026-03-25', 'ClinicalTrials.gov', '最後更新；主要終點仍列平台者平均保留率', 'slate'),
             (168, '2026-05-12', 'Lancet 線上發表', '依最終 protocol 與統計分析計畫報告', 'teal')]
    nx = MX
    for w_, date, name, desc, col in nodes:
        s.text(nx, ty - 46, w_, 28, date, size=17, color='deep', bold=True, valign='m')
        s.oval(nx, ty - 9, 18, 18, fill=col)
        s.text(nx, ty + 16, w_ - 8, 28, name, size=14, color='deep', bold=True, valign='m')
        s.text(nx, ty + 44, w_ - 10, 96, desc, size=12.5, color='ink')
        nx += w_ + 6
    s.table(MX, 372, [200, 484, 484], ['', '原主要終點（設計論文）', '最終主要終點（amendment d 之後）'],
            [['指標', '平台者平均保留的原減重量（%）', '第 0→112 週的體重變化（%）'],
             ['分析對象', '已達平台者', '全分析族群（138｜142｜90 人）'],
             ['起算點', '第 60 週時已減去的重量', '第 0 週（治療前）的體重'],
             ['回答的問題', '原先減掉的重量，保住幾成？', '由開始治療到一年維持期結束，淨減多少？'],
             ['在發表版本中', '關鍵次要終點', '主要終點']],
            head_h=34, row_h=35, size=13.5, head_size=13.5,
            head_fill=['deep', 'slate', 'teal'], head_color=['white', 'white', 'white'], align=['l', 'l', 'l'])
    band(s, '修訂的內容與日期可由文件核實，實際揭盲日則無法確定；兩個終點應並列閱讀，不宜只引用其中一個。', size=16.5)
    S.append(s)

    # ───────────────────────── 3 同一位病人，四個答案 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜同一位病人，四個答案：Table 2 各列的意義', mins=2.0, section=SEC2,
              source=f'{LAN}；Table 2（修正治療策略估計目標）｜Horn DB, et al. Obesity 2025, Table 1。左圖為教學例，非試驗資料',
              notes="""
同一位病人的體重，可以算出四個不同的結果，而且都出現在 Table 2。
左邊是教學例：一位病人由 100 公斤減到第 60 週的 80 公斤，一年後是 86 公斤。
第一個問法是淨減多少，86 減 100 再除以 100，是負 14%。這對應主要終點：三組是負 21.9%、負 16.6% 與負 9.9%。
第二個問法是由改變劑量那天算起回升多少，6 公斤除以 80，是正 7.5%。Table 2 的三組是負 0.2%、正 7.0% 與正 15.2%，換成公斤是負 0.2、正 6.0 與正 12.8。如果病人問「降量之後大概會回來多少」，這一列最直接。
第三個問法是原先減掉的 20 公斤還保留多少，14 除以 20，是 70%。已達平台者的平均是 96.5%、67.9% 與 42.8%。保留率可以超過 100%，表示繼續減重；也可以低於 0%，表示超過治療前的體重。
第四個問法是有沒有保留至少八成。這位病人保留 70%，所以沒有達標。已達平台者達標的比例是 77.5%、42.4% 與 10.4%。
以 5 毫克組來說，平均保留 67.9%，和只有 42.4% 的人保留至少八成，兩句話同時成立：前者是公斤數的平均，後者是人數的比例。表中都是模型估計，不能用三組的平均體重直接重算，也不能把平均保留率當作成功人數的比例。""")
    ev_tag(s, 'rct', '終點的定義')
    cap(s, MX, TOP - 2, 420, '教學例：100 → 80 → 86 kg（非試驗資料）')
    X, Y = xy_chart(s, MX, 150, 420, 430,
                    [dict(name='', color='deep', pts=[(0, 100, '100 kg', 't'), (60, 80, '80 kg', 'b'), (112, 86, '86 kg', 't')])],
                    xr=(-14, 150), yr=(74, 106), xticks=[(0, '第 0 週'), (60, '第 60 週'), (112, '第 112 週')],
                    yticks=[80, 90, 100], legend=False, zero=False)
    s.line(X(0), Y(100), X(140), Y(100), color='slate', w=1, dash=True)
    s.line(X(60), Y(80), X(140), Y(80), color='slate', w=1, dash=True)
    s.line(X(112), Y(86), X(140), Y(86), color='slate', w=1, dash=True)
    s.line(X(30), Y(100), X(30), Y(80), color='teal', w=3)
    s.text(X(30) - 96, Y(84) - 12, 88, 24, '**減去 20 kg**', size=12.5, color='teal', align='r', valign='m')
    s.line(X(132), Y(80), X(132), Y(86), color='coral', w=4)
    s.text(X(132) - 100, Y(83) - 12, 92, 24, '**回升 6 kg**', size=12.5, color='coral', align='r', valign='m')
    s.line(X(132), Y(86), X(132), Y(100), color='teal', w=4)
    s.text(X(132) - 100, Y(93) - 12, 92, 24, '**保留 14 kg**', size=12.5, color='teal', align='r', valign='m')
    qx = 506
    cap(s, qx, TOP - 2, 360, '問法與算式')
    cap(s, 872, TOP - 2, 126, '這位病人', align='c')
    cap(s, 1004, TOP - 2, 220, 'Table 2 的三組估計', align='c')
    qs = [('淨減多少？', '(86 − 100) ÷ 100｜相對治療前；主要終點', '−14%',
           ('−21.9%', '−16.6%', '−9.9%'), '全分析族群，第 0→112 週'),
          ('分派後回升多少？', '(86 − 80) ÷ 80，即 +6 kg｜相對第 60 週', '+7.5%',
           ('−0.2%', '+7.0%', '+15.2%'), '−0.2｜+6.0｜+12.8 kg'),
          ('原減重量保留幾成？', '(100 − 86) ÷ (100 − 80)｜可高於 100% 或低於 0%', '70%',
           ('96.5%', '67.9%', '42.8%'), '已達平台者；模型估計的平均'),
          ('是否保留 ≥80%？', '70% 與 80% 的門檻比較｜計算的是人數', '未達標',
           ('77.5%', '42.4%', '10.4%'), '90/116｜50/118｜8/76 人')]
    for i, (q, f_, ans, vals, sub) in enumerate(qs):
        y = 158 + i * 106
        badge(s, qx, y + 4, 30, str(i + 1), size=13)
        s.text(qx + 42, y, 318, 30, q, size=16.5, color='deep', bold=True, valign='m')
        s.text(qx + 42, y + 32, 318, 48, f_, size=12.5, color='slate')
        s.text(868, y, 134, 62, ans, size=25, color='deep', bold=True, align='c', valign='m', lh=30)
        for k, ((_, col, tc), v) in enumerate(zip(ARM3, vals)):
            s.rect(1004 + k * 74, y + 8, 72, 30, fill=col, r=6)
            s.text(1004 + k * 74, y + 8, 72, 30, v, size=12.5, color=tc, bold=True, align='c', valign='m')
        s.text(996, y + 43, 236, 24, sub, size=11.5, color='slate', align='c', valign='m')
        if i < 3:
            s.line(qx, y + 94, MX + CW, y + 94, color='line', w=1)
    band(s, '平均保留率是公斤數的平均，≥80% 是達標人數的比例；兩者不可互換，也不能用三組的平均體重重算。', size=16.5)
    S.append(s)

    # ───────────────────────── 4 每 100 位已達平台者 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜每 100 位已達平台者，一年後幾人保住八成減重', mins=1.6, section=SEC2,
              source=f'{LAN}；Table 2、Figure 3F（修正治療策略估計目標）。圖示依 Table 2 的比例四捨五入，為講者重繪',
              notes="""
把剛才第四個問法換成門診容易說明的絕對人數。
每個方陣是 100 位已達平台的受試者，著色的是一年後保留至少八成原減重量的人。續用原劑量大約 78 人，Table 2 是 77.5%，116 人中的 90 人；降為 5 毫克大約 42 人，118 人中的 50 人；改為安慰劑大約 10 人，76 人中的 8 人。
相對停藥，分派到 5 毫克每 100 人多 32 人達標，95% 信賴區間 21 到 43 人；續用原劑量多 67 人，信賴區間 57 到 78 人。這兩個差值都是預設的比較，P 值小於 0.0001。
引用時有兩個地方容易出錯。第一，42.4% 除以 10.4% 大約是 4.1 倍，這是兩組達標機率的比，請不要引用成模型的勝算比。第二，如果門診的另一個選項是續用原劑量：以分派後的平均體重變化來看，5 毫克組與原劑量組相差大約 6.2 公斤，這只是正 6.0 與負 0.2 的算術差；試驗沒有設定 5 毫克對原劑量的非劣性界值，也不能由兩組各自對安慰劑的信賴區間，推出兩種劑量互比的正式區間。
所以對病人可以這樣說：降到 5 毫克，大約四成的人能守住八成的減重成果，比停藥好得多，但明顯少於續用原劑量。""")
    ev_tag(s, 'rct', '關鍵次要終點')
    cap(s, MX, TOP - 2, 780, '已達平台者：第 112 週保留 ≥80% 原減重量的人（每格 1 人；依 Table 2 的比例四捨五入）')
    gy = 158
    data = [(78, '77.5%', '90/116'), (42, '42.4%', '50/118'), (10, '10.4%', '8/76')]
    cxs = []
    for i, ((nm, col, tc), (n, pct, frac)) in enumerate(zip(ARM3, data)):
        x = MX + i * 268
        chip(s, x, gy, nm, fill=col, color=tc)
        side = dots(s, x, gy + 40, n, col)
        cxs.append(x + side / 2)
        big(s, x, gy + 40 + side + 6, 150, pct, size=32, color=ARM_NUM[i])
        s.text(x + 146, gy + 40 + side + 22, 84, 24, frac, size=13.5, color='slate', valign='m')
    by = gy + 40 + 228 + 6 + 50 + 12
    s.line(cxs[1], by, cxs[2], by, color='amber', w=3)
    s.text(cxs[1] - 40, by + 4, cxs[2] - cxs[1] + 80, 22, '**比停藥多約 32 人**（95% CI 21–43）', size=13,
           color='amberD', align='c', valign='m')
    s.line(cxs[0], by + 40, cxs[2], by + 40, color='teal', w=3)
    s.text(cxs[0], by + 44, cxs[2] - cxs[0], 22, '**比停藥多約 67 人**（95% CI 57–78）', size=13,
           color='teal', align='c', valign='m')
    note_list(s, 876, 160, 348, [
        ('絕對差：每 100 人多 32 人',
         '5 mg 對安慰劑的估計差為 32.0 個百分點（95% CI 21.0–43.0）；續用原劑量為 67.1（56.7–77.5）。兩者 P <0.0001。'),
        ('「4.1 倍」的讀法',
         '42.4% ÷ 10.4% ≈ 4.1，是兩組達標機率之比；不是模型的 odds ratio。'),
        ('5 mg 對原劑量',
         '分派後的平均體重變化相差約 6.2 kg（+6.0 與 −0.2 的算術差）。試驗未設定非劣性界值，沒有兩種劑量互比的正式區間。'),
    ], head_size=15.5, body_size=13)
    band(s, '「平均保留 67.9%」與「42.4% 的人保留 ≥80%」同時成立；選用哪一個數字，印象差別很大。')
    S.append(s)

    # ───────────────────────── 5 救援規則 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜救援治療的規則：誰、何時、用什麼劑量', mins=2.0, section=SEC2,
              source=f'{LAN}；Methods、Table 2、Figures 1–3｜最終 protocol (d) §6.9.1 與訪視表｜Horn DB, et al. Obesity 2025, Figure 1、§2.4',
              notes="""
救援治療的規則，決定了第 84 週之後的曲線該怎麼讀。
左圖是設計論文的原圖。由第 84 週起，如果在門診空腹量得的體重，已經回升達到第 0 到 60 週減重量的一半，就可以接受救援。以 100 公斤減到 80 公斤的人來說，回到 90 公斤就符合。門檻以第 60 週的體重計算；之後體重如果再創新低，也不會改用最低點。
左下說明門檻會隨原先的減重量而變。先減 10 公斤的人，回升 5 公斤就符合；先減 30 公斤的人，要回升 15 公斤。後者即使回升的公斤數比較多，也可能還沒有接受救援。
右邊是實際接受救援的比例：續用組 138 人中 11 人，8%；5 毫克組 142 人中 35 人，25%；安慰劑組 90 人中 60 人，67%。
救援的劑量依原分組而不同。安慰劑組由每週 5 毫克重新開始，5 毫克組由 7.5 毫克向上調整。續用組有一處文獻上的差異：Lancet 的方法寫的是續用原來的 10 或 15 毫克，最終計畫書的救援表則寫調到 12.5 毫克、再到 15 毫克。公開資料沒有逐人的救援前後劑量，這 11 人中有多少人實際加量，無法判定。
右下是資格評估的時點：固定在第 84、96 與 104 週；第 88、92、100 週如果由遠距訪視改為到院，也可以評估；第 112 週不再評估。所以 25% 與 67% 是實際接受救援的比例，不等於曾經越過門檻的比例，也不能用來推算停藥後第幾週一定需要恢復用藥。""")
    ev_tag(s, 'rct', '救援設計')
    figure(s, MX, TOP, 600, 292, 'maintain-design-fig1.png',
           '原圖：Horn DB, et al. Obesity 2025, Figure 1｜CC BY，未修改',
           alt='SURMOUNT-MAINTAIN 設計示意：減重期、第 48 至 60 週的平台定義、維持期，以及第 84 週起回升達原減重量 50% 可接受救援')
    cap(s, MX, 430, 600, '門檻依第 60 週的減重量計算：同樣是「回升一半」，公斤數不同')
    for i, (lost, txt) in enumerate([(10, '回升 5 kg 即符合'), (30, '須回升 15 kg 才符合')]):
        y = 460 + i * 58
        s.text(MX, y, 116, 40, f'先減 {lost} kg', size=14.5, color='deep', bold=True, valign='m')
        w_ = lost * 9
        s.rect(MX + 120, y + 6, w_, 28, fill='tealT', r=6)
        s.rect(MX + 120, y + 6, w_ / 2, 28, fill='coral', r=6)
        s.text(MX + 120, y + 6, w_ / 2, 28, f'{lost // 2} kg', size=12.5, color='white', bold=True, align='c', valign='m')
        s.text(MX + 120 + w_ + 12, y, 200, 40, txt, size=13.5, valign='m')
    rx, rw = 690, 534
    cap(s, rx, TOP - 2, rw, '第 84 週起實際接受救援的人，與救援的起始劑量')
    res = [('8%', '11/138', 7.9, 'Lancet Methods：續用原 10 或 15 mg；最終 protocol §6.9.1：調至 12.5 mg、再至 15 mg（已達 15 mg 者維持）。實際加量人數未公開。'),
           ('25%', '35/142', 24.6, '由 7.5 mg 起向上調整。'),
           ('67%', '60/90', 66.7, '由每週 5 mg 重新開始。')]
    for i, ((nm, col, tc), (pct, frac, v, reg)) in enumerate(zip(ARM3, res)):
        y = 158 + i * 100
        chip(s, rx, y, nm, fill=col, color=tc)
        s.text(rx, y + 34, 96, 44, pct, size=30, color=ARM_NUM[i], bold=True, valign='m', lh=35)
        s.text(rx + 92, y + 46, 60, 24, frac, size=12.5, color='slate', valign='m')
        s.text(rx + 164, y - 2, rw - 164, 66, reg, size=12.5, valign='m')
        s.rect(rx + 164, y + 70, rw - 164, 10, fill='mist', r=5)
        s.rect(rx + 164, y + 70, (rw - 164) * v / 100, 10, fill=col, r=5)
    ty, tx0, tw_ = 514, rx, rw - 10

    def WX(wk):
        return tx0 + (wk - 60) / 52 * tw_

    cap(s, rx, 448, rw, '救援資格的評估時點（週）')
    s.rect(WX(60), ty - 9, WX(84) - WX(60), 18, fill='mist', r=9)
    s.text(WX(60), ty - 34, WX(84) - WX(60), 24, '前 24 週不提供救援', size=11.5, color='slate', align='c', valign='m')
    s.line(WX(60), ty, WX(112), ty, color='slate', w=1.5)
    for wk, kind in [(60, 'tick'), (72, 'tick'), (84, 'on'), (88, 'opt'), (92, 'opt'), (96, 'on'), (100, 'opt'), (104, 'on'), (112, 'tick')]:
        if kind == 'on':
            s.oval(WX(wk) - 8, ty - 8, 16, 16, fill='deep')
        elif kind == 'opt':
            s.oval(WX(wk) - 6, ty - 6, 12, 12, fill='line')
        else:
            s.line(WX(wk), ty - 6, WX(wk), ty + 6, color='slate', w=1.5)
        s.text(WX(wk) - 22, ty + 12, 44, 18, str(wk), size=11.5, color='ink' if kind == 'on' else 'slate',
               bold=(kind == 'on'), align='c', valign='m')
    legend_x = legend_row(s, rx, ty + 34, [('deep', '固定評估'), ('line', '遠距改為到院時可評估')], size=11.5, gap=14)
    s.text(legend_x, ty + 34, 150, 24, '第 112 週不評估', size=11.5, color='slate', valign='m')
    band(s, '兩個不同的「三分之二」：5 mg 平台者平均保留約三分之二的減重量；安慰劑組約三分之二的人接受救援。', size=16.5)
    S.append(s)

    # ───────────────────────── 6 救援之前與三種分析 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜救援前與三種分析：排序穩定，停藥組數值不穩', mins=2.0, section=SEC2,
              source=f'{LAN}；Table 2、Figure 3B、3E 與圖說｜統計分析計畫 §4.1.2.1.3–4、§4.1.2.2.1。右圖依原文標示的估計值重繪',
              notes="""
救援之後的資料怎麼處理，對結論的影響有多大？這一張分兩部分回答。
左邊是第 84 週，也就是開放救援之前。相對治療前，三組分別還輕 22.4%、18.7% 與 12.3%；5 毫克對安慰劑的差是負 6.4 個百分點，95% 信賴區間負 8.2 到負 4.7。平台者在這個時點的平均保留率是 101.9%、81.7% 與 52.6%。也就是說，降量優於停藥的方向，在需要對救援後資料作任何假設之前，就已經出現。
右邊看第 112 週平台者的平均保留率，用三種分析各算一次。
第一列是主要分析，修正治療策略估計目標：96.5%、67.9% 與 42.8%。第二列是支持性的療效估計目標，救援之後以救援前最差的觀察值代入：100.0%、70.5% 與 44.3%。第三列是不採用這種代入法的敏感度分析：續用組仍是 100.0%，5 毫克組 69.0%，幾乎不變；安慰劑組卻由 44.3% 掉到 6.0%。
原因是安慰劑組有三分之二的人接受救援，採用哪一種缺失資料的假設，對這一組影響最大。統計分析計畫另外規劃了納入救援後實測資料的分析，但主報告與附錄都沒有列出這項結果。
所以可以有把握地說，三種分析得到的排序是一致的；要留意試驗只檢定各劑量對安慰劑，沒有正式比較兩種劑量。至於「持續停藥一年究竟還能保留幾成」，目前的資料不足以回答。如果只挑沒有接受救援、而且有第 112 週體重的人來比較，安慰劑組會優先留下復胖較少的人，隨機分派的可比性也會受損。""")
    ev_tag(s, 'rct', '預設的敏感度分析')
    cap(s, MX, TOP - 2, 380, '第 84 週｜開放救援之前（相對治療前）')
    w84 = [('−22.4%', '−23.8, −21.1'), ('−18.7%', '−20.1, −17.4'), ('−12.3%', '−13.7, −10.9')]
    for i, ((nm, col, tc), (v, ci)) in enumerate(zip(ARM3, w84)):
        y = 158 + i * 72
        s.oval(MX, y + 14, 14, 14, fill=col)
        s.text(MX + 26, y, 160, 26, nm, size=14.5, color='deep', bold=True, valign='m')
        s.text(MX + 26, y + 26, 160, 22, f'95% CI {ci}', size=11.5, color='slate', valign='m')
        s.text(MX + 196, y - 4, 184, 56, v, size=32, color=ARM_NUM[i], bold=True, align='r', valign='m', lh=37)
        s.line(MX, y + 60, MX + 380, y + 60, color='line', w=1)
    s.text(MX, 386, 380, 190, [
        P('**對安慰劑的差（百分點；95% CI）**', color='deep', after=4),
        P('MTD −10.1（−11.9, −8.4）', after=2),
        P('5 mg **−6.4（−8.2, −4.7）**', after=12),
        P('**平台者的平均保留率（療效估計目標）**', color='deep', after=4),
        P('101.9%｜81.7%｜52.6%', after=2),
        P('5 mg 對安慰劑 +29.1 百分點（21.5–36.8）', color='slate')], size=13.5)
    px, lw_, aw = 476, 236, 470
    ax0 = px + lw_ + 12

    def RX(v):
        return ax0 + v / 110 * aw

    cap(s, px, TOP - 2, 748, '已達平台者平均保留的原減重量，第 112 週（%）：三種分析')
    legend_row(s, ax0, 150, [(c, n) for n, c, _ in ARM3])
    ana = [('主要分析', '修正治療策略估計目標（Table 2）', (96.5, 67.9, 42.8), False),
           ('採 WOCF', '療效估計目標；救援後以最差觀察值代入', (100.0, 70.5, 44.3), False),
           ('不採 WOCF', '療效估計目標；預設的敏感度分析', (100.0, 69.0, 6.0), True)]
    ay = 184
    s.line(RX(100), ay + 6, RX(100), ay + 3 * 98, color='slate', w=1, dash=True)
    for i, (h_, sub, vals, hot) in enumerate(ana):
        cy = ay + i * 98 + 60
        s.text(px, cy - 30, lw_, 28, h_, size=14.5, color='deep', bold=True, valign='m')
        s.text(px, cy - 2, lw_, 46, sub, size=12, color='slate')
        s.line(RX(0), cy, RX(110), cy, color='line', w=2)
        for k, ((_, col, tc), v) in enumerate(zip(ARM3, vals)):
            if hot and k == 2:
                s.oval(RX(v) - 19, cy - 19, 38, 38, fill='coralT')
            s.oval(RX(v) - 9, cy - 9, 18, 18, fill=col)
            s.text(RX(v) - 34, cy - 36, 68, 22, f'{v:.1f}', size=12.5, color=ARM_NUM[k], bold=True, align='c', valign='m')
    by = ay + 3 * 98 + 4
    s.line(RX(0), by, RX(110), by, color='slate', w=1.2)
    for v in (0, 20, 40, 60, 80, 100):
        s.line(RX(v), by, RX(v), by + 5, color='slate', w=1.2)
        s.text(RX(v) - 30, by + 6, 60, 18, f'{v}%', size=11.5, color='slate', align='c')
    s.text(px, by + 30, 748, 50,
           'SAP：任一組的救援比例超過 60% 時，體重分析採 WOCF；安慰劑組符合（67%）。納入救援後實測體重的分析（SAP §4.1.2.1.4），未見於主報告與 Appendix 2。',
           size=12, color='slate')
    band(s, '三種分析的排序一致（兩種劑量未正式互比）；「停藥一年還保留幾成」隨缺失資料的假設由 44% 變成 6%。', size=16.5)
    S.append(s)

    # ───────────────────────── 7 食慾量表 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜食慾量表：停藥約 12 週已回到治療前的水準', mins=1.4, section=SEC2,
              source='Stanford FC, et al. ObesityWeek 2026（SURMOUNT-MAINTAIN 預設的探索性分析）。依原圖標示的數值重繪；未標示數值的時間點不繪',
              notes="""
食慾的變化會不會比磅秤更早出現？這是 ObesityWeek 發表的預設探索性分析，使用兩個量表：Power of Food Scale 評估享樂性飢餓，Food Craving Questionnaire 的精簡版評估對食物的渴求；分數越低表示改善越多。
圖上只畫原圖有標示數值的時點。第 60 週是觀察平均，圖上標示的是 Power of Food Scale 比治療前低 0.7 分、食物渴求量表低 12.3 分；作者在結論中列出的各組範圍，是負 0.6 到負 0.7，以及負 11.7 到負 13.1。
到第 112 週，續用原劑量的人是負 0.8 與負 13.0，降為 5 毫克的人是負 0.6 與負 10.3，大致保留用藥期間的改善；改為安慰劑的人只剩負 0.1 與負 1.1，幾乎回到治療前。對安慰劑的組間差，兩種劑量的 P 值都小於 0.001。
更值得注意的是時間。作者的結論是，改用安慰劑的人，兩項量表在第 72 週、也就是停藥大約 12 週時，就已經回到治療前的水準；體重則是比較漸進地回升。原圖沒有標示第 72 週的數值，所以這裡不畫出來。
這讓「最近比較容易餓嗎」、「開始想吃哪些食物」成為降量或停藥之後合理的問診問題。
限制有四點：這是探索性終點，採療效估計目標；救援之後的資料以最後一次觀察值補上，而安慰劑組有三分之二接受救援，所以後段的數值有不少是救援前的分數；量表並沒有直接量測能量攝取；研究也沒有驗證用某個分數預測個人復胖的準確度。""")
    ev_tag(s, 'conf')
    panels = [('PFS（1–5 分）｜享樂性飢餓', 0.9, [-0.7, -0.8, -0.6, -0.1], '第 112 週對安慰劑的差：5 mg −0.4、MTD −0.6（均 P <0.001）'),
              ('FCQ-T-r（15–90 分）｜食物渴求', 14.5, [-12.3, -13.0, -10.3, -1.1], '第 112 週對安慰劑的差：5 mg −9.1、MTD −11.9（均 P <0.001）')]
    rlabs = [('第 60 週', '觀察平均', 'slate'), ('第 112 週', '續用 MTD', 'teal'), ('第 112 週', '降為 5 mg', 'amber'), ('第 112 週', '改為安慰劑', 'coral')]
    for k, (ttl, vmax, vals, etd) in enumerate(panels):
        x = MX + k * 420
        cap(s, x, TOP - 2, 400, ttl, size=13.5, color='deep')
        s.text(x, TOP + 22, 400, 20, '相對治療前的變化（分）；降低表示改善', size=11.5, color='slate', valign='m')
        zx = x + 158
        for i, ((wk, lab, col), v) in enumerate(zip(rlabs, vals)):
            y = 182 + i * 56
            s.text(x, y, 150, 22, lab, size=13.5, color='deep', bold=True, valign='m')
            s.text(x, y + 20, 150, 20, wk, size=11.5, color='slate', valign='m')
            bw_ = abs(v) / vmax * 180
            s.rect(zx, y + 5, max(bw_, 4), 30, fill=col, r=5)
            s.text(zx + max(bw_, 4) + 10, y, 70, 40, f'{v:+.1f}'.replace('-', '−'), size=16,
                   color=('slate', 'teal', 'amberD', 'coral')[i], bold=True, valign='m')
            if i == 0:
                s.line(x, y + 48, x + 400, y + 48, color='line', w=1)
        s.line(zx, 176, zx, 182 + 4 * 56 - 8, color='slate', w=1.2)
        s.text(x, 412, 400, 44, etd, size=12.5, color='ink')
    s.text(MX, 466, 820, 124, [
        P('PFS：Power of Food Scale；FCQ-T-r：Food Craving Questionnaire–Trait–reduced。預設的探索性終點；療效估計目標、MMRM。', after=3),
        P('第 60 週為圖上標示的觀察平均（作者結論列各組 −0.6 至 −0.7、−11.7 至 −13.1）；第 112 週為模型估計（138｜141｜90 人），救援後的資料以 LOCF 補值。', after=3),
        P('量表並未直接量測能量攝取；研究沒有驗證以分數預測個人復胖的準確度。')], size=12, color='slate')
    dx, dw = 906, 318
    s.rect(dx, TOP, dw, 452, fill='deep', r=16)
    s.text(dx + 26, TOP + 24, dw - 52, 24, '時間上的落差', size=13, color='tealL', bold=True, valign='m')
    s.text(dx + 26, TOP + 52, dw - 52, 62, '第 72 週', size=40, color='white', bold=True, valign='m', lh=46)
    s.text(dx + 26, TOP + 122, dw - 52, 26, '撤藥後約 12 週', size=14, color='mut', valign='m')
    s.text(dx + 26, TOP + 158, dw - 52, 130,
           '作者的結論：改用安慰劑者，兩項量表已回到治療前的水準；體重則較漸進地回升。原圖未標示第 72 週的數值。',
           size=14.5, color='white')
    s.line(dx + 26, TOP + 296, dx + dw - 26, TOP + 296, color='deep2', w=2)
    s.text(dx + 26, TOP + 312, dw - 52, 24, '可用的問診問題', size=13, color='amberL', bold=True, valign='m')
    s.text(dx + 26, TOP + 342, dw - 52, 90, [P('「最近比較容易餓嗎？」', after=6), P('「開始想吃哪些食物？」')],
           size=16.5, color='white', bold=True)
    band(s, '食慾恢復早於體重回升，可作為問診線索；量表分數能否預測個人復胖，尚未驗證。')
    S.append(s)

    # ───────────────────────── 8 誰適合降為 5 mg ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜誰適合降為 5 mg：三個比例與分母的數學關係', mins=1.6, section=SEC2,
              source=f'{LAN}；Table 2｜Thethi TK, et al. ObesityWeek 2026（事後分析）｜Laffin LJ, et al. ESC 2026（事後分析）。右圖為教學例',
              notes="""
能不能事先挑出適合降到 5 毫克的人？目前有三個常被引用的比例，都來自同一個 5 毫克組。
第一個是母試驗的 42.4%，118 人中的 50 人，條件是已達平台、而且保留至少八成。第二個是 ObesityWeek 的事後分析，以保留至少 75% 分組，142 人中 77 人符合，54.2%。第三個是歐洲心臟學會的事後分析，132 人中 69 人，52%，門檻同樣是 75%。這三個數字的門檻、分析集與缺失值處理都不同，要隨原報告閱讀，不能當作三份獨立的驗證。
事後分析發現，前 8 週或前 60 週減重較多的人，後續比較容易維持。但這裡有一個數學上的關係，右圖用兩個人說明。兩個人同樣回升 5 公斤：先減 10 公斤的人，保留率是 50%；先減 30 公斤的人，保留率是 83%。回升的公斤數一樣，只因為分母不同，一個達標、一個沒有。
所以「減得多的人比較容易達到保留門檻」的關聯，可能有一部分來自指標本身的分母。Table 2 另有以固定門檻定義的終點可以對照：隨機時已減重至少 15% 的人，一年後仍維持至少 15% 的比例，是續用組 94.2%、5 毫克組 64.9%、安慰劑組 22.3%。這一項採療效估計目標，屬於未納入多重性控制的其他次要終點，和 42.4% 的估計目標不同。
結論是，目前沒有經過外部驗證的預測工具，可以替個別病人指定最佳的維持劑量；降量之後仍然要靠追蹤來判斷。""")
    ev_tag(s, 'posthoc', '含會議報告')
    cap(s, MX, TOP - 2, 540, '同一個 5 mg 組，三個「維持成功」的比例')
    rr = [('42.4%', '已達平台，且保留 ≥80%', '50/118｜Lancet Table 2，關鍵次要終點'),
          ('54.2%', '保留 ≥75%', '77/142｜ObesityWeek 2026，事後分析'),
          ('52%', '保留 ≥75%', '69/132｜ESC 2026，事後分析')]
    for i, (pct, defn, src_) in enumerate(rr):
        y = 158 + i * 92
        s.text(MX, y, 176, 70, pct, size=38, color='amberD', bold=True, valign='m', lh=44)
        s.text(MX + 186, y + 8, 354, 28, defn, size=16.5, color='deep', bold=True, valign='m')
        s.text(MX + 186, y + 38, 354, 24, src_, size=12.5, color='slate', valign='m')
        s.line(MX, y + 80, MX + 540, y + 80, color='line', w=1)
    s.text(MX, 444, 540, 130, [
        P('門檻、分析集與缺失值的處理各不相同，須隨原報告閱讀；不是三份獨立的驗證。', after=8),
        P('以固定門檻對照（Table 2；療效估計目標，未納入多重性控制）：隨機時已減重 ≥15% 者，一年後仍維持 ≥15% 的比例為 **94.2%｜64.9%｜22.3%**（100/106、71/109、16/71）。')],
        size=13.5)
    cx0, cw_ = 660, 564
    cap(s, cx0, TOP - 2, cw_, '兩個人同樣回升 5 kg：保留率不同，只因為分母不同')
    kgp = 14
    for i, (who, lost, keep, pct, col, verdict) in enumerate([('A｜先減 10 kg', 10, 5, '50%', 'coral', '未達 75% 的門檻'),
                                                             ('B｜先減 30 kg', 30, 25, '83%', 'teal', '達到門檻')]):
        y = 164 + i * 122
        s.text(cx0, y, 300, 26, who, size=16, color='deep', bold=True, valign='m')
        s.rect(cx0, y + 34, keep * kgp - 2, 38, fill='teal', r=6)
        s.text(cx0, y + 34, keep * kgp - 2, 38, f'保留 {keep}', size=12.5, color='white', bold=True, align='c', valign='m')
        s.rect(cx0 + keep * kgp, y + 34, 5 * kgp, 38, fill='coralL', r=6)
        s.text(cx0 + keep * kgp, y + 34, 5 * kgp, 38, '回升 5', size=12.5, color='ink', bold=True, align='c', valign='m')
        s.text(cx0 + 436, y + 18, 128, 54, pct, size=34, color=col, bold=True, align='r', valign='m', lh=40)
        s.text(cx0 + 380, y + 78, 184, 24, verdict, size=12.5, color='slate', align='r', valign='m')
        s.text(cx0, y + 78, 300, 22, f'原減重量 {lost} kg', size=12, color='slate', valign='m')
    s.line(cx0, 410, cx0 + cw_, 410, color='line', w=1)
    s.text(cx0, 424, cw_, 30, '保留率 ＝（原減重量 − 回升量）÷ 原減重量', size=16, color='deep', bold=True, valign='m')
    s.text(cx0, 462, cw_, 112, [
        P('前 60 週減得越多，分母越大；同樣的回升量，就越容易達到保留門檻。', after=6),
        P('「早期減重較多者較能維持」的關聯（事後分析），可能有一部分來自指標本身。')], size=13.5)
    band(s, '目前沒有經外部驗證、可替個人指定維持劑量的預測工具；降量之後仍須以追蹤判斷。')
    S.append(s)

    # ───────────────────────── 9 耐受度 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜耐受度：維持期的分母是已耐受高劑量的人', mins=1.6, section=SEC2,
              source=f'{LAN}；Figure 2、Table 3 與正文的安全性結果；Appendix 2 Table S4（SF-36v2）、Table S5',
              notes="""
降低劑量能不能改善腸胃道耐受度？先看是誰留在分母裡。
左邊是導入期。開始用藥的 441 人中，291 人、也就是 66%，通報過腸胃道不良事件；11 人、2%，因為腸胃道事件停用試驗治療。最後有 63 人沒有進入隨機期，其中 18 人的原因是不良事件。
右邊是維持期，分母是實際接受分派試驗藥的人，而且不含救援之後的事件。至少一項不良事件：續用組 56%，5 毫克組 50%，安慰劑組 45%。噁心、嘔吐或腹瀉至少一項：14%、7% 與 3%，數值上隨劑量遞減；原文沒有直接比較兩個 tirzepatide 組。嚴重不良事件是 0、2 與 1 人；三組都沒有人因為腸胃道事件停藥。導入期有一例死亡，研究者評估與治療無關；維持期沒有死亡。
這些數字對已有症狀的病人有參考價值，但解讀要保守。能進入隨機期的人都已經耐受高劑量，最初因為不適而退出的人不在這張表的分母裡；安慰劑組比較早接受救援，而救援之後的事件沒有列入。所以不能用這三欄估計新用藥者的風險，也不能證明降量可以避免嚴重事件；試驗的規模與事件數也不足以比較罕見的傷害。
最後一列是自評的身體功能。SF-36 身體功能分數到第 112 週相對治療前的變化，續用組比安慰劑高 1.9 分，5 毫克組高 1.2 分，後者的信賴區間跨過 0。體重與腰圍較好，並不保證病人感受得到功能上的差別。""")
    ev_tag(s, 'rct', '安全性與自評功能')
    cap(s, MX, TOP - 2, 470, '導入期 60 週｜441 人，開放標籤，調升至 MTD')
    lead = [('66%', '291 人通報腸胃道不良事件', 66, 'deep'),
            ('2%', '11 人因腸胃道事件停用試驗治療', 2.5, 'coral'),
            ('14%', '63 人未進入隨機期；18 人因不良事件', 14.3, 'slate')]
    for i, (pct, lab, v, col) in enumerate(lead):
        y = 160 + i * 104
        s.text(MX, y, 124, 60, pct, size=36, color=col, bold=True, valign='m', lh=42)
        s.text(MX + 132, y + 2, 338, 46, lab, size=13.5, valign='m')
        s.rect(MX + 132, y + 54, 338, 10, fill='mist', r=5)
        s.rect(MX + 132, y + 54, 338 * v / 100, 10, fill=col, r=5)
        if i < 2:
            s.line(MX, y + 84, MX + 470, y + 84, color='line', w=1)
    s.text(MX, 476, 470, 96, '進入隨機期的人都已耐受 ≥10 mg；最初因不適而退出的人，不在維持期安全性表的分母裡。',
           size=13.5, color='slate')
    rx, rw = 566, 658
    cap(s, rx, TOP - 2, rw, '維持期 52 週｜實際接受分派試驗藥者（139｜142｜91 人）；不含救援後的事件')
    meas = [('至少一項不良事件', [(56, '78/139'), (50, '71/142'), (45, '41/91')]),
            ('噁心、嘔吐或腹瀉至少一項', [(14, '19/139'), (7, '10/142'), (3, '3/91')])]
    for m, (ttl, vals) in enumerate(meas):
        y = 158 + m * 124
        s.text(rx, y, rw, 26, ttl, size=15, color='deep', bold=True, valign='m')
        for k, ((nm, col, tc), (v, frac)) in enumerate(zip(ARM3, vals)):
            yy = y + 32 + k * 28
            s.text(rx, yy, 96, 22, nm, size=12.5, color='ink', valign='m')
            s.rect(rx + 104, yy + 2, max(v / 100 * 400, 4), 18, fill=col, r=4)
            s.text(rx + 104 + max(v / 100 * 400, 4) + 8, yy, 140, 22, f'**{v}%**（{frac}）', size=12.5, valign='m')
    kv_table(s, rx, 414, rw, [
        ('嚴重不良事件', '0｜2｜1 人（MTD｜5 mg｜安慰劑）；因腸胃道事件停藥 0｜0｜0 人'),
        ('死亡', '導入期 1 例（研究者評估與治療無關）；維持期 0'),
        ('自評身體功能', 'SF-36v2，第 0→112 週，對安慰劑：MTD +1.9 分（0.5–3.4）；5 mg +1.2 分（−0.2 至 2.6）'),
    ], kw=128, row_h=36, size=13)
    band(s, '維持期的分母是已耐受 ≥10 mg 的人，事件又多發生在加量期；不能據此估計新用藥者的風險，或證明降量可避免嚴重事件。', size=16)
    S.append(s)

    # ───────────────────────── 10 門診如何使用 ─────────────────────────
    s = Slide(kicker=SEC2, title='MAINTAIN 詳解｜這項試驗能改變門診的哪一個決定', mins=2.0, section=SEC2,
              source=f'{LAN}；Table 2 與救援設計。臨床轉譯為講者整理，未經試驗驗證',
              notes="""
最後回到門診：這項試驗真正能改變哪一個決定？分四種情境。
第一種，病人已經達到健康目標，耐受原劑量，希望盡量保持成果。可以用原劑量組當作討論的起點：平均體重接近分派當時，平台者大約四分之三保留至少八成。但仍有 8% 的人接受救援，所以先記下要守住的是體重、腰圍、血壓，還是某一項生活功能。
第二種，病人可以接受部分回升，希望降低用藥強度。每週 5 毫克是這項試驗實際測過的降量方式。可以用三個數字與病人討論：一年平均回升 6 公斤，大約四分之一的人接受救援，但平均比停藥少回升 6.8 公斤。如果食慾恢復、體重持續上升，或者共病的控制變差，就重新評估。
第三種，必須停藥、想隔週施打、逐階減量，或者因為明顯不耐受才調整。這些都沒有對應的隨機組。試驗裡的停藥組仍然有生活型態支持與預設的救援，和門診的實際情況不同。這時應該記錄調整的原因，另外訂出可行的追蹤安排。
第四種，病人有第 2 型糖尿病，tirzepatide 同時是降糖治療。試驗排除了糖尿病，只能協助說明體重面的決策；降糖治療要依目前的血糖與併用藥物另行規劃。
右邊是一個實際的做法：在調整的那一天，先記錄體重、腰圍、血壓、食慾、攝取量與身體功能，並約定什麼變化要提早回診。試驗用的「回升 50%」是研究的救援規則，不是臨床上應該等待的門檻。這一部分屬於臨床轉譯，並沒有經過試驗驗證。""")
    ev_tag(s, 'review', '由試驗到門診')
    sc4 = [('teal', 'white', '耐受原劑量，希望盡量保持成果',
            '以原劑量組為討論起點：平均體重接近分派時，平台者約四分之三保留 ≥80%；仍有 8% 接受救援。先記下要守住的是體重、腰圍、血壓，或哪一項功能。'),
           ('amber', 'ink', '可接受部分回升，希望降低用藥強度',
            '每週 5 mg 是這項試驗測試的降量方式：一年平均回升 6.0 kg、約四分之一接受救援，但比停藥少回升 6.8 kg（95% CI 5.2–8.4）。食慾恢復或共病變差時重新評估。'),
           ('coral', 'white', '必須停藥、想隔週施打、逐階減量，或因不耐受而調整',
            '沒有對應的隨機組。試驗中的停藥組仍有生活型態支持與預設的救援；應記錄調整的原因，另訂可行的追蹤安排。'),
           ('indigo', 'white', '第 2 型糖尿病，tirzepatide 同時是降糖治療',
            '試驗排除糖尿病，只能協助說明體重面的決策；降糖治療須依目前的血糖與併用藥物另行規劃。')]
    for i, (col, tc, q, a) in enumerate(sc4):
        y = 132 + i * 114
        badge(s, MX, y + 2, 36, str(i + 1), fill=col, color=tc)
        s.text(MX + 52, y, 700, 40, q, size=17, color='deep', bold=True, valign='m')
        s.text(MX + 52, y + 40, 700, 62, a, size=13)
        if i < 3:
            s.line(MX, y + 106, MX + 752, y + 106, color='line', w=1)
    dx, dw = 838, 386
    s.rect(dx, TOP, dw, 452, fill='deep', r=16)
    s.text(dx + 28, TOP + 24, dw - 56, 24, '調整劑量的那一天', size=13, color='tealL', bold=True, valign='m')
    s.text(dx + 28, TOP + 50, dw - 56, 42, '先記錄六件事', size=22, color='white', bold=True, valign='m')
    six = ['體重', '腰圍', '血壓', '食慾', '攝取量', '身體功能']
    for i, t in enumerate(six):
        cx_ = dx + 28 + (i % 3) * 112
        cy_ = TOP + 104 + (i // 3) * 52
        s.rect(cx_, cy_, 102, 40, fill='deep2', r=10)
        s.text(cx_, cy_, 102, 40, t, size=15, color='white', bold=True, align='c', valign='m')
    s.line(dx + 28, TOP + 224, dx + dw - 28, TOP + 224, color='deep2', w=2)
    s.text(dx + 28, TOP + 240, dw - 56, 24, '約定提早回診的條件', size=13, color='amberL', bold=True, valign='m')
    s.text(dx + 28, TOP + 270, dw - 56, 90, '例如居家血壓失控、食慾明顯恢復、體重持續上升，或進食與活動能力變差。',
           size=14.5, color='white')
    s.text(dx + 28, TOP + 372, dw - 56, 60, '試驗的「回升 50%」是研究用的救援規則，不是臨床上應等待的門檻。',
           size=12.5, color='mut')
    band(s, '證據最能回答「續用或降為 5 mg」；停藥方式、隔週施打與糖尿病族群，須在試驗之外另作判斷。')
    S.append(s)
    return S


# ═════════════════════ 肌肉專題：降量或停藥後，肌肉會回來嗎 ═════════════════════
def mark(s, cx, cy, kind, d=20):
    """證據矩陣的記號：'y' 實測並報告、'p' 部分或間接、'n' 未量測或未報告"""
    if kind == 'n':
        s.oval(cx - d / 2, cy - d / 2, d, d, fill='line')
        s.oval(cx - d / 2 + 3, cy - d / 2 + 3, d - 6, d - 6, fill='white')
    else:
        s.oval(cx - d / 2, cy - d / 2, d, d, fill='teal' if kind == 'y' else 'amber')


def share_bar(s, x, y, w, h, parts, size=12.5):
    """100% 堆疊橫條：parts = [(比例, 色名, 文字, 文字色)]"""
    cx = x
    for frac, col, lab, tc in parts:
        pw = w * frac
        s.rect(cx, y, pw - 2, h, fill=col, r=5)
        if lab:
            s.text(cx, y, pw - 2, h, lab, size=size, color=tc, bold=True, align='c', valign='m')
        cx += pw


def muscle_slides():
    """依 muscle-after-incretin.zh-TW.md 撰寫；數值回查各原著全文、附錄與會議報告。"""
    S = []

    # ───────────────────────── 1 各試驗量了什麼 ─────────────────────────
    s = Slide(kicker=SEC4, title='肌肉專題｜降量或停藥後，肌肉會回來嗎：各試驗量了什麼', mins=1.8, section=SEC4,
              source='SURMOUNT-MAINTAIN（Lancet、ObesityWeek 2026）｜EMBRAZE｜ADA 2026 1676-P｜COURAGE｜BELIEVE｜S-LiTE｜T-REx；出處見後續各張',
              notes="""
接下來的幾張處理一個門診常被問到的問題：把 tirzepatide 降量或停掉之後，肌肉會不會回來？
回答之前，先看每一項研究實際量了什麼。表的四個欄位是脂肪量、瘦體組織量、客觀肌力，以及身體功能。實心的綠點表示有量測並且報告；黃點表示只有部分或間接的資料；空心圓表示沒有量測，或者沒有報告。
第一列是 SURMOUNT-MAINTAIN 的 DXA 次研究，也是這張表裡唯一隨機比較降量的一項。它報告了總脂肪與內臟脂肪；瘦體組織只以脂肪對瘦體組織的比值呈現；沒有客觀肌力；功能只有母試驗的自評問卷。
中間四列是停藥之後的資料。EMBRAZE 四個欄位都有，但兩組同時停藥，沒有續用 tirzepatide 的對照。ADA 的 Yandle 摘要只有 13 人。COURAGE 與 BELIEVE 用的是 semaglutide，S-LiTE 用的是 liraglutide；三者都有組成，但停藥之後沒有客觀肌力。
最後一列是 T-REx。它同時量了 DXA 與最大肌力，但介入的是用藥期間的阻力訓練，並沒有比較降量或停藥。
所以右邊的三句話是目前可以回答的範圍。降為 5 毫克，可以保留較多減脂的成果，這有隨機證據；至於肌肉量與肌力，沒有可用的數字。停藥之後，DXA 的瘦體組織朝治療前回升，但手部出力與坐站測試沒有相應的變化。用藥期間加上阻力訓練，瘦體組織仍然下降，肌力卻上升。
換句話說，「回來」的可能是瘦體組織、肌肉，或者肌力，這三件事要分開量。""")
    ev_tag(s, 'mix', '隨機試驗、延伸追蹤與會議報告')
    cols = ['脂肪量', '瘦體組織', '客觀肌力', '身體功能']
    lx, cx0, cwid = MX + 76, MX + 430, 86
    for k, c in enumerate(cols):
        s.text(cx0 + k * cwid, TOP - 2, cwid, 26, c, size=13, color='deep', bold=True, align='c', valign='m')
    s.line(MX, TOP + 30, MX + 774, TOP + 30, color='deep', w=2)
    rows = [('降量', 'amber', 'ink', 'SURMOUNT-MAINTAIN DXA', '隨機：續用、降為 5 mg、停藥｜52 週',
             [('y', ''), ('p', '僅 FM:LM'), ('n', ''), ('p', '自評問卷')]),
            ('停藥', 'coral', 'white', 'EMBRAZE', '兩組同時停用 tirzepatide｜8 週，無續藥對照',
             [('y', ''), ('y', ''), ('y', '手持測力計'), ('y', '坐站測試')]),
            ('停藥', 'coral', 'white', 'Yandle（ADA 1676-P）', '停用 tirzepatide 4 個月｜13 人，無對照',
             [('y', ''), ('y', ''), ('n', ''), ('n', '')]),
            ('停藥', 'coral', 'white', 'COURAGE、BELIEVE', '停用 semaglutide 24–26 週｜未再隨機',
             [('y', ''), ('y', ''), ('n', ''), ('n', '')]),
            ('停藥', 'coral', 'white', 'S-LiTE', '停止介入後 1 年｜四組共 109 人回診',
             [('y', ''), ('y', 'FFM'), ('n', ''), ('p', '自評問卷')]),
            ('訓練', 'teal', 'white', 'T-REx', '隨機：用藥期間加阻力訓練｜40 週',
             [('y', ''), ('y', ''), ('y', '三項 1RM'), ('n', '')])]
    rh = 66
    for i, (grp, gf, gc, name, sub, marks) in enumerate(rows):
        y = TOP + 40 + i * rh
        chip(s, MX, y + 10, grp, fill=gf, color=gc, size=12, padx=11)
        s.text(lx, y, 350, 28, name, size=15, color='deep', bold=True, valign='m')
        s.text(lx, y + 28, 350, 24, sub, size=11.5, color='slate', valign='m')
        for k, (kind, lab) in enumerate(marks):
            cx = cx0 + k * cwid + cwid / 2
            mark(s, cx, y + (18 if lab else 27), kind)
            if lab:
                s.text(cx - cwid / 2, y + 31, cwid, 22, lab, size=11, color='slate', align='c', valign='m')
        if i < len(rows) - 1:
            s.line(MX, y + rh - 6, MX + 774, y + rh - 6, color='line', w=1)
    ly = TOP + 40 + 6 * rh - 2
    lxx = MX
    for kind, lab in [('y', '實測並報告'), ('p', '部分或間接'), ('n', '未量測或未報告')]:
        mark(s, lxx + 8, ly + 11, kind, d=14)
        w_ = round(text_px(lab, 11.5) * 1.06 + 10)
        s.text(lxx + 22, ly - 1, w_, 24, lab, size=11.5, color='slate', valign='m')
        lxx += 22 + w_ + 18
    dx, dw = 866, 358
    s.rect(dx, TOP, dw, 452, fill='deep', r=16)
    s.text(dx + 26, TOP + 22, dw - 52, 24, '目前可以回答的範圍', size=13, color='tealL', bold=True, valign='m')
    ans = [('降為 5 mg', '保留較多減脂成果（隨機證據）。肌肉量與肌力，沒有可用的數字。'),
           ('停藥', 'DXA 的 lean mass 朝治療前回升；出力與坐站沒有相應的變化。'),
           ('用藥期間加阻力訓練', 'lean mass 仍下降，三項最大肌力卻上升。')]
    ay = TOP + 58
    for i, (h_, b_) in enumerate(ans):
        s.text(dx + 26, ay, dw - 52, 30, h_, size=18, color='white', bold=True, valign='m')
        s.text(dx + 26, ay + 34, dw - 52, 66, b_, size=14, color='mut')
        ay += 108
        if i < 2:
            s.line(dx + 26, ay - 8, dx + dw - 26, ay - 8, color='deep2', w=2)
    s.text(dx + 26, TOP + 384, dw - 52, 50, '「回來」的可能是瘦體組織、肌肉或肌力：三者須分別量測。',
           size=14, color='amberL', bold=True, valign='m')
    band(s, '降量保住的是減脂成果；「少用藥能否增加肌肉或肌力」，目前沒有直接的隨機比較。')
    S.append(s)

    # ───────────────────────── 2 MAINTAIN DXA 次研究 ─────────────────────────
    s = Slide(kicker=SEC4, title='肌肉專題｜降為 5 mg：保留較多減脂成果，瘦體組織量未報告', mins=2.0, section=SEC4,
              source='Heymsfield SB, et al. ObesityWeek 2026（slides 5–10），依原圖標示的數值重繪｜Horn DB, Lancet 2026；Appendix 1（protocol §10.11、SAP §6.7）',
              notes="""
先看隨機比較降量的資料，也就是 SURMOUNT-MAINTAIN 預先指定的 DXA 次研究，在 ObesityWeek 發表。
圖上每一列都和用藥前的第 0 週比較。灰色的橫條是第 60 週全體可評估者的減幅，三個圓點是第 112 週各組的模型估計，越往右表示減得越多。
第一列是體重：第 60 週減少 23.9%；一年之後，續用組 24.1%，5 毫克組 19.6%，安慰劑組 11.6%。第二列是總脂肪量：第 60 週減少 37.7%，之後是 37.3%、30.0% 與 17.3%；5 毫克對安慰劑的差是負 12.6 個百分點，95% 信賴區間負 21.1 到負 4.2。第三列是內臟脂肪：減少 45.0%、33.5% 與 13.8%，5 毫克對安慰劑相差負 19.8 個百分點。所以降到 5 毫克，一年之後仍然比停藥保留更多的脂肪減幅。
第四列是脂肪量對瘦體組織量的比值。5 毫克組的估計方向有利，但對安慰劑的信賴區間跨過 0；續用組對安慰劑是負 0.14。要注意，比值下降只代表脂肪相對變少；即使瘦體組織也下降，只要脂肪降得更多，比值一樣會下降，所以不能由它推論肌肉增加。
最下面一列是空的。最終計畫書把第 0 到 112 週全身瘦體組織量的變化列為次要目標，但這份會議報告沒有列出三組各自的數值，也沒有四肢肌肉量與肌力。
另外有兩個限制。第一，分析要求三次符合時窗的掃描，可評估的只有 104 人，內臟脂肪 81 人。第二，計畫書安排達到救援門檻的人在救援之前掃描，報告沒有說明可評估者之中有多少屬於這種情形，所以不能假定每一筆「第 112 週」都是維持原分派 52 週之後的結果。統計分析計畫所寫的分析族群也和會議報告不同，而且這組檢定沒有校正多重比較。""")
    ev_tag(s, 'conf', '預先指定的 DXA 次研究')
    lw_, tx0, tw_ = 196, MX + 206, 404
    ex = tx0 + tw_ + 36
    cap(s, MX, TOP - 2, 640, '相對第 0 週的變化：第 60 週（全體）與第 112 週（各組）')
    legend_row(s, MX, TOP + 24, [('line', '第 60 週，全體'), ('teal', '續用 MTD'), ('amber', '降為 5 mg'), ('coral', '改為安慰劑')], size=12)
    cap(s, ex, TOP + 24, 200, '5 mg 對安慰劑的差', size=12)

    def row(y, name, sub, w60, vals, vmax, fmt, etd, ci):
        def TX(v):
            return tx0 + abs(v) / vmax * tw_
        s.text(MX, y - 6, lw_, 30, name, size=15.5, color='deep', bold=True, valign='m')
        s.text(MX, y + 22, lw_, 24, sub, size=11.5, color='slate', valign='m')
        s.rect(tx0, y + 6, TX(w60) - tx0, 14, fill='line', r=7)
        s.text(TX(w60) - 104, y + 24, 124, 22, f'第 60 週 {fmt(w60)}', size=11, color='slate', align='r', valign='m')
        for k, v in enumerate(vals):
            s.oval(TX(v) - 9, y + 4, 18, 18, fill=ARM3[k][1])
            if k == 0:      # 續用組在最右側：數值標在圓點右邊，避免與 5 mg 的標籤重疊
                s.text(TX(v) + 14, y + 1, 60, 24, fmt(v), size=12, color=ARM_NUM[k], bold=True, valign='m')
            else:
                s.text(TX(v) - 32, y - 20, 64, 24, fmt(v), size=12, color=ARM_NUM[k], bold=True, align='c', valign='m')
        s.text(ex, y - 8, 200, 30, etd, size=15, color='deep', bold=True, valign='m')
        s.text(ex, y + 20, 200, 24, ci, size=11.5, color='slate', valign='m')

    def pc(v):
        return f'−{abs(v):.1f}'

    def rt(v):
        return f'−{abs(v):.2f}'

    y0, rh = 206, 70
    row(y0, '體重', '%；104 人', -23.9, (-24.1, -19.6, -11.6), 50, pc, '−7.9 百分點', '−13.1 至 −2.8')
    row(y0 + rh, '總脂肪量', '%；47｜39｜18 人', -37.7, (-37.3, -30.0, -17.3), 50, pc, '−12.6 百分點', '−21.1 至 −4.2')
    row(y0 + 2 * rh, '內臟脂肪量', '%；35｜34｜12 人', -42.3, (-45.0, -33.5, -13.8), 50, pc, '−19.8 百分點', '−35.7 至 −3.8')
    row(y0 + 3 * rh, '脂肪／瘦體組織', 'FM:LM；比值的絕對變化', -0.26, (-0.25, -0.19, -0.11), 0.30, rt, '−0.08', '−0.17 至 +0.01')
    ly = y0 + 4 * rh
    s.text(MX, ly - 6, lw_, 30, '全身瘦體組織量', size=15.5, color='coral', bold=True, valign='m')
    s.text(MX, ly + 22, lw_, 24, 'protocol 的次要目標', size=11.5, color='slate', valign='m')
    s.line(tx0, ly + 13, tx0 + tw_, ly + 13, color='coral', w=2, dash=True)
    s.text(ex, ly - 8, 200, 30, '未報告', size=15, color='coral', bold=True, valign='m')
    s.text(ex, ly + 20, 200, 24, '四肢肌肉量、肌力亦無', size=11.5, color='slate', valign='m')
    for i in range(4):
        s.line(MX, y0 + i * rh + 50, ex + 200, y0 + i * rh + 50, color='line', w=1)
    s.line(tx0, y0 - 22, tx0, ly + 40, color='slate', w=1.2)
    s.text(tx0 + 8, ly + 42, 420, 22, '0 → 減幅越大（前三列的刻度 0–50%；FM:LM 0–0.30）', size=11, color='slate', valign='m')
    note_list(s, 934, TOP, 290, [
        ('脂肪：介於續用與停藥之間',
         '5 mg 對安慰劑：總脂肪 −12.6、內臟脂肪 −19.8 百分點；兩者的 95% CI 均未跨過 0。'),
        ('FM:LM 下降，不代表肌肉增加',
         '脂肪降得比瘦體組織多，比值就會下降。5 mg 的區間跨過 0；MTD 對安慰劑為 −0.14（−0.23 至 −0.06）。'),
        ('誰有第三次掃描',
         '須有三次符合時窗的 DXA；達救援門檻者安排在救援前掃描。不能假定每筆「第 112 週」都是維持原分派 52 週後的結果。'),
    ], head_size=15, body_size=12.5, gap=10)
    band(s, '有隨機證據的是「脂肪保留較多」；降量能否增加肌肉量或肌力，這項試驗沒有可用的數字。', size=16.5)
    S.append(s)

    # ───────────────────────── 3 EMBRAZE ─────────────────────────
    s = Slide(kicker=SEC4, title='肌肉專題｜EMBRAZE：停藥 8 週 lean mass 回升，肌力無相應變化', mins=1.9, section=SEC4,
              source='Pratley RE, et al. Nat Med 2026;32:2673–8（EMBRAZE）；Table 2、Figure 2、Extended Data Table 2（完成者；描述性分析）',
              notes="""
停藥之後的瘦體組織，最直接的資料來自 EMBRAZE。
這是雙盲的第 2 期試驗。102 人隨機分派為 tirzepatide 加上 apitegromab，或者 tirzepatide 加上安慰劑；apitegromab 是研究中的抗肌肉生長抑制素抗體。第 24 週兩組同時結束試驗用藥，第 32 週再做一次探索性的追蹤，所以第 24 到 32 週就是停藥後的八週。
左邊是原著的 Figure 2b。兩組的瘦體組織都由第 24 週的低點回到接近治療前，脂肪量仍然明顯低於基線，體重則部分回升。
右上是兩組之間瘦體組織的差距：治療結束時 apitegromab 組多保留 1.9 公斤，停藥八週之後縮小到 0.9 公斤，80% 信賴區間 0.3 到 1.5，名目 P 值 0.048。要注意，這是兩個先前治療組之間的差，試驗並沒有一組繼續使用 tirzepatide。
右下是客觀的功能測試，都是相對治療前的平均變化。以最接近一般用藥的 tirzepatide 加安慰劑組來看，慣用手的最大出力在第 24 週是負 0.3 公斤，第 32 週是正 0.1 公斤；坐站測試的完成次數兩次都是增加 2.2 次。也就是說，DXA 的瘦體組織回升了，出力與起身的表現並沒有跟著改變。要注意兩點：這兩項功能在第 24 週本來就沒有低於治療前；原著只報告兩組之間沒有明顯差異，並沒有檢定第 24 到 32 週的組內變化。
限制是：這些是完成者的描述性資料，兩個時點的有效人數略有不同，不能把兩個平均值相減當作每個人的成對變化；追蹤只有八週；也不能據此推論停藥與續藥對長期功能是等效的。""")
    ev_tag(s, 'rct', '第 2 期；停藥後為探索性追蹤')
    figure(s, MX, TOP, 540, 414, 'embraze-fig2b.png',
           '原圖：Pratley RE, et al. Nat Med 2026, Fig. 2b（節錄 b 分圖）｜CC BY 4.0',
           alt='EMBRAZE Figure 2b：兩組在第 0、24、32 週的 lean body mass、body fat mass 與體重變化；第 24 週停藥後 lean mass 朝基線回升')
    s.text(MX, 546, 540, 46, '102 人隨機（51｜51），療效分析 43｜44 人。第 24 週兩組同時停藥，第 32 週為探索性追蹤；沒有續用 tirzepatide 的對照組。',
           size=12, color='slate', valign='m')
    rx, rw = 632, 592
    cap(s, rx, TOP - 2, rw, 'apitegromab 組多保留的 lean mass（組間差；80% CI）')
    s.text(rx, 154, 190, 60, '1.9 kg', size=38, color='deep', bold=True, valign='m', lh=44)
    s.text(rx, 220, 240, 48, [P('第 24 週｜治療結束', after=1), P('1.2–2.7；名目 P = 0.0014', color='slate')], size=12.5)
    s.chev(rx + 232, 166, 22, 36, fill='slate')
    s.text(rx + 290, 154, 190, 60, '0.9 kg', size=38, color='coral', bold=True, valign='m', lh=44)
    s.text(rx + 290, 220, 280, 48, [P('第 32 週｜停藥後 8 週', after=1), P('0.3–1.5；名目 P = 0.048', color='slate')], size=12.5)
    s.line(rx, 278, rx + rw, 278, color='line', w=1)
    cap(s, rx, 286, rw, '客觀功能：相對治療前的平均變化（n 為有效人數）')
    c1, c2 = rx + 296, rx + 446
    s.text(c1, 310, 140, 24, '第 24 週', size=12.5, color='slate', bold=True, align='c', valign='m')
    s.text(c2, 310, 140, 24, '第 32 週', size=12.5, color='slate', bold=True, align='c', valign='m')
    fn = [('慣用手最大出力（手持測力計，kg）',
           [('tirzepatide＋安慰劑', '−0.3', '44', '+0.1', '43'), ('tirzepatide＋apitegromab', '+0.9', '43', '+1.0', '41')]),
          ('坐站測試（完成次數）',
           [('tirzepatide＋安慰劑', '+2.2', '44', '+2.2', '43'), ('tirzepatide＋apitegromab', '+2.4', '43', '+3.3', '42')])]
    yy = 338
    for g, (ttl, rs) in enumerate(fn):
        s.text(rx, yy, rw, 28, ttl, size=14.5, color='deep', bold=True, valign='m')
        yy += 30
        for arm, a, na, b, nb in rs:
            hot = arm.endswith('安慰劑')
            s.text(rx + 12, yy, 280, 32, arm, size=13, color='ink', valign='m')
            for cx_, v, n in ((c1, a, na), (c2, b, nb)):
                s.text(cx_, yy - 2, 78, 36, v, size=19 if hot else 16, color='deep' if hot else 'slate', bold=True,
                       align='r', valign='m')
                s.text(cx_ + 84, yy, 58, 32, f'n={n}', size=11.5, color='slate', valign='m')
            yy += 32
        if g == 0:
            s.line(rx, yy + 4, rx + rw, yy + 4, color='line', w=1)
            yy += 12
    s.text(rx, 546, rw, 46, 'tirzepatide＋安慰劑組第 32 週的出力變化，個人差異大（SD 6.9 kg）；兩個時點的有效人數不同，不可相減當作成對變化。',
           size=12, color='slate', valign='m')
    band(s, 'tirzepatide＋安慰劑組：lean mass 朝治療前回升，手部出力與坐站次數沒有相應的變化。', size=16.5)
    S.append(s)

    # ───────────────────────── 4 去程與回程 ─────────────────────────
    s = Slide(kicker=SEC4, title='肌肉專題｜用藥期間減去多少瘦體組織，停藥後回來多少', mins=1.7, section=SEC4,
              source='Look M, Diabetes Obes Metab 2025（SURMOUNT-1 DXA）｜Yandle, ADA 2026 1676-P｜Wong M, Obesity 2026;34(Suppl 1):112–20（病例系列）',
              notes="""
這一張把「去程」與「回程」的資料放在一起，三份研究的設計完全不同。
左邊是用藥期間，SURMOUNT-1 的 DXA 次研究。有前後兩次掃描的是 160 人，tirzepatide 三種劑量合計 124 人，安慰劑 36 人。第 72 週時，tirzepatide 組的脂肪量減少 33.9%，瘦體組織量減少 10.9%；減去的重量大約 74% 是脂肪、26% 是瘦體組織，全身瘦體組織量平均少 5.6 公斤。
中間是 ADA 的 Yandle 摘要。原來有 63 位肥胖成人分派到 tirzepatide 或飲食減重，治療 22 週；停藥四個月時有追蹤資料的，是原 tirzepatide 組的 13 人。摘要報告治療期間平均減少 12.5 公斤，瘦體組織占減重量的 40%；停藥之後，先前的減重量與胰島素敏感性的改善各逆轉大約 42%。作者分別報告回升的重量有 67% 是瘦體組織、38% 是脂肪，兩個數字加起來是 105%。摘要沒有提供可以重算的明細，也沒有信賴區間與續藥對照。所以適合引用的是「這個子群出現瘦體組織回升」，不能向病人承諾每復胖 1 公斤就補回 0.67 公斤的肌肉。
右邊是 Wong 的回溯病例系列，處理的是延長注射間隔。30 人在體重平台之後降低施打頻率，其中 21 人用 tirzepatide、9 人用 semaglutide，平均追蹤 36.3 週。以生物電阻抗估計的骨骼肌量有上升的趨勢，但沒有達到統計顯著，P 值 0.21。另外有 4 人因為復胖，在第一次回診之前就回到每週施打，沒有列入分析；研究也沒有量肌力。
三份資料合起來的提醒是：去程的 26% 不能直接套用到回程，因為降量或復胖期間的生理狀態、活動量與量測條件都不一樣。""")
    ev_tag(s, 'mix', '次研究、會議摘要與病例系列')
    cw3, gap3 = 362, 41
    xs = [MX + i * (cw3 + gap3) for i in range(3)]
    for x in xs[1:]:
        s.line(x - gap3 / 2, TOP + 4, x - gap3 / 2, 578, color='line', w=1)
    # 左：SURMOUNT-1 DXA
    x = xs[0]
    chip(s, x, TOP, '用藥期間｜72 週', fill='tealT')
    s.text(x, TOP + 34, cw3, 32, 'SURMOUNT-1 DXA 次研究', size=17, color='deep', bold=True, valign='m')
    s.text(x, TOP + 67, cw3, 24, '160 人：tirzepatide 124、安慰劑 36', size=12.5, color='slate', valign='m')
    s.text(x, TOP + 98, 150, 68, '26%', size=44, color='teal', bold=True, valign='m', lh=50)
    s.text(x + 136, TOP + 106, cw3 - 136, 50, '減去的重量中，瘦體組織所占的比例（tirzepatide）', size=13, valign='m')
    share_bar(s, x, TOP + 172, cw3, 30, [(0.74, 'amber', '脂肪 74%', 'ink'), (0.26, 'teal', '瘦體 26%', 'white')])
    yb = kv_table(s, x, TOP + 220, cw3, [
        ('脂肪量', '−33.9%（安慰劑 −8.2%）'),
        ('瘦體組織量', '−10.9%（安慰劑 −2.6%）'),
        ('同上（kg）', '−5.6 kg（安慰劑 −1.2 kg）'),
        ('體重', '−21.3%（安慰劑 −5.3%）'),
    ], kw=104, row_h=36, size=13)
    s.text(x, yb + 10, cw3, 50, '用藥期間的組平均；安慰劑組減去的重量為 75% 脂肪、25% 瘦體組織。', size=12.5, color='slate')
    # 中：Yandle
    x = xs[1]
    chip(s, x, TOP, '停藥後｜4 個月', fill='coralT')
    s.text(x, TOP + 34, cw3, 32, 'Yandle 等，ADA 2026 1676-P', size=17, color='deep', bold=True, valign='m')
    s.text(x, TOP + 67, cw3, 24, '停藥後有追蹤資料者 13 人；會議摘要', size=12.5, color='slate', valign='m')
    s.text(x, TOP + 98, 150, 68, '42%', size=44, color='coral', bold=True, valign='m', lh=50)
    s.text(x + 136, TOP + 106, cw3 - 136, 50, '先前的減重量與胰島素敏感性的改善，各逆轉約 42%', size=13, valign='m')
    unit = (cw3 - 4) / 1.05
    s.rect(x, TOP + 172, unit * 0.67 - 2, 30, fill='teal', r=5)
    s.text(x, TOP + 172, unit * 0.67 - 2, 30, '瘦體 67%', size=12.5, color='white', bold=True, align='c', valign='m')
    s.rect(x + unit * 0.67, TOP + 172, unit * 0.38, 30, fill='amber', r=5)
    s.text(x + unit * 0.67, TOP + 172, unit * 0.38, 30, '脂肪 38%', size=12.5, color='ink', bold=True, align='c', valign='m')
    s.line(x + unit, TOP + 172, x + unit, TOP + 210, color='ink', w=1.5, dash=True)
    s.text(x + unit - 70, TOP + 210, 80, 18, '100%', size=11, color='slate', align='r')
    s.text(x, TOP + 232, cw3, 60, '作者分別報告的「回升重量的組成」，合計 105%；摘要沒有可重算的明細或信賴區間。',
           size=12.5)
    kv_table(s, x, TOP + 298, cw3, [
        ('治療 22 週', '平均 −12.5 kg；瘦體組織占減重量的 40%'),
        ('對照', '沒有同期隨機續藥的對照組'),
    ], kw=104, row_h=36, size=13)
    # 右：Wong
    x = xs[2]
    chip(s, x, TOP, '降低施打頻率｜平均 36.3 週', fill='amberT')
    s.text(x, TOP + 34, cw3, 32, 'Wong 等，回溯病例系列', size=17, color='deep', bold=True, valign='m')
    s.text(x, TOP + 67, cw3, 24, '30 人：tirzepatide 21、semaglutide 9', size=12.5, color='slate', valign='m')
    s.text(x, TOP + 98, 190, 68, 'P = 0.21', size=32, color='amberD', bold=True, valign='m', lh=40)
    s.text(x + 186, TOP + 100, cw3 - 186, 64, '骨骼肌量（BIA）上升的趨勢，未達統計顯著', size=12.5, valign='m')
    yb = kv_table(s, x, TOP + 172, cw3, [
        ('量測', 'InBody 570 生物電阻抗；未測肌力'),
        ('各時點人數', '治療前 23、平台 24、維持期 20 人'),
        ('未列入', '4 人因復胖，在首次回診前回到每週施打'),
        ('設計', '單次劑量不變、拉長間隔；兩種藥未分別估計'),
    ], kw=96, row_h=36, size=12.5)
    s.text(x, yb + 10, cw3, 50, '有選擇的樣本，不能取代每週 5 mg 的隨機比較。', size=12.5, color='slate')
    band(s, '去程的 26% 不能直接套用到回程：降量或復胖期間的生理、活動量與量測條件都不同。')
    S.append(s)

    # ───────────────────────── 5 三種分母 ─────────────────────────
    s = Slide(kicker=SEC4, title='肌肉專題｜其他撤藥研究的「復胖組成」：三個研究、三種分母', mins=1.7, section=SEC4,
              source='Mosenzon O, Lancet 2026（COURAGE）｜BELIEVE：Nat Med 2026 與 EASD 2026 OP 112｜Jensen SBK, eClinicalMedicine 2024（S-LiTE）。數值重繪',
              notes="""
其他撤藥研究常被拿來回答「復胖的重量有幾成是肌肉」，但三個研究用的是三種不同的分母。
第一列是 COURAGE 的 Part A。受試者在第 26 週停用 semaglutide，追蹤到第 52 週。接著使用安慰劑的人，脂肪增加 2.4 公斤、瘦體組織增加 2.2 公斤；接著使用 trevogrumab 的人，是 1.9 與 3.6 公斤。圖上的 48% 與 65%，是瘦體組織除以「脂肪加瘦體組織」的增加量。治療序列在第 0 週就已經分派，第 26 週並沒有重新隨機，功能結果也沒有系統性的評估。
第二列是 BELIEVE 的延伸追蹤。兩個 semaglutide 單藥組在第 72 週停藥，第 96 週做 DXA；作者報告回升的重量大約 75% 是脂肪。這裡的分母是回升的體重，而且握力只報告到用藥的第 72 週。
第三列是 S-LiTE。它報告的不是比例，而是由飲食減重之後的第 0 週算到第 104 週的公斤數，中間包含一年的治療與一年的停治。原 liraglutide 單藥組的去脂體重增加 3.6 公斤、脂肪增加 4.3 公斤；原合併運動組是 2.4 與 0.1 公斤。
S-LiTE 還有一個值得注意的組合：單藥組的去脂體重點估計比較高，自評的身體功能卻比第 0 週下降 6.1 分；合併運動組是上升 3.9 分，信賴區間跨過 0。組織量比較多，並不表示功能比較好。
所以這三個數字不能相加，也不能取平均。它們的分母、先前的減重歷程與後續的治療都不一樣，而且沒有一個是 tirzepatide 降量之後的資料。""")
    ev_tag(s, 'mix', '第 2 期試驗、延伸追蹤與會議報告')
    bx, bw_ = MX + 290, 440
    rxx = MX + 290 + 440 + 36
    rww = MX + CW - rxx
    legend_row(s, bx, TOP - 2, [('teal', '瘦體組織（S-LiTE 為 FFM）'), ('amber', '脂肪'), ('line', '未報告')], size=12)
    cap(s, rxx, TOP - 2, rww, '外推的條件')
    rows3 = [('COURAGE Part A', 'semaglutide 26 週後停藥；追蹤至第 52 週',
              '分母：脂肪＋瘦體組織的增加量',
              '脂肪 +2.4、瘦體組織 +2.2 kg；trevogrumab 組 +1.9、+3.6 kg。第 26 週未重新分派；功能未系統性評估。'),
             ('BELIEVE 延伸', 'semaglutide 單藥第 72 週停藥；第 96 週 DXA',
              '分母：回升的體重',
              '每週 1.0 或 2.4 mg；停藥時未再隨機。握力只報告到用藥第 72 週。會議報告。'),
             ('S-LiTE', 'liraglutide ± 運動 52 週；停治後追蹤至第 104 週',
              '不是比例：第 0→104 週的公斤數（含一年治療）',
              '自評身體功能（SF-36）：單藥組 −6.1 分（−10.9 至 −1.3），合併運動組 +3.9 分（−1.2 至 9.0）。停治後未測最大肌力。')]
    rh3 = 148
    for i, (name, sub, denom, cond) in enumerate(rows3):
        y = TOP + 34 + i * rh3
        s.text(MX, y - 2, 270, 32, name, size=18, color='deep', bold=True, valign='m')
        s.text(MX, y + 34, 270, 46, sub, size=12.5, color='slate')
        s.text(bx, y, bw_, 24, denom, size=12.5, color='deep', bold=True, valign='m')
        s.text(rxx, y, rww, 126, cond, size=13)
        if i < 2:
            s.line(MX, y + rh3 - 12, MX + CW, y + rh3 - 12, color='line', w=1)
    # COURAGE：兩條 100% 橫條
    y = TOP + 34 + 26
    for j, (lab, lean) in enumerate([('接安慰劑（42 人）', 0.48), ('接 trevogrumab（50 人）', 0.65)]):
        yy = y + j * 52
        s.text(bx, yy, bw_, 22, lab, size=11.5, color='slate', valign='m')
        share_bar(s, bx, yy + 23, bw_, 24, [(lean, 'teal', f'瘦體組織 {round(lean * 100)}%', 'white'),
                                           (1 - lean, 'amber', f'脂肪 {round((1 - lean) * 100)}%', 'ink')])
    # BELIEVE：一條
    y = TOP + 34 + rh3 + 26
    s.text(bx, y, bw_, 22, 'semaglutide 單藥組（每週 1.0 或 2.4 mg）', size=11.5, color='slate', valign='m')
    share_bar(s, bx, y + 23, bw_, 24, [(0.25, 'line', '', 'ink'), (0.75, 'amber', '脂肪約 75%', 'ink')])
    s.text(bx, y + 56, bw_, 46, 'lean mass 部分回升，摘要未列比例。各組 hsCRP 仍比治療前低逾 35%。', size=12, color='slate')
    # S-LiTE：公斤橫條
    y = TOP + 34 + 2 * rh3 + 28
    kg = 44
    for j, (lab, ffm, fat) in enumerate([('原 liraglutide 單藥', 3.6, 4.3), ('原 liraglutide＋運動', 2.4, 0.1)]):
        yy = y + j * 50
        s.text(bx, yy, 190, 44, lab, size=12, color='ink', valign='m')
        for k, (v, col) in enumerate([(ffm, 'teal'), (fat, 'amber')]):
            by_ = yy + k * 22
            s.rect(bx + 194, by_ + 1, max(v * kg, 4), 18, fill=col, r=4)
            s.text(bx + 194 + max(v * kg, 4) + 8, by_ - 2, 80, 24, f'+{v:.1f} kg', size=12,
                   color='teal' if col == 'teal' else 'amberD', bold=True, valign='m')
    band(s, '三個數字的分母、先前的減重歷程與後續治療都不同：不可相加或取平均，也都不是 tirzepatide 降量的資料。', size=16)
    S.append(s)

    # ───────────────────────── 6 T-REx ─────────────────────────
    s = Slide(kicker=SEC4, title='肌肉專題｜T-REx：用藥時加阻力訓練，瘦體組織仍下降、肌力上升', mins=2.0, section=SEC4,
              source='Green DJ, et al. Nat Med 2026（doi:10.1038/s41591-026-04752-5）；Table 1、Figures 3–4、Extended Data Table 4。右圖：kg 依 Table 1、% 依正文重繪',
              notes="""
有沒有同時量了瘦體組織與肌力，而且兩者走向不同的試驗？有，就是 T-REx。
120 位過重或肥胖的成人，平均年齡大約 57 到 58 歲，全部使用 tirzepatide 40 週。其中 61 人維持平常的活動，59 人另外加上每週三次、在中心監督下進行的阻力訓練。兩組都用藥，所以隨機比較估計的是「在用藥之上加訓練」的效果。
左邊是原著的 Figure 3，未經修改。A 圖是體重，兩組的曲線幾乎重疊，分別減少 22.61 與 22.28 公斤；B 圖的脂肪量也相近。C 圖與 D 圖是全身與四肢的瘦體軟組織：兩組都下降，訓練組下降得比較少。全身瘦體軟組織是減少 4.67 對 3.57 公斤，訓練組多保留 1.09 公斤；兩個共同主要終點經過校正，所以正文報告的是 97.5% 信賴區間，0.43 到 1.75。
右邊重繪三項最大肌力，也就是一次反覆最大負重；公斤數取自 Table 1，百分比取自正文。只用藥的一組，臥推、滑輪下拉與膝伸分別減少 4.09、4.42 與 4.42 公斤，正文寫的是下降 8.4%、6.5% 與 9.0%；加上訓練的一組則增加 4.68、8.58 與 5.88 公斤，上升 10.7%、15.7% 與 17.5%。這些百分比無法用 Table 1 的基線平均值直接換算出來，引用時請以原文的寫法為準。
所以訓練組的瘦體組織仍然減少了 3.6 公斤，三項肌力卻全部上升。瘦體組織量與肌力可以朝不同的方向走。
右下還有一個細節：膝伸的負重除以體重之後，兩組都上升。只用藥的一組，絕對出力是下降的，比值上升來自體重下降得更多；訓練組則是絕對出力與比值都上升。所以「走樓梯變輕鬆」與「能推動的重量變少」可以同時成立，要看問的是絕對出力還是相對體重的出力。
限制是：運動介入無法盲性，肌力測試人員也可能知道分組，作者以標準化的流程降低偏差；DXA 量的是瘦體軟組織，不能直接等同骨骼肌量；受試者是沒有糖尿病與心血管疾病、原本少活動的中老年人；試驗也沒有在達標之後把人隨機分派到降量或停藥。""")
    ev_tag(s, 'rct', '隨機；120 人，40 週')
    figure(s, MX, TOP, 520, 330, 'trex-fig3.png',
           '原圖：Green DJ, et al. Nat Med 2026, Fig. 3｜CC BY-NC-ND 4.0，未修改',
           alt='T-REx Figure 3：兩組 40 週內體重、總脂肪量、全身與四肢瘦體軟組織量的變化；體重與脂肪量兩組相近，瘦體軟組織在阻力訓練組下降較少')
    s.table(MX, 464, [156, 90, 90, 184], ['0→40 週，kg', '平常活動', '阻力訓練', '組間差（CI）*'],
            [['體重', '−22.61', '−22.28', 'P = 0.69'],
             ['全身瘦體軟組織', '−4.67', '**−3.57**', '**1.09**（0.43–1.75）'],
             ['四肢瘦體軟組織', '−3.55', '**−2.92**', '**0.63**（0.30–0.96）']],
            head_h=26, row_h=26, size=12, head_size=12, head_fill=['deep', 'slate', 'teal', 'deep'])
    s.text(MX, 570, 520, 22, '*全身為共同主要終點，97.5% CI；四肢為 95% CI。', size=11, color='slate', valign='m')
    rx, rw = 610, 614
    cap(s, rx, TOP - 2, rw, '三項最大肌力（1RM）：第 0→40 週的平均變化')
    legend_row(s, rx, TOP + 22, [('slate', 'tirzepatide＋平常活動（61 人）'), ('teal', 'tirzepatide＋阻力訓練（59 人）')], size=12)
    ppk = 26.0
    zx = rx + 300
    ex3 = [('臥推', -4.09, 4.68, '−8.4%', '+10.7%'), ('滑輪下拉', -4.42, 8.58, '−6.5%', '+15.7%'), ('膝伸', -4.42, 5.88, '−9.0%', '+17.5%')]
    gy = TOP + 64
    for i, (nm, a, b, pa, pb) in enumerate(ex3):
        y = gy + i * 80
        s.text(rx, y, 110, 58, nm, size=15.5, color='deep', bold=True, valign='m')
        s.rect(zx + a * ppk, y, -a * ppk, 26, fill='slate', r=4)
        s.text(zx + a * ppk, y, -a * ppk, 26, f'−{abs(a):.2f} kg', size=12, color='white', bold=True, align='c', valign='m')
        s.text(zx + a * ppk - 72, y, 64, 26, pa, size=12, color='slate', bold=True, align='r', valign='m')
        s.rect(zx, y + 30, b * ppk, 26, fill='teal', r=4)
        s.text(zx, y + 30, b * ppk, 26, f'+{b:.2f} kg', size=12, color='white', bold=True, align='c', valign='m')
        s.text(zx + b * ppk + 8, y + 30, 70, 26, pb, size=12, color='teal', bold=True, valign='m')
    s.line(zx, gy - 8, zx, gy + 3 * 80 - 16, color='ink', w=1.5)
    ny = gy + 3 * 80 - 4
    s.line(rx, ny, rx + rw, ny, color='line', w=1)
    s.text(rx, ny + 10, 296, 106, [
        P('**絕對出力與相對體重的出力**', color='deep', after=3),
        P('膝伸負重 ÷ 體重：兩組都上升（+0.073 對 +0.202）。平常活動組的絕對出力下降，比值上升來自體重降得更多。')], size=12.5)
    s.text(rx + 318, ny + 10, 296, 106, [
        P('**限制**', color='deep', after=3),
        P('肌力測試者未能盲性。DXA 的瘦體軟組織不等於骨骼肌量。受試者無糖尿病、原本少活動；未比較降量或停藥。')], size=12.5)
    band(s, '兩組減重幅度相近；訓練組的 lean mass 仍下降，三項肌力卻上升：瘦體組織量與肌力的走向可以不同。', size=16.5)
    S.append(s)

    # ───────────────────────── 7 三個層次的量測 ─────────────────────────
    s = Slide(kicker=SEC4, title='肌肉專題｜讀到 lean mass 回升：先分清楚三個層次的量測', mins=2.0, section=SEC4,
              source='Cruz-Jentoft AJ, et al. Age Ageing 2019（EWGSOP2）｜Look M, Diabetes Obes Metab 2025｜Green DJ, Nat Med 2026。臨床轉譯未經試驗驗證',
              notes="""
最後把前面的資料整理成門診可以用的判讀方式。讀到瘦體組織回升時，先分清楚量的是哪一個層次。
第一個層次是組織的重量：體重回升主要伴隨哪一種組織增加？適合的工具是同一個人的體重、腰圍，以及有臨床需要時成對的全身 DXA，脂肪與瘦體軟組織各列公斤數。要註記用藥、降量、停藥與掃描的日期，盡量用同一台儀器、相近的量測條件。DXA 的軟組織估計會受水合狀態影響，而且包含器官這類非肌肉的組織；去脂體重通常還包含骨礦物。
第二個層次是骨骼肌本身的量、分布與品質。DXA 的四肢瘦體組織比較接近四肢的肌肉量；MRI 或電腦斷層可以依部位評估肌肉的體積、橫截面積，或者脂肪浸潤。各種方法量到的組織範圍不同，結果仍然要和同時實測的肌力與功能對照。
第三個層次最接近病人的感受：腿有沒有力，能不能起身、外出。工具是握力、五次坐站測試，必要時加測步速。要區分絕對出力與相對體重的出力，並且記錄疼痛、活動量與跌倒史。歐洲的肌少症共識 EWGSOP2，也是把肌力、肌量與身體表現分別納入評估。
下方是一個例子。病人降到 5 毫克之後重了幾公斤，卻覺得站起來更吃力。第一步，以改藥當天為起點，回顧腰圍、進食能力、活動量、阻力訓練與近期的疾病。第二步，用相同的方式重測起身或握力。第三步是判讀：如果腰圍變大而功能下降，增加的體重就不能當作「肌肉修復」的證據；如果功能改善而瘦體組織略降，再區分是訓練帶來的出力改善，還是持續攝取不足。
這些屬於臨床轉譯。目前沒有試驗驗證過，用一次 DXA、握力，或者復胖的百分比，來替個別病人決定劑量。""")
    ev_tag(s, 'review', '量測與臨床轉譯')
    s.line(MX, TOP + 12, MX + CW - 14, TOP + 12, color='slate', w=1.5)
    s.chev(MX + CW - 16, TOP + 3, 12, 18, fill='slate')
    s.rect(MX, TOP, 112, 24, fill='white')
    s.text(MX, TOP, 112, 24, '組織的重量', size=12.5, color='slate', bold=True, valign='m')
    s.rect(MX + CW - 190, TOP, 168, 24, fill='white')
    s.text(MX + CW - 190, TOP, 164, 24, '病人做得到的事', size=12.5, color='slate', bold=True, align='r', valign='m')
    tiers = [('1', 'slate', '回升的是哪一種組織？', '體重、腰圍、成對的全身 DXA',
              '脂肪與 lean soft tissue 各列公斤數；註記用藥、降量、停藥與掃描的日期，盡量同一台儀器、相近的量測條件。',
              'DXA 的軟組織估計受水合狀態影響，且包含器官；FFM 通常也含骨礦物。'),
             ('2', 'indigo', '骨骼肌的量、分布與品質？', '四肢 lean mass；MRI 或 CT',
              '四肢 lean mass 較接近四肢肌量；MRI／CT 可依部位評估肌肉體積、橫截面積或脂肪浸潤。',
              '各方法量到的組織範圍不同，仍須與同時實測的肌力、功能對照。'),
             ('3', 'teal', '有沒有力，能不能起身、外出？', '握力、五次坐站、步速',
              '區分絕對出力與相對體重的出力；記錄疼痛、活動量與跌倒史。以相同姿勢、椅高或握力計重測。',
              'EWGSOP2 把肌力、肌量與身體表現分別納入肌少症的評估。')]
    cw3, gap3 = 362, 41
    for i, (no, col, q, tool, body, cav) in enumerate(tiers):
        x = MX + i * (cw3 + gap3)
        y = TOP + 40
        badge(s, x, y, 30, no, fill=col, size=13)
        s.text(x + 40, y, cw3 - 40, 30, q, size=13.5, color='slate', bold=True, valign='m')
        s.text(x, y + 36, cw3, 36, tool, size=18.5, color='deep', bold=True, valign='m')
        s.text(x, y + 78, cw3, 84, body, size=13)
        s.text(x, y + 164, cw3, 46, cav, size=12, color='slate')
        if i:
            s.line(x - gap3 / 2, y, x - gap3 / 2, y + 206, color='line', w=1)
    sy = 394
    s.rect(MX, sy, CW, 190, fill='mist', r=14)
    s.text(MX + 24, sy + 14, 330, 24, '改變劑量時怎麼用', size=13, color='teal', bold=True, valign='m')
    s.text(MX + 24, sy + 44, 296, 100, '例：降為 5 mg 後重了幾公斤，卻覺得起身更吃力。', size=17, color='deep', bold=True,
           lh=24)
    steps = [('以改藥當天為起點', '回顧腰圍、進食能力、活動量、阻力訓練與近期疾病。'),
             ('用相同方式重測', '起身（坐站）或握力；同樣的椅高、姿勢與握力計。'),
             ('判讀', '腰圍變大且功能下降：增加的體重不是「肌肉修復」的證據。功能改善而 lean mass 略降：區分訓練的效果與攝取不足。')]
    sx = MX + 350
    sw = [230, 230, 318]
    for i, (h_, b_) in enumerate(steps):
        badge(s, sx, sy + 18, 28, str(i + 1), fill='deep', size=12)
        s.text(sx + 38, sy + 16, sw[i] - 46, 32, h_, size=15, color='deep', bold=True, valign='m')
        s.text(sx, sy + 56, sw[i] - 14, 126, b_, size=13)
        sx += sw[i]
    band(s, '把病人最想守住的活動定為追蹤目標；沒有試驗驗證過以單一 DXA、握力或復胖百分比來決定劑量。', size=16.5)
    S.append(s)
    return S


def build_deck():
    D = []
    tw = (CW - 40) / 3      # 三欄的欄寬
    cw2 = (CW - 20) / 2     # 兩欄的欄寬

    # ───────────────────────── 標題 ─────────────────────────
    s = Slide(kind='dark', layout='title', title=TITLE, mins=0.5, section=SEC0, notes=f"""
各位好。今天的主題是減重達標之後的體重維持與代謝健康管理。
GLP-1 與 GIP／GLP-1 受體促效劑讓 15% 到 20% 以上的減重成為常態，臨床問題也隨之由「如何減重」轉向「如何維持」：可否停藥、可否降低劑量、可否改用口服製劑。
接下來我依研究設計整理截至 2026 年 12 月的隨機試驗、延伸追蹤與觀察性研究，包含今年 ADA、EASD、ENDO 與 ObesityWeek 發表的資料，並說明每一項證據能回答與不能回答的問題。""")
    s.autoplay = True
    # 第一拍：文字。大標題由輸出程式另外處理（由遮罩後升起）
    s.cur_beat = 1
    s.text(MX, 122, 600, 24, '肥胖症藥物治療 · 體重維持期', size=14, color='tealL', bold=True)
    s.text(MX, 304, 600, 90, SUBTITLE, size=24, color='white', lh=33).update(dl=140)
    s.text(MX, 404, 600, 56, EN_TITLE, size=14.5, color='mut', lh=21).update(dl=240)
    # 第二拍：主視覺的前半，治療期間的體重軌跡（示意，非試驗數據）
    s.cur_beat = 2
    for gy in (210, 268, 326, 384, 440):
        s.line(690, gy, 1104, gy, color='deep2', w=1.5).update(role='fade')
    s.line(900, 196, 900, 470, color='mut', w=1.5, dash=True).update(da=820)
    s.text(660, 168, 100, 24, '治療前', size=13, color='mut', align='c')
    s.oval(691, 201, 18, 18, fill='white').update(role='pop', da=60)
    drop = [(700, 210), (740, 323), (780, 383), (820, 415), (860, 431), (900, 440)]   # 先快後慢的下降
    t_drop = path(s, drop, 'white', start=160, seg_ms=150)
    s.oval(891, 431, 18, 18, fill='white').update(role='pop', dl=t_drop - 60)
    s.text(850, 478, 100, 24, '達標', size=13, color='mut', align='c').update(dl=t_drop)
    # 第三拍：達標之後的四種策略，依序展開
    s.cur_beat = 3
    paths = [(456, 'tealL', '續用原劑量'), (400, 'amberL', '降低劑量'), (344, 'mut', '轉換口服'), (288, 'coralL', '停藥')]
    after = t_drop - 170 + 60             # 與第二拍的間隔是 170 ms；軌跡描完後再展開
    for j, (yy, c, lab) in enumerate(paths):
        pts = [(900 + 200 * t, 440 + (yy - 440) * f) for t, f in ((0, 0), (.25, .506), (.5, .777), (.75, .922), (1, 1))]
        end = path(s, pts, c, start=j * 130, seg_ms=110)
        for it in s.items[-4:]:
            it['da'] = after
        s.oval(1091, yy - 9, 18, 18, fill=c).update(role='pop', da=after, dl=end - 60)
        s.text(1120, yy - 14, 120, 28, lab, size=15, color=c, bold=True, valign='m').update(da=after, dl=end)
    s.text(700, 508, 404, 20, '示意圖：減重達標後的四種策略，非試驗數據', size=11.5, color='mut',
           align='r').update(da=after, dl=900)
    s.line(MX, 590, MX + CW, 590, color='deep2', w=1.5).update(role='draw')
    s.text(MX, 606, 1100, 24, TAGLINE, size=12.5, color='mut').update(dl=200)
    D.append(s)

    # ───────────────────────── 學習目標與大綱 ─────────────────────────
    s = Slide(kicker=SEC0, title='學習目標與大綱', mins=0.8, section=SEC0, notes="""
先說明三個學習目標。
第一，區分維持期研究的六種設計。同樣在談「停藥後回升多少」，隨機撤藥試驗、停治後的延伸追蹤，以及由治療起點隨機的長期試驗，回答的是不同問題，數值不能混用。
第二，說明續用、降量、轉口服與停藥四種策略目前的隨機試驗證據，包括各試驗的估計目標、組間差與信賴區間，以及哪些常見做法尚未經過驗證。
第三，為有或沒有第 2 型糖尿病的病人擬定維持期的追蹤指標與再強化治療的時機。
演講分為六段：停藥後的臨床歷程與機轉、維持策略的隨機試驗、糖尿病族群、代謝變化的指標與時序、體組成與生活型態介入，最後是臨床應用。""")
    objs = [('判讀研究設計', '區分六種設計（隨機撤藥、調整維持治療、飲食後維持、停治後追蹤、持續治療、長期生活型態照護），判斷每個數值能回答的臨床問題。'),
            ('掌握隨機試驗證據', '說明續用、降量、轉口服與停藥的證據：估計目標、組間差與 95% CI，以及尚未經驗證的給藥方式。'),
            ('擬定維持期計畫', '為有或沒有第 2 型糖尿病的病人，訂出追蹤指標、追蹤時程與再強化治療的時機。')]
    for i, (h_, b_) in enumerate(objs):
        card(s, MX + i * (tw + 20), TOP, tw, 262, head=h_, body=b_, num=i + 1,
             head_size=22, body_size=17, pad=26, gap=14)
    s.text(MX, 416, 400, 24, '演講的六段', size=14, color='slate', bold=True)
    segs = [('一', SEC1, '停藥後的歷程與機轉'), ('二', SEC2, '維持策略的隨機試驗'), ('三', SEC3, '糖尿病與心代謝'),
            ('四', SECM, '代謝變化：指標與時序'), ('五', SEC4, '體組成與生活型態介入'), ('六', SEC5, '臨床應用')]
    sg = 22
    bw = (CW - 5 * sg) / 6
    s.seg_labels = []
    for i, (no, sec, b) in enumerate(segs):
        x = MX + i * (bw + sg)
        s.rect(x, 448, bw, 122, fill='tealT', r=12)
        it = s.text(x + 14, 464, bw - 28, 22, no, size=13, color='slate', bold=True)
        s.seg_labels.append((it, no + '｜{} 分', sec))
        s.text(x + 14, 496, bw - 28, 62, b, size=15, color='deep', bold=True)
        if i < 5:
            s.chev(x + bw + 5, 496, 12, 24, fill='line')
    D.append(s)

    # ───────────────────────── 臨床情境 ─────────────────────────
    s = Slide(kicker=SEC0, title='臨床情境：減重 20% 並達平台期後的三個問題', mins=1.0, section=SEC0,
              source='教學情境，非真實病人', notes="""
先以一個教學情境定位今天的問題。
48 歲女性，無糖尿病，治療前體重 100 公斤、BMI 36。接受 tirzepatide 每週 15 毫克共 15 個月，目前 80 公斤，減重 20%；近三個月體重變化小於 5%，符合試驗所用的平台定義。血壓與空腹血糖均已改善。
她提出三個問題：可否停藥？若不停，可否降低劑量？可否改用口服製劑？主要顧慮是每月藥費與每週注射。
這三個問題正好各自對應一種隨機試驗設計：隨機撤藥試驗、降量維持試驗，以及轉換口服的維持試驗。第二段會依序檢視這些試驗，第六段再回到這位病人，擬定維持計畫。""")
    ev_tag(s, 'case')
    case_panel(s, MX, TOP, 400, 452, '教學情境', '48 歲女性，無糖尿病', [
        '治療前 100 kg，BMI 36 kg/m²',
        'tirzepatide 15 mg 每週一次，共 15 個月',
        '目前 80 kg（−20%）',
        '近 3 個月體重變化 <5%（平台）',
        '血壓、空腹血糖已改善',
        '主要顧慮：藥費、每週注射',
    ], name_size=21)
    s.text(486, TOP, 600, 24, '病人提出的問題，與對應的隨機試驗設計', size=15, color='slate', bold=True)
    qs = [('可否停藥？', '隨機撤藥試驗：STEP 4、SURMOUNT-4'),
          ('可否降低劑量？', '降量維持試驗：SURMOUNT-MAINTAIN'),
          ('可否改用口服製劑？', '轉換口服的維持試驗：ATTAIN-MAINTAIN')]
    for i, (q, sub) in enumerate(qs):
        y = 164 + i * 139
        s.rect(486, y, 738, 123, fill='mist', r=14)
        badge(s, 508, y + 24, 40, str(i + 1))
        s.text(566, y + 20, 640, 44, q, size=23, color='deep', bold=True, valign='m')
        s.text(566, y + 70, 640, 30, sub, size=15.5, color='slate')
    band(s, '三個問題各自對應一種試驗設計；第六段回到本例，擬定維持計畫。')
    D.append(s)

    # ───────────────────────── 真實世界的治療持續性 ─────────────────────────
    s = Slide(kicker=SEC0, title='真實世界：近半數第 2 型糖尿病成人一年內中斷 GLP-1 RA', mins=1.0, section=SEC0,
              source='Fonseca 等, ADA 2026 1706-P｜Ulrich FS, et al. Lancet Reg Health Eur 2026（doi:10.1016/j.lanepe.2026.101738；EASD 2026 摘要 785）',
              notes="""
先看治療持續性的真實世界資料。
今年 ADA 的一篇會議摘要，納入 18,187 位 BMI 至少 25、HbA1c 至少 7% 的第 2 型糖尿病成人；開始 GLP-1 受體促效劑後一年內，47.0% 中斷治療，中斷的定義是連續 60 天以上沒有領藥。英國基層醫療的世代研究則納入 6,616 位新使用每週一次 semaglutide 或 dulaglutide 的病人，29.9% 在 210 天內中斷。兩份資料的藥物範圍、觀察期與中斷定義都不同；英國的中斷還包含依規定在六個月評估療效後停藥、副作用與死亡，所以兩個百分比不能直接比較。
在同一份 ADA 資料中，一年時 HbA1c 小於 7% 的比例，中斷者為 31.2%，持續用藥者為 60.9%。
這些都是觀察性資料：中斷的原因不明，中斷者與持續者的基線特徵也可能不同，因此不能把它當作「達標後停藥」的回升率，也不能推論因果。
它說明的是：治療中斷相當常見，維持期的規劃應該在開始用藥時就納入討論。""")
    ev_tag(s, 'obs', '部分為會議摘要')
    t1 = 340
    t3 = CW - 2 * (t1 + 20)
    tile(s, MX, TOP, t1, 290, '47.0%', '一年內中斷 GLP-1 RA 治療',
         '18,187 位第 2 型糖尿病成人（BMI ≥25、HbA1c ≥7%）；中斷＝連續 ≥60 天未領藥', color='coral', vsize=50)
    tile(s, MX + t1 + 20, TOP, t1, 290, '29.9%', '起始後 210 天內中斷',
         '英國基層醫療 6,616 位第 2 型糖尿病新使用者（每週一次 semaglutide 或 dulaglutide）', color='coral', vsize=50)
    tile(s, MX + 2 * (t1 + 20), TOP, t3, 290, '{coral|31.2%} vs {teal|60.9%}', '一年時 HbA1c <7% 的比例',
         '中斷者 vs 持續用藥者（具前後測量值者；同一份 ADA 摘要）', color='slate', vsize=35)
    card(s, MX, 438, CW, 138, head='判讀限制', fill='amberT', head_size=18, body_size=16, pad=24,
         body='觀察性資料：中斷原因不明，兩組基線特徵可能不同（適應症與健康使用者偏差）；兩份資料的藥物範圍與觀察期不同。不能視為「達標後停藥」的回升率，也不能推論因果。')
    band(s, '治療中斷相當常見：維持期的規劃應在開始用藥時就納入討論。')
    D.append(s)

    # ───────────────────────── 定義：量尺與估計目標 ─────────────────────────
    s = Slide(kicker=SEC0, title='定義先行：體重「維持」的五種量尺與兩種估計目標', mins=1.8, section=SEC0,
              source='示意計算；量尺整理自 SURMOUNT-4（JAMA 2024）、SURMOUNT-MAINTAIN（Lancet 2026）、ATTAIN-MAINTAIN（Nat Med 2026）的終點定義',
              notes="""
進入試驗之前先把量尺定義清楚，因為維持期文獻最常見的誤讀都出在這裡。
假設一位病人由 100 公斤減到 80 公斤，一年後回到 85 公斤。同樣是增加 5 公斤，文獻上至少有四種表達方式，而且都正確。
以維持期起點、也就是隨機分派當天的 80 公斤為分母，是增加 6.25%。以原本減去的 20 公斤為分母，是回升 25%，或者說保留 75%。以治療前的 100 公斤為分母，則仍然減輕 15%。
第五種是比例型終點，例如「保留八成以上減重成果者的比例」。它計算的是人數而不是公斤數，所以「平均保留 68%」與「42% 的人達到八成」可以同時成立。
這裡使用兩個縮寫：B0 是最初介入之前，R0 是導入期結束、隨機分派的時間點。所有百分比都必須連同起點一起讀，前後兩階段的百分比不能直接相加。
另一個要先確認的是估計目標。治療策略估計目標依試驗的規定處理停藥、救援治療與缺失資料，回答的是「採取這個治療策略」的效果，不等於只分析持續用藥者。療效估計目標則是在試驗的假設下，估計持續接受指定治療時的效果，數值通常較大。兩者不能混用，各試驗處理伴發事件的方式也不完全相同。
今天的數值，除非另外說明，都採用各試驗主要分析的估計目標。""")
    s.table(MX, TOP, [290, 270, 140], ['量尺', '算式（100→80→85 kg）', '結果'],
            [['相對維持期起點（R0）的體重變化', '(85 − 80) ÷ 80', '**+6.25%**'],
             ['原減重量的回升比例', '(85 − 80) ÷ (100 − 80)', '**25%**'],
             ['原減重量的保留比例', '(100 − 85) ÷ (100 − 80)', '**75%**'],
             ['相對治療前（B0）的體重變化', '(85 − 100) ÷ 100', '**−15%**'],
             ['達到維持門檻者的比例', '達標人數 ÷ 分析人數', '需群體資料']],
            head_h=40, row_h=56, size=15, head_size=15, align=['l', 'l', 'c'], row_fill={4: 'amberT'})
    s.text(MX, 480, 700, 96, [
        P('**B0**：最初介入之前。**R0**：導入期結束、隨機分派時（維持期起點）。', after=6),
        P('前後兩階段的百分比起點不同，不能直接相加；「平均保留比例」與「達標者比例」也不能互換。', color='slate')],
        size=14.5)
    card_stack(s, 780, TOP, 444, 446, [
        ('治療策略估計目標',
         '依試驗規定處理停藥、救援治療與缺失資料，回答「採取此治療策略」的效果；不等於只分析持續用藥者。',
         'treatment-regimen／policy estimand', 'tealT'),
        ('療效估計目標',
         '在試驗的假設下，估計持續接受指定治療時的效果；數值通常較大，不能與治療策略估計目標混用。',
         'efficacy／trial-product estimand', 'indigoT'),
    ], head_size=19, body_size=15)
    band(s, '判讀任何維持期數值之前，先確認三件事：起點（B0 或 R0）、分母（公斤數或人數）、估計目標。', size=16.5)
    D.append(s)

    # ═════════════════════ 第一段 ═════════════════════
    D.append(divider('一', '停止治療後的體重與代謝歷程',
                     '治療目標、研究設計的分類、隨機撤藥試驗與停治後追蹤，以及回升的機轉與時序', """
第一段先確立維持期的治療目標與研究設計的分類，再看停止治療後的體重與代謝歷程。""", SEC1))

    # ───────────────────────── 治療目標 ─────────────────────────
    s = Slide(kicker=SEC1, title='維持期的治療目標：體重、共病、功能與治療負擔', mins=0.8, section=SEC1,
              source='ADA Obesity Association. BMJ Open Diabetes Res Care 2026（建議 2.16）｜Garvey WT. ENDO 2026 Meet the Professor MTP27',
              notes="""
維持期的目標常被簡化為「體重不要回升」，實際上至少有四個面向。
第一是體重與腰圍，建議與病人約定可接受的範圍，而不是單一數值。第二是共病控制，也就是先前改善的血糖、血壓與血脂是否維持。第三是肌力與身體功能。第四是治療負擔，包括費用、不良反應與給藥方式。
Garvey 教授在今年 ENDO 的講座強調，這些目標應在開始治療時就與病人約定。如此到了體重平台或出現不良反應時，醫病雙方才有共同依據，判斷應該續用還是調整。
後面會看到，這四個面向未必同步變化：體重穩定時血糖仍可能惡化，體重數值理想時功能也可能下降。""")
    ev_tag(s, 'guide', '專家講座')
    goals = [('體重與腰圍', '約定可接受的範圍，而非單一數值；同時記錄腰圍。'),
             ('共病控制', '先前改善的血糖、血壓、血脂與其他體重相關併發症是否維持。'),
             ('肌力與身體功能', '起身、行走與爬樓梯的能力；年長者與肌少症高風險者尤其重要。'),
             ('治療負擔', '費用、不良反應與給藥方式，決定病人能否長期持續。')]
    for i, (h_, b_) in enumerate(goals):
        card(s, MX + (i % 2) * (cw2 + 20), TOP + (i // 2) * 224, cw2, 204, head=h_, body=b_,
             num=i + 1, head_size=23, body_size=18, pad=28, gap=14)
    band(s, '四個面向未必同步變化；治療目標應在開始用藥時就與病人約定。')
    D.append(s)

    # ───────────────────────── 研究地圖：六種設計 ─────────────────────────
    s = Slide(kicker=SEC1, title='維持期證據的六種研究設計（14 個研究計畫、18 篇報告）', mins=1.5, section=SEC1,
              source='整理自本專案 trials-comparison.zh-TW.md；為針對性的證據整理，並非系統性回顧',
              notes="""
這個主題的研究很多，今天引用的就有 14 個研究計畫、18 篇報告。它們常被並列引用，實際上回答的是不同問題。
分類只需要兩個條件：隨機分派之前接受了什麼介入，以及隨機分派發生在哪個時間點。
A 組是隨機撤藥：先以同一種藥物減重，再隨機分派為續用或撤藥，估計的是持續治療相對於撤藥的效果。B 組在較長的注射治療之後，隨機分派為原劑量、降量或轉換口服。這兩組直接對應開場的三個臨床問題，是第二段的重點。
C 組先以飲食或生活型態介入減重，再隨機比較維持方式。D 組是試驗治療結束後的延伸追蹤，停治時沒有重新隨機。E 組由治療起點隨機，觀察兩到四年的長期療效。F 組是長期的生活型態照護，包含糖尿病緩解的資料。
最容易混淆的是 STEP 1 延伸追蹤與 STEP 4：兩者都涉及 semaglutide 停藥，但前者是停治後的觀察，後者是隨機撤藥，內部效度不同，所以分屬 D 組與 A 組。
之後每看到一個數值，請先確認它來自哪一種設計。""")
    ev_tag(s, 'review')
    s.text(MX, TOP - 2, CW, 24, '分類依據：隨機分派**之前**接受的介入，以及隨機分派的**時間點**', size=15, color='slate')
    s.table(MX, 160, [176, 196, 226, 350, 220],
            ['設計', '隨機前的介入', '隨機分派的時間點', '研究', '主要回答的問題'],
            [['A｜隨機撤藥', '同一種藥物的導入期', '導入期結束時，分派為續用或撤藥',
              'STEP 4、SURMOUNT-4', '續用相對於撤藥的效果'],
             ['B｜調整維持治療', '較長期的注射治療', '注射治療後，分派為原劑量、降量或轉口服',
              'SURMOUNT-MAINTAIN、ATTAIN-MAINTAIN', '降量或轉口服相對於撤藥的效果'],
             ['C｜飲食後維持', '飲食或生活型態介入減重', '飲食減重之後',
              'SCALE Maintenance、SURMOUNT-3、S-LiTE、DiOGenes', '非藥物減重後的維持方式'],
             ['D｜停治後追蹤', '完成原試驗的治療期', '停治時未重新隨機',
              'STEP 1 延伸、S-LiTE 停治後追蹤', '停治後效益流失的幅度'],
             ['E｜持續治療', '無（由治療起點起算）', '治療起點',
              'STEP 1、STEP 5、SELECT、SURMOUNT-1', '療效可維持多久'],
             ['F｜長期生活型態照護', '結構化的生活型態方案', '原試驗及其追蹤報告',
              'DiRECT（1、2、5 年）、Look AHEAD', '體重與糖尿病緩解的長期延續']],
            head_h=46, row_h=60, size=14.5, head_size=15, row_fill={0: 'tealT', 1: 'tealT'},
            align=['l', 'l', 'l', 'l', 'l'])
    band(s, '藥物相同不代表設計相同：STEP 1 延伸（D 組）與 STEP 4（A 組）都涉及 semaglutide 停藥，內部效度不同。', size=16)
    D.append(s)

    # ───────────────────────── SURMOUNT-4 設計與族群 ─────────────────────────
    s = Slide(kicker=SEC1, title='SURMOUNT-4：tirzepatide 隨機撤藥試驗的設計與族群', mins=1.2, section=SEC1,
              source='Aronne LJ, et al. JAMA 2024;331:38–48（NCT04660643）；Methods、Figure 1、Table 1',
              notes="""
隨機撤藥設計以 SURMOUNT-4 為例。
這是第 3 期試驗，在阿根廷、巴西、台灣與美國共 70 個中心進行，納入 BMI 至少 30，或至少 27 且合併一項以上體重相關併發症的成人，排除糖尿病。
所有受試者先接受 36 週開放標籤的 tirzepatide，由 2.5 毫克起、每 4 週增加 2.5 毫克，調整到最大耐受劑量 10 或 15 毫克。783 人進入導入期，113 人於導入期退出，670 人以一比一隨機分派為續用原劑量或改為安慰劑，雙盲 52 週；隨機後不再調整劑量。兩組全程都有生活型態諮詢，包含每日減少 500 大卡與每週至少 150 分鐘的身體活動。
主要終點是第 36 到 88 週的體重變化百分比。主要分析採治療策略估計目標，以 ANCOVA 與多重插補處理；療效估計目標以 MMRM 分析，作為支持。
看右側的族群特徵：隨機時平均體重已由 107.3 降到約 85 公斤，BMI 由 38.4 降到約 30.5，HbA1c 由 5.54% 降到約 5.05%；92.7% 的人使用 15 毫克。
這是富集設計：只有能耐受並完成導入期的人才進入隨機，判讀外推性時要記得這一點。""")
    ev_tag(s, 'rct', '第 3 期隨機撤藥')
    fy, fh = 134, 160
    flow_box(s, MX, fy, 318, fh, '導入期 36 週｜開放標籤', ['收案 783 人', 'tirzepatide 2.5 mg 起，每 4 週 +2.5 mg', '至最大耐受劑量 10 或 15 mg'], fill='tealT')
    s.chev(MX + 326, fy + 62, 22, 36, fill='slate')
    flow_box(s, MX + 358, fy, 300, fh, '隨機分派 1:1｜670 人', ['分層：國家、性別、劑量、', '第 36 週減重 <10% 或 ≥10%', '隨機後不再調整劑量'])
    s.chev(MX + 666, fy + 62, 22, 36, fill='slate')
    arm_box(s, MX + 698, fy, 300, 76, '續用 tirzepatide', '335 人', 'teal', 'white')
    arm_box(s, MX + 698, fy + 84, 300, 76, '改為安慰劑', '335 人', 'coral', 'white')
    s.chev(MX + 1006, fy + 62, 22, 36, fill='slate')
    s.rect(MX + 1038, fy, 130, fh, fill='mist', r=12)
    s.text(MX + 1038, fy, 130, fh, [P('雙盲', size=14, color='slate', align='c', after=4),
                                   P('52 週', size=22, bold=True, color='deep', align='c', after=4),
                                   P('至第 88 週', size=13, color='slate', align='c')], valign='m', align='c')
    kv_table(s, MX, 310, 600, [
        ('試驗', '4 國 70 個中心（阿根廷、巴西、台灣、美國）；廠商贊助'),
        ('納入', 'BMI ≥30，或 ≥27 併 ≥1 項體重相關併發症；排除糖尿病'),
        ('流程', '篩選 952 → 收案 783 → 導入期退出 113 → 隨機 670（15 mg 占 92.7%）；完成試驗 89.6%'),
        ('生活型態', '全程諮詢：每日 −500 kcal、每週 ≥150 分鐘身體活動'),
        ('主要終點', '第 36→88 週體重變化（%）'),
        ('估計目標', '治療策略（ANCOVA、多重插補）為主；療效（MMRM）為輔'),
    ], kw=96, row_h=40, size=13.5, head='設計與分析')
    s.table(MX + 620, 310, [150, 170, 228], ['特徵（平均值）', '第 0 週（670 人）', '第 36 週：續用｜安慰劑'],
            [['年齡；女性', '48 歲；70.6%', '—'],
             ['體重', '107.3 kg', '84.6｜85.8 kg'],
             ['BMI', '38.4 kg/m²', '30.3｜30.7 kg/m²'],
             ['腰圍', '115.2 cm', '96.8｜98.2 cm'],
             ['收縮壓', '126 mmHg', '115｜115 mmHg'],
             ['HbA1c', '5.54%', '5.07｜5.04%'],
             ['空腹血糖', '94.8 mg/dL', '85.1｜85.0 mg/dL']],
            head_h=34, row_h=40, size=13.5, head_size=13.5)
    D.append(s)

    # ───────────────────────── SURMOUNT-4 主要結果 ─────────────────────────
    s = Slide(kicker=SEC1, title='SURMOUNT-4：撤藥 52 週回升 14.0%，續用再降 5.5%', mins=1.8, section=SEC1,
              source='Aronne LJ, et al. JAMA 2024;331:38–48；Table 2、Figure 2 與補充資料。左圖依已報告的第 0、36、88 週數值重繪，未描繪中間時間點',
              notes="""
主要結果。左圖只連接論文報告的三個時間點，並不是原圖的逐週曲線。
導入期 36 週平均減重 20.9%。隨機後，續用組在第 36 到 88 週再降 5.5%，安慰劑組回升 14.0%，組間差負 19.4 個百分點，95% 信賴區間負 21.2 到負 17.7。療效估計目標的組間差是負 21.4 個百分點，兩種估計目標的結論一致。
由治療前起算到第 88 週，續用組減重 25.3%，安慰劑組仍減重 9.9%。也就是說，撤藥一年後平均流失了約一半的減重成果，但並未回到基線。
關鍵次要終點中，保留至少 80% 導入期減重成果者，續用組 89.5%，安慰劑組 16.6%，勝算比 44.0。在導入期至少減重 5% 的人當中，體重回到基線 95% 以上的風險，續用組的風險比是 0.02。
右下的圖是第 88 週時相對治療前的減重門檻：減重至少 20% 者，續用組 69.5%，安慰劑組 12.6%。
有三點要留意。第一，這是富集設計，結果適用於能耐受並完成導入期的人。第二，隨機時並未要求體重達到平台，續用組的負 5.5% 包含持續減重，並不全是維持。第三，試驗沒有降量組，也沒有評估強化行為治療。""")
    ev_tag(s, 'rct', '治療策略估計目標')
    s.text(MX, TOP - 2, 560, 22, '相對治療前（第 0 週）的體重變化（%）', size=13.5, color='slate', bold=True)
    cX, cY = xy_chart(s, MX, 150, 560, 430, [
        dict(name='續用 tirzepatide（335 人）', color='teal',
             pts=[(0, 0), (36, -21.1), (88, -25.3, '−25.3%', 'b')]),
        dict(name='改為安慰劑（335 人）', color='coral',
             pts=[(0, 0), (36, -20.8), (88, -9.9, '−9.9%', 't')]),
    ], xr=(0, 92), yr=(-30, 2), xticks=[0, 12, 24, 36, 52, 64, 76, 88], yticks=[0, -5, -10, -15, -20, -25, -30],
        xlab='週', vlines=[(36, '隨機分派')], shade=[(36, 92, 'mist', '雙盲期 52 週')])
    s.text(cX(36) - 178, cY(-21) + 12, 170, 50, [P('第 36 週', align='r', color='slate'), P('−21.1%｜−20.8%', align='r', bold=True, color='deep')],
           size=12.5, align='r')
    s.table(644, TOP, [160, 88, 88, 244], ['第 36→88 週', '續用', '安慰劑', '差或比值（95% CI）'],
            [['體重變化（%）', '**−5.5%**', '**+14.0%**', '−19.4（−21.2, −17.7）'],
             ['同上，療效估計', '−6.7%', '+14.8%', '−21.4（−22.9, −20.0）'],
             ['體重變化（kg）', '−4.7', '+11.1', '−15.8（−17.3, −14.3）'],
             ['保留 ≥80% 減重', '89.5%', '16.6%', 'OR 44.0（24.9–77.5）'],
             ['回到基線 >95%', '5/332', '96/327', 'HR 0.02（0.01–0.06）']],
            head_h=34, row_h=37, size=13, head_size=12.5, col_fill={3: 'tealT'})
    s.text(644, 362, 580, 20, '第 88 週達成減重門檻者（相對第 0 週，%）', size=13, color='slate', bold=True)
    s.chart(644, 384, 580, 196, ['≥5%', '≥10%', '≥15%', '≥20%', '≥25%'],
            [dict(name='續用', values=[97.3, 92.1, 84.1, 69.5, 54.5], color='teal'),
             dict(name='安慰劑', values=[70.3, 46.2, 25.9, 12.6, 5.0], color='coral')],
            fmt='{:.0f}', numfmt='0', vmin=0, vmax=118, legend=True,
            alt='第 88 週達成減重門檻者：≥5% 97.3 比 70.3；≥10% 92.1 比 46.2；≥15% 84.1 比 25.9；≥20% 69.5 比 12.6；≥25% 54.5 比 5.0')
    band(s, '富集設計；隨機時未要求體重平台，續用組的 −5.5% 含持續減重；試驗沒有降量組。')
    D.append(s)

    # ───────────────────────── SURMOUNT-4 心代謝與安全性 ─────────────────────────
    s = Slide(kicker=SEC1, title='SURMOUNT-4：撤藥後心代謝指標隨體重同步回升', mins=1.2, section=SEC1,
              source='Aronne LJ, et al. JAMA 2024;331:38–48；補充資料 eTable 3（療效估計目標，未控制型一錯誤）與 Table 3',
              notes="""
心代謝指標的方向與體重一致。這裡是療效估計目標，而且沒有控制型一錯誤，屬於探索性結果。
第 36 到 88 週之間，安慰劑組收縮壓上升 8.4 毫米汞柱，續用組上升 2.1，組間差負 6.4。HbA1c 在安慰劑組上升 0.25 個百分點，續用組下降 0.08。空腹胰島素在安慰劑組增加 23%，三酸甘油酯增加 16%，非 HDL 膽固醇增加 5.5%。
腰圍採治療策略估計目標：續用組再減 4.3 公分，安慰劑組增加 7.8 公分。
HDL 膽固醇是例外，兩組在這段期間都上升。
安全性方面，雙盲期腸胃道事件在續用組較多：噁心 8.1% 比 2.7%，腹瀉 10.7% 比 4.8%，嘔吐 5.7% 比 1.2%；因不良事件停藥是 1.8% 比 0.9%。這些比例低於導入期，因為不能耐受的人已在導入期退出。
作者提出的限制有三項：隨機後不能調整劑量、沒有評估強化行為治療，以及能耐受 10 或 15 毫克的人可能是經過選擇的族群。""")
    ev_tag(s, 'rct', '次要與探索性終點')
    s.text(MX, TOP - 2, 700, 22, '第 36→88 週的變化（療效估計目標；腰圍為治療策略估計目標）', size=13.5, color='slate', bold=True)
    s.table(MX, 154, [206, 118, 118, 258], ['指標', '續用', '安慰劑', '組間差（95% CI）'],
            [['腰圍（cm）', '−4.3', '+7.8', '−12.1（−13.5 至 −10.6）'],
             ['收縮壓（mmHg）', '+2.1', '+8.4', '−6.4（−8.1 至 −4.6）'],
             ['舒張壓（mmHg）', '−0.4', '+3.2', '−3.6（−4.8 至 −2.4）'],
             ['HbA1c（百分點）', '−0.08', '+0.25', '−0.33（−0.38 至 −0.28）'],
             ['空腹血糖（mg/dL）', '−0.9', '+7.7', '−8.6（−10.1 至 −7.2）'],
             ['空腹胰島素（%）', '−15.4', '+23.3', '−31.4（−37.7 至 −24.4）'],
             ['三酸甘油酯（%）', '−8.2', '+15.6', '−20.6（−24.9 至 −16.0）'],
             ['非 HDL-C（%）', '−4.0', '+5.5', '−9.0（−11.9 至 −6.1）'],
             ['HDL-C（%）', '+18.3', '+14.6', '+3.2（0.6 至 5.8）']],
            head_h=36, row_h=40, size=13.5, head_size=13.5, col_fill={3: 'tealT'}, row_fill={8: 'amberT'})
    card_stack(s, 780, TOP, 444, 452, [
        ('安全性（雙盲期，續用 vs 安慰劑）',
         [P('任何不良事件 60.3% vs 55.8%；嚴重不良事件各 3.0%', after=4),
          P('噁心 8.1% vs 2.7%；腹瀉 10.7% vs 4.8%；嘔吐 5.7% vs 1.2%', after=4),
          P('因不良事件停藥 1.8% vs 0.9%')]),
        ('導入期（783 人）',
         '噁心 35.5%、腹瀉 21.1%、便祕 20.7%、嘔吐 16.3%；因不良事件停藥 7.0%。不能耐受者已於隨機前退出。'),
        ('作者提出的限制',
         '隨機後不可調整劑量；未評估強化行為治療；能耐受 10／15 mg 者可能是經選擇的族群。'),
    ], head_size=15.5, body_size=13, pad=13)
    band(s, '撤藥的代價不限於體重：血壓、血糖、胰島素與血脂同步回升（HDL-C 除外）。')
    D.append(s)

    # ───────────────────────── A 組並排：STEP 4 × SURMOUNT-4 ─────────────────────────
    s = Slide(kicker=SEC1, title='A 組｜STEP 4 與 SURMOUNT-4：方向一致，數值不可互比', mins=1.2, section=SEC1,
              source='Rubino D, et al. JAMA 2021;325:1414–25（STEP 4）｜Aronne LJ, et al. JAMA 2024;331:38–48（SURMOUNT-4）',
              notes="""
把兩個隨機撤藥試驗並排。
STEP 4 使用 semaglutide 2.4 毫克，導入期 20 週、平均減重 10.6%；803 人以二比一隨機，再追蹤 48 週。續用組再降 7.9%，改為安慰劑組回升 6.9%，組間差負 14.8 個百分點，95% 信賴區間負 16.0 到負 13.5。
兩個試驗方向一致：兩組都保留生活型態介入，撤藥組平均仍然回升。
但數值不能互相比較。SURMOUNT-4 的導入期較長、先前減重幅度約為兩倍，隨機時的起點不同；回升百分比的分母，也就是隨機時的體重，也不相同。因此不能由 6.9% 與 14.0% 推論哪一種藥物停用後較容易回升。
另外有兩個共同點。第一，兩個試驗都沒有要求體重達到平台才隨機，續用組的數值包含持續減重。第二，兩者都沒有降量組，無法回答劑量可否降低，這要看 B 組。""")
    ev_tag(s, 'rct', '兩個試驗並排，非直接比較')
    s.text(MX, TOP - 2, 500, 22, '隨機後的體重變化（各自相對隨機分派時，%）', size=13.5, color='slate', bold=True)
    s.chart(MX, 152, 500, 424, ['STEP 4｜semaglutide', 'SURMOUNT-4｜tirzepatide'],
            [dict(name='續用', values=[-7.9, -5.5], color='teal'),
             dict(name='改為安慰劑', values=[6.9, 14.0], color='coral')],
            legend=True, alt='STEP 4：續用 −7.9%、安慰劑 +6.9%；SURMOUNT-4：續用 −5.5%、安慰劑 +14.0%')
    s.table(580, TOP, [164, 240, 240], ['', 'STEP 4', 'SURMOUNT-4'],
            [['藥物', 'semaglutide 2.4 mg', 'tirzepatide 10 或 15 mg'],
             ['導入期', '20 週；減重 10.6%', '36 週；減重 20.9%'],
             ['隨機人數', '803（2:1）', '670（1:1）'],
             ['雙盲期', '48 週', '52 週'],
             ['族群', '無糖尿病；女性 79%；107.2 kg', '無糖尿病；女性 71%；107.3 kg'],
             ['續用｜撤藥', '−7.9%｜+6.9%', '−5.5%｜+14.0%'],
             ['組間差（95% CI）', '**−14.8**（−16.0 至 −13.5）', '**−19.4**（−21.2 至 −17.7）'],
             ['隨機前要求平台', '否', '否'],
             ['降量組', '無', '無']],
            head_h=38, row_h=45.5, size=14, head_size=14.5, row_fill={6: 'tealT'}, align=['l', 'l', 'l'])
    band(s, '導入期長度與先前減重幅度不同，回升百分比不能跨試驗比較；兩者都保留生活型態介入。')
    D.append(s)

    # ───────────────────────── STEP 1 延伸 ─────────────────────────
    s = Slide(kicker=SEC1, title='STEP 1 延伸：停治 52 週後回升約三分之二的減重', mins=1.5, section=SEC1,
              source='Wilding JPH, et al. Diabetes Obes Metab 2022;24:1553–64（STEP 1 延伸；NCT03548935）；Figure 1A、Table 1 與補充資料',
              notes="""
D 組的代表是 STEP 1 延伸追蹤。左邊是論文原圖。
STEP 1 主試驗在第 68 週同時停止 semaglutide 與生活型態介入。延伸追蹤在 5 個國家進行，只納入 327 位完成 68 週治療的受試者，停治後再觀察 52 週；期間沒有任何指定治療，也沒有記錄受試者自行採取的生活型態措施。
Semaglutide 組在第 68 週平均減重 17.3%，停治後一年回升 11.6 個百分點，到第 120 週仍比基線低 5.6%；作者的描述是回升了約三分之二的減重成果。安慰劑組同期由負 2.0% 變為負 0.1%。
右表依第 68 週的減重幅度分層。原本減得越多，回升的絕對值越大；但減重至少 20% 的人，到第 120 週仍比基線低 12.1%。
心代謝指標方面，收縮壓與 HbA1c 在第 120 週大致回到基線，C 反應蛋白則仍低於基線。
判讀時要注意三點。第一，停治時沒有重新隨機，也沒有續用對照，描述的是停治後的歷程，不能估計撤藥本身的因果效應。第二，藥物與生活型態介入同時停止，兩者的影響無法區分。第三，延伸族群只有完成治療者，第 68 週的減重幅度大於主試驗全體的 14.9%；所有分析都是探索性的。""")
    ev_tag(s, 'ext', '觀察性延伸，無續用對照')
    figure(s, MX, TOP, 470, 452, 'step1ext-fig1a.png',
           '原圖：Wilding JPH, et al. DOM 2022, Figure 1A｜CC BY，未修改',
           alt='STEP 1 延伸追蹤：semaglutide 組與安慰劑組第 0 到 120 週的體重變化百分比')
    s.text(546, TOP - 2, 678, 22, 'semaglutide 組依第 68 週減重幅度分層（觀察值平均；人數：第 68｜120 週）', size=13.5, color='slate', bold=True)
    s.table(546, 154, [150, 114, 138, 138, 138], ['第 68 週減重', '人數', '第 0→68 週', '第 68→120 週', '第 0→120 週'],
            [['全體', '228｜197', '**−17.3%**', '**+11.6 百分點**', '**−5.6%**'],
             ['<5%', '14｜12', '−1.1%', '+4.8', '+4.2%'],
             ['5% 至 <10%', '41｜35', '−8.0%', '+7.3', '−0.7%'],
             ['10% 至 <15%', '45｜37', '−12.4%', '+10.7', '−1.8%'],
             ['15% 至 <20%', '48｜45', '−17.3%', '+11.9', '−5.5%'],
             ['≥20%', '80｜68', '−27.6%', '+15.4', '−12.1%']],
            head_h=36, row_h=34, size=13.5, head_size=13, row_fill={0: 'tealT'})
    card_stack(s, 546, 408, 678, 172, [
        ('其他結局（semaglutide｜安慰劑）',
         [P('第 120 週仍減重 ≥5%：48.2%｜22.6%。安慰劑組第 0→120 週：−0.1%', after=3),
          P('收縮壓 129 → 121 → 131 mmHg；HbA1c 5.7 → 5.2 → 5.6%；CRP 2.95 → 1.28 → 1.83 mg/L（第 0、68、120 週，semaglutide 組）')]),
    ], head_size=15.5, body_size=13.5, pad=16)
    band(s, '藥物與生活型態介入同時停止、無續用對照：描述停治後的歷程，不能估計撤藥本身的因果效應。', size=16)
    D.append(s)

    # ───────────────────────── 機轉 ─────────────────────────
    s = Slide(kicker=SEC1, title='體重回升的機轉：食慾調節回復的人體證據最直接', mins=1.5, section=SEC1,
              source='Carmichael C, Patient 2025｜Stanford FC, ObesityWeek 2026｜Ravussin E, Cell Metab 2025｜Rosenstock J, DOM 2024｜BELIEVE, EASD 2026',
              notes="""
體重為什麼回升？目前有四類解釋，證據強度差異很大。
第一類是食慾調節回復，人體資料最直接。SURMOUNT-4 的離組訪談中，安慰劑組談到食慾的 28 人裡有 24 人自述食慾控制變差，續用組 18 人中只有 3 人。SURMOUNT-MAINTAIN 在 ObesityWeek 報告的食慾量表也顯示，安慰劑組的食物渴求分數在隨機分派後第一次量測、也就是撤藥 12 週時，已經回到治療前水準。到第 112 週，食物渴求量表相對治療前的變化，續用組負 13.0，5 毫克組負 10.3，安慰劑組負 1.1。這是預先指定的探索性分析，試驗並沒有測量實際攝食量。
第二類是能量消耗。代謝艙研究顯示，校正體組成之後，tirzepatide 組與安慰劑組 24 小時能量消耗的下降幾乎相同，沒有觀察到額外的代謝適應；但這是用藥期間的測量，這些試驗都沒有測量停藥後的能量消耗。
第三類是降糖藥效消退。在第 2 型糖尿病病人，停藥兩週自我監測血糖就已上升；體重只在第四週量測，當時增加 0.7 到 1.8 公斤，所以只能說血糖的變化不必等到體重明顯回升。
第四類是發炎，目前只能算假說。BELIEVE 試驗使用 semaglutide、bimagrumab 或兩者合併；停藥 24 週、脂肪已經回升時，高敏感度 C 反應蛋白仍比治療前低 35% 以上，並不支持「發炎先回升、體重才回升」的順序。
對門診的意義是：食慾的變化可以作為早期的追蹤指標。
各項代謝指標的時序，以及回升幅度與代謝效益的關係，留到第四段討論。""")
    ev_tag(s, 'mix', '證據強度不一')
    why = [
        ('人體資料：質性訪談與量表', 'tealT', '食慾調節回復',
         '離組訪談中談及食慾者：安慰劑組 **24/28** 自述食慾控制變差（續用組 3/18）。食慾量表（探索性）：安慰劑組於撤藥後首次量測（**12 週**）已回到治療前；第 112 週 FCQ-T-r 變化 −13.0／−10.3／−1.1。'),
        ('人體試驗：用藥期間', 'tealT', '能量消耗：未見額外的代謝適應',
         '校正體組成後，tirzepatide 與安慰劑組的 24 小時能量消耗下降相近（**−300 vs −297 kcal/天**）。這些試驗未測量停藥後的能量消耗。'),
        ('第 2 型糖尿病試驗', 'indigoT', '降糖藥效直接消退',
         '停藥 **2 週**自我監測血糖即上升；第 4 週體重僅增加 0.7–1.8 kg（SURPASS-1）。'),
        ('假說', 'amberT', '發炎先於體重回升？',
         '停藥 24 週、脂肪已回升時，hsCRP 仍比治療前低 **35% 以上**（BELIEVE：semaglutide、bimagrumab 或合併）；不支持「發炎先回升」的時序。'),
    ]
    for i, (tg, tf, h_, b_) in enumerate(why):
        card(s, MX + (i % 2) * (cw2 + 20), TOP + (i // 2) * 262, cw2, 242, head=h_, body=b_,
             tag=tg, tag_fill=tf, head_size=20, body_size=15.5, pad=24)
    D.append(s)

    # ═════════════════════ 第二段 ═════════════════════
    D.append(divider('二', '維持策略的隨機試驗：續用、降量、轉口服',
                     '指引立場、持續治療的長期資料、SURMOUNT-MAINTAIN（含十張詳解）與 ATTAIN-MAINTAIN，以及並排比較與方法學判讀', """
第二段是今天的核心：續用、降量與轉換口服，各有哪些隨機試驗證據。""", SEC2))

    # ───────────────────────── 指引 ─────────────────────────
    s = Slide(kicker=SEC2, title='ADA 2026 建議：達標後持續治療，維持劑量個別化', mins=1.0, section=SEC2,
              source='ADA Obesity Association. Standards of Care in Overweight and Obesity. BMJ Open Diabetes Res Care 2026（建議 2.16、2.17、2.29 與內文）',
              notes="""
先看指引的立場。美國糖尿病學會肥胖協會 2026 年的肥胖藥物治療標準，建議 2.16 有兩個部分，證據等級都是 A。
第一，達到治療目標後應持續使用肥胖藥物以維持健康效益，理由是停藥常造成體重回升，以及心代謝危險因子或肥胖相關疾病的惡化或再現。
第二，維持劑量應個別化，在療效、健康效益與耐受性之間取得平衡，因此不一定是最高核准劑量。
右上是指引內文列出的個別化選項：持續使用最低有效劑量，而這個劑量未必是核准的維持劑量；間歇治療；轉換其他肥胖藥物；或停藥並密切監測。指引列出了選項，但沒有說明各選項的劑量、時程與適用對象，其中間歇治療目前並沒有隨機試驗。這正是接下來幾個試驗要補上的。
建議 2.17 處理反應不足的情況：先調升到最高劑量，等級 A；已達最大耐受劑量者，可考慮轉換藥物、加上強化生活型態治療、合併藥物，或轉介代謝減重手術。
建議 2.29 規範追蹤頻率：起始後前三個月至少每月一次，第一年其後至少每三個月一次，之後可以每六個月一次。指引沒有另外規定降量或停藥之後的追蹤頻率。""")
    ev_tag(s, 'guide')
    recs = [('達標後持續使用肥胖藥物以維持健康效益', '停藥常導致體重回升，以及心代謝危險因子或肥胖相關疾病的惡化或再現'),
            ('維持劑量應個別化', '兼顧療效、健康效益與耐受性；不一定是最高核准劑量')]
    for i, (h_, sub) in enumerate(recs):
        y = TOP + i * 232
        s.rect(MX, y, 540, 220, fill='mist', r=14)
        chip(s, MX + 24, y + 24, '建議 2.16｜證據等級 A', fill='teal', color='white', size=13)
        s.text(MX + 24, y + 60, 492, 78, h_, size=20, color='deep', bold=True, lh=28, valign='m')
        s.text(MX + 24, y + 146, 492, 64, sub, size=14.5, color='slate')
    card_stack(s, 616, TOP, 608, 452, [
        ('指引內文：個別化維持劑量的選項',
         '持續使用最低有效劑量（未必是核准的維持劑量）、間歇治療、轉換其他肥胖藥物，或停藥並密切監測。未說明各選項的劑量、時程與適用對象。',
         '敘述性內容，未分級', 'amberT'),
        ('建議 2.17｜反應不足時強化治療',
         '調升至最高劑量（A）。已達最大耐受劑量者：轉換其他肥胖藥物（C）、加上強化生活型態治療（B）、合併藥物（C），或轉介代謝減重手術（A）。'),
        ('建議 2.29｜追蹤頻率',
         '起始後前 3 個月至少每月一次（B）；第一年其後至少每 3 個月一次（C）；之後可每 6 個月一次（C）。'),
    ], head_size=16, body_size=13, pad=16)
    band(s, '指引支持長期治療並列出個別化的選項，但未指定降量的劑量、時程或適用對象；需由隨機試驗補足。', size=16.5)
    D.append(s)

    # ───────────────────────── STEP 5 ─────────────────────────
    s = Slide(kicker=SEC2, title='STEP 5：持續 semaglutide 104 週，減重於第 60 週後持平', mins=1.2, section=SEC2,
              source='Garvey WT, et al. Nat Med 2022;28:2083–91（STEP 5；NCT03693430）；Figure 2、Table 2',
              notes="""
持續治療的長期資料以 STEP 5 為例。左邊是論文原圖。
這是 104 週的第 3 期雙盲試驗，304 位無糖尿病的成人以一比一隨機分派為 semaglutide 2.4 毫克或安慰劑，兩組都接受行為介入。
共同主要終點採治療策略估計目標：第 104 週體重變化為負 15.2% 對負 2.6%，估計治療差負 12.6 個百分點，95% 信賴區間負 15.3 到負 9.8；減重至少 5% 者為 77.1% 對 34.4%，勝算比 5.0。試驗藥物估計目標的治療差是負 16.0 個百分點。
體重大約在第 60 週之後持平：第 52 週是負 15.6%，第 104 週是負 15.2%。這說明體重平台代表療效持續，而不是藥效消失。
探索性結果中，基線為糖尿病前期者，第 104 週有 79.7% 回到正常血糖，安慰劑組 37.0%。
限制在於：受試者由治療起點隨機，並沒有在達標時重新分派，所以這個試驗可以說明「持續治療能維持」，但無法回答「何時可以降量或停藥」。""")
    ev_tag(s, 'rct', '第 3 期，104 週')
    figure(s, MX, TOP, 740, 372, 'step5-fig2.png',
           '原圖：Garvey WT, et al. Nat Med 2022;28:2083–91, Figure 2。CC BY 4.0 授權，未修改',
           alt='STEP 5：semaglutide 與安慰劑組第 0 到 104 週的體重變化百分比，以及第 104 週減重至少 5% 者的比例')
    kv_table(s, 816, TOP, 408, [
        ('設計', '5 國 41 個中心；304 人 1:1；semaglutide 2.4 mg 或安慰劑，皆合併行為介入'),
        ('族群', '無糖尿病；BMI 約 38.5；女性 78%；糖尿病前期 46%'),
        ('主要終點', '−15.2% vs −2.6%；ETD −12.6（−15.3 至 −9.8）'),
        ('≥5% 減重', '77.1% vs 34.4%；OR 5.0（3.0–8.4）'),
        ('試驗藥物估計', '−16.7% vs −0.6%；ETD −16.0（−18.6 至 −13.5）'),
        ('腰圍、血壓', 'ETD −9.2 cm｜收縮壓 −4.2 mmHg'),
    ], kw=112, row_h=40, size=13.5, head='設計與第 104 週結果（治療策略）')
    s.rect(MX, 510, 740, 70, fill='mist', r=12)
    s.text(MX + 18, 510, 704, 70,
           '第 52 週 −15.6% → 第 104 週 −15.2%。基線為糖尿病前期者回到正常血糖：79.7% vs 37.0%（探索性終點）。',
           size=14.5, valign='m')
    band(s, '體重平台代表療效持續；但受試者由治療起點隨機，無法回答何時可降量或停藥。')
    D.append(s)

    # ───────────────────────── E 組並排：持續治療 ─────────────────────────
    s = Slide(kicker=SEC2, title='E 組｜持續治療 2 至 4 年：減重幅度可以維持', mins=1.0, section=SEC2,
              source='Wilding JPH, NEJM 2021;384:989｜Garvey WT, Nat Med 2022;28:2083｜Jastreboff AM, NEJM 2025;392:958｜Ryan DH, Nat Med 2024;30:2049',
              notes="""
把 E 組四個由治療起點隨機的試驗並排。
STEP 1 在 68 週減重 14.9%，安慰劑組 2.4%，治療差負 12.4 個百分點。STEP 5 在 104 週是 15.2%。兩者是不同族群，但條件與劑量相近，可以看出兩年內減重幅度大致維持。
SURMOUNT-1 的三年分析納入 1,032 位肥胖合併糖尿病前期者：第 176 週，15 毫克組減重 19.7%，安慰劑組 1.3%。新發第 2 型糖尿病在合併各劑量的 tirzepatide 組為 1.3%，安慰劑組 13.3%，風險比 0.07；停藥 17 週後累積為 2.4% 對 13.7%，風險比 0.12。這顯示停藥後保護效果開始減弱，但追蹤期很短。
SELECT 追蹤到 208 週，減重 10.2%，安慰劑組 1.5%。數值較小並不是藥效衰退，而是族群與分析不同：對象是已有心血管疾病的成人，分析包含中途停藥者，而且體重不是這個試驗的主要終點。
這一組的共同限制是：都沒有在達標時重新隨機，因此不能用來決定降量或停藥的時機。另外，SURMOUNT-1 的 5 毫克是起始就分派的劑量，與「由高劑量降到 5 毫克」是不同的問題。""")
    ev_tag(s, 'rct', '四個試驗並排，非直接比較')
    s.text(MX, TOP - 2, 660, 22, '相對治療前的體重變化（%）；族群不同，不能據此比較藥效', size=13.5, color='slate', bold=True)
    s.chart(MX, 152, 660, 348, ['STEP 1｜68 週', 'STEP 5｜104 週', 'SURMOUNT-1｜176 週', 'SELECT｜208 週'],
            [dict(name='治療組', values=[-14.9, -15.2, -19.7, -10.2], color='teal'),
             dict(name='安慰劑組', values=[-2.4, -2.6, -1.3, -1.5], color='slate')],
            legend=True,
            alt='STEP 1 68 週：−14.9% 對 −2.4%；STEP 5 104 週：−15.2% 對 −2.6%；SURMOUNT-1 176 週：−19.7% 對 −1.3%；SELECT 208 週：−10.2% 對 −1.5%')
    s.text(MX, 506, 660, 76,
           'STEP 1（1,961 人）、STEP 5（304 人）、SELECT（17,604 人）使用 semaglutide 2.4 mg。SURMOUNT-1 為 tirzepatide 15 mg 組、糖尿病前期 1,032 人（5 mg −12.3%、10 mg −18.7%）。',
           size=12.5, color='slate')
    card_stack(s, 736, TOP, 488, 452, [
        ('STEP 1 與 STEP 5：設計最接近',
         'STEP 1：ETD −12.4（95% CI −13.4 至 −11.5）。STEP 5：ETD −12.6（−15.3 至 −9.8）。兩年內減重幅度大致維持。'),
        ('SELECT 的 −10.2% 並非藥效衰退',
         '族群為已有心血管疾病的成人；分析包含中途停藥者；體重不是該試驗的主要終點。腰圍 −7.7 vs −1.3 cm。'),
        ('SURMOUNT-1 三年：新發第 2 型糖尿病',
         '**1.3% vs 13.3%**（HR 0.07，95% CI 0.0–0.1）。停藥 17 週後累積 2.4% vs 13.7%（HR 0.12，0.1–0.2）。',
         '肥胖合併糖尿病前期 1,032 人；tirzepatide 各劑量合併', 'indigoT'),
    ], head_size=16, body_size=13.5, pad=16)
    band(s, '由治療起點隨機、未在達標時重新分派：能說明「持續治療可維持」，不能決定降量或停藥的時機。', size=16)
    D.append(s)

    # ───────────────────────── MAINTAIN 設計 ─────────────────────────
    s = Slide(kicker=SEC2, title='SURMOUNT-MAINTAIN：第一個比較原劑量、降量與撤藥的試驗', mins=1.3, section=SEC2,
              source='Horn DB, et al. Lancet 2026（線上發表 5 月 12 日；NCT06047548）；Methods、Figure 1、Table 1 與附錄',
              notes="""
降低劑量的隨機試驗證據來自今年發表的 SURMOUNT-MAINTAIN。
這是第 3b 期雙盲試驗，在美國 20 個中心進行。441 位無糖尿病的成人先接受 60 週開放標籤的 tirzepatide，調整到最大耐受劑量 10 或 15 毫克。之後，能耐受至少 10 毫克且減重至少 5% 的 378 人，以三比三比二隨機分派為續用原劑量、直接降為每週 5 毫克，或改為安慰劑，雙盲 52 週。論文只描述隨機時直接改為 5 毫克，沒有逐步減量的程序。
有三個設計細節會影響判讀。
第一，平台的定義是第 48 到 60 週體重變化小於 5%，83% 到 85% 的人符合；「減重成果保留比例」這類終點只在平台者中分析。
第二，救援治療。由第 84 週起，回升達到原減重量 50% 以上的人可以恢復或增加 tirzepatide，而且維持盲性。主要分析排除救援之後的資料，改以救援前最差的觀察值代入。
第三，主要終點經過計畫書修訂，最終是第 0 到 112 週的體重變化百分比，原先的主要終點改列為關鍵次要終點。
族群方面，隨機時三組的體重並不完全平衡，安慰劑組平均 93.7 公斤，高於另外兩組的約 88.5 公斤。
試驗由廠商贊助，並參與設計、分析與撰稿。""")
    ev_tag(s, 'rct', '第 3b 期，雙盲')
    fy, fh = 134, 160
    flow_box(s, MX, fy, 300, fh, '導入期 60 週｜開放標籤', ['收案 441 人（無糖尿病）', 'tirzepatide 調整至最大耐受劑量', '（MTD）10 或 15 mg'], fill='tealT')
    s.chev(MX + 308, fy + 62, 22, 36, fill='slate')
    flow_box(s, MX + 340, fy, 290, fh, '隨機分派 3:3:2｜378 人', ['條件：耐受 ≥10 mg、減重 ≥5%', '分層：平台、性別、', '減重 <20% 或 ≥20%'])
    s.chev(MX + 638, fy + 62, 22, 36, fill='slate')
    for i, (a, n, f, c) in enumerate([('續用 MTD', '140 人', 'teal', 'white'), ('降為每週 5 mg', '144 人', 'amber', 'ink'),
                                      ('改為安慰劑', '94 人', 'coral', 'white')]):
        arm_box(s, MX + 670, fy + i * 55, 340, 50, a, n, f, c)
    s.chev(MX + 1018, fy + 62, 22, 36, fill='slate')
    s.rect(MX + 1050, fy, 118, fh, fill='mist', r=12)
    s.text(MX + 1050, fy, 118, fh, [P('雙盲', size=14, color='slate', align='c', after=4),
                                   P('52 週', size=22, bold=True, color='deep', align='c', after=4),
                                   P('至第 112 週', size=13, color='slate', align='c')], valign='m', align='c')
    kv_table(s, MX, 310, 640, [
        ('平台定義', '第 48→60 週體重變化 <5%；符合者 84%｜83%｜85%'),
        ('救援治療', '第 84 週起，回升 ≥50% 原減重量者可恢復或增加 tirzepatide（維持盲性）'),
        ('主要終點', '第 0→112 週體重變化（%）；經計畫書修訂，原主要終點改列關鍵次要'),
        ('估計目標', '修正治療策略（ANCOVA）為主；救援後資料排除，以救援前最差觀察值代入（WOCF）'),
        ('降量方式', '隨機時直接改為 5 mg；論文未描述逐步減量'),
        ('完成率', '完成試驗 345/378（91%）；主要分析 138｜142｜90 人'),
    ], kw=96, row_h=40, size=13.5, head='設計與分析')
    s.table(MX + 660, 310, [112, 132, 264], ['特徵（平均）', '第 0 週（441 人）', '第 60 週：MTD｜5 mg｜安慰劑'],
            [['年齡', '46.6 歲', '48.5｜49.4｜46.4 歲'],
             ['女性', '65%', '65%｜65%｜66%'],
             ['體重', '113.8 kg', '88.3｜88.7｜93.7 kg'],
             ['BMI', '40.1 kg/m²', '30.8｜31.1｜33.4 kg/m²'],
             ['腰圍', '119.4 cm', '99.1｜100.0｜103.6 cm'],
             ['糖尿病前期', '61%', '66%｜62%｜59%']],
            head_h=34, row_h=45, size=13.5, head_size=12.5)
    D.append(s)

    # ───────────────────────── MAINTAIN 主要終點 ─────────────────────────
    s = Slide(kicker=SEC2, title='SURMOUNT-MAINTAIN 主要終點：兩種劑量均優於安慰劑', mins=1.8, section=SEC2,
              source='Horn DB, et al. Lancet 2026；Table 2、Figure 3A（修正治療策略估計目標）。圖表依 Table 2 數值重繪',
              notes="""
結果依兩個起點呈現，對應前面的兩種量尺。
左上是主要終點，也就是相對治療前、第 0 到 112 週的體重變化：續用最大耐受劑量組負 21.9%，5 毫克組負 16.6%，安慰劑組負 9.9%。右上是相對隨機分派時、第 60 到 112 週的變化：續用組負 0.2%，幾乎持平；5 毫克組回升 7.0%；安慰劑組回升 15.2%。
下方的森林圖是相對安慰劑的估計治療差。主要終點上，最大耐受劑量是負 12.0 個百分點，95% 信賴區間負 13.8 到負 10.1；5 毫克是負 6.6，信賴區間負 8.3 到負 5.0。以隨機分派時為起點，分別是負 15.4 與負 8.2。所有比較的 P 值都小於 0.0001，而且在多重性控制之內。
臨床上可以這樣概括：降為 5 毫克後一年平均回升約 7%，但仍比治療前低 16.6%，並且比撤藥多保留 6.6 個百分點。
有三點必須同時說明。
第一，試驗的假說只有各劑量對安慰劑，沒有比較 5 毫克與原劑量，也沒有非劣性檢定，所以不能說兩者相當。圖上看得出來，5 毫克的點估計大約介於兩者之間。
第二，作者指出 5 毫克組的體重軌跡到第 112 週尚未出現平台，一年之後是否繼續回升並不清楚。
第三，安慰劑組的負 9.9% 受到救援規則與插補方法的影響，下一張說明。""")
    ev_tag(s, 'rct', '主要與關鍵次要終點')
    arms3 = ['續用 MTD（10 或 15 mg）', '降為 5 mg', '改為安慰劑']
    s.text(MX, TOP - 2, 560, 22, '主要終點：相對**治療前**（第 0→112 週，%）', size=14, color='deep')
    s.chart(MX, 150, 560, 240, arms3, [dict(name='體重變化', values=[-21.9, -16.6, -9.9], colors=['teal', 'amber', 'coral'])],
            alt='第 0 到 112 週：續用 −21.9%，降為 5 mg −16.6%，安慰劑 −9.9%')
    s.text(664, TOP - 2, 560, 22, '關鍵次要終點：相對**隨機分派時**（第 60→112 週，%）', size=14, color='deep')
    s.chart(664, 150, 560, 240, arms3, [dict(name='體重變化', values=[-0.2, 7.0, 15.2], colors=['teal', 'amber', 'coral'])],
            alt='第 60 到 112 週：續用 −0.2%，降為 5 mg +7.0%，安慰劑 +15.2%')
    forest(s, MX, 402, CW, [
        ('第 0→112 週｜MTD vs 安慰劑', -12.0, -13.8, -10.1, 'teal'),
        ('第 0→112 週｜5 mg vs 安慰劑', -6.6, -8.3, -5.0, 'amber'),
        ('第 60→112 週｜MTD vs 安慰劑', -15.4, -17.5, -13.4, 'teal'),
        ('第 60→112 週｜5 mg vs 安慰劑', -8.2, -10.1, -6.2, 'amber'),
    ], xr=(-20, 2), ticks=[-20, -15, -10, -5, 0], label_w=330, val_w=320, row_h=30, unit='',
        head=('估計治療差（均相對安慰劑）', '百分點（95% CI）；所有 P <0.0001', '估計值（95% CI）'))
    band(s, '試驗未比較 5 mg 與原劑量（無非劣性檢定）；5 mg 組至第 112 週尚未出現平台。')
    D.append(s)

    # ───────────────────────── MAINTAIN 平台亞組與救援 ─────────────────────────
    s = Slide(kicker=SEC2, title='平台者：5 mg 平均保留 67.9%，但僅 42.4% 保留 ≥80%', mins=1.6, section=SEC2,
              source='Horn DB, et al. Lancet 2026；Table 2、Figure 3B、3E、3F。右圖依 Figure 3B 標示的數值重繪（療效估計目標），未描繪未標示數值的時間點',
              notes="""
這一張回答兩個問題：降量算不算成功，以及救援規則如何影響數值。
左表前五列是已達平台的受試者。第一列是平均保留比例：續用組 96.5%，5 毫克組 67.9%，安慰劑組 42.8%；相對安慰劑，5 毫克多保留 25.1 個百分點，95% 信賴區間 16.7 到 33.6。
第三列換成比例型終點，也就是保留至少 80% 減重成果的人：續用組 77.5%，5 毫克組 42.4%，安慰劑組 10.4%。所以「平均保留約三分之二」與「四成的人保留八成以上」同時成立，前者計算公斤數，後者計算人數；對病人說明時選用哪一個，印象差別很大。
最後一列是救援治療：續用組 7.9%，5 毫克組 24.6%，安慰劑組 67%。也就是 5 毫克組約每四人有一人，在試驗期間因回升達原減重量的一半，依試驗規則把劑量調高。
右圖說明救援如何改變終點數值。主要分析把救援後的資料排除，並以救援前最差的觀察值代入，安慰劑組第 112 週是負 10.1%。預先指定的敏感度分析不採用這個代入法，安慰劑組是負 4.8%，平台者的保留比例由 44.3% 變成 6.0%；5 毫克組則幾乎不變，負 17.0% 對負 16.5%。
因此，安慰劑組的負 9.9% 或負 10.1%，反映的是「回升到一半時被救援」的狀態，不是撤藥一年的自然病程；5 毫克與安慰劑之間的實際差距，可能比主要分析所呈現的更大。""")
    ev_tag(s, 'rct', '關鍵次要終點與敏感度分析')
    s.text(MX, TOP - 2, 660, 22, '第 112 週（修正治療策略估計目標）', size=13.5, color='slate', bold=True)
    s.table(MX, 152, [246, 138, 138, 138], ['', '續用 MTD', '降為 5 mg', '改為安慰劑'],
            [['**平均保留比例**\n平台者；95% CI', '**96.5%**\n88.5–104.5', '**67.9%**\n61.9–73.9', '**42.8%**\n36.5–49.1'],
             ['相對安慰劑的差\n百分點；95% CI', '+53.7\n43.6–63.8', '+25.1\n16.7–33.6', '—'],
             ['**保留 ≥80% 者**\n平台者；人數', '**77.5%**\n90/116', '**42.4%**\n50/118', '**10.4%**\n8/76'],
             ['相對安慰劑的差\n百分點；95% CI', '+67.1\n56.7–77.5', '+32.0\n21.0–43.0', '—'],
             ['保留 ≥75%｜≥85% 者\n平台者', '78.7%｜71.8%', '47.1%｜33.5%', '11.7%｜6.4%'],
             ['**接受救援治療**\n全體；療效估計目標', '**7.9%**\n11/138', '**24.6%**\n35/142', '**67%**\n60/90']],
            head_h=40, row_h=65, size=14.5, head_size=14, col_fill={2: 'amberT'}, **ARM_HEAD)
    s.text(740, TOP - 2, 484, 22, '救援後資料的處理與第 112 週估計值（相對治療前，%）', size=13, color='slate', bold=True)
    xy_chart(s, 740, 150, 484, 276, [
        dict(name='MTD', color='teal', pts=[(84, -22.4), (112, -22.4, '−22.4', 'r')]),
        dict(name='5 mg', color='amber', pts=[(84, -18.8), (112, -17.0, '−17.0', 'r')], label_color='amberD'),
        dict(name='安慰劑', color='coral', pts=[(84, -12.3), (112, -10.1, '−10.1', 'r')]),
        dict(name='無 WOCF', color='coral', dash=True, pts=[(84, -12.3), (112, -4.8, '−4.8', 'r')]),
    ], xr=(60, 124), yr=(-26, 0), xticks=[60, 72, 84, 96, 104, 112], yticks=[0, -5, -10, -15, -20, -25],
        xlab='週', vlines=[(84, '起可救援')])
    s.table(740, 424, [172, 104, 104, 104], ['累積接受救援人數', '第 84 週', '第 96 週', '第 104 週'],
            [['MTD（138 人）', '2', '5', '11'], ['5 mg（142 人）', '19', '30', '35'], ['安慰劑（90 人）', '41', '56', '60']],
            head_h=26, row_h=25, size=12.5, head_size=12)
    s.text(740, 542, 484, 44, 'WOCF：以救援前最差的觀察值代入。未用 WOCF 時，5 mg 組為 −16.5%，平台者的保留比例為 100.0%｜69.0%｜6.0%。',
           size=11.5, color='slate', valign='m')
    band(s, '安慰劑組的 −9.9% 反映「回升達一半時被救援」，不是撤藥一年的自然病程。')
    D.append(s)

    # ───────────────────────── MAINTAIN 心代謝與安全性 ─────────────────────────
    s = Slide(kicker=SEC2, title='降量後心代謝指標部分回升，介於續用與撤藥之間', mins=1.3, section=SEC2,
              source='Horn DB, et al. Lancet 2026；Table 2、Table 3、附錄 Table S4 與 Figure S9（療效估計目標，未控制多重性）',
              notes="""
對內分泌科而言更重要的是代謝指標。這些都是療效估計目標，而且沒有控制多重性。
左半是相對隨機分派時的變化。5 毫克組在 52 週內腰圍增加 3.8 公分，收縮壓上升 4.3 毫米汞柱，HbA1c 上升 0.11 個百分點，空腹胰島素增加約 32%，三酸甘油酯增加 16%。每一項的點估計都介於續用組與安慰劑組之間，方向與劑量一致。
右半是相對治療前的變化。5 毫克組在第 112 週的 HbA1c 仍比基線低 0.41 個百分點，收縮壓低 4.7，腰圍少 16 公分。所以正確的說法是：比降量當時差一些，但仍明顯優於治療前。
事後分析顯示，基線為糖尿病前期的人，第 112 週 HbA1c 低於 5.7% 的比例是續用組 92.7%、5 毫克組 84.4%、安慰劑組 51.0%。
安全性方面，維持期的腸胃道事件在數值上隨劑量遞減：腹瀉 7%、5%、1%，嘔吐 6%、1%、0%，但原文沒有直接比較兩個 tirzepatide 組；因不良事件停藥者各組為 0 到 1 人。這些數值低是預期中的，因為受試者已通過 60 週的導入期。
要提醒的是，這些都是替代指標，試驗的規模與追蹤時間並不足以評估心血管事件。""")
    ev_tag(s, 'rct', '次要與探索性終點')
    cwid = [176, 91, 91, 91, 91, 91, 91]
    s.rect(MX + 176, TOP - 4, 273, 26, fill='tealT', r=6)
    s.text(MX + 176, TOP - 4, 273, 26, '第 60→112 週（相對隨機分派時）', size=12.5, color='deep', bold=True, align='c', valign='m')
    s.rect(MX + 449, TOP - 4, 273, 26, fill='indigoT', r=6)
    s.text(MX + 449, TOP - 4, 273, 26, '第 0→112 週（相對治療前）', size=12.5, color='deep', bold=True, align='c', valign='m')
    s.table(MX, 154, cwid, ['指標', 'MTD', '5 mg', '安慰劑', 'MTD', '5 mg', '安慰劑'],
            [['腰圍（cm）', '−0.6', '**+3.8**', '+9.3', '−20.1', '**−16.0**', '−8.4'],
             ['收縮壓（mmHg）', '+1.0', '**+4.3**', '+8.4', '−8.7', '**−4.7**', '−0.4'],
             ['舒張壓（mmHg）', '−0.2', '**+0.7**', '+4.1', '−3.8', '**−2.7**', '−0.1'],
             ['HbA1c（百分點）', '−0.01', '**+0.11**', '+0.32', '−0.53', '**−0.41**', '−0.19'],
             ['空腹血糖（mg/dL）', '+2.9', '**+5.3**', '+10.5', '−10.6', '**−7.4**', '−2.6'],
             ['空腹胰島素（%）', '+13.3', '**+31.9**', '+66.9', '−44.9', '**−33.0**', '−18.4'],
             ['三酸甘油酯（%）', '+4.4', '**+16.1**', '+31.5', '−27.2', '**−19.0**', '−9.6'],
             ['非 HDL-C（%）', '−0.7', '**+6.6**', '+11.8', '−11.7', '**−7.2**', '−1.5']],
            head_h=34, row_h=46, size=13.5, head_size=13, col_fill={2: 'amberT', 5: 'amberT'},
            head_fill=['deep', 'teal', 'amber', 'coral', 'teal', 'amber', 'coral'],
            head_color=['white', 'white', 'ink', 'white', 'white', 'ink', 'white'])
    card_stack(s, 794, TOP - 4, 430, 586 - TOP, [
        ('維持期安全性（MTD｜5 mg｜安慰劑）',
         [P('任何不良事件 56%｜50%｜45%', after=3),
          P('噁心 6%｜4%｜2%；嘔吐 6%｜1%｜0%；腹瀉 7%｜5%｜1%', after=3),
          P('嚴重不良事件 0｜2｜1 人；因不良事件停藥 0｜1｜0 人')]),
        ('基線糖尿病前期者（事後分析）',
         '第 112 週 HbA1c <5.7%：**92.7%｜84.4%｜51.0%**。'),
        ('判讀',
         '替代指標；相對隨機分派時，5 mg 對安慰劑的非 HDL-C 與 HDL-C，95% CI 跨過 0。規模與追蹤期不足以評估心血管事件。'),
    ], head_size=15.5, body_size=13, pad=14)
    band(s, '降量的代價不限於體重：腰圍、血壓、血糖與血脂應一併追蹤；各項仍優於治療前。')
    D.append(s)

    # ───────────────────────── MAINTAIN 詳解（10 張） ─────────────────────────
    D.extend(maintain_detail())

    # ───────────────────────── ATTAIN 設計 ─────────────────────────
    s = Slide(kicker=SEC2, title='ATTAIN-MAINTAIN：注射治療 72 週後轉換口服 orforglipron', mins=1.2, section=SEC2,
              source='Aronne LJ, et al. Nat Med 2026（線上發表 5 月 13 日；NCT06584916）；Methods、Extended Data Fig. 6、Table 1',
              notes="""
第三種策略是轉換為口服製劑。ATTAIN-MAINTAIN 評估口服小分子 GLP-1 受體促效劑 orforglipron。左邊是論文的試驗設計原圖。
受試者來自 SURMOUNT-5，也就是 tirzepatide 與 semaglutide 的頭對頭試驗。完成 72 週注射治療且減重至少 5% 的無糖尿病成人，依原先的藥物分為兩個世代：世代 1 原用 tirzepatide，205 人；世代 2 原用 semaglutide，171 人。兩個世代各自以三比二隨機分派為 orforglipron 或安慰劑，雙盲 52 週。Orforglipron 由 12 毫克開始，每 4 週調升到 36 毫克或最大耐受劑量。
主要終點是已達平台的受試者在第 52 週的減重成果保留比例；平台的定義是 SURMOUNT-5 第 60 到 72 週體重變化小於 5%。
救援規則是：由第 24 週起，安慰劑組回升達原減重量 50% 以上者可改用 orforglipron。回升達到這個門檻的安慰劑受試者中約 65% 接受了救援（兩個世代各 39 與 42 人），世代 2 到第 52 週完全沒有接受任何活性治療的安慰劑受試者只剩 12 人。
這個設計最重要的限制是沒有「續用原注射劑」的對照組。它能回答轉換口服是否優於停藥，但不能回答轉換口服是否不劣於續用注射劑。""")
    ev_tag(s, 'rct', '第 3b 期，兩個世代')
    figure(s, MX, TOP, 600, 372, 'attain-design.png',
           '原圖：Aronne LJ, et al. Nat Med 2026, Extended Data Fig. 6。CC BY 4.0 授權，未修改',
           alt='ATTAIN-MAINTAIN 試驗設計：SURMOUNT-5 的 72 週注射治療、平台定義、52 週維持期與第 24 週起的救援規則')
    s.text(MX, 508, 600, 76,
           [P('**進入維持期時**（orforglipron｜安慰劑；先前減重為 orforglipron 組）', after=3),
            P('世代 1：90.8｜88.8 kg，BMI 31.6｜30.7；先前減重 21.5%'),
            P('世代 2：95.0｜93.4 kg，BMI 33.2｜33.1；先前減重 16.5%')], size=13.5)
    kv_table(s, 676, TOP, 548, [
        ('試驗', '美國 29 個中心；兩個世代各自 3:2 隨機；雙盲 52 週；廠商贊助'),
        ('來源', 'SURMOUNT-5 完成者（減重 ≥5%）：世代 1 tirzepatide 205 人；世代 2 semaglutide 171 人'),
        ('介入', 'orforglipron 12 mg 起，每 4 週調升至 36 mg 或最大耐受劑量；對照為安慰劑'),
        ('主要終點', '平台者第 52 週的減重成果保留比例'),
        ('估計目標', '修正治療策略（ANCOVA）；救援後視為無額外效益'),
        ('救援', '第 24 週起，安慰劑組回升 ≥50% 可改用 orforglipron；達門檻者約 65% 接受（39 與 42 人）'),
        ('完成治療', '世代 1：78.4%｜73.8%；世代 2：86.7%｜69.7%。安慰劑組未經救援而完成者 31.3%｜18.2%'),
    ], kw=92, row_h=40, size=13, head='設計與分析')
    band(s, '沒有「續用原注射劑」的對照組：能回答是否優於停藥，不能回答是否不劣於續用注射劑。')
    D.append(s)

    # ───────────────────────── ATTAIN 結果 ─────────────────────────
    s = Slide(kicker=SEC2, title='轉換口服 orforglipron：平台者保留 74.7% 與 79.3%', mins=1.6, section=SEC2,
              source='Aronne LJ, et al. Nat Med 2026；Figure 2a、3a（療效估計目標，僅 orforglipron 組）與 Results（修正治療策略估計目標）',
              notes="""
結果。上方兩張原圖是 orforglipron 組由 SURMOUNT-5 起點算起的體重軌跡，採療效估計目標，而且沒有畫出安慰劑組。
世代 1 原用 tirzepatide，在 SURMOUNT-5 減重約 21.5%；轉換口服 52 週後仍減重 16.8%，相當於回升約 5 公斤。世代 2 原用 semaglutide，減重約 16.5%，轉換後為 15.1%，大約回升 1 公斤。
下表是主要分析，採修正治療策略估計目標。平台者的保留比例，世代 1 是 74.7% 對安慰劑 49.2%，差 25.5 個百分點，95% 信賴區間 14.5 到 36.5；世代 2 是 79.3% 對 37.6%，差 41.7 個百分點，信賴區間 24.4 到 59.0。
換成比例型終點，保留至少 80% 者在世代 1 是 43.7% 對 16.4%，在世代 2 是 55.0% 對 6.9%。
判讀有四點。
第一，兩個世代是各自隨機的，不能用來比較原用 tirzepatide 與原用 semaglutide 何者較適合轉換；世代 1 先前減重較多，回升的絕對值自然較大。
第二，保留比例這個終點在這樣的樣本數下變異很大，世代 2 安慰劑組的標準誤是 7.5。
第三，orforglipron 組的腸胃道事件較多，世代 1 的噁心是 23.4% 對 5.0%；脈搏增加 2.6 到 4.5 下。
第四，受試者都在美國，以白人為主，追蹤只有一年。""")
    ev_tag(s, 'rct', '主要與關鍵次要終點')
    fwid = (CW - 20) / 2
    figure(s, MX, TOP, fwid, 292, 'attain-fig2a.png',
           '原圖：Aronne LJ, et al. Nat Med 2026, Fig. 2a（世代 1）｜CC BY 4.0，未修改',
           alt='ATTAIN-MAINTAIN 世代 1：SURMOUNT-5 與維持期的體重變化百分比，orforglipron 組')
    figure(s, MX + fwid + 20, TOP, fwid, 292, 'attain-fig3a.png',
           '原圖：Aronne LJ, et al. Nat Med 2026, Fig. 3a（世代 2）｜CC BY 4.0，未修改',
           alt='ATTAIN-MAINTAIN 世代 2：SURMOUNT-5 與維持期的體重變化百分比，orforglipron 組')
    s.table(MX, 430, [262, 200, 253, 200, 253],
            ['第 52 週（修正治療策略）', '世代 1：口服｜安慰劑', '差（95% CI）', '世代 2：口服｜安慰劑', '差（95% CI）'],
            [['**保留比例**，平台者（主要）', '**74.7%**｜49.2%', '**+25.5**（14.5–36.5）', '**79.3%**｜37.6%', '**+41.7**（24.4–59.0）'],
             ['保留 ≥80% 者，平台者', '43.7%｜16.4%', '+27.3（14.1–40.6）', '55.0%｜6.9%', '+48.1（35.6–60.5）'],
             ['保留比例，全部受試者', '74.4%｜49.7%', '+24.7（14.9–34.5）', '85.9%｜40.2%', '+45.6（28.3–63.0）']],
            head_h=36, row_h=38, size=13.5, head_size=12.5, col_fill={2: 'tealT', 4: 'tealT'})
    band(s, '兩個世代各自隨機，不能互相比較；保留比例的變異大，且追蹤僅 52 週。')
    D.append(s)

    # ───────────────────────── A、B 組並排 ─────────────────────────
    s = Slide(kicker=SEC2, title='A、B 組並排：四個隨機試驗各自回答的問題', mins=1.3, section=SEC2,
              source='Rubino D, JAMA 2021｜Aronne LJ, JAMA 2024｜Horn DB, Lancet 2026｜Aronne LJ, Nat Med 2026',
              notes="""
把 A、B 兩組的四個試驗並排。
四個試驗的共同點是：對象都是無糖尿病的成人，都先經過導入期，對照都包含安慰劑，雙盲期都是一年左右。
差別在三個地方。
第一是比較的對象。STEP 4 與 SURMOUNT-4 只有續用與撤藥兩組。SURMOUNT-MAINTAIN 多了降量組，而且保留了續用組。ATTAIN-MAINTAIN 只有轉換口服與安慰劑，沒有續用注射劑的組別。
第二是主要終點。前兩個試驗是隨機後的體重變化；SURMOUNT-MAINTAIN 是由治療前到第 112 週的體重變化；ATTAIN-MAINTAIN 是平台者的保留比例。因此不能用兩篇論文的保留比例去排序降量與轉換口服的優劣。
第三是平台與救援。只有後兩個試驗定義了平台並設有救援規則，而救援會影響安慰劑組的終點數值。
最下面一列是各試驗沒有回答的問題：5 毫克是否不劣於原劑量、口服是否不劣於續用注射劑，以及降量與轉換口服何者較佳，目前都沒有直接比較。""")
    ev_tag(s, 'rct', '並排整理，非直接比較')
    s.table(MX, TOP, [142, 256, 256, 257, 257],
            ['', 'STEP 4\nA 組｜JAMA 2021', 'SURMOUNT-4\nA 組｜JAMA 2024', 'SURMOUNT-MAINTAIN\nB 組｜Lancet 2026', 'ATTAIN-MAINTAIN\nB 組｜Nat Med 2026'],
            [['**導入治療**', 'semaglutide 20 週\n減重 10.6%', 'tirzepatide 36 週\n減重 20.9%', 'tirzepatide 60 週\n（MTD 10 或 15 mg）', '注射劑 72 週\n（tirzepatide 或 semaglutide）'],
             ['**隨機人數**', '803（2:1）', '670（1:1）', '378（3:3:2）', '205＋171（各 3:2）'],
             ['**比較**', '續用 vs 安慰劑', '續用 vs 安慰劑', '續用 vs 5 mg vs 安慰劑', '口服 orforglipron vs 安慰劑'],
             ['**主要終點**', '隨機後 48 週的\n體重變化', '隨機後 52 週的\n體重變化', '治療前至第 112 週的\n體重變化', '平台者第 52 週的\n減重成果保留比例'],
             ['**主要結果**\n差（95% CI）', '−7.9% vs +6.9%\n−14.8（−16.0 至 −13.5）', '−5.5% vs +14.0%\n−19.4（−21.2 至 −17.7）', '5 mg −16.6% vs −9.9%\n−6.6（−8.3 至 −5.0）', '74.7% vs 49.2%；79.3% vs 37.6%\n+25.5；+41.7 百分點'],
             ['**平台與救援**', '未要求平台；無救援', '未要求平台；無救援', '平台者 83–85%\n第 84 週起救援', '以平台者為主要分析\n第 24 週起救援'],
             ['**未回答**', '降量或轉換藥物', '降量或轉換藥物', '5 mg 是否不劣於原劑量', '口服是否不劣於續用注射劑']],
            head_h=52, row_h=57, size=13.5, head_size=14, row_fill={4: 'tealT', 6: 'coralT'},
            align=['l', 'l', 'l', 'l', 'l'])
    band(s, '共同限制：均排除糖尿病、均為富集設計、雙盲期約一年；降量與轉換口服之間沒有直接比較。', size=16.5)
    D.append(s)

    # ───────────────────────── 方法學判讀 ─────────────────────────
    s = Slide(kicker=SEC2, title='方法學判讀：六個影響外推與比較的設計特徵', mins=1.5, section=SEC2,
              source='Aronne LJ, JAMA 2024｜Horn DB, Lancet 2026 與附錄｜Aronne LJ, Nat Med 2026｜Ryan DH, Nat Med 2024｜Look AHEAD, Obesity 2014',
              notes="""
這些都是隨機試驗，但有六個設計特徵決定了結論能說到哪裡。
第一，富集設計。只有通過導入期的人才進入隨機：SURMOUNT-4 要求達到最大耐受劑量，783 人收案、670 人隨機；SURMOUNT-MAINTAIN 另外要求減重至少 5%，441 人收案、378 人隨機。結果適用於通過導入期的病人，不良事件的比例也因此偏低。
第二，平台的定義與分析族群。在 SURMOUNT-MAINTAIN 與 ATTAIN-MAINTAIN，平台是指最後 12 週體重變化小於 5%，並不是完全不變；保留比例只在這個亞組中分析。
第三，救援與插補。回升達一半即可接受救援治療，之後的資料以特定方法處理，所以安慰劑組的終點數值並不是撤藥的自然病程，前面已經看過敏感度分析的差異。
第四，估計目標與終點的層級。治療策略與療效估計目標的數值不同；SURMOUNT-MAINTAIN 的主要終點經過修訂；SELECT 與 Look AHEAD 的體重並不是原試驗的主要終點。
第五，對照與假說。5 毫克與 orforglipron 都只證明優於安慰劑，沒有非劣性設計，不能推論與續用原治療相當。
第六，外推性。這些維持試驗都排除了糖尿病，雙盲期只有一年，都由廠商贊助，族群也以美國或白人為主。""")
    ev_tag(s, 'review', '方法學')
    tips = [('富集設計（enrichment）',
             '只有通過導入期者才被隨機（SURMOUNT-4：783 → 670；MAINTAIN 另要求減重 ≥5%：441 → 378）。適用於通過導入期者；維持期不良事件比例因此偏低。'),
            ('平台的定義與分析族群',
             '平台＝最後 12 週體重變化 <5%，並非完全不變；「減重成果保留比例」僅在平台亞組分析。'),
            ('救援與插補',
             '回升 ≥50% 即可接受救援治療；救援後的資料以 WOCF 或排除處理。安慰劑組的終點數值不是撤藥的自然病程。'),
            ('估計目標與終點層級',
             '治療策略與療效估計目標的數值不同；MAINTAIN 的主要終點經計畫書修訂；SELECT、Look AHEAD 的體重並非原試驗主要終點。'),
            ('對照與假說',
             '5 mg 與 orforglipron 僅證明優於安慰劑；沒有非劣性設計，不能推論與續用原治療相當。'),
            ('外推性',
             '維持試驗均排除糖尿病；雙盲期約一年；均由廠商贊助；族群以美國或白人為主。')]
    rh, rg = 70, 6
    for i, (h_, b_) in enumerate(tips):
        y = TOP + i * (rh + rg)
        s.rect(MX, y, CW, rh, fill='mist', r=12)
        badge(s, MX + 18, y + (rh - 36) / 2, 36, str(i + 1))
        s.text(MX + 70, y, 300, rh, h_, size=17, color='deep', bold=True, valign='m')
        s.text(MX + 384, y, CW - 384 - 22, rh, b_, size=14, valign='m')
    band(s, '隨機分派保證內部效度，不保證外推性：先確認誰被納入、與誰比較、數值如何計算。', size=16.5)
    D.append(s)

    # ───────────────────────── 未經驗證的做法 ─────────────────────────
    s = Slide(kicker=SEC2, title='尚無隨機試驗驗證的給藥方式，與維持的預測因子', mins=1.0, section=SEC2,
              source='Horn DB, et al. Lancet 2026｜Thethi TK, et al. ObesityWeek 2026（SURMOUNT-MAINTAIN 事後分析）｜Garvey WT. ENDO 2026 MTP27',
              notes="""
門診常見的幾種做法，包括延長給藥間隔、微量給藥、依食慾間歇給藥，以及先降到 2.5 毫克再停藥，目前都沒有維持期的隨機試驗。Garvey 教授在 ENDO 也把這些列為尚待回答的研究問題。SURMOUNT-MAINTAIN 的結果只適用於「每週固定 5 毫克」這一種方案。
至於誰比較適合降量，ObesityWeek 有一項事後分析，把「第 112 週保留至少 75% 減重成果」定義為維持者：續用組 84.8%，5 毫克組 54.2%，安慰劑組 12.2%。
在單變項邏輯斯迴歸中，第 0 到 60 週的減重幅度越大，維持的勝算越高，續用組的勝算比是 1.15，5 毫克組是 1.12。第 0 到 8 週的早期反應只在 5 毫克組達到顯著，勝算比 1.22。年齡、性別、BMI、糖尿病前期與空腹胰島素都沒有顯著關聯。
這些結果有三個限制：屬於事後分析、沒有外部驗證，而且保留比例的分母就是先前的減重量，減得多的人在計算上本來就占優勢。所以目前只能作為討論的線索，不能取代降量後的實際追蹤。""")
    ev_tag(s, 'conf')
    s.text(MX, TOP, 560, 24, '維持期隨機試驗尚未檢驗的做法', size=15, color='slate', bold=True)
    qs = ['延長給藥間隔\n（如每 2 週一次）', '微量給藥、\n依食慾間歇給藥', '先降至 2.5 mg\n再停藥', '個別化的\n「最低有效劑量」']
    for i, q in enumerate(qs):
        x, y = MX + (i % 2) * 286, 164 + (i // 2) * 196
        s.rect(x, y, 266, 176, fill='amberT', r=14)
        badge(s, x + 22, y + 22, 36, '？', fill='amber', color='ink', size=15)
        s.text(x + 22, y + 74, 222, 90, q.split('\n'), size=18.5, color='ink', bold=True, lh=26)
    card(s, 646, TOP, 578, 452, head='維持的預測因子（事後分析）', tag='ObesityWeek 2026｜維持者＝第 112 週保留 ≥75%', tag_fill='indigoT',
         head_size=20, body_size=14.5, pad=24, body=[
             B('維持者比例：MTD 84.8%、5 mg 54.2%、安慰劑 12.2%', after=10),
             B('第 0→60 週減重幅度較大者較常維持：OR 1.15（95% CI 1.07–1.24；MTD）、1.12（1.07–1.17；5 mg）', after=10),
             B('第 0→8 週的早期反應僅在 5 mg 組顯著：OR 1.22（1.06–1.41）', after=10),
             B('年齡、性別、BMI、糖尿病前期、空腹胰島素均無顯著關聯', after=10),
             B('單變項分析、未經外部驗證；保留比例的分母即先前減重量', color='slate'),
         ])
    band(s, 'SURMOUNT-MAINTAIN 的結果只適用於「每週固定 5 mg」；預測因子僅供討論，不能取代追蹤。')
    D.append(s)


    # ═════════════════════ 第三段 ═════════════════════
    D.append(divider('三', '第 2 型糖尿病：體重維持不等於血糖維持',
                     '核心維持試驗均排除糖尿病；本段以 SURPASS-1 停藥追蹤、DiRECT、Look AHEAD 與觀察性世代補上這個族群', """
前面的維持期試驗都排除了糖尿病。第三段討論我們最熟悉的族群：第 2 型糖尿病。""", SEC3))

    # ───────────────────────── SURPASS-1 停藥追蹤 ─────────────────────────
    s = Slide(kicker=SEC3, title='SURPASS-1：停用 tirzepatide 4 週，血糖已回升，體重變化仍小', mins=1.5, section=SEC3,
              source='Rosenstock J, et al. Diabetes Obes Metab 2024;26:396–9（SURPASS-1 安全性追蹤期的事後分析；doi:10.1111/dom.15325）；Figure 1、Figure 2',
              notes="""
第 2 型糖尿病病人使用這類藥物時，藥物同時承擔降糖與減重兩個任務。
SURPASS-1 是 tirzepatide 單一治療的第 3 期試驗。這項事後分析納入 323 位完成 40 週治療、沒有使用救援降糖藥的受試者，占原試驗的 68%；所有組別在第 40 週停藥，4 週後回診，期間不加任何降糖治療。左邊是論文原圖。
停藥第 2 週，七點自我監測血糖的日平均、餐前與餐後數值都已上升。
到第 4 週，原本使用 5、10、15 毫克的三組，空腹血糖平均上升 20 到 24，HbA1c 上升 0.2 到 0.3 個百分點；HbA1c 上升超過 0.2 個百分點的人占 52% 到 59%。同一時間，體重只增加 0.7 到 1.8 公斤，體重增加者占 13% 到 33%。
血糖在停藥兩週已經回升，四週時的幅度也與體重變化不成比例，符合降糖藥效直接消退的解釋；體重只在第四週量測，所以不能據此排出兩者的先後。攝食與體重的影響可能並存，但這個分析無法區分。
限制很明確：這是事後分析，沒有續用對照，追蹤只有 4 週，而且只納入完成治療者。
臨床上的含意是：第 2 型糖尿病病人在降階或停藥之前，要先安排降糖治療的接續；第一個月就應檢視自我監測血糖，而不是等三個月後的 HbA1c。""")
    ev_tag(s, 'posthoc', '第 3 期試驗的安全性追蹤期')
    figure(s, MX, TOP, 548, 452, 'surpass1-fig1.png',
           '原圖：Rosenstock J, et al. DOM 2024, Figure 1｜CC BY-NC-ND，未修改',
           alt='SURPASS-1 停藥追蹤：第 40 與 44 週 HbA1c 與體重相對基線的變化，以及第 0 到 44 週的 HbA1c 與體重曲線')
    rx, rw = 624, 600
    s.text(rx, TOP - 2, rw, 22, '第 40→44 週的平均變化（停藥後 28±7 天；323 人）', size=13.5, color='slate', bold=True)
    s.table(rx, 154, [232, 92, 92, 92, 92],
            ['指標', '5 mg\n98 人', '10 mg\n90 人', '15 mg\n78 人', '安慰劑\n57 人'],
            [['HbA1c（百分點）', '**+0.2**', '**+0.3**', '**+0.2**', '−0.01'],
             ['空腹血糖（mg/dL）', '**+20**', '**+24**', '**+22**', '−2'],
             ['體重（kg）', '+0.7', '+1.4', '+1.8', '−0.1'],
             ['HbA1c 上升 >0.2 百分點', '52%', '59%', '58%', '—'],
             ['體重增加（作者定義）', '13%', '26%', '33%', '—']],
            head_h=48, row_h=36, size=13.5, head_size=13, row_fill={0: 'tealT', 1: 'tealT'})
    s.rect(rx, 394, rw, 186, fill='mist', r=14)
    s.text(rx + 20, 398, rw - 40, 178, [
        P('**時序**　停藥第 2 週，七點自我監測血糖（日平均、餐前、餐後）已上升。', after=8),
        P('**判讀**　血糖回升的幅度與體重變化不成比例，符合降糖藥效直接消退；攝食與體重的影響無法區分。', after=8),
        P('**限制**　事後分析、無續用對照、僅 4 週；納入者為完成治療且未用救援藥物者（原試驗的 68%）。', color='slate')],
        size=13.5, valign='m')
    band(s, '第 2 型糖尿病病人降階或停藥前，先安排降糖治療的接續；首月即檢視自我監測血糖。')
    D.append(s)

    # ───────────────────────── DiRECT ─────────────────────────
    s = Slide(kicker=SEC3, title='DiRECT：緩解率 46% → 36% → 13%，各時間點的分母不同', mins=1.5, section=SEC3,
              source='Lean MEJ, et al. Lancet 2018;391:541｜Lancet Diabetes Endocrinol 2019;7:344｜Lancet Diabetes Endocrinol 2024;12:233（Figure 2、Table 2）',
              notes="""
長期來看，體重維持住，糖尿病緩解是否也能維持？DiRECT 提供了五年的資料。左邊是五年延伸報告的原圖。
DiRECT 是英國基層醫療的群集隨機試驗，以全代餐低熱量飲食啟動的體重管理計畫，對照常規照護，兩組各 149 人。
第 1 年，意向治療分析的緩解率是 46% 對 4%，勝算比 19.7。第 2 年是 36% 對 3%。
第 5 年的數字要分清分母。原介入組在第 2 年後有 101 人受邀、95 人自願加入延伸追蹤，其中 85 人有第 5 年資料，緩解者 11 人，也就是 13%。若以原隨機分組、有資料者計算，是 118 人中 12 人、10%，對照組 93 人中 5 人、5%，勝算比 2.0，信賴區間 0.6 到 7.5，已跨過 1。
右下的表更有意思：只看減重維持超過 10 公斤的人，緩解比例在第 1、2 年是 75% 與 78%，第 3 年降到 44%，第 4、5 年只剩 17% 與 14%。也就是說，即使體重維持住，緩解仍隨病程而減少。
體重方面，依五年報告的 Table 2，兩組的差距由第 1 年的 9.0 公斤縮小到第 5 年的 1.1 公斤，不再顯著；但第 5 年時介入組仍有較多人不需使用降糖藥，32% 對 13%。
限制是延伸追蹤為自願參加，而且對照組在第 2 年後也獲得減重建議，會稀釋組間差。""")
    ev_tag(s, 'rct', '群集隨機＋延伸追蹤')
    figure(s, MX, TOP, 600, 356, 'direct5y-fig2.png',
           '原圖：Lean MEJ 2024, Lancet Diabetes Endocrinol, Fig. 2｜CC BY 4.0，未修改',
           alt='DiRECT 五年延伸：各組歷年的體重、HbA1c、緩解比例與降糖藥使用')
    s.table(MX, 494, [180, 84, 84, 84, 84, 84], ['減重 >10 kg', '1 年', '2 年', '3 年', '4 年', '5 年'],
            [['介入組人數', '61', '36', '25', '18', '21'],
             ['其中仍緩解', '**75%**', '**78%**', '**44%**', '**17%**', '**14%**']],
            head_h=28, row_h=30, size=13.5, head_size=13, head_fill='teal')
    rx, rw = 676, 548
    s.table(rx, TOP, [150, 100, 90, 208], ['緩解率', '介入組', '對照組', '效果量（95% CI）'],
            [['第 1 年\nITT', '**46%**\n68/149', '4%\n6/149', 'OR 19.7（7.8–49.8）'],
             ['第 2 年\nITT', '**36%**\n53/149', '3%\n5/149', 'aOR 25.8（8.3–80.8）'],
             ['第 5 年\n原隨機分組', '**10%**\n12/118', '5%\n5/93', 'OR 2.0（0.6–7.5）'],
             ['第 5 年\n延伸追蹤組', '**13%**\n11/85', '—', '—']],
            head_h=32, row_h=47, size=13.5, head_size=13, row_fill={3: 'tealT'})
    s.rect(rx, 360, rw, 116, fill='mist', r=12)
    s.text(rx + 16, 360, rw - 32, 116, [
        P('**體重**（介入｜對照）：第 1 年 −10.0｜−1.0 kg，第 2 年 −7.6｜−2.3 kg，第 5 年 −5.6｜−4.6 kg；第 5 年組間差 −1.1 kg（95% CI −2.8 至 0.6）', after=5),
        P('**第 5 年未使用降糖藥**：32% vs 13%；OR 3.0（1.5–6.2）')], size=12.5, valign='m')
    s.rect(rx, 488, rw, 94, fill='amberT', r=12)
    s.text(rx + 16, 488, rw - 32, 94,
           '延伸追蹤為自願參加：101 人受邀、95 人加入、85 人有第 5 年資料；原對照組於第 2 年後亦獲減重建議。各時間點的分母不同，不能直接相減。',
           size=12.5, valign='m')
    band(s, '即使維持減重 >10 kg，緩解比例仍自第 3 年起下降：緩解之後仍須持續監測血糖。')
    D.append(s)

    # ───────────────────────── F 組：Look AHEAD ─────────────────────────
    s = Slide(kicker=SEC3, title='F 組｜Look AHEAD：維持減重者的 HbA1c 仍逐年上升', mins=1.2, section=SEC3,
              source='Look AHEAD Research Group. Obesity 2014;22:5–13（八年體重）｜Wing RR, et al. Diabetes Care 2016;39:1345–55（Table 3–5；依已報告數值重繪）',
              notes="""
F 組的另一個試驗是 Look AHEAD，對象是 5,145 位過重或肥胖的第 2 型糖尿病成人，比較強化生活型態介入與糖尿病支持與教育。
左表是第 8 年的體重：介入組減重 4.7%，對照組 2.1%；減重至少 5% 者為 50.3% 對 35.7%，至少 10% 者為 26.9% 對 17.2%。也就是在持續的介入之下，約半數的人八年後仍維持具臨床意義的減重。
右圖是依報告數值重繪的事後分析。作者把介入組 1,428 人依第 1 年與第 4 年的體重變化分成六種型態，橫軸是第 1 到第 4 年 HbA1c 的變化。
先看上面三列，也就是體重維持在同一級距的人。即使是大幅減重 8% 到 20% 並且維持的人，HbA1c 在三年間仍上升 0.18 個百分點；中度減重並維持者上升 0.44。最右欄是第 4 年相對基線的變化：只有大幅減重並維持的一組仍明顯低於基線，負 0.57。
下面三列是體重回升的型態，HbA1c 上升 0.5 到 0.67 個百分點。
這是依隨機後的體重型態分組，不是隨機比較，各組的基線年齡、HbA1c 與胰島素使用比例也不同，分析雖已校正用藥，仍可能有殘餘干擾。
結論是：體重維持、降糖藥效與糖尿病緩解是三個不同的結局。體重穩定而 HbA1c 上升時，應回頭檢視病程與降糖治療，而不是歸因於病人的飲食。""")
    ev_tag(s, 'posthoc', '隨機試驗介入組的事後分析')
    lw = 400
    s.text(MX, TOP - 2, lw, 22, 'Look AHEAD 第 8 年體重（5,145 人）', size=13.5, color='slate', bold=True)
    s.table(MX, 156, [150, 125, 125], ['第 8 年', '強化生活\n型態介入', '糖尿病支持\n與教育'],
            [['體重變化', '**−4.7%**', '−2.1%'],
             ['減重 ≥5%', '**50.3%**', '35.7%'],
             ['減重 ≥10%', '**26.9%**', '17.2%']],
            head_h=52, row_h=40, size=14.5, head_size=13.5)
    card(s, MX, 346, lw, 236, head='事後分析的判讀限制', head_size=16.5, body_size=14, pad=18, gap=8, body=[
        B('依第 1、4 年的體重變化型態分組，並非隨機比較', after=7),
        B('六組的基線年齡、HbA1c 與胰島素使用比例不同', after=7),
        B('已校正基線差異與用藥，仍可能有殘餘干擾')])
    fx, fw_ = 480, 656
    s.text(fx, TOP - 2, 744, 22, '介入組 1,428 人：HbA1c 的變化（百分點；平均值與 95% CI）', size=13.5, color='slate', bold=True)
    frows = [
        ('體重維持於同一級距（第 1、4 年）', None, 0, 0, 'deep'),
        ('未減重（±3%）｜158 人', 0.38, 0.19, 0.57, 'slate', '+0.38（0.19–0.57）'),
        ('中度減重 3–8%｜204 人', 0.44, 0.27, 0.61, 'amber', '+0.44（0.27–0.61）'),
        ('大幅減重 8–20%｜251 人', 0.18, 0.03, 0.33, 'teal', '+0.18（0.03–0.33）'),
        ('第 1 年減重、第 4 年回升', None, 0, 0, 'deep'),
        ('中度減重後完全回升｜289 人', 0.63, 0.49, 0.77, 'coral', '+0.63（0.49–0.77）'),
        ('大幅減重後完全回升｜210 人', 0.67, 0.50, 0.84, 'coral', '+0.67（0.50–0.84）'),
        ('大幅減重後部分回升｜316 人', 0.50, 0.37, 0.64, 'coral', '+0.50（0.37–0.64）'),
    ]
    fy = 156
    forest(s, fx, fy, fw_, frows, xr=(-0.1, 0.9), ticks=[0, 0.2, 0.4, 0.6, 0.8], label_w=256, val_w=190,
           row_h=38, head=('體重型態｜人數', '第 4 年 − 第 1 年', '估計值（95% CI）'), fmt='{:+.2f}')
    vs_base = [None, '+0.08', '−0.08', '**−0.57**', None, '+0.09', '−0.14', '−0.32']
    s.text(fx + fw_, fy, 88, 22, '相對基線', size=12, color='slate', bold=True, align='c')
    for i, v in enumerate(vs_base):
        if v:
            s.text(fx + fw_, fy + 26 + i * 38, 88, 38, v, size=13.5, align='c', valign='m',
                   color='teal' if '**' in v else 'ink')
    s.rect(fx, 522, 744, 60, fill='tealT', r=10)
    s.text(fx + 16, 522, 712, 60,
           '六種型態的 HbA1c 於第 1 至 4 年間均上升；第 4 年仍低於基線者限於第 1 年大幅減重的三種型態，以持續維持者最多（−0.57，95% CI −0.69 至 −0.45）。',
           size=13.5, valign='m')
    band(s, '體重維持、降糖藥效與糖尿病緩解是三個不同的結局；體重穩定而 HbA1c 上升時，應檢視病程與降糖治療。', size=16)
    D.append(s)

    # ───────────────────────── 該藥物仍承擔哪些適應症 ─────────────────────────
    s = Slide(kicker=SEC3, title='降階治療前先確認：該藥物仍承擔哪些適應症', mins=1.3, section=SEC3,
              source='Ceriello A, et al. Lancet Reg Health Eur 2026;101881（Figure 2）｜Gasoyan H, et al. eClinicalMedicine 2026｜ADA Obesity Association 2026',
              notes="""
因此在第 2 型糖尿病病人，降階之前要先確認：這個藥物目前還承擔哪些適應症。
上方是今年發表的義大利世代研究原圖。資料來自 301 個糖尿病門診、80,302 位沒有心血管疾病而開始使用 GLP-1 受體促效劑的第 2 型糖尿病病人；中斷的定義是連續兩次以上回診沒有該類藥物的處方，停藥的原因並沒有記錄。傾向分數配對後兩組各 28,713 人。為了避免不死時間偏差，分析以人時計算：後來中斷的病人，在中斷之前的追蹤時間計入持續用藥組，所以原圖下方的風險人數並不是各 28,713 人。
主要終點是非致命心肌梗塞、非致命腦中風與全因死亡的複合終點：中斷期間每 100 人年 3.94 件，持續用藥期間 1.96 件，風險比 2.03。全因死亡的風險比是 4.81。依 BMI 分層，小於 30 者風險比 1.61，30 以上者 2.27。
判讀要謹慎。死亡的風險比遠大於複合終點，作者自己也指出，這個幅度無法僅以停藥解釋；因衰弱、惡性腫瘤等重大共病而停藥，本身就伴隨較高的風險，殘餘干擾與反向因果都不能排除。這個研究分析的是原因不明的中斷，不是有計畫的降量。Cleveland Clinic 的目標試驗模擬則提供血糖的資料：第 2 型糖尿病病人依實際治療分析，一年的 HbA1c 在續用者下降 1.32 個百分點，中斷者下降 0.48。
這些資料不能證明停藥導致事件，但足以提醒我們依下方三個問題的順序思考：第一，它是否為目前主要的降糖藥，降階後由什麼治療接續；第二，是否有心血管或腎臟等其他適應症，這些適應症的治療依各自的證據決定；第三，才是體重。""")
    ev_tag(s, 'obs', '傾向分數配對世代')
    figure(s, MX, TOP, 780, 264, 'ceriello-fig2.png',
           '原圖：Ceriello A, et al. Lancet Reg Health Eur 2026;101881, Figure 2。CC BY 4.0 授權，未修改',
           alt='義大利世代：持續與中斷 GLP-1 受體促效劑兩組的主要複合終點與全因死亡累積發生率')
    s.rect(MX, 398, 780, 58, fill='amberT', r=10)
    s.text(MX + 16, 398, 748, 58,
           '判讀限制：死亡的風險比（4.81）遠大於複合終點，作者指出此幅度無法僅以停藥解釋；因病情惡化或衰弱而停藥的反向因果與殘餘干擾不能排除。',
           size=13, valign='m')
    kv_table(s, 856, TOP, 368, [
        ('族群', '義大利 301 個門診；無心血管疾病的第 2 型糖尿病 80,302 人，配對後各 28,713 人'),
        ('中斷定義', '連續 ≥2 次回診無處方；原因未記錄'),
        ('主要終點', '每 100 人年 3.94 vs 1.96；HR 2.03（1.92–2.14）'),
        ('全因死亡', 'HR 4.81（4.39–5.26）'),
        ('BMI', '<30：HR 1.61；≥30：HR 2.27'),
    ], kw=84, row_h=34, size=13, head='研究摘要')
    qs3 = [('血糖', '是否為目前主要的降糖藥？降階後由何種治療接續？'),
           ('其他適應症', '心血管、腎臟等適應症依各自的證據決定，不隨體重達標而減藥。'),
           ('體重', '前兩項確認後，再討論降量、轉換或停藥。')]
    for i, (h_, b_) in enumerate(qs3):
        card(s, MX + i * (tw + 20), 466, tw, 116, head=h_, body=b_, num=i + 1, head_size=16.5, body_size=13.5,
             pad=16, gap=4)
    band(s, '第 2 型糖尿病或另有適應症者，不宜僅因體重達標而降階；觀察性關聯不能證明因果，但提示應審慎。', size=16.5)
    D.append(s)


    # ═════════════════════ 第四段：代謝變化的指標與時序 ═════════════════════
    D.append(divider('四', '體重維持與復胖期間的代謝變化',
                     '指標、時序與臨床意義：四種情境、十個指標領域、三個時鐘；哪些改善先消退、哪些被保留，以及現有資料還不能回答的問題', """
第四段換一個角度：不問體重回升多少，而是問代謝上的改善保住了多少、哪些指標先被量到變化，以及這些觀察能推論到什麼程度。""", SECM))

    # ───────────────────────── 四種情境 ─────────────────────────
    s = Slide(kicker=SECM, title='由體重維持到代謝健康維持：先區分四種情境', mins=1.3, section=SECM,
              source='STEP 5｜SURMOUNT-MAINTAIN（Lancet 2026；ESC 2026 事後分析）｜SURPASS-1 停藥追蹤｜STEP 1 延伸｜SURMOUNT-4 事後分析；出處見後續各張',
              notes="""
先把情境分清楚，因為四種情境要回答的問題不同，可用的證據也不同。
第一種，持續原治療、體重進入平台。問題是不再繼續減重時，健康效益是否仍在。STEP 5 提供兩年的持續治療資料；平台本身不能當作藥物失效。
第二種，降低劑量後體重穩定或部分回升。SURMOUNT-MAINTAIN 以隨機分派比較續用、降量與停藥三種策略，作者稱就其所知是第一個這樣的試驗；歐洲心臟學會年會另有 5 毫克組的事後分析。
第三種，完全停藥、但體重還沒有明顯回升。這時要問的是，直接藥效消退是否已經影響血糖或血壓。SURPASS-1 的四週停藥追蹤最適合回答早期血糖的問題，但族群是第 2 型糖尿病，不能直接外推。
第四種，停藥後明顯回升。STEP 1 延伸與 SURMOUNT-4 事後分析可以看到回升幅度與代謝指標的關聯，但單靠體重分層不能拆解因果。
另外，「代謝變化」有兩種意思：一是血糖、血壓、血脂這些心代謝指標，二是能量消耗與底物氧化。血糖變差並不等於靜息能量消耗下降，兩者要分開討論。
進入維持期時，先與病人約定最希望守住的健康目標，再決定調整治療後要提早追蹤哪些指標。""")
    ev_tag(s, 'review', '依情境選擇證據')
    s.table(MX, TOP, [300, 350, 518], ['情境', '要回答的問題', '可用的證據與限制'],
            [['**持續原治療，體重進入平台**', '不再繼續減重時，是否仍保有健康效益？',
              'STEP 5：持續治療 104 週，約第 60 週後持平。平台本身不等於藥物失效'],
             ['**降低劑量，體重穩定或部分回升**', '較低劑量能保留哪些代謝成果？',
              'SURMOUNT-MAINTAIN：三種隨機分派策略。ESC 2026 的 5 mg 組事後分析依體重結果分層'],
             ['**完全停藥，體重尚未明顯回升**', '直接藥效消退是否已影響血糖或血壓？',
              'SURPASS-1 停藥 4 週追蹤：最適合觀察早期血糖。族群為第 2 型糖尿病，不能直接外推'],
             ['**停藥後明顯回升**', '代謝改善消退多少、哪些仍保留？',
              'STEP 1 延伸、SURMOUNT-4 事後分析：可見關聯。單靠體重分層不能拆解因果']],
            head_h=38, row_h=70, size=14.5, head_size=14, align=['l', 'l', 'l'], col_fill={0: 'tealT'})
    bx_w = (CW - 20) / 2
    s.rect(MX, 462, bx_w, 120, fill='mist', r=12)
    s.text(MX + 20, 462, bx_w - 40, 120, [
        P('**「代謝變化」的兩種意義**', color='deep', after=4),
        P('心代謝指標：血糖、HbA1c、血壓、血脂、發炎標記。', after=2),
        P('能量代謝：能量消耗、底物氧化與適應性產熱。血糖變差並不等於靜息能量消耗下降。')],
        size=14, valign='m')
    s.rect(MX + bx_w + 20, 462, bx_w, 120, fill='mist', r=12)
    s.text(MX + bx_w + 40, 462, bx_w - 40, 120, [
        P('**本段要回答的三個問題**', color='deep', after=4),
        P('1　哪些指標最早被量到變化？先量到是否代表先發生？', after=2),
        P('2　回升幅度與代謝效益的消退是否成比例？', after=2),
        P('3　降量相對於撤藥，能保留多少代謝效益？')],
        size=14, valign='m')
    band(s, '維持期先約定最希望守住的健康目標，再決定調整治療後提早追蹤哪些指標。')
    D.append(s)

    # ───────────────────────── 指標架構 ─────────────────────────
    s = Slide(kicker=SECM, title='十個指標領域：優先指標與判讀重點', mins=1.2, section=SECM,
              source='整理自本專案 metabolic-trajectories.zh-TW.md 第 2 節；HbA1c 的反映時間見 NIDDK, The A1C Test & Diabetes',
              notes="""
這張表是閱讀文獻與設計追蹤時的架構，共十個領域。它不代表每一項都已經有 GLP-1 受體促效劑停藥後的連續人體資料。
我只強調四個判讀重點。
第一，體重要分清楚三種量尺：公斤、相對撤藥時體重的百分比，以及原減重量的回升比例。
第二，血糖與 HbA1c 的時間尺度不同。HbA1c 約反映前三個月，近期血糖的權重較高，所以早期變化要看空腹或餐後血糖。
第三，空腹胰島素與 HOMA 這類替代指標不等同 clamp；血壓與心率也要分開判讀，後面會看到兩者方向相反的例子。
第四，C 反應蛋白是全身性標記，不等同脂肪組織發炎；DXA 的瘦體組織也不等同骨骼肌量或肌力。
臨床上不需要每位病人都做研究型檢驗。重點是依病人的共病，事先決定要追蹤哪幾項。""")
    ev_tag(s, 'review', '閱讀與研究架構')
    s.table(MX, TOP, [148, 286, 292, 442], ['領域', '優先指標', '維持或回升時的問題', '判讀重點'],
            [['**體重與腹部脂肪**', '體重、腰圍、原減重量的回升比例', '體重穩定時，腰圍是否也穩定？', '公斤、相對撤藥時體重的百分比、原減重量的回升比例須分開報告'],
             ['**血糖**', '空腹與餐後血糖（SMBG）；必要時 CGM', '血糖惡化能否在明顯回升前被發現？', '直接降糖作用、攝食改變與胰島素阻抗都可能參與'],
             ['**HbA1c**', '絕對值與百分點變化', '近期的血糖升高是否尚未完全反映？', '約反映前三個月，近期血糖權重較高；並非三個月內完全不變'],
             ['**胰島素敏感性**', '空腹胰島素、HOMA2-IR；研究用 clamp', '相同體重者的胰島素敏感性是否不同？', '空腹替代指標不等同 clamp；分泌能力與用藥會影響結果'],
             ['**血壓與心率**', '居家與診間血壓；研究用 ABPM、脈搏', '血壓回升是否與體重回升幅度一致？', '記錄降壓藥、鈉攝取與測量條件；血壓與心率須分開判讀'],
             ['**血脂**', 'TG、LDL-C、非 HDL-C、HDL-C；必要時 ApoB', '哪些脂質的變化最貼近體重回升？', '各項方向不一，不宜合併描述；記錄空腹條件與 statin 調整'],
             ['**發炎**', 'hsCRP；研究用 IL-6、TNF-α、adiponectin', '發炎回升是否先於代謝惡化？', 'CRP 是全身性標記，不等同脂肪組織發炎；未證明為中介'],
             ['**體組成與功能**', 'DXA 脂肪量與瘦體組織、握力、椅子起立', '回升的是脂肪、瘦體組織或水分？', '體重相同不保證體組成相同；DXA 瘦體組織不等同肌肉量或肌力'],
             ['**肝腎與共病**', 'ALT、肝脂肪量；UACR、eGFR（依適應症）', 'MASLD 或腎臟病是否隨維持策略改變？', '屬延伸追蹤領域；不能由體重或 HbA1c 曲線推定器官效益'],
             ['**食慾與能量平衡**', '飢餓與渴求量表、攝食、活動、REE', '回升的驅動因素在減重後是否持續？', '實測的能量消耗與預測公式須區分']],
            head_h=32, row_h=46, size=12, head_size=12.5, align=['l', 'l', 'l', 'l'], col_fill={0: 'tealT'})
    s.text(MX, 640, CW, 24, '此表為閱讀與研究架構，不代表各指標均已有 GLP-1 RA 停藥後的連續人體資料；研究型檢驗並非每位病人都需要。',
           size=12, color='slate', valign='m')
    D.append(s)

    # ───────────────────────── 時間點 ─────────────────────────
    s = Slide(kicker=SECM, title='撤藥後各項指標：可由試驗支持的時間點', mins=1.8, section=SECM,
              source='Rosenstock J, DOM 2024;26:396–9｜Wilding JPH, DOM 2022;24:1553–64, Figure 2｜Horn DB, JAMA Intern Med 2026;186:157–67, Figure 1–3',
              notes="""
接著看時序。這張表只列出試驗實際量到的時間點，並把觀察與推論分開。
停藥兩週：SURPASS-1 的第 2 型糖尿病受試者，七點自我監測血糖的日平均、餐前與餐後平均都已上升。
停藥四週：同一研究中，原本使用 5、10、15 毫克的三組，空腹血糖分別上升 20、24、22 毫克每分升，HbA1c 上升 0.2 到 0.3 個百分點，體重只增加 0.7 到 1.8 公斤。血糖的變化出現在體重僅部分回升的時候，但不能說完全沒有體重效應。這個分析只含 323 位完成者，也沒有持續用藥的同期對照。
同樣是四週，SURMOUNT-4 沒有糖尿病的受試者，依一年後回升程度分成的四組，體重與收縮壓的平均曲線都已上行。兩者在同一次訪視量到，無從排列先後。
第 7 與 12 週：STEP 1 延伸中，第 7 週的 C 反應蛋白、HbA1c 與收縮壓都高於停藥時；第 7 到 12 週 C 反應蛋白略為回落，HbA1c 與收縮壓繼續上升。
第 16 週是 SURMOUNT-4 撤藥後第一個血糖檢驗點，四組的 HbA1c 與空腹血糖都高於撤藥時。
到第 52 週，可以比較各項效益保留與消退的程度；但年末資料不能重建逐週的順序，也不能把不同試驗接成同一條曲線。
現有資料最支持的是：早期血糖可能已經改變。完整的跨指標先後順序，仍待密集追蹤的研究。""")
    ev_tag(s, 'mix', '跨試驗整理，族群不同')
    s.table(MX, TOP, [120, 240, 430, 378], ['停藥後', '來源與族群', '實際觀察', '可以與不可以推論'],
            [['**2 週**', 'SURPASS-1\n第 2 型糖尿病；323 位完成者', '七點自我監測血糖的日平均、餐前與餐後平均已上升',
              '支持早期監測血糖；不代表所有病人在固定某日開始惡化'],
             ['**4 週**', 'SURPASS-1\n第 2 型糖尿病；5｜10｜15 mg 組', '空腹血糖 +20｜+24｜+22 mg/dL；HbA1c +0.2｜+0.3｜+0.2 百分點；體重 +0.7｜+1.4｜+1.8 kg',
              '血糖變化出現時體重僅部分回升；不能宣稱完全沒有體重效應'],
             ['**4 週**', 'SURMOUNT-4 事後分析\n無糖尿病', '依一年後回升程度分成的四組，體重與收縮壓的平均曲線均已上行',
              '同一次訪視同時量到，無從排列體重與血壓的先後'],
             ['**7、12 週**', 'STEP 1 延伸\n無糖尿病', '第 7 週 CRP、HbA1c、收縮壓均高於停藥時；第 7→12 週 CRP 略回落，另兩項續升',
              '組平均走勢，各時點受測者不同；不足以判定何者驅動何者'],
             ['**16 週**', 'SURMOUNT-4 事後分析\n無糖尿病', '撤藥後第一個血糖檢驗點：四組的 HbA1c 與空腹血糖均高於撤藥時',
              '血壓較早就有量測點；訪視間隔容許不同的生理先後順序'],
             ['**52 週**', 'STEP 1 延伸\nSURMOUNT-4', '可比較各項代謝效益保留與消退的程度',
              '不能重建逐週順序，也不能把跨試驗結果接成同一條曲線']],
            head_h=36, row_h=69, size=13.5, head_size=13, align=['c', 'l', 'l', 'l'], row_fill={0: 'indigoT', 1: 'indigoT'})
    band(s, '現有資料最支持「早期血糖可能已改變」；完整的跨指標先後順序仍待密集追蹤，不宜畫成固定的因果鏈。', size=16)
    D.append(s)

    # ───────────────────────── 三個時鐘 ─────────────────────────
    s = Slide(kicker=SECM, title='先量到不代表先發生：生理、指標與量測三個時鐘', mins=1.4, section=SECM,
              source='訪視時點依各論文圖表：DOM 2024 Figure 1｜JAMA Intern Med 2026 Figure 1–3、eFigure 5｜DOM 2022 Figure 2',
              notes="""
為什麼不能直接把剛才的時間點排成因果順序？因為時序研究裡有三個不同的時鐘。
第一是生理時鐘：藥效、攝食、體液、脂肪量與胰島素敏感性，各自以不同的速度改變。
第二是指標時鐘：即時血糖幾天內就反映變化，HbA1c 則需要數週到數月。
第三是量測時鐘，也就是訪視時程。右圖把三個研究在撤藥後實際量測的時間點畫出來。SURMOUNT-4 的體重與血壓在第 4 週就有量測點，血糖的第一個點在第 16 週，血脂則只有第 52 週一個點。STEP 1 延伸的血壓、HbA1c 與 C 反應蛋白，在第 7、12、36、52 週同步量測。SURPASS-1 只追蹤到第 4 週。
所以，「血壓先變、血糖後變、血脂最後變」這樣的說法，有一部分只是量測時程造成的。血脂如果只在年末量測，就不能說它比較晚才改變。
要比較先後，必須在同一個試驗、同一批受試者身上，同步而密集地量測。這也是本段最後一張研究構想的出發點。""")
    ev_tag(s, 'review', '方法學')
    clocks = [('生理時鐘', '藥效、攝食、體液、脂肪量與胰島素敏感性，各自以不同的速度改變。'),
              ('指標時鐘', '即時血糖數日內反映變化；HbA1c 約反映前三個月，近期血糖的權重較高。'),
              ('量測時鐘', '訪視時程決定「第一次量到」的時間。血脂若只在年末量測，不表示血脂較晚才改變。')]
    for i, (h_, b_) in enumerate(clocks):
        card(s, MX, TOP + i * 152, 430, 140, head=h_, body=b_, num=i + 1, head_size=18.5, body_size=14.5, pad=18, gap=8)
    gx, lw_, aw_ = 516, 262, 410
    ax0 = gx + lw_
    s.text(gx, TOP - 2, 708, 22, '三個研究在撤藥後的量測時點（圓點下方為撤藥後週數）', size=13.5, color='slate', bold=True)
    groups = [('SURPASS-1｜第 2 型糖尿病（停藥於第 40 週）', 'indigo',
               [('七點自我監測血糖', [2]), ('空腹血糖、HbA1c、體重', [4])]),
              ('SURMOUNT-4 事後分析｜無糖尿病（撤藥於第 36 週）', 'coral',
               [('體重、收縮壓與舒張壓', [4, 16, 28, 40, 52]), ('HbA1c、空腹血糖', [16, 28, 40, 52]),
                ('TG、非 HDL-C、HDL-C', [52])]),
              ('STEP 1 延伸｜無糖尿病（停治於第 68 週）', 'amber',
               [('收縮壓與舒張壓', [7, 12, 36, 52]), ('HbA1c、C 反應蛋白', [7, 12, 36, 52])])]
    cy_ = 156
    for gname, gcol, grows in groups:
        s.text(gx, cy_, 708, 24, gname, size=13, color='deep', bold=True, valign='m')
        cy_ += 26
        for lab, wks in grows:
            s.rect(gx, cy_, 708, 40, fill='mist', r=6)
            s.text(gx + 12, cy_, lw_ - 16, 40, lab, size=13, valign='m')
            s.line(ax0, cy_ + 15, ax0 + aw_, cy_ + 15, color='line', w=1.2)
            for wk in wks:
                wx = ax0 + wk / 52 * aw_
                s.oval(wx - 7, cy_ + 8, 14, 14, fill=gcol)
                s.text(wx - 16, cy_ + 22, 32, 16, str(wk), size=10.5, color='slate', align='c', valign='m')
            cy_ += 44
        cy_ += 4
    s.text(ax0 - 20, cy_ - 2, 40, 16, '0', size=10.5, color='slate', align='c')
    s.text(ax0 + aw_ - 30, cy_ - 2, 60, 16, '52 週', size=10.5, color='slate', align='c')
    s.text(ax0 + 60, cy_ - 2, aw_ - 120, 16, '撤藥後週數', size=10.5, color='slate', align='c')
    band(s, '「第一次量到」的時間由訪視時程決定；要比較先後，須在同一試驗、同一批受試者同步而密集地量測。', size=16)
    D.append(s)

    # ───────────────────────── STEP 1 延伸：各指標的恢復程度 ─────────────────────────
    s = Slide(kicker=SECM, title='STEP 1 延伸：同一群人，各項指標的恢復程度並不同步', mins=1.8, section=SECM,
              source='Wilding JPH, et al. Diabetes Obes Metab 2022;24:1553–64；Figure 2A–D、Table 2 及註腳、Methods 2.2。各指標與時點的受測人數不同（約 193–228 人）',
              notes="""
第一個例子是 STEP 1 延伸追蹤，可以看到同一群人的不同指標並不同步。左邊是論文原圖，右表是 semaglutide 組在治療前、第 68 週停治時與第 120 週的觀察值。
體重由 105.6 公斤降到 87.5，一年後回到 99.0。收縮壓由 129 降到 121，再回到 131；HbA1c 由 5.7% 降到 5.2%，再回到 5.6%。這兩項接近治療前。
C 反應蛋白由 2.95 降到 1.28，一年後是 1.83，仍保留部分改善。血脂則各不相同：三酸甘油酯由 131 降到 96，再回到 122；LDL 膽固醇與 HDL 膽固醇在停治後幾乎沒有變化。
原圖最有辨識力的一段，是停治後第 7 到 12 週：C 反應蛋白的平均值略為回落，收縮壓與 HbA1c 卻繼續上升。如果只看年末三項都比停治時高，就主張發炎先行，會漏掉中間這一段。
判讀上有三項限制。第一，這是描述性的組平均，各時點的受測人數不同，並不是固定的配對樣本。第二，安慰劑組同期的收縮壓也由 128 升到 132；兩組同時結束了結構化的生活型態介入。第三，治療期與延伸期的空腹要求不同，作者因此沒有報告游離脂肪酸；空腹條件對三酸甘油酯的影響無法量化。
這些殘留的改善能否持久，研究也沒有回答。""")
    ev_tag(s, 'ext', '描述性數值，無續用對照')
    figure(s, MX, TOP, 548, 452, 'step1ext-fig2.png', '原圖：Wilding JPH, et al. DOM 2022, Figure 2｜CC BY，未修改',
           alt='STEP 1 延伸追蹤：兩組第 0 到 120 週的收縮壓、舒張壓、C 反應蛋白與 HbA1c')
    rx, rw = 624, 600
    s.text(rx, TOP - 2, rw, 22, 'semaglutide 組的觀察值；第 68 週停治（血脂與 CRP 為幾何平均）', size=13, color='slate', bold=True)
    s.table(rx, 152, [216, 128, 128, 128], ['指標', '治療前', '第 68 週', '第 120 週'],
            [['體重（kg）', '105.6', '87.5', '99.0'],
             ['收縮壓（mmHg）', '129', '**121**', '**131**'],
             ['舒張壓（mmHg）', '81', '78', '82'],
             ['HbA1c（%）', '5.7', '**5.2**', '**5.6**'],
             ['TG（mg/dL）', '131.1', '95.7', '122.4'],
             ['LDL-C（mg/dL）', '113.4', '108.2', '108.5'],
             ['HDL-C（mg/dL）', '49.3', '52.8', '53.1'],
             ['CRP（mg/L）', '2.95', '**1.28**', '**1.83**']],
            head_h=34, row_h=30, size=13.5, head_size=13, row_fill={7: 'amberT'})
    s.rect(rx, 438, rw, 144, fill='mist', r=12)
    s.text(rx + 18, 438, rw - 36, 144, [
        P('**停治後第 7→12 週**（由圖判讀）：CRP 平均略回落，HbA1c 與收縮壓續升。', after=4),
        P('**安慰劑組**的收縮壓同期亦由 128 升至 132 mmHg；兩組同時結束生活型態介入。', after=4),
        P('**空腹條件**在治療期與延伸期不同；對 TG 的影響無法量化。')],
        size=12.5, valign='m')
    band(s, '收縮壓與 HbA1c 接近治療前，CRP 仍保留部分改善，LDL-C 與 HDL-C 未見同樣的反彈；殘留改善能否持久未知。', size=15.5)
    D.append(s)

    # ───────────────────────── SURMOUNT-4 事後分析：分層表 ─────────────────────────
    s = Slide(kicker=SECM, title='SURMOUNT-4 事後分析：回升程度與代謝效益的消退', mins=2.0, section=SECM,
              source='Horn DB, et al. JAMA Intern Med 2026;186:157–67；Table 2（最小平方平均值與 95% CI）、Figure 1A、Supplement 2 eTable 1',
              notes="""
第二個例子是 SURMOUNT-4 撤藥組的事後分析，回答的問題是：回升得少，代謝效益是否就保得住？
作者納入導入期減重至少 10%、之後被分派撤藥的 308 人，依一年後回升量占原減重量的比例分成四組。要注意分母：第 88 週有實測體重的是 266 人，其餘經填補後才分組。回升比例的分母是原減重量；例如 100 公斤減到 80 公斤、再回到 85 公斤，是回升了原減重量的 25%，相對撤藥時的體重則是增加 6.25%。
看右表。回升不到 25% 的一組，體重一年間增加 3.2%，腰圍沒有顯著變化；但收縮壓上升 6.8 毫米汞柱，95% 信賴區間 3.9 到 9.7；HbA1c 上升 0.14 個百分點，空腹血糖上升 3.8。
腰圍與非 HDL 膽固醇呈現梯度：回升越多，變化越大。三酸甘油酯在回升較多的兩組明顯上升，但第三組的點估計高於第四組，不是單調的梯度。HDL 膽固醇則四組都上升，回升最少的一組升得最多。
判讀上，小於 25% 並不等於體重沒有變；這個分組也不能用來計算與體重無關的純粹藥效。25% 是分析的切點，不是經過驗證的個人閾值。
另外，SURMOUNT-4 在第 36 週隨機時並未要求體重達到平台，續用組之後又減了 5.5%。也就是說，同樣是還沒回到原體重，有人仍在減重，有人剛開始增重。依一年後的結果挑出「回升少的人」，也會選入用藥反應、行為與生理條件不同的人。""")
    ev_tag(s, 'posthoc', '依隨機後結果分組')
    figure(s, MX, TOP, 420, 276, 'jamaim-weight.png', '原圖：Horn DB 2026, Fig. 1A｜CC BY-NC-ND，未修改',
           alt='依回升比例分組的體重變化百分比，第 36 到 88 週')
    s.rect(MX, 416, 420, 166, fill='mist', r=12)
    s.text(MX + 16, 416, 388, 166, [
        P('**分析族群**：導入期減重 ≥10%、分派至撤藥的 308 人；第 88 週有實測體重者 266 人，其餘經填補後分組。', after=5),
        P('**分母是原減重量**：100 kg 減至 80 kg、再回到 85 kg，為回升原減重量的 25%，相對撤藥時體重為 +6.25%。')],
        size=12.5, valign='m')
    s.table(496, TOP, [196, 133, 133, 133, 133],
            ['第 36→88 週變化', '<25%｜54 人', '25–<50%｜77 人', '50–<75%｜103 人', '≥75%｜74 人'],
            [['體重（%）', '+3.2\n1.8 至 4.6', '+11.7\n10.5 至 12.9', '+18.5\n17.1 至 19.9', '+22.9\n20.9 至 24.9'],
             ['腰圍（cm）', '+0.8\n−1.0 至 2.6', '+5.4\n4.0 至 6.8', '+10.1\n8.9 至 11.3', '+14.7\n12.7 至 16.7'],
             ['收縮壓（mmHg）', '**+6.8**\n3.9 至 9.7', '+7.3\n4.8 至 9.8', '+9.6\n7.1 至 12.1', '+10.4\n8.0 至 12.8'],
             ['HbA1c（百分點）', '**+0.14**\n0.06 至 0.22', '+0.15\n0.09 至 0.21', '+0.27\n0.21 至 0.33', '+0.35\n0.29 至 0.41'],
             ['空腹血糖（mg/dL）', '**+3.8**\n1.6 至 6.0', '+6.9\n5.1 至 8.7', '+9.2\n7.0 至 11.4', '+9.0\n7.0 至 11.0'],
             ['三酸甘油酯（%）', '+5.5\n−6.7 至 17.7', '+5.3\n−2.7 至 13.3', '+29.6\n20.2 至 39.0', '+18.9\n8.7 至 29.1'],
             ['非 HDL-C（%）', '−0.4\n−7.3 至 6.5', '+1.6\n−2.3 至 5.5', '+8.4\n3.9 至 12.9', '+10.8\n5.3 至 16.3'],
             ['HDL-C（%）', '+19.7\n13.8 至 25.6', '+16.7\n12.6 至 20.8', '+13.6\n9.7 至 17.5', '+13.4\n9.3 至 17.5']],
            head_h=38, row_h=50, size=13.5, head_size=12.5, col_fill={1: 'tealT'})
    band(s, '回升最少的一組，收縮壓、HbA1c 與空腹血糖亦已上升；<25% 不等於體重未變，25% 也不是經驗證的個人閾值。', size=15.5)
    D.append(s)

    # ───────────────────────── SURMOUNT-4 事後分析：原圖 ─────────────────────────
    s = Slide(kicker=SECM, title='SURMOUNT-4 分層曲線：收縮壓 4 週已上行，HbA1c 先升後回落', mins=1.5, section=SECM,
              source='Horn DB, et al. JAMA Intern Med 2026;186:157–67；Figure 2A、Figure 3A–B、Limitations。圖下方的受測人數隨訪視減少',
              notes="""
這兩張是同一篇論文的原圖，可以看到年末數字看不到的軌跡。
左邊是收縮壓。撤藥後第一次訪視，也就是第 40 週，四組的曲線都已上行；之後各組的走勢並不平滑，回升最多的一組到第 52 週就已接近一年後的升幅。回升最少的綠色一組，一年後上升 6.8 毫米汞柱。
右邊是 HbA1c。撤藥後第一個檢驗點在第 52 週，四組都明顯高於撤藥時。到第 88 週，四組仍高於撤藥時，但升幅比第 52 週小；連回升 75% 以上的一組也有這個走勢。同一篇論文中，空腹血糖的軌跡與 HbA1c 並不完全相同。
這個轉折有兩個含意。第一，年末的 HbA1c 差異不能代表整年的血糖暴露，也量不出停藥本身的降糖代價。第二，圖下方的受測人數隨訪視減少，個人是否也經歷同樣的轉折，需要配對資料才能確認。
早期的血糖回升與直接降糖作用消退相容；但目前無法由這個分組排除攝食、體重或胰島素敏感性的貢獻。
臨床上的結論仍然相同：追蹤不能只看體重。""")
    ev_tag(s, 'posthoc', '依隨機後結果分組')
    fw2 = (CW - 20) / 2
    figure(s, MX, TOP, fw2, 316, 'jamaim-sbp.png', '原圖：Horn DB, et al. JAMA Intern Med 2026, Figure 2A｜CC BY-NC-ND，未修改',
           alt='依回升比例分組的收縮壓變化，第 36 到 88 週')
    figure(s, MX + fw2 + 20, TOP, fw2, 316, 'jamaim-hba1c.png', '原圖：Horn DB, et al. JAMA Intern Med 2026, Figure 3A｜CC BY-NC-ND，未修改',
           alt='依回升比例分組的 HbA1c 變化，第 36 到 88 週')
    reads = [('收縮壓：撤藥後 4 週已上行', '第一次訪視（第 40 週）四組均上升；一年後 +6.8 至 +10.4 mmHg。'),
             ('HbA1c：第 52 週高於第 88 週', '四組在第 88 週仍高於撤藥時，但升幅小於第 52 週；回升 ≥75% 組亦然。'),
             ('判讀限制', '依一年後結果分組會選入條件不同的人；年末差異不能代表整年的血糖暴露。')]
    for i, (h_, b_) in enumerate(reads):
        card(s, MX + i * (tw + 20), 456, tw, 126, head=h_, body=b_, head_size=15.5, body_size=13.5, pad=16, gap=6)
    band(s, '血壓與血糖的第一個量測點不同，不能據此排列先後；年末的 HbA1c 差異也量不出停藥本身的降糖代價。', size=16)
    D.append(s)

    # ───────────────────────── 各指標未必同向 ─────────────────────────
    s = Slide(kicker=SECM, title='各指標未必同向：脈搏下降、HDL-C 上升，血脂缺少中間量測點', mins=1.6, section=SECM,
              source='Aronne LJ, JAMA 2024；Supplement 2 eTable 3、7｜Horn DB, JAMA Intern Med 2026；Table 2、eFigure 5｜Wilding JPH, DOM 2022；Table 2',
              notes="""
體重回升是否帶動所有指標往同一個方向惡化？SURMOUNT-4 主試驗的隨機比較提供了反例。
第 36 到 88 週，撤藥組的收縮壓平均上升 8.4 毫米汞柱，續用組也上升 2.1；兩組的差別在升幅。但脈搏的方向相反：撤藥組每分鐘減少 5.2 次，續用組減少 2.1 次。HDL 膽固醇在兩組都上升，續用組 18.3%，撤藥組 14.6%。三酸甘油酯、非 HDL 膽固醇與 LDL 膽固醇，則是續用組下降、撤藥組上升。
所以，「體重回升帶動所有指標同向惡化」無法解釋觀察到的結果。脈搏的組間差與藥物暴露不同相容，但不能用脈搏去推算收縮壓的上升有多少來自直接藥效；HDL 膽固醇上升，也不能解讀為事件風險降低。
右邊補充兩點。STEP 1 延伸中，三酸甘油酯在停治後回升，LDL 與 HDL 膽固醇則幾乎沒有反彈。另外，SURMOUNT-4 事後分析的血脂只在第 0、24、36 與 88 週量測，撤藥後沒有中間點；兩點連成的線只能說明淨變化，不能判定血脂比血壓或血糖更晚改變。
報告或解讀時，建議把各項血脂、血壓與脈搏分開陳述，不要籠統地說「所有指標惡化」。""")
    ev_tag(s, 'rct', '次要與安全性指標，探索性')
    s.text(MX, TOP - 2, 660, 22, 'SURMOUNT-4 主試驗：第 36→88 週的變化（估計值與 95% CI）', size=13.5, color='slate', bold=True)
    s.table(MX, 152, [190, 150, 150, 170], ['指標', '續用 tirzepatide', '撤藥（安慰劑）', '續用 − 撤藥'],
            [['收縮壓（mmHg）', '+2.1\n0.9 至 3.3', '+8.4\n7.2 至 9.7', '−6.4\n−8.1 至 −4.6'],
             ['**脈搏（次/分）**', '**−2.1**\nSE 0.4', '**−5.2**\nSE 0.4', 'P<0.001\n方向與血壓相反'],
             ['**HDL-C（%）**', '**+18.3**\n16.2 至 20.4', '**+14.6**\n12.5 至 16.7', '+3.2\n0.6 至 5.8'],
             ['三酸甘油酯（%）', '−8.2\n−11.8 至 −4.7', '+15.6\n10.9 至 20.3', '−20.6\n−24.9 至 −16.0'],
             ['非 HDL-C（%）', '−4.0\n−6.1 至 −1.9', '+5.5\n3.1 至 7.9', '−9.0\n−11.9 至 −6.1'],
             ['LDL-C（%）', '−3.4\n−5.8 至 −1.0', '+3.4\n0.7 至 6.1', '−6.6\n−9.9 至 −3.2']],
            head_h=36, row_h=54, size=13.5, head_size=13, row_fill={1: 'amberT', 2: 'amberT'},
            head_fill=['deep', 'teal', 'coral', 'deep'], head_color=['white', 'white', 'white', 'white'])
    s.text(MX, 526, 660, 58, '黃底為方向與「同向惡化」不符的指標。血脂為相對變化。事後分析的四個回升分層中，脈搏均由約 78 降至 71–74 次/分，HDL-C 上升 13.4% 至 19.7%。',
           size=12.5, color='slate', valign='m')
    card_stack(s, 740, TOP, 484, 452, [
        ('血脂各項的走勢不同',
         'STEP 1 延伸（治療前 → 第 68 週 → 第 120 週）：TG 131.1 → 95.7 → 122.4 mg/dL；LDL-C 113.4 → 108.2 → 108.5；HDL-C 49.3 → 52.8 → 53.1。'),
        ('血脂的量測缺口',
         'SURMOUNT-4 事後分析的血脂只在第 0、24、36、88 週量測；兩點連線只說明淨變化，不能判定血脂較晚改變。'),
        ('判讀',
         '脈搏的組間差與藥物暴露不同相容，但不能據此推算收縮壓上升有多少來自直接藥效；HDL-C 上升不代表事件風險降低。'),
    ], head_size=16, body_size=13.5, pad=16)
    band(s, '不宜籠統描述為「所有指標惡化」：三酸甘油酯、非 HDL-C、LDL-C、HDL-C、血壓與脈搏應分開報告。', size=16)
    D.append(s)

    # ───────────────────────── 降量保留的代謝效益 ─────────────────────────
    def dforest(s, x, y, label_w, aw, rows, xr, ticks, head, val_w=178, row_h=31, fmt='{:+.1f}'):
        """每列兩個估計值的森林圖（原劑量、5 mg 各自減安慰劑）。回傳底部 y。"""
        ax0 = x + label_w

        def X(v):
            return ax0 + (v - xr[0]) / (xr[1] - xr[0]) * aw

        s.text(x, y, label_w + aw, 20, head, size=12, color='slate', bold=True, valign='m')
        top = y + 22
        for i, (lab, a, b) in enumerate(rows):
            ry = top + i * row_h
            if i % 2 == 0:
                s.rect(x, ry, label_w + aw + val_w * 2 + 12, row_h, fill='mist', r=4)
        s.line(X(0), top, X(0), top + row_h * len(rows), color='slate', w=1.2, dash=True)
        for i, (lab, a, b) in enumerate(rows):
            cy = top + i * row_h + row_h / 2
            s.text(x + 8, cy - row_h / 2, label_w - 10, row_h, lab, size=12.5, valign='m')
            for k, ((est, lo, hi), col, dy) in enumerate(((a, 'teal', -6), (b, 'amber', 6))):
                s.line(X(lo), cy + dy, X(hi), cy + dy, color=col, w=2.4)
                s.rect(X(est) - 5, cy + dy - 5, 10, 10, fill=col)
                t = f'{fmt.format(est)}（{fmt.format(lo)}, {fmt.format(hi)}）'.replace('-', '−')
                s.text(ax0 + aw + 12 + k * val_w, cy - row_h / 2, val_w, row_h, t, size=11.5, valign='m',
                       bold=(lo > 0) == (hi > 0) and k == 1)
        by = top + row_h * len(rows)
        s.line(ax0, by, ax0 + aw, by, color='slate', w=1.2)
        for v in ticks:
            s.line(X(v), by, X(v), by + 4, color='slate', w=1.2)
            s.text(X(v) - 30, by + 4, 60, 16, f'{v:g}'.replace('-', '−'), size=10.5, color='slate', align='c')
        return by + 22

    s = Slide(kicker=SECM, title='降量保留了哪些代謝效益：兩種劑量對安慰劑的組間差', mins=2.0, section=SECM,
              source='Horn DB, et al. Lancet 2026；Appendix 2 Table S4（療效估計目標，MMRM；95% CI 未校正多重性）｜Laffin LJ, et al. ESC 2026 事後分析（會議報告）',
              notes="""
降量能保住多少？這張把 SURMOUNT-MAINTAIN 附錄表 S4 的組間差畫成森林圖。每一列有兩個估計：上方是原劑量減安慰劑，下方是 5 毫克減安慰劑，都是第 60 到 112 週的變化。越往左，表示比撤藥保留得越多。
5 毫克對安慰劑：腰圍少增加 5.5 公分，收縮壓少上升 4.2 毫米汞柱，HbA1c 少上升 0.21 個百分點，空腹血糖少上升 5.2，三酸甘油酯的相對差為負 11.7%，空腹胰島素負 21.0%。這些區間都不包含 0。非 HDL 膽固醇的方向相同，但區間由負 9.4 到正 0.4，跨過 0；HDL 膽固醇則兩種劑量都與安慰劑沒有差別。
每一項指標，5 毫克的估計都介於原劑量與撤藥之間。
解讀有四項限制。這些是探索性終點，信賴區間未校正多重比較，不能用來做假說檢定。分析採療效估計目標，排除救援或停用試驗藥物之後的實測值。5 毫克組同時保留了部分藥物暴露與較多的減重量，兩者各貢獻多少無法拆解。5 毫克是否與原劑量等效、對心血管事件的影響，都還沒有直接的研究。
右邊是歐洲心臟學會年會的事後分析：5 毫克組 132 人中，69 人，也就是 52%，一年後保留至少 75% 的原減重量；這些人也較能保有各項代謝改善。它的門檻與分母都和母試驗不同，不能用 52% 取代母試驗的 42.4%。""")
    ev_tag(s, 'rct', '探索性終點')
    fx, flw, faw, fvw = MX, 178, 226, 178
    s.text(fx, TOP - 2, flw + faw, 22, '第 60→112 週變化的組間差（95% CI）', size=13.5, color='slate', bold=True)
    s.rect(fx + flw + faw + 12, TOP - 4, fvw - 8, 24, fill='teal', r=6)
    s.text(fx + flw + faw + 12, TOP - 4, fvw - 8, 24, '原劑量 − 安慰劑', size=12, color='white', bold=True, align='c', valign='m')
    s.rect(fx + flw + faw + 12 + fvw, TOP - 4, fvw - 8, 24, fill='amber', r=6)
    s.text(fx + flw + faw + 12 + fvw, TOP - 4, fvw - 8, 24, '5 mg − 安慰劑', size=12, color='ink', bold=True, align='c', valign='m')
    fy = dforest(s, fx, 152, flw, faw, [
        ('腰圍，cm', (-9.9, -11.6, -8.1), (-5.5, -7.2, -3.7)),
        ('收縮壓，mmHg', (-7.4, -10.2, -4.6), (-4.2, -7.0, -1.4)),
        ('舒張壓，mmHg', (-4.3, -6.3, -2.3), (-3.4, -5.4, -1.5)),
        ('空腹血糖，mg/dL', (-7.7, -10.1, -5.2), (-5.2, -7.8, -2.6))],
        xr=(-13, 3), ticks=[-12, -8, -4, 0], head='絕對變化（各指標的原單位）')
    fy = dforest(s, fx, fy + 2, flw, faw, [
        ('HbA1c，百分點', (-0.33, -0.39, -0.28), (-0.21, -0.27, -0.15))],
        xr=(-0.433, 0.1), ticks=[-0.4, -0.2, 0], head='HbA1c', fmt='{:+.2f}')
    fy = dforest(s, fx, fy + 2, flw, faw, [
        ('三酸甘油酯，%', (-20.6, -28.1, -12.4), (-11.7, -20.0, -2.5)),
        ('非 HDL-C，%', (-11.2, -15.5, -6.5), (-4.6, -9.4, 0.4)),
        ('空腹胰島素，%', (-32.2, -42.4, -20.1), (-21.0, -32.8, -7.0)),
        ('HDL-C，%', (2.3, -1.3, 6.1), (2.6, -1.2, 6.6))],
        xr=(-45.5, 10.5), ticks=[-40, -20, 0], head='相對變化（對數尺度建模）')
    card_stack(s, 846, TOP, 378, 452, [
        ('ESC 2026：5 mg 組的事後分析',
         [P('132 人中 **69 人（52%）**一年後保留 ≥75% 的原減重量；這些人也較能保有腰圍、血壓、血脂、HbA1c 與空腹胰島素的改善。', after=4),
          P('門檻與分母不同於母試驗的 42.4%（保留 ≥80%）。', color='slate')],
         '會議報告｜未經同儕審查', 'amberT'),
        ('判讀',
         '隨機分派支持比較整套劑量策略。5 mg 同時保留部分藥物暴露與較多減重量，兩者的貢獻無法拆解；是否與原劑量等效，仍待直接研究。'),
    ], head_size=15.5, body_size=13, pad=15)
    band(s, '5 mg 的各項估計介於原劑量與撤藥之間；非 HDL-C 與 HDL-C 的 95% CI 跨過 0，保留幅度較不確定。', size=16)
    D.append(s)

    # ───────────────────────── 胰島素分泌與敏感性 ─────────────────────────
    s = Slide(kicker=SECM, title='血糖回升時，胰島素分泌與敏感性未必同步改變', mins=1.9, section=SECM,
              source='Bunck MC, Diabetes Care 2009;32:762–8（Table 1、Figure 2–3）｜Bunck MC, Diabetes Care 2011;34:2041–7（Figure 3）｜ADA 2026 1676-P（會議摘要）',
              notes="""
血糖回升時，胰島素分泌與敏感性是不是一起變差？GLP-1 類藥物中，有一組人體生理研究直接測過。
Bunck 等人把 69 位使用 metformin 的第 2 型糖尿病病人，隨機分派到 exenatide 或 insulin glargine。治療一年後停用試驗藥物四週，分別用高血糖 clamp 測刺激性 C-peptide 分泌，用正常血糖高胰島素 clamp 測胰島素敏感性。
治療期間，exenatide 組第一相與第二相分泌的增幅，分別是 glargine 組的 1.53 倍與 2.85 倍。停藥四週後，兩組的分泌指標都回到治療前；但 exenatide 組的 M 值仍然高於治療前。也就是同一組人、同一次停藥訪視，兩項生理量測保留的程度不同。停藥 12 週時，HbA1c 回到治療前，體重也趨向治療前。
三年延伸有 36 人完成。停藥四週後，exenatide 組的 M 值增加 39%；以敏感性校正的 disposition index，相對治療前的變化仍有利於 exenatide。但停藥 12 週後，HbA1c 與空腹血糖同樣回到治療前。
要留意兩點：第 52 週的分泌測試在注射 exenatide 後 15 分鐘開始，包含當次給藥的急性效果；延伸期只含完成者。
右邊是今年 ADA 的壁報：13 位停用 tirzepatide 的受試者，四個月時體重與胰島素敏感性各自消退了先前改善幅度的 42%；兩者在同一次訪視量到，無法判斷先後。
臨床上，HOMA 指標與空腹血糖共用輸入值，並不能提供獨立的分泌或阻抗資訊。""")
    ev_tag(s, 'mix', '人體生理研究，第 2 型糖尿病')
    s.text(MX, TOP - 2, 690, 22, 'Bunck 等：第 2 型糖尿病 69 人，exenatide（36 人）對 insulin glargine（33 人）', size=13, color='slate', bold=True)
    s.table(MX, 152, [222, 240, 228], ['停藥後的量測', '治療 1 年後（2009）', '治療 3 年後（2011）'],
            [['**C-peptide 分泌**\n高血糖 clamp，停藥 4 週', '**回到治療前**\n治療中為 1.53 與 2.85 倍', '**與治療前相近**\n1.02 vs 1.06 倍（P=0.665）'],
             ['**胰島素敏感性**\nM 值，停藥 4 週', '**仍高於治療前**\n組間差 0.8 mg/min/kg，P=0.03', '**+39%**（P=0.006）\nglargine 組無變化'],
             ['**Disposition index**\n分泌依 M 值校正，停藥 4 週', '—', '**+1.43 ± 0.78**\n對 −0.99 ± 0.65，P=0.028'],
             ['**HbA1c**\n停藥 12 週', '回到治療前\n體重亦趨向治療前', '回到治療前\n空腹血糖亦同']],
            head_h=36, row_h=66, size=13.5, head_size=13, align=['l', 'c', 'c'], row_fill={1: 'tealT'})
    s.text(MX, 462, 690, 120, [
        P('倍數：治療中為相對 glargine 組的增幅；3 年後為相對治療前（exenatide vs glargine）。', after=3),
        P('第 52 週的分泌測試在注射 exenatide 後 15 分鐘開始，包含當次給藥的急性效果。', after=3),
        P('兩篇報告來自同一世代；延伸期僅 36 人完成（exenatide 16 人、glargine 20 人）。')],
        size=12.5, color='slate', valign='m')
    card_stack(s, 770, TOP, 454, 452, [
        ('ADA 2026 1676-P：停用 tirzepatide 後 4 個月',
         '13 人完成追蹤。體重與胰島素敏感性（steady-state plasma glucose）各自消退了先前改善幅度的 **42%**；兩者在同一次訪視量到，無法判斷先後。',
         '會議摘要｜未經同儕審查', 'amberT'),
        ('HOMA2 不是獨立的量測',
         '由空腹血糖與胰島素或 C-peptide 算得，與血糖共用輸入值；兩者同時移動，並未提供獨立的分泌或阻抗資訊。較有辨識力的做法，是同步記錄標準餐後的血糖與 C-peptide，並於部分受試者加做 clamp。'),
    ], head_size=16, body_size=13.5, pad=16)
    band(s, '停藥 4 週：刺激性分泌回到治療前，胰島素敏感性仍部分保留；但這不足以維持停藥後的血糖控制。', size=16)
    D.append(s)

    # ───────────────────────── 發炎、脂肪組織記憶與能量代謝 ─────────────────────────
    s = Slide(kicker=SECM, title='發炎是原因、結果，還是伴隨指標？四個證據層次', mins=1.6, section=SECM,
              source='Wilding JPH, DOM 2022｜BELIEVE, EASD 2026｜Hinte LC, Nature 2024;636:457｜Sumithran P, NEJM 2011;365:1597｜Ravussin E, Cell Metab 2025',
              notes="""
發炎是體重回升與代謝惡化的原因、結果，還是伴隨的指標？現有證據分屬不同層次，不能互相替代。
第一層是循環中的發炎標記。STEP 1 延伸的 C 反應蛋白在停治後部分回升；BELIEVE 的撤藥期報告則顯示，停藥 24 週、脂肪量已部分回升時，高敏感度 C 反應蛋白仍比治療前低 35% 以上。這些資料無法證明發炎先於血糖或血壓改變。
第二層是脂肪組織的肥胖記憶。Hinte 等人在人體與小鼠都觀察到，減重後仍保留部分轉錄層次的變化；但表觀遺傳與再增重機轉的實驗證據主要來自小鼠，不能當成 GLP-1 類藥物停藥的人體因果證據，也不能用血中的 C 反應蛋白代表這種記憶。
第三層是食慾荷爾蒙的適應。Sumithran 等人的飲食減重研究顯示，部分食慾相關荷爾蒙與飢餓感的變化可持續到一年；但那不是撤藥試驗，不能預測停藥後第幾週回升。
第四層是能量消耗。Ravussin 等人的研究是用藥期間的測量，不能證明停藥後靜息能量消耗會突然下降。
要檢驗發炎是否為中介，必須在臨床結果之前重複量測，確認同一個人的發炎變化能否預測之後的血壓或血糖，並處理攝食、體脂、用藥與追蹤流失。各機轉在個別病人身上各占多少，目前無法定量。""")
    ev_tag(s, 'mix', '人體與動物證據須分開')
    s.table(MX, TOP, [206, 500, 462], ['主題', '現有支持', '還不能下的結論'],
            [['**循環發炎標記**', 'STEP 1 延伸：CRP 2.95 → 1.28 → 1.83 mg/L，停治後部分回升。BELIEVE：停藥 24 週、脂肪量部分回升時，hsCRP 仍比治療前低 35% 以上',
              '不能證明 CRP 先於血糖或血壓改變，或是其惡化的原因；CRP 也不等同脂肪組織發炎'],
             ['**脂肪組織的肥胖記憶**', 'Hinte 等：人體與小鼠在減重後仍保留部分轉錄變化；表觀遺傳與再增重機轉的實驗證據主要來自小鼠',
              '不能把小鼠結果當成 GLP-1 RA 停藥的人體因果證據，也不能以血中 CRP 代表這種記憶'],
             ['**食慾荷爾蒙的適應**', 'Sumithran 等：飲食減重後，部分食慾相關荷爾蒙與飢餓感的變化可持續至一年',
              '不是 GLP-1 RA 撤藥試驗，不能預測停藥後第幾週體重回升'],
             ['**能量消耗與底物氧化**', 'Ravussin 等：tirzepatide 使用期間攝食減少、脂肪氧化增加；相較安慰劑未見可辨識的代謝適應差異',
              '用藥期間的結果不能證明停藥後靜息能量消耗會突然下降']],
            head_h=36, row_h=80, size=13.5, head_size=13.5, align=['l', 'l', 'l'], col_fill={0: 'tealT'})
    s.rect(MX, 496, CW, 86, fill='amberT', r=12)
    s.text(MX + 22, 496, CW - 44, 86, [
        P('**要檢驗發炎是否為中介**：需在臨床結果之前重複量測，確認同一個人的 CRP 變化能否預測其後的血壓或血糖，並處理攝食、體脂、伴隨用藥與追蹤流失。', after=3),
        P('STEP 1 延伸停藥後第 7→12 週（由原圖判讀），CRP 略降而收縮壓、HbA1c 續升；年末三項均偏高，不足以主張「發炎先行」。')],
        size=13.5, valign='m')
    band(s, '各機轉在個別病人的體重回升中各占多少，目前無法定量；血中 CRP 不宜作為恢復治療的依據。', size=16)
    D.append(s)

    # ───────────────────────── 追蹤時程 ─────────────────────────
    s = Slide(kicker=SECM, title='調整治療後的追蹤時程：依現有證據提出的實務構想', mins=1.6, section=SECM,
              source='時點依據 SURPASS-1、SURMOUNT-4 事後分析與 STEP 1 延伸的訪視資料｜Ceriello A, Lancet Reg Health Eur 2026｜Gasoyan H, eClinicalMedicine 2026',
              notes="""
把前面的資料轉成門診的追蹤安排。先說明：這是依現有證據提出的實務構想，不是經過試驗驗證的統一標準。
減量或停藥之前，先記錄治療前與目前的體重、腰圍、血壓、HbA1c、血脂與伴隨用藥，並與病人約定最想守住的共病控制目標。
最初二到四週，追蹤體重趨勢、食慾與居家血壓。第 2 型糖尿病的病人，依原本的照護計畫與風險提早追蹤血糖，不要等 HbA1c。
大約三個月，檢查 HbA1c、腰圍、體重與血壓；原本有血脂異常或調整過降脂藥的病人，安排血脂檢查。
之後每三到六個月，評估變化的速度、共病控制、營養、活動與功能，必要時調整維持策略。
右邊有兩個提醒。第一，不把高敏感度 C 反應蛋白、細胞激素、HOMA 或 DXA 當成每位病人的必要檢查，也不把 C 反應蛋白或單一的回升百分比設成恢復治療的通用門檻。第二，短期指標的回升不能直接換算成心血管風險。義大利的世代研究中，中斷期間複合終點的風險比是 2.03；但病情或衰弱也可能促成停藥，研究也沒有用連續的發炎標記檢驗中介機轉。
停藥的原因與後續照護，值得記錄在病歷上。""")
    ev_tag(s, 'review', '實務構想，未經試驗驗證')
    plan = [('調整前', '記錄治療前與目前的體重、腰圍、血壓、HbA1c、血脂與伴隨用藥；與病人約定個人的共病控制目標'),
            ('最初 2–4 週', '體重趨勢、食慾、居家血壓。第 2 型糖尿病依原照護計畫與風險提早追蹤血糖，不等 HbA1c'),
            ('約 3 個月', 'HbA1c、腰圍、體重、血壓；依既有的血脂異常與降脂治療調整，安排血脂檢查'),
            ('其後每 3–6 個月', '評估變化速度、共病控制、營養、活動與功能；需要時調整維持策略')]
    pw_ = 670
    s.line(MX + 84, TOP + 30, MX + 84, TOP + 3 * 112 + 60, color='line', w=3)
    for i, (tm, tx) in enumerate(plan):
        y = TOP + i * 112
        s.rect(MX + 176, y, pw_ - 176, 100, fill='mist', r=12)
        s.rect(MX, y + 28, 168, 44, fill='teal' if i else 'deep', r=22)
        s.text(MX, y + 28, 168, 44, tm, size=14, color='white', bold=True, align='c', valign='m')
        s.text(MX + 196, y, pw_ - 216, 100, tx, size=14.5, valign='m')
    card_stack(s, 746, TOP, 478, 452, [
        ('不建議的做法',
         [P('不把 hsCRP、IL-6、TNF-α、HOMA 或 DXA 當成每位病人的必要檢查。', after=3),
          P('不將 CRP 或單一回升百分比設為恢復治療的通用門檻。')]),
        ('短期指標不能換算為事件風險',
         '義大利第 2 型糖尿病世代：中斷 GLP-1 RA 期間的複合終點 HR **2.03**（95% CI 1.92–2.14）；病情或衰弱也可能促成停藥。',
         '觀察性研究', 'coralT'),
        ('應記錄的項目', '停藥原因、藥物調整與後續照護。'),
    ], head_size=16, body_size=13, pad=16)
    band(s, '這是由試驗訪視資料推得的追蹤構想，不是經驗證的統一標準；追蹤項目依個人共病與治療目標決定。', size=16)
    D.append(s)

    # ───────────────────────── 研究構想 ─────────────────────────
    s = Slide(kicker=SECM, title='要比較各指標的先後，需要怎樣的研究設計', mins=1.5, section=SECM,
              source='整理自本專案 metabolic-trajectories.zh-TW.md 第 9 節（研究構想；非已發表的試驗設計）',
              notes="""
最後是研究構想，提供有興趣做這個題目的同仁參考。
如果要真正比較各指標的先後順序，可以在策略改變之前，以及第 2、4、8、12、24、52 週同步安排核心測量。HbA1c 集中在基線與第 12、24、52 週；早期的血糖資料由連續血糖監測或自我監測提供。再依研究目的選擇高敏感度 C 反應蛋白、ApoB、DXA、肝脂肪或間接熱量測定，並且預先限定主要終點。
值得檢驗的問題有五個。早期血糖或血壓的變化，能否在體重之外預測之後的共病失控。撤藥與降量在相同程度的體重維持下，代謝軌跡是否不同。腰圍或脂肪分布是否比公斤數更能解釋三酸甘油酯、胰島素敏感性與發炎標記。同一個體重，在減重期與回升期的代謝狀態是否不同。以及，發炎的變化是否有獨立於體脂變化的時間關係。
分析時要記錄糖尿病狀態、停藥原因、藥物調整、感染、飲食與活動，並處理救援與追蹤流失。依治療後的體重配對或分層可能引入選擇偏差；單靠「相同體重」的比較，無法證明藥物的直接效應。""")
    ev_tag(s, 'review', '研究構想')
    visits = ['調整前', '2 週', '4 週', '8 週', '12 週', '24 週', '52 週']
    mx_, mlw, mcw = MX, 290, 58
    s.rect(mx_, TOP, mlw + mcw * 7, 36, fill='deep', r=8)
    s.text(mx_ + 14, TOP, mlw - 14, 36, '同步量測的時程', size=13.5, color='white', bold=True, valign='m')
    for j, v in enumerate(visits):
        s.text(mx_ + mlw + j * mcw, TOP, mcw, 36, v, size=12.5, color='white', bold=True, align='c', valign='m')
    mrows = [('核心測量', '體重、腰圍、血壓、血糖、血脂', [0, 1, 2, 3, 4, 5, 6], 'teal'),
             ('SMBG 或 CGM', '提供早期的血糖資料', [0, 1, 2, 3, 4], 'indigo'),
             ('HbA1c', '基線與第 12、24、52 週', [0, 4, 5, 6], 'coral')]
    for i, (h_, sub, on, col) in enumerate(mrows):
        y = TOP + 42 + i * 62
        s.rect(mx_, y, mlw + mcw * 7, 56, fill='mist', r=8)
        s.text(mx_ + 14, y + 6, mlw - 18, 22, h_, size=14, color='deep', bold=True, valign='m')
        s.text(mx_ + 14, y + 28, mlw - 18, 22, sub, size=11.5, color='slate', valign='m')
        for j in on:
            s.oval(mx_ + mlw + j * mcw + mcw / 2 - 9, y + 19, 18, 18, fill=col)
    y = TOP + 42 + 3 * 62
    s.rect(mx_, y, mlw + mcw * 7, 56, fill='mist', r=8)
    s.text(mx_ + 14, y, mlw - 18, 56, '依目的選擇', size=14, color='deep', bold=True, valign='m')
    s.text(mx_ + mlw, y, mcw * 7 - 12, 56, 'hsCRP、ApoB、DXA、肝脂肪、間接熱量測定；預先限定主要終點', size=13, valign='m')
    s.rect(mx_, 428, mlw + mcw * 7, 154, fill='amberT', r=12)
    s.text(mx_ + 20, 428, mlw + mcw * 7 - 40, 154, [
        P('**分析上的注意事項**', color='deep', after=4),
        P('記錄糖尿病狀態、停藥原因、藥物調整、感染、飲食與活動；處理救援與追蹤流失。', after=3),
        P('依治療後體重配對或分層可能引入選擇偏差；單靠「相同體重」的比較，無法證明藥物的直接效應。', after=3),
        P('中介分析須預先規劃；因果解讀仍取決於設計與假設。')],
        size=13, valign='m')
    qx, qw = 772, 452
    s.text(qx, TOP - 2, qw, 22, '值得檢驗的五個問題', size=13.5, color='slate', bold=True)
    qs = ['早期血糖或血壓的變化，能否在體重之外預測後續的共病失控？',
          '撤藥與降量在相同程度的體重維持下，代謝軌跡是否不同？',
          '腰圍或脂肪分布是否比公斤數更能解釋 TG、胰島素敏感性與 CRP？',
          '同一體重在減重期與回升期，代謝狀態是否不同？',
          '發炎的變化是否具有獨立於體脂變化的時間關係？']
    for i, q in enumerate(qs):
        y = 154 + i * 86
        s.rect(qx, y, qw, 76, fill='mist', r=12)
        badge(s, qx + 16, y + 21, 34, str(i + 1))
        s.text(qx + 64, y, qw - 80, 76, q, size=14, valign='m')
    band(s, '現有試驗的訪視時程無法回答先後順序；需要同步而密集的量測，並預先限定主要終點。', size=16)
    D.append(s)

    # ═════════════════════ 第四段 ═════════════════════
    D.append(divider('五', '體組成、功能與生活型態介入',
                     '回升體重的組成、專題「降量或停藥後，肌肉會回來嗎」、過度減重與攝食不足、飲食減重後的維持介入（C 組），以及運動在停治後的角色', """
第五段討論三個問題：回升的體重由什麼組成；降量或停藥之後，肌肉與肌力會不會回來；以及營養與運動介入在維持期的證據。""", SEC4))

    # ───────────────────────── 體組成 ─────────────────────────
    s = Slide(kicker=SEC4, title='體組成：回升的組成可被改變，但尚未證實可防止回升', mins=1.5, section=SEC4,
              source='Mosenzon O, Lancet 2026（COURAGE；Figure 4 與 Appendix，數值重繪）｜BELIEVE 延伸, EASD 2026 OP 112｜Lim S, EASD 2026 SP21（未發表）',
              notes="""
體重回升的幅度相近時，組成可以不同。
左上是依 COURAGE 報告數值重繪的圖。COURAGE 是第 2 期試驗；受試者使用 semaglutide 26 週後停藥，一組改為安慰劑，一組改為抗肌肉生長抑制素的單株抗體 trevogrumab，以 DXA 追蹤到第 52 週。
轉為安慰劑者，脂肪增加 2.4 公斤，瘦體組織增加 2.2 公斤；轉為 trevogrumab 者，脂肪增加 1.9 公斤，瘦體組織增加 3.6 公斤。兩組體重都回升，第 52 週的體重差是 1.0 個百分點，信賴區間跨過 0；體重的分析是 74 與 76 人，圖上 DXA 公斤數的分析則是 42 與 50 人。也就是說，這個藥物改變了回升的組成，但沒有證實能防止體重回升。
其他研究報告過回升體重中脂肪的比例：BELIEVE 的 semaglutide 單方組在停藥 24 週時約 75%，韓國一個未發表的世代在停藥兩個月時是 82.8%。這些研究的先前療程、接續治療與追蹤期都不同，不能合併成單一的「回升體重有幾成是脂肪」。
最後一點：DXA 的瘦體組織包含體液與器官，並不等於肌肉量，更不等於肌力。對年長或有肌少症風險的病人，除了體重，應直接記錄握力、起立與步行能力。
接下來的七張，專門討論 tirzepatide 降量或停藥之後，肌肉會不會回來。""")
    ev_tag(s, 'mix', '第 2 期試驗與會議報告')
    s.text(MX, TOP - 2, 600, 22, 'COURAGE：停用 semaglutide 後第 26→52 週的 DXA 變化（kg）', size=13.5, color='slate', bold=True)
    s.chart(MX, 152, 600, 360, ['轉為安慰劑（42 人）', '轉為 trevogrumab（50 人）'],
            [dict(name='脂肪量', values=[2.4, 1.9], color='amber'),
             dict(name='瘦體組織', values=[2.2, 3.6], color='teal')],
            fmt='+{:.1f} kg', numfmt='+0.0" kg"', vmin=0, vmax=4.6, legend=True,
            alt='轉為安慰劑：脂肪 +2.4 kg、瘦體組織 +2.2 kg；轉為 trevogrumab：脂肪 +1.9 kg、瘦體組織 +3.6 kg')
    s.text(MX, 520, 600, 60, 'DXA 分析 42｜50 人；體重分析 74｜76 人。治療序列在第 0 週分派，第 26 週停用 semaglutide 時沒有重新隨機。',
           size=12.5, color='slate', valign='m')
    card_stack(s, 690, TOP, 534, 452, [
        ('COURAGE：兩組體重均回升',
         '脂肪：+2.4 kg（95% CI 1.2–3.6）vs +1.9 kg（0.8–3.0）。瘦體組織：+2.2 kg（1.5–2.9）vs +3.6 kg（2.9–4.2）。第 52 週體重差 +1.0 百分點（−0.8 至 2.9；74｜76 人）：改變組成，未證實可防止回升。'),
        ('回升體重中的脂肪比例：不可跨研究合併',
         'BELIEVE 的 semaglutide 單方組停藥 24 週約 75%；韓國世代停藥 2 個月 82.8%。均為會議報告，療程與追蹤期不同。'),
        ('瘦體組織不等於肌力',
         'DXA 的 lean mass 含體液與器官；功能須以握力、起立與步行測試直接評估。'),
    ], head_size=16, body_size=13.5, pad=16)
    band(s, '年長或具肌少症風險者：除體重外，應記錄肌力與身體功能。')
    D.append(s)

    # ───────────────────────── 肌肉專題（7 張） ─────────────────────────
    D.extend(muscle_slides())

    # ───────────────────────── 過度減重與攝食不足 ─────────────────────────
    s = Slide(kicker=SEC4, title='過度減重與攝食不足：另一個調整劑量的時機', mins=1.0, section=SEC4,
              source='Garvey WT. ENDO 2026 Meet-the-Professor MTP27｜ADA Obesity Association. BMJ Open Diabetes Res Care 2026（建議 2.19、2.20 與營養敘述）',
              notes="""
維持期還有一種方向相反的情況：病人不是回升，而是持續減重並且攝食不足。
這是 Garvey 教授在 ENDO 的 Meet-the-Professor 場次提出的教學病例。一位女性使用 tirzepatide 每週 15 毫克，9 個月減重約 32%，BMI 由 31 降到 21；血壓與血糖都改善，但每日攝取不到 1,000 大卡，並出現疲倦、下肢肌肉量減少與月經稀發。
此時維持原劑量已不符合治療目標。講者的處置是降為每週 5 毫克，並評估營養狀態。
評估可以分三個面向：飲食回顧，了解實際攝取的熱量與蛋白質；限制進食的症狀，例如噁心、早飽、便秘，或食慾過度抑制；以及功能的變化。
指引方面，ADA 2026 建議 2.19 要求用藥期間定期評估營養攝取，預防蛋白質與微量營養素不足，屬專家意見；2.20 建議足夠的蛋白質攝取與肌力訓練以減少肌肉流失，兩項都是等級 A。內文的敘述性建議是每日至少 60 公克蛋白質，減重期間常建議每公斤 1.2 到 1.6 公克。
要注意，這是單一教學病例與指引建議；「減重過多時應降到哪個劑量」並沒有試驗資料。""")
    ev_tag(s, 'case', 'ENDO 2026 教學病例與指引')
    case_panel(s, MX, TOP, 440, 452, 'ENDO 2026 MTP27 教學病例（Garvey）', '女性，tirzepatide 15 mg 每週一次', [
        '9 個月減重約 32%，BMI 31 → 21 kg/m²',
        '血壓、血糖均改善',
        '每日攝取 <1,000 kcal',
        '疲倦、下肢肌肉量減少、月經稀發',
        '講者的處置：降為每週 5 mg，並評估營養狀態',
    ], name_size=20)
    s.text(526, TOP, 600, 24, '評估的三個面向', size=15, color='slate', bold=True)
    for i, (q, sub) in enumerate([('飲食回顧', '實際攝取的熱量與蛋白質'),
                                  ('限制進食的症狀', '噁心、早飽、便秘，或食慾過度抑制'),
                                  ('功能', '握力、椅子起立與步行能力的變化')]):
        y = 162 + i * 96
        s.rect(526, y, 698, 84, fill='mist', r=14)
        badge(s, 546, y + 23, 38, str(i + 1))
        s.text(602, y + 8, 600, 36, q, size=18, color='deep', bold=True, valign='m')
        s.text(602, y + 46, 600, 26, sub, size=15, color='slate', valign='m')
    s.rect(526, 454, 698, 126, fill='tealT', r=14)
    s.text(548, 454, 654, 126,
           [P('**ADA 2026 肥胖藥物治療標準**', after=4),
            P('建議 2.19（E）：定期評估營養攝取，預防蛋白質與微量營養素不足。', after=2),
            P('建議 2.20（A）：足夠的蛋白質攝取與肌力訓練，以減少肌肉流失。', after=2),
            P('敘述性建議：蛋白質每日至少 60 g；減重期間常建議 1.2–1.6 g/kg。', color='slate')],
           size=14, valign='m')
    band(s, '持續減重而攝食不足時，降低劑量是為了維持營養與功能，並非治療失敗。')
    D.append(s)

    # ───────────────────────── C 組並排：飲食減重後的維持 ─────────────────────────
    s = Slide(kicker=SEC4, title='C 組｜飲食減重後的維持介入：四個隨機試驗', mins=1.5, section=SEC4,
              source='Wadden TA, Int J Obes 2013;37:1443｜Wadden TA, Nat Med 2023;29:2909｜Lundgren JR, NEJM 2021;384:1719｜Larsen TM, NEJM 2010;363:2102',
              notes="""
C 組的四個試驗有共同的架構：先以飲食或生活型態介入減重，再隨機比較不同的維持介入。
SCALE Maintenance：422 人以低熱量飲食先減重至少 5%，平均 6.0%，再隨機分派為 liraglutide 3.0 毫克或安慰劑。56 週後 liraglutide 組再減 6.2%，安慰劑組 0.2%，差異 6.1 個百分點；維持導入期至少 5% 減重者為 81.4% 對 48.9%，勝算比 4.8。
SURMOUNT-3 的架構相同，藥物換成 tirzepatide。579 人經 12 週密集生活型態介入減重至少 5% 後隨機分派，72 週時 tirzepatide 組再減 18.4%，安慰劑組回升 2.5%，估計治療差負 20.8 個百分點。這個效果大部分是進一步減重，而不只是防止回升。
S-LiTE 採二乘二設計。195 人以 8 週低熱量飲食減重 13.1 公斤後，分派為安慰劑、運動、liraglutide 或兩者合併。一年後相對安慰劑，運動組少 4.1 公斤，liraglutide 組少 6.8，合併組少 9.5；合併與單用 liraglutide 相差 2.7 公斤，未達統計顯著，但合併組的體脂率下降較多。
DiOGenes 不含藥物，比較飲食組成。773 人隨機、548 人完成，高蛋白或低升糖指數飲食在 26 週各少回升約 1 公斤，效果量較小。EASD 營養學組場次引用的系統性回顧，評估的是 GLP-1 類藥物使用者的腸胃道症狀、肌肉與骨骼健康及營養充足度，結論是最佳營養策略的證據仍然有限；它沒有比較哪一種飲食型態最能維持體重。
判讀有兩個重點。第一，四個試驗的量尺不同，有的相對自身起點，有的是對安慰劑的差值，不能排序。第二，這一組回答的是飲食減重之後如何接續，並沒有回答 GLP-1 類藥物停用之後如何接續；不能因為 SURMOUNT-3 含有生活型態介入，就推論停藥後以同樣的介入可以維持體重。""")
    ev_tag(s, 'rct', '四個試驗並排，非直接比較')
    cards4 = [
        ('liraglutide 3.0 mg', 'tealT', 'SCALE Maintenance', '−6.2% vs −0.2%', 'teal',
         '隨機後 56 週體重變化；差 −6.1（−7.5, −4.6）',
         '422 人；低熱量飲食導入期減重 6.0%。維持導入期 ≥5% 減重：81.4% vs 48.9%（OR 4.8，3.0–7.7）。'),
        ('tirzepatide', 'tealT', 'SURMOUNT-3', '−18.4% vs +2.5%', 'teal',
         '隨機後 72 週體重變化；ETD −20.8（−23.2, −18.5）',
         '579 人；12 週密集生活型態介入先減重 ≥5%。再減 ≥5% 者：87.5% vs 16.5%；多為進一步減重。'),
        ('運動 × liraglutide', 'amberT', 'S-LiTE', '−4.1／−6.8／−9.5 kg', 'amberD',
         '52 週時相對安慰劑：運動／liraglutide／合併',
         '195 人；低熱量飲食先減 13.1 kg。合併 vs liraglutide −2.7 kg（−6.3 至 0.8）；體脂率較安慰劑低 3.9 百分點。'),
        ('飲食組成', 'indigoT', 'DiOGenes', '少回升 0.93／0.95 kg', 'indigo',
         '高蛋白／低升糖指數飲食；26 週',
         '773 人隨機、548 人完成；導入期減重 11.0 kg。95% CI 0.31–1.55 與 0.33–1.57；未與藥物比較。'),
    ]
    ch4 = 218
    for i, (tg, tf, nm, val, vc, lab, sub) in enumerate(cards4):
        trial_card(s, MX + (i % 2) * (cw2 + 20), TOP + (i // 2) * (ch4 + 16), cw2, ch4, tg, tf, nm, val, vc, lab, sub,
                   sub_size=13.5)
    band(s, 'C 組回答「飲食減重後如何接續」，並未回答「GLP-1 類藥物停用後如何接續」；量尺不同，不可排序。', size=16.5)
    D.append(s)

    # ───────────────────────── S-LiTE 停治後一年 ─────────────────────────
    s = Slide(kicker=SEC4, title='S-LiTE 停治後一年：曾接受運動介入者回升較少', mins=1.5, section=SEC4,
              source='Jensen SBK, et al. eClinicalMedicine 2024;69:102475（S-LiTE 停治後追蹤；NCT04122716）；Figure 1、Figure 3、Table S3–S4',
              notes="""
運動介入的效果在停止治療之後能否延續？這是 S-LiTE 的停治後追蹤，兩張都是論文原圖。
右上是設計：8 週低熱量飲食之後，195 人隨機分派為安慰劑、運動、liraglutide 或合併治療 52 週；第 52 週所有介入同時結束，其後一年沒有任何介入或聯繫，第 104 週回訪。
左圖是體重。停治後的一年間，原先單用 liraglutide 者回升 9.6 公斤，合併治療者回升 7.1 公斤，單純運動者回升 3.6 公斤。liraglutide 組比運動組多回升 6.0 公斤，信賴區間 2.1 到 10.0。
由隨機分派算起到第 104 週，合併組的體重淨增加 3.5 公斤，liraglutide 組 8.7 公斤，相差 5.1 公斤，P 值 0.040；但這個比較沒有通過預先設定的偽發現率校正，應視為探索性的結果。體脂率相差 2.3 個百分點。相對治療前仍維持至少 10% 減重的勝算，合併組是安慰劑組的 7.2 倍、liraglutide 組的 4.2 倍。
限制有三項。第一，回訪的只有 109 人，占完成治療者的 66%，而且回訪者在治療期的反應本來就較好。第二，藥物是每日注射的 liraglutide，回升的幅度與機轉未必能外推到 semaglutide 或 tirzepatide。第三，這個試驗沒有檢驗停藥之後才開始運動的效果。
因此合理的結論是：在用藥期間就協助病人建立可持續的運動習慣；但不能把這個結果換算成運動可以抵銷多少新一代藥物的停藥回升。""")
    ev_tag(s, 'ext', '隨機試驗的停治後追蹤')
    figure(s, MX, TOP, 700, 296, 'slite-fig3ab.png',
           '原圖：Jensen SBK, et al. eClinicalMedicine 2024, Figure 3A–B｜CC BY-NC-ND，未修改',
           alt='S-LiTE 停治後追蹤：四組第 −8 到 104 週的體重變化，以及第 0 到 104 週的體重變化估計值')
    s.table(MX, 434, [252, 112, 112, 112, 112], ['體重變化（kg）', '安慰劑', '運動', 'liraglutide', '合併'],
            [['第 52→104 週（停治後）', '+1.7', '**+3.6**', '**+9.6**', '**+7.1**'],
             ['第 0→104 週（全程）', '+7.6', '+5.4', '+8.7', '+3.5'],
             ['第 104 週回訪人數', '19', '31', '32', '27']],
            head_h=32, row_h=36, size=13.5, head_size=13.5)
    figure(s, 776, TOP, 448, 184, 'slite-design.png',
           '原圖：同上, Figure 1（節錄）｜CC BY-NC-ND，未修改',
           alt='S-LiTE 設計：8 週低熱量飲食、52 週治療期、52 週停治後追蹤')
    card_stack(s, 776, 320, 448, 262, [
        ('主要比較｜第 0→104 週',
         '合併 vs liraglutide −5.1 kg（95% CI −10.0 至 −0.2；P＝0.040），未通過偽發現率校正；體脂率 −2.3 百分點。'),
        ('停治後回升｜第 52→104 週',
         'liraglutide 較運動多 6.0 kg（2.1–10.0），較合併多 2.5 kg（−1.5 至 6.5）。'),
    ], head_size=15.5, body_size=13, pad=14, gap=10)
    band(s, '藥物為 liraglutide、回訪率 66%：支持於用藥期間建立運動習慣，但不能換算為新一代藥物停藥回升的抵銷量。', size=16)
    D.append(s)


    # ═════════════════════ 第五段 ═════════════════════
    D.append(divider('六', '臨床應用：由證據到維持期計畫',
                     '臨床問題與證據缺口、三個教學病例、門診決策流程、再強化治療的時機與醫病溝通', """
最後一段，把前面的證據整理成門診可以使用的架構。""", SEC5))

    # ───────────────────────── 臨床問題 × 證據對照 ─────────────────────────
    s = Slide(kicker=SEC5, title='七個臨床問題：對應的研究、現有證據與證據缺口', mins=1.3, section=SEC5,
              source='整理自本專案 trials-comparison.zh-TW.md「臨床問題與研究對照」；屬於對試驗的臨床解讀，並非經試驗驗證的調藥流程',
              notes="""
回到病例之前，先把前面的研究對應到門診常見的七個問題。右邊兩欄分別是現有證據與證據缺口。
達標後可否停藥：隨機撤藥試驗與延伸追蹤顯示平均明顯回升，但目前無法預測哪些病人可以停藥而不回升。
可否降低劑量：只有固定每週 5 毫克有隨機試驗；隔週給藥、2.5 毫克與依食慾給藥都沒有。
可否轉換口服：orforglipron 優於安慰劑，但沒有與續用注射劑比較，追蹤也只有一年。
飲食減重後是否需要藥物：加上藥物可以維持並進一步減重，但並非每位病人都必要。
運動能否協助維持：可改善體脂與體適能，停治後回升較少；能否抵銷新一代藥物的停藥回升仍然未知。
體重平台是否代表失效：不是，維持在較低的體重本身就是療效。
糖尿病緩解可維持多久：緩解率隨時間下降，需要持續追蹤。
最右欄是證據缺口。臨床上採用未經驗證的做法時，應向病人說明，並以較密集的追蹤補足。""")
    ev_tag(s, 'review')
    s.table(MX, TOP, [232, 300, 318, 318], ['臨床問題', '對應的研究（設計分組）', '現有證據', '證據缺口'],
            [['達標後可否停藥？', 'A、D 組：STEP 4、SURMOUNT-4、STEP 1 延伸', '平均明顯回升；續用較能維持減重與心代謝改善', '哪些病人可停藥而不回升'],
             ['可否降低劑量？', 'B 組：SURMOUNT-MAINTAIN', '每週 5 mg 優於安慰劑；平均仍部分回升', '隔週給藥、2.5 mg、依食慾給藥'],
             ['可否轉換口服？', 'B 組：ATTAIN-MAINTAIN', '轉換 orforglipron 優於安慰劑', '與續用注射劑的比較；一年以上的效果'],
             ['飲食減重後是否需要藥物？', 'C 組：SCALE Maintenance、SURMOUNT-3', '加上藥物可維持並進一步減重', '個別病人是否必要、何時開始'],
             ['運動能否協助維持？', 'C、D 組：S-LiTE 與停治後追蹤', '改善體脂與體適能；停治後回升較少', '能否抵銷新一代藥物的停藥回升'],
             ['體重平台是否代表失效？', 'E 組：STEP 5、SELECT、SURMOUNT-1', '維持於較低體重即為療效', '何時可安全降低治療強度'],
             ['糖尿病緩解可維持多久？', 'F 組：DiRECT 第 1、2、5 年', '緩解率隨時間下降，與體重維持相關', '個別病人的長期緩解機率']],
            head_h=44, row_h=57, size=14.5, head_size=15, head_fill=['deep', 'deep', 'teal', 'coral'],
            head_color=['white', 'white', 'white', 'white'], col_fill={3: 'coralT'},
            align=['l', 'l', 'l', 'l'])
    band(s, '採用未經驗證的做法時，應向病人說明證據缺口，並以較密集的追蹤補足。')
    D.append(s)

    # ───────────────────────── 病例 A ─────────────────────────
    s = Slide(kicker=SEC5, title='病例 A｜無糖尿病，達平台期後希望降低治療負擔', mins=1.2, section=SEC5,
              source='教學情境｜數值取自 SURMOUNT-MAINTAIN（Lancet 2026）、ATTAIN-MAINTAIN（Nat Med 2026）',
              notes="""
回到開場的病人：48 歲女性，無糖尿病，減重 20% 後已達平台三個月，耐受良好，主要顧慮是藥費。
可以討論的選項有三個。
第一，續用原劑量：維持減重的證據最直接；SURMOUNT-MAINTAIN 中已達平台的續用組，平均保留 96.5% 的減重成果。
第二，降為每週 5 毫克：在已達平台的受試者，平均保留 67.9% 的減重成果，42.4% 的人保留八成以上，約四分之一在試驗期間因回升達一半而依規則調高劑量。
第三，轉換口服 orforglipron：原用 tirzepatide 的世代平均保留 74.7%。這個選項主要適合不願長期注射的人，是否可行還要看當地的核准適應症與可得性；她的顧慮是費用，未必適用。
如果她選擇降量，我會安排四個步驟：降量當天建立基準值；與她約定可接受的體重範圍，以及需要提前回診的條件；改為固定每週 5 毫克，因為這是目前有隨機試驗資料的降量方式；第 4 週追蹤體重、食慾與血壓，第 12 週追蹤 HbA1c 與血脂。
降量應視為一段需要追蹤的治療試驗期，而不是一次性的決定。""")
    ev_tag(s, 'case')
    case_panel(s, MX, TOP, 380, 452, '教學情境', '48 歲女性，無糖尿病', [
        '100 → 80 kg（−20%）', '平台期 3 個月', 'tirzepatide 15 mg，耐受良好',
        '血壓、空腹血糖已改善', '主要顧慮：藥費',
    ], name_size=21)
    s.text(466, TOP, 400, 24, '可討論的三個選項', size=15, color='slate', bold=True)
    ow = (758 - 32) / 3
    opts = [('續用原劑量', 'teal', 'white', '維持減重的證據最直接；平台者續用原劑量，平均保留 96.5%'),
            ('降為每週 5 mg', 'amber', 'ink', '平台者平均保留 67.9%；42.4% 保留 ≥80%；24.6% 接受救援治療'),
            ('轉換口服', 'indigo', 'white', '原用 tirzepatide 者平均保留 74.7%；適合不願注射者，視核准與可得性')]
    for i, (h_, f, c, b_) in enumerate(opts):
        x = 466 + i * (ow + 16)
        s.rect(x, 160, ow, 172, fill='mist', r=14)
        chip(s, x + 18, 178, h_, fill=f, color=c, size=14.5)
        s.text(x + 18, 224, ow - 36, 104, b_, size=14)
    s.text(466, 348, 500, 24, '若選擇降量', size=15, color='slate', bold=True)
    sw_ = (758 - 3 * 14) / 4
    steps = ['降量當日建立基準：體重、腰圍、居家血壓、HbA1c、血脂', '與病人約定可接受的體重範圍與提前回診的條件',
             '改為固定每週 5 mg（目前有隨機試驗資料的降量方式）', '第 4 週：體重、食慾、血壓；第 12 週：HbA1c、血脂']
    for i, t in enumerate(steps):
        x = 466 + i * (sw_ + 14)
        s.rect(x, 380, sw_, 200, fill='tealT', r=14)
        badge(s, x + 16, 396, 32, str(i + 1), size=13)
        s.text(x + 16, 440, sw_ - 32, 134, t, size=14.5)
    band(s, '降量是一段需要追蹤的治療試驗期，而不是一次性的決定。')
    D.append(s)

    # ───────────────────────── 病例 B ─────────────────────────
    s = Slide(kicker=SEC5, title='病例 B｜第 2 型糖尿病：體重持平而 HbA1c 上升', mins=1.2, section=SEC5,
              source='教學情境｜依據 SURPASS-1 停藥追蹤（DOM 2024）、DiRECT 五年延伸（Lancet D&E 2024）、Look AHEAD 事後分析（Diabetes Care 2016）',
              notes="""
第二位是 58 歲男性，第 2 型糖尿病 8 年。減重 15% 之後，他自行把注射間隔延長為每兩週一次；三個月後體重大致持平，但 HbA1c 由 6.5% 上升到 7.4%。
先看證據與判讀。第一，體重穩定不等於血糖穩定：SURPASS-1 停藥 4 週時 HbA1c 已上升 0.2 到 0.3 個百分點，體重只增加 0.7 到 1.8 公斤。第二，即使體重維持，HbA1c 仍可能逐年上升，這是 Look AHEAD 事後分析的觀察；DiRECT 的緩解率也隨時間下降。第三，每兩週給藥一次，沒有任何維持期試驗驗證過。
處置上，把體重與血糖視為兩個目標，分別處理。先檢視自我監測血糖或連續血糖監測、併用的降糖藥與病程。選項包括恢復每週給藥或原劑量，或強化其他降糖治療。如果當初用藥還有心血管或腎臟的適應症，則依該適應症的證據安排治療，不隨體重調整。
這個病例的重點是：第 2 型糖尿病病人不宜僅依體重決定劑量。""")
    ev_tag(s, 'case')
    case_panel(s, MX, TOP, 380, 452, '教學情境', '58 歲男性，第 2 型糖尿病 8 年', [
        '減重 15% 後，自行改為每 2 週注射一次', '3 個月後體重大致持平', 'HbA1c 6.5% → 7.4%',
    ], name_size=21)
    think_do(s, ['體重穩定不等於血糖穩定：停藥 4 週 HbA1c 已上升 0.2–0.3 百分點，體重僅增加 0.7–1.8 kg（SURPASS-1）',
                 '即使維持減重，HbA1c 仍可能逐年上升（Look AHEAD 事後分析）；緩解率亦隨時間下降（DiRECT）',
                 '每 2 週給藥一次，未經任何維持期試驗驗證'],
             ['體重與血糖分別訂定目標', '檢視自我監測血糖或 CGM、併用降糖藥與病程',
              '選項：恢復每週給藥或原劑量，或強化其他降糖治療', '另有心血管或腎臟適應症者，依該適應症的證據安排治療'])
    band(s, '第 2 型糖尿病病人不宜僅依體重決定劑量。')
    D.append(s)

    # ───────────────────────── 病例 C ─────────────────────────
    s = Slide(kicker=SEC5, title='病例 C｜72 歲：減重與代謝達標，但肌力與攝食下降', mins=1.0, section=SEC5,
              source='教學情境｜依據 Garvey WT, ENDO 2026 MTP27；ADA 2026 建議 2.19、2.20；COURAGE（Lancet 2026）',
              notes="""
第三位是 72 歲女性，減重 18%，血糖與血壓都已達標；但近期進食量明顯減少，上樓梯時下肢無力，由椅子起身需要用手支撐。
依數值看，這是治療成功的病人；但她的治療目標已經由進一步減重，轉為維持功能。體重與代謝指標達標，不代表功能沒有退步；而 DXA 的瘦體組織也不等於肌力，功能需要直接測量。
處置有五項：評估實際的攝食量與限制進食的症狀；測量握力、五次起立或步行速度作為基準；考慮降低劑量；確保蛋白質攝取充足並加上阻力訓練，這是指引的 A 級建議；其後追蹤功能，而不只是體重。
要說明的是，年長者減重過多時應如何調整劑量，目前沒有隨機試驗；這裡的處置是依指引與專家意見。對年長病人，維持期的目標是保有獨立行動的能力。""")
    ev_tag(s, 'case')
    case_panel(s, MX, TOP, 380, 452, '教學情境', '72 歲女性', [
        '減重 18%，血糖、血壓達標', '近期進食量明顯減少', '上樓梯時下肢無力', '由椅子起身需以手支撐',
    ], name_size=21)
    think_do(s, ['治療目標已由「進一步減重」轉為「維持功能」', '體重與代謝指標達標，不代表功能未退步',
                 'DXA 的瘦體組織不等於肌力；功能需直接測量', '年長者過度減重時的劑量調整，尚無隨機試驗'],
             ['評估實際攝食量與限制進食的症狀', '測量握力、五次起立或步行速度作為基準', '考慮降低劑量',
              '蛋白質攝取充足，並加上阻力訓練（建議 2.20，A）', '其後追蹤功能，而不只是體重'])
    band(s, '年長病人維持期的治療目標，是保有獨立行動的能力。')
    D.append(s)

    # ───────────────────────── 決策流程 ─────────────────────────
    s = Slide(kicker=SEC5, title='維持期的門診決策流程', mins=1.3, section=SEC5,
              source='依 SURMOUNT-4、SURMOUNT-MAINTAIN、ATTAIN-MAINTAIN、SURPASS-1 與 ADA 2026（建議 2.16、2.29）整理；降階後的追蹤時點為臨床建議',
              notes="""
把今天的內容整理成五個步驟。
第一步，約定目標：體重與腰圍的目標範圍，血糖、血壓與血脂，肌力與身體功能，以及可以接受的治療負擔。
第二步，釐清病人希望調整治療的原因：費用或藥物供應、不良反應或攝食不足、不願長期注射，或者認為已經達標。原因不同，適合的策略也不同。
第三步，選擇策略。續用原劑量的證據最直接；降為每週 5 毫克與轉換口服各有一項隨機試驗，但都只與安慰劑比較；若必須停藥，則搭配較密集的追蹤。
第四步，安排追蹤：第 4 週看體重、食慾與居家血壓，第 2 型糖尿病病人提早檢視自我監測血糖；第 12 週看 HbA1c 與血脂；其後看腰圍與功能。
第五步，重新評估的條件：體重持續回升、血壓或血糖超出個人目標、食慾明顯回復、肌力下降或攝食不足。
下方兩行是提醒。原藥物若另有降糖或其他適應症，轉換或停藥時必須同時安排該適應症的接續治療。追蹤頻率方面，指引只規範了起始治療後的頻率；降階之後的時點是依撤藥試驗的時序所作的臨床建議，並沒有試驗驗證最佳的間隔。
在台灣實際應用時，還要考慮核准的適應症、可取得的劑型與自費價格。""")
    ev_tag(s, 'review', '臨床建議，非試驗驗證的流程')
    cols = [('① 約定目標', ['體重與腰圍的目標範圍', '血糖、血壓、血脂', '肌力與身體功能', '可接受的治療負擔']),
            ('② 釐清調整的原因', ['費用或藥物供應', '不良反應、攝食不足', '不願長期注射', '認為已達標']),
            ('③ 選擇策略', None),
            ('④ 安排追蹤', ['第 4 週：體重、食慾、居家血壓', '第 2 型糖尿病：提早檢視自我監測血糖', '第 12 週：HbA1c、血脂', '其後：腰圍、功能']),
            ('⑤ 重新評估的條件', ['體重持續回升', '血壓或血糖超出個人目標', '食慾明顯回復', '肌力下降或攝食不足'])]
    gw = 18
    fw = (CW - 4 * gw) / 5
    for i, (h_, its) in enumerate(cols):
        x = MX + i * (fw + gw)
        s.rect(x, TOP, fw, 48, fill='deep', r=12)
        s.text(x, TOP, fw, 48, h_, size=16, color='white', bold=True, align='c', valign='m')
        if i < 4:
            s.chev(x + fw + 2, TOP + 12, 14, 24, fill='slate')
        s.rect(x, 186, fw, 334, fill='mist', r=14)
        if its:
            s.text(x + 14, 204, fw - 24, 304, [B(t, after=12) for t in its], size=14.5)
        else:
            pills = [('續用原劑量', '隨機試驗；證據最直接', 'teal', 'white'), ('降為每週 5 mg', '隨機試驗（對安慰劑）', 'amber', 'ink'),
                     ('轉換口服', '隨機試驗（對安慰劑）', 'indigo', 'white'), ('停藥並密集追蹤', '回升風險最高', 'coral', 'white')]
            for j, (a, b, f, c) in enumerate(pills):
                py = 198 + j * 79
                s.rect(x + 12, py, fw - 24, 70, fill=f, r=10)
                s.text(x + 24, py + 9, fw - 48, 26, a, size=15, color=c, bold=True)
                s.text(x + 24, py + 38, fw - 48, 24, b, size=12, color=c)
    s.rect(MX, 532, CW, 50, fill='amberT', r=12)
    s.text(MX + 24, 532, CW - 48, 50,
           '原藥物另有降糖或其他適應症時：轉換或停藥須同時安排該適應症的接續治療。',
           size=15.5, bold=True, valign='m')
    s.rect(MX, 592, CW, 58, fill='mist', r=12)
    s.text(MX + 24, 592, CW - 48, 58,
           '追蹤頻率的依據：ADA 2026 建議 2.29——起始後前 3 個月至少每月一次（B），第一年其後至少每 3 個月（C），之後可每 6 個月（C）。降階後的追蹤時點依撤藥試驗的時序擬定，尚無試驗驗證最佳間隔。',
           size=13, color='slate', valign='m')
    D.append(s)

    # ───────────────────────── 救援規則 vs 臨床判斷 ─────────────────────────
    s = Slide(kicker=SEC5, title='再強化治療的時機：試驗的救援規則不等於臨床閾值', mins=1.0, section=SEC5,
              source='Horn DB, Lancet 2026（SURMOUNT-MAINTAIN）｜Aronne LJ, Nat Med 2026（ATTAIN-MAINTAIN）｜Horn DB, JAMA Intern Med 2026;186:157–67',
              notes="""
何時應該重新強化治療？這裡必須區分試驗的救援規則與臨床判斷。
試驗的規則是：回升達到原減重量的 50% 才可救援。SURMOUNT-MAINTAIN 由第 84 週起，也就是隨機後 24 週；ATTAIN-MAINTAIN 的安慰劑組由第 24 週起。這是保護受試者的設計，不是經過驗證的最佳治療閾值，門診不需要等到回升一半才處理。
同樣地，事後分析中的「回升 25%」只是分組的切點；而且在那個分析裡，回升不到 25% 的一組，收縮壓與 HbA1c 也已經上升。
臨床判斷應依趨勢而不是單次測量，同時檢視體重、腰圍、食慾、血壓、血糖與功能。血壓或血糖持續超出個人目標時，即使體重變化很小，也應處理。
最實際的做法，是在調整治療當天就與病人約定：出現哪些變化要提前回診。""")
    ev_tag(s, 'review')
    s.rect(MX, TOP, cw2, 440, fill='amberT', r=14)
    chip(s, MX + 26, TOP + 24, '試驗的救援規則', fill='amber', color='ink', size=15)
    s.text(MX + 26, TOP + 82, cw2 - 52, 340, [
        B('SURMOUNT-MAINTAIN：第 84 週起（隨機後 24 週），回升 ≥50% 原減重量者可恢復或增加 tirzepatide', after=14),
        B('ATTAIN-MAINTAIN：第 24 週起，安慰劑組回升 ≥50% 者可改用 orforglipron', after=14),
        B('屬保護受試者的設計，並非經驗證的最佳治療閾值', after=14),
        B('「回升 25%」為事後分析的分組切點；該組的收縮壓與 HbA1c 亦已上升'),
    ], size=16)
    s.rect(MX + cw2 + 20, TOP, cw2, 440, fill='tealT', r=14)
    chip(s, MX + cw2 + 46, TOP + 24, '臨床判斷', fill='teal', color='white', size=15)
    s.text(MX + cw2 + 46, TOP + 82, cw2 - 52, 340, [
        B('依趨勢判斷，而非單次測量', after=14),
        B('同時檢視體重、腰圍、食慾、血壓、血糖與功能', after=14),
        B('血壓或血糖持續超出個人目標時，即使體重變化小亦應處理', after=14),
        B('調整治療當日，即與病人約定提前回診的條件'),
    ], size=16)
    band(s, '目前沒有適用於所有病人的單一閾值；應回到與個別病人約定的治療目標。')
    D.append(s)

    # ───────────────────────── 醫病溝通 ─────────────────────────
    s = Slide(kicker=SEC5, title='與病人討論維持期：三個溝通要點', mins=0.8, section=SEC5,
              source='數值取自 SURMOUNT-MAINTAIN（Horn DB, et al. Lancet 2026）：已達平台者平均保留 67.9%；5 mg 組 24.6% 接受救援治療', notes="""
最後是與病人的溝通，建議三個要點。
第一，先肯定已經達成的治療成果，由成果談起，而不是由回升的風險談起。
第二，提供具體而誠實的數值。例如：降為 5 毫克之後，平均大約可以保留三分之二的減重成果；約四分之一的人後來需要再把劑量調高。讓病人了解這是有試驗數據支持的選擇，同時知道它的不確定性。
第三，把追蹤定位為保護措施：4 週後一起檢視體重、食慾與血壓，及早發現就能及早調整。""")
    ev_tag(s, 'review')
    talks = [('肯定已達成的治療成果', '「目前的體重、血壓與血糖，是治療與您自身努力的共同成果。」', '由成果談起，而非由回升風險談起'),
             ('提供具體而誠實的數值', '「降為 5 mg 後，平均約可保留三分之二的減重成果；約四分之一的人後來需要再調高劑量。」', '有試驗數據支持，也說明不確定性'),
             ('將追蹤定位為保護措施', '「4 週後一起檢視體重、食慾與血壓；及早發現，就能及早調整。」', '回診是共同監測，不是考核')]
    for i, (h_, q, sub) in enumerate(talks):
        x = MX + i * (tw + 20)
        s.rect(x, TOP, tw, 440, fill='mist', r=14)
        badge(s, x + 26, TOP + 26, 40, str(i + 1))
        s.text(x + 26, TOP + 84, tw - 52, 42, h_, size=21, color='deep', bold=True)
        s.text(x + 26, TOP + 136, tw - 52, 222, q, size=19, color='ink', lh=29)
        s.line(x + 26, TOP + 372, x + tw - 26, TOP + 372, color='line', w=1.5)
        s.text(x + 26, TOP + 388, tw - 52, 36, sub, size=14.5, color='slate', bold=True)
    band(s, '說明治療目標、提供有分母的數值，並在調整治療前就約定追蹤計畫。')
    D.append(s)

    # ───────────────────────── 結論 ─────────────────────────
    s = Slide(kind='dark', layout='content', kicker='結論', title='結論：維持期照護的六個要點', mins=1.0, section=SEC5, notes="""
最後整理六個要點。
第一，維持期先約定目標：體重、共病、功能與治療負擔。
第二，撤藥後一年，平均回升原減重量的一半以上；續用原劑量的證據最直接。
第三，降為每週 5 毫克與轉換口服各有一項隨機試驗，但都只與安慰劑比較，而且都排除了糖尿病。
第四，判讀任何數值之前，先確認起點、分母與估計目標。
第五，第 2 型糖尿病病人的體重與血糖要分別追蹤，降階之前先安排降糖治療的接續。
第六，追蹤不限於體重：第 4 週看食慾與血壓，第 12 週看 HbA1c，並評估功能。
仍待回答的問題包括：哪些病人可以安全停藥、間歇或更低劑量的給藥方式、降量與轉換口服的直接比較，以及第 2 型糖尿病族群的維持期試驗。
謝謝各位。""")
    pts = ['先約定目標：體重、共病、功能與治療負擔',
           '撤藥後一年平均回升原減重量的一半以上；續用原劑量的證據最直接',
           '降為 5 mg 與轉換口服各有一項隨機試驗：僅與安慰劑比較，且均排除糖尿病',
           '判讀數值前，先確認起點、分母與估計目標',
           '第 2 型糖尿病：體重與血糖分別追蹤；降階前先安排降糖治療的接續',
           '追蹤不限於體重：第 4 週看食慾與血壓，第 12 週看 HbA1c，並評估功能']
    for i, t in enumerate(pts):
        x = MX + (i % 2) * (cw2 + 20)
        y = 136 + (i // 2) * 116
        s.rect(x, y, cw2, 100, fill='deep2', r=14)
        badge(s, x + 22, y + 30, 40, str(i + 1), fill='tealL', color='deep')
        s.text(x + 80, y, cw2 - 104, 100, t, size=17, color='white', bold=True, valign='m', lh=25)
    s.rect(MX, 500, CW, 126, fill='tealL', r=14)
    s.text(MX + 32, 500, CW - 64, 126,
           [P('仍待回答的問題', size=14, color='deep', bold=True, after=6),
            P('哪些病人可以安全停藥｜間歇或更低劑量的給藥方式｜降量與轉換口服的直接比較｜第 2 型糖尿病族群的維持期試驗',
              size=17, color='deep', bold=True)],
           valign='m')
    D.append(s)


    # ═════════════════════ 備用投影片 ═════════════════════
    # ───────────────────────── 備用：ATTAIN-MAINTAIN 的 ≥80% 終點與安全性 ─────────────────────────
    s = Slide(kicker='備用', title='備用｜ATTAIN-MAINTAIN：保留 ≥80% 減重者的比例與安全性', mins=0, section=SEC6,
              source='Aronne LJ, et al. Nat Med 2026（doi:10.1038/s41591-026-04386-7）；ED Fig. 1、Table 2、ED Table 2（脈搏；世代 2 OFG 為 103 人）',
              notes="""
（備用投影片。）
左邊是 ATTAIN-MAINTAIN 的延伸資料原圖，呈現平台者中保留至少 80% 減重成果者的比例，採療效估計目標，分母是世代 1 的 85 與 57 人、世代 2 的 87 與 43 人：世代 1 是 48.1% 對 15.2%，差 32.9 個百分點；世代 2 是 58.1% 對 8.8%，差 49.2 個百分點。主要分析採修正治療策略估計目標時，對應的數值是 43.7% 對 16.4%，以及 55.0% 對 6.9%，兩者不能混用。
右表是安全性，只含接受救援之前的資料。Orforglipron 組的腸胃道事件較多：世代 1 的噁心是 23.4% 對 5.0%，嘔吐 11.3% 對 1.2%；因不良事件停藥是 7.3% 對 2.5%。脈搏在 orforglipron 組增加 2.6 與 4.5 下，安慰劑組則下降。
要注意這些受試者先前已使用注射型腸泌素藥物 72 週，轉換為口服小分子藥物後仍出現新的腸胃道事件。""")
    ev_tag(s, 'rct', '第 3b 期；延伸資料')
    figure(s, MX, TOP, 640, 330, 'attain-ed1.png',
           '原圖：Aronne LJ, et al. Nat Med 2026, Extended Data Figure 1。CC BY 4.0 授權，未修改',
           alt='ATTAIN-MAINTAIN：兩個世代保留至少 80% 減重成果者的比例，orforglipron 與安慰劑')
    s.table(MX, 470, [220, 210, 210], ['平台者保留 ≥80%', '世代 1（原用 tirzepatide）', '世代 2（原用 semaglutide）'],
            [['療效估計目標（左圖）', '48.1% vs 15.2%\n差 32.9（19.5–46.4）', '58.1% vs 8.8%\n差 49.2（36.2–62.2）'],
             ['修正治療策略（主要分析）', '43.7% vs 16.4%', '55.0% vs 6.9%']],
            head_h=34, row_h=50, size=13.5, head_size=13)
    rx = 716
    s.text(rx, TOP - 2, 508, 22, '安全性（救援前資料，%；OFG＝orforglipron）', size=13.5, color='slate', bold=True)
    s.table(rx, 154, [176, 83, 83, 83, 83], ['不良事件', '世代 1\nOFG 124', '世代 1\n安慰劑 80', '世代 2\nOFG 105', '世代 2\n安慰劑 66'],
            [['任何不良事件', '68.5', '58.8', '61.9', '53.0'],
             ['噁心', '**23.4**', '5.0', '**13.3**', '3.0'],
             ['便秘', '12.1', '5.0', '14.3', '3.0'],
             ['嘔吐', '**11.3**', '1.2', '4.8', '6.1'],
             ['因不良事件停藥', '7.3', '2.5', '4.8', '3.0'],
             ['脈搏（次/分）', '+2.6', '−0.8', '+4.5', '−3.2']],
            head_h=46, row_h=34, size=13.5, head_size=12.5, head_fill=['deep', 'teal', 'slate', 'teal', 'slate'])
    card(s, rx, 420, 508, 232, head='判讀', head_size=15.5, body_size=13, pad=18, gap=6, body=[
        B('兩種估計目標的比例不同，引用時須註明；左圖只含平台者', after=6),
        B('安慰劑組回升 ≥50% 者約 65% 接受救援（39 與 42 人）；未用任何救援或其他肥胖藥物而完成 52 週者僅 25 與 12 人', after=6),
        B('先前已用注射型藥物 72 週，轉換後仍有新的腸胃道事件')])
    D.append(s)

    # ───────────────────────── 備用：研究展望 ─────────────────────────
    s = Slide(kicker='備用', title='備用｜研究中的問題：機轉、預測因子與新藥', mins=0, section=SEC6,
              source='Zhu, EASD 2026 LBA 58｜Manzano, EASD 2026 SO 072｜COURAGE｜BELIEVE｜Heianza, ADA 2026 1207-OR｜Garvey, ENDO 2026 MTP27',
              notes="""
（備用投影片，供提問時使用。）
幾個仍在研究中的方向。
第一，脂肪組織的重塑：肥胖者的脂肪組織較僵硬、賴氨醯氧化酶 LOX 較高；人體資料是橫斷面的，機轉來自小鼠與細胞實驗。
第二，腸道菌相：大鼠停藥後體脂迅速回升，菌相卻仍接近治療末期的狀態，無法判斷先後。
第三，改變體組成的藥物：trevogrumab 可改變回升的組成，但尚未證實能防止體重回升。
第四，預測因子：代謝物分數可預測飲食介入後兩年的體重，但尚未在停藥族群驗證。
第五，維持更久是否能重設體重設定點：ENDO 現場有人提問，Garvey 的回答是目前沒有直接資料。
這些研究有助於決定下一步應測量什麼，目前還不能用來決定個別病人的劑量。""")
    ev_tag(s, 'conf')
    rs = [('脂肪組織重塑', '肥胖者的脂肪組織較僵硬、LOX 較高。人體為橫斷面資料，機轉來自小鼠與細胞實驗。'),
          ('腸道菌相', '大鼠停藥後體脂迅速回升，菌相仍接近治療末期；無法判斷先後。'),
          ('改變體組成的藥物', 'trevogrumab 改變回升的組成（COURAGE），尚未證實可防止體重回升。'),
          ('停藥的預測因子', '代謝物分數可預測飲食介入後兩年的體重；尚未於停藥族群驗證。'),
          ('較長的維持期能否「重設」體重？', 'ENDO 2026 現場提問；Garvey：目前沒有直接資料。')]
    for i, (h_, b_) in enumerate(rs):
        card(s, MX + (i % 3) * (tw + 20), TOP + (i // 3) * 252, tw, 232, head=h_, body=b_,
             head_size=19, body_size=15.5, pad=24)
    x6, y6 = MX + 2 * (tw + 20), TOP + 252
    s.rect(x6, y6, tw, 232, fill='deep', r=14)
    s.text(x6 + 24, y6, tw - 48, 232, '這些研究有助於決定下一步應測量什麼，目前不能用來決定個別病人的劑量。',
           size=18, color='white', bold=True, valign='m', lh=27)
    D.append(s)

    # ───────────────────────── 備用：Cleveland Clinic ─────────────────────────
    s = Slide(kicker='備用', title='備用｜後續治療策略的比較：Cleveland Clinic 目標試驗模擬', mins=0, section=SEC6,
              source='Gasoyan H, et al. eClinicalMedicine 2026（doi:10.1016/j.eclinm.2026.104321）；目標試驗模擬，觀察性研究', notes="""
（備用投影片。）
使用 semaglutide 或 tirzepatide 一段時間之後，後續有哪些策略？Cleveland Clinic 以電子病歷進行目標試驗模擬：20,486 人在穩定用藥 90 天後進入序列試驗，其中 65.7% 有第 2 型糖尿病。
圖上是依實際治療分析、由首次領藥起算兩年的體重變化，來自 12,376 個人—試驗期：持續原藥物減 10.9%；在 semaglutide 與 tirzepatide 之間轉換減 16.0%；改用其他肥胖藥物減 8.2%；接受代謝減重手術減 28.2%；中斷治療減 4.0%。中斷的定義是藥物用完後，在 90 天的寬限期內沒有再用藥，也沒有接受手術。
與中斷治療相比，持續原藥物多減 7.8 公斤，信賴區間負 11.5 到負 4.9；改用其他肥胖藥物多減 4.7 公斤，但信賴區間跨過 0。
這是觀察性研究。各策略的病人在適應症、藥物可近性與遵從性上都不同，不能由排序推論每位病人都應該轉換藥物或接受手術；而且負 4.0% 是由首次領藥起算的淨變化，不是停藥後的回升量。
它的臨床意義在於：調整治療時仍應重新評估其他治療選項。""")
    ev_tag(s, 'obs', '目標試驗模擬')
    s.text(MX, TOP - 2, 740, 22, '依實際治療（per-protocol）分析：由首次領藥起算兩年的體重變化（%）', size=13.5, color='slate', bold=True)
    s.chart(MX, 154, 740, 418, ['持續原藥物', '兩種注射劑互換', '改用其他肥胖藥物', '代謝減重手術', '中斷治療'],
            [dict(name='體重變化', values=[-10.9, -16.0, -8.2, -28.2, -4.0],
                  colors=['teal', 'indigo', 'slate', 'deep', 'coral'])],
            alt='持續原藥物 −10.9%；注射劑互換 −16.0%；改用其他肥胖藥物 −8.2%；手術 −28.2%；中斷治療 −4.0%')
    card(s, 826, TOP, 398, 196, head='方法', head_size=16.5, body_size=13.5, pad=18, gap=6,
         body='20,486 人於穩定用藥 90 天後進入序列試驗（65.7% 有第 2 型糖尿病）；兩年估計來自 12,376 個人—試驗期。「中斷」指藥物用完後 90 天寬限期內未再用藥或手術。')
    card(s, 826, TOP + 208, 398, 244, head='判讀限制', head_size=16.5, body_size=13.5, pad=18, gap=6,
         body='各策略的病人在適應症、可近性與遵從性上不同，不可由排序推論因果。對中斷治療的差：續用 −7.8 kg（−11.5, −4.9）；改用其他藥物 −4.7 kg（−11.8, 1.4），跨過 0。−4.0% 為由首次領藥起算的淨變化，並非停藥後的回升量。')
    band(s, '調整治療時仍應重新評估其他治療選項；此為觀察性資料，不能用於比較各策略的療效。')
    D.append(s)

    # ───────────────────────── 圖表出處與授權 ─────────────────────────
    s = Slide(kicker='圖表出處', title='原文圖表的出處與授權', mins=0, section=SEC6,
              source='各圖均為原圖裁切、未經修改；檔案與裁切位置見 slides/build/figures/CREDITS.md。CC BY-NC-ND 的圖僅供非商業使用',
              notes="""
本簡報直接引用的原文圖表，均來自開放取用且授權允許再利用的文章，裁切後未作修改，並在每張圖下方標示出處與授權。
JAMA、Lancet、NEJM、Cell Metabolism 等保留所有權利的文章，不直接引用原圖，而是依論文報告的數值重繪，並在圖上註明。
其中標示 CC BY-NC-ND 的四篇，只能用於非商業用途，而且不能改作；若演講屬於商業活動，請改用重繪的版本或另行取得授權。
ObesityWeek 的會議投影片由原作者保留權利，所以 SURMOUNT-MAINTAIN 的 DXA 與食慾量表都是依原圖標示的數值重繪。""")
    s.table(MX, TOP, [196, 532, 184, 256], ['投影片', '出處', '授權', '使用的圖'],
            [['STEP 1 延伸', 'Wilding JPH, et al. Diabetes Obes Metab 2022;24:1553–64', 'CC BY', 'Figure 1A、Figure 2'],
             ['SURMOUNT-4 事後分析', 'Horn DB, et al. JAMA Intern Med 2026;186:157–67', 'CC BY-NC-ND 4.0', 'Figure 1A、2A、3A'],
             ['STEP 5', 'Garvey WT, et al. Nat Med 2022;28:2083–91', 'CC BY 4.0', 'Figure 2'],
             ['ATTAIN-MAINTAIN', 'Aronne LJ, et al. Nat Med 2026（s41591-026-04386-7）', 'CC BY 4.0', 'Fig. 1、2a、3a；ED Fig. 1'],
             ['SURPASS-1 停藥追蹤', 'Rosenstock J, et al. Diabetes Obes Metab 2024;26:396–9', 'CC BY-NC-ND 4.0', 'Figure 1'],
             ['DiRECT 五年延伸', 'Lean MEJ, et al. Lancet Diabetes Endocrinol 2024;12:233–46', 'CC BY 4.0', 'Figure 2'],
             ['GLP-1 RA 中斷與事件', 'Ceriello A, et al. Lancet Reg Health Eur 2026;101881', 'CC BY 4.0', 'Figure 2'],
             ['S-LiTE 停治後追蹤', 'Jensen SBK, et al. eClinicalMedicine 2024;69:102475', 'CC BY-NC-ND 4.0', 'Figure 1（節錄）、Figure 3A–B'],
             ['MAINTAIN 設計論文', 'Horn DB, et al. Obesity 2025. doi:10.1002/oby.70014', 'CC BY', 'Figure 1'],
             ['EMBRAZE', 'Pratley RE, et al. Nat Med 2026;32:2673–8', 'CC BY 4.0', 'Fig. 2b（節錄 b 分圖）'],
             ['T-REx', 'Green DJ, et al. Nat Med 2026（s41591-026-04752-5）', 'CC BY-NC-ND 4.0', 'Fig. 3（全圖）']],
            head_h=32, row_h=33, size=12.5, head_size=13, align=['l', 'l', 'c', 'l'])
    s.rect(MX, 536, CW, 100, fill='amberT', r=12)
    s.text(MX + 24, 536, CW - 48, 100, [
        P('**依報告數值重繪（原文保留所有權利）**：SURMOUNT-4（JAMA 2024）、SURMOUNT-MAINTAIN（Lancet 2026；ObesityWeek 2026 的 DXA 與食慾量表報告）、COURAGE（Lancet 2026）、Look AHEAD（Diabetes Care 2016）、STEP 4、STEP 1、SELECT、SURMOUNT-1。', after=4),
        P('重繪的圖只呈現論文內文、表格或原圖已標示數值的時間點與估計值，未描繪中間時間點。', color='slate')],
        size=13, valign='m')
    D.append(s)

    # ───────────────────────── 參考文獻 ─────────────────────────
    refs = [
        'Rubino D, et al. STEP 4. JAMA 2021;325:1414–25. doi:10.1001/jama.2021.3224',
        'Aronne LJ, et al. SURMOUNT-4. JAMA 2024;331:38–48. doi:10.1001/jama.2023.24945',
        'Horn DB, et al. SURMOUNT-4 撤藥後心代謝指標（事後分析）. JAMA Intern Med 2026;186:157–67. PMC12645400',
        'Carmichael C, et al. SURMOUNT-4 離組訪談. Patient 2025;18:225–36. PMC11985590',
        'Horn DB, et al. SURMOUNT-MAINTAIN. Lancet 2026. doi:10.1016/S0140-6736(26)00656-2',
        'Horn DB, et al. SURMOUNT-MAINTAIN 試驗設計. Obesity 2025. doi:10.1002/oby.70014',
        'Aronne LJ, et al. ATTAIN-MAINTAIN. Nat Med 2026. doi:10.1038/s41591-026-04386-7',
        'Wilding JPH, et al. STEP 1. N Engl J Med 2021;384:989–1002. doi:10.1056/NEJMoa2032183',
        'Wilding JPH, et al. STEP 1 延伸追蹤. Diabetes Obes Metab 2022;24:1553–64. PMC9542252',
        'Garvey WT, et al. STEP 5. Nat Med 2022;28:2083–91. doi:10.1038/s41591-022-02026-4',
        'Ryan DH, et al. SELECT 長期體重分析. Nat Med 2024;30:2049–57. doi:10.1038/s41591-024-02996-7',
        'Jastreboff AM, et al. SURMOUNT-1 三年. N Engl J Med 2025;392:958–71. doi:10.1056/NEJMoa2410819',
        'Wadden TA, et al. SCALE Maintenance. Int J Obes 2013;37:1443–51. doi:10.1038/ijo.2013.120',
        'Wadden TA, et al. SURMOUNT-3. Nat Med 2023;29:2909–18. doi:10.1038/s41591-023-02597-w',
        'Lundgren JR, et al. S-LiTE. N Engl J Med 2021;384:1719–30. doi:10.1056/NEJMoa2028198',
        'Jensen SBK, et al. S-LiTE 停治後追蹤. eClinicalMedicine 2024;69:102475. doi:10.1016/j.eclinm.2024.102475',
        'Larsen TM, et al. DiOGenes. N Engl J Med 2010;363:2102–13. doi:10.1056/NEJMoa1007137',
        'Lean MEJ, et al. DiRECT 第 1 年. Lancet 2018;391:541–51. doi:10.1016/S0140-6736(17)33102-1',
        'Lean MEJ, et al. DiRECT 第 2 年. Lancet Diabetes Endocrinol 2019;7:344–55. doi:10.1016/S2213-8587(19)30068-3',
        'Lean MEJ, et al. DiRECT 五年延伸. Lancet Diabetes Endocrinol 2024;12:233–46. doi:10.1016/S2213-8587(23)00385-6',
        'Look AHEAD Research Group. 八年體重. Obesity 2014;22:5–13. doi:10.1002/oby.20662',
        'Wing RR, et al. Look AHEAD 體重型態與心血管危險因子. Diabetes Care 2016;39:1345–55. doi:10.2337/dc16-0509',
        'ADA Obesity Association. 肥胖藥物治療標準. BMJ Open Diabetes Res Care 2026. doi:10.1136/bmjdrc-2025-005729',
        'Rosenstock J, et al. SURPASS-1 停藥追蹤. Diabetes Obes Metab 2024;26:396–9. doi:10.1111/dom.15325',
        'Ravussin E, et al. Tirzepatide 與能量代謝. Cell Metab 2025;37:1060–74. doi:10.1016/j.cmet.2025.03.011',
        'Mosenzon O, et al. COURAGE. Lancet 2026. doi:10.1016/S0140-6736(26)01953-7',
        'BELIEVE. Nat Med 2026. doi:10.1038/s41591-026-04204-0；撤藥期：EASD 2026 口頭報告 112',
        'Pratley RE, et al. EMBRAZE（apitegromab＋tirzepatide）. Nat Med 2026;32:2673–8. doi:10.1038/s41591-026-04440-4',
        'Green DJ, et al. T-REx（tirzepatide＋阻力訓練）. Nat Med 2026. doi:10.1038/s41591-026-04752-5',
        'Look M, et al. SURMOUNT-1 DXA 次研究. Diabetes Obes Metab 2025;27:2720–9. doi:10.1111/dom.16275',
        'Wong M, et al. 降低 GLP-1 藥物施打頻率的回溯病例系列. Obesity 2026;34(Suppl 1):112–20. doi:10.1002/oby.70137',
        'Cruz-Jentoft AJ, et al. EWGSOP2 肌少症共識. Age Ageing 2019;48:16–31. doi:10.1093/ageing/afy169',
        'Ceriello A, et al. Lancet Reg Health Eur 2026;101881. doi:10.1016/j.lanepe.2026.101881',
        'Bunck MC, et al. Exenatide 與 β 細胞功能（1 年）. Diabetes Care 2009;32:762–8. doi:10.2337/dc08-1797',
        'Bunck MC, et al. Exenatide 與 β 細胞功能（3 年）. Diabetes Care 2011;34:2041–7. doi:10.2337/dc11-0291',
        'Hinte LC, et al. 脂肪組織的肥胖表觀遺傳記憶. Nature 2024;636:457–65. doi:10.1038/s41586-024-08165-7',
        'Sumithran P, et al. 減重後荷爾蒙適應的長期持續. N Engl J Med 2011;365:1597–604. PMID 22029981',
        'Laffin LJ, et al. SURMOUNT-MAINTAIN 5 mg 組心代謝指標事後分析. ESC 2026（會議報告）',
        'Yandle, et al. 停用 tirzepatide 後的胰島素敏感性. ADA 2026, 1676-P. doi:10.2337/db26-1676-P',
        'Gasoyan H, et al. eClinicalMedicine 2026. doi:10.1016/j.eclinm.2026.104321',
        'Ulrich FS, et al. 英國基層醫療 semaglutide 與 dulaglutide 世代. Lancet Reg Health Eur 2026. doi:10.1016/j.lanepe.2026.101738（EASD 2026 SO 069）',
        'de Paulo, et al. 肥胖藥物合併飲食介入的系統性回顧. PMC13244000',
        'ADA 2026 摘要：1706-P（Fonseca 等；doi:10.2337/db26-1706-P）、1207-OR（Heianza 等）',
        'ObesityWeek 2026 壁報：Stanford FC（食慾量表）、Thethi TK（維持的相關因子）、Heymsfield SB（DXA）',
        '會議講座：ENDO 2026 MTP27（Garvey WT）；ADA 2026 session 4763（Aronne LJ）；EASD 2026 SP21（Lim S、Clément K）、S46（Rosenstock J）、DNSG（Mechanick JI、Chiavaroli L）',
    ]
    per = 20
    pages = [refs[i:i + per] for i in range(0, len(refs), per)]
    for pi, chunk in enumerate(pages):
        s = Slide(kicker='參考文獻', title=f'參考文獻與資料來源（{pi + 1}/{len(pages)}）', mins=0, section=SEC6,
                  source='完整來源、圖表定位與數值核對：github.com/zinojeng/weight-maintenance（README、evidence.md、trials-comparison.zh-TW.md、sources.md 等）',
                  notes="""
參考文獻，供會後查閱。每一個數值的起點、分母與原文位置，都整理在 GitHub 專案中：README、evidence.md、trials-comparison.zh-TW.md、conference-2026.md、maintenance-decisions.md、endo-2026-mtp27.md 與 sources.md。""")
        half = (len(chunk) + 1) // 2
        for col in range(2):
            part = chunk[col * half:(col + 1) * half]
            paras = [P(f'{pi * per + col * half + i + 1}. {r}', after=8) for i, r in enumerate(part)]
            s.text(MX + col * (cw2 + 20), TOP, cw2, 530, paras, size=12, color='ink', lh=16.5)
        D.append(s)

    # 時間一律由講稿字數換算（每分鐘 PACE 字）；Slide(mins=…) 只用來區分主講（>0）與備用（0）
    for sl in D:
        sl.optional = sl.title.startswith(OPTIONAL)
        if sl.mins:
            n = len(sl.notes.replace('\n', ''))
            sl.mins = 0.2 if sl.layout == 'section' else max(0.3, round(n / PACE, 1))
        if sl.optional:
            sl.notes = '（精簡路徑可略過本張。）\n' + sl.notes

    # 依各張 mins 加總，填入分段的分鐘數（開場的五段、每段的分隔頁）
    sec_min = {}
    for sl in D:
        sec_min[sl.section] = sec_min.get(sl.section, 0) + sl.mins
    for sl in D:
        for item, tmpl, sec in getattr(sl, 'seg_labels', []):
            set_text(item, tmpl.format(int(sec_min[sec] + 0.5)))

    return D
