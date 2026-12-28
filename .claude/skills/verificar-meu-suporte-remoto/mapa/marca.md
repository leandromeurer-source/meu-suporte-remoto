# Marca

O `marca/aplicar.py` pega o código do RustDesk oficial da tag do `marca/marca.json` e troca só isto: o nome do
programa e os dados do `.exe`, o servidor de ID e de relay, a chave pública e a API (vindos do ambiente), as opções
fixas (aceitar a conexão só pelo clique de quem está no computador e o servidor que a pessoa não troca) e o ícone. Se o
RustDesk mudou um arquivo que a marca troca, ele para com "ERRO:" em vez de sair um programa pela metade.

## Partes

- `marca-nome`: `APP_NAME` vira "Meu-Suporte-Remoto"; `Cargo.toml`, `libs/portable/Cargo.toml` e `Runner.rc` levam o nome e a descrição.
- `marca-servidor`: `RENDEZVOUS_SERVERS`, `RS_PUB_KEY` e a API trocados pelos valores do ambiente.
- `marca-aceite-clique`: as opções fixas em `load_custom_client` com `approve-mode` = "click", e `load_custom_client` roda no começo do `core_main`.
- `marca-servidor-travado`: as opções fixas `custom-rendezvous-server`, `relay-server`, `key` e `api-server`.
- `marca-copyright`: o aviso de copyright do RustDesk (Purslane) fica.
- `marca-icones`: os 9 destinos do ícone recebem os arquivos de `marca/icones/`.
- `marca-guarda-texto`: rodar de novo sobre o código já marcado para com "ERRO: em ... esperava 1 vez(es)".
- `marca-guarda-segredos`: sem `MSR_SERVIDOR`, ou com `MSR_TRILHA` sem https, para com "ERRO:".

## Como chegar (quem usa)

- No Actions, o passo "Aplicar a marca" do job `windows` (com os segredos de verdade).
- À mão, na pasta do código do RustDesk: `MSR_SERVIDOR=... MSR_CHAVE=... MSR_TRILHA=... python3 <este repo>/marca/aplicar.py <este repo>/marca/marca.json`.

## Acionando com o terminal

Antes: rede para o GitHub (baixa o RustDesk da tag com o submódulo `hbb_common`, uns 300 MB) e `python3`.

- **Aplicar a marca com valores de teste.** `ajudantes/provar-marca.sh <pasta>`. Ele baixa a tag numa pasta
  `/tmp/msr-rustdesk.*`, roda o `aplicar.py` com `servidor-de-teste.invalid`, a chave `AAAA…=` e
  `https://api-de-teste.invalid`, e escreve `conferencias.txt` com um "ok" por parte. Deu certo quando termina com
  "MARCA: ok"; a `saida-aplicar.txt` termina com "marca aplicada: Meu-Suporte-Remoto".
- **Ver o que mudou.** `diff-marca.txt` na pasta da prova: 14 arquivos no RustDesk (5 de texto e 9 ícones) e o
  `src/config.rs` do `hbb_common`, com o bloco "// Meu Suporte Remoto: as opcoes fixas do Grupo" em `src/common.rs`.
  A linha `diff --git a/libs/hbb_common` é só o apontador do submódulo, não é um arquivo a mais.
- **As guardas.** O mesmo ajudante roda de novo sobre o código marcado e sem os segredos; cada uma tem de dar "ERRO:"
  (`guarda-segunda-vez.txt`, `guarda-sem-servidor.txt`, `guarda-trilha-http.txt`).

## Pegadinhas

- Isto prova o **código** que vai para o compilador, não o programa compilado: o comportamento na tela (o pedido de
  conexão, o servidor travado) é da funcionalidade `aceite-no-computador`.
- Nunca rode com os segredos de verdade fora do Actions: o `diff-marca.txt` e a prova levariam o endereço e a chave.
- O `hbb_common` é submódulo: sem `--recurse-submodules` o `libs/hbb_common/src/config.rs` não existe e o `aplicar.py`
  para no primeiro passo.
- Versão nova do RustDesk (mudou `versao_rustdesk`): é aqui que aparece o "ERRO:" de texto que mudou; corrija o
  `aplicar.py` antes de compilar.
