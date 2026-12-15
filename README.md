# Agents for Development

Agentes do Claude Code que uso no desenvolvimento de software. Este repositório é a fonte central para instalar e atualizar os agentes em qualquer máquina.

## Agentes

| Agente | O que faz | Faz push? |
|---|---|---|
| [`auditor-branch`](docs/auditor-branch.md) | Auditoria final da branch: formata, commita localmente, roda testes ou fluxos e verifica o escopo da tarefa | Nunca |
| [`ATUALIZADOR_FEATURE_BRANCH`](agents/ATUALIZADOR_FEATURE_BRANCH.md) | Atualiza o feature branch com o main remoto, sem merge padrão, deixando-o com um só commit | Sim, com `--force`, só no feature branch |

## Estrutura

```
agents/        um arquivo .md por agente
hooks/         scripts Python que os agentes usam como proteção
templates/     arquivos para copiar em cada projeto
docs/          documentação detalhada de cada agente
instalar.py    copia agentes e hooks para ~/.claude e ajusta os caminhos
```

## Instalar em uma máquina nova

Pré-requisitos: Git, Claude Code (`claude --version`) e Python 3 (`python --version` no Windows, `python3 --version` no Linux/macOS).

**Windows (PowerShell normal, sem ser administrador):**

```powershell
cd $HOME
git clone https://github.com/FernandesManu/agents-for-development.git
cd agents-for-development
python instalar.py
```

**Linux/macOS:**

```bash
cd ~
git clone https://github.com/FernandesManu/agents-for-development.git
cd agents-for-development
python3 instalar.py
```

Depois, feche e abra o Claude Code e pergunte "quais agentes você tem disponíveis?".

Os agentes ficam na pasta do usuário e valem para todos os projetos da máquina. O `auditor-branch` ainda precisa de uma [configuração em cada projeto](docs/auditor-branch.md#configuração-em-cada-projeto-uma-vez-por-projeto).

## Atualizar

```powershell
cd $HOME\agents-for-development
git pull
python instalar.py
```

Edite os agentes sempre neste repositório, não em `~/.claude`. Se a versão instalada for diferente da nova, o instalador guarda a anterior com a extensão `.bak`.

## Usar o ATUALIZADOR_FEATURE_BRANCH

1. Commite tudo e peça no Claude Code:
   > Use o ATUALIZADOR_FEATURE_BRANCH no branch minha-feature. Base: main.
2. Ele confere o branch e para. Faça um ZIP da pasta do projeto, incluindo a pasta oculta `.git`, e responda "backup feito".
3. Se houver conflitos, ele mostra quais são e para. Resolva no editor e responda "conflitos resolvidos".

Informe sempre a base: sem ela, o agente usa `main`. O `auditor-branch` usa `develop` como padrão.

## Adicionar um agente

1. Coloque o arquivo em `agents/` e, se houver, o hook em `hooks/`.
2. Acrescente uma linha na tabela de agentes.
3. Rode `instalar.py`, teste, faça commit e push.

Este repositório é público: não inclua senhas, tokens, `.env` nem informações internas de trabalho.

## Problemas comuns

- **O agente não aparece:** confirme que o arquivo `.md` está em `~/.claude/agents` (no Windows, `%USERPROFILE%\.claude\agents`) e reabra o Claude Code.
- **O hook não é encontrado:** rode `instalar.py` de novo e veja se aparece algum aviso de "ATENCAO".
- **Comandos bloqueados:** o hook do agente só libera os comandos da lista dele. Revise o hook e permita apenas o que o projeto precisa.
