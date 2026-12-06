"""把版面圖元輸出成 PowerPoint（python-pptx）。
標題用版面配置的標題預留位置，色彩與字型寫進佈景主題，圖表與表格都是 PowerPoint 原生物件。"""
import os
import re
import uuid

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import (XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION,
                             XL_TICK_LABEL_POSITION, XL_TICK_MARK)
from pptx.enum.dml import MSO_LINE, MSO_THEME_COLOR
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE, PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

from engine import PAL, W, H, MX, CW
from motion import STEP

PX = 9525
LATIN = 'Arial'
# 中文字型：預設微軟正黑體（Windows 與 Mac 版 PowerPoint 都有）。
# 要在 Keynote 或 LibreOffice 開啟時，可用 WM_EA_FONT="PingFang TC" 重新產生。
EA = os.environ.get('WM_EA_FONT', 'Microsoft JhengHei')

THEME = {
    'ink': MSO_THEME_COLOR.TEXT_1, 'paper': MSO_THEME_COLOR.BACKGROUND_1,
    'white': MSO_THEME_COLOR.BACKGROUND_1, 'deep': MSO_THEME_COLOR.TEXT_2,
    'mist': MSO_THEME_COLOR.BACKGROUND_2, 'teal': MSO_THEME_COLOR.ACCENT_1,
    'amber': MSO_THEME_COLOR.ACCENT_2, 'coral': MSO_THEME_COLOR.ACCENT_3,
    'indigo': MSO_THEME_COLOR.ACCENT_4, 'slate': MSO_THEME_COLOR.ACCENT_5,
    'line': MSO_THEME_COLOR.ACCENT_6,
}
THEME_SLOTS = [('dk1', 'ink'), ('lt1', 'paper'), ('dk2', 'deep'), ('lt2', 'mist'),
               ('accent1', 'teal'), ('accent2', 'amber'), ('accent3', 'coral'),
               ('accent4', 'indigo'), ('accent5', 'slate'), ('accent6', 'line'),
               ('hlink', 'teal'), ('folHlink', 'slate')]
ALIGN = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}
ANCHOR = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}

TITLE_BOX = {'content': (MX, 46, CW, 62), 'title': (MX, 160, 660, 122), 'section': (MX, 296, 1100, 78)}
TITLE_SIZE = {'content': 28, 'title': 72, 'section': 40}
# 動態：auto＝換頁後依節拍自動淡入；click＝每按一次出現一拍；off＝不加轉場與動畫
MOTION = os.environ.get('WM_PPT_MOTION', 'auto')
FADE_MS = 450
P_NS = 'http://schemas.openxmlformats.org/presentationml/2006/main'


def E(v):
    return Emu(int(round(v * PX)))


def set_color(cf, key):
    if key in THEME:
        cf.theme_color = THEME[key]
    else:
        cf.rgb = RGBColor.from_string(PAL[key])


def patch_theme(prs):
    part = prs.slide_master.part.part_related_by(RT.THEME)
    xml = part.blob.decode('utf-8')
    for tag, key in THEME_SLOTS:
        xml = re.sub(rf'<a:{tag}>.*?</a:{tag}>', f'<a:{tag}><a:srgbClr val="{PAL[key]}"/></a:{tag}>',
                     xml, count=1, flags=re.S)

    def fonts(m):
        blk = m.group(0)
        blk = re.sub(r'<a:latin typeface="[^"]*"', f'<a:latin typeface="{LATIN}"', blk, count=1)
        blk = re.sub(r'<a:ea typeface="[^"]*"', f'<a:ea typeface="{EA}"', blk, count=1)
        blk = re.sub(r'<a:font script="Hant" typeface="[^"]*"', f'<a:font script="Hant" typeface="{EA}"', blk)
        return blk

    xml = re.sub(r'<a:majorFont>.*?</a:majorFont>', fonts, xml, flags=re.S)
    xml = re.sub(r'<a:minorFont>.*?</a:minorFont>', fonts, xml, flags=re.S)
    xml = re.sub(r'(<a:theme [^>]*name=")[^"]*"', r'\1Weight Maintenance"', xml, count=1)
    xml = re.sub(r'(<a:clrScheme name=")[^"]*"', r'\1Weight Maintenance"', xml, count=1)
    xml = re.sub(r'(<a:fontScheme name=")[^"]*"', r'\1Weight Maintenance"', xml, count=1)
    part._blob = xml.encode('utf-8')


def patch_master(prs, old_w):
    """把 4:3 的母片與版面配置改成 16:9，並設定標題樣式。"""
    k = prs.slide_width / old_w
    master = prs.slide_master
    shapes = list(master.placeholders)
    for lay in prs.slide_layouts:
        shapes += list(lay.placeholders)
    for shp in shapes:
        if shp._element.spPr.find(qn('a:xfrm')) is not None:
            shp.left, shp.width = int(shp.left * k), int(shp.width * k)
    x, y, w, h = TITLE_BOX['content']
    for holder in [master, prs.slide_layouts[5]]:
        for ph in holder.placeholders:
            if ph.placeholder_format.type == PP_PLACEHOLDER.TITLE:
                ph.left, ph.top, ph.width, ph.height = E(x), E(y), E(w), E(h)
    ts = master._element.find('.//' + qn('p:titleStyle'))
    lvl1 = ts.find(qn('a:lvl1pPr'))
    lvl1.set('algn', 'l')
    d = lvl1.find(qn('a:defRPr'))
    d.set('sz', str(TITLE_SIZE['content'] * 100))
    d.set('b', '1')
    clr = d.find(qn('a:solidFill') + '/' + qn('a:schemeClr'))
    if clr is not None:
        clr.set('val', 'tx2')


def no_shadow(shape):
    """拿掉圖案的佈景樣式參照（陰影、預設線條），只留明確指定的填色與線條。"""
    shape.shadow.inherit = False
    st = shape._element.find(qn('p:style'))
    if st is not None:
        shape._element.remove(st)


def add_rect(sl, it, name):
    r = it.get('r', 0)
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE
    shp = sl.shapes.add_shape(kind, E(it['x']), E(it['y']), E(it['w']), E(it['h']))
    if r:
        shp.adjustments[0] = min(0.5, r / min(it['w'], it['h']))
    shp.fill.solid()
    set_color(shp.fill.fore_color, it['fill'])
    if it.get('stroke'):
        set_color(shp.line.color, it['stroke'])
        shp.line.width = Pt(it.get('sw', 1))
    else:
        shp.line.fill.background()
    no_shadow(shp)
    shp.name = name
    return shp


def add_simple(sl, it, kind, name):
    shp = sl.shapes.add_shape(kind, E(it['x']), E(it['y']), E(it['w']), E(it['h']))
    shp.fill.solid()
    set_color(shp.fill.fore_color, it['fill'])
    shp.line.fill.background()
    no_shadow(shp)
    shp.name = name
    return shp


def add_line(sl, it, name):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(it['x1']), E(it['y1']), E(it['x2']), E(it['y2']))
    set_color(c.line.color, it['color'])
    c.line.width = Pt(it['w'] * 0.75)
    ln = c.line._get_or_add_ln()
    if it.get('dash'):
        c.line.dash_style = MSO_LINE.DASH
    else:
        ln.set('cap', 'rnd')
    no_shadow(c)
    c.name = name
    return c


def add_image(sl, it, name):
    pic = sl.shapes.add_picture(it['path'], E(it['x']), E(it['y']), E(it['w']), E(it['h']))
    pic.name = name
    pic._element.nvPicPr.cNvPr.set('descr', it.get('alt', ''))
    return pic


def fill_paragraph(p, q):
    p.alignment = ALIGN[q['align']]
    p.line_spacing = Pt(q['lh'])
    p.space_after = Pt(q['after'] * 0.75)
    p.space_before = Pt(0)
    if q['bullet']:
        ind = int(q['size'] * 1.15 * 12700)
        pPr = p._p.get_or_add_pPr()
        pPr.set('marL', str(ind))
        pPr.set('indent', str(-ind))
        etree.SubElement(pPr, qn('a:buFont'), typeface='Arial')
        etree.SubElement(pPr, qn('a:buChar'), char='•')
    for txt, b, col in q['runs']:
        r = p.add_run()
        r.text = txt
        r.font.size = Pt(q['size'])
        r.font.bold = bool(q['bold'] if b is None else b)
        set_color(r.font.color, col or q['color'])


def add_text(sl, it, name):
    tb = sl.shapes.add_textbox(E(it['x']), E(it['y']), E(it['w']), E(it['h']))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = ANCHOR[it['valign']]
    for i, q in enumerate(it['paras']):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        fill_paragraph(p, q)
    tb.name = name
    return tb


def add_chart(sl, it, name):
    cd = CategoryChartData()
    cd.categories = it['cats']
    for ser in it['series']:
        cd.add_series(ser['name'], ser['values'])
    gf = sl.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(it['x']), E(it['y']), E(it['w']), E(it['h']), cd)
    gf.name = name
    ch = gf.chart
    ch.has_title = False
    multi = len(it['series']) > 1
    ch.font.size = Pt(13)
    set_color(ch.font.color, 'ink')
    ch.has_legend = bool(it['legend'])
    if it['legend']:
        ch.legend.position = XL_LEGEND_POSITION.TOP
        ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(13)
    plot = ch.plots[0]
    plot.gap_width = 70 if multi else 60
    plot.overlap = -8 if multi else 0
    plot.vary_by_categories = False
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.number_format = it['numfmt']
    dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    dl.font.size = Pt(15)
    dl.font.bold = True
    set_color(dl.font.color, 'ink')
    va = ch.value_axis
    va.minimum_scale, va.maximum_scale = it['vmin'], it['vmax']
    va.has_major_gridlines = False
    va.visible = False
    ca = ch.category_axis
    ca.has_major_gridlines = False
    ca.major_tick_mark = XL_TICK_MARK.NONE
    ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    ca.tick_labels.font.size = Pt(13)
    set_color(ca.format.line.color, 'slate')
    for si, ser in enumerate(plot.series):
        spec = it['series'][si]
        ser.invert_if_negative = False
        ser.format.fill.solid()
        set_color(ser.format.fill.fore_color, spec.get('color') or spec['colors'][0])
        for pi, c in enumerate(spec.get('colors') or []):
            pt = ser.points[pi]
            pt.format.fill.solid()
            set_color(pt.format.fill.fore_color, c)
        # 每個資料點也要標明「負值不反相」，否則 LibreOffice 會把負值畫成正值
        for dpt in ser._element.findall(qn('c:dPt')):
            if dpt.find(qn('c:invertIfNegative')) is None:
                inv = etree.Element(qn('c:invertIfNegative'))
                inv.set('val', '0')
                dpt.find(qn('c:idx')).addnext(inv)
    if it.get('alt'):
        gf._element.find('.//' + qn('p:cNvPr')).set('descr', it['alt'])
    return gf


def cell_border(cell, sides, color, width_pt=0.75):
    tcPr = cell._tc.get_or_add_tcPr()
    order = ['a:lnL', 'a:lnR', 'a:lnT', 'a:lnB']
    for tag in order:
        for old in tcPr.findall(qn(tag)):
            tcPr.remove(old)
    pos = 0
    for tag, key in zip(order, 'lrtb'):
        ln = etree.Element(qn(tag))
        if key in sides:
            ln.set('w', str(int(width_pt * 12700)))
            ln.set('cap', 'flat')
            ln.set('cmpd', 'sng')
            ln.set('algn', 'ctr')
            sf = etree.SubElement(ln, qn('a:solidFill'))
            etree.SubElement(sf, qn('a:srgbClr'), val=PAL[color])
            etree.SubElement(ln, qn('a:prstDash'), val='solid')
        else:
            ln.set('w', '0')
            etree.SubElement(ln, qn('a:noFill'))
        tcPr.insert(pos, ln)
        pos += 1


def fill_cell(cell, text, size, color, bold, align, fill):
    from engine import parse_runs
    cell.fill.solid()
    set_color(cell.fill.fore_color, fill)
    cell.margin_left = cell.margin_right = E(12)
    cell.margin_top = cell.margin_bottom = E(4)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf = cell.text_frame
    tf.word_wrap = True
    for i, line in enumerate(text.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = ALIGN[align]
        sz = size if i == 0 else max(11, size - 4.5)
        runs = parse_runs(line) or [('', None, None)]
        for txt, b, col in runs:
            r = p.add_run()
            r.text = txt
            r.font.size = Pt(sz)
            r.font.bold = bool(bold if b is None else b) if i == 0 else False
            c = col or color
            if i > 0 and color == 'ink':
                c = 'slate'
            set_color(r.font.color, c)


def add_table(sl, it, name):
    nrow, ncol = len(it['rows']) + 1, len(it['colw'])
    gf = sl.shapes.add_table(nrow, ncol, E(it['x']), E(it['y']), E(it['w']), E(it['h']))
    gf.name = name
    tbl = gf.table
    tbl.first_row = True
    tbl.horz_banding = False
    sid = tbl._tbl.tblPr.find(qn('a:tableStyleId'))
    if sid is not None:
        sid.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'   # 無樣式、無格線
    for ci, cwid in enumerate(it['colw']):
        tbl.columns[ci].width = E(cwid)
    tbl.rows[0].height = E(it['head_h'])
    for ri in range(1, nrow):
        tbl.rows[ri].height = E(it['row_h'])
    for ci in range(ncol):
        c = tbl.cell(0, ci)
        fill_cell(c, it['head'][ci], it['head_size'], it['head_color'][ci], True,
                  it['align'][ci] if ci else 'l', it['head_fill'][ci])
        cell_border(c, '', 'line')
    for ri, row in enumerate(it['rows']):
        for ci, val in enumerate(row):
            c = tbl.cell(ri + 1, ci)
            fill = it['row_fill'].get(ri) or it['col_fill'].get(ci) or 'paper'
            fill_cell(c, val, it['size'], 'ink', ci == 0 and '**' not in val and '\n' not in val,
                      it['align'][ci], fill)
            cell_border(c, 'b', 'line')
    return gf


def add_page_number(sl, n, dark):
    tb = sl.shapes.add_textbox(E(W - MX - 60), E(676), E(60), E(20))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    fld = etree.SubElement(p._p, qn('a:fld'), id='{' + str(uuid.uuid4()).upper() + '}', type='slidenum')
    rPr = etree.SubElement(fld, qn('a:rPr'), lang='zh-TW', sz='1000')
    sf = etree.SubElement(rPr, qn('a:solidFill'))
    etree.SubElement(sf, qn('a:srgbClr'), val=PAL['mut' if dark else 'slate'])
    etree.SubElement(fld, qn('a:t')).text = str(n)
    tb.name = '頁碼'


def add_sections(prs, deck):
    """在 presentation.xml 加入章節（PowerPoint 左側縮圖可折疊）。"""
    P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
    pres = prs.part._element
    ids = [s.get('id') for s in pres.find(qn('p:sldIdLst'))]
    groups = []
    for sid, s in zip(ids, deck):
        if not groups or groups[-1][0] != s.section:
            groups.append((s.section, []))
        groups[-1][1].append(sid)
    ext_lst = pres.find(qn('p:extLst'))
    if ext_lst is None:
        ext_lst = etree.SubElement(pres, qn('p:extLst'))
    ext = etree.SubElement(ext_lst, qn('p:ext'), uri='{521415D9-36F7-43E2-AB2F-B90AF26B5E84}')
    sl = etree.SubElement(ext, '{%s}sectionLst' % P14, nsmap={'p14': P14})
    for name, sids in groups:
        sec = etree.SubElement(sl, '{%s}section' % P14, name=name, id='{' + str(uuid.uuid4()).upper() + '}')
        lst = etree.SubElement(sec, '{%s}sldIdLst' % P14)
        for sid in sids:
            etree.SubElement(lst, '{%s}sldId' % P14, id=sid)


ADD = {'rect': lambda sl, it, name: add_rect(sl, it, name),
       'oval': lambda sl, it, name: add_simple(sl, it, MSO_SHAPE.OVAL, name),
       'chev': lambda sl, it, name: add_simple(sl, it, MSO_SHAPE.CHEVRON, name),
       'line': lambda sl, it, name: add_line(sl, it, name),
       'text': lambda sl, it, name: add_text(sl, it, name),
       'chart': lambda sl, it, name: add_chart(sl, it, name),
       'table': lambda sl, it, name: add_table(sl, it, name),
       'image': lambda sl, it, name: add_image(sl, it, name)}
SOLO = ('chart', 'table')       # 不能放進群組的圖元（PowerPoint 的表格無法群組）
BUILD = {'rect': 'bg', 'oval': 'bg', 'chev': 'bg', 'text': 'text', 'chart': 'chart'}


def item_box(it):
    if it['t'] == 'line':
        return (min(it['x1'], it['x2']), min(it['y1'], it['y2']), max(it['x1'], it['x2']), max(it['y1'], it['y2']))
    return (it['x'], it['y'], it['x'] + it['w'], it['y'] + it['h'])


def beat_order(items):
    """依節拍重排圖元（同一拍內維持原順序），讓每一拍可以收成一個群組。
    若重排會改變任何兩個重疊圖元的上下關係，就維持原順序，改成同拍相鄰的才群組。"""
    boxes = [item_box(it) for it in items]
    for j, b in enumerate(items):
        for i in range(j):
            a = items[i]
            if a['b'] > b['b']:
                p, q = boxes[i], boxes[j]
                if p[0] < q[2] - 0.5 and q[0] < p[2] - 0.5 and p[1] < q[3] - 0.5 and q[1] < p[3] - 0.5:
                    return list(range(len(items)))
    return sorted(range(len(items)), key=lambda i: items[i]['b'])


def add_items(sl, items, motion):
    """把圖元加到投影片上，回傳 [(節拍, [(圖案 id, 建置類型, 是否由左展開)])]，依節拍排序。"""
    if motion == 'off' or not items or 'b' not in items[0]:
        for k, it in enumerate(items):
            ADD[it['t']](sl, it, f"{it['t']}-{k + 1}")
        return []
    order = beat_order(items)
    steps, k = {}, 0
    while k < len(order):
        it = items[order[k]]
        b, j = it['b'], k + 1
        if b > 0 and it['t'] not in SOLO:
            while j < len(order) and items[order[j]]['b'] == b and items[order[j]]['t'] not in SOLO:
                j += 1
        run = [items[m] for m in order[k:j]]
        wipe = any(x.get('role') == 'wipe' for x in run)
        if len(run) >= 2:
            g = sl.shapes.add_group_shape()
            for m in order[k:j]:
                ADD[items[m]['t']](g, items[m], f"{items[m]['t']}-{m + 1}")
            g.name = f'第 {b} 拍'
            steps.setdefault(b, []).append((g.shape_id, None, wipe))
        else:
            shp = ADD[it['t']](sl, it, f"{it['t']}-{order[k] + 1}")
            if b > 0:
                steps.setdefault(b, []).append((shp.shape_id, BUILD.get(it['t']), wipe))
        k = j
    return sorted(steps.items())


def timing_xml(steps, motion):
    """進場動畫（淡入；頁尾重點句由左展開）。auto：整張一組，換頁後自動開始，各拍以延遲錯開；
    click：每一拍一組，按一下出現一拍。cTn 的 id 依文件順序遞增；不產生沒有對象的點擊。"""
    nid = [2]

    def nxt():
        nid[0] += 1
        return nid[0]

    def effect(target, node, delay):
        spid, build, wipe = target
        pid, sub, flt = (22, 8, 'wipe(left)') if wipe else (10, 0, 'fade')
        grp = ' grpId="0"' if build else ''
        a, b, c = nxt(), nxt(), nxt()
        return (f'<p:par><p:cTn id="{a}" presetID="{pid}" presetClass="entr" presetSubtype="{sub}" fill="hold"{grp} '
                f'nodeType="{node}"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>'
                f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName>'
                f'</p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
                f'<p:animEffect transition="in" filter="{flt}"><p:cBhvr><p:cTn id="{c}" dur="{FADE_MS}"/>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>')

    def group(start, effects):
        o, i = nxt(), nxt()
        return (f'<p:par><p:cTn id="{o}" fill="hold"><p:stCondLst>{start}</p:stCondLst><p:childTnLst>'
                f'<p:par><p:cTn id="{i}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                f'{"".join(e() for e in effects)}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')

    groups = []
    if motion == 'click':
        for _, targets in steps:
            effs = [(lambda t=t, k=k: effect(t, 'clickEffect' if k == 0 else 'withEffect', 0))
                    for k, t in enumerate(targets)]
            groups.append(group('<p:cond delay="indefinite"/>', effs))
    else:
        effs, first = [], True
        for k, (_, targets) in enumerate(steps):
            for t in targets:
                effs.append(lambda t=t, k=k, f=first: effect(t, 'afterEffect' if f else 'withEffect', k * STEP))
                first = False
        groups.append(group('<p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>', effs))
    bld = []
    for _, targets in steps:
        for spid, build, _w in targets:
            if build == 'chart':
                bld.append(f'<p:bldGraphic spid="{spid}" grpId="0"><p:bldAsOne/></p:bldGraphic>')
            elif build:
                bg = ' animBg="1"' if build == 'bg' else ''
                bld.append(f'<p:bldP spid="{spid}" grpId="0"{bg}/>')
    return (f'<p:timing xmlns:p="{P_NS}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
            f'<p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
            f'<p:childTnLst>{"".join(groups)}</p:childTnLst></p:cTn>'
            f'<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
            f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
            + (f'<p:bldLst>{"".join(bld)}</p:bldLst>' if bld else '') + '</p:timing>')


def add_motion(sl, steps, layout, motion):
    """轉場與進場動畫。p:sld 的子元素順序固定：cSld、clrMapOvr、transition、timing。"""
    kind = '<p:push dir="l"/>' if layout == 'section' else '<p:fade/>'
    sl._element.append(etree.fromstring(f'<p:transition xmlns:p="{P_NS}" spd="med">{kind}</p:transition>'))
    if steps:
        sl._element.append(etree.fromstring(timing_xml(steps, motion)))


def notes_text(s, cum):
    head = f'【約 {s.mins:g} 分鐘｜講完累計 {int(cum + 0.5)} 分】' if s.mins else '【備用／參考】'
    more = ''.join(f'\n\n【{label}｜補充，不計入時間】\n{text}'
                   for label, text in (('深入說明', s.deep), ('我的見解', s.view)) if text)
    return head + '\n' + s.notes + more


def build_pptx(deck, path, title, subtitle, motion=None):
    motion = motion or MOTION
    prs = Presentation()
    old_w = prs.slide_width
    prs.slide_width, prs.slide_height = E(W), E(H)
    patch_theme(prs)
    patch_master(prs, old_w)
    layout = prs.slide_layouts[5]   # Title Only
    cum = 0.0
    for n, s in enumerate(deck, 1):
        sl = prs.slides.add_slide(layout)
        dark = s.kind == 'dark'
        if dark:
            sl.background.fill.solid()
            set_color(sl.background.fill.fore_color, 'deep')
        # 標題（預留位置）
        t = sl.shapes.title
        x, y, w, h = TITLE_BOX[s.layout]
        t.left, t.top, t.width, t.height = E(x), E(y), E(w), E(h)
        tf = t.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE if s.layout == 'content' else MSO_ANCHOR.TOP
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = s.title
        if s.layout != 'content':
            r.font.size = Pt(TITLE_SIZE[s.layout])
        if dark:
            set_color(r.font.color, 'white')
        if s.kicker:
            add_text(sl, dict(x=MX, y=26, w=CW, h=20, valign='t', paras=[dict(
                runs=[(s.kicker, None, None)], size=11.5, color='tealL' if dark else 'teal', bold=True,
                align='l', bullet=False, after=0, lh=15)]), '段落標籤')
        steps = add_items(sl, s.items, motion)
        if s.source:
            add_text(sl, dict(x=MX, y=674, w=CW - 80, h=30, valign='t', paras=[dict(
                runs=[('資料來源：' + s.source, None, None)], size=10, color='mut' if dark else 'slate',
                bold=False, align='l', bullet=False, after=0, lh=13.5)]), '資料來源')
        if s.layout != 'title':
            add_page_number(sl, n, dark)
        if motion != 'off':
            add_motion(sl, steps, s.layout, 'auto' if getattr(s, 'autoplay', False) else motion)
        cum += s.mins
        sl.notes_slide.notes_text_frame.text = notes_text(s, cum)
    add_sections(prs, deck)
    cp = prs.core_properties
    cp.title = f'{title}：{subtitle}'
    cp.subject = '體重維持期｜GLP-1／GIP 治療'
    cp.author = ''
    cp.language = 'zh-TW'
    prs.save(path)
