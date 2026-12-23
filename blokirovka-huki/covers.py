#!/usr/bin/env python3
"""Covers: a frame + a challenge headline inside the 3:4 grid crop.   python3 covers.py FRAMES_DIR OUT_DIR"""
import base64, sys
from playwright.sync_api import sync_playwright
from build import LOOK

COVERS = {"h1": ("claude закроет аккаунт", "и что?", "проекты останутся у тебя"), "h2": ("бан в claude", "не страшен", "если сделать 2 вещи"),
          "h3": ("завтра закроют аккаунт", "что останется", "у тебя?"), "h4": ("нейросеть всё забыла?", "скажи ей", "«продолжим»")}


def main(frames, out):
    with sync_playwright() as p:
        pg = p.chromium.launch(executable_path="/opt/pw-browsers/chromium").new_page(viewport={"width": 1080, "height": 1920})
        for k, (small, big, tag) in COVERS.items():
            img, c = base64.b64encode(open(f"{frames}/{k}.png", "rb").read()).decode(), LOOK[k][0]
            fs = min(150, int(940 / (len(big) * 0.80)))
            pg.set_content(f"""<html><head><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden}}
.bg{{position:absolute;inset:0;background:url(data:image/png;base64,{img}) center/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(0deg,rgba(14,15,21,.95) 0%,rgba(14,15,21,.85) 34%,rgba(14,15,21,.1) 62%)}}
.t{{position:absolute;left:60px;right:60px;bottom:320px;text-align:center}}.s{{font:800 54px/1.2 Unbounded;color:#fff;letter-spacing:-2px}}
.b{{font:900 {fs}px/1.05 Unbounded;color:{c};letter-spacing:-5px;margin:16px 0 26px}}
.g{{display:inline-block;background:{c};color:#14151C;font:800 48px/1.15 Unbounded;letter-spacing:-1px;padding:18px 30px;border-radius:20px}}</style></head>
<body><div class=bg></div><div class=sh></div><div class=t><div class=s>{small}</div><div class=b>{big}</div><div class=g>{tag}</div></div></body></html>""")
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=f"{out}/blokirovka-oblozhka-{k[1]}.jpg", type="jpeg", quality=93)


if __name__ == "__main__":
    main(*sys.argv[1:3])
