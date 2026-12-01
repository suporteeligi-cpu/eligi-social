import asyncio, json, os, re
from playwright.async_api import async_playwright
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r'CSS = """(.*?)"""', open(f'{BASE}/build.py').read(), re.S).group(1)
EXTRA = """
.ph{position:absolute;left:0;top:0;width:1080px;height:760px;object-fit:cover}
.tiles{position:absolute;left:0;top:0;width:1080px;display:grid;gap:8px;background:#F4F4F7;overflow:hidden}
.tiles img{width:100%;height:100%;min-height:0;min-width:0;object-fit:cover;display:block}
.mini{position:absolute;left:80px;width:920px;top:640px;height:200px;background:#fff;border:1px solid #E4E4E9;border-radius:32px;
 box-shadow:0 30px 70px rgba(17,17,20,.14),0 2px 6px rgba(17,17,20,.05);display:flex;align-items:center;justify-content:space-between;padding:0 48px}
.mini .ic{width:88px;height:88px;border-radius:24px;background:#F4F4F7;border:1px solid #E4E4E9;display:flex;align-items:center;justify-content:center;font-family:JB;font-weight:700;font-size:28px;flex:none}
.mini .tx{display:flex;flex-direction:column;gap:10px;margin-left:28px}
.mini .a{font-family:IN;font-weight:600;font-size:34px;white-space:nowrap;color:#111114}
.mini .b{font-family:JB;font-size:22px;letter-spacing:.06em;color:#71717A;white-space:nowrap}
.mini .left{display:flex;align-items:center}
.wrapb{position:absolute;left:80px;top:910px;width:920px}
.wrapb h1{font-size:100px;margin-top:28px}
.dots{display:flex;gap:10px}
.dots i{width:22px;height:22px;border-radius:50%;background:#111114;display:block}
.dots i.o{background:#E4E4E9}
"""
FOOT = '<div class="foot"><div class="brand"><img src="globe_light.png">@eligi.oficial</div><div class="page">{n} / 06</div></div>'

def page(body, n):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body><div class="glow"></div>{body}{FOOT.format(n=f"{n:02d}")}</body></html>'

def seg(photo, pos, label, l1, l2, card, n):
    return page(f'''
<img class="ph" src="photos/{photo}.jpg" style="object-position:50% {pos}%">
<div class="mini">{card}</div>
<div class="wrapb"><div class="label"><span class="dot"></span>{label}</div>
<h1><span class="l">{l1}</span><span class="l">{l2}</span></h1></div>''', n)

S = {}
S['h1-capa'] = page('''
<div class="tiles" style="height:760px;grid-template-columns:536px 536px;grid-template-rows:376px 376px">
 <img src="photos/barber.jpg" style="object-position:50% 45%"><img src="photos/nail.jpg" style="object-position:50% 50%">
 <img src="photos/massagem.jpg" style="object-position:50% 22%"><img src="photos/fisio.jpg" style="object-position:50% 40%">
</div>
<div class="wrapb" style="top:830px"><div class="label" style="line-height:1.2"><span class="dot"></span>Para quem atende com hora marcada</div>
<h1><span class="l">Um sistema.</span><span class="l">Todo <span class="red">negócio.</span></span></h1></div>
<div class="swipe" style="position:absolute;right:80px;top:830px;line-height:1.2">ARRASTE →</div>
''', 1)

S['h2-barbearia'] = seg('barber', 48, 'Barbearia', 'Você no corte.', 'Agenda <span class="red">enchendo.</span>',
 '<div class="left"><span class="ic">15:40</span><div class="tx"><span class="a">Corte + barba</span><span class="b">MARCADO PELO LINK</span></div></div><span class="pill on">HOJE</span>', 2)

S['h3-nail'] = seg('nail', 51, 'Nail designer', 'Mãos ocupadas.', 'Agenda em <span class="red">dia.</span>',
 '<div class="left"><span class="ic">3</span><div class="tx"><span class="a">Atendimentos hoje</span><span class="b">PRÓXIMO LIVRE · 14:30</span></div></div><span class="pill">Agenda</span>', 3)

S['h4-estetica'] = seg('massagem', 20, 'Estética e bem-estar', 'Atendeu.', 'Comissão <span class="red">calculada.</span>',
 '<div class="left"><span class="ic">R$</span><div class="tx"><span class="a">Massagem relaxante</span><span class="b">COMISSÃO DA PROFISSIONAL</span></div></div><span class="t" style="font-size:40px">R$ 72</span>', 4)

S['h5-clinica'] = seg('fisio', 48, 'Clínicas', 'Cada sessão', 'no <span class="red">pacote</span> certo.',
 '<div class="left"><span class="ic">6/10</span><div class="tx"><span class="a">Pacote 10 sessões</span><span class="b">PRÓXIMA · QUI 18:00</span></div></div><div class="dots"><i></i><i></i><i></i><i></i><i></i><i></i><i class="o"></i><i class="o"></i><i class="o"></i><i class="o"></i></div>', 5)

S['h6-cta'] = page('''
<div class="tiles" style="height:420px;grid-template-columns:repeat(4,264px);grid-template-rows:420px">
 <img src="photos/barber.jpg" style="object-position:50% 48%"><img src="photos/nail.jpg" style="object-position:50% 50%">
 <img src="photos/massagem.jpg" style="object-position:50% 20%"><img src="photos/fisio.jpg" style="object-position:50% 38%">
</div>
<div class="wrap" style="top:500px"><div class="label"><span class="dot"></span>Agenda · Caixa · Comissões · Relatórios</div>
<h1 style="font-size:112px"><span class="l">Seja qual for</span><span class="l">o seu <span class="red">negócio.</span></span></h1></div>
<div style="position:absolute;left:80px;top:930px"><div class="cta">Teste grátis por 7 dias</div>
<div class="swipe" style="margin-top:28px">LINK NA BIO · ELIGI.COM.BR</div></div>
''', 6)

QA = """() => {
 const out=[];
 document.querySelectorAll('.l,.label,.a,.b,.ic,.pill,.t,.cta,.swipe,.brand,.page,.dots').forEach(e=>{
  const r=e.getBoundingClientRect(); if(!r.width) return;
  if(r.left<79.5||r.right>1000.5) out.push(['MARGIN',e.textContent.trim().slice(0,25),Math.round(r.left),Math.round(r.right)]);
 });
 const m=document.querySelector('.mini');
 if(m){const c=m.getBoundingClientRect();
  m.querySelectorAll('.a,.b,.ic,.pill,.t,.dots').forEach(e=>{const r=e.getBoundingClientRect(); if(r.left<c.left+47.5||r.right>c.right-47.5) out.push(['CARD',e.textContent.trim().slice(0,25)]);});
  // simetria vertical dentro do card
  const l=m.querySelector('.left').getBoundingClientRect(); const d=Math.abs((l.top-c.top)-(c.bottom-l.bottom)); if(d>2) out.push(['VSYM',d]);
  // espaço entre ícone e texto não pode encostar no item da direita
  const right=m.lastElementChild.getBoundingClientRect(); if(right.left-l.right<32) out.push(['GAP',Math.round(right.left-l.right)]);
 }
 // nenhum texto sobre foto
 const photos=[...document.querySelectorAll('.ph,.tiles')].map(p=>p.getBoundingClientRect());
 document.querySelectorAll('.l,.label,.swipe,.cta').forEach(e=>{const r=e.getBoundingClientRect(); photos.forEach(p=>{ if(r.top<p.bottom && r.bottom>p.top) out.push(['ON_PHOTO',e.textContent.trim().slice(0,25)]);});});
 document.querySelectorAll('.tiles img').forEach(i=>{const r=i.getBoundingClientRect(), t=i.parentElement.getBoundingClientRect(); if(r.bottom>t.bottom+0.5||r.right>t.right+0.5) out.push(['TILE_OVERFLOW',Math.round(r.bottom),Math.round(t.bottom)]);});
 const f=document.querySelector('.foot').getBoundingClientRect();
 document.querySelectorAll('.wrapb,.wrap,.cta').forEach(e=>{const r=e.getBoundingClientRect(); if(r.bottom>f.top-24) out.push(['FOOT',Math.round(r.bottom),Math.round(f.top)]);});
 return out;
}"""

async def main():
    os.makedirs(f'{BASE}/human', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1080,'height':1350}, device_scale_factor=2)
        for name, html in S.items():
            f=f'{BASE}/{name}.html'; open(f,'w').write(html)
            await pg.goto('file://'+f); await pg.wait_for_timeout(450)
            await pg.evaluate("document.fonts.ready.then(()=>{})"); await pg.wait_for_timeout(300)
            qa = await pg.evaluate(QA); print(name, 'OK' if not qa else json.dumps(qa, ensure_ascii=False))
            await pg.screenshot(path=f'{BASE}/human/{name}@2x.png')
            Image.open(f'{BASE}/human/{name}@2x.png').convert('RGB').resize((1080,1350),Image.LANCZOS).save(f'{BASE}/human/eligi-{name}.jpg',quality=93,optimize=True)
        await b.close()
asyncio.run(main())
