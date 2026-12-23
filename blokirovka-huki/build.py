#!/usr/bin/env python3
"""Base cut, words.json, cards.json and edit.json of one reel.   python3 build.py h1..h4 SRC_DIR OUT_DIR
Run cut.py and blur.py first; then cards.py and tools/render.py OUT_DIR/<reel>/edit.json"""
import json, os, subprocess, sys
from segs import SEG

# the lamp is yellow and the skin comes out orange after the tonemap
GRADE = "eq=saturation=0.82:gamma=0.90,colorbalance=rm=-0.03:bm=0.06:bh=0.02,format=yuv420p"
LOCAL = ["local_a", "local_b", "local_c"]
REMOTE = ["rem_a", "rem_b", "rem_c", "rem_d", "rem_e"]
LIST = ["l1", "l2", "l3", "l4", "l5", "bud", "tok_a", "tok_b"]
NEW = ["new_a", "new_b", "new_c", "new_d"]
CUT = {
    "h1": ["hook1a", "hook1b", "hook1c", "tips", *LOCAL, *REMOTE, "own", "help", *LIST, *NEW, "new_e"],
    "h2": ["hook2a", "hook2b", "loss_a", "loss_b", "tips", *LOCAL, *REMOTE, "own", "help", *LIST, *NEW, "new_e"],
    "h3": ["loss_c", "loss_b", "tips", *LOCAL, *REMOTE, "own", *NEW, "new_e"],
    "h4": [*NEW, "own", "help", *LIST, "loss_a", "loss_b", "keep", *REMOTE],
}
# subtitle accent; B-roll (Pexels id, from) for: pain, local copy, remote copy, harness; opening plate
LOOK = {
    "h1": ("#5CC8FF", (7660187, 1), (30730786, 5), (6549657, 3), (39425816, 2), ("claude блокирует", "аккаунты", "как не потерять проекты")),
    "h2": ("#C6F432", (5197237, 7), (7986204, 2), (8869639, 12), (35069359, 2), ("аккаунт закрыли", "а проекты?", "останутся, если сделать 2 вещи")),
    "h3": ("#FFB02E", (6623022, 1), (8053942, 3), (6279420, 2), (34771072, 3), ("если аккаунт", "закроют", "что у тебя останется?")),
    "h4": ("#3DE0C0", (5483089, 4), None, (41219587, 0.5), (9288163, 2), ("новая сессия", "1 слово", "и работа продолжается")),
}
FIX = {"клауд": "Claude", "удаленном": "удалённом", "репозиторе": "репозитории,", "репозитори": "репозитории", "хаб": None, "гит": "GitHub,",
       "гитлаб": "GitLab,", "харнес": "Harness,", "токины": "токены", "сохранять": "сохраняйте", "эфортов": "эффортов", "вс": "VS",
       "кот": "Code", "данные": "данные,", "проекты": "проекты,", "скиллы": "скиллы,", "инструменты": "инструменты", "агентов": "агентов,"}
AT = {("1111", 48.80): "в удалённом", ("1112", 100.20): "с минимальными",
      ("1109", 5.49): "кто-то", ("1109", 5.69): None, ("1109", 10.53): "нет.", ("1111", 17.66): "всё", ("1111", 41.51): "всё", ("1111", 40.19): "ещё",
      ("1111", 8.14): "свою.", ("1111", 14.30): "советов:", ("1111", 1.30): "чтобы", ("1111", 24.27): "себя.", ("1111", 26.73): "Code.", ("1111", 49.32): "репозитории.",
      ("1112", 5.70): "разработал.", ("1112", 24.38): "проектов.", ("1112", 89.27): "ты", ("1112", 89.75): "сказать,", ("1111", 0.90): "случае,", ("1111", 45.87): "случае",
      ("1109", 3.80): "Claude.", ("1109", 5.85): "говорит:", ("1109", 7.33): "местоположения.", ("1111", 21.98): "Code,", ("1111", 1.82): "потерять",
      ("1111", 17.06): "держите", ("1111", 16.74): "первое:", ("1111", 18.38): "локально.", ("1111", 38.83): "локально,",
      ("1111", 44.99): "разницы.", ("1111", 47.40): "локально,", ("1112", 40.66): "Harness", ("1112", 41.70): "подготовил:",
      ("1112", 43.06): "оркестрация,", ("1112", 45.46): "контекста,", ("1112", 49.30): "роутинг,", ("1112", 51.26): "исполнителями,",
      ("1112", 53.66): "результатов,", ("1112", 57.32): "повторов,", ("1112", 63.04): "токенов.", ("1112", 23.22): "локально",
      ("1112", 91.43): "сессию:", ("1112", 91.91): "«продолжим»,", ("1112", 99.44): "контекст", ("1112", 13.75): "как"}


def assemble(names, src, out, work, cuts=("hook1c", "loss_b", "rem_e", "tok_b", "new_d")):
    """Joins the segments into work/base.mov and words.json. -> words, seconds, {(source, word start): time}, {segment: start}"""
    os.makedirs(work, exist_ok=True)
    words, t, lst, at, seg0, used = [], 0.0, [], {}, {}, set()
    for n in names:
        s, a, b = SEG[n]
        seg0[n] = t
        lst.append(f"file '{os.path.abspath(out)}/cache/{n}.mov'")
        for w in json.load(open(f"{src}/tr/IMG_{s}/words.json")):
            # the recogniser may mark a word up to 0.3 s early; "used" keeps it out of the next adjoining cut
            if a - 0.3 <= w["s"] < b - 0.05 and (w["s"] >= a - 0.05 or w["e"] > a + 0.1) and (s, w["s"]) not in used:
                used.add((s, w["s"]))
                x = round(max(w["s"], a) - a + t, 3)
                k = (s, round(w["s"], 2))
                at.setdefault(k, x)
                txt = AT.get(k, FIX.get(w["w"], w["w"]))
                if txt and " " in txt:  # a preposition the recogniser swallowed
                    pre, txt = txt.split(" ")
                    words.append({"w": pre, "s": x, "e": round(x + 0.06, 3)}); x = round(x + 0.06, 3)
                if txt:
                    words.append({"w": txt, "s": x, "e": round(max(min(w["e"], b) - a + t, x + 0.1), 3)})
        t += b - a
        if n in cuts:
            words[-1]["cut"] = round(t, 3)
    open(f"{work}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-vf", GRADE, "-c:v", "libx264", "-crf", "11", "-preset", "veryfast", "-c:a", "copy", f"{work}/base.mov"], check=True)
    json.dump(words, open(f"{work}/words.json", "w"), ensure_ascii=False, indent=0)
    return words, t, at, seg0


def main(reel, src, out):
    work = f"{out}/{reel}"
    words, t, at, seg0 = assemble(CUT[reel], src, out, work)
    hl, pain, local, remote, harn, hook = LOOK[reel]
    clip = lambda c, a, d: {"kind": "clip", "file": os.path.abspath(f"{src}/broll/{c[0]}.mp4"), "from": c[1], "start": round(a, 2), "end": round(a + d, 2)}
    card = lambda n, a, b: {"kind": "clip", "file": f"{os.path.abspath(out)}/cards/{reel}-{n}.mp4", "grade": False, "start": round(a, 2), "end": round(b, 2)}
    T = lambda s, x: at[(s, x)]
    cards = []
    if reel == "h1":
        cards.append(clip(pain, T("1109", 6.29) - 0.05, 2.2))
    else:
        cards.append(clip(pain, T("1111", 1.66) - 0.05, 2.4) if reel != "h2" else clip(pain, seg0["hook2b"], 1.4 + 1.2))
    if local:
        cards.append(clip(local, T("1111", 19.78), 2.45))
    cards.append(clip(remote, T("1111", 42.59) - 0.05, 2.7))
    cards.append(clip(harn, T("1112", 21.82) if "help" in CUT[reel] else T("1112", 3.90), 2.5 if "help" in CUT[reel] else 2.3))
    tm = {}
    if "l1" in CUT[reel]:
        c0, c1 = T("1112", 42.26) - 0.25, seg0["bud"] - 0.03
        cards.append(card("list", c0, c1))
        tm["list"] = [round(T("1112", x) - c0, 2) for x in (42.26, 43.90, 46.22, 50.58, 52.10)] + [round(c1 - c0, 2)]
    c0, c1 = T("1112", 91.91) - 0.55, seg0["new_d"] + (0.9 if reel == "h4" else 0.55)
    cards.append(card("new", c0, c1))
    tm["new"] = [0.45, round(T("1112", 98.92) - c0, 2), round(c1 - c0, 2)]
    json.dump(tm, open(f"{work}/cards.json", "w"))
    end0 = seg0["new_d"] + 0.6 if reel != "h4" else seg0["rem_d"] + 0.3
    plate = lambda p, a, b: {"style": "pop", "small": p[0], "big": p[1], "tag": p[2], "top": 150, "start": round(a, 2), "end": round(b, 2)}
    json.dump({"src": "base.mov", "words": "words.json", "out": f"blokirovka-huk-{reel[1]}.mp4", "transition": "sharp",
               "subs": {"style": "pop", "hl": hl, "text": "#FFFFFF", "top": 1290, "big": 108, "stroke": "#14151C", "stroke_w": 9, "fit": 0.88},
               "cards": sorted(cards, key=lambda c: c["start"]), "enc": {"crf": 19, "preset": "medium"},
               "plates": [plate(hook, 0, 1.85 if reel == "h4" else 2.6), plate(("пригодится", "сохрани", "и перешли тому, кто работает в claude"), end0, t)]},
              open(f"{work}/edit.json", "w"), ensure_ascii=False, indent=1)
    print(reel, f"{t:.1f}s |", " ".join(w["w"] for w in words)); print([(c["start"], c["end"], c["file"].split("/")[-1]) for c in sorted(cards, key=lambda c: c["start"])])


if __name__ == "__main__":
    main(*sys.argv[1:4])
