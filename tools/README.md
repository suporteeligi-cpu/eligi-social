# Eligi Social — kit de produção do Instagram (@eligi.oficial)

Tudo o que é preciso para produzir e publicar as artes do Instagram do Eligi.

## Estrutura do repositório

- `AAAA-MM/<campanha>/` — artes finais publicadas (servidas pelo raw.githubusercontent.com, que o Buffer usa como URL pública).
- `tools/` — este kit (templates, scripts, fontes, logos, banco de fotos).

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `build.py` | CSS base da marca (fontes, cores, label, h1, card, pill, CTA, rodapé). Os outros scripts importam o CSS daqui. |
| `human.py` | Template **humanizado** de carrossel 4:5: foto no topo (1080×760), cartão branco com a tela do Eligi sobre a borda da foto, label + headline embaixo, no fundo claro. Contém o QA (texto nunca sobre a foto). |
| `week2.py` | Produção da **semana**: `feed()` (1080×1350) e `story()` (1080×1920) com foto. Cada peça = foto + `card(ic, a, b, pill)` + label + headline de 2 linhas. QA Regra 45 + zona segura do story. |
| `stitch.py` | Junta os 4 recortes de tela (1150×743) de uma imagem de 1536×1024 gerada no ChatGPT. |
| `fonts/` | Space Grotesk, JetBrains Mono, Inter. |
| `globe_light.png` / `globe_dark.png` | Globo oficial já recortado (usar o light — o padrão é fundo claro). |
| `photos/` | Banco de fotos já usadas (geradas com IA ou do Pexels). Não repetir a mesma foto em semanas seguidas. |

## Render

```bash
cd tools
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 week2.py            # todas as peças
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 week2.py 02b-feed   # uma peça
```

Saída em `week2/eligi-<nome>.jpg` (1×) e `@2x.png`. Qualquer linha que não termine em `OK` é falha de QA: encurtar a copy (nunca reduzir a fonte) e renderizar de novo.

## Regras fixas

- Sempre fundo claro (#F4F4F7). Nunca fundo preto.
- Uma palavra em vermelho (#FE0000) por peça.
- Texto nunca em cima da foto. Toda a escrita fica no fundo sólido ou dentro do cartão branco.
- Rodapé: globo + `@eligi.oficial` à esquerda e `ELIGI.COM.BR` à direita.
- Nomes nos cartões são fictícios (Ricardo, Bruna, Lucas, Studio Aurora).
- Proibido: "envio automático", "disparo automático", "robô"; % de desconto; prometer pagamento/cupom no app Eligi Cliente.
