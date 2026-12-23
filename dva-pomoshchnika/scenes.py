FULL = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
HAND = "crop=1080:900:0:415,eq=saturation=0.82:gamma=0.90,colorbalance=rm=-0.03:bm=0.06:bh=0.02"
CSS = """
.h1{left:50px;right:50px;top:215px;font-size:80px;text-align:center}.h1 b,.hl{color:var(--hl)}
.bot{position:absolute;left:36px;background:var(--soft);border-radius:34px 34px 34px 8px;padding:24px 32px;font:700 42px/1.3 Manrope;max-width:800px}
.row{position:absolute;left:44px;right:36px;font:800 48px/1.2 Manrope}.row small{display:block;font:700 34px/1.4 Manrope;color:var(--dim)}
.meter{position:absolute;left:44px;right:44px;height:26px;border-radius:13px;background:var(--line);overflow:hidden}.meter i{display:block;height:100%;border-radius:13px}
.plate{left:60px;right:60px;border-radius:40px;background:var(--hl);color:var(--on);text-align:center;padding:36px 24px}
"""
# Common body. N = number of the reel: the same words, but different pictures and transitions.
JS = """
const en=(...a)=>a[N-1],S=(t,k)=>SFX.push([t,k]);
const win=(title,inner,top=210,h=930,id='w')=>`<div class="x win" id=${id} style="top:${top}px;height:${h}px"><div class=bar>${title}</div>${inner}</div>`;
const pop=(e,k,y=40)=>{e.style.opacity=cl(k*1.5);e.style.transform=`translateY(${y*(1-k)}px) scale(${.92+.08*k})`};
const TALK=[['me','Клиент просит добавить оплату'],['bot','Подключил, вот что изменилось…'],['me','А если он нажмёт дважды?'],['bot','Тогда нужна защита от повторов'],['me','Делай, и проверь ещё раз'],['bot','Готово. Осталась одна проверка'],['me','И поменяй текст на кнопке'],['bot','Поменял на «Оплатить заказ»']];
const talk=(n,y0,dy)=>Array.from({length:n},(_,i)=>{const r=TALK[i%TALK.length];return `<div class=${r[0]} style="top:${y0+i*dy}px;font-size:40px;padding:22px 30px;font-weight:700">${r[1]}</div>`}).join('');
const empty=(ask)=>`<div class="x u" style="left:0;right:0;top:330px;text-align:center;font-size:58px;color:var(--dim)">пустой чат</div><div class=bot id=ask style="top:560px;font-size:54px;font-weight:800">${ask}</div>`;
const folder=(x,y,w,id='fo')=>`<svg class=x id=${id} style="left:${x}px;top:${y}px" width=${w} height=${w*.8} viewBox="0 0 24 19"><path d="M1 3a1.8 1.8 0 0 1 1.8-1.8h5.600L10.800 4h10.400A1.8 1.8 0 0 1 23 5.800V16a1.8 1.8 0 0 1-1.800 1.800H2.800A1.8 1.8 0 0 1 1 16z" fill="var(--hl)"/></svg>`;
function body(E){const a=D.o-.12,z=x=>x-.08;
// 1. the old chat is full, the helper is called
scene(a,z(B['он']),E[0],win('старый чат',`<div class="x" id=tk style="left:0;right:0;top:0;height:560px;overflow:hidden">${talk(4,110,122)}</div><div class="x u" style="left:44px;top:600px;font-size:36px;letter-spacing:-1px">память чата почти полная</div><div class=meter style="top:670px"><i style="background:var(--red)"></i></div><div class=me id=call style="top:735px;font:800 56px/1.15 Unbounded;letter-spacing:-3px"></div>`),(t,e)=>{const q=B['вызываю']-a;$('.meter i',e).style.width=mix(72,97,c(t,.2,1.6))+'%';$('#call',e).textContent=type('заканчиваем',t,q-.1,.5)+(t<q+.45?'|':'');$('#w',e).style.transform=`scale(${mix(1,1.03,cl(t/3))})`});
S(B['вызываю']+.45,'send');
// 2. it writes three things down
const R=[['что сделали','оплату и защиту от повторов','сделали'],['что решили','повторный заказ не создаём','решили'],['где остановились','осталась одна проверка','остановились']];
scene(z(B['он']),z(B['не']),E[1],(en(1,0,1)?`<div class=vid style="height:560px">${pic('write',0,940)}</div>`:`<div class="x u h1">помощник<br><b>записывает</b></div>`)+R.map((r,i)=>`<div class="x win rr" style="top:${en(600,440,600)+i*en(196,235,196)}px;height:${en(176,205,176)}px;padding:${en(28,40,28)}px 0 0 150px"><b class=x style="left:36px;top:${en(46,60,46)}px;width:84px;height:84px;border-radius:26px;background:var(--hl);color:var(--on);font:900 50px/84px Manrope;text-align:center">✓</b><div style="font:800 32px/1.2 Unbounded;letter-spacing:-1px;color:var(--hlt)">${r[0]}</div><div style="font:800 45px/1.3 Manrope;margin-top:8px">${r[1]}</div></div>`).join(''),(t,e)=>e.querySelectorAll('.rr').forEach((x,i)=>{const k=c(t,B[R[i][2]]-B['он']-.1,.3);x.style.opacity=k;x.style.transform=en(`translateY(${70*(1-k)}px)`,`translateX(${-500*(1-k)}px)`,`rotate(${5*(1-k)}deg) scale(${.8+.2*k})`)}));
R.forEach(r=>S(B[r[2]]-.1,'pop'));
// 3. not into the chat but into my notes
scene(z(B['не']),z(B['всё']),E[2],`<div class="x win" id=ch style="left:60px;width:440px;top:300px;height:560px;text-align:center"><div class=bar style="padding:0">чат</div><div class="x u" id=no style="left:0;right:0;top:200px;font-size:170px;color:var(--red);letter-spacing:0">×</div></div><div class="x win" id=nt style="left:580px;width:440px;top:300px;height:560px;text-align:center"><div class=bar style="padding:0">мои заметки</div>${folder(70,190,300)}</div><div class="x" id=pg style="left:195px;top:540px;width:170px;height:210px;border-radius:18px;background:#fff;box-shadow:0 14px 40px #0006;padding:34px 24px"><div style="height:16px;background:#bbb;border-radius:8px"></div><div style="height:16px;background:#bbb;border-radius:8px;margin-top:22px"></div><div style="height:16px;width:60%;background:#bbb;border-radius:8px;margin-top:22px"></div></div><div class="x u" style="left:60px;right:60px;top:930px;font-size:58px;text-align:center">лежит <span class=hl>у меня</span>,<br>а не в чате</div>`,(t,e)=>{const k=c(t,B['мои']-B['не']-.25,.55);$('#pg',e).style.transform=`translate(${520*k}px,${-60*k-190*Math.sin(Math.PI*k)}px) rotate(${10*Math.sin(Math.PI*k)}deg) scale(${1-.35*k})`;$('#no',e).style.opacity=c(t,.25,.2);$('#ch',e).style.opacity=1-.5*k;$('#nt',e).style.transform=`scale(${1+.06*Math.sin(Math.PI*c(t,B['мои']-B['не']+.2,.4))})`});
S(B['мои']-.25,'paper');
// 4. the chat can be closed
if(N<3)scene(z(B['всё']),z(B['теперь']),E[3],pic('leave',0)+'<div class=shade></div>',null,1);
else scene(z(B['всё']),z(B['теперь']),E[3],`<div class="x u h1">чат можно<br>закрывать</div>`+win('старый чат',talk(6,120,122),470,690),(t,e)=>{const q=B['закрывать']-B['всё'],k=c(t,q,.35);$('#w',e).style.transform=`scale(${1-.96*c(t,q+.4,.25)},${1-.985*k})`;$('#w',e).style.opacity=t>q+.62?0:1});
S(B['закрывать'],'lock');
// 5. a new chat, empty
const p=B['пишу'];
if(N!=2)scene(z(B['теперь']),z(p),E[4],`<div class=vid>${pic('hand',0,940)}</div><div class="x u" style="left:60px;right:60px;top:990px;font-size:66px;text-align:center">новый чат, <span class=hl>пустой</span></div>`);
else scene(z(B['теперь']),z(p),E[4],win('новый чат',`<div class="x u" id=em style="left:0;right:0;top:330px;text-align:center;font-size:72px;color:var(--dim)">пусто</div>`),(t,e)=>pop($('#em',e),c(t,B['пустой']-B['теперь']-.1,.3)));
S(z(B['теперь']),'whoosh');
// 6. the phrase
const ty=B['продолжим']-p+.05,tl=B['проектом']-B['продолжим']+.35;
scene(z(p),z(B['второй']),E[5],win('новый чат',`<div class=me id=ph style="left:60px;right:60px;top:${en(280,300,270)}px;max-width:none;font:800 74px/1.18 Unbounded;letter-spacing:-4px;padding:50px 46px;min-height:360px"></div>`),(t,e)=>{$('#ph',e).textContent=type('продолжим работу над проектом',t,ty,tl)+'|';});
for(let i=0;i<13;i++)S(p+ty+i*tl/13,'key');S(B['второй']-.22,'send');
// 7. only the needed notes
const NT=['оплата','логотип','защита от повторов','встреча','что решили','черновик','старые цены','где остановились','идеи'],PK=[2,4,7];
const t7=B['поднимает']-B['второй'];
if(N==1)scene(z(B['второй']),z(B['и1']??B['и']),E[6],`<div class="x u h1">берёт <b>только нужное</b></div>`+NT.map((n,i)=>`<div class="x win nn" style="left:${60+(i%3)*325}px;width:310px;top:${430+(i/3|0)*245}px;height:225px;border-radius:30px;font:800 38px/1.2 Manrope;display:flex;align-items:center;justify-content:center;text-align:center;padding:12px">${n}</div>`).join(''),(t,e)=>e.querySelectorAll('.nn').forEach((x,i)=>{const s=PK.indexOf(i),k=c(t,t7+(s<0?0:s*.16),.35);x.style.opacity=s<0?1-.72*k:1;x.style.transform=s<0?`scale(${1-.05*k})`:`translateY(${-22*k}px) scale(${1+.05*k})`;x.style.background=s>=0&&k>.3?'var(--hl)':'var(--card)';x.style.color=s>=0&&k>.3?'var(--on)':'var(--ink)'}));
else scene(z(B['второй']),z(B['и1']??B['и']),E[6],`<div class=vid style="height:760px">${pic('need',0,940,1.3)}</div>`+['что решили','где остановились','что дальше'].map((n,i)=>`<div class="x win nn" style="top:${800+i*125}px;height:108px;border-radius:32px;font:800 50px/108px Manrope;text-align:center;background:var(--hl);color:var(--on)">${n}</div>`).join(''),(t,e)=>e.querySelectorAll('.nn').forEach((x,i)=>{const k=bk(t,t7+i*.18,.35);x.style.opacity=cl(k*2);x.style.transform=en('',`translateY(${120*(1-k)}px)`,`scale(${k})`)}));
[0,1,2].forEach(i=>S(B['поднимает']+i*.17,'pop'));
// 8. it goes on from the same place
const s8=B['и1']??B['и'],L=[['Остановились на','защите от повторов'],['Решили','второй заказ не создаём'],['Осталось','проверить двойное нажатие']];
scene(z(s8),z(B['один']),E[7],win('новый чат',`<div class=me style="top:120px;font-size:40px">продолжим работу над проектом</div>${L.map((r,i)=>`<div class="row an" style="top:${270+i*150}px"><small>${r[0]}</small>${r[1]}</div>`).join('')}<div class=bot id=go style="top:745px;font:800 58px/1.2 Unbounded;background:var(--hl);color:var(--on);letter-spacing:-2px">Продолжаю</div>`),(t,e)=>{e.querySelectorAll('.an').forEach((x,i)=>pop(x,c(t,.05+i*.17,.25)));pop($('#go',e),bk(t,B['места']-s8-.05))});
S(B['места'],'send');
// 9. two helpers
const ic=[`<path d="M5 12.500l4.500 4.500L19 7.500"/>`,`<path d="M8 5l11 7-11 7z"/>`];
scene(z(B['один']),z(B['обоих']),E[8],`<div class="x u h1">два помощника</div>`+[['заканчивает','сохраняет работу'],['продолжает','поднимает нужное']].map((r,i)=>`<div class="x win hh" style="${en(`left:${60+i*490}px;width:470px;top:400px;height:720px;text-align:center;padding-top:80px`,`top:${380+i*385}px;height:360px;padding:75px 0 0 340px`,`left:${i?200:60}px;width:820px;top:${380+i*385}px;height:360px;padding:75px 0 0 300px`)}"><div class="${en('','x','x')}" style="${en('margin:0 auto 60px','left:60px;top:70px','left:44px;top:70px')};width:220px;height:220px;border-radius:64px;background:${i?'var(--ink)':'var(--hl)'};display:flex;align-items:center;justify-content:center"><svg width=140 height=140 viewBox="0 0 24 24" fill=none stroke="${i?'var(--bg)':'var(--on)'}" stroke-width=3 stroke-linecap=round stroke-linejoin=round>${ic[i]}</svg></div><div class=u style="font-size:${en(46,60,56)}px">${r[0]}</div><div style="font:700 ${en(38,44,42)}px/1.3 Manrope;color:var(--dim);margin-top:18px">${r[1]}</div></div>`).join(''),(t,e)=>e.querySelectorAll('.hh').forEach((x,i)=>{const k=bk(t,i?B['другой']-B['один']:.02,.35);x.style.opacity=cl(k*2);x.style.transform=en(`scale(${.7+.3*k})`,`translateX(${(i?600:-600)*(1-k)}px)`,`translateY(${300*(1-k)}px) rotate(${(i?6:-6)*(1-k)}deg)`)}));
S(B['один']+.02,'pop');S(B['другой'],'pop');
// 10. how to get them
const o=B['обоих'];
scene(z(o),z(B['перешли']),E[9],`<div class="x u" id=fr style="left:60px;right:60px;top:215px;font-size:62px;text-align:center">оба помощника<br><span class=hl>бесплатно</span></div><div class="x plate" id=gd style="top:400px;height:330px;padding-top:40px"><div class=u id=g1 style="font-size:58px">цена</div><div class=u id=g2 style="font-size:170px;letter-spacing:-10px;line-height:1">0 ₽</div></div><div class="x win" id=pr style="top:770px;height:390px"><div class=x style="left:44px;top:44px;width:130px;height:130px;border-radius:50%;background:var(--ink);color:var(--bg);font:800 50px/130px Unbounded;text-align:center">ID</div><div class=x style="left:205px;top:58px;font:800 50px/1.1 Manrope">islam.devai</div><div class=x style="left:205px;top:120px;font:700 36px/1.2 Manrope;color:var(--dim)">шапка профиля</div><div class=x id=ln style="left:44px;right:44px;top:215px;height:130px;border-radius:32px;border:5px solid var(--line);font:800 46px/120px Manrope;padding-left:36px;white-space:nowrap">t.me/islamdevai <span class=x style="right:34px;color:var(--hlt)">Telegram</span></div></div>`,(t,e)=>{const g=B['гайд']-o-.05;$('#g1',e).textContent=t<g?'цена':'гайд';$('#g2',e).textContent=t<g?'0 ₽':'№21';pop($('#gd',e),t<g?bk(t,.25,.3):.6+.4*bk(t,g,.35),60);$('#gd',e).style.opacity=t<.25?0:1;pop($('#pr',e),c(t,B['телеграме']-o-.15,.3),120);const k=c(t,B['ссылка']-o,.3);$('#ln',e).style.borderColor=k>.2?'var(--hl)':'var(--line)';$('#ln',e).style.transform=`scale(${1+.05*Math.sin(Math.PI*cl((t-(B['ссылка']-o))/.5))+.05*Math.sin(Math.PI*cl((t-(B['шапке']-o))/.5))})`});
S(o+.2,'pop');S(B['гайд']-.05,'drop');S(B['ссылка'],'send');
// 11. send it to
const last=`<div class="x plate u" id=cta style="top:${en(940,900,985)}px;font-size:58px">перешли тому,<br>кто начинает с нуля</div>`;
if(N!=2)scene(z(B['перешли']),D.total,E[10],(N==1?pic('share',0)+'<div class=shade></div>':`<div class=vid>${pic('share',0,940)}</div>`)+last,(t,e)=>pop($('#cta',e),bk(t,.15)),N==1);
else scene(z(B['перешли']),D.total,E[10],`<div class="x u h1" style="font-size:92px">новый чат.<br><b>1 фраза.</b></div>`+win('новый чат',`<div class=me style="left:60px;right:60px;max-width:none;top:130px;font:800 52px/1.2 Unbounded;letter-spacing:-3px">продолжим работу над проектом</div>`,460,400)+last,(t,e)=>pop($('#cta',e),bk(t,.2)));
}
"""
BE = [["он", "it writes down what we did and decided"], ["не", "not in the chat, but in my own notes"], ["всё", "now the chat can be closed"], ["теперь", "now look: a new, empty chat"], ["пишу", "I type: let's continue the project"],
      ["второй", "helper two brings up only what's needed"], ["и1", "and we go on from the same place"], ["один", "one finishes, the other continues"], ["обоих", "both are free: guide 21 in my Telegram"], ["ссылка", "the link is in my bio"], ["перешли", "send it to someone who starts from zero"]]
B0 = [["я", "I do it differently"], ["перед", "before closing the chat I call a helper"]]
V = {
 "1": dict(name="pomoshchniki-1-opyat-s-nulya", en=[[0, "explaining your project from zero again?"], ["h:открываешь", "a new chat knows nothing about it"]] + B0 + BE,
   col=dict(bg="#E9F1EA", ink="#10231B", card="#FFFFFF", soft="#E9F1EA", hl="#0B7A48", hlt="#0B7A48", hp="#8CF5BE", on="#FFFFFF", dim="#6D8076", line="#DCE7DE", shd="#1b4a3026", st="#10231B", sh="#0B7A48", red="#E0462F"),
   clips={"explain": ("4872941@1.2", FULL), "write": ("39425781@3", FULL + ",crop=1080:940:0:760"), "leave": ("7252269@4", FULL), "hand": ("local_a@1.9", HAND), "share": ("17808481", FULL)},
   js="""
scene(0,H['открываешь']-.08,'cut',pic('explain',0)+`<div class=shade></div><div class="x u h1" style="color:#fff;font-size:100px;text-shadow:0 6px 30px #000c">новый чат =<br><span style="color:var(--hp)">всё сначала</span></div>`,null,1);
scene(H['открываешь']-.08,D.o-.12,'up',win('новый чат',empty('Какой проект? Расскажи с самого начала')),(t,e)=>pop($('#ask',e),bk(t,H['не']-H['открываешь']-.1)));
S(H['открываешь']-.1,'whoosh');S(H['не'],'drop');
body(['slide','wipe','cut','fade','zoom','up','cut','slide','iris','up','fade']);"""),
 "2": dict(name="pomoshchniki-2-odna-fraza", en=[[0, "a new chat. one phrase"], ["h:и", "and it knows where we stopped"], ["h:а", "usually it knows nothing about your project"]] + B0 + BE,
   col=dict(bg="#0B0E0D", ink="#F1F6F2", card="#171D1A", soft="#222B26", hl="#B9FF3D", hlt="#B9FF3D", hp="#B9FF3D", on="#0E1408", dim="#8FA097", line="#2B3530", shd="#0009", st="#F1F6F2", sh="#B9FF3D", red="#FF5B4A"),
   clips={"think": ("39500867@1", FULL), "leave": ("6898099@6", FULL), "need": ("41644604@0.9", FULL + ",crop=1080:940:0:420"), "write": ("39425781@3", FULL)},
   js="""
const q=H['одна'],kn=H['знает'];
scene(0,H['а']-.08,'cut',`<div class="x u h1" style="font-size:92px;letter-spacing:-5px"><b>1 фраза</b><br>вместо объяснений</div>`.replace('font-size:92px','font-size:74px')+win('новый чат',`<div class=me id=ph style="left:44px;top:120px;max-width:none;font:800 54px/1.2 Unbounded;letter-spacing:-3px;min-height:180px"></div>${[['Проект','приём оплаты'],['Остановились на','защите от повторов']].map((r,i)=>`<div class="row an" style="top:${345+i*145}px"><small>${r[0]}</small>${r[1]}</div>`).join('')}`,440,720),(t,e)=>{$('#ph',e).textContent=type('продолжим работу над проектом',t+.35,0,kn-.25)+'|';e.querySelectorAll('.an').forEach((x,i)=>pop(x,bk(t,i?H['остановились']-.05:kn-.05)))});
for(let i=0;i<9;i++)S(.04+i*kn/11,'key');S(kn-.1,'send');S(H['остановились'],'pop');
scene(H['а']-.08,D.o-.12,'zoom',pic('think',0)+`<div class=shade></div><div class="x u h1" style="color:#fff;font-size:92px;text-shadow:0 6px 30px #000c">а обычно?<br><span style="color:var(--hp)">«какой проект?»</span></div>`.replace('font-size:92px','font-size:84px'),null,1);
S(H['а']-.1,'whoosh');
body(['wipe','slide','up','iris','cut','fade','zoom','cut','slide','wipe','up']);"""),
 "3": dict(name="pomoshchniki-3-dlinnyj-chat", en=[[0, "stop working with AI in one long chat"], ["h:он", "it fills up"], ["h:и", "and the AI starts to get confused"], ["h:а", "a new one knows nothing about your project"]] + B0 + BE,
   col=dict(bg="#FF6A3D", ink="#1C0F0A", card="#FFF6EF", soft="#FFE3D3", hl="#1C0F0A", hlt="#D8431A", hp="#FFD9A8", on="#FFF6EF", dim="#8C6A5B", line="#F3DACB", shd="#5a1c0540", st="#1C0F0A", sh="#FFFFFF", red="#E0301E"),
   clips={"lost": ("8731296", FULL), "write": ("6177768@1.2", FULL + ",crop=1080:940:0:760"), "hand": ("rem_b", HAND), "need": ("8869921@2", FULL + ",crop=1080:940:0:300"), "share": ("4974700", FULL + ",crop=1080:940:0:560")},
   js="""
const u=H['и'];
scene(0,u-.08,'cut',`<div class="x u h1" style="font-size:82px">длинный чат<br><span style="color:#fff">портит работу</span></div>`+win('один и тот же чат',`<div class=x style="left:0;right:0;top:95px;height:470px;overflow:hidden"><div id=tk style="position:absolute;left:0;right:0;top:0">${talk(40,20,118)}</div></div><div class="x u" style="left:44px;top:595px;font-size:36px;letter-spacing:-1px">память чата</div><div class="x u" id=pc style="right:44px;top:595px;font-size:36px;letter-spacing:-1px"></div><div class=meter style="top:655px"><i></i></div>`,430,730),(t,e)=>{const k=cl((t+.3)/(H['переполняется']+.5));$('#tk',e).style.transform=`translateY(${-3700*k*k-120*k}px)`;const p=Math.round(mix(58,100,k));$('.meter i',e).style.width=p+'%';$('.meter i',e).style.background=p>85?'var(--red)':'var(--ink)';$('#pc',e).textContent=p+'%';$('#pc',e).style.color=p>85?'var(--red)':'var(--ink)';const s=t>H['переполняется']+.45?Math.sin(t*60)*7:0;$('#w',e).style.transform=`translateX(${s}px)`});
S(H['переполняется']+.45,'lock');
scene(u-.08,H['а']-.08,'cut',pic('lost',0)+'<div class=shade></div>',null,1);S(u-.08,'drop');
scene(H['а']-.08,D.o-.12,'up',win('новый чат',empty('Какой проект? Расскажи с самого начала')),(t,e)=>pop($('#ask',e),bk(t,H['не']-H['а']-.1)));S(H['не'],'pop');
body(['iris','up','slide','cut','wipe','zoom','slide','up','cut','iris','wipe']);"""),
}
