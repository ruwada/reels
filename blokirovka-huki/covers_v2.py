#!/usr/bin/env python3
"""Covers of version 2: the headline of the card at second 0.   python3 covers_v2.py FRAMES_DIR OUT_DIR"""
import base64, sys
from playwright.sync_api import sync_playwright

COVERS = {"a": ("a", "#F4F0E6", "#17181C", "#C42A20", "аккаунт закрыли.", "что у тебя<br>останется?", 122),
          "b": ("b", "#101A33", "#F3F6FF", "#FFB02E", "одна копия", "= 0 копий", 144),
          "v": ("v", "#071412", "#E9F7F4", "#3DE0C0", "одно слово,", "и работа<br>идёт", 150)}


def main(frames, out):
    with sync_playwright() as p:
        pg = p.chromium.launch(executable_path="/opt/pw-browsers/chromium").new_page(viewport={"width": 1080, "height": 1920})
        for k, (fr, bg, ink, hl, small, big, fs) in COVERS.items():
            img = base64.b64encode(open(f"{frames}/{fr}.png", "rb").read()).decode()
            pg.set_content(f"""<html><head><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;
background:url(data:image/png;base64,{img}) center/cover}}.p{{position:absolute;left:0;right:0;top:0;height:1130px;background:{bg};border-radius:0 0 56px 56px;box-shadow:0 14px 50px rgba(0,0,0,.5);
display:flex;flex-direction:column;justify-content:center;padding-top:240px;text-align:center;font-family:Unbounded;font-weight:900}}
.s{{font-size:74px;letter-spacing:-3px;color:{ink}}}.b{{font-size:{fs}px;line-height:1.08;letter-spacing:-7px;color:{hl};margin-top:34px}}</style></head>
<body><div class=p><div class=s>{small}</div><div class=b>{big}</div></div></body></html>""")
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=f"{out}/blokirovka-v2-oblozhka-{k}.jpg", type="jpeg", quality=93)


if __name__ == "__main__":
    main(*sys.argv[1:3])
