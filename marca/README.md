# Marca da GKS Soluções Digitais

Logo **"Tela ligada"** (02/12/2026). O G é uma tela, quadrada e de cantos redondos, como a do caixa e a da TV. A
bolinha verde é a luz de ligado: o sistema que não para.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `gks-logo-horizontal.svg` | Site, nota, cartão, assinatura de e-mail |
| `gks-logo-vertical.svg` | Sacola, camiseta, fachada |
| `gks-simbolo.svg` | Só o G, quando o nome já aparece perto |
| `gks-icone.svg` | Foto do WhatsApp, ícone do celular, favicon |
| `gks-adesivo-redondo.svg` | Adesivo (10 cm ou 5 cm) |
| `gks-logo-grafica.pdf` | Para mandar à gráfica: versões, cores e o adesivo em tamanho real |
| `png/` | As mesmas versões em PNG com fundo transparente (2000 px de largura) |

Cada versão tem três cores: a normal (tinta e luz verde), `-preto` (tudo preto, para impressão numa cor só) e
`-branco` (para fundo escuro, com a luz num verde mais claro).

## Cores

| Nome | Cor | Uso |
|---|---|---|
| Tinta | `#0B0D12` | O G e o nome |
| Luz verde | `#16A34A` | A bolinha em fundo claro |
| Luz no escuro | `#22C55E` | A bolinha em fundo escuro |

Fonte do nome: Schibsted Grotesk (a mesma do site), já convertida em desenho nos arquivos, então não precisa
instalar.

## Regras

- Espaço livre em volta do logo: pelo menos duas vezes a altura da bolinha.
- Não esticar, não girar, não trocar a cor da bolinha por outra que não seja verde, branco ou a cor da tinta.
- Menor tamanho: o símbolo com 16 px na tela ou 6 mm impresso.

## Refazer

Os SVG saem de `gerar.py`, que lê a fonte em `assets/fonts/` e converte o texto em desenho (precisa de
`pip install fonttools brotli`):

    python3 marca/gerar.py assets/fonts/schibsted-grotesk-latin.woff2 marca

Os PNG, o favicon e o PDF foram feitos a partir desses SVG pelo Chrome. Para mudar algo, mude o script e gere de
novo, em vez de editar os SVG à mão.
