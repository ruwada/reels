# Хайделин: 4 рилса с разными хуками (15.12.2026)

Один общий «тело»-монтаж (история голосом из Haydelin.m4a + дочка IMG_0963 + экраны из ролика-инструкции v4,
потом лицо IMG_0975/IMG_0978 на «разных целях» и трёх вопросах) и четыре хука:
h1 сухая щётка (IMG_0959), h2 «дай телефон» (IMG_0958), h3 «нейросеть за вечер» (huk3.m4a + IMG_0969/0970/0963),
h4 дочка чистит сама (IMG_0963, без речи, плашка).

    python3 build.py h1 SRC OUT     # base.mov + words.json (сегменты кешируются в OUT/cache, тело общее)
    python3 plates.py h1 OUT        # edit.json: pop-субтитры с обводкой, плашка хука, 3 вопроса, призыв
    cd OUT/h1 && python3 ../../tools/render.py edit.json

SRC: оригиналы с Диска (папка «Хайделин»), v4.mp4 = haydelin-instrukciya-v4.mp4, tr/<имя>/words.json из tools/transcribe.py.
Для Telegram: x265 2 прохода 4300k (~45 МБ).
