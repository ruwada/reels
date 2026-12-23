#!/usr/bin/env python3
"""Hide what is readable on the laptop: the terminal with working notes, browser tabs, chat list, file names.

The screen is tracked with a homography from one reference frame, so the regions are marked once.
    python3 blur.py OUT_DIR     # cache/<name>.raw.mov -> cache/<name>.mov
"""
import os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import cv2
import numpy as np
from segs import FPS, SEG

W, H = 1080, 1920
DARK = [[(-900, 1030), (0, 975), (1080, 908), (1900, 857), (1900, -900), (-900, -900)]]
LIGHT = [[(-900, 335), (1080, 310), (1900, 300), (1900, 405), (1080, 414), (-900, 432)],  # tabs
         [(-900, 425), (38, 420), (38, 1125), (-900, 1140)],                               # chat list
         [(375, 940), (890, 930), (895, 1062), (380, 1072)]]                               # recent files
REF = {"dark": ("own", 3, DARK), "light": ("hook2a", 3, LIGHT)}
S = 0.5


def frames(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3:
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)


def skin(img):
    h = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(h, (0, 70, 95), (24, 255, 255)) | cv2.inRange(h, (170, 70, 95), (180, 255, 255))
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))


def feats(sift, img, light):
    small = cv2.resize(img, None, fx=S, fy=S, interpolation=cv2.INTER_AREA)
    mask = np.full(small.shape[:2], 255, np.uint8)
    mask[int(1150 * S):] = 0  # the keyboard lies in another plane
    if not light:
        mask[cv2.dilate(skin(small), np.ones((9, 9), np.uint8)) > 0] = 0
    g = cv2.createCLAHE(4, (8, 8)).apply(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY))  # the white page is almost flat
    return sift.detectAndCompute(g, mask)


def match(bf, a, b):
    """Homography a -> b (full-size pixels) and its inlier count."""
    (ka, da), (kb, db) = a, b
    if da is None or db is None or len(kb) < 9:
        return None, 0
    good = [p[0] for p in bf.knnMatch(da, db, k=2) if len(p) == 2 and p[0].distance < 0.75 * p[1].distance]
    if len(good) < 12:
        return None, 0
    h, inl = cv2.findHomography(np.float32([ka[g.queryIdx].pt for g in good]) / S, np.float32([kb[g.trainIdx].pt for g in good]) / S, cv2.RANSAC, 5)
    if h is None or not 0.4 < abs(np.linalg.det(h[:2, :2])) < 2.5:
        return None, 0
    return h, int(inl.sum())


def one(job):
    out, name = job
    dst = f"{out}/cache/{name}.mov"
    if os.path.exists(dst):
        return name, None
    cv2.setNumThreads(1)
    sift, bf = cv2.SIFT_create(2500, contrastThreshold=0.015), cv2.BFMatcher()
    refs = {}
    for kind, (rn, ri, _) in REF.items():
        img = next(f for i, f in enumerate(list(frames(f"{out}/cache/{rn}.raw.mov"))) if i == ri)
        refs[kind] = feats(sift, img, kind == "light")
    raw = f"{out}/cache/{name}.raw.mov"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", raw, "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-c:v", "libx264", "-crf", "11", "-preset", "veryfast", "-threads", "1", "-c:a", "copy", dst + ".part.mov"], stdin=subprocess.PIPE)
    stats = []
    fs = list(frames(raw))
    # the user switches from the browser to the terminal inside a take, so the kind is decided per frame
    kinds = ["dark" if np.median(f[150:850, 200:].max(axis=2)) < 130 else "light" for f in fs]
    F = [feats(sift, f, k == "light") for f, k in zip(fs, kinds)]
    Hs = []
    for x, k in zip(F, kinds):
        h, n = match(bf, refs[k], x)
        Hs.append(h if n >= 12 else None); stats.append(n)
    # frames the reference did not match (blur, exposure): chain through a tracked neighbour, both ways
    for order, step in ((range(1, len(fs)), -1), (range(len(fs) - 2, -1, -1), 1)):
        for i in order:
            if Hs[i] is None and Hs[i + step] is not None and kinds[i] == kinds[i + step]:
                h, n = match(bf, F[i + step], F[i])
                if n >= 12:
                    Hs[i] = h @ Hs[i + step]
    known = [i for i, h in enumerate(Hs) if h is not None]
    known_of = {k: [i for i in known if kinds[i] == k] for k in set(kinds)}
    assert known, f"{name}: the screen was not found"
    if not all(known_of.values()):  # glare on the dark screen passes for a light one: use the kind that is tracked
        kinds = [k if known_of[k] else next(o for o in known_of if known_of[o]) for k in kinds]
    for i, f in enumerate(fs):
        m = np.zeros((H, W), np.uint8)
        # the nearest tracked frames on both sides: a lost frame gets the union of the two
        known = known_of[kinds[i]]
        near = [i] if Hs[i] is not None else [max((j for j in known if j < i), default=known[0]), min((j for j in known if j > i), default=known[-1])]
        for j in near:
            for p in REF[kinds[i]][2]:
                q = cv2.perspectiveTransform(np.float32([p]), Hs[j])[0]
                cv2.fillPoly(m, [np.int32(np.clip(q, -8000, 8000))], 255)
        if kinds[i] == "dark":
            m[cv2.erode(skin(f), np.ones((5, 5), np.uint8)) > 0] = 0
        m = cv2.GaussianBlur(cv2.resize(m, None, fx=.25, fy=.25), (0, 0), 2)
        m = cv2.resize(m, (W, H)).astype(np.uint16)[..., None]
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(f, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 3.2), (W, H))
        enc.stdin.write(((f * (255 - m) + b * m) // 255).astype(np.uint8).tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    os.replace(dst + ".part.mov", dst)
    return name, (len(fs), kinds.count('dark'), min(stats), sum(h is None for h in Hs))


if __name__ == "__main__":
    names = sys.argv[2:] or list(SEG)
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one, [(sys.argv[1], n) for n in names]):
            print(*r, flush=True)
