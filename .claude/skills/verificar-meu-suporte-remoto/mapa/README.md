# Mapa de verificação do Meu Suporte Remoto

Esta pasta é a fonte mantida para provar o que o Meu Suporte Remoto faz para quem usa: o TI do Grupo, que compila e
entrega o programa, e a pessoa no computador, que recebe a conexão. Leia este índice antes de acionar, depois o
arquivo da funcionalidade.

## Ponto de partida

- Um clone ou cópia de trabalho do `meu-suporte-remoto` neste Mac, no commit que você quer provar (em geral o
  `origin/main`). Os ajudantes moram em `.claude/skills/verificar-meu-suporte-remoto/ajudantes/`.
- O `gh` logado na conta do Leandro (`gh auth status`), com leitura do `meu-suporte-remoto` e do `meulegado`.
- O doutor (`ajudantes/doutor.sh`) terminou com `DOUTOR: ok`. Se falhou na versão, as provas locais ainda valem para
  o código do commit, mas não para o programa que está nos computadores.
- Nenhum dado de negócio é preciso. Os segredos do servidor do TI **nunca** são usados: os ajudantes põem valores de
  teste.

## Como acionar

- Cada receita começa do ponto de partida, salvo se ela disser outra coisa.
- Aqui "quem usa" é o TI rodando a receita e a pessoa no Windows; o acionamento é pelo ajudante do terminal, e os
  nomes estáveis são os textos que o `aplicar.py`, o log do Actions e a página imprimem.
- O texto entre aspas é literal: busque exatamente aquele.
- Produção é só leitura: não dispare o "Compilar para Windows", não apague artefato, não envie o formulário do código.

## Prova e o que ficou de fora

- Guarde a ação e o estado que ficou, não só o veredito: a saída do ajudante e os arquivos que ele escreve.
- Cada prova leva o id da funcionalidade e a entrada usada, em `~/verificacoes/meusuporte-remoto/<aaaa-mm-dd>-<id>/`.
- Entrada que não deu para alcançar: diga a rota tentada e a condição que faltou.
- Uma entrada pulada não vira "provada" por outra entrada. Provar a marca sobre o código não prova o programa rodando
  no Windows.

## Funcionalidades

- [Compilação](./compilacao.md): a rodada do "Compilar para Windows" do commit, a versão, o SHA-256 e o artefato apagado.
- [Marca](./marca.md): o `aplicar.py` sobre o RustDesk da tag — nome, servidor, aceite só pelo clique, dados do `.exe`, ícones e as guardas.
- [Ícone](./icone.md): os arquivos de `marca/icones/` saem do desenho do `marca/icone.py`.
- [Entrega](./entrega.md): a página `ti.meulegado.farm/suporte/` explica e pede o código; o programa não fica em endereço aberto.
- [Aceite no computador](./aceite-no-computador.md): o programa rodando no Windows — nome e ícone, o pedido de conexão com Aceitar, o servidor travado. **Não alcançada deste Mac.**

## Conferido em

28/12/2026, commit 1336914 do meu-suporte-remoto, por manter-verificacao.
