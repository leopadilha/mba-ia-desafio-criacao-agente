"""Checagens estáticas do repositório. Uso: python checar_repo.py [--final]"""

import re
import subprocess
import sys
import tomllib
from pathlib import Path

BASE = "be87e1d"  # commit com o enunciado e os dados originais
RAIZ = Path(__file__).resolve().parents[4]
FINAL = "--final" in sys.argv[1:]
falhas = 0


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8"
    )


def relatar(ok, item, detalhe=""):
    """ok: True passou, False falhou, None ainda não criado."""
    global falhas
    if ok is False or (ok is None and FINAL):
        falhas += 1
    rotulo = {True: "PASSOU", False: "FALHOU", None: "PENDENTE"}[ok]
    print(f"{rotulo:8} {item}" + (f": {detalhe}" if detalhe else ""))


def checar_dados():
    diff = git("diff", "--name-only", BASE, "--", "dados")
    novos = git("ls-files", "--others", "--", "dados")
    if diff.returncode or novos.returncode:
        relatar(False, "dados/ igual ao commit base", (diff.stderr + novos.stderr).strip())
        return
    mudancas = (diff.stdout + novos.stdout).split()
    relatar(not mudancas, "dados/ igual ao commit base", ", ".join(mudancas))


def checar_segredos():
    versionados = git("ls-files").stdout.splitlines()
    envs = [f for f in versionados if Path(f).name == ".env"]
    relatar(not envs, ".env fora do Git", ", ".join(envs))
    # -l lista só os arquivos, para não imprimir a chave.
    # Formatos de chave do Google: "AIza..." e "AQ....".
    busca = git("grep", "-lE", r"AIza[0-9A-Za-z_-]{35}|AQ\.[0-9A-Za-z_-]{30,}")
    if busca.returncode > 1:
        relatar(False, "nenhuma chave Google versionada", busca.stderr.strip())
    else:
        achados = busca.stdout.split()
        relatar(not achados, "nenhuma chave Google versionada", ", ".join(achados))


def checar_env_example():
    arquivo = RAIZ / ".env.example"
    if not arquivo.exists():
        relatar(None, ".env.example")
        return
    linhas = arquivo.read_text(encoding="utf-8").splitlines()
    pares = [l.split("=", 1) for l in linhas if "=" in l and not l.lstrip().startswith("#")]
    com_valor = [nome.strip() for nome, valor in pares if valor.strip()]
    relatar(bool(pares) and not com_valor, ".env.example só com nomes", ", ".join(com_valor))


def checar_adk():
    arquivo = RAIZ / "pyproject.toml"
    if not arquivo.exists():
        relatar(None, "versão exata do ADK")
    else:
        projeto = tomllib.loads(arquivo.read_text(encoding="utf-8")).get("project", {})
        deps = [d for d in projeto.get("dependencies", []) if re.match(r"google-adk\b", d)]
        m = re.fullmatch(r"google-adk(?:\[.*\])?\s*==\s*2\.(\d+)\.\d+", deps[0]) if deps else None
        relatar(bool(m and int(m[1]) >= 2), "ADK fixado, 2.2.0 ou maior na série 2", ", ".join(deps))
    for nome in ("pyproject.toml", "uv.lock"):
        versionado = git("ls-files", "--", nome).stdout.strip()
        relatar(True if versionado else None, f"{nome} versionado")


checar_dados()
checar_segredos()
checar_env_example()
checar_adk()
sys.exit(1 if falhas else 0)
