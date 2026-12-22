#!/usr/bin/env python3
"""Covers: a real frame + a challenge headline inside the 3:4 grid crop.  python3 covers.py FRAMES_DIR OUT_DIR"""
import base64, sys
from playwright.sync_api import sync_playwright
from build import LOOK

COVERS = {
    "h1": ("создатели Claude сделали", "свой язык", "и вот зачем"),
    "h2": ("весь код напишут", "нейросети", "а что останется тебе?"),
    "h3": ("код теперь можно", "доказать", "как теорему"),
    "h4": ("нейросеть пишет код", "а кто его", "проверит?"),
    "h5": ("ты всё ещё", "веришь", "нейросети на слово?"),
}


def html(img, c, small, big, tag):
    fs = min(150, int(940 / (len(big) * 0.80)))
    return f"""<html><head><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden}}
.bg{{position:absolute;inset:0;background:url(data:image/png;base64,{img}) center/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(0deg,rgba(14,15,21,.94) 0%,rgba(14,15,21,.8) 30%,rgba(14,15,21,0) 58%)}}
.t{{position:absolute;left:60px;right:60px;bottom:290px;text-align:center}}
.s{{font:800 52px/1.2 Unbounded;color:#fff;letter-spacing:-2px}}
.b{{font:900 {fs}px/1.05 Unbounded;color:{c};letter-spacing:-5px;margin:16px 0 24px}}
.g{{display:inline-block;background:{c};color:#14151C;font:800 50px/1.15 Unbounded;letter-spacing:-1px;padding:18px 30px;border-radius:20px}}
</style></head><body><div class=bg></div><div class=sh></div><div class=t><div class=s>{small}</div><div class=b>{big}</div><div class=g>{tag}</div></div></body></html>"""


def main(frames, out):
    with sync_playwright() as p:
        pg = p.chromium.launch(executable_path="/opt/pw-browsers/chromium").new_page(viewport={"width": 1080, "height": 1920})
        for k, v in COVERS.items():
            img = base64.b64encode(open(f"{frames}/{k}.png", "rb").read()).decode()
            pg.set_content(html(img, LOOK[k][0], *v))
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=f"{out}/rattle-oblozhka-{k[1]}.jpg", type="jpeg", quality=93)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
