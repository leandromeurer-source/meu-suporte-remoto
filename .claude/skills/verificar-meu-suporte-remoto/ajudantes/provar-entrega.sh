#!/usr/bin/env bash
# Prova de fora da entrega: a pagina do Meu Suporte responde, nao tem link nem nome de programa, e os enderecos
# diretos do programa nao entregam nada sem o link do Legado. So GET; o formulario (POST do codigo) NAO e enviado.
# Uso: ajudantes/provar-entrega.sh <pasta-da-prova>
set -uo pipefail
PROVA=${1:?uso: provar-entrega.sh <pasta-da-prova>}
mkdir -p "$PROVA"
B=https://ti.meulegado.farm
falhas=0
cod() { curl -s -o /dev/null -w '%{http_code}' --max-time 15 "$1"; }
conf() { local u=$1 esperado=$2 c; c=$(cod "$B$u"); echo "$u $c (esperado $esperado)" | tee -a "$PROVA/codigos.txt"; [ "$c" = "$esperado" ] || falhas=$((falhas+1)); }
: > "$PROVA/codigos.txt"
conf /suporte/ 200
for u in /suporte/Meu-Suporte-Remoto.exe /suporte/Meu-Suporte-instalador.exe /entrega/Meu-Suporte-Remoto.exe /entrega/Meu-Suporte-instalador.exe; do conf "$u" 404; done
curl -s --max-time 15 "$B/suporte/" > "$PROVA/pagina-suporte.html"
curl -sI --max-time 15 "$B/suporte/" > "$PROVA/cabecalhos-suporte.txt"
n=$(grep -c -i -E 'href=|\.exe|download|rustdesk' "$PROVA/pagina-suporte.html")
echo "links/nomes de programa na pagina: $n (esperado 0)" | tee -a "$PROVA/codigos.txt"; [ "$n" = "0" ] || falhas=$((falhas+1))
grep -q 'name="codigo"' "$PROVA/pagina-suporte.html" && echo "campo do codigo: presente" | tee -a "$PROVA/codigos.txt" || falhas=$((falhas+1))
grep -qi '^strict-transport-security' "$PROVA/cabecalhos-suporte.txt" && echo "HSTS: presente" | tee -a "$PROVA/codigos.txt" || falhas=$((falhas+1))
grep -qi "^content-security-policy: default-src 'none'" "$PROVA/cabecalhos-suporte.txt" && echo "CSP default-src none: presente" | tee -a "$PROVA/codigos.txt" || falhas=$((falhas+1))
echo "parou antes de enviar: o formulario do codigo (POST ao Legado) nao foi acionado" | tee -a "$PROVA/codigos.txt"
[ $falhas -eq 0 ] && echo "ENTREGA: ok" | tee -a "$PROVA/codigos.txt" || echo "ENTREGA: $falhas falha(s)" | tee -a "$PROVA/codigos.txt"
exit $falhas
