#!/usr/bin/env python3
"""Covers for the 4 hook reels: a frame + a challenge headline inside the 3:4 grid crop (y 240-1680).

    python3 covers.py FRAMES_DIR OUT_DIR   (frames: h1.png..h4.png, 1080x1920)
"""
import base64, sys
from playwright.sync_api import sync_playwright

HL = "#6FF0C8"
COVERS = {  # small line, big accent, last line, vertical position of the text block
    "h1": ("ты всё ещё", "проверяешь", "щётку ребёнка?", "bottom"),
    "h2": ("дочь просит телефон,", "чтобы почистить", "зубы", "bottom"),
    "h3": ("нейросеть сделает приложение за вечер.", "а кто откроет", "его завтра?", "bottom"),
    "h4": ("ей 10 лет, и её", "никто", "не заставляет чистить зубы", "top"),
}


def html(img, small, big, tag, pos):
    y = "top:300px" if pos == "top" else "bottom:270px"
    return f"""<html><head><meta charset='utf-8'><style>*{{margin:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
.bg{{position:absolute;inset:0;background:url(data:image/png;base64,{img}) center/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient({'180deg' if pos=='top' else '0deg'},rgba(6,20,17,.88) 0%,rgba(6,20,17,.55) 38%,rgba(6,20,17,0) 62%)}}
.t{{position:absolute;left:70px;right:70px;{y};text-align:center;font-family:Unbounded}}
.s{{font:800 54px/1.2 Unbounded;color:#fff;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.7)}}
.b{{font:900 118px/1.02 Unbounded;color:{HL};letter-spacing:-4px;margin:14px 0;-webkit-text-stroke:8px #0B2A24;paint-order:stroke fill}}
.g{{display:inline-block;background:{HL};color:#14201C;font:800 48px/1.15 Unbounded;padding:14px 26px;border-radius:18px}}
</style></head><body><div class=bg></div><div class=sh></div>
<div class=t><div class=s>{small}</div><div class=b>{big}</div><div class=g>{tag}</div></div></body></html>"""


def main(frames, out):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for k, (s, bg, t, pos) in COVERS.items():
            img = base64.b64encode(open(f"{frames}/{k}.png", "rb").read()).decode()
            pg.set_content(html(img, s, bg, t, pos))
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=f"{out}/haydelin-oblozhka-{k[1]}.jpg", type="jpeg", quality=92)
        b.close()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
