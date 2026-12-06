"""
Desenha o icone do Meu Suporte Remoto (a tela do computador com o fone do suporte, no azul e cobre do Meu Assistente) e
gera todos os tamanhos que o RustDesk usa no Windows, em marca/icones/. Rodar de novo so quando o desenho mudar.

    python marca/icone.py
"""

import base64
import io
import os

from PIL import Image, ImageDraw

AZUL = (30, 82, 133, 255)
BRANCO = (255, 255, 255, 255)
COBRE = (217, 154, 94, 255)
AZUL_TELA = (42, 104, 166, 255)

N = 1024
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "icones")


def desenhar(n=N):
    s = 4  # desenha grande e reduz: borda lisa
    g = n * s
    im = Image.new("RGBA", (g, g), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = g / 200  # quadro de 200 x 200
    d.rounded_rectangle([0, 0, g - 1, g - 1], radius=44 * u, fill=AZUL)
    # a tela
    d.rounded_rectangle([34 * u, 58 * u, 166 * u, 140 * u], radius=10 * u, fill=BRANCO)
    d.rounded_rectangle([44 * u, 68 * u, 156 * u, 130 * u], radius=5 * u, fill=AZUL_TELA)
    # o pe
    d.polygon([(88 * u, 140 * u), (112 * u, 140 * u), (118 * u, 160 * u), (82 * u, 160 * u)], fill=BRANCO)
    d.rounded_rectangle([66 * u, 156 * u, 134 * u, 166 * u], radius=5 * u, fill=BRANCO)
    # o fone: o arco por cima da tela e as duas conchas
    esp = 9 * u
    d.arc([46 * u, 22 * u, 154 * u, 130 * u], start=200, end=340, fill=COBRE, width=int(esp))
    d.rounded_rectangle([40 * u, 72 * u, 60 * u, 108 * u], radius=7 * u, fill=COBRE)
    d.rounded_rectangle([140 * u, 72 * u, 160 * u, 108 * u], radius=7 * u, fill=COBRE)
    # o microfone ate a boca
    d.line([(150 * u, 108 * u), (150 * u, 116 * u), (122 * u, 120 * u)], fill=COBRE, width=int(5 * u), joint="curve")
    d.ellipse([114 * u, 114 * u, 126 * u, 126 * u], fill=COBRE)
    return im.resize((n, n), Image.LANCZOS)


def main():
    os.makedirs(SAIDA, exist_ok=True)
    grande = desenhar()
    grande.save(os.path.join(SAIDA, "icon-1024.png"))
    p = lambda t: grande.resize((t, t), Image.LANCZOS)  # noqa: E731
    p(256).save(os.path.join(SAIDA, "icon.png"))
    for t, nome in ((32, "32x32.png"), (64, "64x64.png"), (128, "128x128.png"), (256, "128x128@2x.png"), (48, "icon-48.png")):
        p(t).save(os.path.join(SAIDA, nome))
    tamanhos = [(t, t) for t in (256, 128, 96, 64, 48, 40, 32, 24, 20, 16)]
    p(256).save(os.path.join(SAIDA, "icon.ico"), sizes=tamanhos)
    p(32).save(os.path.join(SAIDA, "tray-icon.ico"), sizes=[(32, 32), (16, 16)])
    # o icon.svg da tela (o Flutter mostra o svg): o png de 256 dentro de um svg
    buf = io.BytesIO()
    p(256).save(buf, "PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    with open(os.path.join(SAIDA, "icon.svg"), "w", encoding="ascii") as f:
        f.write(
            '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="256" height="256"'
            f' viewBox="0 0 256 256"><image width="256" height="256" xlink:href="data:image/png;base64,{b64}"/></svg>\n'
        )
    print("icones em", SAIDA)


if __name__ == "__main__":
    main()
