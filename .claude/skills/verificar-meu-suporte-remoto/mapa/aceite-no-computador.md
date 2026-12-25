# Aceite no computador

No computador da pessoa, o Meu Suporte Remoto abre com o nome "Meu-Suporte-Remoto" e o robô com fone na barra de
título e na bandeja, já ligado ao servidor do TI do Grupo. Quando o TI pede para entrar, aparece a janela do pedido de
conexão e a conexão **só entra se a pessoa clicar em Aceitar**; não há senha permanente que deixe entrar sozinho. Nas
Configurações, o servidor de ID e de relay não se troca.

## Partes

- `aceite-nome-icone`: a janela e a bandeja mostram o nome e o ícone do Grupo; o `.exe` diz "Meu Suporte Remoto - acesso do TI do Grupo" nas propriedades.
- `aceite-versao`: `Meu-Suporte-Remoto.exe --version` responde a versão do `marca.json`.
- `aceite-pedido`: o TI conecta pelo número do computador; a janela do pedido aparece com Aceitar e Recusar.
- `aceite-so-clique`: sem o clique, a conexão não entra (não há caminho por senha).
- `aceite-servidor-travado`: em Configurações › Rede, o servidor de ID/relay aparece fixo e não aceita outro.

## Como chegar (quem usa)

- Dentro do Meu Suporte instalado (o instalador do `MEU_ASSISTENTE`, versão 1.1.0 ou mais nova).
- Pela Ajuda rápida: o portátil `Meu-Suporte-Remoto.exe` baixado com o código da página do Meu Suporte.

## Acionando com o Windows

Antes: um computador Windows x64 com o Meu Suporte instalado (ou o portátil) e um segundo computador do TI com o
RustDesk apontado para o mesmo servidor. **Não alcançada em 24/12/2026**: este Mac não roda o `.exe` (só Windows x64),
não há Windows na rodada e o artefato já foi apagado do Actions, como manda a regra.

- **Ver o nome e o ícone.** Abra o Meu Suporte Remoto. A barra de título diz "Meu-Suporte-Remoto" e mostra o robô
  com fone; o mesmo ícone na bandeja.
- **Pedir a conexão.** Do computador do TI, conecte ao número que a janela mostra. Na máquina da pessoa aparece o
  pedido com "Aceitar"; até o clique, o lado do TI fica esperando. Recuse uma vez e confira que não entrou.
- **O servidor travado.** Em Configurações › Rede, o servidor aparece e não se edita.

## Pegadinhas

- O portátil lê opções do **nome do arquivo**: renomear o `.exe` muda o comportamento. Use o nome de fábrica
  (`Meu-Suporte-Remoto.exe`, como no Legado).
- Conectar a um computador de verdade é entrar na máquina de alguém: só com a pessoa avisada e do lado, nunca para
  "testar" num computador de produção sem combinar.
- A prova da marca (`marca`) mostra o código certo; isto aqui é o que falta para provar o programa compilado.
