import asyncio, json, os, re
from playwright.async_api import async_playwright
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__))
CSS=re.search(r'CSS = """(.*?)"""', open(f'{B}/build.py').read(), re.S).group(1)
EX='''
.row .n{font-size:30px}.row .t{font-size:24px;letter-spacing:.08em;color:#71717A}
.arrow{font-family:JB;color:#A1A1AA;font-size:26px;margin:0 18px}
.step{display:flex;align-items:center;gap:28px;height:104px;border-top:1px solid #EDEDF0}
.step:first-child{border-top:none}
.step .x{font-family:JB;font-size:26px;color:#A1A1AA;width:52px;flex:none}
.step .p{font-family:IN;font-weight:500;font-size:32px;white-space:nowrap}
.wm{height:44px;display:block}
'''

DARK = """
body.dark{background:#07070B;color:#F4F4F5}
.dark .glow{background:radial-gradient(760px 520px at 82% 8%,rgba(254,0,0,.26),transparent 62%),radial-gradient(620px 420px at 0% 100%,rgba(255,255,255,.07),transparent 60%)}
.dark .grid{background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:60px 60px;-webkit-mask-image:radial-gradient(ellipse at 70% 20%,#000 10%,transparent 65%)}
.floor{position:absolute;left:-300px;right:-300px;bottom:-120px;height:520px;background-image:linear-gradient(rgba(254,0,0,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(254,0,0,.35) 1px,transparent 1px);background-size:80px 80px;transform:perspective(500px) rotateX(62deg);transform-origin:bottom;-webkit-mask-image:linear-gradient(to top,rgba(0,0,0,.55),transparent 75%)}
.dark .label{color:#8A8A93}.dark .label .dot{background:#FE0000;box-shadow:0 0 12px #FE0000}
.dark .sub{color:#A1A1AA}.dark .page{color:#52525B}
.dark .card{background:linear-gradient(180deg,rgba(255,255,255,.06),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.12);box-shadow:0 0 0 1px rgba(254,0,0,.08),0 40px 120px rgba(254,0,0,.14),inset 0 1px 0 rgba(255,255,255,.12);backdrop-filter:blur(12px)}
.holo{position:absolute;inset:-1px;border-radius:33px;padding:1px;background:conic-gradient(from 210deg,rgba(255,255,255,.0),rgba(255,255,255,.55),rgba(254,0,0,.6),rgba(255,255,255,.0) 40%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.term-h{display:flex;align-items:center;gap:10px;height:56px;border-bottom:1px solid rgba(255,255,255,.08);margin:-8px 0 12px}
.term-h i{width:12px;height:12px;border-radius:50%;background:#3F3F46;display:block}
.term-h span{font-family:JB;font-size:20px;color:#71717A;margin-left:14px;letter-spacing:.04em}
.tl{font-family:JB;font-size:27px;line-height:62px;white-space:nowrap;color:#A1A1AA}
.tl b{color:#F4F4F5;font-weight:500}
.dark .step{border-top:1px solid rgba(255,255,255,.08)}.dark .step .x{color:#71717A}.dark .step .p{color:#F4F4F5}
.hash{font-family:JB;font-size:20px;color:#52525B;margin-left:auto;letter-spacing:.06em}
.dark .cta{background:#F4F4F5;color:#07070B;box-shadow:0 0 40px rgba(255,255,255,.18)}
.dark .swipe{color:#8A8A93}
"""

FOOT='<div class="foot"><img class="wm" src="{wm}"><div class="page">SOFTWARE HOUSE</div></div>'
def page(body,dark=False):
    wm='wordmark-dark.svg' if dark else 'wordmark.svg'
    extra='<div class="floor"></div>' if dark else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EX}{DARK}</style></head><body class="{"dark" if dark else ""}"><div class="glow"></div><div class="grid"></div>{extra}{body}{FOOT.format(wm=wm)}</body></html>'
P={}
P['01-processo']=page('''<div class="wrap"><div class="label"><span class="dot"></span>Eligi Software House</div>
<h1 style="font-size:120px"><span class="l">Seu processo</span><span class="l">vira <span class="red">sistema.</span></span></h1>
<div class="sub"><span class="l">Sistemas web e apps sob medida</span><span class="l">para a sua empresa.</span></div></div>
<div class="card" style="top:720px;padding-top:8px;padding-bottom:20px"><div class="holo"></div>
<div class="term-h"><i></i><i></i><i></i><span>eligi — build</span></div>
<div class="tl"><b>$</b> eligi new sistema --sob-medida</div>
<div class="tl">✓ <b>agenda</b> e clientes</div>
<div class="tl">✓ <b>financeiro</b> e relatórios</div>
<div class="tl">✓ <b>app</b> android + ios</div>
</div>''',True)
P['02-constroi']=page('''<div class="wrap"><div class="label"><span class="dot"></span>O que a gente constrói</div>
<h1 style="font-size:120px"><span class="l">Do zero ao</span><span class="l"><span class="red">app</span> na loja.</span></h1></div>
<div class="card" style="top:560px;padding-top:16px;padding-bottom:16px">
<div class="row" style="height:110px"><span class="n">Sistemas web</span><span class="t">SOB MEDIDA</span></div>
<div class="row" style="height:110px"><span class="n">Apps Android e iOS</span><span class="t">NAS LOJAS</span></div>
<div class="row" style="height:110px"><span class="n">Painéis e relatórios</span><span class="t">TEMPO REAL</span></div>
<div class="row" style="height:110px"><span class="n">Automação e IA</span><span class="t">AGENTES</span></div>
</div>''')
P['03-como']=page('''<div class="wrap"><div class="label"><span class="dot"></span>Como funciona</div>
<h1 style="font-size:120px"><span class="l">Do papo ao</span><span class="l"><span class="red">sistema.</span></span></h1></div>
<div class="card" style="top:540px;padding-top:12px;padding-bottom:12px"><div class="holo"></div>
<div class="step"><span class="x">01</span><span class="p">Diagnóstico do seu processo</span><span class="hash">a3f9c1</span></div>
<div class="step"><span class="x">02</span><span class="p">Protótipo aprovado por você</span><span class="hash">7be204</span></div>
<div class="step"><span class="x">03</span><span class="p">Desenvolvimento</span><span class="hash">c81d5e</span></div>
<div class="step"><span class="x">04</span><span class="p">Entrega, treino e suporte</span><span class="hash">f02a9b</span></div>
</div>
<div style="position:absolute;left:80px;top:1060px"><div class="cta">Conte seu projeto</div></div>
<div class="swipe" style="position:absolute;right:80px;top:1094px">LINK NA BIO</div>''',True)
AV='<!doctype html><html><body style="margin:0;width:1080px;height:1080px;background:#07070B radial-gradient(520px 420px at 50% 42%,rgba(254,0,0,.28),transparent 70%);display:flex;align-items:center;justify-content:center"><img src="wordmark-dark.svg" style="width:820px"></body></html>'
QA='''()=>{const o=[];document.querySelectorAll('.l,.label,.n,.t,.p,.x,.cta,.swipe,.page,.wm,.arrow').forEach(e=>{const r=e.getBoundingClientRect();if(r.left<79.5||r.right>1000.5)o.push(['MARGIN',e.textContent.trim().slice(0,25),Math.round(r.left),Math.round(r.right)])});
document.querySelectorAll('.card').forEach(c=>{const cr=c.getBoundingClientRect();c.querySelectorAll('.n,.t,.p,.x,.arrow,.tl,.hash').forEach(e=>{const r=e.getBoundingClientRect();if(r.left<cr.left+47.5||r.right>cr.right-47.5)o.push(['CARD',e.textContent.trim()])});
const w=document.querySelector('.wrap').getBoundingClientRect(); if(cr.top<w.bottom+40)o.push(['OVERLAP',Math.round(w.bottom),Math.round(cr.top)]);
const f=document.querySelector('.foot').getBoundingClientRect(); if(cr.bottom>f.top-40)o.push(['FOOT',Math.round(cr.bottom),Math.round(f.top)]);});
const cta=document.querySelector('.cta'); if(cta){const r=cta.getBoundingClientRect(),c=document.querySelector('.card').getBoundingClientRect(),f=document.querySelector('.foot').getBoundingClientRect(); if(r.top<c.bottom+40||r.bottom>f.top-40)o.push(['CTA',Math.round(r.top),Math.round(r.bottom)]);}
return o}'''
async def main():
    os.makedirs(f'{B}/out',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,h in list(P.items())+[('avatar',AV)]:
            H=1080 if n=='avatar' else 1350
            pg=await b.new_page(viewport={'width':1080,'height':H},device_scale_factor=2)
            f=f'{B}/{n}.html';open(f,'w').write(h);await pg.goto('file://'+f);await pg.wait_for_timeout(450)
            await pg.evaluate("document.fonts.ready.then(()=>{})");await pg.wait_for_timeout(300)
            if n!='avatar':
                q=await pg.evaluate(QA);print(n,'OK' if not q else json.dumps(q,ensure_ascii=False))
            await pg.screenshot(path=f'{B}/out/{n}@2x.png')
            Image.open(f'{B}/out/{n}@2x.png').convert('RGB').resize((1080,H),Image.LANCZOS).save(f'{B}/out/eligi-sh-{n}.jpg',quality=94)
            await pg.close()
        await b.close()
asyncio.run(main())
