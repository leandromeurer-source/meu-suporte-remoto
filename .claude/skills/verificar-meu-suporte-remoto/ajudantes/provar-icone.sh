#!/usr/bin/env bash
# Prova de que os icones do repositorio saem do desenho de marca/icone.py: roda o icone.py numa pasta temporaria
# (com o Pillow num ambiente temporario) e compara byte a byte com marca/icones/. Nao mexe no repositorio.
# Uso: ajudantes/provar-icone.sh <pasta-da-prova>
set -uo pipefail
PROVA=${1:?uso: provar-icone.sh <pasta-da-prova>}
mkdir -p "$PROVA"
RAIZ=$(git rev-parse --show-toplevel)
TMP=$(mktemp -d /tmp/msr-icone.XXXXXX)
trap 'rm -rf "$TMP"' EXIT
python3 -m venv "$TMP/venv" && "$TMP/venv/bin/pip" -q install pillow >/dev/null 2>&1 || { echo "FALHA: nao instalou o Pillow"; exit 1; }
echo "Pillow $("$TMP/venv/bin/python" -c 'import PIL;print(PIL.__version__)')" | tee "$PROVA/icone.txt"
mkdir "$TMP/marca" && cp "$RAIZ/marca/icone.py" "$TMP/marca/"
(cd "$TMP" && "$TMP/venv/bin/python" -I marca/icone.py) >/dev/null
falhas=0
for f in "$RAIZ"/marca/icones/*; do b=$(basename "$f")
  if [ "$(shasum -a 256 < "$f")" = "$(shasum -a 256 < "$TMP/marca/icones/$b" 2>/dev/null)" ]; then echo "igual $b"; else echo "DIFERENTE $b"; falhas=$((falhas+1)); fi
done | tee -a "$PROVA/icone.txt"
grep -q DIFERENTE "$PROVA/icone.txt" && { echo "ICONE: difere" | tee -a "$PROVA/icone.txt"; exit 1; }
echo "ICONE: ok" | tee -a "$PROVA/icone.txt"
