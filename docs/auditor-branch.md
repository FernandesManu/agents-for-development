# auditor-branch

> Para instalar, siga o [README](../README.md): o `instalar.py` substitui os passos 1 a 4 da instalação abaixo.

Meus agentes do Claude Code para desenvolvimento.

| Agente | O que faz |
|---|---|
| `auditor-branch` | Code review / auditoria final de branch: formata, commita (local), roda testes ou fluxos e verifica se as alterações estão dentro do escopo da tarefa. Nunca faz push. |

## Estrutura

```
agents/auditor-branch.md         # o sub-agente
hooks/auditor_bash_guard.py      # hook que só libera os comandos permitidos ao auditor
templates/settings.local.json    # permissões para colocar em cada projeto
templates/tarefa.md              # modelo do arquivo de descrição da tarefa
```

---

## Instalação em uma máquina nova (uma vez por máquina)

### Pré-requisitos
- Claude Code instalado (`claude --version` deve funcionar no terminal).
- Python instalado (`python --version` no Windows, `python3 --version` no Linux/Mac).
- Git instalado.

### 1. Clone este repositório
```bash
git clone https://github.com/FernandesManu/agents-for-development.git
cd agents-for-development
```

### 2. Crie as pastas pessoais do Claude Code
**Windows (PowerShell):**
```powershell
mkdir $HOME\.claude\agents, $HOME\.claude\hooks -Force
```
**Linux/Mac:**
```bash
mkdir -p ~/.claude/agents ~/.claude/hooks
```

### 3. Copie o agente e o hook
**Windows:**
```powershell
copy agents\*.md $HOME\.claude\agents\ -Force
copy hooks\*.py $HOME\.claude\hooks\ -Force
```
**Linux/Mac:**
```bash
cp agents/*.md ~/.claude/agents/
cp hooks/*.py ~/.claude/hooks/
```

### 4. Ajuste o caminho do hook
Abra `~/.claude/agents/auditor-branch.md` e, no topo, ajuste a linha `command:`.

**Windows** (troque `SEU_USUARIO` pelo nome da sua pasta em `C:\Users\`):
```yaml
command: 'python "C:/Users/SEU_USUARIO/.claude/hooks/auditor_bash_guard.py"'
```
**Linux/Mac:**
```yaml
command: 'python3 ~/.claude/hooks/auditor_bash_guard.py'
```

### 5. Teste o hook
**Windows:**
```powershell
'{"tool_input":{"command":"git push origin main"}}' | python $HOME\.claude\hooks\auditor_bash_guard.py
```
**Linux/Mac:**
```bash
echo '{"tool_input":{"command":"git push origin main"}}' | python3 ~/.claude/hooks/auditor_bash_guard.py
```
Deve aparecer `BLOQUEADO pelo auditor_bash_guard...`.

### 6. Confira se o agente aparece
Rode `claude` no terminal e digite `/agents`. O `auditor-branch` deve estar na lista. Se o Claude Code já estava aberto, feche e abra de novo.

---

## Configuração em cada projeto (uma vez por projeto)

Rode os comandos na raiz do projeto.

### 1. Permissões
Copie `templates/settings.local.json` deste repositório para `.claude/settings.local.json` do projeto.

**Windows:**
```powershell
mkdir .claude -Force
copy CAMINHO\agents-for-development\templates\settings.local.json .claude\settings.local.json
```
**Linux/Mac:**
```bash
mkdir -p .claude
cp CAMINHO/agents-for-development/templates/settings.local.json .claude/settings.local.json
```

### 2. Fazer o git ignorar a pasta `.claude` sem mexer no `.gitignore`
Mudar o `.gitignore` entraria na branch e o auditor apontaria como fora do escopo. Use a exclusão local:

**Windows:**
```powershell
Add-Content .git\info\exclude ".claude/"
```
**Linux/Mac:**
```bash
echo ".claude/" >> .git/info/exclude
```

### 3. Ajustes do projeto
O `auditor-branch` foi feito para projetos com:
- formatador em `tasks/format.py` (via poetry);
- testes em `./modules/<modulo>/` (pytest);
- fluxos em `./entrypoint/main.py` e `helper_functions` no entrypoint.

Em projetos com outra estrutura, crie uma cópia do agente com outro nome (ex.: `auditor-branch-outro.md`), troque os comandos e ajuste a lista `PERMITIDOS` numa cópia do hook.

No arquivo do agente, revise os pontos marcados com `AJUSTAR`:
- branch base padrão (`develop`);
- como o `main.py` recebe qual fluxo rodar.

---

## Uso no dia a dia

1. Vá para a branch da tarefa (`git branch --show-current`).
2. Crie o arquivo da tarefa em `.claude/tarefas/<nome-da-branch>.md`, trocando `/` por `-`.
   Ex.: branch `feature/ceiam-ajuste` → `.claude/tarefas/feature-ceiam-ajuste.md`.
   Use o modelo `templates/tarefa.md`.
3. Abra o Claude Code (`claude`) e peça:
   > Use o auditor-branch para auditar esta branch. Base: develop.
4. Leia o relatório:
   - **APROVADO**: confira o commit (`git log -1 --stat`) e faça o push você mesma.
   - **REPROVADO** / **INCONCLUSIVO**: corrija o que foi apontado e rode de novo.
5. Na primeira linha do relatório (*FONTE DA DESCRIÇÃO*), confira se ele leu o arquivo da tarefa.

## Segurança
- O agente não tem `Edit`/`Write`.
- O hook bloqueia qualquer comando Bash fora da lista, comandos encadeados (`&&`, `;`, `|`), redirecionamentos (`>`), `push`, `--amend`, `checkout`, `reset` e `rebase`. Isso vale em qualquer modo de permissão do Claude Code.
- Se um fluxo pode gravar em banco ou chamar sistemas externos, confirme no `.env` que o ambiente local não aponta para produção antes de deixar o auditor rodá-lo.