CSS = """
.h1{word-spacing:10px;left:50px;right:50px;top:215px;font-size:84px;text-align:center}.hl{color:var(--hl)}
.bot{position:absolute;left:36px;background:var(--soft);color:var(--ink);border-radius:34px 34px 34px 8px;padding:24px 32px;font:700 42px/1.3 Manrope;max-width:800px}
.row{position:absolute;left:44px;right:36px;font:800 48px/1.2 Manrope}.row small{display:block;font:700 34px/1.4 Manrope;color:var(--dim)}
.plate{left:60px;right:60px;border-radius:40px;background:var(--hl);color:var(--on);text-align:center;padding:36px 24px}
#fz{position:absolute;inset:0;transform-origin:50% 48%}.top{position:absolute;inset:0;background:linear-gradient(#0008,#0003 24%,#0000 36%,#0000 62%,#0009 84%)}
.lap{height:1080px;background:#12161e}.lap img.v{height:1080px}
.scr{position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0;background:#12161e;color:#F2F5FA;overflow:hidden}
.scr .t{position:absolute;left:0;right:0;top:0;height:86px;background:#1B212C;font:800 40px/86px Manrope;padding-left:120px;color:#9AA6B8}
.scr .m,.scr .r{position:absolute;border-radius:30px;padding:20px 34px;font:700 50px/1.2 Manrope;white-space:nowrap}.scr .m{background:var(--hl);color:var(--on);right:560px}.scr .r{background:#2A3242;left:130px}
.gl{position:absolute;inset:0;background:linear-gradient(112deg,#fff0 48%,#ffffff1c 60%,#fff0 74%)}
"""
SUB = [["a1:обычно", "usually: the chat fills up"], ["a2:он", "it gets confused and makes things up"], ["b:открываешь", "a new chat is empty: explain it all again"], ["c:поэтому", "so I set up two helpers"], ["d:первый", "the first one finishes"],
       ["e:я", "I call it, and it saves what we did,"], ["e:что2", "what we decided and where we stopped"], ["f:и", "all of it in my notes, not in the chat"], ["g:второй", "the second one continues"], ["h:в", "in a new chat I type: let's continue the project"],
       ["p1:он", "it brings up only what's needed"], ["p1:второй", "it brings up only what's needed"], ["p1:и", "and we go on from the same place"], ["p2:обоих", "both are free: guide 21 in my Telegram"], ["p2:ссылка", "the link is in my bio"], ["p3:перешли", "send it to someone who starts from zero"]]
JS = """
const S=(t,k)=>SFX.push([t,k]),en=(...a)=>a[N-1],z=x=>x-.06;
const win=(title,inner,top=210,h=930,id='w')=>`<div class="x win" id=${id} style="top:${top}px;height:${h}px"><div class=bar>${title}</div>${inner}</div>`;
const pop=(e,k,y=40)=>{e.style.opacity=cl(k*1.5);e.style.transform=`translateY(${y*(1-k)}px) scale(${.92+.08*k})`};
const at=(s,...w)=>B[s+':'+w.find(x=>(s+':'+x) in B)];
// the user's laptop: his frame + drawn screen + his hand above it
function lap(n,a,b,enter,inner,up){
 scene(a,b,enter,`<div class="vid lap"><img class=v data-n=${n} data-f=0 data-s=1 data-z=1><div class=scr>${inner}<div class=gl></div></div><img class=v data-n=${n} data-f=0 data-s=1 data-z=1 data-hand=1></div>`,(t,e,T)=>{
  const i=Math.max(0,Math.min(D.M[n].length-1,(q=>D.map?D.map[n][Math.max(0,Math.min(D.map[n].length-1,q))]:q)(Math.round(t*30))));$('.scr',e).style.transform=`matrix3d(${D.M[n][i]})`;up&&up(t,e)})}
function face(b,head,up){scene(0,b,'cut',`<div id=fz>${pic('face',0,1920,1,1)}</div><div class=top></div>${head}`,(t,e)=>up(t,e),1);scenes[scenes.length-1].subTop=1385}
const zoomAt=(e,t,q,k=.09)=>$('#fz',e).style.transform=`scale(${1+.03*cl(t/3)+(t>q?k:0)})`;
const bar=(top,w)=>`<div class=x id=mt style="left:130px;top:${top}px;width:${w}px;height:44px;border-radius:22px;background:#2A3242;overflow:hidden"><div id=mi style="height:100%;border-radius:22px;background:#FF4B3A"></div></div>`;
const NT=['оплата','логотип','защита от повторов','встреча','что решили','черновик','старые цены','где остановились','идеи'],PK=[2,4,7];
function body(E){
// 1. the chat is full
const a1=A.a1;
lap('a1',z(a1),z(A.a2),E[0],`<div class=t>старый чат</div><div class=x id=tk style="left:0;right:0;top:86px;height:470px;overflow:hidden"><div id=ti class=x style="left:0;right:0;top:0">${Array.from({length:14},(_,i)=>`<div class=${i%2?'r':'m'} style="top:${20+i*112}px">${['Добавь оплату','Готово, проверь','А если нажмут дважды?','Нужна защита от повторов','Делай','Сделал, осталась проверка'][i%6]}</div>`).join('')}</div></div><div class=x style="left:0;right:0;top:556px;height:344px;background:#1B212C"></div><div class="x u" id=mp style="left:130px;top:590px;font-size:74px">чат заполнен</div>${bar(712,900)}`,(t,e)=>{const q=at('a1','чат')-a1,k=cl((t+.2)/(q+1));$('#ti',e).style.transform=`translateY(${-1050*k}px)`;$('#mi',e).style.width=mix(55,100,k)+'%';$('#mp',e).textContent='память '+Math.round(mix(55,100,k))+'%'});
S(at('a1','заполнился')+.35,'lock');
// 2. it mixes things up
const a2=A.a2,q2=at('a2','путаться')-a2;
const W2=[['m','Мы же решили без базы?'],['r','Конечно! Подключаю базу'],['m','Нет, мы это отменили'],['r','Понял. Подключаю базу']];
if(N==1)lap('a2',z(a2),z(A.b),E[1],`<div class=t>старый чат</div>${W2.map((r,i)=>`<div class="${r[0]} an" style="top:${125+i*165}px;font-size:62px;padding:26px 38px;${i%2?'background:#FF4B3A':''}">${r[1]}</div>`).join('')}`,(t,e)=>e.querySelectorAll('.an').forEach((x,i)=>x.style.opacity=t>i*.42?1:0));
else scene(z(a2),z(A.b),E[1],pic('tired',0)+`<div class=shade></div>`+[['me','Мы же решили без базы?',en(0,'right:60px','right:60px')],['bot','Конечно! Подключаю базу','left:60px']].map((r,i)=>`<div class="${r[0]} an" style="top:${230+i*150}px;${r[2]};font-size:52px;font-weight:800;${i?'background:var(--red);color:#fff':''}">${r[1]}</div>`).join(''),(t,e)=>e.querySelectorAll('.an').forEach((x,i)=>pop(x,bk(t,.12+i*(q2-.1),.3))),1);
S(at('a2','путаться'),'pop');
// 3. a new chat is empty
const b=A.b,qb=at('b','пусто')-b,qz=at('b','заново')-b;
scene(z(b),z(A.c),E[2],`<div class="x u h1">новый чат</div>`+win('новый чат',`<div class="x u" id=em style="left:0;right:0;top:170px;text-align:center;font-size:130px;color:var(--dim)">пусто</div><div class=bot id=ask style="top:420px;font:800 62px/1.2 Manrope;right:60px;max-width:none;padding:40px">Расскажи о проекте с самого начала</div><div class=x id=ip style="left:44px;right:44px;top:695px;height:96px;border-radius:34px;border:5px solid var(--line);font:700 42px/84px Manrope;color:var(--dim);padding-left:32px"></div>`,370,820),(t,e)=>{$('#ip',e).textContent='Напиши сообщение'+(t%.6<.35?' |':'');$('#em',e).style.opacity=t>qb-.05?1:0;$('#em',e).style.transform=`scale(${1.3-.3*c(t,qb-.05,.2)})`;pop($('#ask',e),bk(t,qz-.05,.3))});
S(z(b),'whoosh');S(b+qz,'drop');
// 4. two helpers: which ones?
const d0=A.c,qd=at('c','двух','два')-d0;
lap('c',z(d0),z(A.d),E[3],[0,1].map(i=>`<div class=x style="left:${130+i*500}px;top:120px;width:470px;height:640px;border-radius:50px;border:7px dashed #46526a"></div>`).join('')+[1,2].map(i=>`<div class="x hh" style="left:${130+(i-1)*500}px;top:120px;width:470px;height:640px;border-radius:50px;background:${i>1?'#F2F5FA':'var(--hl)'};color:${i>1?'#12161e':'var(--on)'};text-align:center"><div class=u style="font-size:250px;margin-top:${window.NM?110:60}px;letter-spacing:0">${i}</div><div class=u style="font-size:${window.NM?72:150}px;margin-top:10px">${window.NM?NM[i-1]:'?'}</div></div>`).join(''),(t,e)=>e.querySelectorAll('.hh').forEach((x,i)=>{const k=bk(t,qd+i*.16,.3);x.style.opacity=cl(k*2);x.style.transform=`scale(${.6+.4*k})`}));
S(d0+qd,'pop');S(d0+qd+.16,'pop');
// 5. the first one finishes
const num=(n,t,s)=>`<div class="x u" style="left:60px;right:60px;top:215px;font-size:78px;display:flex;align-items:center;justify-content:center;gap:28px"><span style="width:120px;height:120px;border-radius:38px;background:var(--hl);color:var(--on);font-size:72px;line-height:120px;text-align:center;letter-spacing:0">${n}</span>${t}</div>`;
if(N!=2)scene(z(A.d),z(A.e),E[4],pic('close',0)+`<div class=shade></div>`+num(1,'<span style="color:#fff;text-shadow:0 5px 24px #000a">заканчивает</span>'),null,1);
else scene(z(A.d),z(A.e),E[4],num(1,'заканчивает')+win('старый чат',`<div class=me id=cm style="left:50px;right:50px;max-width:none;top:180px;font:800 84px/1.2 Unbounded;letter-spacing:-5px;padding:60px 50px">заканчиваем</div>`,400,640),(t,e)=>pop($('#cm',e),bk(t,.25,.3)));
S(z(A.d),'whoosh');
// 6. it saves three things
const R=[['что сделали','оплату и защиту от повторов','сделали'],['что решили','хранить всё в файле, без базы','решили'],['где остановились','осталась одна проверка','остановились']],e0=A.e;
if(N==2)scene(z(e0),z(A.f),E[5],win('2026-12-23.md',R.map((r,i)=>`<div class="x ln" style="left:50px;right:40px;top:${130+i*265}px"><div class=u style="font-size:52px;color:var(--hlt)"># ${r[0]}</div><div class=tx style="font:700 48px/1.3 Manrope;margin-top:20px"></div></div>`).join('')),(t,e)=>e.querySelectorAll('.ln').forEach((x,i)=>{const q=at('e',R[i][2])-e0-.12;x.style.opacity=t>q?1:.3;$('.tx',x).textContent=type(R[i][1],t,q+.08,.45)}));
else scene(z(e0),z(A.f),E[5],`<div class=vid style="height:560px">${pic('write',0,940)}</div>`+R.map((r,i)=>`<div class="x win rr" style="top:${590+i*196}px;height:178px;padding:28px 0 0 150px"><b class=x style="left:36px;top:47px;width:84px;height:84px;border-radius:26px;background:var(--hl);color:var(--on);font:900 50px/84px Manrope;text-align:center">✓</b><div style="font:800 34px/1.2 Unbounded;letter-spacing:-1px;color:var(--hlt)">${r[0]}</div><div class=vl style="font:800 46px/1.3 Manrope;margin-top:8px">${r[1]}</div></div>`).join(''),(t,e)=>e.querySelectorAll('.rr').forEach((x,i)=>{const k=c(t,at('e',R[i][2])-e0-.12,.3);x.style.opacity=.32+.68*k;$('b',x).style.opacity=k;$('.vl',x).style.opacity=k;x.style.transform=`scale(${.94+.06*bk(t,at('e',R[i][2])-e0-.12,.35)})`}));
R.forEach(r=>S(at('e',r[2])-.12,N==2?'paper':'pop'));
// 7. into my notes, not into the chat
const f0=A.f,qm=at('f','моих')-f0,qn=at('f','не')-f0;
scene(z(f0),z(A.g),E[6],`<div class="x win" id=ch style="left:60px;width:440px;top:300px;height:600px;text-align:center"><div class=bar style="padding:0">чат</div><div class="x u" id=no style="left:0;right:0;top:210px;font-size:190px;color:var(--red);letter-spacing:0">×</div></div><div class="x win" id=nt style="left:580px;width:440px;top:300px;height:600px;text-align:center"><div class=bar style="padding:0">мои заметки</div><svg class=x style="left:70px;top:200px" width=300 height=240 viewBox="0 0 24 19"><path d="M1 3a1.8 1.8 0 0 1 1.8-1.8h5.6L10.8 4h10.4A1.8 1.8 0 0 1 23 5.800V16a1.8 1.8 0 0 1-1.800 1.800H2.800A1.8 1.8 0 0 1 1 16z" fill="var(--hl)"/></svg></div><div class=x id=pg style="left:195px;top:560px;width:170px;height:210px;border-radius:18px;background:#fff;box-shadow:0 14px 40px #0006;padding:34px 24px">${[100,100,60].map(w=>`<div style="height:16px;width:${w}%;background:#bbb;border-radius:8px;margin-bottom:22px"></div>`).join('')}</div><div class="x u" style="left:60px;right:60px;top:960px;font-size:62px;text-align:center">всё лежит <span class=hl style="color:var(--hlt)">у меня</span></div>`,(t,e)=>{const k=c(t,qm-.2,.5);$('#pg',e).style.transform=`translate(${520*k}px,${-60*k-190*Math.sin(Math.PI*k)}px) rotate(${10*Math.sin(Math.PI*k)}deg) scale(${1-.35*k})`;$('#no',e).style.opacity=c(t,qn-.05,.15);$('#ch',e).style.opacity=1-.35*c(t,qn,.2);$('#nt',e).style.transform=`scale(${1+.06*Math.sin(Math.PI*c(t,qm+.25,.4))})`});
S(f0+qm-.2,'paper');S(f0+qn,'drop');
// 8. the second one continues
lap('g',z(A.g),z(A.h),E[7],`<div class=x style="left:130px;top:140px;width:960px;height:600px;border-radius:60px;background:#F2F5FA;color:#12161e"><div class=u style="font-size:270px;margin:70px 0 0 70px;letter-spacing:0">2</div><div class=u style="font-size:104px;letter-spacing:-6px;margin:20px 0 0 70px">продолжает</div><svg class=x style="right:70px;top:90px" width=250 height=250 viewBox="0 0 24 24"><rect width=24 height=24 rx=7 fill="var(--hl)"/><path d="M9 6.500l8 5.500-8 5.500z" fill="var(--on)"/></svg></div>`);
S(z(A.g),'whoosh');
// 9. the phrase, typed on his laptop
const h0=A.h,ty=at('h','продолжим')-h0-.05,tl=at('h','проектом')-at('h','продолжим')+.3;
lap('h',z(h0),z(A.p1),E[8],`<div class=t>новый чат</div><div class=x style="left:130px;top:150px;width:960px;height:560px;border-radius:50px;border:6px solid var(--hl);background:#1B212C"><div class=u id=ph style="padding:50px 54px;font-size:100px;letter-spacing:-6px;line-height:1.2"></div></div>`,(t,e)=>{$('#ph',e).textContent=type('продолжим работу над проектом',t,ty,tl)+(t%.7<.45||t<ty+tl?'|':'')});
for(let i=0;i<11;i++)S(h0+ty+i*tl/11,'key');S(A.p1-.1,'send');
// 10. only what is needed
const p0=A.p1,qp=at('p1','поднимает')-p0,qi=at('p1','и');
scene(z(p0),z(qi),E[9],`<div class="x u h1">берёт <span style="color:var(--hlt)">только нужное</span></div>`.replace('class="x u h1"','class="x u h1" style="font-size:70px"')+NT.map((n,i)=>`<div class="x win nn" style="left:${60+(i%3)*325}px;width:310px;top:${400+(i/3|0)*245}px;height:225px;border-radius:30px;font:800 38px/1.2 Manrope;display:flex;align-items:center;justify-content:center;text-align:center;padding:12px">${n}</div>`).join(''),(t,e)=>e.querySelectorAll('.nn').forEach((x,i)=>{const s=PK.indexOf(i),k=c(t,qp+(s<0?0:s*.16),.35);x.style.opacity=s<0?1-.75*k:1;x.style.transform=s<0?`scale(${1-.05*k})`:`translateY(${-22*k}px) scale(${1+.05*k})`;x.style.background=s>=0&&k>.3?'var(--hl)':'var(--card)';x.style.color=s>=0&&k>.3?'var(--on)':'var(--ink)'}));
[0,1,2].forEach(i=>S(p0+qp+i*.16,'pop'));
// 11. from the same place
const L=[['Остановились на','проверке оплаты'],['Решили','хранить всё в файле, без базы'],['Следующий шаг','два одинаковых сообщения']];
scene(z(qi),z(A.p2),E[10],win('новый чат',`<div class=me style="top:120px;font-size:40px">продолжим работу над проектом</div>${L.map((r,i)=>`<div class="row an" style="top:${265+i*150}px"><small>${r[0]}</small>${r[1]}</div>`).join('')}<div class=bot id=go style="top:745px;font:800 58px/1.2 Unbounded;background:var(--hl);color:var(--on);letter-spacing:-2px">Продолжаем?</div>`),(t,e)=>{e.querySelectorAll('.an').forEach((x,i)=>pop(x,c(t,.05+i*.15,.25)));pop($('#go',e),bk(t,at('p1','места')-qi-.1))});
S(at('p1','места')-.05,'send');
finish(E[11],E[12],en(250,985,250));
}
function promise(){
const q0=at('f4','не')-.3,q9=at('f4','где');
const file=(n,x,c1,c2)=>`<div class="x fl" style="left:${x}px;top:250px;width:480px;height:500px;border-radius:50px;background:${c1};color:${c2}"><svg class=x style="left:50px;top:50px" width=150 height=180 viewBox="0 0 20 24"><path d="M3 1h9l6 6v14a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2z" fill="none" stroke="${c2}" stroke-width="2.4" stroke-linejoin="round"/><path d="M5.500 12h8M5.500 16h8" stroke="${c2}" stroke-width="2.200" stroke-linecap="round"/></svg><div class=u style="position:absolute;left:50px;top:270px;font-size:78px;line-height:1.1;letter-spacing:-5px">${n}<br>Agent</div></div>`;
// the promise: two real files, already on the first frame
lap('k',0,q0,'cut',`<div class="x u" id=hd style="left:120px;top:70px;font-size:92px;letter-spacing:-6px">забирай обоих</div>${file('End',120,'var(--hl)','var(--on)')}${file('Continue',640,'#F2F5FA','#12161e').replace('font-size:78px','font-size:70px')}`,(t,e)=>e.querySelectorAll('.fl').forEach((x,i)=>{const p=at('f4',i?'агентов':'двух'),k=Math.sin(Math.PI*cl((t-p)/.35));x.style.transform=`translateY(${-34*k}px) scale(${1+.05*k})`}));
S(at('f4','двух'),'pop');S(at('f4','агентов'),'pop');
// context survives between the sessions
const qk=at('f4','контекст')-q0,qs=at('f4','сессиями')-q0,TH=['что сделали','что решили','где остановились'];
scene(q0,q9-.06,'up',`<div class="x u h1" style="font-size:70px">контекст <span style="color:var(--hlt)">не теряется</span></div>`+['сессия 1','сессия 2'].map((n,i)=>`<div class="x win" style="left:${60+i*490}px;width:470px;top:360px;height:760px"><div class=bar style="padding:0;text-align:center">${n}</div></div>`).join('')+TH.map((n,i)=>`<div class="x th" style="left:85px;top:${500+i*200}px;width:420px;height:165px;border-radius:34px;background:var(--hl);color:var(--on);font:800 ${i==2?40:46}px/1.15 Manrope;display:flex;align-items:center;justify-content:center;text-align:center">${n}</div>`).join(''),(t,e)=>e.querySelectorAll('.th').forEach((x,i)=>{const k=c(t,qk+i*.2,.5);x.style.transform=`translate(${490*k}px,${-90*Math.sin(Math.PI*k)}px) rotate(${6*Math.sin(Math.PI*k)}deg)`}));
S(q0,'whoosh');[0,1,2].forEach(i=>S(q0+qk+i*.2,'paper'));
// the open loop
lap('k2',q9-.06,z(A.a1),'cut',`<div class="x u" style="left:120px;top:140px;font-size:102px;letter-spacing:-7px">где забрать?</div><div class="x u" id=le style="left:120px;top:370px;width:960px;height:300px;border-radius:60px;background:var(--hl);color:var(--on);font-size:140px;line-height:290px;text-align:center;letter-spacing:-8px">в конце</div>`,(t,e)=>{const k=bk(t,at('f4','скажу')-q9,.35);$('#le',e).style.opacity=cl(k*2);$('#le',e).style.transform=`scale(${.6+.4*k})`});
S(at('f4','скажу'),'drop');
}
// The long version: everything the two agents do.
function body5(){
const a1=A.a1,W=[['Мы же решили без базы?'],['Конечно! Подключаю базу']];
lap('a1',z(a1),z(A.a2),'wipe',`<div class=t>старый чат</div><div class=x style="left:0;right:0;top:86px;height:470px;overflow:hidden"><div id=ti class=x style="left:0;right:0;top:0">${Array.from({length:14},(_,i)=>`<div class=${i%2?'r':'m'} style="top:${20+i*112}px">${['Добавь оплату','Готово, проверь','А если нажмут дважды?','Нужна защита от повторов','Делай','Сделал, осталась проверка'][i%6]}</div>`).join('')}</div></div><div class=x style="left:0;right:0;top:556px;height:344px;background:#1B212C"></div><div class="x u" id=mp style="left:130px;top:590px;font-size:74px"></div>${bar(712,900)}`,(t,e)=>{const k=cl((t+.2)/(at('a1','чат')-a1+1));$('#ti',e).style.transform=`translateY(${-1050*k}px)`;const p=Math.round(mix(55,100,k));$('#mi',e).style.width=p+'%';$('#mp',e).textContent='память '+p+'%'});
S(at('a1','заполнился')+.35,'lock');
scene(z(A.a2),z(A.b),'cut',pic('tired',0)+`<div class=shade></div><div class="me an" style="top:230px;right:60px;font-size:52px">Мы же решили без базы?</div><div class="bot an" style="top:380px;left:60px;font-size:52px;font-weight:800;background:var(--red);color:#fff">Конечно! Подключаю базу</div>`,(t,e)=>e.querySelectorAll('.an').forEach((x,i)=>pop(x,bk(t,.05+i*.4,.25))),1);S(A.a2+.4,'pop');
const b=A.b,qb=at('b','пусто')-b,qz=at('b','заново')-b;
scene(z(b),z(A.c),'up',`<div class="x u h1">новый чат</div>`+win('новый чат',`<div class="x u" id=em style="left:0;right:0;top:170px;text-align:center;font-size:130px;color:var(--dim)">пусто</div><div class=bot id=ask style="top:420px;font:800 62px/1.2 Manrope;right:60px;max-width:none;padding:40px">Расскажи о проекте с самого начала</div><div class=x style="left:44px;right:44px;top:695px;height:96px;border-radius:34px;border:5px solid var(--line);font:700 42px/84px Manrope;color:var(--dim);padding-left:32px">Напиши сообщение</div>`,370,820),(t,e)=>{$('#em',e).style.opacity=t>qb-.05?1:0;$('#em',e).style.transform=`scale(${1.3-.3*c(t,qb-.05,.2)})`;pop($('#ask',e),bk(t,qz-.05,.3))});
S(z(b),'whoosh');S(b+qz,'drop');
// agent 1
const card=(n,name,when,bg,fg)=>`<div class=x id=cd style="left:130px;top:130px;width:960px;height:620px;border-radius:60px;background:${bg};color:${fg}"><div class=u style="font-size:240px;margin:50px 0 0 60px;letter-spacing:0">${n}</div><div class=u style="font-size:${name.length>10?82:96}px;letter-spacing:-6px;margin:16px 0 0 60px;white-space:nowrap">${name}</div><div class=x style="right:60px;top:80px;border-radius:40px;background:${fg};color:${bg};font:800 64px/1 Manrope;padding:28px 40px">${when}</div></div>`;
lap('c',z(A.c),z(A.e),'cut',card(1,'End Agent','вечер','var(--hl)','var(--on)'),(t,e)=>pop($('#cd',e),bk(t,.02,.3)));S(A.c,'drop');
const R=[['что сделали','оплату и защиту от повторов','сделали'],['что решили','хранить всё в файле, без базы','решили'],['где остановились','осталась одна проверка','остановились']],e0=A.e;
scene(z(e0),z(A.r),'slide',`<div class=vid style="height:560px">${pic('write',0,940)}</div>`+R.map((r,i)=>`<div class="x win rr" style="top:${590+i*196}px;height:178px;padding:28px 0 0 150px"><b class=x style="left:36px;top:47px;width:84px;height:84px;border-radius:26px;background:var(--hl);color:var(--on);font:900 50px/84px Manrope;text-align:center">✓</b><div style="font:800 34px/1.2 Unbounded;letter-spacing:-1px;color:var(--hlt)">${r[0]}</div><div class=vl style="font:800 46px/1.3 Manrope;margin-top:8px">${r[1]}</div></div>`).join(''),(t,e)=>e.querySelectorAll('.rr').forEach((x,i)=>{const q=at('e',R[i][2])-e0-.12,k=c(t,q,.3);x.style.opacity=.32+.68*k;$('b',x).style.opacity=k;$('.vl',x).style.opacity=k;x.style.transform=`scale(${.94+.06*bk(t,q,.35)})`}));
R.forEach(r=>S(at('e',r[2])-.12,'pop'));
// one short file with the rules
const ln=(w)=>`<div style="height:22px;width:${w}%;background:var(--line);border-radius:11px;margin-bottom:24px"></div>`,ks=at('r','коротком')-A.r;
scene(z(A.r),z(A.r2),'up',`<div class="x u h1" style="font-size:74px">правила проекта</div><div class="x win" id=lg style="left:190px;width:700px;top:350px;height:790px;padding:60px">${[90,70,95,60,85,75,92,55,88,66,94,72,80,58].map(ln).join('')}</div><div class="x win" id=st style="left:120px;width:840px;top:480px;height:480px;padding:46px 54px"><div class=u style="font-size:50px;color:var(--hlt);margin-bottom:26px">1 короткий файл</div>${['работаем без базы','проверяем каждую оплату','ключи хранить отдельно'].map(x=>`<div style="font:800 48px/1.75 Manrope">• ${x}</div>`).join('')}</div>`,(t,e)=>{const k=c(t,ks-.1,.35);$('#lg',e).style.transform=`scale(${1-.25*k},${1-.75*k})`;$('#lg',e).style.opacity=1-k;pop($('#st',e),bk(t,ks,.35))});
S(A.r+ks,'paper');
// why short: it goes into every request
const r0=A.r2,qr=at('r2','читает')-r0,qd=at('r2','длинный')-r0,qm=at('r2','деньги')-r0,step=(qm-qr)/6;
scene(z(r0),z(A.k),'cut',`<div class="x u h1" id=wh style="font-size:78px;top:205px">почему короткий?</div><div class="x u" id=rq style="left:0;right:0;top:330px;text-align:center;font-size:58px;color:var(--dim)"></div>`+[['короткий','var(--hl)'],['длинный','var(--red)']].map((r,i)=>`<div class="x win" style="left:${60+i*490}px;width:470px;top:440px;height:690px;text-align:center"><div class=x style="left:110px;right:110px;bottom:110px;height:500px;border-radius:30px;background:var(--line);overflow:hidden"><div class=bb style="position:absolute;left:0;right:0;bottom:0;background:${r[1]}"></div></div><div class="x u" style="left:0;right:0;bottom:30px;font-size:44px;letter-spacing:-2px">${r[0]}</div></div>`).join('')+`<div class="x u" id=mn style="left:530px;width:510px;top:640px;background:#fff;color:#C2210F;border-radius:32px;padding:26px 0;text-align:center;font-size:46px;letter-spacing:-3px">− деньги<br>− лимиты</div>`,(t,e)=>{const n=Math.max(0,Math.min(6,Math.floor((t-qr)/step)+1)),f=Math.max(0,n-1+c((t-qr)-(n-1)*step,0,.25));$('#rq',e).textContent=n?'запрос '+n:'';e.querySelectorAll('.bb').forEach((x,i)=>x.style.height=(n?f*[3,16][i]:0)+'%');pop($('#mn',e),bk(t,qm-.05,.35))});
for(let i=0;i<6;i++)S(r0+qr+i*step,'key');S(r0+qm,'drop');
// no keys in the notes
const k0=A.k,qk=at('k','ключи')-k0;
scene(z(k0),z(A.h),'slide',`<div class="x u h1" style="font-size:78px">ключи и пароли</div>`+win('моя заметка',`<div class=row style="top:140px">Оплата готова</div><div class=row style="top:250px">Осталась одна проверка</div><div class=x id=sec style="left:36px;right:36px;top:380px;height:130px;border-radius:30px;background:var(--red);color:#fff;font:800 50px/130px Manrope;padding-left:36px">пароль: ●●●●●●●●</div><div class=x id=no style="left:36px;right:36px;top:380px;height:130px;border-radius:30px;border:6px dashed var(--hl);font:800 46px/118px Manrope;padding-left:36px;color:var(--hlt)">в запись не попал</div><svg class=x id=lk style="left:390px;top:540px" width=180 height=200 viewBox="0 0 24 26"><path d="M7 11V7.500a5 5 0 0 1 10 0V11" fill=none stroke="var(--hl)" stroke-width=2.600 /><rect x=3.500 y=11 width=17 height=13 rx=3.500 fill="var(--hl)"/><circle cx=12 cy=17.500 r=2 fill="var(--on)"/></svg>`,370,770),(t,e)=>{const k=c(t,qk+.05,.35);$('#sec',e).style.transform=`translateX(${1150*k*k}px) rotate(${8*k}deg)`;$('#no',e).style.opacity=c(t,qk+.25,.25);pop($('#lk',e),bk(t,qk+.3,.35))});
S(k0+qk+.05,'whoosh');S(k0+qk+.35,'lock');
// morning: one phrase on his laptop
const h0=A.h,ty=at('h','продолжим')-h0-.05,tl=at('h','проектом')-at('h','продолжим')+.3;
lap('h',z(h0),z(A.g),'cut',`<div class=t>новый чат · утро</div><div class=x style="left:130px;top:150px;width:960px;height:560px;border-radius:50px;border:6px solid var(--hl);background:#1B212C"><div class=u id=ph style="padding:50px 54px;font-size:100px;letter-spacing:-6px;line-height:1.2"></div></div>`,(t,e)=>{$('#ph',e).textContent=type('продолжим работу над проектом',t,ty,tl)+(t%.7<.45||t<ty+tl?'|':'')});
for(let i=0;i<11;i++)S(h0+ty+i*tl/11,'key');S(A.g-.1,'send');
lap('g',z(A.g),z(A.p),'cut',card(2,'Continue Agent','утро','#F2F5FA','#12161e'),(t,e)=>pop($('#cd',e),bk(t,at('g','второй')-A.g-.3,.3)));S(at('g','второй')-.3,'drop');
// reads the summary, not the whole project
const p0=A.p,qn=at('p','весь')-p0,qs=at('p','короткую')-p0;
scene(z(p0),z(A.q),'zoom',`<div class="x u h1" style="font-size:70px">не весь проект</div>`+Array.from({length:12},(_,i)=>`<div class="x win nn" style="left:${60+(i%4)*244}px;width:228px;top:${390+(i/4|0)*250}px;height:230px;border-radius:30px;padding:44px 34px">${[90,70,85,55].map(ln).join('')}</div>`).join('')+`<div class="x plate u" id=sm style="left:170px;right:170px;top:560px;height:400px;font-size:84px;padding-top:88px;border-radius:50px">короткая<br>сводка</div>`,(t,e)=>{const k=c(t,qn,.3);e.querySelectorAll('.nn').forEach(x=>{x.style.opacity=1-.78*k;x.style.transform=`scale(${1-.08*k})`});pop($('#sm',e),bk(t,qs-.05,.35))});
S(p0+qs-.05,'pop');
// compares it with what has really changed
const Q=[['оплата готова','есть','✓'],['защита от повторов','есть','✓'],['текст на кнопке','изменился','!']],q0=A.q;
scene(z(q0),z(A.n)-.12,'cut',`<div class="x u h1" style="font-size:74px">сверяет с делом</div><div class=x style="left:96px;top:345px;font:800 40px/1.2 Manrope;color:var(--dim)">в сводке</div><div class=x style="right:96px;top:345px;font:800 40px/1.2 Manrope;color:var(--dim)">в проекте</div>`+Q.map((r,i)=>`<div class="x win qq" style="top:${415+i*240}px;height:215px"><div class=x style="left:44px;top:46px;width:440px;font:800 50px/1.2 Manrope">${r[0]}</div><div class=x style="right:180px;top:78px;font:800 44px/1.3 Manrope;color:var(--dim)">${r[1]}</div><b class=x style="right:44px;top:58px;width:100px;height:100px;border-radius:32px;background:${i==2?'var(--red)':'var(--hl)'};color:${i==2?'#fff':'var(--on)'};font:900 62px/100px Manrope;text-align:center">${r[2]}</b></div>`).join(''),(t,e)=>e.querySelectorAll('.qq').forEach((x,i)=>{const q=[.35,.65,at('q','изменилось')-q0-.05][i];x.style.opacity=.4+.6*c(t,q-.1,.2);const k=bk(t,q,.3);$('b',x).style.transform=`scale(${k})`;$('b',x).style.opacity=cl(k*2)}));
S(q0+.35,'pop');S(q0+.65,'pop');S(at('q','изменилось'),'drop');
const nn=z(A.n)-.12;
scene(nn,z(A.w),'up',win('новый чат',`<div class=me style="top:130px;font-size:40px">продолжим работу над проектом</div><div class=x id=ns style="left:36px;right:36px;top:290px;border-radius:44px;background:var(--hl);color:var(--on);padding:50px 46px"><div style="font:800 44px/1.2 Manrope;opacity:.75">Следующий шаг</div><div class=u style="font-size:66px;margin-top:22px;letter-spacing:-4px">проверить новый текст на кнопке</div></div><div class=bot id=go style="top:735px;font:800 52px/1.2 Unbounded;letter-spacing:-2px">Начинаю?</div>`),(t,e)=>{pop($('#ns',e),bk(t,at('n','следующий')-nn-.1,.35));pop($('#go',e),bk(t,at('n','шаг')-nn+.1,.3))});
S(at('n','следующий')-.1,'send');
scene(z(A.w),z(A.p2),'cut',pic('work',0)+`<div class=shade></div><div class="x u h1" style="color:#fff;font-size:100px;text-shadow:0 5px 26px #000b">1 фраза<br><span style="color:var(--hp)" id=bz>без пересказа</span></div>`.replace('font-size:100px','font-size:92px'),(t,e)=>pop($('#bz',e),bk(t,at('w','без')-A.w-.05,.3)),1);
S(A.w,'whoosh');
finish('slide','up',985);
}
function finish(E11,E12,ctaTop){
// 12. the last answer: how to get both. The real guide.
const o=A.p2,qg=at('p2','гайд','гайдом')-o,qb2=at('p2','бесплатно','агентов'),ql=at('p2','ссылка')-o;
scene(z(o),z(A.p3),E11,`<div class="x u h1" id=fr style="font-size:72px;top:205px">${window.END||'оба помощника<br><span style="color:var(--hlt)">бесплатно</span>'}</div>${[4,3,1].map(i=>`<img class="x gp" src="g${i}.jpg" style="left:305px;top:425px;width:470px;border-radius:22px;box-shadow:0 24px 60px #0007">`).join('')}<div class="x plate u" id=gd style="left:250px;right:250px;top:830px;font-size:74px;padding:26px 10px;${en("","background:#fff;color:#1C0F0A","")}">гайд №21</div><div class="x win" id=pr style="top:985px;height:180px"><div class=x style="left:36px;top:28px;width:124px;height:124px;border-radius:50%;background:var(--ink);color:var(--bg);font:800 48px/124px Unbounded;text-align:center">ID</div><div class=x style="left:190px;top:36px;font:700 36px/1.2 Manrope;color:var(--dim)">ссылка в шапке профиля</div><div class=x style="left:190px;top:86px;font:800 52px/1.2 Manrope;color:var(--hlt)">t.me/islamdevai</div></div>`,(t,e)=>{pop($('#fr',e),bk(t,.05,.3));e.querySelectorAll('.gp').forEach((x,i)=>{const k=bk(t,qb2-o+.05*i,.45),r=[13,-12,0][i];x.style.opacity=cl(k*2);x.style.transform=`translate(${[190,-190,0][i]*k}px,${140*(1-k)}px) rotate(${r*k}deg)`});pop($('#gd',e),bk(t,qg-.05,.35),60);pop($('#pr',e),c(t,ql-.1,.3),120)});
S(qb2,'paper');S(o+qg-.05,'drop');S(o+ql-.05,'send');
// 13. send it
scene(z(A.p3),D.total,E12,pic('share',0)+'<div class=shade></div>'+`<div class="x plate u" id=cta style="top:${ctaTop}px;font-size:60px">перешли тому,<br>кто начинает с нуля</div>`,(t,e)=>pop($('#cta',e),bk(t,.12)),1);
}
"""
V = {
 "1": dict(name="svoi-kadry-1-opyat-s-nulya", en=[["f1:опять", "explaining your project to AI from zero again?"]],
   col=dict(bg="#E7ECFF", ink="#0E1533", card="#FFFFFF", soft="#E7ECFF", hl="#2F4BFF", hlt="#2F4BFF", hp="#AFC0FF", on="#FFFFFF", dim="#6B7499", line="#DBE2FB", shd="#1a2a7030", st="#0E1533", sh="#2F4BFF", red="#F0412E"),
   clips={"close": ("10224110@1.3", ""), "write": ("34993447@5", ",crop=1080:940:0:620"), "share": ("7149284@1", "")},
   js="""
face(z(A.a1),`<div class="x u h1" id=hd style="color:#fff;font-size:92px;letter-spacing:-5px;text-shadow:0 5px 26px #000b">нейросеть<br>всё забыла?</div><div class=bot id=bb style="top:450px;left:130px;right:130px;max-width:none;text-align:center;font:800 50px/1.2 Manrope;background:#fff">Расскажи о проекте</div>`,(t,e)=>{zoomAt(e,t,at('f1','свой')-.03);pop($('#bb',e),bk(t+.2,0,.3))});
S(at('f1','свой')-.05,'pop');
body(['up','cut','slide','cut','wipe','up','slide','cut','cut','zoom','cut','up','fade']);"""),
 "2": dict(name="svoi-kadry-2-odna-fraza", en=[["f2:новый", "a new chat. one phrase"], ["f2:и", "and AI already knows where we stopped"]],
   col=dict(bg="#121212", ink="#FFF7F0", card="#1F1D1B", soft="#2C2926", hl="#FF6A3D", hlt="#FF8A63", hp="#FF9A70", on="#1C0F0A", dim="#A3978E", line="#36312D", shd="#000a", st="#FFF7F0", sh="#FF7A4F", red="#FF3B30"),
   clips={"tired": ("4115297@0.5", ""), "share": ("7362704@1", "")},
   js="""
face(z(A.a1),`<div class="x u h1" id=hd style="color:#fff;font-size:88px;letter-spacing:-5px;text-shadow:0 5px 26px #000b">1 фраза<br>вместо объяснений</div><div class=me id=bb style="top:450px;left:60px;right:60px;max-width:none;font:800 50px/1.2 Manrope;text-align:center"></div>`.replace('font-size:88px','font-size:74px'),(t,e)=>{zoomAt(e,t,at('f2','и')-.03);$('#bb',e).textContent=type('продолжим работу над проектом',t+.5,0,at('f2','и')+.2)});
S(at('f2','и')-.03,'send');
body(['wipe','cut','up','cut','slide','up','zoom','cut','cut','slide','cut','wipe','up']);"""),
 "3": dict(name="svoi-kadry-3-dlinnyj-chat", en=[["f3:перестань", "stop working with AI in one long chat"], ["f3:ты", "you're the one holding it back"]],
   col=dict(bg="#FFE9C7", ink="#2A0D12", card="#FFFBF3", soft="#FFE9C7", hl="#B3122B", hlt="#B3122B", hp="#FFC46B", on="#FFF3DC", dim="#8D6B5C", line="#F3DDBB", shd="#5a1c0535", st="#2A0D12", sh="#B3122B", red="#E0301E"),
   clips={"tired": ("8136212@3", ""), "close": ("10224110@1.3", ""), "write": ("7872723@3", ",crop=1080:940:0:980"), "share": ("13855966@0.3", "")},
   js="""
face(z(A.a1),`<div class="x u h1" id=hd style="color:#fff;font-size:92px;letter-spacing:-5px;text-shadow:0 5px 26px #000b">один чат<br>на всё?</div><div class=x style="left:120px;right:120px;top:455px;background:#fff;border-radius:34px;padding:22px 34px 28px;color:#2A0D12"><div id=mm style="font:800 42px/1.2 Manrope;display:flex;justify-content:space-between"></div><div style="height:26px;border-radius:13px;background:#eee;margin-top:14px;overflow:hidden"><div id=mf style="height:100%;border-radius:13px;background:#E0301E"></div></div></div>`,(t,e)=>{zoomAt(e,t,at('f3','ты')-.04,.11);const k=cl((t+.2)/(at('f3','чате')+.3)),p=Math.round(mix(62,100,k));$('#mm',e).innerHTML='<span>память чата</span><span>'+p+'%</span>';$('#mf',e).style.width=p+'%'});
S(at('f3','чате')+.1,'lock');
body(['slide','cut','wipe','cut','up','slide','up','cut','cut','cut','zoom','slide','cut']);"""),
 "4": dict(name="dva-agenta-dayu-srazu", n=2, skip=("p2:обоих", "c:поэтому"), en=[["f4:даю", "I'm giving you two AI agents"], ["f4:работать", "for working on big projects"], ["f4:не", "without losing context between sessions"], ["f4:где", "where to get them: at the end"], ["c:поэтому", "so I have two agents"], ["p2:файлы", "both agents' files are in my Telegram"], ["p2:под", "under guide number 21"]],
   col=dict(bg="#0F1B17", ink="#F0F7F2", card="#182721", soft="#22352D", hl="#FFD23F", hlt="#FFD23F", hp="#FFD23F", on="#17140A", dim="#8FA79B", line="#2A4036", shd="#000a", st="#F0F7F2", sh="#FFD23F", red="#FF4B3A"),
   clips={"tired": ("4115297@0.5", ""), "share": ("7362704@1", "")},
   js="""
window.NM=['End','Continue'];window.END='файлы агентов<br><span style="color:var(--hlt)">в телеграме</span>';
promise();
body(['wipe','cut','up','cut','slide','up','zoom','cut','cut','slide','cut','wipe','up']);"""),
 "5": dict(name="dva-agenta-vsya-polza", n=2, own=True, en=[["f4:даю", "I'm giving you two AI agents"], ["f4:работать", "for working on big projects"], ["f4:не", "without losing context between sessions"], ["f4:где", "where to get them: at the end"], ["a1:обычно", "usually: the chat fills up"], ["a2:он", "and it starts to get confused"], ["b:открываешь", "a new one is empty: explain it all again"],
    ["c:первый", "the first one, End Agent, at the end of the day"], ["e:записывает", "writes to my notes what we did,"], ["e:что2", "what we decided and where we stopped"], ["r:а", "it keeps project rules in one short file"], ["r2:почему", "why short?"], ["r2:нейросеть", "AI reads it with every request"], ["r2:и", "a long one would cost you money and limits"], ["k:ещё", "it also keeps keys and passwords out"],
    ["h:утром", "in the morning I open a new chat and type"], ["h:продолжим", "let's continue the project"], ["g:включается", "now the second one: Continue Agent"], ["p:он", "it reads a short summary, not the project"], ["q:сверяет", "checks it against what really changed"], ["n:сам", "and names the next step itself"], ["w:одна", "one phrase, and the work goes on"], ["p2:файлы", "both agents' files are in my Telegram"], ["p2:под", "under guide number 21"], ["p2:ссылка", "the link is in my bio"], ["p3:перешли", "send it to someone who starts from zero"]],
   clips={"tired": ("4115297@0.5", ""), "write": ("34993447@5", ",crop=1080:940:0:620"), "work": ("7652163@1", ""), "share": ("7362704@1", "")}, js="""
window.END='файлы агентов<br><span style="color:var(--hlt)">в телеграме</span>';
promise();body5();"""),
}
V["5"]["col"] = V["4"]["col"]
