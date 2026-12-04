"""Confere a camada "Usado em" entre este cofre e os projetos registrados em projetos.json.

Uso:
    python _ferramentas/checar_usos.py              # só confere
    python _ferramentas/checar_usos.py --registro   # confere e reescreve a tabela de "Uso em Projetos.md"

Dois tipos de projeto:
  - com "cofre": é um cofre do Obsidian; links para ele usam obsidian://open?vault=...&file=...
  - sem "cofre": é uma pasta comum (ex.: docs de um repositório); links para ele usam file:///<caminho>
Os projetos sempre linkam os conceitos daqui com obsidian://.

Regras conferidas:
  1. Todo link aponta para um projeto registrado e para um arquivo que existe.
  2. Ida e volta: se a nota de conceito diz "Usado em X", o arquivo X tem link de volta para o conceito,
     e se um arquivo de projeto linka um conceito, o conceito tem "Usado em" apontando para ele.
  3. Aviso: arquivo de projeto que cita "modelagem de software" sem nenhum link de conceito.
Sai com código 1 se houver erro (avisos não bloqueiam).
"""
import io
import json
import os
import re
import sys
from urllib.parse import quote, unquote

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(io.open(os.path.join(AQUI, "projetos.json"), encoding="utf-8"))
BASE_NOME = CFG["cofre_base"]["nome"]
BASE = CFG["cofre_base"]["caminho"]
PROJ = CFG["projetos"]
COFRE_PARA_PROJ = {p["cofre"]: k for k, p in PROJ.items() if p.get("cofre")}
LINK = re.compile(r"\[[^\]]*\]\((obsidian://open\?vault=([^&)]+)&file=([^)]+)|file:///([^)]+))\)")
NAVEGACAO = {"Home.md", "Uso em Projetos.md"}  # links de navegação, sem ida e volta
INICIO, FIM = "<!-- registro:inicio -->", "<!-- registro:fim -->"


def ler(p):
    return io.open(p, encoding="utf-8").read()


def norm(p):
    return os.path.normcase(os.path.normpath(p))


def arquivos(raiz, ignorar=(), incluir=None):
    for d, subdirs, nomes in os.walk(raiz):
        rel_d = os.path.relpath(d, raiz).replace(os.sep, "/")
        rel_d = "" if rel_d == "." else rel_d + "/"
        subdirs[:] = [s for s in subdirs if not s.startswith(".")
                      and not any((rel_d + s).startswith(i) for i in ignorar)]
        for a in nomes:
            rel = rel_d + a
            if a.endswith(".md") and (incluir is None or any(rel.startswith(i) for i in incluir)):
                yield rel


def resolver(m):
    """Link -> ("base", rel) | (chave_projeto, rel) | ("?", descrição)."""
    if m.group(2):
        v, f = unquote(m.group(2)), unquote(m.group(3))
        f = f if f.endswith(".md") else f + ".md"
        if v == BASE_NOME:
            return "base", f
        if v in COFRE_PARA_PROJ:
            return COFRE_PARA_PROJ[v], f
        return "?", f"cofre não registrado: {v}"
    caminho = os.path.normpath(unquote(m.group(4)))
    for k, p in PROJ.items():
        raiz = os.path.normpath(p["caminho"])
        if norm(caminho).startswith(norm(raiz) + os.sep):
            return k, caminho[len(raiz) + 1:].replace(os.sep, "/")
    return "?", f"pasta não registrada: {caminho}"


def link_para(chave, rel):
    p = PROJ[chave]
    if p.get("cofre"):
        return f"obsidian://open?vault={quote(p['cofre'], safe='')}&file={quote(rel[:-3], safe='')}"
    return "file:///" + quote((p["caminho"].rstrip("/") + "/" + rel), safe="/:")


def secao_usado_em(texto):
    m = re.search(r"^## Usado em\n(.*?)(?=^## |\Z)", texto, flags=re.S | re.M)
    return m.group(1) if m else ""


erros, avisos = [], []
ida = {}    # conceito_rel -> set((projeto, rel))   declarado no conceito
volta = {}  # (projeto, rel) -> set(conceito_rel)   declarado no projeto
descr = {}  # (conceito_rel, projeto, rel) -> texto da linha

for rel in arquivos(BASE, ["_ferramentas", "90-Templates"]):
    for linha in secao_usado_em(ler(os.path.join(BASE, rel))).splitlines():
        for m in LINK.finditer(linha):
            chave, alvo = resolver(m)
            if chave == "?":
                erros.append(f"{rel}: {alvo}")
                continue
            if chave == "base" or not os.path.exists(os.path.join(PROJ[chave]["caminho"], alvo)):
                erros.append(f"{rel}: arquivo do projeto não existe: {chave}/{alvo}")
                continue
            ida.setdefault(rel, set()).add((chave, alvo))
            descr[(rel, chave, alvo)] = linha.split(") · ", 1)[-1].strip()

for chave, p in PROJ.items():
    for rel in arquivos(p["caminho"], p.get("ignorar", []), p.get("incluir")):
        texto = ler(os.path.join(p["caminho"], rel))
        achou = False
        for m in LINK.finditer(texto):
            destino, alvo = resolver(m)
            if destino != "base":
                continue
            achou = True
            if not os.path.exists(os.path.join(BASE, alvo)):
                erros.append(f"[{chave}] {rel}: conceito não existe: {alvo}")
            elif alvo not in NAVEGACAO:
                volta.setdefault((chave, rel), set()).add(alvo)
        if not achou and re.search(r"modelagem de software", texto, re.I) and "emplate" not in rel:
            avisos.append(f"[{chave}] {rel}: cita a modelagem de software sem link de conceito")

for conceito, usos in ida.items():
    for chave, rel in usos:
        if conceito not in volta.get((chave, rel), set()):
            erros.append(f"sem volta: {conceito} diz 'Usado em' {chave}/{rel}, mas o arquivo não linka o conceito")
for (chave, rel), concs in volta.items():
    for c in concs:
        if (chave, rel) not in ida.get(c, set()):
            erros.append(f"sem ida: {chave}/{rel} linka {c}, mas o conceito não tem 'Usado em' para ele")

if "--registro" in sys.argv:
    linhas = ["| Conceito | Projeto | Onde | Como foi usado |", "|---|---|---|---|"]
    for conceito in sorted(ida, key=lambda c: os.path.basename(c).lower()):
        nome = os.path.basename(conceito)[:-3]
        for chave, rel in sorted(ida[conceito]):
            onde = os.path.basename(rel)[:-3]
            texto = descr[(conceito, chave, rel)].replace("|", "/")
            linhas.append(f"| [[{nome}]] | {chave} | [{onde}]({link_para(chave, rel)}) | {texto} |")
    reg = os.path.join(BASE, "Uso em Projetos.md")
    s = ler(reg)
    a, b = s.index(INICIO) + len(INICIO), s.index(FIM)
    s = s[:a] + "\n" + "\n".join(linhas) + "\n" + s[b:]
    io.open(reg, "w", encoding="utf-8", newline="\n").write(s)
    print(f"registro reescrito: {sum(len(v) for v in ida.values())} usos")

for e in erros:
    print("ERRO  ", e)
for a in avisos:
    print("AVISO ", a)
total = sum(len(v) for v in ida.values())
print(f"{total} usos em {len(ida)} conceitos; {len(erros)} erro(s), {len(avisos)} aviso(s)")
sys.exit(1 if erros else 0)
