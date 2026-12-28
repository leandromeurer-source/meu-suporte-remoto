# Meu Suporte Remoto

O programa de acesso remoto do TI do Grupo Leandro Meurer: o [RustDesk](https://github.com/rustdesk/rustdesk) com o
nosso nome e ícone, já apontado para o servidor do TI do Grupo e aceitando a conexão **só pelo clique em Aceitar** de
quem está no computador. Vai junto no instalador do Meu Suporte.

## O que é mudado no RustDesk

Tudo está em [`marca/aplicar.py`](marca/aplicar.py), aplicado sobre o código da versão oficial (a de
[`marca/marca.json`](marca/marca.json)) na hora de compilar:

1. **O nome** do programa e os dados do `.exe`. O aviso de copyright do RustDesk fica como está.
2. **O servidor** de ID e de relay, a chave pública do servidor e o endereço da API. Vêm dos segredos do GitHub
   Actions deste repositório, e não do código.
3. **As opções fixas**: `approve-mode = click` (a conexão só entra com o Aceitar de quem está no computador) e o
   servidor acima, que a pessoa não troca nas Configurações.
4. **O ícone**: o robô com fone, no azul e cobre do Grupo, desenhado e gerado nos tamanhos que o RustDesk usa por [`marca/icone.py`](marca/icone.py) (os arquivos em `marca/icones/`).

Nada mais: o resto é o RustDesk oficial da tag indicada, compilado pela mesma receita que o projeto usa
([`compilar-windows.yml`](.github/workflows/compilar-windows.yml), tirado do `flutter-build.yml` do RustDesk).

## Compilar

Actions › **Compilar para Windows** › Run workflow. Em cerca de uma hora sai o artefato
`meu-suporte-remoto-windows-x64` com o `.exe` cifrado e o SHA-256. Só Windows x64 por enquanto.

O programa pronto não fica aberto: como o repositório é público, ele sobe **cifrado** ([`entrega/cifrar.mjs`](entrega/cifrar.mjs),
com a chave pública de `entrega/`), o artefato vale só 1 dia e é apagado assim que o TI do Grupo o baixa e confere.
A chave privada fica só no computador do TI, em `~/.config/meu-suporte-remoto/chave-privada.pem`, fora do git. Perdeu a
chave ou vai baixar de outro computador: copie o arquivo por um meio seguro, ou gere um par novo (na pasta deste
repositório), suba a `entrega/chave-publica.pem` trocada e compile de novo:

```bash
(umask 077; mkdir -p ~/.config/meu-suporte-remoto && openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out ~/.config/meu-suporte-remoto/chave-privada.pem)
openssl pkey -in ~/.config/meu-suporte-remoto/chave-privada.pem -pubout -out entrega/chave-publica.pem
```
Ele chega aos computadores dentro do instalador do Meu Suporte, só para quem tem o código de instalação.

Versão nova do RustDesk: mude `versao_rustdesk` em `marca/marca.json` e compile. Se o RustDesk mudou algum arquivo
que a marca troca, o `aplicar.py` para com o erro dizendo qual, em vez de sair um programa pela metade.

## Licença

O RustDesk é software livre sob a [GNU AGPL 3.0](LICENSE), e este repositório também. Quem recebe o Meu Suporte
Remoto tem direito ao código: é o do RustDesk na tag indicada mais as mudanças deste repositório. Partes da receita de
compilação vêm do próprio RustDesk e do [rdgen](https://github.com/bryangerlach/rdgen) (GPL 3.0).
