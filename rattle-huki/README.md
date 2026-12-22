# Rattle: 5 рилсов с разными хуками (22.12.2026)

Папка на Диске: IMG_1116–1131 (снято 21.12). Хуки h1–h5 = 1116, 1117, 1118, 1120, 1123; дальше «Знакомьтесь: Rattle» (1124)
и общее тело 1125 → 1126 → 1131. В каждом ролике свой цвет субтитров и свои 4 клипа Pexels (`LOOK` в build.py).

    python3 build.py h1 SRC OUT           # base.mov, words.json, edit.json (сегменты кешируются в OUT/cache)
    python3 cards.py OUT h1 h2 h3 h4 h5   # карточки: код Rattle и «×10»
    python3 ../tools/render.py OUT/h1/edit.json
    python3 covers.py FRAMES OUT

Перед render.py нужен OUT/cache/screen.mov: IMG_1124 с 4.0 с, 2 с, тот же тонмап `build.TONE`, 1080x1920.
Факты сверены с README github.com/anthropics/rattle: ускорение в 10 раз — цель, проект исследовательский.
