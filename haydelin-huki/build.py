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
GAIN = {"Haydelin.m4a": 8.7, "huk3.m4a": 10.2, "IMG_0975.MOV": 9.7, "IMG_0978.MOV": 14.6,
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
KIND = {"mov": MOV, "v4": V4, "pex": PEX, "zoom": ZOOM}

# recogniser slips -> what was said
FIX = {"хайдели": "Хайделин", "щетка": "щётка", "зарабатываеть": "зарабатывает", "ба": "да-а!",
       "надеть": "нарядить", "еще": "ещё", "ее": "её", "нее": "неё", "беремся": "берёмся",
       "создаем": "создаём", "объединяем": "объединяем", "атдай": "дай", "дополнительные": "дополнительный"}

H, F75, F78 = "Haydelin.m4a", "IMG_0975.MOV", "IMG_0978.MOV"


def A(src, a, b, v=None, vs=None, kind=None):
    """Audio src a..b; picture from v at vs (default: same file, same time)."""
    if v is None:
        v, vs = src, a
    if kind is None:
        kind = "v4" if v == "v4.mp4" else "pex" if v[0].isdigit() else "mov"
    return dict(a=src, s=a, e=b, v=v, vs=vs, kind=kind)


def body(h4=False):
    d = "IMG_0963.MOV"
    return [
        A(H, 1.40, 5.55, "IMG_0964.MOV", 2.0, "zoom"),
        A(H, 5.72, 7.45, "v4.mp4", 6.0),
        A(H, 8.12, 12.75, "IMG_0964.MOV", 7.5, "zoom"),
        A(H, 13.20, 17.45, d, 21.0 if h4 else 2.0),
        A(H, 17.92, 19.85, d, 30.5 if h4 else 9.5),
        A(H, 20.80, 21.85, d, 36.0 if h4 else 17.4),
        A(H, 22.40, 25.70, "v4.mp4", 69.6),
        A(H, 30.90, 32.50, "v4.mp4", 72.4),
        A(H, 32.50, 35.65, "v4.mp4", 88.3),
        A(H, 36.25, 38.25, "v4.mp4", 74.0),
        A(H, 38.25, 40.50, "v4.mp4", 2.2),
        A(H, 54.95, 58.35, "v4.mp4", 76.0),
        A(F75, 5.05, 8.55),
        A(F75, 9.15, 11.35, *(("v4.mp4", 64.0) if h4 else (d, 26.0))),
        A(F75, 11.80, 16.95),
        A(F75, 17.62, 20.25),
        A(F75, 42.42, 44.45),
        A(F75, 45.15, 50.25),
        A(F78, 41.20, 43.75),
        A(F78, 44.38, 49.55),
        A(F78, 50.70, 53.95),
        A(F78, 77.75, 84.60),
    ]


HOOKS = {
    "h1": [A("IMG_0959.MOV", 11.75, 14.20), A("IMG_0959.MOV", 15.15, 16.15),
           A("IMG_0959.MOV", 18.10, 23.35)],
    "h2": [A("IMG_0958.MOV", 0.85, 9.25)],
    "h3": [A("huk3.m4a", 1.45, 5.30, "IMG_0969.MOV", 0.4),
           A("huk3.m4a", 5.30, 8.90, "IMG_0970.MOV", 1.5),
           A("huk3.m4a", 8.90, 10.55, "IMG_0963.MOV", 12.0)],
    "h4": [A("IMG_0963.MOV", 1.0, 9.0)],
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
    segs = HOOKS[hook] + body(h4=hook == "h4")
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
    print(hook, f"{t:.2f}s", len(words), "words")


if __name__ == "__main__":
    main(*sys.argv[1:4])
