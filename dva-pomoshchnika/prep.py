#!/usr/bin/env python3
"""Cut the user's takes; track the laptop screen so that v5.py can replace it (it shows work notes).  python3 prep.py SRC CACHE"""
import os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
sys.path.insert(0, os.environ.get("REELS", "/home/user/reels") + "/blokirovka-huki")
SEG = dict(f1=("1163", 5.60, 8.25), f2=("1165", .24, 4.52), f3=("1166", 8.10, 12.74), a1=("1170", 1.70, 3.78), a2=("1170", 4.18, 6.22), b=("1170", 6.42, 9.78), c=("1170", 9.78, 11.92),
           d=("1170", 15.44, 16.74), e=("1170", 17.14, 21.50), f=("1170", 21.75, 23.88), g=("1170", 30.58, 31.56), h=("1170", 31.88, 34.54), ref=("1170", 13.0, 13.2), k=("1170", 17.14, 21.50))
BLUR = ["a1", "a2", "c", "g", "h", "k"]
TONE = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=260,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.06:saturation=1.05")


def cut(n):
    s, a, b = SEG[n]; o = f"{sys.argv[2]}/{n}"
    if os.path.exists(o + ".wav"): return
    if n[0] == "f" and len(n) == 2 or n in BLUR + ["ref"]:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a + .4), "-i", f"{sys.argv[1]}/{s}.mov", "-an", "-vf", f"scale=1080:1920:flags=lanczos,{TONE},fps=30,setsar=1", "-c:v", "libx264", "-crf", "10", "-preset", "veryfast", "-threads", "2", o + (".mov" if n[0] == "f" else ".raw.mov")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", f"{sys.argv[1]}/{s}.mov", "-map", "0:a:0", "-ac", "1", "-ar", "48000", o + ".wav"], check=True)


def track(n):
    """npz: screen homography per frame"""
    import cv2, numpy as np
    from blur import frames, feats, match
    cv2.setNumThreads(1); C = sys.argv[2]
    if os.path.exists(f"{C}/{n}.npz"): return n, "cached"
    sift, bf = cv2.SIFT_create(2500, contrastThreshold=.015), cv2.BFMatcher()
    ref = feats(sift, list(frames(f"{C}/ref.raw.mov"))[0], False)
    fs = list(frames(f"{C}/{n}.raw.mov")); Hs = []
    for f in fs:
        h, k = match(bf, ref, feats(sift, f, False)); assert k >= 15, (n, len(Hs), k); Hs.append(h)
    H = np.array(Hs); w = np.array([.25, .5, .25])                    # a light smoothing against jitter
    H = np.stack([(w[:, None, None] * H[np.clip([i - 1, i, i + 1], 0, len(H) - 1)]).sum(0) for i in range(len(H))])
    np.savez_compressed(f"{C}/{n}.npz", H=H); return n, len(fs)


if __name__ == "__main__":
    os.makedirs(sys.argv[2], exist_ok=True)
    with ThreadPoolExecutor(3) as p: list(p.map(cut, SEG))
    with ProcessPoolExecutor(4) as p:
        for r in p.map(track, BLUR): print(*r)
