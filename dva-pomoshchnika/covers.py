#!/usr/bin/env python3
"""Covers. python3 covers.py OUT_DIR DEST_DIR"""
import sys
from playwright.sync_api import sync_playwright
C = {"1": ("v4-1/clips/explain/0002.jpg", "#0B7A48", "#fff", "опять", "объясняешь<br>с нуля?", "нейросеть забыла твой проект", 116),
     "2": ("v4-2/clips/think/0010.jpg", "#B9FF3D", "#0E1408", "новый чат.", "1 фраза,<br>и работаем", "2 помощника внутри", 112),
     "3": ("v4-3/clips/lost/0006.jpg", "#FF6A3D", "#1C0F0A", "хватит сидеть", "в одном<br>чате", "он портит тебе работу", 150)}
with sync_playwright() as p:
    pg = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--allow-file-access-from-files"]).new_page(viewport={"width": 1080, "height": 1920})
    for k, (img, bg, on, small, big, tag, fs) in C.items():
        f = f"{sys.argv[1]}/v4-{k}/cover.html"; dy = {"1": -60, "2": -230, "3": -560}[k]
        open(f, "w").write(f"""<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:{bg};font-family:Unbounded}}
img{{position:absolute;top:{dy}px;left:0;width:1080px;height:1920px;object-fit:cover}}.p{{position:absolute;left:0;right:0;bottom:0;height:960px;background:{bg};color:{on};border-radius:64px 64px 0 0;padding:90px 40px 0;text-align:center}}
.s{{font-weight:800;font-size:72px;letter-spacing:-3px}}.b{{font-weight:900;font-size:{fs}px;line-height:1.08;letter-spacing:-7px;margin-top:22px}}.t{{display:inline-block;margin-top:50px;font:800 44px/1.2 Manrope;background:{on};color:{bg};border-radius:26px;padding:22px 34px}}</style>
<img src="{sys.argv[1]}/{img}"><div class=p><div class=s>{small}</div><div class=b>{big}</div><div class=t>{tag}</div></div>""")
        pg.goto("file://" + f); pg.evaluate("document.fonts.ready"); pg.screenshot(path=f"{sys.argv[2]}/pomoshchniki-oblozhka-{k}.jpg", type="jpeg", quality=93)
