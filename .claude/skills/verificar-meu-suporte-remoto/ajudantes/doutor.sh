#!/usr/bin/env bash
# Doutor do Meu Suporte Remoto: so leitura. Responde "vale acionar?" comparando o origin/main, a ultima rodada do
# "Compilar para Windows", o artefato (tem de ter sumido) e o SHA-256 anotado no Meu Legado.
# Uso: ajudantes/doutor.sh [pasta-da-prova]     (rode de dentro de um clone do meu-suporte-remoto)
set -uo pipefail
REPO=leandromeurer-source/meu-suporte-remoto
PROVA=${1:-}
falhas=0
diga() { echo "$*"; [ -n "$PROVA" ] && echo "$*" >> "$PROVA/doutor.txt"; }
ruim() { diga "FALHA: $*"; falhas=$((falhas+1)); }
[ -n "$PROVA" ] && mkdir -p "$PROVA" && : > "$PROVA/doutor.txt"

git fetch -q origin || ruim "git fetch falhou"
main=$(git rev-parse origin/main)
diga "origin/main: $main ($(git log -1 --format=%cs origin/main))"
# o commit que importa para o programa pronto: o ultimo que tocou a marca ou a receita
marca=$(git log -1 --format=%H origin/main -- marca entrega .github/workflows/compilar-windows.yml)
diga "ultimo commit da marca/receita: $marca"
versao=$(git show origin/main:marca/marca.json | python3 -c 'import json,sys;print(json.load(sys.stdin)["versao_rustdesk"])')
diga "versao_rustdesk (marca.json): $versao"

run=$(gh run list -R $REPO --workflow "Compilar para Windows" --status success -L 1 --json databaseId,headSha,createdAt \
      --jq '.[0]|"\(.databaseId) \(.headSha) \(.createdAt)"')
[ -z "$run" ] && { ruim "nenhuma rodada com sucesso do Compilar para Windows"; exit 1; }
set -- $run; rid=$1; rsha=$2; rdata=$3
diga "ultima compilacao com sucesso: rodada $rid, commit $rsha, $rdata"
[ "$rsha" = "$marca" ] || ruim "a ultima compilacao ($rsha) nao e o ultimo commit da marca/receita ($marca): o programa nos computadores e de outro codigo"

n=$(gh api repos/$REPO/actions/artifacts --jq '[.artifacts[]|select(.expired==false)]|length')
diga "artefatos vivos no Actions: $n"
[ "$n" = "0" ] || ruim "ha artefato vivo no Actions: o programa pronto (com o endereco e a chave) deveria ter sido apagado"

seg=$(gh api repos/$REPO/actions/secrets --jq '[.secrets[].name]|sort|join(",")')
diga "segredos (so os nomes): $seg"
[ "$seg" = "MSR_CHAVE,MSR_SERVIDOR,MSR_TRILHA" ] || ruim "os segredos da compilacao nao sao os tres esperados"

# o SHA-256 que a rodada imprimiu x o anotado no Legado (scripts/servidor-ti/suporte/LEIA-ME.md, na main)
sha_log=$(gh run view "$rid" -R $REPO --log 2>/dev/null | grep -E "\*.*-${versao}-x64\.exe" | grep -oE '[0-9a-f]{64}' | head -1)
v_log=$(gh run view "$rid" -R $REPO --log 2>/dev/null | grep -E 'versao: [0-9]' | grep -v 'Write-Host' | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)
if [ -z "$sha_log" ]; then diga "aviso: o log da rodada $rid nao esta mais disponivel (o GitHub guarda 90 dias)"; else
  diga "rodada $rid: o programa disse versao $v_log; SHA-256 $sha_log"
  [ "$v_log" = "$versao" ] || ruim "o programa compilado diz $v_log, o marca.json diz $versao"
  legado=$(gh api 'repos/leandromeurer-source/meulegado/contents/scripts/servidor-ti/suporte/LEIA-ME.md?ref=main' \
           -H 'Accept: application/vnd.github.raw' 2>/dev/null)
  if echo "$legado" | grep -q "$rid"; then
    echo "$legado" | grep -q "$sha_log" && diga "o Legado anota a rodada $rid com o mesmo SHA-256" \
      || ruim "o Legado cita a rodada $rid com outro SHA-256"
  else ruim "o Legado (LEIA-ME da pagina do Meu Suporte) nao cita a rodada $rid: o TI entrega outra compilacao"; fi
fi
[ $falhas -eq 0 ] && diga "DOUTOR: ok" || diga "DOUTOR: $falhas falha(s)"
exit $falhas
