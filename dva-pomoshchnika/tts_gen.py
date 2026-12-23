import json,base64,urllib.request,sys
V="BfVyIdPg9joQxukEjS3J"
B=("Я делаю по-другому. Перед тем как закрыть чат, вызываю помощника. Он записывает, что сделали, что решили и где остановились. Не в чат, а в мои заметки. Всё, чат можно закрывать. "
"Теперь смотри. Новый чат, пустой. Пишу: «продолжим работу над проектом». Второй помощник поднимает только нужное, и мы работаем с того же места. "
"Один заканчивает, другой продолжает. Обоих отдаю бесплатно: гайд номер двадцать один в моём телеграме, ссылка в шапке профиля. Перешли тому, кто каждый раз начинает с нуля.")
T={"h1":"Опять объясняешь нейросети свой проект с нуля? Открываешь новый чат, а он про него не знает ничего.",
"h2":"Новый чат. Одна фраза, и нейросеть уже знает, на чём мы остановились. А обычно он про твой проект не знает ничего.",
"h3":"Перестань работать с нейросетью в одном длинном чате. Он переполняется, и она начинает путаться. А откроешь новый, он про твой проект не знает ничего.",
"body":B}
print(sum(map(len,T.values())))
for k in sys.argv[1:] or T:
    d={"text":T[k],"model_id":"eleven_multilingual_v2","language_code":"ru","seed":7,"voice_settings":{"stability":.45,"similarity_boost":1.0,"style":.2,"use_speaker_boost":True,"speed":1.1}}
    if k!="body": d["next_text"]="Я делаю по-другому."
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128",json.dumps(d).encode(),{"Content-Type":"application/json","xi-api-key":"x"})
    j=json.load(urllib.request.urlopen(r,timeout=120)); open(f"tts/{k}.mp3","wb").write(base64.b64decode(j["audio_base64"]))
    a=j["alignment"]; w=[];c="";s=0
    for ch,x,y in zip(a["characters"]+[" "],a["character_start_times_seconds"]+[0],a["character_end_times_seconds"]+[0]):
        if ch.isspace():
            if c: w.append({"w":c,"s":round(s,3),"e":round(e,3)}); c=""
        else:
            if not c: s=x
            c+=ch; e=y
    json.dump(w,open(f"tts/{k}.json","w"),ensure_ascii=False); print(k,w[-1]["e"]," ".join(f"{x['w']}@{x['s']:.1f}" for x in w))
