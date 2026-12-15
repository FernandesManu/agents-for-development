#!/usr/bin/env python3
"""Hook PreToolUse do sub-agente auditor-branch.

Libera apenas os comandos Bash da lista abaixo e bloqueia todo o resto,
inclusive comandos encadeados (;, &&, |) e redirecionamentos (>).
Funciona em qualquer modo de permissão da sessão principal.
Saída 2 = comando bloqueado (a mensagem em stderr volta para o agente).
"""
import json
import re
import shlex
import sys

PERMITIDOS = [
    r"git status( .*)?",
    r"git diff( .*)?",
    r"git log( .*)?",
    r"git show( .*)?",
    r"git rev-parse( .*)?",
    r"git merge-base( .*)?",
    r"git ls-files( .*)?",
    r"git add -A",
    r"git commit -m .+",
    r"poetry run python tasks/format\.py",
    r"poetry run pytest .+",
    r"poetry run python \./entrypoint/main\.py( .*)?",
]

OPERADORES = {";", "&", "&&", "|", "||", ">", ">>", "<", "<<", "(", ")"}


def bloquear(motivo: str) -> None:
    print(f"BLOQUEADO pelo auditor_bash_guard: {motivo}", file=sys.stderr)
    sys.exit(2)


def main() -> None:
    dados = json.load(sys.stdin)
    comando = (dados.get("tool_input") or {}).get("command", "").strip()

    if not comando:
        bloquear("comando vazio.")
    if "\n" in comando or "`" in comando or "$(" in comando:
        bloquear("quebra de linha, crase ou $( ) não são permitidos.")

    try:
        lexer = shlex.shlex(comando, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        bloquear("comando com aspas mal fechadas.")

    if any(t in OPERADORES for t in tokens):
        bloquear("encadear comandos ou redirecionar saída não é permitido. Rode um comando por vez.")

    if "--amend" in tokens:
        bloquear("git commit --amend não é permitido.")
    if any(t.startswith("--output") for t in tokens):
        bloquear("--output grava arquivo e não é permitido.")

    if not any(re.fullmatch(p, comando) for p in PERMITIDOS):
        bloquear(f"comando fora da lista permitida: {comando}")

    sys.exit(0)


if __name__ == "__main__":
    main()
