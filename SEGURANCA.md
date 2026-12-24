# Seguranca

Padrao aplicado em todos os projetos. Tres camadas:

| Camada | Ferramenta | Quando roda |
|---|---|---|
| Segredos (chaves, tokens, senhas) | Gitleaks | antes de cada commit (pre-commit) e em todo PR |
| Codigo inseguro | Semgrep (`p/default`) | em todo PR (bloqueia so falha **nova**) e no push da branch principal (relatorio) |
| Python inseguro | Bandit | em todo PR (severidade alta) |

Arquivos: `.pre-commit-config.yaml`, `.github/workflows/seguranca.yml`, `.gitleaksignore`.

## Ativar na sua maquina (uma vez)

Use o hook direto do Gitleaks (skill `seguranca-codigo` do Meu Legado), nao o `pre-commit install`: este quebra o
commit em worktree ou ramo que ainda nao tem o `.pre-commit-config.yaml`. O hook direto vale para todos os worktrees.

```bash
brew install gitleaks         # Windows: winget install Gitleaks.Gitleaks
h="$(git rev-parse --git-common-dir)/hooks/pre-commit"
gh api repos/leandromeurer-source/meulegado/contents/agentes/claude/seguranca-codigo/pre-commit-gitleaks.sh --jq .content | base64 -d > "$h" && chmod +x "$h"
```

Para testar: ponha uma chave AWS falsa num arquivo, `git add` e `git commit` (tem de bloquear), depois desfaca.

## Rodar na mao

```bash
gitleaks git -v                                # segredos no historico
semgrep scan --config p/default --metrics off  # codigo
bandit -r . -x ./node_modules,./.venv,./venv  # python
```

## Achou um segredo?

1. **Revogue/troque a chave no servico** (apagar do codigo nao basta: continua no historico do git).
2. Mova o valor para variavel de ambiente (`.env` fora do git / painel da Vercel ou Supabase).
3. Falso positivo (chave publica, exemplo, fixture de teste)? Adicione o *fingerprint* em `.gitleaksignore`.

## Antes de publicar algo na internet

- `/security-review` no Claude Code (revisao do branch).
- OWASP ZAP contra o ambiente de teste.
- Strix (pentest com IA), de vez em quando, so em sistemas proprios.

## Conexão com o Postgres do Supabase

Nunca use `ssl: { rejectUnauthorized: false }`: aceita qualquer certificado. Use o helper, que já traz a CA do Supabase embutida e confere o certificado:

```js
import { sslSupabase } from './_ssl-supabase.mjs'; // scripts/
new pg.Client({ connectionString: url, ssl: sslSupabase(url) });
```
