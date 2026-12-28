# Entrega

O programa pronto não fica em endereço aberto (decisão do Leandro, 06/12/2026: "só para quem tem o código de
instalação"). A página `https://ti.meulegado.farm/suporte/` explica o Meu Suporte e a Ajuda rápida e tem um campo só, o
código; o formulário manda o código ao Legado, que devolve um link curto. A página e a entrega moram no Meu Legado
(`scripts/servidor-ti/suporte/`), e é lá que se mudam; aqui só se confere que o programa deste repositório não vaza.

## Partes

- `entrega-pagina`: a página responde 200, sem link, sem "download", sem nome de programa, com o campo `codigo`.
- `entrega-cabecalhos`: `Strict-Transport-Security` e `Content-Security-Policy: default-src 'none'`.
- `entrega-fechada`: `/suporte/Meu-Suporte-Remoto.exe`, `/suporte/Meu-Suporte-instalador.exe`, `/entrega/Meu-Suporte-Remoto.exe` e `/entrega/Meu-Suporte-instalador.exe` dão 404 sem o link do Legado.
- `entrega-codigo`: com um código de instalação válido, o Legado devolve o link e o arquivo baixado tem o SHA-256 anotado.

## Como chegar (quem usa)

- O endereço `https://ti.meulegado.farm/suporte/`, que o TI passa à pessoa por telefone ou mensagem.
- O código de 10 letras, gerado pelo TI no Meu Legado: o de instalação (24 horas), o da Ajuda rápida (30 minutos) ou o
  dos Arquivos do TI (24 horas), que abre uma lista de arquivos em vez de baixar o programa.

## Acionando com curl

Antes: rede. Nenhuma sessão é preciso.

- **Conferir a página e os endereços fechados.** `ajudantes/provar-entrega.sh <pasta>`. Em `codigos.txt`: "/suporte/ 200",
  os quatro endereços diretos com "404", "links/nomes de programa na pagina: 0", "campo do codigo: presente",
  "HSTS: presente", "CSP default-src none: presente" e, no fim, "ENTREGA: ok".
- **O código.** Parou antes de enviar: o formulário é um POST ao Legado que conta tentativa e, com código válido, gasta
  o da Ajuda rápida. `entrega-codigo` fica não alcançada até haver um código de teste dado pelo TI, e mesmo então só
  com o "pode" do Leandro.

## Pegadinhas

- O `/entrega/*` responde 404 (e não 401) sem link válido, com "Link inválido": o Caddy da VPS
  (`scripts/servidor-ti/instalar-vps.sh` do Legado) pergunta ao Legado (`src/api/ti-entrega.ts`) antes de cada arquivo.
  É o esperado. Link bem formado, mas vencido ou já gasto, dá 403 "Link vencido".
- O texto da página é do Legado: mudança nele não é defeito deste repositório; relate no Legado.
