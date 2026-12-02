import asyncio, json, os
from playwright.async_api import async_playwright
from PIL import Image

W, H = 1080, 1350
BASE = os.path.dirname(os.path.abspath(__file__))

CSS = """
@font-face{font-family:SG;src:url(fonts/SpaceGrotesk.ttf);font-weight:300 700}
@font-face{font-family:JB;src:url(fonts/JetBrainsMono.ttf);font-weight:100 800}
@font-face{font-family:IN;src:url(fonts/Inter-Regular.otf);font-weight:400}
@font-face{font-family:IN;src:url(fonts/Inter-Medium.otf);font-weight:500}
@font-face{font-family:IN;src:url(fonts/Inter-SemiBold.otf);font-weight:600}
@font-face{font-family:IN;src:url(fonts/Inter-Bold.otf);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{background:#F4F4F7;color:#111114;font-family:IN;position:relative}
.glow{position:absolute;inset:0;background:
 radial-gradient(900px 620px at 85% -5%, rgba(255,255,255,.95), transparent 60%),
 radial-gradient(700px 500px at 0% 105%, rgba(254,0,0,.045), transparent 65%);}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(17,17,20,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(17,17,20,.035) 1px,transparent 1px);background-size:60px 60px;-webkit-mask-image:radial-gradient(ellipse at 50% 30%,#000 10%,transparent 70%)}
.wrap{position:absolute;left:80px;top:96px;width:920px}
.label{font-family:JB;font-weight:500;font-size:22px;letter-spacing:.18em;color:#71717A;text-transform:uppercase;white-space:nowrap;display:inline-flex;align-items:center;gap:14px}
.label .dot{width:10px;height:10px;border-radius:50%;background:#111114}
h1{font-family:SG;font-weight:700;font-size:104px;line-height:.98;letter-spacing:-.035em;margin-top:44px}
h1 .l{display:block;white-space:nowrap;width:max-content}
.red{color:#FE0000}
.sub{font-family:IN;font-weight:400;font-size:32px;line-height:1.4;color:#5F5F68;margin-top:36px}
.sub .l{display:block;white-space:nowrap;width:max-content}
.foot{position:absolute;left:80px;right:80px;bottom:72px;height:44px;display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:14px;font-family:JB;font-size:22px;color:#71717A;letter-spacing:.04em}
.brand img{height:40px}
.page{font-family:JB;font-size:22px;color:#A1A1AA;letter-spacing:.1em}
.card{position:absolute;left:80px;width:920px;background:#FFFFFF;border:1px solid #E4E4E9;border-radius:32px;padding:48px;box-shadow:0 30px 70px rgba(17,17,20,.08),0 2px 6px rgba(17,17,20,.04)}
.ct{font-family:JB;font-size:20px;letter-spacing:.14em;color:#8A8A93;text-transform:uppercase;white-space:nowrap}
.row{display:flex;align-items:center;justify-content:space-between;border-top:1px solid #EDEDF0;height:92px}
.row:first-of-type{border-top:none}
.t{font-family:JB;font-weight:500;font-size:30px;white-space:nowrap}
.n{font-family:IN;font-weight:500;font-size:28px;color:#26262B;white-space:nowrap}
.muted{color:#B4B4BC}
.pill{font-family:JB;font-size:20px;letter-spacing:.08em;padding:10px 18px;border-radius:999px;border:1px solid #E4E4E9;color:#5F5F68;white-space:nowrap}
.pill.on{background:#111114;color:#FFFFFF;border-color:#111114;font-weight:700}
.tog{width:72px;height:40px;border-radius:999px;background:#111114;position:relative;flex:none}
.tog::after{content:'';position:absolute;top:5px;right:5px;width:30px;height:30px;border-radius:50%;background:#FFFFFF}
.tog.off{background:#E4E4E9}.tog.off::after{left:5px;right:auto;background:#FFFFFF}
.prob{display:flex;align-items:center;gap:28px;height:118px;border-top:1px solid #EDEDF0}
.prob:first-child{border-top:none}
.prob .x{font-family:JB;font-size:28px;color:#B4B4BC;width:56px;flex:none;white-space:nowrap}
.prob .p{font-family:IN;font-weight:500;font-size:36px;white-space:nowrap}
.cta{display:inline-flex;align-items:center;height:96px;padding:0 48px;border-radius:999px;background:#111114;color:#FFFFFF;font-family:IN;font-weight:600;font-size:32px;white-space:nowrap}
.swipe{font-family:JB;font-size:22px;color:#71717A;letter-spacing:.12em;white-space:nowrap}
"""

def foot(n):
    return f'''<div class="foot"><div class="brand"><img src="globe_light.png">@eligi.oficial</div>
<div class="page">{n:02d} / 05</div></div>'''

def page(body, n):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div><div class="grid"></div>{body}{foot(n)}</body></html>'

S = []
# 1 — capa
S.append(page('''
<div class="wrap" style="top:120px">
 <div class="label"><span class="dot"></span>Novo no Eligi · Modo Dezembro</div>
 <h1 style="font-size:132px;margin-top:64px"><span class="l">Dezembro</span><span class="l">lotou?</span><span class="l">A agenda</span><span class="l">vira <span class="red">fila.</span></span></h1>
 <div class="sub" style="margin-top:56px"><span class="l">Depois do horário normal, um cliente</span><span class="l">atrás do outro. Sem buraco na agenda.</span></div>
</div>
<div class="swipe" style="position:absolute;right:80px;bottom:150px">ARRASTE →</div>
''', 1))

# 2 — problema
S.append(page('''
<div class="wrap">
 <div class="label"><span class="dot"></span>Todo fim de ano</div>
 <h1><span class="l">O mesmo</span><span class="l"><span class="red">caos</span> de sempre.</span></h1>
</div>
<div class="card" style="top:560px;padding-top:24px;padding-bottom:24px">
 <div class="prob"><span class="x">01</span><span class="p">Cliente pedindo encaixe às 21h.</span></div>
 <div class="prob"><span class="x">02</span><span class="p">WhatsApp lotado até meia-noite.</span></div>
 <div class="prob"><span class="x">03</span><span class="p">Horário vago no meio da noite.</span></div>
 <div class="prob"><span class="x">04</span><span class="p">Equipe sem saber quem fica.</span></div>
</div>
''', 2))

# 3 — como funciona (link)
S.append(page('''
<div class="wrap">
 <div class="label"><span class="dot"></span>Como funciona</div>
 <h1><span class="l">O link mostra só</span><span class="l">o <span class="red">próximo</span> horário.</span></h1>
 <div class="sub"><span class="l">Logo após o último atendimento.</span></div>
</div>
<div class="card" style="top:640px">
 <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px"><span class="ct">Link de agendamento · Hoje</span><span class="pill">Studio Aurora</span></div>
 <div class="row"><span class="t muted">19:00</span><span class="n muted">Atendimento</span></div>
 <div class="row"><span class="t muted">19:40</span><span class="n muted">Atendimento</span></div>
 <div class="row"><span class="t muted">20:20</span><span class="n muted">Atendimento</span></div>
 <div class="row"><span class="t">21:00</span><span class="pill on">PRÓXIMO HORÁRIO</span></div>
</div>
''', 3))

# 4 — controle
S.append(page('''
<div class="wrap">
 <div class="label"><span class="dot"></span>Configurações › Modo Dezembro</div>
 <h1><span class="l">Você decide</span><span class="l">até <span class="red">quando.</span></span></h1>
 <div class="sub"><span class="l">O horário normal não muda.</span></div>
</div>
<div class="card" style="top:640px">
 <div class="row"><span class="n">Período</span><span class="t">01/12 – 31/12</span></div>
 <div class="row"><span class="n">Atender até</span><span class="t">23:00</span></div>
 <div class="row"><span class="n">Ricardo</span><span class="tog"></span></div>
 <div class="row"><span class="n">Bruna</span><span class="tog"></span></div>
 <div class="row"><span class="n">Lucas</span><span class="tog off"></span></div>
</div>
''', 4))

# 5 — CTA
S.append(page('''
<div class="wrap" style="top:120px">
 <div class="label"><span class="dot"></span>Já disponível</div>
 <h1 style="font-size:120px;margin-top:64px"><span class="l">Mais clientes.</span><span class="l">Mesmo</span><span class="l"><span class="red">controle.</span></span></h1>
 <div class="sub" style="margin-top:48px"><span class="l">Cliente Eligi: ative em</span><span class="l" style="color:#111114">Configurações › Modo Dezembro.</span></div>
</div>
<div style="position:absolute;left:80px;top:930px">
 <div class="cta">Teste grátis por 7 dias</div>
 <div class="swipe" style="margin-top:28px">LINK NA BIO · ELIGI.COM.BR</div>
</div>
''', 5))

QA_JS = """() => {
 const out=[]; const W=1080, M=80;
 // text lines
 document.querySelectorAll('.l, .label, .t, .n, .p, .x, .pill, .cta, .swipe, .ct, .brand, .page').forEach(e=>{
   const r=e.getBoundingClientRect();
   if(r.left<M-0.5||r.right>W-M+0.5) out.push(['MARGIN',e.className,e.textContent.trim().slice(0,30),Math.round(r.left),Math.round(r.right)]);
   if(r.bottom>1350-60) out.push(['BOTTOM',e.className,e.textContent.trim().slice(0,30),Math.round(r.bottom)]);
 });
 // card inner limits
 document.querySelectorAll('.card').forEach(c=>{
   const cr=c.getBoundingClientRect(); const L=cr.left+48, R=cr.right-48;
   c.querySelectorAll('.t,.n,.p,.x,.pill,.ct,.tog').forEach(e=>{const r=e.getBoundingClientRect();
     if(r.left<L-0.5||r.right>R+0.5) out.push(['CARD',e.textContent.trim().slice(0,30),Math.round(r.left),Math.round(r.right),L,R]);});
 });
 // overlap: wrap bottom vs card top
 const w=document.querySelector('.wrap').getBoundingClientRect(); const c=document.querySelector('.card');
 const info={wrapBottom:Math.round(w.bottom), cardTop:c?Math.round(c.getBoundingClientRect().top):null, cardBottom:c?Math.round(c.getBoundingClientRect().bottom):null};
 if(c && c.getBoundingClientRect().top < w.bottom+60) out.push(['OVERLAP',info]);
 if(c && c.getBoundingClientRect().bottom > 1350-150) out.push(['CARD_FOOT',info]);
 const h=[...document.querySelectorAll('h1 .l')].map(e=>Math.round(e.getBoundingClientRect().width));
 return {issues:out, info, h1:h, fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+f.weight)};
}"""

async def main():
    os.makedirs('out', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
        for i, html in enumerate(S, 1):
            f = f'{BASE}/s{i}.html'
            open(f, 'w').write(html)
            await pg.goto('file://' + f)
            await pg.wait_for_timeout(450)
            await pg.evaluate("document.fonts.ready.then(()=>{})")
            await pg.wait_for_timeout(300)
            qa = await pg.evaluate(QA_JS)
            print(i, json.dumps(qa, ensure_ascii=False))
            await pg.screenshot(path=f'out/s{i}@2x.png')
            im = Image.open(f'out/s{i}@2x.png').convert('RGB')
            im.resize((W, H), Image.LANCZOS).save(f'out/eligi-modo-dezembro-{i}.jpg', quality=93, optimize=True)
        await b.close()

asyncio.run(main())
