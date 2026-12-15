"""Instala os agentes e hooks deste repositorio em ~/.claude (Windows, Linux e macOS).

Uso: python instalar.py
Pode ser executado de novo sempre que o repositorio for atualizado.
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
DESTINO = Path.home() / ".claude"
# Linha "command:" de um agente que chama um hook Python instalado em .claude/hooks
LINHA_HOOK = re.compile(r"^(\s*(?:-\s*)?command:).*[/\\]\.claude[/\\]hooks[/\\]([\w.-]+\.py).*$", re.M)


def comando_hook(nome):
    caminho = (DESTINO / "hooks" / nome).as_posix()
    python = "python" if sys.platform == "win32" else "python3"
    return f"'{python} \"{caminho}\"'"


def instalar(origem, destino, conteudo):
    if destino.exists() and destino.read_bytes() != conteudo:
        copia = destino.with_name(destino.name + ".bak")
        copia.write_bytes(destino.read_bytes())
        print(f"  (versao anterior guardada em {copia})")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(conteudo)
    print(f"OK  {origem.relative_to(REPO).as_posix()} -> {destino}")


def main():
    hooks = sorted((REPO / "hooks").glob("*.py"))
    agentes = sorted((REPO / "agents").glob("*.md"))
    faltando = set()

    for hook in hooks:
        instalar(hook, DESTINO / "hooks" / hook.name, hook.read_bytes())

    for agente in agentes:
        texto = agente.read_bytes().decode("utf-8-sig")
        for _, nome in LINHA_HOOK.findall(texto):
            if not (DESTINO / "hooks" / nome).exists():
                faltando.add(f"{agente.name} precisa do hook {nome}, que nao esta em hooks/")
        texto = LINHA_HOOK.sub(lambda m: f"{m[1]} {comando_hook(m[2])}", texto)
        instalar(agente, DESTINO / "agents" / agente.name, texto.encode("utf-8"))

    for aviso in sorted(faltando):
        print(f"ATENCAO: {aviso}")
    print(f"\n{len(agentes)} agente(s) e {len(hooks)} hook(s) instalados.")
    return 1 if faltando else 0


if __name__ == "__main__":
    sys.exit(main())
