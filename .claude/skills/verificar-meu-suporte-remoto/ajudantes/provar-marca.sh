#!/usr/bin/env bash
# Prova local da marca: baixa o RustDesk da tag do marca.json numa pasta temporaria, aplica a marca com valores de
# teste (nunca os segredos de verdade) e confere o nome, o servidor, o approve-mode, os icones e as guardas.
# Nao compila nem grava nada fora da pasta temporaria, que e apagada no fim. A prova fica em <pasta-da-prova>.
# Uso: ajudantes/provar-marca.sh <pasta-da-prova>    (rode de dentro do clone ou da copia de trabalho)
set -uo pipefail
PROVA=${1:?uso: provar-marca.sh <pasta-da-prova>}
mkdir -p "$PROVA"
RAIZ=$(git rev-parse --show-toplevel)
M=$RAIZ/marca
versao=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["versao_rustdesk"])' "$M/marca.json")
TMP=$(mktemp -d /tmp/msr-rustdesk.XXXXXX)
trap 'rm -rf "$TMP"' EXIT
export MSR_SERVIDOR=servidor-de-teste.invalid MSR_CHAVE=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA= MSR_TRILHA=https://api-de-teste.invalid
falhas=0
ok() { echo "ok    $*" | tee -a "$PROVA/conferencias.txt"; }
ruim() { echo "FALHA $*" | tee -a "$PROVA/conferencias.txt"; falhas=$((falhas+1)); }
: > "$PROVA/conferencias.txt"

git clone -q --depth 1 --branch "$versao" --recurse-submodules --shallow-submodules \
  https://github.com/rustdesk/rustdesk.git "$TMP/rd" 2>/dev/null || { ruim "nao baixou o RustDesk $versao"; exit 1; }
cd "$TMP/rd"
echo "RustDesk $versao, commit $(git rev-parse HEAD); hbb_common $(git -C libs/hbb_common rev-parse HEAD)" | tee "$PROVA/origem.txt"

python3 -I "$M/aplicar.py" "$M/marca.json" > "$PROVA/saida-aplicar.txt" 2>&1 && ok "aplicar.py saiu 0" || ruim "aplicar.py falhou (ver saida-aplicar.txt)"
grep -q 'RwLock::new("Meu-Suporte-Remoto".to_owned())' libs/hbb_common/src/config.rs && ok "nome Meu-Suporte-Remoto no APP_NAME" || ruim "APP_NAME"
grep -q 'RENDEZVOUS_SERVERS: &\[&str\] = &\["servidor-de-teste.invalid"\]' libs/hbb_common/src/config.rs && ok "servidor trocado" || ruim "servidor"
grep -q "RS_PUB_KEY: &str = \"$MSR_CHAVE\"" libs/hbb_common/src/config.rs && ok "chave trocada" || ruim "chave"
grep -q 'o.insert("approve-mode".to_owned(), "click".to_owned());' src/common.rs && ok "approve-mode = click nas opcoes fixas" || ruim "approve-mode"
for k in custom-rendezvous-server relay-server key api-server; do
  grep -q "o.insert(\"$k\".to_owned()" src/common.rs && ok "opcao fixa $k" || ruim "opcao fixa $k"; done
grep -q 'crate::load_custom_client();' src/core_main.rs && ok "load_custom_client roda no core_main" || ruim "load_custom_client fora do core_main"
grep -q 'ProductName = "Meu-Suporte-Remoto"' Cargo.toml && ok "dados do .exe (Cargo.toml)" || ruim "Cargo.toml"
grep -q 'VALUE "ProductName", "Meu-Suporte-Remoto"' flutter/windows/runner/Runner.rc && ok "dados do .exe (Runner.rc)" || ruim "Runner.rc"
grep -q 'Purslane' Cargo.toml && ok "aviso de copyright do RustDesk mantido" || ruim "copyright do RustDesk sumiu"
while read -r o d; do
  [ "$(shasum -a 256 < "$M/icones/$o")" = "$(shasum -a 256 < "$d")" ] && ok "icone $d" || ruim "icone $d"
done <<'L'
icon.png res/icon.png
icon.ico res/icon.ico
tray-icon.ico res/tray-icon.ico
32x32.png res/32x32.png
64x64.png res/64x64.png
128x128.png res/128x128.png
128x128@2x.png res/128x128@2x.png
icon.ico flutter/windows/runner/resources/app_icon.ico
icon.svg flutter/assets/icon.svg
L
{ git diff; git -C libs/hbb_common diff; } > "$PROVA/diff-marca.txt"
# as guardas: a segunda vez (codigo ja marcado) e os segredos ruins tem de parar com ERRO
python3 -I "$M/aplicar.py" "$M/marca.json" > "$PROVA/guarda-segunda-vez.txt" 2>&1 && ruim "a segunda vez passou" || ok "a segunda vez para com ERRO"
env -u MSR_SERVIDOR python3 -I "$M/aplicar.py" "$M/marca.json" > "$PROVA/guarda-sem-servidor.txt" 2>&1 && ruim "passou sem servidor" || ok "sem servidor para com ERRO"
MSR_TRILHA=http://api-de-teste.invalid python3 -I "$M/aplicar.py" "$M/marca.json" > "$PROVA/guarda-trilha-http.txt" 2>&1 && ruim "passou com http" || ok "trilha sem https para com ERRO"
[ $falhas -eq 0 ] && echo "MARCA: ok" | tee -a "$PROVA/conferencias.txt" || echo "MARCA: $falhas falha(s)" | tee -a "$PROVA/conferencias.txt"
exit $falhas
