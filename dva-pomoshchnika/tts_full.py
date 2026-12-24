import json,base64,urllib.request,sys
V="BfVyIdPg9joQxukEjS3J"
T={"full3":"Перестань работать с нейросетью в одном длинном чате. Ты сам ей мешаешь. Обычно как? Чат заполнился, он начинает путаться, галлюцинировать. "
"Открываешь новый чат, а там пусто. Заново объясняй. Поэтому я настроил двух помощников. Первый заканчивает. Я вызываю его, и он сохраняет, что сделали, что решили, на чём остановились. "
"И всё это в моих заметках, а не в чате. Второй продолжает. В новом чате пишу: «продолжим работу над проектом». Он поднимает только нужное, и мы работаем с того же места. "
"Обоих отдаю бесплатно: гайд номер двадцать один в моём телеграме, ссылка в шапке профиля. Перешли тому, кто каждый раз начинает с нуля."}
print(sum(map(len,T.values())))
for k in sys.argv[1:] or T:
    d={"text":T[k],"model_id":"eleven_multilingual_v2","language_code":"ru","seed":7,"voice_settings":{"stability":.45,"similarity_boost":1.0,"style":.2,"use_speaker_boost":True,"speed":1.1}}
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
