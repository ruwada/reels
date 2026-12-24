#!/usr/bin/env python3
"""Covers with his own face. python3 covers5.py CACHE_DIR DEST_DIR"""
import subprocess, sys
from playwright.sync_api import sync_playwright
C = {"1": (.95, "#2F4BFF", "#fff", "опять<br>с нуля?", "нейросеть забыла твой проект", 168), "2": (.9, "#FF6A3D", "#1C0F0A", "1 фраза", "вместо объяснений в новом чате", 178), "3": (3.9, "#B3122B", "#FFF3DC", "один чат<br>на всё?", "ты сам мешаешь нейросети", 150),
     "4": (1.8, "#FFD23F", "#17140A", "забирай<br>2 агентов", "большие проекты без потери контекста", 142)}
with sync_playwright() as p:
    pg = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--allow-file-access-from-files"]).new_page(viewport={"width": 1080, "height": 1920})
    for k, (t, bg, on, big, small, fs) in C.items():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", f"{sys.argv[1]}/f{2 if k == "4" else k}.mov", "-frames:v", "1", "-vf", "crop=950:1688:65:24,scale=1080:1920:flags=lanczos,unsharp=5:5:.5", "-q:v", "1", f"{sys.argv[1]}/cov{k}.jpg"], check=True)
        f = f"{sys.argv[1]}/cover{k}.html"
        open(f, "w").write(f"""<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Unbounded;text-align:center}}
img{{position:absolute;left:0;top:-250px;width:1080px;height:1920px}}.p{{position:absolute;left:0;right:0;bottom:0;height:760px;background:{bg};color:{on};border-radius:70px 70px 0 0;padding-top:70px}}
.b{{font-weight:900;font-size:{fs}px;line-height:1.04;letter-spacing:-9px;word-spacing:16px}}.t{{display:inline-block;margin-top:34px;font:800 46px/1.2 Manrope;background:{on};color:{bg};border-radius:26px;padding:22px 34px}}</style>
<img src="cov{k}.jpg"><div class=p><div class=b>{big}</div><div class=t>{small}</div></div>""")
        pg.goto("file://" + f); pg.evaluate("document.fonts.ready"); pg.screenshot(path=f"{sys.argv[2]}/svoi-kadry-oblozhka-{k}.jpg", type="jpeg", quality=93)
