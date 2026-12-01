import asyncio, json, os, re, sys
from playwright.async_api import async_playwright
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r'CSS = """(.*?)"""', open(f'{BASE}/build.py').read(), re.S).group(1)
EXTRA = re.search(r'EXTRA = """(.*?)"""', open(f'{BASE}/human.py').read(), re.S).group(1)
FOOT = '<div class="foot" style="{st}"><div class="brand"><img src="globe_light.png">@eligi.oficial</div><div class="page">ELIGI.COM.BR</div></div>'

def page(body, h, foot_style=''):
    css = CSS.replace('width:1080px;height:1350px', f'width:1080px;height:{h}px') + EXTRA
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="glow"></div>{body}{FOOT.format(st=foot_style)}</body></html>'

def card(ic, a, b, right):
    return f'<div class="left"><span class="ic">{ic}</span><div class="tx"><span class="a">{a}</span><span class="b">{b}</span></div></div>{right}'

def pill(t, on=False):
    return f'<span class="pill{" on" if on else ""}">{t}</span>'

def feed(photo, label, l1, l2, crd):
    return page(f'''<img class="ph" src="photos/{photo}.jpg" style="object-position:50% 50%">
<div class="mini">{crd}</div>
<div class="wrapb"><div class="label"><span class="dot"></span>{label}</div><h1><span class="l">{l1}</span><span class="l">{l2}</span></h1></div>''', 1350)

def story(photo, px, label, l1, l2, crd):
    return page(f'''<img class="ph" src="photos/{photo}.jpg" style="height:1000px;object-position:{px}% 50%">
<div class="mini" style="top:880px">{crd}</div>
<div class="wrapb" style="top:1150px"><div class="label"><span class="dot"></span>{label}</div><h1><span class="l">{l1}</span><span class="l">{l2}</span></h1></div>''', 1920, 'bottom:340px')

R = lambda: pill('RESPONDER', True)
P = {}
# ---- TER 01 · Comparar
P['01a-story'] = story('ai-comparar', 50, 'Pergunta do dia', 'Você sabe quem', 'mais <span class="red">atendeu?</span>', card('?', 'Responde esse story', 'SIM OU NÃO', R()))
P['01b-story'] = story('ai-comparar', 50, 'Comissões › Comparar', 'Feedback com', '<span class="red">números.</span>', card('PDF', 'PDF individual', 'SÓ A PESSOA E A MÉDIA', pill('SÓ O DONO')))
P['01c-feed'] = feed('ai-comparar', 'Comissões › Comparar', 'Sua equipe,', 'lado a <span class="red">lado.</span>', card('70', 'Média da equipe', 'RICARDO 86 · BRUNA 71', pill('Comparar')))
# ---- QUA 02 · Modo Dezembro
P['02a-story'] = story('ai-modo-dezembro', 62, 'Pergunta do dia', 'Vai atender até', 'mais <span class="red">tarde?</span>', card('?', 'Responde esse story', 'CONTA O HORÁRIO', R()))
P['02b-feed'] = feed('ai-modo-dezembro', 'Novo · Modo Dezembro', 'Dezembro lotou?', 'A agenda vira <span class="red">fila.</span>', card('21:00', 'Próximo horário', 'LOGO APÓS O ÚLTIMO', pill('FILA', True)))
P['02c-story'] = story('ai-modo-dezembro', 62, 'Modo Dezembro', 'Ative em', '<span class="red">3</span> passos.', card('3', 'Configurações', 'PERÍODO · HORÁRIO · EQUIPE', pill('ATIVAR', True)))
# ---- QUI 03 · Férias
P['03a-story'] = story('ai-ferias', 34, 'Pergunta do dia', 'Sua equipe já', 'marcou as <span class="red">férias?</span>', card('?', 'Responde esse story', 'SIM OU AINDA NÃO', R()))
P['03b-feed'] = feed('ai-ferias', 'Equipe › Férias', 'Férias sem', '<span class="red">furo</span> na agenda.', card('B', 'Bruna', 'DE FÉRIAS ATÉ 15/01', pill('FÉRIAS')))
P['03c-story'] = story('ai-ferias', 34, 'Equipe › Férias', 'Cliente marcado?', 'O Eligi <span class="red">avisa.</span>', card('!', 'Remarque antes de salvar', 'NINGUÉM FICA NA MÃO', pill('AVISO')))
# ---- SEX 04 · Caixa
P['04a-story'] = story('ai-caixa', 81, 'Pergunta do dia', 'Quanto tempo leva', 'fechar o <span class="red">caixa?</span>', card('?', 'Responde esse story', 'CONTA EM MINUTOS', R()))
P['04b-feed'] = feed('ai-caixa', 'Caixa e relatórios', 'Fechou o dia.', 'Sem <span class="red">planilha.</span>', card('R$', 'Caixa do dia', 'VENDAS · COMISSÕES', pill('FECHADO', True)))
P['04c-story'] = story('ai-caixa', 81, 'Caixa e relatórios', 'Sexta à noite.', 'Caixa <span class="red">fechado.</span>', card('R$', 'Relatório do dia', 'TUDO NUM SÓ LUGAR', pill('PRONTO', True)))
# ---- SÁB 05 · Agenda cheia
P['05a-story'] = story('ai-sabado', 34, 'Pergunta do dia', 'Seu sábado já', 'está <span class="red">lotado?</span>', card('?', 'Responde esse story', 'SIM OU AINDA NÃO', R()))
P['05b-story'] = story('ai-sabado', 34, 'Link de agendamento', 'O cliente marca.', 'Você <span class="red">atende.</span>', card('15:40', 'Marcado pelo link', 'O CLIENTE ESCOLHE O HORÁRIO', pill('HOJE', True)))
P['05c-feed'] = feed('ai-sabado', 'Agenda', 'Sábado lotado.', 'Zero <span class="red">confusão.</span>', card('12', 'Atendimentos hoje', 'CADA UM NO SEU HORÁRIO', pill('Agenda')))
# ---- DOM 06 · App Eligi Cliente
P['06a-story'] = story('ai-app', 34, 'Domingo', 'Semana nova,', 'agenda <span class="red">em dia.</span>', card('3', 'Checklist da semana', 'AGENDA · EQUIPE · CAIXA', pill('CONFERIR')))
P['06b-story'] = story('ai-app', 34, 'Hoje às 19h30', 'Novidade', 'no <span class="red">feed.</span>', card('App', 'App Eligi Cliente', 'APP STORE · GOOGLE PLAY', pill('DISPONÍVEL', True)))
P['06c-feed'] = feed('ai-app', 'App Eligi Cliente', 'Seu cliente', 'agenda pelo <span class="red">app.</span>', card('15:00', 'Studio Aurora', 'PRÓXIMO HORÁRIO', pill('CONFIRMADO', True)))

QA = re.search(r'QA = """(.*?)"""', open(f'{BASE}/human.py').read(), re.S).group(1)
QA2 = """(H) => { const base = (%s)(); const out=[...base];
 if (H===1920) document.querySelectorAll('.l,.label,.a,.b,.pill,.brand').forEach(e=>{const r=e.getBoundingClientRect(); if(r.bottom>1920-320) out.push(['SAFE_BOTTOM',e.textContent.trim().slice(0,20),Math.round(r.bottom)]);});
 return out; }""" % QA

async def main(only):
    os.makedirs(f'{BASE}/week2', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in P.items():
            if only and name not in only: continue
            h = 1920 if 'story' in name else 1350
            pg = await b.new_page(viewport={'width':1080,'height':h}, device_scale_factor=2)
            f=f'{BASE}/w2-{name}.html'; open(f,'w').write(html)
            await pg.goto('file://'+f); await pg.wait_for_timeout(450)
            await pg.evaluate("document.fonts.ready.then(()=>{})"); await pg.wait_for_timeout(300)
            qa = await pg.evaluate(QA2, h); print(name, 'OK' if not qa else json.dumps(qa, ensure_ascii=False))
            await pg.screenshot(path=f'{BASE}/week2/{name}@2x.png')
            Image.open(f'{BASE}/week2/{name}@2x.png').convert('RGB').resize((1080,h),Image.LANCZOS).save(f'{BASE}/week2/eligi-{name}.jpg',quality=93,optimize=True)
            await pg.close()
        await b.close()
asyncio.run(main(sys.argv[1:]))
