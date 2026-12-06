"""
Gera os tamanhos do icone do Meu Suporte Remoto, em marca/icones/. O icone e o do Meu Assistente (decisao do Leandro,
05/12/2026: o mesmo no Meu Suporte e no programa de acesso, sem desenho novo): marca/origem/meu-assistente-1024.png e
meu-assistente-64.png sao copias de resources/build/icon.png e resources/icon.png do Meu Assistente (o de 64 tem o traco
mais grosso, para os tamanhos pequenos). Rodar de novo so quando o icone do Meu Assistente mudar.

    python marca/icone.py
"""

import base64
import io
import os

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIGEM = os.path.join(AQUI, "origem")
SAIDA = os.path.join(AQUI, "icones")


def main():
    os.makedirs(SAIDA, exist_ok=True)
    grande = Image.open(os.path.join(ORIGEM, "meu-assistente-1024.png")).convert("RGBA")
    pequeno = Image.open(os.path.join(ORIGEM, "meu-assistente-64.png")).convert("RGBA")
    assert grande.size == (1024, 1024) and pequeno.size == (64, 64)

    def p(t):
        # ate 64 px vem do desenho de traco grosso; acima, do grande
        base = pequeno if t <= 64 else grande
        return base if base.size == (t, t) else base.resize((t, t), Image.LANCZOS)

    grande.save(os.path.join(SAIDA, "icon-1024.png"))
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
