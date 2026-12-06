"""產生簡報三件組（PowerPoint、HTML、講稿 Markdown）與網站的首頁、講稿頁。

用法：python3 slides/build/build.py
部署網站：sh slides/build/deploy.sh（Cloudflare Pages，直接上傳；不會重建，先跑上面那一行）
需要：python-pptx、lxml

環境變數（選用）：
  WM_EA_FONT  PowerPoint 檔的中文字型，預設 Microsoft JhengHei；
              在 Keynote 或 LibreOffice 開啟時可改成 "PingFang TC"
  WM_OUT      輸出資料夾，預設 slides/
  WM_PPT_MOTION  PowerPoint 的動態：auto（預設，換頁後依節拍自動淡入）、
              click（每按一次出現一拍）、off（不加轉場與動畫）。
              不論設定為何，都會另外輸出一份沒有動畫的 -static.pptx。

動態（節拍、進場方式、時間與曲線）的規則寫在 MOTION.md。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from deck import build_deck, TITLE, SUBTITLE, EN_TITLE, TAGLINE, TALK_MIN, CORE_MIN, PACE  # noqa: E402
from engine import check  # noqa: E402
from insights import attach  # noqa: E402
from motion import plan_deck  # noqa: E402
from out_html import build_html  # noqa: E402
from out_pptx import build_pptx  # noqa: E402
from out_site import build_index, build_notes  # noqa: E402

OUT = os.environ.get('WM_OUT') or os.path.dirname(HERE)
NAME = 'weight-maintenance-talk'


def write_script(deck, path):
    lines = [f'# {TITLE}：{SUBTITLE}', '', f'*{EN_TITLE}*', '',
             f'逐頁講稿。對象為內分泌與糖尿病專業人員，採學術報告規格，全長約 {TALK_MIN} 分鐘。'
             '數值的起點、分母與原文位置見 [README](../README.md)、[evidence.md](../evidence.md)、[trials-comparison.zh-TW.md](../trials-comparison.zh-TW.md)、[conference-2026.md](../conference-2026.md)、[maintenance-decisions.md](../maintenance-decisions.md)、[endo-2026-mtp27.md](../endo-2026-mtp27.md) 與 [sources.md](../sources.md)。'
             '直接引用的原文圖表，出處與授權見 [build/figures/CREDITS.md](build/figures/CREDITS.md)。', '']
    total = sum(s.mins for s in deck)
    core = sum(s.mins for s in deck if not s.optional)
    n_chars = sum(len(s.notes.replace('\n', '')) for s in deck if s.mins)
    lines += [f'主講投影片共 {sum(1 for s in deck if s.mins)} 張，完整版預估 {total:.0f} 分鐘，講稿約 {n_chars:,} 字；'
              f'各張時間依講稿字數換算（每分鐘 {PACE} 字）。', '',
              '多數投影片在講稿之後另有「深入說明」與「我的見解」兩段補充，供備課與回答提問用，不計入時間。'
              '「深入說明」交代講稿沒有細講的研究設計、估計目標與定義；「我的見解」是講者對這份證據的判讀，屬於推論。'
              '內容寫在 [build/insights.py](build/insights.py)。', '',
              f'時間較短時，可略過標示「精簡路徑可略過」的 {sum(1 for s in deck if s.optional)} 張，約 {core:.0f} 分鐘。', '']
    cum, sec = 0.0, None
    for i, s in enumerate(deck, 1):
        if s.section != sec:
            sec = s.section
            lines += [f'## {sec}', '']
        cum += s.mins
        tag = f'約 {s.mins:g} 分鐘，講完累計 {int(cum + 0.5)} 分' if s.mins else '備用／參考'
        if s.optional:
            tag += '｜精簡路徑可略過'
        lines += [f'### {i}. {s.title}', '', f'*{tag}*', '']
        lines += [p for para in s.notes.split('\n') if para.strip() for p in (para.strip(), '')]
        for label, text in (('深入說明', s.deep), ('我的見解', s.view)):
            if text:
                lines += [f'**{label}**（補充，不計入時間）', '']
                lines += [p for para in text.split('\n') if para.strip() for p in (para.strip(), '')]
        if s.source:
            lines += [f'資料來源：{s.source}', '']
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines).rstrip() + '\n')


def main():
    deck = attach(build_deck())   # 加上講稿的補充段落
    for w in check(deck):
        print('⚠', w)
    plan_deck(deck)          # 節拍與進場方式（兩種輸出共用）
    build_pptx(deck, os.path.join(OUT, NAME + '.pptx'), TITLE, SUBTITLE)
    build_pptx(deck, os.path.join(OUT, NAME + '-static.pptx'), TITLE, SUBTITLE, motion='off')
    build_html(deck, os.path.join(OUT, NAME + '.html'), TITLE, SUBTITLE)
    write_script(deck, os.path.join(OUT, 'speaker-notes.md'))
    build_index(deck, os.path.join(OUT, 'index.html'), TITLE, SUBTITLE, EN_TITLE, TAGLINE)
    build_notes(deck, os.path.join(OUT, 'notes.html'), TITLE, SUBTITLE)
    total = sum(s.mins for s in deck)
    core = sum(s.mins for s in deck if not s.optional)
    if abs(total - TALK_MIN) > 1:
        print(f'⚠ 完整版 {total:.1f} 分，與 deck.TALK_MIN（{TALK_MIN}）相差超過 1 分鐘')
    if abs(core - CORE_MIN) > 1:
        print(f'⚠ 精簡路徑 {core:.1f} 分，與 deck.CORE_MIN（{CORE_MIN}）相差超過 1 分鐘')
    print(f'{len(deck)} 張投影片：完整版 {total:.1f} 分鐘，精簡路徑 {core:.1f} 分鐘 → {OUT}')


if __name__ == '__main__':
    main()
