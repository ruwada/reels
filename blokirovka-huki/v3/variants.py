HAND = "crop=1080:900:0:320,eq=saturation=0.82:gamma=0.90,colorbalance=rm=-0.03:bm=0.06:bh=0.02"
LOW = HAND.replace("0:320", "0:415")  # below the browser bar
FULL = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"


# 1. «Опять с нуля?»
def b1(at, g, total):
    n, e = g["new_a"], g["ctx"]
    T = dict(q1=2.9, a=n, typ=at("1112", 91.91), ans=g["new_c"] - .1, ctx=e, tok=g["tok_a"], cta=g["tok_a"] + 2.05)
    keys = [(x, "key") for r in ((.12, .95), (1.2, 1.75), (2.0, 2.5)) for x in _r(*r, .085)]
    en = [[n, T["ans"], "open any new chat and just say: continue"], [T["ans"], e, "it picks up the context at minimal cost"], [e, T["tok"], "the context of a big project stays saved"], [T["tok"], T["cta"], "so you don't burn your limit"]]
    return dict(T=T, en=en, sfx=keys + [(1.1, "send"), (1.9, "send"), (2.62, "drop"), (n - .1, "whoosh"), (T["typ"] + .5, "send"), (e - .05, "paper"), (T["cta"], "pop")])


def _r(a, b, s):
    o = []
    while a < b: o.append(round(a, 3)); a += s * (1 + .5 * ((len(o) * 7) % 5 - 2) / 4)
    return o


J1 = """
const P='Смотри, у меня бот. Он собирает заявки из Telegram…',days=['понедельник','вторник','среда'],tb=[[.12,.95],[1.2,.55],[2.0,.5]];
scene(0,T.q1,'cut',`<div class="x u" style="left:60px;top:230px;font-size:132px;letter-spacing:-7px">опять<br>с нуля?</div>`+days.map((d,i)=>`<div class="x win w" style="top:${590+i*70}px;height:560px"><div class=bar>новый чат, ${d}</div><div class=me style="top:140px"></div></div>`).join('')+`<div class="x" id=cnt style="left:60px;right:60px;top:1420px;font:800 54px Manrope;text-align:center"></div>`,
(t,e)=>{e.querySelectorAll('.w').forEach((w,i)=>{const a=[-1,1.1,1.9][i],k=i?c(t,a,.28):1,over=[1.1,1.9,9][i];w.style.opacity=k>0?1:0;w.style.transform=`translateY(${900*(1-k)}px) scale(${1-.05*c(t,over,.3)}) rotate(${[-1.2,1,-.4][i]*k}deg)`;$('.me',w).textContent=type(P,t,...tb[i])+(t>tb[i][0]&&t<tb[i][0]+tb[i][1]?'|':'')||'|'});
 const n=t<1.1?1:t<1.9?2:3;$('#cnt',e).innerHTML=`объяснил проект: <span class=u style="color:var(--hl);font-size:76px">${n} ${n==1?'раз':'раза'}</span>`});
scene(T.q1,T.a,'zoom',pic('man',0)+`<div class=shade></div><div class="x u q" style="top:220px">почему новый чат<br><i>не помнит</i><br>вчерашнее?</div><div class="x u" id=why style="left:60px;right:60px;top:1290px;font-size:54px;text-align:center;color:#fff;text-shadow:0 4px 20px #000">всё осталось<br>в старом чате</div>`,(t,e)=>{const k=c(t,.95,.3);$('#why',e).style.opacity=k;$('#why',e).style.transform=`translateY(${40*(1-k)}px)`},1);
scene(T.a,T.typ-.25,'wipe',`<div class=vid>${pic('hand',0,940)}</div><div class="x u" style="left:60px;right:60px;top:990px;font-size:62px;text-align:center">а можно не объяснять?</div>`);
scene(T.typ-.25,T.ctx,'up',`<div class="x win" style="top:210px;height:940px"><div class=bar>новый чат, четверг</div><div class=me style="top:130px;font:800 62px/1.1 Unbounded;letter-spacing:-3px"></div>${WAIT}${ansHTML(290,124)}</div>`,(t,e)=>{const o=.25;$('.me',e).textContent=type('продолжим',t,o-.05,.45)+(t<o+.4?'|':'');ansUp(e,t,T.ans-T.typ+.25,.34)});
const F=[['Цель','заявки из Telegram'],['Сделали','повтор не создаёт новую заявку'],['Решили','хранить в файле, без базы'],['Не проверено','одно сообщение дважды'],['Дальше','отправить его два раза']];
scene(T.ctx,T.tok,'slide',`<div class="x u" style="left:60px;right:60px;top:210px;font-size:64px;text-align:center">откуда он знает?</div><div class="x me" style="right:60px;top:330px;max-width:880px">Запиши в файл, что сделали, что решили и что дальше</div><div class="x win" id=fl style="top:530px;height:640px;background:#fff;border-radius:18px"><div class=bar style="height:78px;line-height:78px">сейчас.md</div>${F.map((r,i)=>`<div class="li f" style="top:${96+i*106}px;font-size:41px"><small>${r[0]}</small><span></span></div>`).join('')}</div>`,(t,e)=>{e.querySelectorAll('.f').forEach((x,i)=>{const a=.45+i*.42;x.style.opacity=c(t,a,.15);$('span',x).textContent=type(F[i][1],t,a,.35)});const k=c(t,.15,.35);$('#fl',e).style.transform=`translateY(${900*(1-k)}px) rotate(${3*(1-k)}deg)`});
scene(T.tok,T.cta,'iris',pic('smile',0)+'<div class=shade></div>',null,1);
scene(T.cta,T.total,'up',`<div class="x u" style="left:60px;right:60px;top:220px;font-size:70px;text-align:center">две фразы,<br>и объяснять не надо</div>${[['вечером','«Запиши в файл, что сделали, что решили и что дальше»'],['утром','«Прочитай файл, продолжим»']].map((r,i)=>`<div class="x win s2" style="top:${440+i*330}px;height:300px"><div class=bar style="color:var(--hl)">${r[0]}</div><div class=li style="top:112px;font-size:50px">${r[1]}</div></div>`).join('')}<div class="x u cta" style="top:1130px;font-size:48px">перешли тому, кто каждое<br>утро объясняет всё заново</div>`,(t,e)=>{e.querySelectorAll('.s2').forEach((x,i)=>{const k=bk(t,.1+i*.3);x.style.transform=`scale(${.8+.2*k})`;x.style.opacity=cl(k*2)});const k=c(t,.75,.3);$('.cta',e).style.opacity=k;$('.cta',e).style.transform=`translateY(${70*(1-k)}px)`});
"""


# 2. «Аккаунт закрыли. А проекты?»
def b2(at, g, total):
    L = lambda w: at("1111", w)
    T = dict(pr=g["hook2b"], items=[L(3.78), L(4.14), L(4.74), L(5.26), L(6.42), L(7.50)], loss=g["loss_b"] - .05, keep=g["keep"], ra=g["rem_a"], ra2=L(39.59) - .1, rb=g["rem_b"], na=g["new_a"], typ=at("1112", 91.91), ans=g["new_c"] - .1, cta=g["new_e"])
    en = [[0, T["pr"], "everyone complains about banned accounts"], [T["pr"], T["loss"], "and lost projects"], [T["loss"], T["keep"], "data, projects, skills, tools, agents, settings"], [T["keep"], T["ra"], "keep everything on your own computer"],
          [T["ra"], T["rb"], "and not only there: save one more copy"], [T["rb"], T["na"], "in a private online repository"], [T["na"], T["ans"], "then open any new chat and say: continue"], [T["ans"], T["cta"], "it picks up the context at minimal cost"]]
    return dict(T=T, en=en, sfx=[(.5, "lock"), (T["pr"], "whoosh")] + [(x, "drop") for x in T["items"]] + [(T["keep"], "paper"), (T["rb"] + .5, "send"), (T["typ"] + .5, "send"), (T["cta"] + .1, "pop")])


J2 = """
const lock=`<svg viewBox="0 0 24 24" width=190 height=190 fill=none stroke="var(--red)" stroke-width=2 stroke-linecap=round><rect x=4.5 y=10.5 width=15 height=10 rx=2.4 /><path id=sh d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/></svg>`;
scene(0,T.pr,'cut',`<div class="x u" style="left:60px;right:60px;top:220px;font-size:104px;letter-spacing:-6px;text-align:center">аккаунт<br><span style="color:var(--red)">закрыли</span></div><div class="x win" id=k style="top:520px;height:640px;text-align:center;padding-top:70px">${lock}<div class=u style="font-size:62px;margin-top:26px">доступа нет</div><div style="font:700 42px/1.35 Manrope;color:var(--dim);margin-top:22px">чаты, проекты и настройки<br>больше не открываются</div></div>`,(t,e)=>{const s=t>.5&&t<.95?Math.sin((t-.5)*70)*16*(1-(t-.5)/.45):0;$('#k',e).style.transform=`translateX(${s}px) scale(${1+.03*c(t,.5,2.4)})`;$('#sh',e).setAttribute('transform',`translate(0 ${-2.4*(1-c(t,.35,.16))})`)});
scene(T.pr,T.loss,'zoom',pic('close',0)+`<div class=shade></div><div class="x u q" style="font-size:112px">а <i>проекты</i>?</div>`,null,1);
const N=['данные','проекты','навыки','инструменты','агенты','настройки'];
scene(T.loss,T.keep,'cut',`<div class="x u" style="left:60px;right:60px;top:215px;font-size:72px;text-align:center">пропадёт всё, что<br><span style="color:var(--red)">лежало только там</span></div>${N.map((n,i)=>`<div class="x it" style="left:${i%2?555:60}px;top:${430+(i>>1)*235}px;width:465px;height:205px;border-radius:36px;background:var(--card);border:4px solid var(--line);font:800 52px/197px Manrope;text-align:center">${n}</div>`).join('')}`,(t,e)=>e.querySelectorAll('.it').forEach((x,i)=>{const a=T.items[i]-T.loss,k=c(t,a,.45);x.style.transform=`translateY(${26*k}px) rotate(${[-6,5,-4,7,-5,4][i]*k}deg)`;x.style.background=k>.02?'#3A1414':'var(--card)';x.style.borderColor=k>.02?'var(--red)':'var(--line)';x.style.color=k>.02?'#FF9C92':'var(--ink)';x.style.textDecoration=k>.5?'line-through':'none'}));
scene(T.keep,T.ra,'wipe',`<div class=vid>${pic('hand1',0,940)}</div><div class="x u" style="left:60px;right:60px;top:985px;font-size:64px;text-align:center">копия 1: <span style="color:var(--hl)">твой компьютер</span></div>`,null);
scene(T.ra,T.ra2,'slide',pic('tired',0)+`<div class=shade></div><div class="x u q">а если сломается<br><i>ноутбук?</i></div>`,null,1);
scene(T.ra2,T.rb,'cut',`<div class=vid>${pic('hand2',0,940)}</div><div class="x u" style="left:60px;right:60px;top:985px;font-size:64px;text-align:center">нужна <span style="color:var(--hl)">копия 2</span></div>`);
const box=(x,t,s)=>`<div class="x win" style="left:${x}px;width:465px;top:470px;height:560px;text-align:center;padding-top:300px;border:4px solid var(--line)"><div class=u style="font-size:44px">${t}</div><div style="font:700 36px/1.3 Manrope;color:var(--dim);margin-top:14px">${s}</div></div>`,fo=(x,id)=>`<svg class=x id=${id} style="left:${x}px;top:520px" width=230 height=230 viewBox="0 0 24 24"><path d="M2.5 6a1.6 1.6 0 0 1 1.6-1.6h5l2 2.3h8.8A1.6 1.6 0 0 1 21.500 8.300v9.700a1.6 1.6 0 0 1-1.600 1.600H4.100A1.6 1.6 0 0 1 2.500 18z" fill="var(--hl)"/><path d="M8.500 13l2.600 2.600 4.700-5" fill=none stroke="var(--on)" stroke-width=2 /></svg>`;
scene(T.rb,T.na,'fade',`<div class="x u" style="left:60px;right:60px;top:225px;font-size:78px;text-align:center">две копии,<br><span style="color:var(--hl)">и проект твой</span></div>${box(60,'копия 1','твой<br>компьютер')}${box(555,'копия 2','закрытая папка<br>на GitHub, GitLab')}${fo(177,'f1')}${fo(177,'f2')}`,(t,e)=>{const k=c(t,.35,.6);$('#f2',e).style.transform=`translate(${495*k}px,${-170*Math.sin(Math.PI*k)}px) rotate(${14*Math.sin(Math.PI*k)}deg)`});
scene(T.na,T.typ-.25,'wipe',`<div class=vid>${pic('hand3',0,940)}</div><div class="x u" style="left:60px;right:60px;top:985px;font-size:56px;text-align:center">а новый чат <span style="color:var(--hl)">поймёт?</span></div>`);
scene(T.typ-.25,T.cta,'up',`<div class="x win" style="top:210px;height:950px"><div class=bar>новый чат</div><div class=me style="top:130px;font:800 62px/1.1 Unbounded;letter-spacing:-3px"></div>${WAIT}${ansHTML(290,126)}</div>`,(t,e)=>{$('.me',e).textContent=type('продолжим',t,.2,.45)+(t<.65?'|':'');ansUp(e,t,T.ans-T.typ+.25,.34)});
scene(T.cta,T.total,'iris',`<div class="x u" style="left:60px;right:60px;top:220px;font-size:78px;text-align:center">сделай<br><span style="color:var(--hl)">сегодня</span></div>${['папка проекта у тебя','закрытая копия в интернете','файл «где остановились»'].map((r,i)=>`<div class="x win s2" style="top:${450+i*205}px;height:175px;font:800 52px/175px Manrope;padding-left:150px"><b class=x style="left:40px;top:48px;width:78px;height:78px;border-radius:24px;background:var(--hl);color:var(--on);font:900 46px/78px Manrope;text-align:center">${i+1}</b>${r}</div>`).join('')}<div class="x u cta" style="top:1110px;font-size:50px">перешли тому, кто ведёт<br>проекты в claude</div>`,(t,e)=>{e.querySelectorAll('.s2').forEach((x,i)=>{const k=c(t,.08+i*.2,.3);x.style.opacity=k;x.style.transform=`translateX(${-160*(1-k)}px)`});const k=c(t,.8,.3);$('.cta',e).style.opacity=k});
"""


# 3. Three steps, the list under the picture fills up
def b3(at, g, total):
    T = dict(b=g["hook1c"], s1=g["loc"], s1on=at("1111", 18.38), s2=g["rem_a"], s2b=at("1111", 39.59) - .1, s2c=g["rem_b"], s2on=g["rem_b"] + 1.0, s3=g["new_a"], typ=at("1112", 91.91), ans=g["new_c"] - .1, tok=g["tok_a"], cta=total - 2.3)
    en = [[0, T["b"], "everyone complains that Claude blocks them"], [T["b"], T["s1"], "here is what you can do"], [T["s1"], T["s2"], "first: keep everything on your computer"], [T["s2"], T["s2c"], "and not only there: save it once more"],
          [T["s2c"], T["s3"], "in a private online repository"], [T["s3"], T["ans"], "open any new chat and say: continue"], [T["ans"], T["tok"], "it picks up the context at minimal cost"], [T["tok"], T["cta"], "so you don't burn your limit"]]
    return dict(T=T, en=en, sfx=[(T["b"], "whoosh"), (T["s1on"], "pop"), (T["s2b"], "paper"), (T["s2on"], "pop"), (T["typ"] + .5, "send"), (T["ans"] + .3, "pop"), (T["cta"], "whoosh")])


J3 = """
const V=(n)=>`<div class=vid>${pic(n,0,940)}<div style="position:absolute;inset:0;background:linear-gradient(#0006,#0000 40%)"></div></div>`,H=(s)=>`<div class="x u" style="left:50px;right:50px;top:215px;font-size:74px;text-align:center;color:#fff;text-shadow:0 4px 26px #000c">${s}</div>`;
scene(0,T.b,'cut',V('hand1')+`<div class="x u" id=h style="left:60px;right:60px;top:560px;font-size:78px;text-align:center;background:var(--hl);color:var(--on);border-radius:36px;padding:34px 10px">что останется,<br>если закроют?</div>`);
scene(T.b,T.s1,'zoom',V('night')+H('как не потерять<br>проекты?'));
scene(T.s1,T.s2,'slide',V('hand2'));
scene(T.s2,T.s2b,'fade',V('hand3')+H('а если сломается<br>ноутбук?'));
scene(T.s2b,T.s2c,'wipe',V('roof'));
scene(T.s2c,T.s3,'cut',V('hand4'));
scene(T.s3,T.typ-.2,'iris',V('open')+H('а новый чат?'));
scene(T.typ-.2,T.tok,'up',`<div class=vid style="background:#E9EDFF;color:#101430"><div class=me style="top:205px;font:800 62px/1.1 Unbounded;letter-spacing:-3px;background:#2B4BFF;color:#fff"></div>${WAIT.replace('300','355')}${ansHTML(345,113)}</div>`,(t,e)=>{$('.me',e).textContent=type('продолжим',t,.15,.45)+(t<.6?'|':'');ansUp(e,t,T.ans-T.typ+.2,.32)});
scene(T.tok,T.cta,'zoom',V('calm'));
scene(T.cta,T.total,'fade',`<div class="x u" style="left:60px;right:60px;top:230px;font-size:76px;text-align:center">что записать<br>в этот файл</div>${['цель проекта','что уже сделали','что не проверили','что решили и почему','с чего начать завтра'].map((r,i)=>`<div class="x" style="left:60px;right:60px;top:${440+i*100}px;font:800 52px/92px Manrope;border-bottom:3px solid var(--line);padding-left:20px"><span style="color:var(--hl);margin-right:26px">${i+1}</span>${r}</div>`).join('')}<div class="x u cta" style="top:985px;font-size:50px;padding:30px 20px">сохрани<br>и проверь сегодня</div>`);
const ST=[['держи всё у себя',T.s1on,T.s1],['закрытая копия в интернете',T.s2on,T.s2],['файл «где остановились»',T.ans+.3,T.s3]];
const L=document.createElement('div');L.innerHTML=ST.map((r,i)=>`<div class="x st" style="left:60px;right:60px;top:${1288+i*113}px;height:102px;border-radius:30px;background:var(--card);font:800 46px/102px Manrope;padding-left:128px"><b class=x style="left:20px;top:18px;width:70px;height:70px;border-radius:22px;font:900 40px/70px Manrope;text-align:center"></b><span></span></div>`).join('');document.body.append(L);
const sk=seek;seek=async t=>{await sk(t);L.querySelectorAll('.st').forEach((e,i)=>{const [s,on,a]=ST[i],k=c(t,on,.3),b=$('b',e);$('span',e).textContent=k>0?s:'? ? ?';b.textContent=k>0?'✓':i+1;b.style.background=k>0?'var(--hl)':'var(--line)';b.style.color=k>0?'var(--on)':'var(--ink)';b.style.transform=`scale(${1+.35*Math.sin(Math.PI*k)})`;e.style.opacity=k>0?1:(t>=a?1:.6);e.style.outline=t>=a&&k<1?'4px solid var(--hl)':'none'})};
"""

V = {
    "1": dict(name="prodolzhim-1-opyat-s-nulya", cut=[4.75, "new_a", "new_b", "new_c", "new_d", "ctx", "ctx2", 1.0, "tok_a", "tok_b", 3.0], build=b1, js=J1, subTop=1215,
              col=dict(bg="#F4EFE4", ink="#17181C", card="#FFFFFF", hl="#E8481F", hp="#FFA366", on="#FFFFFF", dim="#8A8373", line="#ECE5D6", shd="#5a452030", st="#17181C", sh="#E8481F", red="#D93A2B"),
              clips={"man": ("8134383@4", FULL), "hand": ("rem_b", HAND), "smile": ("7597572@37.3", FULL)}),
    "2": dict(name="prodolzhim-2-akkaunt-zakryli-v2", cut=["hook2a", "hook2b", "loss_b", "keep", "rem_a", "rem_b", "new_a", "new_b", "new_c", "new_d", "new_e", 1.9], build=b2, js=J2, subTop=1215,
              col=dict(bg="#101114", ink="#F5F3EC", card="#1D1F24", hl="#FFD21F", hp="#FFD21F", on="#15150F", dim="#A3A196", line="#34373E", shd="#0008", st="#F5F3EC", sh="#FFD21F", red="#FF5546"),
              clips={"close": ("10224111@8", FULL), "tired": ("6913257@9.3", FULL), "hand1": ("keep", HAND), "hand2": ("local_a@1.9", HAND), "hand3": ("rem_b@0.4", HAND)}),
    "3": dict(name="prodolzhim-3-tri-shaga-v2", cut=["hook1a", "hook1c", "tips", "loc", "rem_a", "rem_b", "new_a", "new_b", "new_c", "new_d", "tok_a", "tok_b", 2.3], build=b3, js=J3, subTop=962,
              col=dict(bg="#1B2FD6", ink="#FFFFFF", card="#3247EE", hl="#FFFFFF", hp="#C9F7FF", on="#1B2FD6", dim="#5C6596", line="#5468FF", shd="#0004", st="#FFFFFF", sh="#C9F7FF", red="#FF5546"),
              clips={"hand1": ("hook2a@1.0", LOW), "night": ("6614775@2", FULL + ",crop=1080:940:0:560"), "hand2": ("local_a", HAND), "hand3": ("hook2b", LOW), "roof": ("7986490@2", FULL + ",crop=1080:940:0:420"), "hand4": ("rem_b", HAND),
                     "open": ("7236875@1.5", FULL + ",crop=1080:940:0:250"), "calm": ("6324533@4.5", FULL + ",crop=1080:940:0:200")}),
}
