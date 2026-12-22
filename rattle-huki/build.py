#!/usr/bin/env python3
"""Base cut (picture + voice), words.json and edit.json for one Rattle hook reel.

    python3 build.py h1..h5 SRC_DIR OUT_DIR

SRC_DIR: Drive originals IMG_11xx.MOV, tr/<name>/words.json (tools/transcribe.py), broll/<pexels id>.mp4.
OUT_DIR/cards/<hook>-code.mp4 and -speed.mp4 come from cards.py. Then: tools/render.py OUT_DIR/<hook>/edit.json
"""
import hashlib, json, os, subprocess, sys

FPS = 30
# to about -16 LUFS per source
GAIN = {"1116": 6.1, "1117": 8, "1118": 8.6, "1120": 8.2, "1123": 8.3, "1124": 8.2, "1125": 9.7, "1126": 10.1, "1131": 10.6}
# iPhone HLG -> SDR; npl 260 keeps the bright wall and the laptop screen from clipping
TONE = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=260,format=gbrpf32le,"
        "zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.06:saturation=1.08")


def S(src, a, b, z=1.0, vs=None):
    return dict(src=src, a=a, b=b, z=z, vs=a if vs is None else vs)


HOOKS = {
    "h1": [S("1116", 1.15, 6.62)],
    "h2": [S("1117", 1.20, 8.62)],
    "h3": [S("1118", 11.76, 12.95), S("1118", 13.12, 19.08)],
    "h4": [S("1120", 1.40, 9.35)],
    "h5": [S("1123", 3.72, 11.18)],
}
# meet Rattle: the clean second take of the voice over the push-in shot from the first one
MEET = [S("1124", 6.44, 8.12, vs=0.95)]
# face takes: jump cuts are hidden by a light 1.0 / 1.1 punch-in (4K source)
BODY = [S("1125", 5.42, 8.15), S("1125", 8.38, 10.24, 1.1), S("1125", 10.86, 13.10), S("1125", 13.84, 17.30, 1.1),
        S("1126", 4.82, 8.74), S("1126", 23.58, 28.56, 1.1), S("1126", 28.92, 33.20), S("1126", 33.90, 35.68, 1.1),
        S("1131", 3.62, 6.22), S("1131", 6.40, 10.42, 1.1), S("1131", 10.92, 13.72), S("1131", 14.02, 16.78, 1.1),
        S("1131", 17.12, 18.12), S("1131", 18.33, 23.12, 1.1), S("1131", 23.20, 26.55), S("1131", 27.33, 28.06, 1.1),
        S("1131", 28.46, 32.10, 1.1)]

FIX = {"тропик": "Anthropic", "антропик": "Anthropic", "клауд": "Claude", "клау": "Claude", "ретл": "Rattle",
       "интереснос": "интересное", "рас": "Rust", "ею": "ею", "откладочную": "отладочную", "ходный": "исходный",
       "гитхаб": "GitHub", "вкотором": "в котором", "причем": "причём", "программирования": "программирования",
       "десять": "10"}
# (source, start) -> text, where a plain word map is ambiguous
AT = {("1126", 23.68): "в", ("1126", 29.0): "а затем", ("1131", 28.58): "какая",
      ("1116", 6.09): "удивить.", ("1117", 8.15): "этому.", ("1118", 18.66): "кода.", ("1120", 9.13): "код.",
      ("1123", 10.66): "проверять.", ("1117", 1.58): "будет,", ("1124", 6.6): "знакомьтесь:", ("1124", 7.28): "Rattle.", ("1131", 9.93): "Rust.", ("1125", 7.62): "Claude,", ("1125", 9.83): "Rust.",
      ("1116", 3.09): "программирования,", ("1117", 4.94): "нейросети?", ("1118", 14.58): "программирования,",
      ("1120", 3.22): "которая", ("1120", 4.18): "код.", ("1120", 6.65): "программирования,",
      ("1123", 6.38): "кода.", ("1123", 8.39): "программирования,", ("1125", 6.14): "программирования",
      ("1125", 12.74): "другом.", ("1125", 16.55): "приложение.", ("1126", 5.21): "убедиться,", ("1126", 8.17): "правильно?",
      ("1126", 25.04): "описать,", ("1126", 28.00): "программа,", ("1126", 30.24): "доказать,",
      ("1126", 32.40): "соответствует,", ("1126", 34.90): "машинного", ("1126", 35.50): "кода.",
      ("1131", 5.70): "цель:", ("1131", 12.48): "GitHub,", ("1131", 16.00): "стадии.", ("1131", 17.56): "задумайтесь:",
      ("1131", 22.27): "будущее,", ("1131", 25.88): "нейросети,", ("1131", 27.66): "думаете,", ("1131", 30.28): "программиста?"}
INSERT = {"1131": [{"w": "ускорить", "s": 6.45, "e": 7.10}]}  # missed by the recogniser

# per reel: subtitle accent + its own Pexels clips (id, from) for the four B-roll slots
LOOK = {
    "h1": ("#FF8A4C", (5925283, 1), (10470834, 1), (7076551, 1), (6153727, 2)),
    "h2": ("#B79CFF", (34818829, 2), (9783691, 20), (7066746, 1), (8720756, 2)),
    "h3": ("#7CF29A", (39425773, 2), (6755165, 1), (39544758, 1), (33315117, 3)),
    "h4": ("#FF7373", (12893579, 2), (34280528, 0.5), (7065807, 1), (8328146, 2)),
    "h5": ("#FFD43B", (36178907, 2), (7423951, 2), (39803664, 1), (18069700, 8)),
}


def render_seg(g, src, out):
    d = g["b"] - g["a"]
    z = f"crop=w=trunc(iw/{g['z']}/2)*2:h=trunc(ih/{g['z']}/2)*2:x=(iw-ow)/2:y=(ih-oh)*0.45," if g["z"] != 1 else ""
    af = (f"volume={GAIN[g['src']]}dB,highpass=f=80,afade=t=in:d=0.02,afade=t=out:st={d - 0.03:.3f}:d=0.03,"
          "aresample=48000,aformat=channel_layouts=stereo")
    f = f"{src}/IMG_{g['src']}.MOV"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{g['vs']:.3f}", "-t", f"{d:.3f}", "-i", f,
                    "-ss", f"{g['a']:.3f}", "-t", f"{d:.3f}", "-i", f,
                    "-filter_complex", f"[0:v:0]{z}scale=1080:1920:flags=lanczos,{TONE},fps={FPS},setsar=1[v];[1:a:0]{af}[a]",
                    "-map", "[v]", "-map", "[a]", "-frames:v", str(round(d * FPS)), "-c:v", "libx264", "-crf", "12",
                    "-preset", "veryfast", "-c:a", "pcm_s16le", out], check=True)


def main(hook, src, outdir):
    cache, work = f"{outdir}/cache", f"{outdir}/{hook}"
    os.makedirs(cache, exist_ok=True); os.makedirs(work, exist_ok=True)
    segs = HOOKS[hook] + MEET + BODY
    for g in segs:  # whole frames only, so picture and voice never drift apart
        g["b"] = g["a"] + round((g["b"] - g["a"]) * FPS) / FPS
    words, t, lst, at = [], 0.0, [], {}
    for g in segs:
        f = f"{cache}/{hashlib.md5((json.dumps(g) + TONE).encode()).hexdigest()[:12]}.mov"
        if not os.path.exists(f):
            render_seg(g, src, f + ".part.mov"); os.replace(f + ".part.mov", f)
        lst.append(f"file '{os.path.abspath(f)}'")
        ws = json.load(open(f"{src}/tr/IMG_{g['src']}/words.json")) + INSERT.get(g["src"], [])
        for w in sorted(ws, key=lambda w: w["s"]):
            if g["a"] - 0.05 <= w["s"] < g["b"] - 0.05:
                txt = AT.get((g["src"], round(w["s"], 2)), FIX.get(w["w"], w["w"]))
                s = max(w["s"], g["a"]) - g["a"] + t
                words.append({"w": txt, "s": round(s, 3), "e": round(max(min(w["e"], g["b"]) - g["a"] + t, s + 0.1), 3)})
                at[(g["src"], round(w["s"], 2))] = round(s, 3)
        t += g["b"] - g["a"]
        if g in HOOKS[hook] + MEET:
            words[-1]["cut"] = round(t, 3)
    open(f"{work}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt",
                    "-c", "copy", f"{work}/base.mov"], check=True)
    json.dump(words, open(f"{work}/words.json", "w"), ensure_ascii=False, indent=0)

    hl, app, chip, corp, ai = LOOK[hook]
    T = lambda s, x: at[(s, x)]
    broll = lambda c, a, b: {"kind": "clip", "file": os.path.abspath(f"{src}/broll/{c[0]}.mp4"), "from": c[1],
                             "start": round(a, 2), "end": round(b, 2)}
    card = lambda n, a, b: {"kind": "clip", "file": os.path.abspath(f"{outdir}/cards/{hook}-{n}.mp4"), "grade": False,
                            "start": round(a, 2), "end": round(b, 2)}
    code0 = T("1126", 24.56)  # "заранее"
    speed0 = T("1131", 7.13) - 0.1  # "отладочную"
    cards = [
        broll(app, T("1125", 14.99), T("1125", 16.55) + 0.75),
        card("code", code0, T("1126", 32.40) + 0.2),
        broll(chip, T("1126", 34.30), T("1126", 35.50) + 0.38),
        card("speed", speed0, speed0 + 3.3),
        {"kind": "clip", "file": os.path.abspath(f"{outdir}/cache/screen.mov"), "grade": False,
         "start": T("1131", 11.72), "end": round(T("1131", 13.00) - 0.02, 2)},
        broll(corp, T("1131", 19.43), T("1131", 21.95)),
        broll(ai, T("1131", 23.80), T("1131", 25.88) + 0.65),
    ]
    q = T("1131", 28.58)
    plan = {"src": "base.mov", "words": "words.json", "out": f"rattle-{hook}.mp4", "transition": "sharp",
            "subs": {"style": "pop", "hl": hl, "text": "#FFFFFF", "top": 1290, "big": 108, "stroke": "#14151C",
                     "stroke_w": 9, "fit": 0.88},
            "cards": cards, "enc": {"crf": 17, "preset": "medium"},
            "plates": [{"style": "pop", "small": "как думаешь?", "big": "напиши", "tag": "в комментариях", "top": 150,
                        "start": round(q + 1.0, 2), "end": round(t, 2)}]}
    json.dump(plan, open(f"{work}/edit.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"code": {k: round(v - code0, 2) for k, v in
                        dict(req=T("1126", 25.88), ens=T("1126", 26.60), ok=T("1126", 30.24), end=T("1126", 32.40) + 0.2).items()}},
              open(f"{outdir}/cards.json", "w"))
    print(hook, f"{t:.2f}s", " ".join(w["w"] for w in words))


if __name__ == "__main__":
    main(*sys.argv[1:4])
