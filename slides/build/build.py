"""產生簡報三件組（PowerPoint、HTML、講稿 Markdown）與網站的首頁、講稿頁。

用法：python3 slides/build/build.py
部署網站：sh slides/build/deploy.sh（Cloudflare Pages，直接上傳；不會重建，先跑上面那一行）
需要：python-pptx、lxml

環境變數（選用）：
  WM_EA_FONT  PowerPoint 檔的中文字型，預設 Microsoft JhengHei；
              在 Keynote 或 LibreOffice 開啟時可改成 "PingFang TC"
  WM_OUT      輸出資料夾，預設 slides/
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from deck import build_deck, TITLE, SUBTITLE, EN_TITLE, TAGLINE  # noqa: E402
from engine import check  # noqa: E402
from out_html import build_html  # noqa: E402
from out_pptx import build_pptx  # noqa: E402
from out_site import build_index, build_notes  # noqa: E402

OUT = os.environ.get('WM_OUT') or os.path.dirname(HERE)
NAME = 'weight-maintenance-talk'


def write_script(deck, path):
    lines = [f'# {TITLE}：{SUBTITLE}', '', f'*{EN_TITLE}*', '',
             '逐頁講稿。對象為內分泌與糖尿病照護團隊，全長約 40 分鐘。'
             '數字的起點、分母與原文位置見 [README](../README.md)、[evidence.md](../evidence.md)、[conference-2026.md](../conference-2026.md)、[maintenance-decisions.md](../maintenance-decisions.md)、[endo-2026-mtp27.md](../endo-2026-mtp27.md) 與 [sources.md](../sources.md)。', '']
    total = sum(s.mins for s in deck)
    n_chars = sum(len(s.notes.replace('\n', '')) for s in deck if s.mins)
    lines += [f'主講投影片共 {sum(1 for s in deck if s.mins)} 張，預估 {total:.0f} 分鐘，講稿約 {n_chars:,} 字'
              f'（約每分鐘 {n_chars / total:.0f} 字）。', '']
    cum, sec = 0.0, None
    for i, s in enumerate(deck, 1):
        if s.section != sec:
            sec = s.section
            lines += [f'## {sec}', '']
        cum += s.mins
        tag = f'約 {s.mins:g} 分鐘，講完累計 {int(cum + 0.5)} 分' if s.mins else '備用／參考'
        lines += [f'### {i}. {s.title}', '', f'*{tag}*', '']
        lines += [p for para in s.notes.split('\n') if para.strip() for p in (para.strip(), '')]
        if s.source:
            lines += [f'資料來源：{s.source}', '']
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines).rstrip() + '\n')


def main():
    deck = build_deck()
    for w in check(deck):
        print('⚠', w)
    build_pptx(deck, os.path.join(OUT, NAME + '.pptx'), TITLE, SUBTITLE)
    build_html(deck, os.path.join(OUT, NAME + '.html'), TITLE, SUBTITLE)
    write_script(deck, os.path.join(OUT, 'speaker-notes.md'))
    build_index(deck, os.path.join(OUT, 'index.html'), TITLE, SUBTITLE, EN_TITLE, TAGLINE)
    build_notes(deck, os.path.join(OUT, 'notes.html'), TITLE, SUBTITLE)
    total = sum(s.mins for s in deck)
    print(f'{len(deck)} 張投影片，預估 {total:.1f} 分鐘 → {OUT}')


if __name__ == '__main__':
    main()
