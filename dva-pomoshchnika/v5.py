#!/usr/bin/env python3
"""«Два помощника», version with the user's own shots: 3 face hooks + his laptop takes (screen replaced by a drawn chat) + Pexels + animation.
His voice everywhere; the pay-off and the way to get the guide are from the cloned voice (not recorded by him).
python3 v5.py 1|2|3 CACHE_DIR(prep.py) TTS_DIR BROLL_DIR OUT [stills t1,t2..|step]
FULL=1: the whole text in the cloned voice (full3.mp3 from tts_full.py); the pictures are re-timed: his lips follow the words, his hand follows the phrases."""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V3 = HERE + "/../blokirovka-huki/v3"
sys.path[:0] = [V3, HERE + "/../tools"]
from v3 import sfx, noise, SR; from pop_subs import plan
from prep import SEG
from scenes5 import V, JS, CSS, SUB
# words of every segment: text, start, end (seconds of the source / of body.mp3)
T = {
 "f1": "опять:5.73:5.97 объясняешь:5.97:6.53 нейросети:6.53:7.13 свой:7.13:7.41 проект:7.41:7.80 с:7.80:7.88 нуля?:7.88:8.13",
 "f2": "новый:.39:.63 чат.:.63:.97 одна:.99:1.39 фраза.:1.39:1.79 и:1.79:1.99 нейросеть:1.99:2.63 уже:2.63:2.83 знает,:2.83:3.19 на:3.19:3.35 чём:3.35:3.55 мы:3.55:3.71 остановились:3.71:4.31",
 "f3": "перестань:8.22:8.62 работать:8.62:9.06 с:9.06:9.18 нейросетью:9.18:9.82 в:9.82:9.98 одном:9.98:10.26 длинном:10.26:10.74 чате.:10.74:11.08 ты:11.58:11.70 сам:11.70:11.90 ей:11.90:12.10 мешаешь:12.10:12.60",
 "a1": "обычно:1.83:2.19 как?:2.19:2.40 чат:2.62:2.87 заполнился:2.87:3.66", "a2": "он:4.24:4.37 начинает:4.37:4.85 путаться,:4.85:5.29 галлюцинировать:5.29:6.12",
 "b": "открываешь:6.52:7.17 новый:7.17:7.49 чат,:7.49:7.73 а:7.73:7.85 там:7.85:8.05 пусто.:8.05:8.53 заново:8.53:8.97 объясняй:8.97:9.51",
 "c": "поэтому:9.86:10.26 я:10.26:10.42 настроил:10.42:10.94 двух:10.94:11.22 помощников:11.22:11.82", "d": "первый:15.56:15.91 заканчивает:15.91:16.55",
 "e": "я:17.25:17.33 вызываю:17.33:17.77 его,:17.77:18.01 и:18.01:18.17 он:18.17:18.33 сохраняет,:18.33:18.89 что:18.89:19.13 сделали,:19.13:19.61 что:19.61:19.89 решили,:19.89:20.33 на:20.33:20.49 чём:20.49:20.73 остановились:20.73:21.35",
 "f": "и:21.80:21.86 всё:21.86:22.06 это:22.06:22.26 в:22.26:22.38 моих:22.38:22.66 заметках,:22.66:23.14 а:23.14:23.30 не:23.30:23.42 в:23.42:23.58 чате:23.58:23.88",
 "g": "второй:30.68:30.96 продолжает:30.96:31.50", "h": "в:31.96:32.04 новом:32.04:32.36 чате:32.36:32.64 пишу::32.64:32.88 продолжим:32.88:33.40 работу:33.40:33.72 над:33.72:33.92 проектом:33.92:34.44"}
CLONE = {"p1": (13.34, 16.41), "p2": (18.16, 22.72), "p3": (22.75, 25.04)}
GAP = {"f1": .12, "f2": .12, "f3": .12, "a1": .02, "a2": .04, "b": 0, "c": .1, "d": .03, "e": .06, "f": .12, "g": .03, "h": .16, "p1": .16, "p2": .1, "p3": 0}
CROP, BOT = 1080, 870                      # laptop panel: square; the bottom of the screen stands at y=870, so no keys in frame
Q = np.float32([(-34, 214), (1520, 156), (1500, 1030), (170, 1066)])   # the display in the reference frame (its right part is off-screen)
UI = (1600, 900)


def pcm(cmd): return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)
def rms(y): h = SR // 50; e = np.array([np.sqrt((y[i:i + h] ** 2).mean()) for i in range(0, len(y) - h, h)]); return np.sqrt((e[e > e.max() * .1] ** 2).mean())
def edge(y, n=SR // 125): y = y.copy(); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return y


def bands(y):
    f = np.abs(np.fft.rfft(y[:len(y) // 4096 * 4096].reshape(-1, 4096) * np.hanning(4096))) ** 2; q = np.fft.rfftfreq(4096, 1 / SR); s = f.mean(0)
    c = np.array([120, 200, 350, 600, 1000, 1700, 2800, 4500, 7500]); return c, np.array([10 * np.log10(s[(q > k / 1.3) & (q < k * 1.3)].mean()) for k in c])


def voice(hook, cache, tts):
    names = [hook, "a1", "a2", "b", "c", "d", "e", "f", "g", "h", "p1", "p2", "p3"]; own = {}
    for n in names[:10]:
        y = pcm(["ffmpeg", "-v", "error", "-i", f"{cache}/{n}.wav", "-af", "highpass=f=85,afftdn=nr=8:nf=-52", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"]); own[n] = y
    gh, gb = .11 / rms(own[hook]), .11 / rms(np.concatenate([own[n] for n in names[1:10]]))
    own = {n: edge(y * (gh if n == hook else gb)) for n, y in own.items()}
    c = pcm(["ffmpeg", "-v", "error", "-i", f"{tts}/body.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]); c = c * .11 / rms(c)
    k, a = bands(np.concatenate([own[n] for n in names[1:10]])); _, b = bands(c); d = np.clip((a - b) * .6, -5, 5); d -= d.mean()   # the clone gets the tone of his phone
    F = np.fft.rfft(c); q = np.fft.rfftfreq(len(c), 1 / SR); c = np.fft.irfft(F * 10 ** (np.interp(np.log(q + 1), np.log(k), d) / 20), len(c)).astype(np.float32)
    n = int(.09 * SR); r = np.random.default_rng(1).standard_normal(n) * np.exp(-np.arange(n) / (.022 * SR)); r[:int(.004 * SR)] = 0; r /= np.sqrt((r ** 2).sum())   # and a bit of the room
    m = len(c) + n; c = (c + .13 * np.fft.irfft(np.fft.rfft(c, m) * np.fft.rfft(r, m), m)[:len(c)]).astype(np.float32); c *= .11 / rms(c)
    out, words, at, t = [], [], {}, 0.0; bw = json.load(open(f"{tts}/body.json"))
    for n in names:
        if n in CLONE:
            a, b = CLONE[n]; y = edge(c[int(a * SR):int(b * SR)]); ws = [(x["w"].strip("«»"), x["s"], x["e"]) for x in bw if a <= x["s"] < b - .03]
        else:
            a = SEG[n][1]; y = own[n]; ws = [(x.rsplit(":", 2)[0], *map(float, x.rsplit(":", 2)[1:])) for x in T[n].split()]
        at[n] = t; seg = [{"w": w, "s": round(s - a + t, 3), "e": round(e - a + t, 3)} for w, s, e in ws]
        t += len(y) / SR + GAP[n]; seg[-1]["cut"] = t; words += seg; out += [y, np.zeros(int(GAP[n] * SR), np.float32)]
    return np.concatenate(out), words, at, t + 1.1


PARTS = {"3": dict(f3="Перестань", a1="Обычно", a2="он", b="Открываешь", c="Поэтому", d="Первый", e="Я", f="И", g="Второй", h="В", p1="Он", p2="Обоих", p3="Перешли"),   # the first word of every part
         "4": dict(f4="Даю", a1="Обычно", a2="он", b="Открываешь", c="Поэтому", d="Первый", e="Я", f="И", g="Второй", h="В", p1="Он", p2="Файлы", p3="Перешли"),
         "5": dict(f4="Даю", a1="Обычно", a2="он", b="Открываешь", c="Первый", e="записывает", r="А", r2="Почему", k="Ещё", h="Утром", g="Включается", p="Он", q="Сверяет", n="сам", w="Одна", p2="Файлы", p3="Перешли")}
SHOW = {"Энд": "End", "Эйджент": "Agent", "Континью": "Continue"}   # spoken -> written
PAUSE = {"мешаешь.": .14, "объясняй.": .15, "помощников.": .1, "чате.": .1, "остановились.": .08, "проектом».": .16, "места.": .22, "пароли.": .16, "лимиты.": .1, "шаг.": .1, "пересказа.": .22, "Эйджент.": .08, "профиля.": .12, "конце.": .16, "агента.": .1}


def voice_full(tts, v):
    from v4 import load
    y, w = load(tts, "full" + v, PAUSE); names = list(PARTS[v]); FIRST, k = {}, 0; at, words, t0 = {}, [], {}
    for n, f in PARTS[v].items(): k = next(i for i in range(k, len(w)) if w[i]["w"].strip(".,?") == f); FIRST[n] = k
    for n, m in zip(names, names[1:] + [None]):
        a, b = FIRST[n], FIRST[m] if m else len(w); at[n] = w[a]["s"]
        seg = [{"w": x["w"].strip("«").replace("».", "."), "s": x["s"], "e": x["e"]} for x in w[a:b]]; seg[-1]["cut"] = w[b]["s"] if m else w[-1]["e"] + .3; words += seg
    return y[:int((w[-1]["e"] + .1) * SR)], words, at, w[-1]["e"] + 1.3


def remap(words, at, total, L, v):
    """Which source frame to show in every frame of a scene."""
    names = list(at); out = {}
    if v in "45": out["k"] = np.arange(150) * .95; out["k2"] = np.arange(60) * .65 + 107
    else: out["face"] = lips(words, at)
    for n in ("a1", "a2", "c", "g", "h"):
        if n not in L: continue
        d = (at[names[names.index(n) + 1]] - at[n] + .32) * 30; k = min(1.25, max(.6, L[n] / d)); out[n] = np.arange(int(d) + 4) * (k if L[n] < d else min(k, 1))
    return {n: [int(min(round(v), L[n] - 1)) for v in x] for n, x in out.items()}


def lips(words, at):
    src = [x.rsplit(":", 2)[1:] for x in T["f3"].split()]; a0 = SEG["f3"][1]
    X, Y = [-.2], [max(0, float(src[0][0]) - a0 - .2)]
    for w, (s, e) in zip(words, src): X += [w["s"], w["e"]]; Y += [float(s) - a0, float(e) - a0]
    X, Y = np.array(X), np.maximum.accumulate(np.array(Y)); X = np.maximum.accumulate(X + np.arange(len(X)) * 1e-4)
    return np.interp(np.arange(0, at["a1"] + .5, 1 / 30), np.append(X, X[-1] + 1), np.append(Y, Y[-1] + 1)) * 30


def laptop(n, cache):
    """Base frames with an empty screen, the hand as a separate layer, CSS matrices. The original screen never gets into the page."""
    import cv2
    from blur import frames
    d = f"{cache}/hand2_{n}"
    if os.path.exists(d + "/m.json"): return
    os.makedirs(d, exist_ok=True); z = np.load(f"{cache}/{n}.npz"); H = z["H"]; L = len(H)
    yb = np.array([cv2.perspectiveTransform(np.float32([[(540, 1050)]]), h)[0, 0, 1] for h in H]); p = np.pad(yb, 7, mode="edge"); yb = np.convolve(p, np.hanning(17)[1:-1] / np.hanning(17).sum(), "valid")
    U = cv2.getPerspectiveTransform(np.float32([(0, 0), (UI[0], 0), UI, (0, UI[1])]), Q); M = []
    for i, f in enumerate(frames(f"{cache}/{n}.raw.mov")):
        if i >= L: break
        y0 = int(round(np.clip(yb[i] - BOT, 0, 1920 - CROP))); K = np.float32([[1, 0, 0], [0, 1, -y0], [0, 0, 1]]) @ H[i] @ U; K /= K[2, 2]
        M.append([round(float(x), 9) for x in (K[0, 0], K[1, 0], 0, K[2, 0], K[0, 1], K[1, 1], 0, K[2, 1], 0, 0, 1, 0, K[0, 2], K[1, 2], 0, 1)])
        c = f[y0:y0 + CROP]; quad = cv2.perspectiveTransform(np.float32([[(-6, -6), (1606, -6), (1606, 906), (-6, 906)]]), K)
        s = np.zeros((CROP, 1080), np.uint8); cv2.fillPoly(s, [np.int32(np.round(np.clip(quad, -9000, 9000)[0]))], 255, cv2.LINE_AA)
        B, G, R = cv2.split(cv2.GaussianBlur(c, (0, 0), 2).astype(np.int16)); h = ((R > 125) & (R - B > 38) & (R - G > 18)).astype(np.uint8)
        nb, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(h, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))))   # only the hand: no icons, no coloured bars
        h = np.isin(lab, [k for k in range(1, nb) if st[k, 4] > 9000]).astype(np.uint8) * 255; h = cv2.medianBlur(h, 25); h = cv2.GaussianBlur(cv2.erode(h, np.ones((5, 5), np.uint8)), (0, 0), 1.6)
        n = cv2.erode(h, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))).astype(np.float32) / 255; w = cv2.GaussianBlur(n, (0, 0), 7)[..., None]   # the rim of the fingers gets
        skin = cv2.GaussianBlur(c * n[..., None], (0, 0), 7) / np.maximum(w, 1e-3); q = np.where(w > .02, cv2.GaussianBlur(n, (0, 0), 2)[..., None], 1); hand = (c * q + skin * (1 - q)).clip(0, 255).astype(np.uint8)   # clean skin colour, no letters
        b = c.copy(); b[s > 0] = (30, 22, 18); a = np.minimum(h, cv2.dilate(s, np.ones((7, 7), np.uint8)))
        cv2.imwrite(f"{d}/{i + 1:04d}.jpg", b, [cv2.IMWRITE_JPEG_QUALITY, 96]); cv2.imwrite(f"{d}/h{i + 1:04d}.webp", np.dstack([hand, a]), [cv2.IMWRITE_WEBP_QUALITY, 95])
    json.dump(M, open(d + "/m.json", "w"))


def main(v, cache, tts, broll, out, stills=None):
    from playwright.sync_api import sync_playwright
    P = V[v]; hook = "f" + v; full = os.environ.get("FULL"); y, words, at, total = voice_full(tts, v) if full else voice(hook, cache, tts); W = f"{out}/v5-{v}" + ("-full" if full else ""); os.makedirs(W + "/clips", exist_ok=True)
    B, H, W2, n = {}, {}, [], {}
    for x in words:
        k = x["w"].strip(".,:?!").lower(); s = next(z for z in reversed(at) if at[z] <= x["s"] + .02); n[s, k] = n.get((s, k), 0) + 1; B[f"{s}:{k}" + (str(n[s, k]) if n[s, k] > 1 else "")] = x["s"]
        if x["w"] == "двадцать": x["w"] = "21"
        elif x["w"].strip(".") == "один" and W2 and W2[-1]["w"] == "21": W2[-1].update(e=x["e"], w="21" + x["w"][4:]); continue
        else: x["w"] = next((x["w"].replace(a, b) for a, b in SHOW.items() if a in x["w"]), x["w"])
        W2.append(x)
    for x in W2: x["w"] += "." if "cut" in x and x["w"][-1] not in ".?!" else ""          # subtitles never run over a cut
    en = [[B[a], s] for a, s in P["en"] + ([] if P.get("own") else [x for x in SUB if x[0] not in P.get("skip", ())]) if a in B]; en.sort(key=lambda x: x[0]); en = [[0 if i == 0 else a - .05, en[i + 1][0] - .05 if i + 1 < len(en) else total, s] for i, (a, s) in enumerate(en)]
    D = {"subs": [{"w": w, "k": k, "a": a, "b": e} for w, k, a, e in plan(W2, total)], "en": en, "subTop": 1200, "clips": {}, "total": total, "M": {}}
    for k in ("a1", "a2", "c", "g", "h") + (("k", "k2") if v in "45" else ()):
        q = k[0] if k == "k2" else k; laptop(q, cache); D["M"][k] = json.load(open(f"{cache}/hand2_{q}/m.json")); D["clips"][k] = len(D["M"][k]); l = f"{W}/clips/{k}"; os.path.islink(l) or os.symlink(f"{cache}/hand2_{q}", l)
    fit = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"; C = {} if v in "45" else {"face": (f"{cache}/{hook}.mov", "crop=950:1688:65:24,scale=1080:1920:flags=lanczos")}
    C.update({k: (f"{broll}/{f.split('@')[0]}.mp4@{f.split('@')[1]}", fit + x) for k, (f, x) in P["clips"].items()})
    for k, (f, vf) in C.items():
        q = f"{W}/clips/{k}"; f, _, ss = f.partition("@")
        if not os.path.isdir(q): os.makedirs(q); subprocess.run(["ffmpeg", "-v", "error", "-ss", ss or "0", "-t", "5.2", "-i", f, "-vf", "fps=30," + vf, "-q:v", "2", f"{q}/%04d.jpg"], check=True)
        D["clips"][k] = len(os.listdir(q))
    if full: D["map"] = remap(words, at, total, D["clips"], v)
    for i in (1, 3, 4): os.path.exists(f"{W}/g{i}.jpg") or subprocess.run(["pdftoppm", "-r", "100", "-f", str(i), "-l", str(i), "-singlefile", "-jpeg", os.environ.get("GUIDE", "/mnt/project-files/guides/gajd-21/gajd-21-dva-pomoshchnika.pdf"), f"{W}/g{i}"], check=True)
    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in P["col"].items()) + "}"
    page = open(V3 + "/v3.html").read().replace("/*VARIANT*/", f"D={json.dumps(D, ensure_ascii=False)};const B={json.dumps(B, ensure_ascii=False)},A={json.dumps(at)},N={P.get("n", v)},SFX=[];\n" + JS + P["js"]).replace("<style>", "<style>" + css, 1).replace("</style>", CSS + "</style>", 1)
    open(f"{W}/index.html", "w").write(page); print(v, f"{total:.2f}", {k: round(x, 2) for k, x in at.items()})
    json.dump(W2, open(f"{W}/words.json", "w"), ensure_ascii=False)
    with sync_playwright() as pw:
        pg = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--allow-file-access-from-files"]).new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: print("ERR", e)); pg.goto(f"file://{W}/index.html"); pg.evaluate("document.fonts.ready")
        if stills:
            ts = [float(t) for t in stills.split(",")] if "," in stills else list(np.arange(0.05, total, float(stills)))
            for t in ts: pg.evaluate(f"seek({t})"); pg.screenshot(path=f"{W}/s_{t:05.2f}.jpg", type="jpeg", quality=80)
            return
        mx = pcm_in(np.concatenate([y, np.zeros(SR * 2, np.float32)]))
        for a, k in pg.evaluate("SFX"):
            s = sfx(k) * .7; i = max(0, round(a * SR)); s = s[:max(0, len(mx) - i)]; mx[i:i + len(s)] += s
        mx += noise(len(mx), 90, 900) * .004; mx = np.clip(mx[:round(total * SR)], -.98, .98)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-threads", "2",
            "-vf", "scale=in_range=pc:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", f"{W}/video.mp4"], stdin=subprocess.PIPE)
        for f in range(round(total * 30)):
            pg.evaluate(f"seek({f / 30})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=95))
        ff.stdin.close(); assert ff.wait() == 0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/video.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "alimiter=limit=0.89",
        "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{W}/{P['name']}.mp4"], input=mx.astype(np.float32).tobytes(), check=True)


def pcm_in(y):
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,loudnorm=I=-14.5:TP=-2:LRA=7", "-ar", str(SR), "-f", "f32le", "-"], input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()


if __name__ == "__main__":
    main(*sys.argv[1:])
