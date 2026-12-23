#!/usr/bin/env python3
"""Version 2: one idea per reel, 18-25 s; one card above the hands that keeps changing from frame 0, no stock clips.
    python3 v2.py a|b|v SRC_DIR OUT_DIR    # then tools/render.py OUT_DIR/v2-<x>/edit.json"""
import json, os, subprocess, sys
from playwright.sync_api import sync_playwright
from build import assemble

PH = 1130  # panel height; the screen behind it stays hidden, the hands and the keyboard are seen below
TIP = ["rem_a", "rem_b"]
CUT = {"a": ["hook2a", "hook2b", "loss_b", "keep", *TIP, "rem_d", "rem_e"],
       "b": ["keep", *TIP, "loss_c", "loss_b", "rem_d", "rem_e"],
       "v": ["new_a", "new_b", "mine", "l2", "l3", "l4", "l5", "bud", "tok_a", "tok_b", "new_c", "new_d", "new_e"]}
HL = {"a": "#C6F432", "b": "#8FD3FF", "v": "#3DE0C0"}
BASE = """*{margin:0;box-sizing:border-box}html,body{width:1080px;height:%dpx;overflow:hidden}body{font-family:Manrope;position:relative}
.x{position:absolute}.u{font-family:Unbounded;font-weight:800;letter-spacing:-2px}
.cta{position:absolute;left:50px;right:50px;border-radius:30px;text-align:center;font:800 46px/1.2 Unbounded;letter-spacing:-2px;padding:30px 20px}""" % PH
JS = """const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const c=(t,a,d)=>{const x=Math.min(1,Math.max(0,(t-a)/d));return 1-Math.pow(1-x,3)};
const back=(t,a,d)=>{const x=Math.min(1,Math.max(0,(t-a)/d))-1;return 1+2.4*x*x*x+1.4*x*x};
const mix=(a,b,k)=>a+(b-a)*k, sw=(t,L)=>{let i=0;L.forEach((x,k)=>{if(t>=x)i=k});return i};const T=%s;"""

A = """<style>body{background:#F4F0E6;color:#17181C}
.t{left:50px;right:50px;top:150px;font-size:58px;line-height:1.12;text-align:center}
.col{top:318px;width:475px;height:772px;border-radius:40px}.ch{top:340px;width:475px;text-align:center;font:800 44px Unbounded;letter-spacing:-2px}
.sub{top:398px;width:475px;text-align:center;font:800 32px Manrope}
.i{width:425px;height:92px;border-radius:24px;background:#fff;font:800 43px/92px Manrope;text-align:center;box-shadow:0 8px 22px rgba(40,30,0,.14)}
.cta{background:#17181C;color:#C6F432;top:966px;font-size:40px;padding:22px}.ok{top:290px;width:76px;height:76px;border-radius:50%;background:#1FA55B;color:#fff;font:900 46px/76px Manrope;text-align:center}
</style><div class="x u t" id=t1>аккаунт закрыли.<br>что останется?</div><div class="x u t" id=t2>две копии,<br>и проекты твои</div>
<div class="x col" id=L style="left:50px"></div><div class="x col" id=R style="left:555px"></div>
<div class="x ch" id=hl style="left:50px"></div><div class="x ch" id=hr style="left:555px"></div>
<div class="x sub" id=sl style="left:50px"></div><div class="x sub" id=sr style="left:555px"></div>
<div id=g></div><div id=i></div><div class="x ok" id=o1 style="left:975px"></div><div class="x ok" id=o2 style="left:470px"></div>
<div class=cta id=cta>перешли тому, кто ведёт<br>проекты в claude</div><script>
const N=['проекты','данные','навыки','инструменты','агенты','настройки'];
$('#i').innerHTML=N.map(n=>`<div class="x i">${n}</div>`).join('');$('#g').innerHTML=N.map(n=>`<div class="x i">${n}</div>`).join('');
$('#o1').textContent=$('#o2').textContent='✓';
window.seek=t=>{const mv=c(t,T.keep,.01),s2=t>=T.copy,fill=T.cloud;
const o=c(t,T.copy,.3);$('#t1').style.opacity=1-c(t,T.copy-.1,.2);$('#t2').style.opacity=o;
const K=c(t,T.home,.35);const kl=c(t,T.copy,.35),f=c(t,fill,.35);
$('#L').style.background=s2?`rgba(31,165,91,${.16*f})`:`rgba(226,58,46,${.17*(1-.6*K)})`;$('#L').style.border=s2?(f>.5?'5px solid #1FA55B':'5px dashed #A9A392'):'5px solid #E23A2E';
$('#R').style.background=`rgba(31,165,91,${.07+.12*K})`;$('#R').style.border='5px solid #1FA55B';
$('#hl').textContent=s2?'копия 2':'пропадёт';$('#hl').style.color=s2?(f>.5?'#14763F':'#8C8676'):'#C42A20';
$('#hr').textContent=s2?'копия 1':'останется';$('#hr').style.color='#14763F';
$('#sr').textContent='на своём компьютере';$('#sr').style.opacity=K;
$('#sl').textContent=f>.02?'закрытая, в интернете':'где?';$('#sl').style.opacity=s2?1:0;
$$('#i .i').forEach((e,k)=>{const a=T.items[k],p=back(t,a-.05,.34),q=c(t,T.home+.05*k,.4),y=458+k*103;
const h=k?0:1-c(t,a-.05,.3),w=.5-.5*Math.cos(t*2.6);  // the first tile swings between the columns until its word
e.style.opacity=k&&t<a-.05?0:1;e.style.left=mix(75,580,k?q:Math.max(q,h*w))+'px';e.style.top=(mix(y-260,y,k?Math.min(1.06,p):1)-90*Math.sin(Math.PI*q)+h*170)+'px';e.style.transform=k?`rotate(${(1-Math.min(1,p))*-9}deg)`:`rotate(${h*9*Math.sin(t*2.6)}deg) scale(${1+.12*h})`});
$$('#g .i').forEach((e,k)=>{const q=c(t,fill+.06*k,.42),y=458+k*103;e.style.opacity=q>0&&t<999?1:0;e.style.left=mix(580,75,q)+'px';e.style.top=(y-60*Math.sin(Math.PI*q))+'px'});
for(const[i,a]of[['#o1',T.ok1],['#o2',T.ok2]]){$(i).style.transform=`scale(${Math.max(0,back(t,a,.3))})`;$(i).style.opacity=t<a?0:1}
const z=c(t,T.cta,.3);$('#cta').style.opacity=z;$('#cta').style.transform=`translateY(${80*(1-z)}px)`}
</script>"""

B = """<style>body{background:#101A33;color:#F3F6FF}
.t{left:40px;right:40px;top:160px;text-align:center}.q{font-size:120px;line-height:1.05;color:#FFB02E;letter-spacing:-6px}
.b{top:560px;width:470px;height:470px;border-radius:44px;background:#1C2A4E;border:5px solid #31457A;text-align:center;padding-top:44px}
.b svg{width:150px;height:150px}.b p{font:800 45px/1.18 Manrope;margin-top:26px}.b b{position:absolute;right:-18px;top:-18px;width:86px;height:86px;border-radius:50%;background:#FFB02E;color:#101A33;font:900 52px/86px Manrope}
.h{left:60px;right:60px;top:165px;font-size:66px;line-height:1.1}.r{left:60px;right:60px;height:112px;border-radius:28px;background:#1C2A4E;font:800 50px/112px Manrope;padding-left:128px}
.r b{position:absolute;left:28px;top:22px;width:68px;height:68px;border-radius:20px;border:5px solid #4A5F96;line-height:58px;text-align:center;font-weight:900;font-size:44px;color:#101A33}
.cta{background:#FFB02E;color:#101A33;top:890px;font-size:54px;padding:40px 20px}</style>
<div id=s1><div class="x u t" style="font-size:66px" id=l1>одна копия</div><div class="x u t q" id=l2 style="top:270px">= 0 копий</div>
<div class="x b" id=b1 style="left:50px"><svg viewBox="0 0 24 24" fill=none stroke=#F3F6FF stroke-width=1.7><rect x=4 y=5 width=16 height=11 rx=1.5 /><path d="M2 19h20"/></svg><p>на своём<br>компьютере</p><b>1</b></div>
<div class="x b" id=b2 style="left:560px"><svg viewBox="0 0 24 24" fill=none stroke=#F3F6FF stroke-width=1.7><path d="M7 18h10a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.1 11.1 3.5 3.5 0 0 0 7 18z"/></svg><p>закрытая копия<br>в интернете</p><b>2</b></div></div>
<div id=s2><div class="x u h">что туда положить</div><div id=rows></div></div><div class=cta id=cta>сохрани<br>и проверь сегодня</div><script>
const N=['данные','проекты','навыки','инструменты','агенты','настройки'];
$('#rows').innerHTML=N.map((n,i)=>`<div class="x r" style="top:${290+i*130}px"><b>✓</b>${n}</div>`).join('');
window.seek=t=>{const two=c(t,T.cloud,.35),on=t>=T.list&&t<T.back;$('#s1').style.display=on?'none':'block';$('#s2').style.display=on?'block':'none';
const w=t>=T.cloud;$('#l1').textContent=w?'две копии':'одна копия';$('#l2').textContent=w?'= спокойно':'= 0 копий';$('#l2').style.fontSize=w?'112px':'120px';
const p=w?back(t,T.cloud,.35):1+.06*Math.sin(Math.min(1,t/.35)*Math.PI);$('#l2').style.transform=`scale(${.75+.25*p})`;
const k=back(t,T.home,.35),h=t>=T.home;$('#b1').style.borderColor=h?'#FFB02E':'#31457A';$('#b1').style.transform=`scale(${h?.94+.06*k:1})`;
$('#b1 b').style.transform=`scale(${h?Math.max(0,k):0})`;$('#b2').style.opacity=t<T.copy?.18:mix(.45,1,two);$('#b2').style.borderStyle=w?'solid':'dashed';$('#b2').style.borderColor=w?'#FFB02E':(t<T.copy?'#31457A':'#8FA3D8');
$('#b2 b').style.transform=`scale(${w?Math.max(0,back(t,T.cloud+.1,.35)):0})`;
$$('.r').forEach((e,i)=>{const o=c(t,T.items[i]-.03,.25);e.style.opacity=mix(.3,1,o);e.style.background=o>.5?'#27396B':'#1C2A4E';const b=e.firstChild;b.style.background=o>.1?'#FFB02E':'none';b.style.borderColor=o>.1?'#FFB02E':'#4A5F96';b.style.transform=`scale(${1+.3*Math.sin(Math.PI*o)})`;b.style.color=o>.1?'#101A33':'transparent'});
const z=c(t,T.cta,.3);$('#cta').style.opacity=z;$('#cta').style.transform=`translateY(${80*(1-z)}px)`;
$$('.b').forEach(e=>{e.style.top=mix(560,470,z)+'px';e.style.height=mix(470,370,z)+'px'})}
</script>"""

V ="""<style>body{background:#071412;color:#E9F7F4}
.w{left:50px;right:50px;border-radius:40px;background:#102723;border:4px solid #24504A;overflow:hidden}
.d{left:36px;top:32px;width:22px;height:22px;border-radius:50%;background:#2E635B;box-shadow:38px 0 #2E635B,76px 0 #2E635B}
.n{left:170px;top:22px;font:800 34px Manrope;color:#8FBDB4}.m{right:36px;top:100px;border-radius:32px 32px 8px 32px;background:#3DE0C0;color:#071412;font:800 66px/1 Unbounded;letter-spacing:-3px;padding:30px 36px 38px;min-height:134px;min-width:90px}
.k{left:44px;top:290px;font:900 70px/60px Manrope;color:#3DE0C0;letter-spacing:8px}
.a{left:44px;font:800 54px/1.1 Manrope}.a b{color:#3DE0C0;margin-right:22px}
.r{left:50px;right:50px;height:138px;border-radius:32px;background:#102723;border:4px solid #24504A;font:800 50px/130px Manrope;padding-left:134px}
.r b{position:absolute;left:30px;top:26px;width:78px;height:78px;border-radius:24px;background:#3DE0C0;color:#071412;font:900 48px/78px Manrope;text-align:center}
.own{left:50px;right:50px;top:620px;font-size:80px;line-height:1.14}.own i{font-style:normal;color:#3DE0C0}
.cta{background:#3DE0C0;color:#071412;top:930px;font-size:48px;padding:32px 10px}</style>
<div class="x w" id=w><div class="x d"></div><div class="x n">новая сессия</div><div class="x m" id=m></div><div class="x k" id=k></div>
<div class="x a" style="top:300px"><b>✓</b>где остановились</div><div class="x a" style="top:404px"><b>✓</b>что уже решили</div><div class="x a" style="top:508px"><b>✓</b>что делать дальше</div></div>
<div class="x u own" id=hk style="top:868px;font-size:70px">одно слово,<br><i>и работа идёт</i></div><div class="x u own" id=own>моя настройка<br>для <i>claude code</i></div><div id=rows></div><div class=cta id=cta>как ты сохраняешь контекст?<br>напиши</div><script>
const N=['помнит, где остановились','берёт модель под задачу','раздаёт задачи и проверяет','следит за расходом'],S='продолжим';
$('#rows').innerHTML=N.map((n,i)=>`<div class="x r" style="top:${488+i*156}px"><b>${i+1}</b>${n}</div>`).join('');
window.seek=t=>{const up=c(t,T.mine-.05,.4),dn=c(t,T.ans,.4),k=up*(1-dn);
$('#w').style.top=mix(190,160,k)+'px';$('#w').style.height=mix(dn>0?690:640,280,k)+'px';
const n=Math.round(S.length*Math.min(1,Math.max(0,(t-T.type)/.5)));$('#m').textContent=S.slice(0,n)+(t<T.type+.7&&t*2.4%1<.55?'|':'');
const wait=t>T.type+.7&&dn==0;$('#k').textContent=wait?'•'.repeat(1+Math.floor(t*3)%3):'';$('#k').style.top=mix(290,146,k)+'px';
$('#hk').style.opacity=1-c(t,T.mine-.1,.25);$('#own').style.opacity=c(t,T.mine+.1,.3)*(1-c(t,T.items[0]-.35,.25));$('#own').style.transform=`translateY(${40*(1-c(t,T.mine+.1,.3))}px)`;
$$('.r').forEach((e,i)=>{const o=back(t,T.items[i]-.08,.35);e.style.opacity=(t<T.items[i]-.08?0:1)*(1-c(t,T.ans-.05,.2));e.style.transform=`translateX(${-140*(1-o)}px)`});
$$('.a').forEach((e,i)=>{const o=c(t,T.ans+.35+i*.4,.25);e.style.opacity=o;e.style.transform=`translateX(${50*(1-o)}px)`});
const z=c(t,T.cta,.3);$('#cta').style.opacity=z;$('#cta').style.transform=`translateY(${80*(1-z)}px)`}
</script>"""


def main(x, src, out):
    work = f"{out}/v2-{x}"
    words, total, at, seg = assemble(CUT[x], src, out, work, cuts=("hook2b", "loss_b", "keep", "mine", "new_b"))
    T = lambda s, w: at[(s, w)]
    L = lambda w: T("1111", w)
    if x == "a":
        tm = {"items": [T("1110", 5.13), L(3.78), L(4.74), L(5.26), L(6.42), L(7.50)], "keep": seg["keep"], "home": L(17.90), "copy": L(39.59),
              "cloud": L(42.59), "ok1": L(47.40), "ok2": L(48.80), "cta": L(47.40) - 0.4}
        html = A
    elif x == "b":
        tm = {"home": L(18.38), "copy": L(39.59), "cloud": L(42.59), "list": seg["loss_c"], "items": [L(3.78), L(4.14), L(4.74), L(5.26), L(6.42), L(7.50)],
              "back": seg["rem_d"], "cta": seg["rem_d"] + 0.35}
        html = B
    else:
        Q = lambda w: T("1112", w)
        tm = {"type": Q(91.91), "mine": seg["mine"], "items": [Q(43.90), Q(46.22), Q(50.58), Q(56.16)], "ans": Q(98.92) - 0.1, "cta": seg["new_e"] - 1.0}
        html = V
    with sync_playwright() as pw:
        pg = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium").new_page(viewport={"width": 1080, "height": PH})
        pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}</style><script>{JS % json.dumps(tm)}</script></head><body>{html}</body></html>")
        pg.evaluate("document.fonts.ready")
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-crf", "11", "-preset", "veryfast",
                               "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", f"{work}/panel.mp4"], stdin=subprocess.PIPE)
        for f in range(round(total * 30) + 1):
            pg.evaluate(f"seek({f / 30})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=96))
        ff.stdin.close(); assert ff.wait() == 0
        # rounded lower corners and a shadow on the desk
        pg.set_viewport_size({"width": 1080, "height": PH + 60})
        pg.set_content(f"<body style='margin:0;background:#000'><div style='height:{PH}px;background:#fff;border-radius:0 0 56px 56px'></div></body>")
        pg.screenshot(path=f"{work}/mask.png")
    os.replace(f"{work}/base.mov", f"{work}/hands.mov")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{work}/hands.mov", "-i", f"{work}/panel.mp4", "-loop", "1", "-framerate", "30", "-i", f"{work}/mask.png", "-filter_complex",
                    f"[2:v]format=gray,split[m0][m1];[m0]crop=1080:{PH}:0:0[m];[1:v][m]alphamerge[p];[m1]boxblur=22:2,lutyuv=y=val*0.5[s];color=black:s=1080x{PH + 60}:r=30[k];[k][s]alphamerge[sh];"
                    "[0:v][sh]overlay=0:14:shortest=1[a];[a][p]overlay=0:0:eof_action=repeat,format=yuv420p[v]",
                    "-map", "[v]", "-map", "0:a", "-t", f"{total:.3f}", "-c:v", "libx264", "-crf", "11", "-preset", "veryfast", "-c:a", "copy", f"{work}/base.mov"], check=True)
    json.dump({"src": "base.mov", "words": "words.json", "out": f"blokirovka-v2-{x}.mp4", "transition": "sharp",
               "subs": {"style": "pop", "hl": HL[x], "text": "#FFFFFF", "top": 1290, "big": 108, "stroke": "#14151C", "stroke_w": 9, "fit": 0.88}, "cards": [], "enc": {"crf": 18, "preset": "medium"}},
              open(f"{work}/edit.json", "w"), ensure_ascii=False, indent=1)
    print(x, f"{total:.1f}s", tm, " ".join(w["w"] for w in words))


if __name__ == "__main__":
    main(*sys.argv[1:4])
