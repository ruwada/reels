# Блокировка Claude: 4 рилса с разными хуками (23.12.2026)

Съёмка: IMG_1109–1112 (телефон над ноутбуком, HLG 4K). h1 «жалуются на блокировки», h2 «блокировка аккаунтов и потеря проектов»,
h3 короткий, h4 начинается с «продолжим» и Harness.

    python3 cut.py SRC OUT      # нарезка и тонмап (segs.py); SRC: 1109.mov…, tr/IMG_*/words.json, broll/<id>.mp4
    python3 blur.py OUT         # размытие терминала, вкладок, списка чатов на экране ноутбука
    python3 build.py h1 SRC OUT # base.mov, words.json, cards.json, edit.json
    python3 cards.py OUT h1
    python3 ../tools/render.py OUT/h1/edit.json
    python3 covers.py FRAMES OUT

Версия 2 (одна мысль на ролик, 18–24 с, живая карточка над руками, без стоковых вставок):

    python3 v2.py a SRC OUT     # a: колонки «пропадёт / останется», b: «одна копия = 0 копий», v: «продолжим» и Harness
    python3 ../tools/render.py OUT/v2-a/edit.json
    python3 covers_v2.py FRAMES OUT   # FRAMES/a.png, b.png, v.png из OUT/v2-*/hands.mov

Версия 3 (`v3/`: анимация из кода + свои кадры без клавиатуры + Pexels, три варианта под «продолжим»):

    python3 v3/v3.py 1|2|3 SRC OUT          # SRC/broll3/<id>.mp4; четвёртый аргумент "0,1.5" даёт только стоп-кадры
    python3 v3/covers_v3.py OUT DEST
