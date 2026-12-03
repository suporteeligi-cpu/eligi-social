"""Software House — semana 01 (03 a 06/12/2026). Render: PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 semana01.py"""
import asyncio, json, os, re
from playwright.async_api import async_playwright
from PIL import Image

B = os.path.dirname(os.path.abspath(__file__))
src = open(f'{B}/sh.py').read()
exec(src.split("P={}")[0])  # reaproveita CSS, EX, DARK, FOOT e page() do kit

STORY = """html,body{height:1920px!important}
.story .wrap{top:300px}
.story h1{font-size:128px}
.story .foot{bottom:200px}
"""

def story(body, dark=False):
    h = page(body, dark)
    return h.replace('</style>', STORY + '</style>').replace('<body class="', '<body class="story ')

FEED, STORIES = {}, {}

# Sex 04 — light — dor
FEED['04-planilha'] = page('''<div class="wrap"><div class="label"><span class="dot"></span>Sinais de que chegou a hora</div>
<h1 style="font-size:112px"><span class="l">Planilha não</span><span class="l">é <span class="red">sistema.</span></span></h1></div>
<div class="card" style="top:560px;padding-top:24px;padding-bottom:24px">
<div class="prob"><span class="x">01</span><span class="p">Pedido chegando pelo WhatsApp.</span></div>
<div class="prob"><span class="x">02</span><span class="p">Três planilhas com o mesmo dado.</span></div>
<div class="prob"><span class="x">03</span><span class="p">Relatório que leva o dia todo.</span></div>
<div class="prob"><span class="x">04</span><span class="p">Tudo depende de uma pessoa.</span></div>
</div>''')

# Sáb 05 — dark — sob medida
FEED['05-sob-medida'] = page('''<div class="wrap"><div class="label"><span class="dot"></span>Pronto ou sob medida</div>
<h1 style="font-size:112px"><span class="l">O sistema se</span><span class="l">adapta a <span class="red">você.</span></span></h1></div>
<div class="card" style="top:560px;padding-top:12px;padding-bottom:12px"><div class="holo"></div>
<div class="step"><span class="x">01</span><span class="p">Só as telas que você usa</span><span class="hash">e41b07</span></div>
<div class="step"><span class="x">02</span><span class="p">Do jeito que sua equipe trabalha</span><span class="hash">9c2fd3</span></div>
<div class="step"><span class="x">03</span><span class="p">Cresce junto com a empresa</span><span class="hash">05ae6b</span></div>
<div class="step"><span class="x">04</span><span class="p">No celular e no computador</span><span class="hash">b7d140</span></div>
</div>''', True)

# Dom 06 — light — prova: Eligi App
FEED['06-eligi-app'] = page('''<div class="wrap"><div class="label"><span class="dot"></span>Feito aqui dentro</div>
<h1 style="font-size:112px"><span class="l">A gente usa o</span><span class="l">que <span class="red">constrói.</span></span></h1>
<div class="sub"><span class="l">O Eligi App é nosso: agenda e gestão</span><span class="l">para salões, barbearias e estética.</span></div></div>
<div class="card" style="top:700px;padding-top:16px;padding-bottom:16px">
<div class="row" style="height:104px"><span class="n">Agendamento online 24h</span><span class="t">WEB</span></div>
<div class="row" style="height:104px"><span class="n">App do cliente</span><span class="t">IOS + ANDROID</span></div>
<div class="row" style="height:104px"><span class="n">Caixa e comissões</span><span class="t">TEMPO REAL</span></div>
</div>''')

# Stories (9:16)
STORIES['03-story-chegamos'] = story('''<div class="wrap"><div class="label"><span class="dot"></span>Novo perfil</div>
<h1><span class="l">Chegou a</span><span class="l">Eligi Software</span><span class="l"><span class="red">House.</span></span></h1>
<div class="sub" style="margin-top:48px"><span class="l">Sistemas web e apps sob medida</span><span class="l">para a sua empresa.</span></div></div>
<div class="card" style="top:1000px;padding-top:8px;padding-bottom:20px"><div class="holo"></div>
<div class="term-h"><i></i><i></i><i></i><span>eligi — deploy</span></div>
<div class="tl"><b>$</b> eligi deploy instagram</div>
<div class="tl">✓ <b>perfil</b> no ar</div>
<div class="tl">✓ <b>3 posts</b> fixados</div>
</div>''', True)

STORIES['04-story-whatsapp'] = story('''<div class="wrap"><div class="label"><span class="dot"></span>Pergunta rápida</div>
<h1><span class="l">Sua empresa</span><span class="l">ainda roda no</span><span class="l"><span class="red">WhatsApp?</span></span></h1>
<div class="sub" style="margin-top:48px"><span class="l">Responde aqui no direct:</span><span class="l">o que mais dá trabalho hoje?</span></div></div>
<div class="card" style="top:1000px;padding-top:24px;padding-bottom:24px">
<div class="prob"><span class="x">A</span><span class="p">Pedidos e orçamentos</span></div>
<div class="prob"><span class="x">B</span><span class="p">Controle da equipe</span></div>
<div class="prob"><span class="x">C</span><span class="p">Financeiro e relatórios</span></div>
</div>''')

STORIES['05-story-projeto'] = story('''<div class="wrap"><div class="label"><span class="dot"></span>Tem uma ideia?</div>
<h1><span class="l">Conte seu</span><span class="l"><span class="red">projeto.</span></span></h1>
<div class="sub" style="margin-top:48px"><span class="l">Manda no direct como funciona</span><span class="l">o seu processo hoje.</span></div></div>
<div class="card" style="top:980px;padding-top:12px;padding-bottom:12px"><div class="holo"></div>
<div class="step"><span class="x">01</span><span class="p">Você conta o processo</span></div>
<div class="step"><span class="x">02</span><span class="p">A gente desenha a solução</span></div>
<div class="step"><span class="x">03</span><span class="p">Você aprova o protótipo</span></div>
</div>''', True)

STORIES['06-story-semana'] = story('''<div class="wrap"><div class="label"><span class="dot"></span>Semana nova</div>
<h1><span class="l">Qual processo</span><span class="l">sai do <span class="red">papel</span></span><span class="l">este mês?</span></h1>
<div class="sub" style="margin-top:48px"><span class="l">Pedidos, estoque, obras, equipe.</span><span class="l">Responde no direct.</span></div></div>
<div class="card" style="top:1000px;padding-top:16px;padding-bottom:16px">
<div class="row" style="height:104px"><span class="n">Diagnóstico do processo</span><span class="t">PRIMEIRO PASSO</span></div>
<div class="row" style="height:104px"><span class="n">Protótipo para aprovar</span><span class="t">ANTES DE CODAR</span></div>
<div class="row" style="height:104px"><span class="n">Web, Android e iOS</span><span class="t">SOB MEDIDA</span></div>
</div>''')

QA = '''(H)=>{const o=[];document.querySelectorAll('.l,.label,.n,.t,.p,.x,.cta,.swipe,.page,.wm,.tl').forEach(e=>{const r=e.getBoundingClientRect();if(r.left<79.5||r.right>1000.5)o.push(['MARGIN',e.textContent.trim().slice(0,25),Math.round(r.left),Math.round(r.right)])});
const w=document.querySelector('.wrap').getBoundingClientRect(), f=document.querySelector('.foot').getBoundingClientRect();
if(w.bottom>f.top-40)o.push(['WRAP_FOOT',Math.round(w.bottom),Math.round(f.top)]);
document.querySelectorAll('.card').forEach(c=>{const cr=c.getBoundingClientRect();c.querySelectorAll('.n,.t,.p,.x,.tl,.hash').forEach(e=>{const r=e.getBoundingClientRect();if(r.left<cr.left+47.5||r.right>cr.right-47.5)o.push(['CARD',e.textContent.trim().slice(0,30),Math.round(r.right),Math.round(cr.right-48)])});
if(cr.top<w.bottom+40)o.push(['OVERLAP',Math.round(w.bottom),Math.round(cr.top)]);
if(cr.bottom>f.top-40)o.push(['FOOT',Math.round(cr.bottom),Math.round(f.top)]);});
if(H==1920 && w.top<250)o.push(['SAFE_TOP',Math.round(w.top)]);
return o}'''

async def main():
    out = f'{B}/../semana-01'
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n, h in list(FEED.items()) + list(STORIES.items()):
            H = 1920 if 'story' in n else 1350
            pg = await b.new_page(viewport={'width': 1080, 'height': H}, device_scale_factor=2)
            f = f'{B}/{n}.html'; open(f, 'w').write(h)
            await pg.goto('file://' + f); await pg.wait_for_timeout(450)
            await pg.evaluate("document.fonts.ready.then(()=>{})"); await pg.wait_for_timeout(300)
            q = await pg.evaluate(QA, H)
            print(n, 'OK' if not q else json.dumps(q, ensure_ascii=False))
            await pg.screenshot(path=f'/tmp/{n}@2x.png')
            Image.open(f'/tmp/{n}@2x.png').convert('RGB').resize((1080, H), Image.LANCZOS).save(f'{out}/eligi-sh-{n}.jpg', quality=94)
            await pg.close(); os.remove(f)
        await b.close()

asyncio.run(main())
