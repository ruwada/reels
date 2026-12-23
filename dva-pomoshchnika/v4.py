#!/usr/bin/env python3
"""«Два помощника»: 3 hooks + one body, cloned voice, code scenes + Pexels + the user's own shots.
python3 v4.py 1|2|3 TTS_DIR BROLL_DIR CACHE_DIR OUT [stills t1,t2..]   (engine: ../blokirovka-huki/v3/v3.html, sounds: v3.py)"""
import json, os, subprocess, sys
import numpy as np
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); V3 = HERE + "/../blokirovka-huki/v3"
sys.path[:0] = [V3, HERE + "/../tools"]
from v3 import sfx, noise, SR; from pop_subs import plan
from scenes import V, JS, CSS
PAUSE = {"по-другому.": .12, "помощника.": .15, "остановились.": .12, "заметки.": .2, "закрывать.": .35, "пустой.": .12, "проектом».": .3, "места.": .3, "продолжает.": .22, "профиля.": .25}


def load(d, n, pauses):
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{d}/{n}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    w = json.load(open(f"{d}/{n}.json")); parts, prev, off, out = [], 0, 0.0, []
    for i, x in enumerate(w):
        out.append({"w": x["w"], "s": x["s"] + off, "e": x["e"] + off})
        if x["w"] in pauses and i + 1 < len(w):   # cut at the quietest 10 ms between the words
            a, b = int((x["e"] - .08) * SR), int((w[i + 1]["s"] + .06) * SR); h = SR // 100
            c = a + h * int(np.argmin([np.abs(y[k:k + h]).mean() for k in range(a, b, h)])) + h // 2
            parts += [fade(y[prev:c]), np.zeros(int(pauses[x["w"]] * SR), np.float32)]; prev = c; off += pauses[x["w"]]
    parts.append(fade(y[prev:])); return np.concatenate(parts), out


def fade(y):
    y = y.copy(); n = SR // 125; y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return y


def main(v, tts, broll, cache, out, stills=None):
    P = V[v]; h, hw = load(tts, "h" + v, {}); b, bw = load(tts, "body", PAUSE); gap = .3
    h = h[:int((hw[-1]["e"] + .05) * SR)]; o = len(h) / SR + gap; total = o + bw[-1]["e"] + 1.3
    B = {f"{x['w'].strip('«».,:?!').lower()}{'' if i == 0 else i}": x["s"] + o for x, i in idx(bw)}; H = {f"{x['w'].strip('«».,:?!').lower()}{'' if i == 0 else i}": x["s"] for x, i in idx(hw)}
    words = [dict(x) for x in hw] + [{"w": x["w"], "s": x["s"] + o, "e": x["e"] + o} for x in bw]; words[len(hw) - 1]["cut"] = o - .05
    W2 = []
    for x in words:
        x["w"] = x["w"].strip("«»").replace("».", ".")
        if x["w"] == "двадцать": x["w"] = "21"
        elif x["w"] == "один" and W2 and W2[-1]["w"] == "21": W2[-1]["e"] = x["e"]; continue
        W2.append(x)
    en = [[a if isinstance(a, (int, float)) else (H.get(a[2:]) if a[:2] == "h:" else B[a]), s] for a, s in P["en"]]
    en = [[a, en[i + 1][0] if i + 1 < len(en) else total, s] for i, (a, s) in enumerate(en)]
    W = f"{out}/v4-{v}"; os.makedirs(W, exist_ok=True)
    D = {"subs": [{"w": w, "k": k, "a": a, "b": e} for w, k, a, e in plan(W2, total)], "en": en, "subTop": 1215, "clips": {}, "B": B, "H": H, "total": total, "o": o}
    for n, (f, vf) in P["clips"].items():
        q = f"{W}/clips/{n}"
        if not os.path.isdir(q):
            os.makedirs(q); f, _, ss = f.partition("@")
            subprocess.run(["ffmpeg", "-v", "error", "-ss", ss or "0", "-t", "5", "-i", f"{broll}/{f}.mp4" if f[0].isdigit() else f"{cache}/{f}.mov", "-vf", vf + ",fps=30", "-q:v", "2", f"{q}/%04d.jpg"], check=True)
        D["clips"][n] = len(os.listdir(q))
    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in P["col"].items()) + "}"
    html = open(V3 + "/v3.html").read().replace("/*VARIANT*/", f"D={json.dumps(D, ensure_ascii=False)};const B=D.B,H=D.H,N={v},SFX=[];\n" + JS + P["js"]).replace("<style>", "<style>" + css, 1).replace("</style>", CSS + "</style>", 1)
    open(f"{W}/index.html", "w").write(html); print(v, f"{total:.2f} body@{o:.2f}")
    with sync_playwright() as pw:
        pg = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--allow-file-access-from-files"]).new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: print("ERR", e)); pg.goto(f"file://{W}/index.html"); pg.evaluate("document.fonts.ready")
        if stills:
            ts = [float(t) for t in stills.split(",")] if "," in stills else list(np.arange(0.05, total, float(stills)))
            for t in ts: pg.evaluate(f"seek({t})"); pg.screenshot(path=f"{W}/s_{t:05.2f}.jpg", type="jpeg", quality=70)
            return
        y = np.concatenate([h, np.zeros(int(gap * SR), np.float32), b, np.zeros(SR * 2, np.float32)])
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "highpass=f=70,loudnorm=I=-14.5:TP=-2:LRA=7", "-ar", str(SR), "-f", "f32le", "-"], input=y.tobytes(), capture_output=True, check=True).stdout
        mx = np.frombuffer(r, np.float32).copy()
        for a, k in pg.evaluate("SFX"):
            s = sfx(k) * .8; i = max(0, round(a * SR)); s = s[:max(0, len(mx) - i)]; mx[i:i + len(s)] += s
        mx += noise(len(mx), 90, 900) * .004; mx = np.clip(mx[:round(total * SR)], -.98, .98)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-threads", "2",
            "-vf", "scale=in_range=pc:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", f"{W}/video.mp4"], stdin=subprocess.PIPE)
        for f in range(round(total * 30)):
            pg.evaluate(f"seek({f / 30})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=95))
        ff.stdin.close(); assert ff.wait() == 0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/video.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "alimiter=limit=0.89",
        "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{W}/{P['name']}.mp4"], input=mx.astype(np.float32).tobytes(), check=True)


def idx(ws):
    n = {}
    for x in ws:
        k = x["w"].strip("«».,:?!").lower(); i = n.get(k, 0); n[k] = i + 1; yield x, i


if __name__ == "__main__":
    main(*sys.argv[1:])
