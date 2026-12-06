"""
Aplica a marca do Grupo no codigo do RustDesk (tag da versao em marca.json), antes de compilar.

Uso (na pasta do codigo do RustDesk):
    MSR_SERVIDOR=... MSR_CHAVE=... MSR_TRILHA=... python3 <este repo>/marca/aplicar.py <este repo>/marca/marca.json

O que muda (e so isto):
  1. O nome do programa (APP_NAME e os dados do .exe). Sem espaco: o instalador do RustDesk monta comandos do Windows
     (reg add, sc create) com o nome sem aspas.
  2. O servidor de ID e de relay, a chave publica do servidor e o endereco da API, que vem do ambiente (segredos do
     GitHub Actions): o codigo deste repositorio nao leva endereco nem chave.
  3. As opcoes fixas (override): aceitar a conexao so pelo clique de quem esta no computador (approve-mode = click) e
     o servidor acima, que a pessoa nao consegue trocar nas Configuracoes.

O aviso de copyright do RustDesk (Purslane Tech) fica como esta. Cada troca confere que achou o texto exato: se o
RustDesk mudou o arquivo, o script para com erro em vez de compilar um programa pela metade.
"""

import json
import os
import re
import shutil
import sys


def trocar(caminho, antigo, novo, vezes=1):
    with open(caminho, "r", encoding="utf-8") as f:
        texto = f.read()
    achou = texto.count(antigo)
    if achou != vezes:
        sys.exit(f"ERRO: em {caminho}, esperava {vezes} vez(es) o texto {antigo!r} e achei {achou}.")
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        f.write(texto.replace(antigo, novo))
    print(f"ok  {caminho}: {antigo[:60]!r}")


def rust_str(v):
    return json.dumps(v, ensure_ascii=True)


def main():
    if len(sys.argv) != 2:
        sys.exit("uso: aplicar.py <marca.json>")
    with open(sys.argv[1], encoding="utf-8") as f:
        marca = json.load(f)
    nome = marca["nome"]
    descricao = marca["descricao"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{1,40}", nome) or "RustDesk" in nome:
        sys.exit("ERRO: o nome tem de ser uma palavra so (letras, numeros e hifen), sem 'RustDesk'.")

    servidor = os.environ.get("MSR_SERVIDOR", "").strip()
    chave = os.environ.get("MSR_CHAVE", "").strip()
    trilha = os.environ.get("MSR_TRILHA", "").strip()
    if not re.fullmatch(r"[a-z0-9.-]+", servidor):
        sys.exit("ERRO: MSR_SERVIDOR vazio ou estranho.")
    if not re.fullmatch(r"[A-Za-z0-9+/]{43}=", chave):
        sys.exit("ERRO: MSR_CHAVE vazia ou fora do formato da chave publica do RustDesk.")
    if not re.fullmatch(r"https://[a-z0-9.-]+(:[0-9]+)?", trilha):
        sys.exit("ERRO: MSR_TRILHA vazia ou sem https.")

    # 1. o nome
    cfg = "libs/hbb_common/src/config.rs"
    trocar(cfg, 'pub static ref APP_NAME: RwLock<String> = RwLock::new("RustDesk".to_owned());',
           f"pub static ref APP_NAME: RwLock<String> = RwLock::new({rust_str(nome)}.to_owned());")
    for cargo in ("Cargo.toml", "libs/portable/Cargo.toml"):
        trocar(cargo, 'description = "RustDesk Remote Desktop"', f"description = {rust_str(descricao)}")
        trocar(cargo, 'ProductName = "RustDesk"', f"ProductName = {rust_str(nome)}")
        trocar(cargo, 'FileDescription = "RustDesk Remote Desktop"', f"FileDescription = {rust_str(descricao)}")
        trocar(cargo, 'OriginalFilename = "rustdesk.exe"', f"OriginalFilename = {rust_str(nome + '.exe')}")
    trocar("libs/portable/src/main.rs", 'const APP_PREFIX: &str = "rustdesk";',
           f"const APP_PREFIX: &str = {rust_str(nome.lower())};")
    rc = "flutter/windows/runner/Runner.rc"
    trocar(rc, 'VALUE "FileDescription", "RustDesk Remote Desktop" "\\0"', f'VALUE "FileDescription", "{descricao}" "\\0"')
    trocar(rc, 'VALUE "InternalName", "rustdesk" "\\0"', f'VALUE "InternalName", "{nome.lower()}" "\\0"')
    trocar(rc, 'VALUE "OriginalFilename", "rustdesk.exe" "\\0"', f'VALUE "OriginalFilename", "{nome}.exe" "\\0"')
    trocar(rc, 'VALUE "ProductName", "RustDesk" "\\0"', f'VALUE "ProductName", "{nome}" "\\0"')

    # 2. o servidor, a chave e a API (do ambiente)
    trocar(cfg, 'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];',
           f"pub const RENDEZVOUS_SERVERS: &[&str] = &[{rust_str(servidor)}];")
    trocar(cfg, 'pub const RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=";',
           f"pub const RS_PUB_KEY: &str = {rust_str(chave)};")
    trocar("src/common.rs", '    "https://admin.rustdesk.com".to_owned()\n}',
           f"    {rust_str(trilha)}.to_owned()\n}}")

    # 3. as opcoes fixas, postas antes de qualquer leitura de configuracao (load_custom_client roda no comeco do
    #    core_main, em todo processo: a janela, o servico e o --get-id)
    fixas = [
        ("approve-mode", "click"),
        ("custom-rendezvous-server", servidor),
        ("relay-server", servidor),
        ("key", chave),
        ("api-server", trilha),
    ]
    linhas = "".join(
        f"        o.insert({rust_str(k)}.to_owned(), {rust_str(v)}.to_owned());\n" for k, v in fixas
    )
    trocar("src/common.rs", "pub fn load_custom_client() {\n",
           "pub fn load_custom_client() {\n"
           "    // Meu Suporte Remoto: as opcoes fixas do Grupo (ver marca/aplicar.py)\n"
           "    {\n"
           "        let mut o = config::OVERWRITE_SETTINGS.write().unwrap();\n"
           f"{linhas}"
           "    }\n")
    # 4. o icone (gerado por marca/icone.py)
    icones = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "icones")
    for origem, destino in (
        ("icon.png", "res/icon.png"),
        ("icon.ico", "res/icon.ico"),
        ("tray-icon.ico", "res/tray-icon.ico"),
        ("32x32.png", "res/32x32.png"),
        ("64x64.png", "res/64x64.png"),
        ("128x128.png", "res/128x128.png"),
        ("128x128@2x.png", "res/128x128@2x.png"),
        ("icon.ico", "flutter/windows/runner/resources/app_icon.ico"),
        ("icon.svg", "flutter/assets/icon.svg"),
    ):
        if not os.path.isfile(destino):
            sys.exit(f"ERRO: o RustDesk nao tem mais {destino}; confira onde o icone mora agora.")
        shutil.copyfile(os.path.join(icones, origem), destino)
        print(f"ok  icone {destino}")
    print("marca aplicada:", nome)


if __name__ == "__main__":
    main()
