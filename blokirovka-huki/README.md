# Блокировка Claude: 4 рилса с разными хуками (23.12.2026)

Съёмка: IMG_1109–1112 (телефон над ноутбуком, HLG 4K). h1 «жалуются на блокировки», h2 «блокировка аккаунтов и потеря проектов»,
h3 короткий, h4 начинается с «продолжим» и Harness.

    python3 cut.py SRC OUT      # нарезка и тонмап (segs.py); SRC: 1109.mov…, tr/IMG_*/words.json, broll/<id>.mp4
    python3 blur.py OUT         # размытие терминала, вкладок, списка чатов на экране ноутбука
    python3 build.py h1 SRC OUT # base.mov, words.json, cards.json, edit.json
    python3 cards.py OUT h1
    python3 ../tools/render.py OUT/h1/edit.json
    python3 covers.py FRAMES OUT
