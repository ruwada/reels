#!/usr/bin/env python3
"""Two graphic inserts per reel: real Rattle code (README of anthropics/rattle) and the "10x" goal.

    python3 cards.py OUT_DIR h1 [h2 ...]    # needs OUT_DIR/cards.json from build.py
"""
import json, os, subprocess, sys
from playwright.sync_api import sync_playwright
from build import LOOK

CSS = """*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#15161D;color:#ECEDF3;font-family:Manrope}
.bg{position:absolute;inset:0;background:radial-gradient(900px 700px at 80% 10%,color-mix(in srgb,var(--c) 22%,transparent),transparent 70%)}
.h{position:absolute;left:70px;right:70px;top:250px;font:800 62px/1.12 Unbounded;letter-spacing:-2px}
.h i{font-style:normal;color:var(--c)}
.win{position:absolute;left:50px;right:50px;top:450px;background:#1E2029;border-radius:30px;border:2px solid #33364A;padding:34px 0 30px}
.t{font:700 28px Manrope;color:#8C90A6;padding:0 40px 22px;border-bottom:2px solid #2B2E3D;margin-bottom:22px}
.l{font:800 33px/1.0 'JetBrains Mono';padding:15px 40px;white-space:pre;color:#B9BDD0;position:relative}
.l b{position:absolute;inset:0;background:var(--c);opacity:0;z-index:0;border-radius:8px;margin:0 16px}
.l span{position:relative}
.note{position:absolute;left:70px;font:800 40px/1.2 Manrope;color:#14151C;background:var(--c);border-radius:18px;padding:16px 26px}
.ok{position:absolute;left:70px;right:70px;top:1105px;text-align:center;font:800 64px/1 Unbounded;color:#14151C;background:var(--c);border-radius:28px;padding:38px 0}
.row{position:absolute;left:70px;right:70px}.row p{font:800 46px Manrope;margin-bottom:22px}
.bar{height:110px;border-radius:26px;background:#2A2D3B;overflow:hidden}.bar div{height:100%;border-radius:26px}
.x{position:absolute;left:70px;top:905px;font:900 220px/1 Unbounded;letter-spacing:-12px;color:var(--c)}
.g{position:absolute;left:74px;top:1150px;font:700 42px Manrope;color:#A9ADC0}"""
CODE = """<div class=bg></div><div class=h>Требования пишут <i>прямо в коде</i></div>
<div class=win><div class=t>Rattle · пример из репозитория</div>
<div class=l><span>pub fn at(&amp;self, index: usize)</span></div><div class=l><span>  -&gt; &amp;T</span></div>
<div class=l id=r><b></b><span>requires {</span></div><div class=l id=r2><b></b><span>  index &lt; length self.now }</span></div>
<div class=l id=e><b></b><span>ensures {</span></div><div class=l id=e2><b></b><span>  specs.IsAt self.now index …}</span></div></div>
<div class=note id=n1 style="top:985px">что должно быть на входе</div>
<div class=note id=n2 style="top:985px;left:auto;right:70px">что гарантирует результат</div>
<div class=ok id=ok>✓ доказано</div>
<script>{
const c=(x,a,d)=>{x=Math.min(1,Math.max(0,(x-a)/d));return 1-Math.pow(1-x,3)};
const T=TIMES;const $=i=>document.getElementById(i);
window.seek=t=>{const r=c(t,T.req,.3),e=c(t,T.ens+.55,.3),o=c(t,T.ok,.25);
for(const i of['r','r2'])$(i).firstChild.style.opacity=.32*r*(1-.6*e);for(const i of['e','e2'])$(i).firstChild.style.opacity=.32*e;
$('n1').style.opacity=r*(1-e);$('n1').style.transform=`translateY(${30*(1-r)}px)`;
$('n2').style.opacity=e*(1-o);$('n2').style.transform=`translateY(${30*(1-e)}px)`;
$('ok').style.opacity=o;$('ok').style.transform=`scale(${1.35-.35*o})`;$('ok').style.top='1000px';
document.querySelector('.win').style.transform=`translateY(${60*(1-c(t,0,.45))}px) scale(${1+.012*t/7})`}}</script>"""
SPEED = """<div class=bg></div><div class=h>Сборка программы <i>во время разработки</i></div>
<div class=row style="top:470px"><p>Rust</p><div class=bar><div id=a style="background:#7A7F96"></div></div></div>
<div class=row style="top:680px"><p>Rattle</p><div class=bar><div id=b style="background:var(--c)"></div></div></div>
<div class=x id=x>×10</div><div class=g id=g>цель разработчиков, а не готовый результат</div>
<script>{const c=(x,a,d)=>{x=Math.min(1,Math.max(0,(x-a)/d));return 1-Math.pow(1-x,3)};const $=i=>document.getElementById(i);
window.seek=t=>{$('a').style.width=Math.max(11,100*c(t,.2,2.4)*1)+'%';$('b').style.width=(11*c(t,.2,.4)).toFixed(2)+'%';
const o=c(t,1.2,.25);$('x').style.opacity=o;$('x').style.transform=`scale(${1.3-.3*o})`;$('x').style.transformOrigin='left center';$('g').style.opacity=c(t,1.6,.3)}}</script>"""


def shoot(page, body, color, secs, out):
    page.set_content(f"<html><head><meta charset=utf-8><style>:root{{--c:{color}}}{CSS}</style></head><body>{body}</body></html>")
    page.evaluate("document.fonts.ready")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-",
                          "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-vf",
                          "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", out], stdin=subprocess.PIPE)
    for f in range(round(secs * 30)):
        page.evaluate(f"seek({f / 30})")
        p.stdin.write(page.screenshot(type="jpeg", quality=95))
    p.stdin.close(); p.wait()


def main(out, hooks):
    T = json.load(open(f"{out}/cards.json"))["code"]
    os.makedirs(f"{out}/cards", exist_ok=True)
    with sync_playwright() as pw:
        page = pw.chromium.launch(executable_path=os.environ.get("CHROME", "/opt/pw-browsers/chromium")).new_page(viewport={"width": 1080, "height": 1920})
        for h in hooks:
            if "--speed-only" not in sys.argv:
                shoot(page, CODE.replace("TIMES", json.dumps(T)), LOOK[h][0], T["end"] + 0.2, f"{out}/cards/{h}-code.mp4")
            shoot(page, SPEED, LOOK[h][0], 3.5, f"{out}/cards/{h}-speed.mp4")


if __name__ == "__main__":
    main(sys.argv[1], [a for a in sys.argv[2:] if a[0] == "h"])
