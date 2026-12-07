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

def feed(photo, label, l1, l2, crd, y=50):
    return page(f'''<img class="ph" src="photos/{photo}.jpg" style="object-position:50% {y}%">
<div class="mini">{crd}</div>
<div class="wrapb"><div class="label"><span class="dot"></span>{label}</div><h1><span class="l">{l1}</span><span class="l">{l2}</span></h1></div>''', 1350)

def story(photo, px, label, l1, l2, crd, y=50):
    return page(f'''<img class="ph" src="photos/{photo}.jpg" style="height:1000px;object-position:{px}% {y}%">
<div class="mini" style="top:880px">{crd}</div>
<div class="wrapb" style="top:1150px"><div class="label"><span class="dot"></span>{label}</div><h1><span class="l">{l1}</span><span class="l">{l2}</span></h1></div>''', 1920, 'bottom:340px')

R = lambda: pill('RESPONDER', True)
P = {}
# ---- SEG 07 · Mensagem pronta no WhatsApp
P['07a-story'] = story('w3-mensagem', 40, 'Pergunta do dia', 'Quantas mensagens', 'manda <span class="red">por dia?</span>', card('?', 'Responde esse story', 'CONTA AÍ', R()))
P['07b-story'] = story('w3-mensagem', 40, 'Mensagem pronta', 'Sem digitar', 'tudo de <span class="red">novo.</span>', card('1', 'Toque no agendamento', 'A MENSAGEM JÁ VEM ESCRITA', pill('ENVIAR', True)))
P['07c-feed'] = feed('w3-mensagem', 'Agenda › Mensagem pronta', 'Confirmação em', '<span class="red">1 toque.</span>', card('✓', 'Mensagem pronta', 'NOME · HORÁRIO · ENDEREÇO', pill('WhatsApp')))
# ---- TER 08 · Estoque
P['08a-story'] = story('w3-estoque', 42, 'Pergunta do dia', 'Já faltou produto', 'no meio do <span class="red">dia?</span>', card('?', 'Responde esse story', 'SIM OU NUNCA', R()))
P['08b-story'] = story('w3-estoque', 42, 'Estoque', 'Conferiu no', '<span class="red">celular.</span>', card('12', 'Coloração 7.0', 'EM ESTOQUE AGORA', pill('OK', True)))
P['08c-feed'] = feed('w3-estoque', 'Estoque', 'Produto contado,', 'nada <span class="red">some.</span>', card('12', 'Coloração 7.0', 'EM ESTOQUE', pill('Estoque')))
# ---- QUA 09 · Pacotes e assinaturas
P['09a-story'] = story('w3-pacote', 50, 'Pergunta do dia', 'Você já vende', '<span class="red">pacote?</span>', card('?', 'Responde esse story', 'SIM OU AINDA NÃO', R()), y=28)
P['09b-feed'] = feed('w3-pacote', 'Pacotes e assinaturas', 'Cliente fiel,', 'caixa <span class="red">previsível.</span>', card('2/4', 'Pacote 4 cortes', 'RESTAM 2 SESSÕES', pill('ATIVO', True)), y=22)
P['09c-story'] = story('w3-pacote', 50, 'Pacotes', 'Cada sessão', '<span class="red">contada.</span>', card('2', 'Sessões restantes', 'NA FICHA DO CLIENTE', pill('Pacote')), y=28)
# ---- QUI 10 · Gi
P['10a-story'] = story('w3-gi', 45, 'Pergunta do dia', 'Já se perdeu em', 'algum <span class="red">menu?</span>', card('?', 'Responde esse story', 'SIM OU NUNCA', R()))
P['10b-feed'] = feed('w3-gi', 'Gi · Assistente do painel', 'Dúvida no sistema?', 'A Gi te <span class="red">leva.</span>', card('Gi', 'Como fechar o caixa?', 'PASSO A PASSO · IR PARA A TELA', pill('ABRIR', True)))
P['10c-story'] = story('w3-gi', 45, 'Gi', 'Não resolveu?', 'Suporte <span class="red">humano.</span>', card('?', 'Falar com o suporte', 'MENSAGEM PRONTA NO WHATSAPP', pill('CHAMAR')))
# ---- SEX 11 · Relatórios
P['11a-story'] = story('w3-relatorio', 58, 'Pergunta do dia', 'Quem mais faturou', 'em <span class="red">novembro?</span>', card('?', 'Responde esse story', 'VOCÊ SABE DE CABEÇA?', R()))
P['11b-feed'] = feed('w3-relatorio', 'Relatórios', 'O mês inteiro', 'em <span class="red">1 tela.</span>', card('R$', 'Novembro fechado', 'POR PROFISSIONAL · POR SERVIÇO', pill('Relatório')))
P['11c-story'] = story('w3-relatorio', 58, 'Relatórios', 'Decida com', '<span class="red">número.</span>', card('1º', 'Serviço mais vendido', 'POR MÊS E POR PROFISSIONAL', pill('Relatório')))
# ---- SÁB 12 · Permissões
P['12a-story'] = story('w3-equipe', 50, 'Pergunta do dia', 'Sua equipe vê', 'o seu <span class="red">caixa?</span>', card('?', 'Responde esse story', 'SIM OU NÃO', R()))
P['12b-story'] = story('w3-equipe', 50, 'Permissões', 'Profissional vê', 'a própria <span class="red">agenda.</span>', card('B', 'Bruna', 'SÓ A AGENDA DELA', pill('Profissional')))
P['12c-feed'] = feed('w3-equipe', 'Equipe › Permissões', 'Cada um vê', 'só o <span class="red">seu.</span>', card('3', 'Perfis de acesso', 'DONO · GERENTE · PROFISSIONAL', pill('Equipe')))
# ---- DOM 13 · Plano Autônomo
P['13a-story'] = story('w3-autonoma', 50, 'Domingo', 'Você atende', '<span class="red">sozinha?</span>', card('?', 'Responde esse story', 'SIM OU TENHO EQUIPE', R()))
P['13b-story'] = story('w3-autonoma', 50, 'Plano Autônomo', 'Agenda, link', 'e <span class="red">caixa.</span>', card('1', 'Profissional', 'TUDO NUM APP SÓ', pill('Autônomo')))
P['13c-feed'] = feed('w3-autonoma', 'Plano Autônomo', 'Feito pra quem', 'atende <span class="red">sozinha.</span>', card('15:00', 'Ana · Alongamento', 'MARCADO PELO LINK', pill('HOJE', True)))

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
            f=f'{BASE}/w3-{name}.html'; open(f,'w').write(html)
            await pg.goto('file://'+f); await pg.wait_for_timeout(450)
            await pg.evaluate("document.fonts.ready.then(()=>{})"); await pg.wait_for_timeout(300)
            qa = await pg.evaluate(QA2, h); print(name, 'OK' if not qa else json.dumps(qa, ensure_ascii=False))
            await pg.screenshot(path=f'{BASE}/week3/{name}@2x.png')
            Image.open(f'{BASE}/week3/{name}@2x.png').convert('RGB').resize((1080,h),Image.LANCZOS).save(f'{BASE}/week3/eligi-{name}.jpg',quality=93,optimize=True)
            await pg.close()
        await b.close()
asyncio.run(main(sys.argv[1:]))
