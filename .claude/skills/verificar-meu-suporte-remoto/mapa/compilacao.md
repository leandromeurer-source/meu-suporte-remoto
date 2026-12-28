# Compilação

O TI do Grupo roda Actions › "Compilar para Windows" › Run workflow e, em cerca de meia hora, sai o artefato
`meu-suporte-remoto-windows-x64` com `Meu-Suporte-Remoto-<versão>-x64.exe.cifrado` e o `SHA256.txt` (do `.exe` aberto). O artefato vale 1 dia e é
apagado pelo script que monta o instalador do Meu Suporte; o SHA-256 da rodada que o TI entrega fica anotado no Meu
Legado (`scripts/servidor-ti/suporte/LEIA-ME.md`).

## Partes

- `compilacao-rodada`: a última rodada com sucesso é do último commit que mudou a marca ou a receita.
- `compilacao-versao`: o programa compilado diz a versão do `marca/marca.json` (passo "Conferir a versao").
- `compilacao-marca-no-log`: o passo "Aplicar a marca" imprimiu um `ok` por troca e "marca aplicada: Meu-Suporte-Remoto".
- `compilacao-sha-no-legado`: o SHA-256 do `.exe` da rodada é o anotado no Legado com o número da rodada.
- `compilacao-artefato-apagado`: nenhum artefato vivo no Actions.
- `compilacao-segredos`: os três segredos existem (só os nomes).

## Como chegar (quem usa)

- GitHub › `leandromeurer-source/meu-suporte-remoto` › Actions › "Compilar para Windows" (a lista das rodadas).
- `gh run list -R leandromeurer-source/meu-suporte-remoto --workflow "Compilar para Windows"`.
- O LEIA-ME da página do Meu Suporte, no Meu Legado, seção "Os instaladores (conferir o arquivo que o TI entrega)".

## Acionando com gh

Antes: o `gh` logado na conta do Leandro. Não dispare rodada nova.

- **Conferir tudo de uma vez.** `ajudantes/doutor.sh <pasta>`. Termina com "DOUTOR: ok" e cada linha diz o valor
  conferido: "ultima compilacao com sucesso: rodada <n>, commit <sha>", "artefatos vivos no Actions: 0",
  "segredos (so os nomes): MSR_CHAVE,MSR_SERVIDOR,MSR_TRILHA", "o programa disse versao 1.5.3",
  "o Legado anota a rodada <n> com o mesmo SHA-256".
- **Ver a marca no log.** `gh run view <rodada> -R leandromeurer-source/meu-suporte-remoto --log | grep -E "ok  |marca aplicada"`.
  Aparecem 27 linhas `ok` (18 trocas de texto e 9 ícones) e "marca aplicada: Meu-Suporte-Remoto". Guarde só esses
  trechos, não o log inteiro.

## Pegadinhas

- O GitHub apaga o log da rodada depois de 90 dias: aí o doutor avisa e não confere versão nem SHA-256. Compare então
  o SHA-256 do arquivo que o TI tem (`ssh vps-ti 'sha256sum /srv/ti-entrega/*'`, só quem tem a chave da VPS) com o do
  Legado.
- Commit que só mexe em `.claude/` ou no README não pede compilação nova: o doutor compara a rodada com o último commit
  que tocou `marca/` ou o workflow, não com o `origin/main`.
- O workflow "Seguranca" também roda no repositório; o doutor filtra pelo nome "Compilar para Windows".
- Uma rodada cancelada (como a 47726379545, de 07/12/2026) não conta; o doutor pega só `success`.
