#!/usr/bin/env python3
"""Assemble the base cut (picture + voice, no subtitles) for one Haydelin hook reel.

    python3 build.py h1|h2|h3|h4 SRC_DIR OUT_DIR

SRC_DIR holds the Drive originals (IMG_09xx.MOV, Haydelin.m4a, huk3.m4a), the instruction
video v4.mp4 and Pexels clips <id>.mp4. Writes OUT_DIR/<hook>/base.mp4 and words.json
(word timings remapped from the per-source transcripts in SRC_DIR/tr/<name>/words.json).
"""
import hashlib, json, os, subprocess, sys

FPS = 30
# integrated loudness of each source (ebur128, whole file) -> gain to about -16 LUFS
GAIN = {"IMG_1001.MOV": 13.4, "IMG_1002.MOV": 12.0, "IMG_1003.MOV": 12.5, "IMG_1005.MOV": 14.6, "IMG_1006.MOV": 13.2, "Haydelin.m4a": 8.7, "huk3.m4a": 10.2, "IMG_0975.MOV": 9.7, "IMG_0978.MOV": 14.6, "IMG_0978.clean.wav": 14.6,
        "IMG_0959.MOV": 9.3, "IMG_0958.MOV": 15.5, "IMG_0963.MOV": 6.0}
DENOISE = {"IMG_0978.MOV", "IMG_0958.MOV"}

# iPhone takes are HLG 4K: scale first, then tonemap to SDR (grey faces otherwise)
MOV = ("scale=1080:1920:flags=lanczos,zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=150,"
       "format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
       "eq=contrast=1.06:saturation=1.08")
# instruction video: crop away its burned subtitles, phone panel over a blurred copy of itself
V4 = ("crop=1080:1400:0:20,split[a][b];[a]crop=60:1400:0:0,scale=1080:1920,boxblur=10:1[bg];"
      "[b]scale=900:-2[fg];[bg][fg]overlay=90:150")
# screen filmed on the laptop: punch in on the phone, above its burned-in subtitles
ZOOM = "crop=1296:2304:220:330," + MOV.replace("saturation=1.08", "saturation=0.95")
PEX = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=contrast=1.04"
KIND = {"mov": MOV, "v4": V4, "pex": PEX, "zoom": ZOOM, "card": "scale=1080:1920"}

# recogniser slips -> what was said
FIX = {"хайдели": "Хайделин", "щетка": "щётка", "зарабатываеть": "зарабатывает", "ба": "да-а!",
       "надеть": "нарядить", "еще": "ещё", "ее": "её", "нее": "неё", "беремся": "берёмся",
       "создаем": "создаём", "атдай": "дай", "дополнительные": "дополнительный",
       "взупик": "зубик", "хайделинг": "Хайделин", "предложение": "приложение", "задаемсо": "задаёмся",
       "очистки": "чистки", "зачистки": "за чистки", "идей": "идеи", "ребенок": "ребёнок", "ждет": "ждёт",
       "дается": "даётся", "возьмемся": "возьмёмся", "щетку": "щётку", "нейросеть": "нейросеть"}

H, F75, F78 = "Haydelin.m4a", "IMG_0975.MOV", "IMG_0978.MOV"
# finale voice with the background dish clatter removed (clean_dishes.py)
F78A = "IMG_0978.clean.wav"


def FA(a, b):
    return A(F78A, a, b, F78, a)


def A(src, a, b, v=None, vs=None, kind=None):
    """Audio src a..b; picture from v at vs (default: same file, same time)."""
    if v is None:
        v, vs = src, a
    if kind is None:
        kind = "v4" if v == "v4.mp4" else "pex" if v[0].isdigit() else "mov"
    return dict(a=src, s=a, e=b, v=v, vs=vs, kind=kind)


N1, N2, N3, N5, N6 = "IMG_1001.MOV", "IMG_1002.MOV", "IMG_1003.MOV", "IMG_1005.MOV", "IMG_1006.MOV"
D, V4 = "IMG_0963.MOV", "v4.mp4"

# v2 (2026-12-16): every hook gets its own middle, re-shot on video; one shared finale
MIDDLE = {
    "h1": [A(N1, 1.45, 4.80), A(N1, 5.20, 7.35), A(N1, 7.70, 10.50, D, 2.0), A(N1, 10.50, 13.60, D, 9.5),
           A(N1, 14.30, 16.15), A(N1, 16.15, 19.70, V4, 69.6), A(N1, 19.70, 22.45, V4, 74.0),
           A(N1, 23.00, 26.35), A(N1, 27.20, 32.30, V4, 76.0)],
    "h2": [A(N2, 2.80, 6.15), A(N2, 6.15, 9.85, D, 2.0), A(N2, 11.50, 15.95), A(N2, 15.95, 21.30, V4, 62.0),
           A(N2, 21.50, 23.65), A(N2, 24.55, 29.00)],
    # user 2026-12-17: say WHY she got interested -> the "I was editing the how-to video" bit from the h4 take
    "h3": [A(N3, 19.60, 24.55), A(N3, 25.20, 27.22, D, 2.0),
           A(N5, 7.30, 10.20, "IMG_0969.MOV", 0.4), A(N5, 10.20, 14.10, V4, 6.0), A(N5, 15.90, 16.95),
           A(N5, 18.20, 21.30), A(N5, 21.80, 24.05, D, 21.0), A(N3, 27.22, 31.70, D, 4.1), A(N3, 32.20, 34.65, D, 9.5),
           A(N3, 35.10, 38.85), A(N3, 39.20, 42.65, V4, 54.0), A(N3, 43.40, 46.25, D, 17.4),
           A(N3, 47.30, 50.00, V4, 70.0), A(N3, 50.00, 52.85, V4, 74.0)],
    "h4": [A(N5, 0.85, 5.75), A(N5, 6.35, 7.20), A(N5, 7.30, 10.20, "IMG_0969.MOV", 0.4),
           A(N5, 10.20, 14.10, V4, 6.0), A(N5, 15.90, 16.95), A(N5, 18.20, 21.30), A(N5, 21.80, 24.05, D, 21.0),
           A(N5, 25.50, 30.95), A(N5, 31.70, 33.20)],
}
FINALE = [FA(8.50, 12.20), FA(13.00, 18.60), FA(21.20, 23.80), FA(35.25, 40.80),
          FA(41.20, 43.75), FA(44.38, 49.55), FA(50.70, 53.95),
          # user 2026-12-17: no "write me in DM" ending; a download-and-review card instead (endcard.py)
          A("endcard.mov", 0.0, 4.0, kind="card")]


HOOKS = {
    "h1": [A("IMG_0959.MOV", 11.75, 14.20), A("IMG_0959.MOV", 15.15, 16.15),
           A("IMG_0959.MOV", 18.10, 23.35)],
    "h2": [A("IMG_0958.MOV", 0.85, 9.25)],
    "h3": [A(N3, 0.55, 4.30), A(N3, 5.45, 9.45), A(N3, 9.80, 14.65)],
    "h4": [A(D, 1.0, 6.0)],
}


def render_seg(i, g, src, out):
    d = g["e"] - g["s"]
    vf = KIND[g["kind"]]
    af = [f"volume={GAIN.get(g['a'], 0)}dB", "highpass=f=80"]
    if g["a"] in DENOISE:
        af.append("afftdn=nr=12")
    # 20 ms fades at every join so cuts don't click
    af += ["afade=t=in:d=0.02", f"afade=t=out:st={d - 0.02:.3f}:d=0.02",
           "aresample=48000", "aformat=channel_layouts=stereo"]
    fc = (f"[0:v]{vf},fps={FPS},setsar=1,format=yuv420p[v];"
          f"[1:a]{','.join(af)}[a]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{g['vs']:.3f}", "-t", f"{d:.3f}", "-i", f"{src}/{g['v']}",
           "-ss", f"{g['s']:.3f}", "-t", f"{d:.3f}", "-i", f"{src}/{g['a']}",
           "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
           "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-c:a", "pcm_s16le", out]
    subprocess.run(cmd, check=True)


def main(hook, src, outdir):
    segs = HOOKS[hook] + MIDDLE[hook] + FINALE
    hook_end = sum(g["e"] - g["s"] for g in HOOKS[hook])
    work = f"{outdir}/{hook}"
    os.makedirs(f"{outdir}/cache", exist_ok=True)
    os.makedirs(work, exist_ok=True)
    words, t, lst = [], 0.0, []
    for i, g in enumerate(segs):
        key = hashlib.md5((json.dumps(g, sort_keys=True) + KIND[g["kind"]]).encode()).hexdigest()[:12]
        f = f"{outdir}/cache/{key}.mov"  # body segments are shared by all hooks
        if not os.path.exists(f):
            render_seg(i, g, src, f)
        lst.append(f"file '{os.path.abspath(f)}'")
        name = os.path.splitext(g["a"])[0]
        name = "huk3" if name == "huk3" else name
        for w in json.load(open(f"{src}/tr/{name}/words.json")):
            if g["s"] <= (w["s"] + w["e"]) / 2 < g["e"]:
                words.append({"w": FIX.get(w["w"], w["w"]), "s": round(max(w["s"], g["s"]) - g["s"] + t, 3),
                              "e": round(min(w["e"], g["e"]) - g["s"] + t, 3)})
        t += g["e"] - g["s"]
    open(f"{work}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt",
                    "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "48000",
                    "-c:a", "pcm_s16le", f"{work}/base.mov"], check=True)
    json.dump(words, open(f"{work}/words.json", "w"), ensure_ascii=False, indent=0)
    json.dump({"hook_end": round(hook_end, 3), "total": round(t, 3)}, open(f"{work}/meta.json", "w"))
    print(hook, f"{t:.2f}s", len(words), "words")


if __name__ == "__main__":
    main(*sys.argv[1:4])
