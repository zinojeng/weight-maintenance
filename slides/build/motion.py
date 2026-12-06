"""動態系統：把每張投影片的圖元分成「節拍」（beat），並決定每個圖元的進場方式。

兩種輸出共用這份規劃：HTML 依節拍做進場動畫與逐步顯示，PowerPoint 依節拍做自動淡入。
規則與數值的出處見 MOTION.md。

節拍編號：0 是頁首（標題列的證據標籤），1…n 是內容區依閱讀順序切出的區塊，
最後一拍是頁尾的重點句。內容區用遞迴 X-Y 切割：沿最寬的空白帶把版面切成欄或列，
直到達到 MAX_BEATS 或找不到夠寬的空白為止。
"""
import re

from engine import BAND_H, BAND_Y, TOP, paras_height, plain, text_px

MAX_BEATS = 5        # 一張最多幾拍，含頁尾重點句（閱讀用的錯落，超過五段就不易跟上）
MIN_GAP = 16         # 空白帶至少要這麼寬（px）才算欄或列的分界
T0 = 160             # 第一拍在換頁後多久開始（ms）
STEP = 170           # 相鄰兩拍的間隔（ms）
RIPPLE = 18          # 同一拍內，相鄰圖元的間隔（ms）
RIPPLE_CAP = 220     # 同一拍內的錯落總長上限（ms）
RIPPLE_CAP_MANY = 520  # 圖元很多的一拍（圖示陣列、森林圖）放寬到這個長度，才看得出依序填滿

STRONG = {'teal', 'amber', 'coral', 'indigo', 'slate', 'deep', 'amberD', 'tealL', 'amberL', 'coralL', 'deep2', 'mut'}
NUM = re.compile(r'^([+−-]?)(\d[\d,]*)((?:\.\d+)?)([^\d]*)$')


def tight_box(it):
    """圖元實際占用的範圍（文字框取估算的文字範圍，不取整個框）"""
    if it['t'] == 'line':
        h = it['w'] / 2
        return (min(it['x1'], it['x2']) - h, min(it['y1'], it['y2']) - h,
                max(it['x1'], it['x2']) + h, max(it['y1'], it['y2']) + h)
    x, y, w, h = it['x'], it['y'], it['w'], it['h']
    if it['t'] != 'text':
        return (x, y, x + w, y + h)
    ps = it['paras']
    hh = min(h, paras_height(ps, w))
    y0 = y + ((h - hh) / 2 if it['valign'] == 'm' else (h - hh if it['valign'] == 'b' else 0))
    ww = min(w, max(text_px(q['raw'], q['size']) * 1.04 + (q['size'] * 1.6 if q['bullet'] else 0) for q in ps))
    al = ps[0]['align']
    x0 = x + ((w - ww) / 2 if al == 'c' else (w - ww if al == 'r' else 0))
    return (x0, y0, x0 + ww, y0 + hh)


def _gaps(boxes, axis):
    """沿 axis（0 = x，1 = y）投影後的空白帶：[(寬度, 中線位置)]"""
    iv = sorted((b[axis], b[axis + 2]) for b in boxes)
    out, end = [], iv[0][1]
    for a, b in iv[1:]:
        if a > end:
            out.append((a - end, (a + end) / 2))
        end = max(end, b)
    return out


def _split(idx, boxes, axis, cuts):
    parts = [[] for _ in range(len(cuts) + 1)]
    for i in idx:
        mid = (boxes[i][axis] + boxes[i][axis + 2]) / 2
        parts[sum(1 for c in cuts if mid > c)].append(i)
    return [p for p in parts if p]


def _union(idx, boxes):
    return (min(boxes[i][0] for i in idx), min(boxes[i][1] for i in idx),
            max(boxes[i][2] for i in idx), max(boxes[i][3] for i in idx))


def xy_cut(idx, boxes, limit=MAX_BEATS):
    """把圖元索引 idx 切成依閱讀順序排列的區塊（至多 limit 塊）"""
    blocks = [list(idx)]
    while len(blocks) < limit:
        best = None
        for bi, blk in enumerate(blocks):
            if len(blk) < 2:
                continue
            for axis in (1, 0):
                g = _gaps([boxes[i] for i in blk], axis)
                if g and max(g)[0] >= MIN_GAP and (best is None or max(g)[0] > best[0]):
                    best = (max(g)[0], bi, axis, g)
        if best is None:
            break
        top, bi, axis, g = best
        room = limit - len(blocks)
        keep = sorted((x for x in g if x[0] >= max(MIN_GAP, top * 0.6)), reverse=True)[:room]
        parts = _split(blocks[bi], boxes, axis, sorted(p for _, p in keep))
        if len(parts) < 2:
            break
        blocks[bi:bi + 1] = parts
    # 太小的區塊（單獨一行圖說、圖例）併入後一塊，沒有後一塊就併入前一塊
    area = lambda b: (b[2] - b[0]) * (b[3] - b[1])
    total = area(_union(idx, boxes)) or 1
    k = 0
    while len(blocks) > 1 and k < len(blocks):
        u = _union(blocks[k], boxes)
        if area(u) < total * 0.03 or (u[3] - u[1]) < 30:
            j = k + 1 if k + 1 < len(blocks) else k - 1
            merged = blocks[min(j, k)] + blocks[max(j, k)]
            blocks[min(j, k):max(j, k) + 1] = [merged]
            k = 0
        else:
            k += 1
    return blocks


def role_of(it):
    """沒有指定進場方式的圖元，依類型與形狀決定"""
    t = it['t']
    if t == 'text':
        ps = it['paras']
        m = NUM.match(plain(ps[0]['raw']).strip()) if len(ps) == 1 and ps[0]['size'] >= 24 and len(ps[0]['runs']) == 1 else None
        if m:
            digits, frac, unit = m.group(2).replace(',', ''), m.group(3), m.group(4).strip()
            year = len(digits) == 4 and 1900 <= int(digits) <= 2100 and not frac and not unit
            if (frac or unit or len(digits) >= 2) and not year:
                return 'num'
        return 'rise'
    if t == 'rect':
        w, h, r = it['w'], it['h'], it.get('r', 0)
        if it['fill'] in STRONG and r <= 8 and not it.get('stroke'):
            if h <= 44 and w >= 1.6 * h:
                return 'barx'
            if w <= 70 and h >= 1.6 * w:
                return 'bary'
        return 'fade' if w * h > 1280 * 720 * 0.3 else 'rise'
    if t == 'oval':
        return 'pop' if max(it['w'], it['h']) <= 30 else 'rise'
    if t == 'line':
        return 'fade' if it.get('dash') else 'draw'       # 虛線淡入；實線由起點描到終點
    return {'image': 'img', 'chart': 'chart', 'table': 'table', 'chev': 'rise'}[t]


def plan(s):
    """替一張投影片的每個圖元填上 b（節拍）、ord（拍內順序）、role、d／r（延遲，ms）。回傳內容節拍數。"""
    items = s.items
    boxes = [tight_box(it) for it in items]
    manual = any('b' in it for it in items)
    if manual:
        assert all('b' in it for it in items), f'{s.title}：手動節拍須涵蓋所有圖元'
    else:
        body, rules = [], []
        in_band = lambda b: b[1] >= BAND_Y - 1 and b[3] <= BAND_Y + BAND_H + 1
        band = s.layout == 'content' and any(
            it['t'] == 'rect' and in_band(boxes[i]) and it['w'] >= 800 for i, it in enumerate(items))
        for i, it in enumerate(items):
            x0, y0, x1, y1 = boxes[i]
            if s.layout == 'content' and y1 <= TOP - 16:
                it['b'] = 0
            elif band and it['t'] != 'line' and in_band(boxes[i]):
                it['b'] = -1          # 頁尾重點句，稍後改成最後一拍
                it.setdefault('role', 'wipe' if it['t'] == 'rect' else 'rise')
                if it['t'] != 'rect':
                    it.setdefault('dl', 130)
            elif it['t'] == 'line' and it['w'] <= 3 and it['color'] == 'line' and max(x1 - x0, y1 - y0) >= 200:
                rules.append(i)       # 分隔細線不參與切割
            else:
                body.append(i)
        blocks = xy_cut(body, boxes, MAX_BEATS - (1 if band else 0)) if body else []
        for k, blk in enumerate(blocks, 1):
            for i in blk:
                items[i]['b'] = k
        unions = [_union(blk, boxes) for blk in blocks]
        for i in rules:               # 細線歸給緊鄰其上（或其左）的區塊
            x0, y0, x1, y1 = boxes[i]
            horiz = (x1 - x0) >= (y1 - y0)
            best, bd = 1, 1e9
            for k, u in enumerate(unions, 1):
                d = (y0 - u[3]) if horiz else (x0 - u[2])
                d = d if d >= -6 else 400 - d
                if d < bd:
                    best, bd = k, d
            items[i]['b'] = best if blocks else 1
        last = len(blocks) + 1
        for it in items:
            if it['b'] == -1:
                it['b'] = last
    nb = max([it['b'] for it in items], default=0)
    by_beat = {}
    for i, it in enumerate(items):
        it.setdefault('role', role_of(it))
        by_beat.setdefault(it['b'], []).append(i)
    for b, idx in by_beat.items():
        idx.sort(key=lambda i: (round(boxes[i][1] / 14), boxes[i][0]))
        step = min(RIPPLE, (RIPPLE_CAP_MANY if len(idx) >= 40 else RIPPLE_CAP) / max(1, len(idx)))
        for n, i in enumerate(idx):
            it = items[i]
            it['ord'] = n
            it['r'] = it.get('dl', round(n * step))
            it['d'] = round((T0 + (b - 1) * STEP if b else 0) + it.get('da', 0) + it['r'])
    s.nb = nb
    return nb


def plan_deck(deck):
    for s in deck:
        plan(s)
    return deck
