import math, sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTE = sys.argv[1]; SAIDA = sys.argv[2]
TINTA, LED, LED_ESCURO = "#0B0D12", "#16A34A", "#22C55E"

fontes = {}
def fonte(peso):
    if peso not in fontes:
        f = TTFont(FONTE)
        fontes[peso] = instantiateVariableFont(f, {"wght": peso})
    return fontes[peso]

def texto(s, tam, peso, x, y, espaco=0.0, cor=TINTA):
    """Desenha o texto como caminho, com a linha de base em y; devolve (svg, largura)."""
    f = fonte(peso); upm = f["head"].unitsPerEm; gs = f.getGlyphSet(); cmap = f.getBestCmap()
    esc = tam / upm; partes = []; cx = x
    for i, ch in enumerate(s):
        nome = cmap[ord(ch)]
        pen = SVGPathPen(gs, ntos=NUM)
        gs[nome].draw(TransformPen(pen, (esc, 0, 0, -esc, cx, y)))
        d = pen.getCommands()
        if d: partes.append(d)
        cx += gs[nome].width * esc + (espaco * tam if i < len(s) - 1 else 0)
    return f'<path fill="{cor}" d="{" ".join(partes)}"/>', cx - x

def larg(s, tam, peso, espaco=0.0):
    return texto(s, tam, peso, 0, 0, espaco)[1]

def cap(peso):
    f = fonte(peso); return f["OS/2"].sCapHeight / f["head"].unitsPerEm

NUM = lambda v: (f"{v:.2f}".rstrip("0").rstrip(".") or "0")
G = "M52 21A9 9 0 0 0 43 12H21a9 9 0 0 0-9 9v22a9 9 0 0 0 9 9h22a9 9 0 0 0 9-9v-3H36"
def simbolo(tinta, led, x=0, y=0, tam=64):
    e = tam / 64
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({e:.4f})">'
            f'<path d="{G}" fill="none" stroke="{tinta}" stroke-width="8"/>'
            f'<circle cx="53" cy="28.5" r="4.6" fill="{led}"/></g>')

def svg(w, h, corpo, vb=None, fundo=None):
    vb = vb or f"0 0 {w:.2f} {h:.2f}"
    f = f'<rect x="{vb.split()[0]}" y="{vb.split()[1]}" width="100%" height="100%" fill="{fundo}"/>' if fundo else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w:.0f}" height="{h:.0f}">'
            f'<title>GKS Soluções Digitais</title>{f}{corpo}</svg>\n')

def grava(nome, conteudo):
    open(os.path.join(SAIDA, nome), "w").write(conteudo)

VARIANTES = {"": (TINTA, LED), "-preto": (TINTA, TINTA), "-branco": ("#FFFFFF", LED_ESCURO)}

# Símbolo sozinho: o desenho vai de 8 a 57,6 na largura e de 8 a 56 na altura
for suf, (t, l) in VARIANTES.items():
    grava(f"gks-simbolo{suf}.svg", svg(496, 480, simbolo(t, l), vb="8 8 49.6 48"))

# Deitado: símbolo de 76 e o texto ao lado
def horizontal(t, l):
    S = 76; m = 8 * S / 64           # margem do desenho dentro do símbolo
    x0 = S - m + 16 - m              # texto começa 16 depois do fim do desenho (o desenho começa em 0)
    c1 = cap(700) * 46; c2 = cap(500) * 17; vao = 10
    bloco = c1 + vao + c2; topo = (S - 2 * m - bloco) / 2
    b1 = topo + c1; b2 = b1 + vao + c2
    p1, w1 = texto("GKS", 46, 700, x0, b1, -0.03, t)
    p2, w2 = texto("Soluções Digitais", 17, 500, x0, b2, 0.01, t)
    W = x0 + max(w1, w2); H = max(S - 2 * m, b2 + 17 * 0.25)
    return svg(W * 4, H * 4, simbolo(t, l, -m, -m, S) + p1 + p2, vb=f"0 0 {W:.2f} {H:.2f}")
for suf, (t, l) in VARIANTES.items():
    grava(f"gks-logo-horizontal{suf}.svg", horizontal(t, l))

# Em pé: símbolo em cima, texto centrado embaixo
def vertical(t, l):
    S = 120; m = 8 * S / 64; dw = 49.6 * S / 64; dh = 48 * S / 64
    w1 = larg("GKS", 40, 700, -0.03); w2 = larg("Soluções Digitais", 15, 500, 0.01)
    W = max(dw, w1, w2)
    c1 = cap(700) * 40; c2 = cap(500) * 15
    b1 = dh + 22 + c1; b2 = b1 + 10 + c2; H = b2 + 15 * 0.25   # espaço para o rabo do ç
    p1, _ = texto("GKS", 40, 700, (W - w1) / 2, b1, -0.03, t)
    p2, _ = texto("Soluções Digitais", 15, 500, (W - w2) / 2, b2, 0.01, t)
    return svg(W * 4, H * 4, simbolo(t, l, (W - dw) / 2 - m, -m, S) + p1 + p2, vb=f"0 0 {W:.2f} {H:.2f}")
for suf, (t, l) in VARIANTES.items():
    grava(f"gks-logo-vertical{suf}.svg", vertical(t, l))

# Ícone (favicon, WhatsApp, celular)
ICONE = ('<rect width="64" height="64" rx="15" fill="#0B0D12"/><g transform="translate(9 9) scale(.72)">'
         f'<path d="{G}" fill="none" stroke="#fff" stroke-width="10"/><circle cx="53" cy="28" r="6" fill="{LED_ESCURO}"/></g>')
grava("gks-icone.svg", svg(512, 512, ICONE, vb="0 0 64 64"))

# Adesivo redondo: texto em arco em cima e embaixo
def arco(s, tam, peso, raio, cx, cy, embaixo, espaco=0.19, cor="#fff"):
    f = fonte(peso); upm = f["head"].unitsPerEm; gs = f.getGlyphSet(); cmap = f.getBestCmap(); esc = tam / upm
    avancos = [gs[cmap[ord(c)]].width * esc + espaco * tam for c in s]
    total = sum(avancos) - espaco * tam
    ang = total / raio; a = (math.pi / 2 + ang / 2) if not embaixo else (-math.pi / 2 - ang / 2)
    # em cima anda no sentido do relógio (ângulo diminui); embaixo, ao contrário
    partes = []; pos = 0
    for c, av in zip(s, avancos):
        nome = cmap[ord(c)]; meio = pos + gs[nome].width * esc / 2
        if not embaixo:
            t = math.pi / 2 + ang / 2 - meio / raio
            px, py = cx + raio * math.cos(t), cy - raio * math.sin(t); rot = math.pi / 2 - t
        else:
            t = -math.pi / 2 - ang / 2 + meio / raio
            px, py = cx + raio * math.cos(t), cy - raio * math.sin(t); rot = -math.pi / 2 - t
        co, si = math.cos(rot), math.sin(rot); hw = gs[nome].width * esc / 2
        # glifo com o meio da base em (px,py), girado
        mat = (esc * co, esc * si, esc * si, -esc * co, px - hw * co, py - hw * si)
        pen = SVGPathPen(gs, ntos=NUM); gs[nome].draw(TransformPen(pen, mat)); d = pen.getCommands()
        if d: partes.append(d)
        pos += av
    return f'<path fill="{cor}" d="{" ".join(partes)}"/>'
cx = cy = 122
adesivo = (f'<circle cx="122" cy="122" r="122" fill="{TINTA}"/>'
           + arco("GKS SOLUÇÕES DIGITAIS", 16, 600, 98, cx, cy, False)
           + arco("O SISTEMA QUE NÃO PARA", 16, 600, 109, cx, cy, True, espaco=0.14)
           + f'<circle cx="18" cy="122" r="3.5" fill="{LED_ESCURO}"/><circle cx="226" cy="122" r="3.5" fill="{LED_ESCURO}"/>'
           + simbolo("#fff", LED_ESCURO, 72, 72, 100))
grava("gks-adesivo-redondo.svg", svg(976, 976, adesivo, vb="0 0 244 244"))
print("ok")
