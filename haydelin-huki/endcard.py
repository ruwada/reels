#!/usr/bin/env python3
"""End card: the app's store card from the parents' how-to video + a 'download and review' line.

    python3 endcard.py INSTRUCTION_V4_MP4 SRC_DIR   -> SRC_DIR/endcard.mp4 (+ tr/endcard/words.json = [])
The how-to's last frame has its subtitle at the bottom; we cut it off and continue the background.
"""
import base64, json, os, subprocess, sys
from playwright.sync_api import sync_playwright

HL = "#6FF0C8"
DUR = 4.0


def main(v4, src):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                       "-of", "csv=p=0", v4]))
    still = f"{src}/endcard_bg.png"
    # keep y<1330 (icon, name, store badges), refill below with the gradient stretched from the band above
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{d - 0.6:.2f}", "-i", v4, "-filter_complex",
                    "[0:v]split[a][b];[a]crop=1080:1330:0:0[top];[b]crop=1080:40:0:1290,scale=1080:590,"
                    "gblur=sigma=20[bot];[top][bot]vstack", "-frames:v", "1", still], check=True)
    img = base64.b64encode(open(still, "rb").read()).decode()
    html = f"""<html><head><meta charset='utf-8'><style>*{{margin:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
.bg{{position:absolute;inset:0;background:url(data:image/png;base64,{img}) center/cover}}
.t{{position:absolute;left:60px;right:60px;top:1360px;text-align:center}}
.s{{font:800 50px/1.2 Unbounded;color:#fff;letter-spacing:-1px}}
.b{{font:900 112px/1.02 Unbounded;color:{HL};letter-spacing:-4px;margin:12px 0}}
.g{{display:inline-block;background:{HL};color:#14201C;font:800 46px/1.15 Unbounded;padding:14px 28px;border-radius:18px}}
</style></head><body><div class=bg></div><div class=t><div class=s>проверь на своих детях</div>
<div class=b>скачай</div><div class=g>и напиши отзыв</div></div></body></html>"""
    png = f"{src}/endcard.png"
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(html)
        pg.evaluate("document.fonts.ready")
        pg.screenshot(path=png)
        b.close()
    n = int(DUR * 30)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-filter_complex",
                    f"[0:v]scale=2160:3840,zoompan=z='1+0.04*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2'"
                    f":d=1:s=1080x1920:fps=30,fade=t=in:d=0.25[v]",
                    "-map", "[v]", "-map", "1:a", "-t", f"{DUR}", "-c:v", "libx264", "-crf", "14",
                    "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f"{src}/endcard.mov"], check=True)
    os.makedirs(f"{src}/tr/endcard", exist_ok=True)
    json.dump([], open(f"{src}/tr/endcard/words.json", "w"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
