# Design

O site da GKS é uma **tabela de preços de distribuidor** reescrita como catálogo de sistemas: a folha que o dono de mercado recebe no WhatsApp, com timbre do fornecedor, faixas coloridas por categoria, código, descrição com pontilhado e a coluna "Onde". Recusa a cara de página de SaaS (cartões com ícone, degradê, títulos com rótulo em cima).

## Cores (só três, cada uma com um papel)

| Nome | Valor | Papel |
|---|---|---|
| Tinta | `#14181F` | Texto, fios grossos, cabeçalho da tabela, faixa dos Parceiros, fechamento |
| Tinta 2 | `#48505C` | Texto de apoio, códigos, rótulos |
| Papel | `#FFFFFF` | Fundo |
| Zebra | `#F4F5F1` | Linhas pares da tabela |
| Fio | `#D6D9D2` | Fios finos entre linhas |
| Verde | `#15803D` | Só a faixa do Mercado Ágil |
| Azul | `#0066FF` | Só a faixa do ÁgilCast e a TV de exemplo |
| Amarelo marca-texto | `#FFD60A` | Só a ação de pedido (WhatsApp), a linha sob o mouse, a seleção de texto e o marca-texto do título |

Nenhuma cor nova entra sem um papel novo.

## Letras

- **Archivo Narrow** 500/700, em caixa alta: nome da empresa, faixas, cabeçalhos, botões, códigos, "Onde".
- **Archivo** 400 a 800: título (800, apertado) e texto corrido.
- Números sempre tabulares (`font-variant-numeric: tabular-nums`).
- Fontes servidas do próprio site, em `assets/fonts/`.

## Estrutura

1. Timbre: nome grande em caixa alta à esquerda; ficha à direita (tabela, para quem, preços sob consulta, pedidos). No celular a ficha mostra só a primeira linha.
2. Barra fixa com as seções e o botão amarelo Fazer pedido.
3. Título com o marca-texto que passa uma vez nas últimas palavras.
4. Faixa amarela de pedido pelo WhatsApp.
5. A tabela: cabeçalho Cód. / Descrição / Onde, uma faixa por produto, linhas de 56 px no mínimo, e um "Anexo" com a prova (foto do caixa, TV de exemplo).
6. Condições gerais, Dados do fornecedor (razão social, CNPJ, cidade, contatos) e o fechamento escuro com o pedido.

## Regras

- Bordas retas, sem cantos arredondados nem sombras. Fios de 1 px entre linhas, 2 px em caixas, 6 a 10 px para abrir seções.
- Movimento só com saída exponencial (`cubic-bezier(.16,1,.3,1)`) e respeitando `prefers-reduced-motion`.
- Conteúdo visível sem esperar animação.
- Preços que aparecem são de exemplo e dizem isso na legenda. Nunca preço dos sistemas.
- Imagens só com dados fictícios. Não citar a loja piloto.
- No celular as linhas da tabela empilham (código, descrição, detalhe, "Onde:").
