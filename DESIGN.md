# Design

Site sóbrio de empresa de software (02/12/2026). Substituiu a primeira tentativa, a "tabela de distribuidor", que o usuário recusou: parecia fantasia e não parecia empresa de software.

A empresa é só tinta e papel; cada produto traz a sua cor apenas dentro da sua parte. As telas reais do caixa, com dados de exemplo, são a prova e carregam a página.

## Cores

| Nome | Valor | Uso |
|---|---|---|
| Fundo | `#FFFFFF` | Página |
| Fundo 2 | `#F6F6F4` | Quadro dos dados da empresa |
| Tinta | `#0B0D12` | Texto, botão principal, bloco final escuro |
| Tinta 2 | `#4A4F59` | Texto de apoio |
| Tinta 3 | `#6B707A` | Legendas, rótulos, a segunda parte do título |
| Fio | `#E6E6E2` | Linhas finas |
| Verde | `#15803D` (claro `#EEF6F0`) | Só o Mercado Ágil |
| Azul | `#0066FF` → `#00C2FF` (claro `#EEF4FF`) | Só o ÁgilCast; o degradê só no símbolo de play |
| Luz verde | `#16A34A` | Só a bolinha do logo da empresa |

## Letras

- **Schibsted Grotesk** 400 a 700, guardada no site (`assets/fonts/`). Títulos em 600 com o espaço entre letras um pouco apertado (-0,03em).
- Não usar `tabular-nums` nesta fonte: ela alarga a vírgula e o ponto.
- A Geist foi tentada e trocada: é uma das fontes que mais aparecem em sites feitos por IA.

## Peças

- Logo "Tela ligada" no alto: o G em forma de tela com a luz verde de ligado, em SVG dentro da página, e o nome em texto ao lado. Arquivos e regras em `marca/README.md`.
- Botões de 46 px, cantos de 10 px: o principal preto, o secundário com borda.
- Fotos em moldura com cantos de 14 px e uma sombra suave; nunca borda e sombra juntas.
- Cada produto: texto com a lista (marcas de visto desenhadas em SVG na cor do produto) e a imagem num painel na cor clara do produto.
- "Como trabalhamos" com passos numerados, porque a ordem importa.
- Sem rótulo pequeno em cima dos títulos, sem grade de cartões com ícone, sem texto em degradê.

## Movimento

A ideia vem do logo: **as telas ligam** (02/12/2026). Nada de seção que sobe e aparece ao rolar, e nada de parallax.

- **Abertura (o momento principal):** a luz do logo acende, a foto do caixa assenta e liga, e depois liga a TV. Cerca de 1,6 segundo, só em CSS.
- **TVs de exemplo:** a programação troca sozinha a cada 4,5 segundos (um quadro empurra o outro, 600 ms), só com a TV na tela e a aba aberta. Há botão de pausa, e os botões dos setores escolhem a programação e param a troca.
- **Ao aparecer, uma vez só:** a foto do menu e a TV ligam, os vistos da lista se desenham, os passos se preenchem na ordem (a ordem importa) e, no bloco final, o G se desenha e a luz acende.
- **Menu:** um traço marca a seção em que a pessoa está.
- Sem script tudo aparece pronto: a classe `anima` só entra com `IntersectionObserver`. Com `prefers-reduced-motion`, nada se move nem troca sozinho, e a troca pelos botões vira uma passagem curta de opacidade.

## Conteúdo

- Preços e números que aparecem são de exemplo e dizem isso.
- Só imagens com dados fictícios ("Mercadinho Exemplo"). Não citar a loja piloto.
- Nunca preço dos sistemas. Endereço só "Belo Horizonte, MG".
