# Eligi Software House — identidade e kit de produção

Perfil de Instagram da Eligi como **software house** (sistemas web e apps sob medida para empresas).
É separado do **Eligi App** (@eligi.oficial). O Eligi App continua **só light**, sem nenhuma mudança.

## Identidade (variação exclusiva da Software House)

- **Alterna dark e light** no feed (ex.: dark · light · dark), para dar ritmo ao grid.
- **Linguagem de app de desenvolvedor** (GitHub, Vercel, Linear): grid fino, glow vermelho difuso, piso em perspectiva, terminal, hashes de commit, borda holográfica nos cartões.
- **Dark:** fundo #07070B, texto #F4F4F5, cinzas #A1A1AA / #71717A / #52525B, glow rgba(254,0,0,.26), cartão de vidro com borda branca 12% e reflexo superior.
- **Holograma:** só na borda dos cartões (conic-gradient branco → vermelho). Nunca no logo.
- **Light:** igual ao padrão Eligi (#F4F4F7, cartão branco).
- **Vermelho #FE0000 em uma palavra só** por peça (o glow e o ponto da label não contam como texto).
- **Logo:** sempre o logo escrito "eligi" (minúsculas, Space Grotesk Bold, globo oficial no lugar do pingo do segundo i, 1,5× o pingo). `wordmark.svg` para fundo claro, `wordmark-dark.svg` para fundo escuro. Sem efeitos no logo.
- **Foto de perfil:** logo escrito branco sobre #07070B com glow vermelho suave.
- **Rodapé:** logo escrito à esquerda, `SOFTWARE HOUSE` em mono à direita.
- **Tom:** fala com dono de empresa, não com programador. Termos de dev são só textura visual (terminal, hash); a copy é em português simples.
- **Portfólio:** clientes só aparecem com nome se autorizarem. Sem autorização, só telas sem nome.

## Kit (`tools/`)

- `wordmark.py <globo.png> <cor> <saida.svg>` — gera o logo escrito.
- `sh.py` — posts 4:5 da Software House. `page(body, dark=True)` liga o tema escuro (glow, grid, piso, cartão de vidro). Classes: `.holo` (borda holográfica), `.term-h` + `.tl` (terminal), `.step` + `.hash` (linha do tempo estilo commit).
- Render: `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 sh.py` — QA Regra 45 precisa dar OK em todas.

## Lançamento (`lancamento/`)

3 posts para fixar no topo do perfil + foto de perfil:
1. Seu processo vira **sistema.** (dark, terminal)
2. Do zero ao **app** na loja. (light, serviços)
3. Do papo ao **sistema.** (dark, etapas + CTA "Conte seu projeto")
