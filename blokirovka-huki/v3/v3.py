#!/usr/bin/env python3
"""Version 3: code animation + the user's own shots (top crop, no keyboard) + Pexels clips.   python3 v3.py 1|2|3 SRC OUT [stills t1,t2..]"""
import json, os, subprocess, sys
import numpy as np
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE + "/../../tools")
from segs import SEG, GAIN; from build import AT, FIX; from pop_subs import plan
import variants
SR = 48000
SEG = {**SEG, "loc": ("1111", 16.63, 18.8300), "ctx": ("1112", 72.33, 74.30), "ctx2": ("1112", 75.22, 75.92)}
AT = {**AT, ("1111", 41.51): "всё.", ("1111", 42.59): "удалённом", ("1112", 75.33): "проектах."}


def audio(src, n):
    s, a, b = SEG[n]; d = b - a
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a}", "-t", f"{d}", "-i", f"{src}/{s}.mov", "-map", "0:a:0", "-af",
        f"volume={GAIN[s]}dB,highpass=f=80,afade=t=in:d=0.02,afade=t=out:st={d-.03}:d=0.03", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32)


def lay(items, src):
    """items: segment names or seconds of silence -> words, starts, total, voice"""
    t, words, at, seg, parts, used = 0.0, [], {}, {}, [], set()
    for n in items:
        if not isinstance(n, str):
            t += n; parts.append(np.zeros(round(n * SR), np.float32)); continue
        s, a, b = SEG[n]; seg[n] = t
        for w in json.load(open(f"{src}/tr/IMG_{s}/words.json")):
            if a - .3 <= w["s"] < b - .05 and (w["s"] >= a - .05 or w["e"] > a + .1) and (s, w["s"]) not in used:
                used.add((s, w["s"])); k = (s, round(w["s"], 2)); x = max(w["s"], a) - a + t; at[k] = x
                txt = AT.get(k, FIX.get(w["w"], w["w"]))
                if txt and " " in txt:
                    p, txt = txt.split(" "); words.append({"w": p, "s": round(x, 3), "e": round(x + .06, 3)}); x += .06
                if txt:
                    words.append({"w": txt, "s": round(x, 3), "e": round(max(min(w["e"], b) - a + t, x + .1), 3)})
        words[-1]["cut"] = t + b - a
        v = audio(src, n); parts.append(v); t += len(v) / SR
    return words, at, seg, t, np.concatenate(parts)


rng = np.random.default_rng(3)
def env(n, a, d): x = np.arange(n) / SR; return np.minimum(1, x / a) * np.exp(-x / d)
def noise(n, lo, hi):
    f = np.fft.rfft(rng.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR); f[(q < lo) | (q > hi)] = 0
    y = np.fft.irfft(f, n); return y / np.abs(y).max()
def sfx(kind):
    if kind == "key": n = 2600; return (noise(n, 900, 5200) * env(n, .0008, .008) + .5 * noise(n, 150, 500) * env(n, .001, .012)) * .11
    if kind == "send": n = 9000; x = np.arange(n) / SR; return np.sin(2 * np.pi * (420 + 900 * x * 3) * x) * env(n, .004, .045) * .09
    if kind == "pop": n = 6000; x = np.arange(n) / SR; return np.sin(2 * np.pi * 330 * np.exp(-x * 9) * x * 2) * env(n, .002, .03) * .13
    if kind == "drop": n = 12000; x = np.arange(n) / SR; return (np.sin(2 * np.pi * 95 * x) * env(n, .002, .07) + .25 * noise(n, 200, 900) * env(n, .002, .03)) * .2
    if kind == "paper": n = 14000; return noise(n, 1800, 7000) * np.hanning(n) * .05
    if kind == "whoosh": n = 16000; return noise(n, 250, 1800) * np.hanning(n) ** 2 * .07
    if kind == "lock": n = 7000; return (noise(n, 1200, 4000) * env(n, .001, .012) + np.roll(noise(n, 500, 2500) * env(n, .001, .02), 3400)) * .13


def main(v, src, out, stills=None):
    V = variants.V[v]; words, at, seg, total, voice = lay(V["cut"], src)
    d = V["build"](lambda s, x: at[(s, x)], seg, total); W = f"{out}/v3-{v}"; os.makedirs(W, exist_ok=True)
    d["T"].update(total=total); D = {"subs": [{"w": w, "k": k, "a": a, "b": b} for w, k, a, b in plan(words, total)], "en": d["en"], "subTop": V["subTop"], "clips": {}, "T": d["T"]}
    for n, (f, vf) in V["clips"].items():
        q = f"{W}/clips/{n}"
        if not os.path.isdir(q):
            os.makedirs(q); f, _, ss = f.partition("@")
            subprocess.run(["ffmpeg", "-v", "error", "-ss", ss or "0", "-t", "7", "-i", f"{src}/broll3/{f}.mp4" if f[0].isdigit() else f"{out}/cache/{f}.mov", "-vf", vf + ",fps=30", "-q:v", "2", f"{q}/%04d.jpg"], check=True)
        D["clips"][n] = len(os.listdir(q))
    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in V["col"].items()) + "}"
    html = open(f"{HERE}/v3.html").read().replace("/*VARIANT*/", f"D={json.dumps(D, ensure_ascii=False)};const T=D.T;\n" + V["js"]).replace("<style>", "<style>" + css, 1)
    open(f"{W}/index.html", "w").write(html)
    print(v, f"{total:.2f}", {k: round(x, 2) for k, x in seg.items()}, " ".join(f"{w['w']}@{w['s']:.1f}" for w in words))
    with sync_playwright() as pw:
        pg = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--allow-file-access-from-files"]).new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: print("ERR", e)); pg.goto(f"file://{W}/index.html"); pg.evaluate("document.fonts.ready")
        if stills:
            for t in map(float, stills.split(",")):
                pg.evaluate(f"seek({t})"); pg.screenshot(path=f"{W}/s_{t:05.2f}.jpg", type="jpeg", quality=80)
            return
        mx = np.concatenate([voice, np.zeros(SR)])
        for a, k in d["sfx"]:
            y = sfx(k); i = round(a * SR); mx[i:i + len(y)] += y[:len(mx) - i]
        mx += noise(len(mx), 90, 900) * .0045  # room tone, so the pauses are not digital silence
        mx = np.clip(mx[:round(total * SR)], -.98, .98)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-threads", "2",
            "-vf", "scale=in_range=pc:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", f"{W}/video.mp4"], stdin=subprocess.PIPE)
        for f in range(round(total * 30)):
            pg.evaluate(f"seek({f / 30})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=95))
        ff.stdin.close(); assert ff.wait() == 0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/video.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "alimiter=limit=0.89",
        "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{W}/{V['name']}.mp4"], input=mx.astype(np.float32).tobytes(), check=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
