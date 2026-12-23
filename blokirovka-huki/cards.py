#!/usr/bin/env python3
"""Two graphic inserts per reel: what the user's Harness does, and "продолжим" in a new session.  python3 cards.py OUT_DIR h1 [h2 ...]"""
import json, os, subprocess, sys
from playwright.sync_api import sync_playwright
from build import LOOK

SKIN = {"h1": ("#0E1524", "#EAF1FB", "#18233A"), "h2": ("#F1EEE3", "#16181D", "#FFFFFF"),
        "h3": ("#1B1610", "#FBF3E6", "#2A2218"), "h4": ("#0B1F1D", "#E9F7F4", "#12302C")}  # background, text, panel
CSS = """*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:var(--bg);color:var(--fg);font-family:Manrope}
.h{position:absolute;left:70px;right:70px;top:230px;font:800 74px/1.1 Unbounded;letter-spacing:-3px}
.h i{font-style:normal;background:var(--c);color:#14151C;border-radius:18px;padding:0 20px}
.r{position:absolute;left:60px;right:60px;height:138px;border-radius:32px;background:var(--p);display:flex;align-items:center;gap:30px;padding:0 34px;font:800 45px/1.15 Manrope}
.r b{flex:none;width:70px;height:70px;border-radius:22px;background:var(--c);color:#14151C;font:900 40px/70px Manrope;text-align:center}
.w{position:absolute;left:60px;right:60px;top:430px;border-radius:40px;background:var(--p);padding:44px 44px 50px;height:760px}
.w small{font:700 34px Manrope;opacity:.6}.q{margin:34px 0 44px;border:4px solid var(--c);border-radius:26px;padding:30px 34px;font:800 62px/1.1 Unbounded;height:134px;letter-spacing:-2px}
.a{font:800 47px/1.2 Manrope;margin-bottom:30px;display:flex;gap:24px}.a b{color:var(--c);-webkit-text-stroke:var(--st)}"""
JS = "const c=(x,a,d)=>{x=Math.min(1,Math.max(0,(x-a)/d));return 1-Math.pow(1-x,3)};const T=%s;"
ROWS = ["Раздаёт задачи сам", "Сохраняет контекст", "Подбирает модель под задачу", "Управляет исполнителями", "Проверяет результат"]


def lst(T):
    rows = "".join(f'<div class=r style="top:{430 + i * 160}px"><b>✓</b><span>{r}</span></div>' for i, r in enumerate(ROWS))
    return f"<div class=h>Что делает <i>Harness</i></div>{rows}<script>{{{JS % json.dumps(T)}" + """
const R=[...document.querySelectorAll('.r')];window.seek=t=>R.forEach((r,i)=>{const o=c(t,T[i],.35);r.style.opacity=.16+.84*o;r.style.transform=`translateX(${60*(1-o)}px)`;
r.firstChild.style.transform=`scale(${o})`})}</script>"""


def new(T):
    a = "".join(f"<div class=a><b>✓</b>{x}</div>" for x in ("где остановились", "что уже решили", "что делать дальше"))
    return f"<div class=h>Новая сессия</div><div class=w><small>твоё сообщение</small><div class=q id=q></div>{a}</div><script>{{{JS % json.dumps(T)}" + """
const s='продолжим',A=[...document.querySelectorAll('.a')];window.seek=t=>{const n=Math.round(s.length*Math.min(1,Math.max(0,(t-T[0])/.55)));
document.getElementById('q').textContent=s.slice(0,n)+((t*2%1<.5)?'|':'');A.forEach((e,i)=>{const o=c(t,T[1]-.25+i*.28,.3);e.style.opacity=o;e.style.transform=`translateY(${40*(1-o)}px)`})}}</script>"""


def main(out, reels):
    os.makedirs(f"{out}/cards", exist_ok=True)
    with sync_playwright() as pw:
        pg = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium").new_page(viewport={"width": 1080, "height": 1920})
        for r in reels:
            bg, fg, p = SKIN[r]
            for n, T in json.load(open(f"{out}/{r}/cards.json")).items():
                pg.set_content(f"<html><head><meta charset=utf-8><style>:root{{--c:{LOOK[r][0]};--bg:{bg};--fg:{fg};--p:{p};--st:{'2px #14151C' if r == 'h2' else '0'}}}{CSS}</style></head><body>{lst(T) if n == 'list' else new(T)}</body></html>")
                pg.evaluate("document.fonts.ready")
                ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-crf", "12",
                                       "-preset", "veryfast", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", f"{out}/cards/{r}-{n}.mp4"], stdin=subprocess.PIPE)
                for f in range(round((T[-1] + 0.2) * 30)):
                    pg.evaluate(f"seek({f / 30})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=95))
                ff.stdin.close(); assert ff.wait() == 0


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
