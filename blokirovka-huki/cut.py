#!/usr/bin/env python3
"""Cut and tonemap (iPhone HLG -> SDR) every segment.   python3 cut.py SRC_DIR OUT_DIR"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from segs import FPS, GAIN, SEG

TONE = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=260,format=gbrpf32le,"
        "zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.06:saturation=1.08")


def cut(item):
    name, (s, a, b) = item
    out, d = f"{sys.argv[2]}/cache/{name}.raw.mov", b - a
    if os.path.exists(out):
        return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.4f}", "-i", f"{sys.argv[1]}/{s}.mov",
                    "-filter_complex", f"[0:v:0]scale=1080:1920:flags=lanczos,{TONE},fps={FPS},setsar=1[v];"
                    f"[0:a:0]volume={GAIN[s]}dB,highpass=f=80,afade=t=in:d=0.02,afade=t=out:st={d - 0.03:.3f}:d=0.03,"
                    "aresample=48000,aformat=channel_layouts=stereo[a]", "-map", "[v]", "-map", "[a]",
                    "-frames:v", str(round(d * FPS)), "-c:v", "libx264", "-crf", "10", "-preset", "veryfast",
                    "-c:a", "pcm_s16le", out + ".part.mov"], check=True)
    os.replace(out + ".part.mov", out)


with ThreadPoolExecutor(2) as ex:
    list(ex.map(cut, SEG.items()))
