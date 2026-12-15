# Agents for Development

Este repositório organiza os agentes que uso no desenvolvimento de software e serve como fonte central para instalar e atualizar esses agentes em qualquer máquina.

Cada agente fica acompanhado das instruções, hooks, templates ou configurações necessárias para funcionar. Assim, o mesmo conjunto pode ser instalado em diferentes computadores sem perder padronização.

## Conteúdo atual

| Componente | Finalidade |
|---|---|
| `code-review/review.md` | Documento histórico com as orientações completas do primeiro agente de auditoria de branch |

Os arquivos antigos de configuração podem ser usados como referência para criar ou converter novos agentes. O conteúdo original do README foi preservado em `code-review/review.md`.

## Pré-requisitos

Instale antes de continuar:

- Git
- Claude Code, com o comando `claude --version` disponível no terminal
- Python 3, com `python3 --version` ou `python --version` disponível no terminal

No Windows, use o PowerShell. No Linux ou macOS, use o terminal padrão.

## Instalação em uma máquina nova

### 1. Escolha uma pasta de trabalho

Não instale dentro de uma pasta de projeto. Recomendamos manter este repositório separado dos projetos que serão auditados.

**Windows:**

```powershell
cd $HOME
```

**Linux/macOS:**

```bash
cd ~
```

### 2. Clone o repositório

```bash
git clone https://github.com/FernandesManu/agents-for-development.git
cd agents-for-development
```

### 3. Verifique o conteúdo disponível

```bash
git pull
find . -maxdepth 3 -type f
```

No Windows, use:

```powershell
git pull
Get-ChildItem -Recurse -File
```

Quando novos agentes ou hooks forem adicionados a este repositório, eles devem aparecer em suas próprias pastas após o `git pull`.

### 4. Instale os agentes pessoais

Crie as pastas do Claude Code:

**Windows:**

```powershell
New-Item -ItemType Directory -Force $HOME\.claude\agents
New-Item -ItemType Directory -Force $HOME\.claude\hooks
```

**Linux/macOS:**

```bash
mkdir -p ~/.claude/agents ~/.claude/hooks
```

Se o repositório possuir uma pasta `agents`, copie os arquivos Markdown de agentes:

**Windows:**

```powershell
Copy-Item .\agents\*.md $HOME\.claude\agents\ -Force
```

**Linux/macOS:**

```bash
cp agents/*.md ~/.claude/agents/
```

Se o repositório possuir uma pasta `hooks`, copie os hooks:

**Windows:**

```powershell
Copy-Item .\hooks\*.py $HOME\.claude\hooks\ -Force
```

**Linux/macOS:**

```bash
cp hooks/*.py ~/.claude/hooks/
```

### 5. Ajuste caminhos absolutos

Agentes que executam hooks precisam apontar para o caminho real do hook na máquina atual.

**Windows:**

```yaml
command: 'python "C:/Users/SEU_USUARIO/.claude/hooks/NOME_DO_HOOK.py"'
```

**Linux/macOS:**

```yaml
command: 'python3 ~/.claude/hooks/NOME_DO_HOOK.py'
```

Substitua `SEU_USUARIO` e `NOME_DO_HOOK.py` pelos valores correspondentes ao arquivo instalado.

### 6. Reinicie e confira os agentes

Feche o Claude Code caso ele esteja aberto. Depois:

```bash
claude
```

Dentro do Claude Code, execute:

```text
/agents
```

Confirme que os agentes instalados aparecem na lista.

## Instalação em um projeto

Execute estes passos na raiz de cada projeto.

### 1. Crie a pasta local do Claude Code

**Windows:**

```powershell
New-Item -ItemType Directory -Force .claude
```

**Linux/macOS:**

```bash
mkdir -p .claude
```

### 2. Copie as configurações específicas do repositório

Quando uma pasta `templates` existir, copie os arquivos necessários:

**Windows:**

```powershell
Copy-Item "CAMINHO_COMPLETO\agents-for-development\templates\*" .\.claude\ -Recurse -Force
```

**Linux/macOS:**

```bash
cp -R CAMINHO_COMPLETO/agents-for-development/templates/* .claude/
```

Substitua `CAMINHO_COMPLETO` pelo caminho absoluto da pasta clonada.

### 3. Exclua `.claude` apenas da configuração local do Git

Isso impede que os arquivos locais do Claude Code entrem no repositório sem alterar o `.gitignore` compartilhado.

**Windows:**

```powershell
Add-Content -Path .git\info\exclude -Value ".claude/"
```

**Linux/macOS:**

```bash
printf '%s\n' '.claude/' >> .git/info/exclude
```

### 4. Faça ajustes específicos do projeto

Antes de usar um agente, confirme:

- o comando de formatação do projeto;
- o comando dos testes;
- a branch base usada nas revisões;
- os fluxos que o agente poderá executar;
- se o ambiente não aponta para banco ou serviços de produção.

Não conceda permissões amplas a um agente até revisar os arquivos e comandos que ele pode executar.

## Atualização

Na máquina em que o repositório foi instalado:

```bash
cd agents-for-development
git pull
```

Repita a cópia dos agentes e hooks para `~/.claude/agents` e `~/.claude/hooks`, ou para os diretórios correspondentes no Windows.

## Solução de problemas

### O agente não aparece

- confirme que o arquivo termina em `.md`;
- confirme que ele está em `~/.claude/agents` no Linux/macOS ou `%USERPROFILE%\.claude\agents` no Windows;
- feche e abra o Claude Code novamente;
- execute `claude --debug` para ver mensagens de inicialização.

### O hook não é encontrado

- confirme o caminho absoluto do arquivo;
- confirme que o interpretador está instalado;
- execute manualmente o hook com uma entrada de teste antes de associá-lo ao agente.

### Os comandos são bloqueados

Os hooks de segurança podem bloquear operações fora da lista permitida. Revise o hook e permita somente o que o projeto realmente precisa.
