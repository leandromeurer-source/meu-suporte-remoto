"""
Desenha o icone do Meu Suporte e do Meu Suporte Remoto (o robo com fone, no azul e cobre do Meu Assistente) e gera
todos os tamanhos que o RustDesk usa no Windows, em marca/icones/. Escolha do Leandro (06/12/2026): o robo com fone
separa o suporte do Meu Assistente (o balao com o cursor). Rodar de novo so quando o desenho mudar.

    python marca/icone.py
"""

import base64
import io
import os

from PIL import Image, ImageDraw

AZUL = (30, 82, 133, 255)
BRANCO = (255, 255, 255, 255)
COBRE = (217, 154, 94, 255)

N = 1024
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "icones")


def desenhar(n=N):
    s = 4  # desenha grande e reduz: borda lisa
    g = n * s
    im = Image.new("RGBA", (g, g), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = g / 200  # quadro de 200 x 200

    def q(*v):
        return [x * u for x in v]

    d.rounded_rectangle([0, 0, g - 1, g - 1], radius=44 * u, fill=AZUL)
    # a antena
    d.line([(100 * u, 42 * u), (100 * u, 58 * u)], fill=BRANCO, width=int(6 * u))
    d.ellipse(q(92, 30, 108, 46), fill=COBRE)
    # a cabeca, o visor, os olhos e o sorriso
    d.rounded_rectangle(q(50, 58, 150, 150), radius=24 * u, fill=BRANCO)
    d.rounded_rectangle(q(62, 76, 138, 128), radius=16 * u, fill=AZUL)
    d.ellipse(q(78, 90, 94, 106), fill=BRANCO)
    d.ellipse(q(106, 90, 122, 106), fill=BRANCO)
    d.arc(q(86, 98, 114, 120), start=20, end=160, fill=BRANCO, width=int(4 * u))
    # o fone: o arco por cima da cabeca, as conchas e o microfone ate a boca
    d.arc(q(36, 26, 164, 154), start=200, end=340, fill=COBRE, width=int(9 * u))
    d.rounded_rectangle(q(30, 82, 54, 124), radius=9 * u, fill=COBRE)
    d.rounded_rectangle(q(146, 82, 170, 124), radius=9 * u, fill=COBRE)
    d.line([(158 * u, 124 * u), (158 * u, 140 * u), (124 * u, 150 * u)], fill=COBRE, width=int(6 * u), joint="curve")
    d.ellipse(q(114, 143, 128, 157), fill=COBRE)
    return im.resize((n, n), Image.LANCZOS)


def main():
    os.makedirs(SAIDA, exist_ok=True)
    grande = desenhar()
    grande.save(os.path.join(SAIDA, "icon-1024.png"))

    def p(t):
        return grande.resize((t, t), Image.LANCZOS)

    p(256).save(os.path.join(SAIDA, "icon.png"))
    for t, nome in ((32, "32x32.png"), (64, "64x64.png"), (128, "128x128.png"), (256, "128x128@2x.png"), (48, "icon-48.png")):
        p(t).save(os.path.join(SAIDA, nome))
    tamanhos = (256, 128, 96, 64, 48, 40, 32, 24, 20, 16)
    p(256).save(os.path.join(SAIDA, "icon.ico"), sizes=[(t, t) for t in tamanhos], append_images=[p(t) for t in tamanhos[1:]])
    p(32).save(os.path.join(SAIDA, "tray-icon.ico"), sizes=[(32, 32), (16, 16)], append_images=[p(16)])
    # o icon.svg da tela (o Flutter mostra o svg): o png de 256 dentro de um svg
    buf = io.BytesIO()
    p(256).save(buf, "PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    with open(os.path.join(SAIDA, "icon.svg"), "w", encoding="ascii", newline="\n") as f:
        f.write(
            '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="256" height="256"'
            f' viewBox="0 0 256 256"><image width="256" height="256" xlink:href="data:image/png;base64,{b64}"/></svg>\n'
        )
    print("icones em", SAIDA)


if __name__ == "__main__":
    main()
