"""從本機的原文 PDF 裁出簡報要用的圖表，存到 slides/build/figures/。

用法：python3 slides/build/crop_figures.py [檔名 …]（不給檔名則全部重裁）
需要：PyMuPDF（fitz）、Pillow；以及 repo 根目錄下的 原始PDF/（不在版本控制內）。

只裁「授權允許再利用」的文章（CC BY、CC BY-NC、CC BY-NC-ND），而且只裁圖本身、不改動內容；
出處與授權寫在 figures/CREDITS.md，投影片上每張圖下方也有標示。
保留所有權利的文章（Lancet、JAMA、NEJM、Cell Metabolism）不裁圖，改在 deck.py 依原文數據重繪。
"""
import os
import sys

import fitz
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', '原始PDF')
OUT = os.path.join(HERE, 'figures')
ZOOM = 2.8
SP1 = ('SURPASS-1 Diabetes Obesity Metabolism - 2023 - Rosenstock - Impact on glycated haemoglobin '
       'and body weight changes after stopping.pdf')

# 檔名: (PDF, 頁碼, (x0, y0, x1, y1) 單位為 PDF point)
JOBS = {
    'attain-fig2a': ('ATTAIN-MAINTAIN.pdf', 4, (38, 53, 306, 186)),
    'attain-fig3a': ('ATTAIN-MAINTAIN.pdf', 5, (38, 51, 306, 180)),
    'attain-ed1': ('ATTAIN-MAINTAIN.pdf', 12, (100, 40, 492, 227)),
    'attain-design': ('ATTAIN-MAINTAIN.pdf', 19, (60, 46, 548, 312)),
    'step5-fig2': ('STEP5.pdf', 4, (40, 40, 566, 266)),
    'step1ext-fig1a': ('STEP1-extension.pdf', 5, (47, 52, 300, 264)),
    'step1ext-fig2': ('STEP1-extension.pdf', 7, (47, 50, 551, 462)),
    'direct5y-fig2': ('SP21-DiRECT5y.pdf', 6, (85, 113, 571, 374)),
    'slite-design': ('S-LiTE-exercise-followup.pdf', 4, (118, 546, 558, 702)),
    'slite-fig3ab': ('S-LiTE-exercise-followup.pdf', 7, (40, 124, 482, 290)),
    'surpass1-fig1': (SP1, 2, (35, 38, 541, 441)),
    'ceriello-fig2': ('Ceriello-Italy.pdf', 6, (119, 566, 555, 691)),
    'maintain-design-fig1': ('MAINTAIN-design.pdf', 3, (92, 146, 512, 337)),
    'embraze-fig2b': ('EMBRAZE.pdf', 4, (112, 264, 496, 537)),
    'trex-fig3': ('Green-tirzepatide-resistance.pdf', 6, (104, 48, 496, 316)),
}

# JAMA Intern Med 事後分析（CC BY-NC-ND）：PMC 提供的原圖檔，各取第一個分圖
LOCAL = os.path.join(HERE, '..', '..', '.research-local')
IMG_JOBS = {
    'jamaim-weight': ('jamainternmed-e256112-g001.jpg', (0, 0, 780, 440)),
    'jamaim-sbp': ('jamainternmed-e256112-g002.jpg', (0, 0, 780, 440)),
    'jamaim-hba1c': ('jamainternmed-e256112-g003.jpg', (0, 0, 780, 440)),
}


def main():
    os.makedirs(OUT, exist_ok=True)
    only = set(sys.argv[1:])     # 可指定檔名（不含 .png），只重裁這幾張
    for name, (src, box) in IMG_JOBS.items():
        if only and name not in only:
            continue
        im = Image.open(os.path.join(LOCAL, src)).convert('RGB').crop(box)
        path = os.path.join(OUT, name + '.png')
        im.quantize(colors=200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)
        print(f'{name}.png  {im.width}x{im.height}  {os.path.getsize(path) // 1024} KB')
    for name, (pdf, pno, box) in JOBS.items():
        if only and name not in only:
            continue
        page = fitz.open(os.path.join(SRC, pdf))[pno - 1]
        pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=fitz.Rect(*box), alpha=False)
        im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
        im = im.quantize(colors=200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        path = os.path.join(OUT, name + '.png')
        im.save(path, optimize=True)
        print(f'{name}.png  p{pno}  {im.width}x{im.height}  {os.path.getsize(path) // 1024} KB')


if __name__ == '__main__':
    sys.exit(main())
