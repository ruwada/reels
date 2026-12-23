#!/usr/bin/env python3
"""Covers of version 3.   python3 covers_v3.py OUT_DIR DEST_DIR"""
import sys
from playwright.sync_api import sync_playwright
C = {"1": ("v3-1/clips/man/0030.jpg", 1920, "#E8481F", "#fff", "опять", "объясняешь<br>с нуля?", "нейросеть снова всё забыла", 116),
     "2": ("v3-2/clips/close/0021.jpg", 1920, "#FFD21F", "#15150F", "аккаунт закрыли.", "а проекты?", "проверь, что останется у тебя", 128),
     "3": ("v3-3/clips/hand1/0012.jpg", 1000, "#1B2FD6", "#fff", "если claude", "закроет<br>аккаунт?", "3 шага, чтобы не потерять проекты", 128)}
with sync_playwright() as p:
    pg = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--allow-file-access-from-files"]).new_page(viewport={"width": 1080, "height": 1920})
    for k, (img, h, hl, on, small, big, tag, fs) in C.items():
        f = f"{sys.argv[1]}/v3-{k}/cover.html"
        open(f, "w").write(f"""<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:{hl};font-family:Unbounded}}
img{{position:absolute;top:{0 if h<1900 else -200}px;left:0;width:1080px;height:{h}px;object-fit:cover}}.p{{position:absolute;left:0;right:0;bottom:0;height:960px;background:{hl};color:{on};border-radius:64px 64px 0 0;padding:90px 50px 0;text-align:center}}
.s{{font-weight:800;font-size:72px;letter-spacing:-3px}}.b{{font-weight:900;font-size:{fs}px;line-height:1.08;letter-spacing:-7px;margin-top:22px}}.t{{display:inline-block;margin-top:54px;font:800 44px/1.2 Manrope;background:{on};color:{hl};border-radius:26px;padding:22px 34px}}</style>
<img src="{sys.argv[1]}/{img}"><div class=p><div class=s>{small}</div><div class=b>{big}</div><div class=t>{tag}</div></div>""")
        pg.goto("file://" + f); pg.evaluate("document.fonts.ready"); pg.screenshot(path=f"{sys.argv[2]}/prodolzhim-oblozhka-{k}.jpg", type="jpeg", quality=93)
