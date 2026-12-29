# Ícone

O ícone do Meu Suporte e do Meu Suporte Remoto é o robô com fone, no azul e cobre do Grupo (escolha do Leandro,
06/12/2026). Ele é desenhado por `marca/icone.py`, que gera em `marca/icones/` todos os tamanhos que o RustDesk usa no
Windows; os arquivos ficam no git e a compilação os copia.

## Partes

- `icone-reproduz`: rodar o `icone.py` gera, byte a byte, os 10 arquivos de `marca/icones/`.
- `icone-no-programa`: a compilação copia o `icon-48.png` (com o nome `icon.png`) e o `icon.ico` para `data/flutter_assets/assets/` (barra de título, janela do aceite e bandeja).

## Como chegar (quem usa)

- `python marca/icone.py` na raiz do repositório (regrava `marca/icones/`).
- No Actions, o passo "O nome e o icone no programa pronto" do job `windows`.

## Acionando com o terminal

Antes: `python3` com `venv` e rede para o `pypi.org`.

- **Regenerar e comparar.** `ajudantes/provar-icone.sh <pasta>`. Ele roda o `icone.py` numa pasta `/tmp/msr-icone.*`
  com o Pillow de um ambiente temporário e compara com `marca/icones/`. Deu certo quando todas as linhas são "igual"
  e a última é "ICONE: ok". O repositório não é tocado.
- **No programa pronto.** `icone-no-programa` só se vê na janela do Windows: fica com `aceite-no-computador`.

## Pegadinhas

- Não rode `python marca/icone.py` dentro do clone para conferir: ele regrava `marca/icones/` e deixa o git sujo.
- Em 24/12/2026 o Pillow 13.0.0 gerou os mesmos bytes. Se um Pillow novo der "DIFERENTE" só no PNG, confira a imagem antes
  de chamar de defeito: pode ser a compressão, não o desenho.
