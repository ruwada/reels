#!/usr/bin/env python3
"""Write edit.json for one hook reel next to its base.mov / words.json (see build.py).

    python3 plates.py h1 OUT_DIR
Question plates are timed from the words, so they follow any re-cut of the body.
"""
import json, sys

SUBS = {"style": "pop", "hl": "#6FF0C8", "text": "#FFFFFF", "top": 1420, "big": 104,
        "stroke": "#0B2A24", "stroke_w": 9, "fit": 0.88}
HOOK = {
    "h1": None,  # v2: he says the line himself right after the look
    "h2": {"small": "казалось бы,", "big": "при чём", "tag": "здесь телефон?", "top": 250, "at": "казалось"},
    "h3": None,  # the spoken hook already says it; a plate on top competed with the subtitles
    "h4": {"small": "ей 10 лет, и её", "big": "никто", "tag": "не заставляет чистить зубы", "top": 250, "at": None},
}
QUESTIONS = [("это", "пользователя", "1 · Как привлечь?"),
             ("почему", "снова", "2 · Зачем вернуться завтра?"),
             ("третье", "бизнес", "3 · Как на этом заработать?")]
DROP_FIRST = {"h1": 1}
# bridge from the family story to client work (h3's hook already sets up the business question)
BRIDGE = {"small": "так же мы делаем", "big": "каждый", "tag": "проект для клиентов", "top": 230}
NO_BRIDGE = {"h3"}  # "да?" off camera before the question, unclear in the recording


def find(words, w, after=0.0):
    for x in words:
        if x["s"] >= after and x["w"].lower().strip(",.?!") == w:
            return x
    raise SystemExit(f"word {w} not found after {after}")


def main(hook, out):
    d = f"{out}/{hook}"
    words = json.load(open(f"{d}/words.json"))[DROP_FIRST.get(hook, 0):]
    json.dump(words, open(f"{d}/words.sub.json", "w"), ensure_ascii=False, indent=0)
    body0 = json.load(open(f"{d}/meta.json"))["hook_end"]
    total = words[-1]["e"] + 1.0
    plates = []
    if HOOK[hook]:
        h = dict(HOOK[hook])
        at = h.pop("at")
        s = find(words, at)["s"] if at else 0.0
        plates.append(dict(h, style="pop", start=round(s, 2), end=round(body0 - 0.05, 2)))
    if hook not in NO_BRIDGE:
        k = find(words, "когда", find(words, "объединяем", body0)["e"])
        plates.append(dict(BRIDGE, style="pop", start=round(k["s"], 2),
                           end=round(find(words, "это", k["e"])["s"] - 0.15, 2)))
    t = find(words, "вопроса", body0)["e"]
    for a, b, text in QUESTIONS:
        wa, wb = find(words, a, t), find(words, b, t)
        plates.append({"text": text, "accent": text.split("· ")[1], "color": SUBS["hl"], "top": 200,
                       "start": round(wa["s"] - 0.1, 2), "end": round(wb["e"] + 0.35, 2)})
        t = wb["e"]
    q = plates[-3:]
    for a, b in zip(q, q[1:]):
        a["end"] = min(a["end"], b["start"])
    plates.append({"style": "pop", "small": "есть идея или проект?", "big": "пиши", "tag": "в директ",
                   "top": 230, "start": round(find(words, "есть", t)["s"], 2)})
    plan = {"src": "base.mov", "words": "words.sub.json", "out": f"haydelin-{hook}.mp4",
            "subs": SUBS, "plates": plates, "cards": [], "zooms": [], "enc": {"crf": 18}}
    json.dump(plan, open(f"{d}/edit.json", "w"), ensure_ascii=False, indent=1)
    print(hook, "body starts", round(body0, 2), "total~", round(total, 2))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
