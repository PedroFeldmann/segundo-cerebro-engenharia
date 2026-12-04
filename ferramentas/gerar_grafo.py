"""Gera um SVG do grafo do cofre (sem o texto das notas): nós coloridos por tema, projetos reais em destaque.

Uso: python gerar_grafo.py <pasta-do-cofre> <saida.svg> [projeto-com-rotulo-acima]
Cores: lidas dos grupos de cor do grafo do Obsidian (.obsidian/graph.json)."""
import io, json, math, os, random, re, sys

BASE, SAIDA = sys.argv[1], sys.argv[2]
random.seed(7)
PROJ_ACIMA = sys.argv[3] if len(sys.argv) > 3 else ""
PASTAS = ["20-Fundamentos", "30-Documentos-e-SDD", "40-Dominio-e-Requisitos", "50-Modelagem-Visual",
          "60-Arquitetura", "70-Dados-e-Classes", "80-Seguranca-e-Testes", "85-Projeto-Estacionamento",
          "95-Consulta-Rapida"]
cfg = json.load(io.open(os.path.join(BASE, ".obsidian/graph.json"), encoding="utf-8"))
cor = {}
for g in cfg["colorGroups"]:
    q = g["query"].replace("path:", "")
    cor[q] = "#%06x" % g["color"]["rgb"]
cor.setdefault("95-Consulta-Rapida", "#cccccc")

nos, pasta_de = {}, {}
for p in PASTAS:
    for d, _, fs in os.walk(os.path.join(BASE, p)):
        for f in fs:
            if f.endswith(".md"):
                nos[f[:-3]] = io.open(os.path.join(d, f), encoding="utf-8").read()
                pasta_de[f[:-3]] = p
for f in ["Home.md", "Uso em Projetos.md"]:
    nos[f[:-3]] = io.open(os.path.join(BASE, f), encoding="utf-8").read()
    pasta_de[f[:-3]] = "hub"

arestas = set()
for n, t in nos.items():
    for alvo in re.findall(r"\[\[([^\]|#]+)", t):
        alvo = alvo.strip()
        if alvo in nos and alvo != n:
            arestas.add(tuple(sorted((n, alvo))))
    sec = re.search(r"^## Usado em\n(.*?)(?=^## |\Z)", t, re.S | re.M)
    if sec:
        for proj in set(re.findall(r"^- \*\*([^*]+)\*\*", sec.group(1), re.M)):
            pasta_de.setdefault("@" + proj, "proj")
            arestas.add((n, "@" + proj))

nomes = list(pasta_de)
idx = {n: i for i, n in enumerate(nomes)}
N = len(nomes)
W = H = 1000.0
pos = [[random.uniform(200, 800), random.uniform(200, 800)] for _ in range(N)]
k = math.sqrt(W * H / N) * 0.62
E = [(idx[a], idx[b]) for a, b in arestas]
t = W / 8
for it in range(400):
    disp = [[0.0, 0.0] for _ in range(N)]
    for i in range(N):
        xi, yi = pos[i]
        for j in range(i + 1, N):
            dx, dy = xi - pos[j][0], yi - pos[j][1]
            d2 = dx * dx + dy * dy + 0.01
            f = k * k / d2
            disp[i][0] += dx * f; disp[i][1] += dy * f
            disp[j][0] -= dx * f; disp[j][1] -= dy * f
    for a, b in E:
        dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
        d = math.sqrt(dx * dx + dy * dy) + 0.01
        f = d / k
        disp[a][0] -= dx * f; disp[a][1] -= dy * f
        disp[b][0] += dx * f; disp[b][1] += dy * f
    for i in range(N):  # gravidade leve para o centro
        disp[i][0] += (500 - pos[i][0]) * 0.02 * k / 10
        disp[i][1] += (500 - pos[i][1]) * 0.02 * k / 10
        dx, dy = disp[i]
        d = math.sqrt(dx * dx + dy * dy) + 0.01
        pos[i][0] += dx / d * min(d, t)
        pos[i][1] += dy / d * min(d, t)
    t = max(t * 0.985, 0.5)

xs = [p[0] for p in pos]; ys = [p[1] for p in pos]
mx, Mx, my, My = min(xs), max(xs), min(ys), max(ys)
SW, SH, PAD = 1200, 720, 60
def tr(p):
    return (PAD + (p[0] - mx) / (Mx - mx) * (SW - 2 * PAD - 260),
            PAD + (p[1] - my) / (My - my) * (SH - 2 * PAD))

grau = [0] * N
for a, b in E:
    grau[a] += 1; grau[b] += 1

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {SH}" width="{SW}" height="{SH}">',
       f'<rect width="{SW}" height="{SH}" rx="18" fill="#0d1117"/>',
       '<defs><radialGradient id="g"><stop offset="0" stop-color="#fff" stop-opacity=".35"/>'
       '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>']
for a, b in E:
    (x1, y1), (x2, y2) = tr(pos[a]), tr(pos[b])
    proj = nomes[b].startswith("@") or nomes[a].startswith("@")
    st = 'stroke="#4fe3ff" stroke-opacity=".35" stroke-dasharray="3 3"' if proj else 'stroke="#8b949e" stroke-opacity=".16"'
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {st} stroke-width="1"/>')
for i, n in enumerate(nomes):
    x, y = tr(pos[i])
    p = pasta_de[n]
    if p == "proj":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="26" fill="url(#g)"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#4fe3ff" stroke="#0d1117" stroke-width="2"/>')
        out.append(f'<text x="{x:.1f}" y="{y + (-22 if n == "@" + PROJ_ACIMA else 34):.1f}" fill="#4fe3ff" font-family="Segoe UI,Arial" font-size="16" '
                   f'font-weight="700" text-anchor="middle" stroke="#0d1117" stroke-width="5" paint-order="stroke">projeto real: {n[1:]}</text>')
        continue
    c = "#ffffff" if p == "hub" else cor.get(p, "#999")
    r = 2.5 + math.sqrt(grau[i]) * 1.15
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" fill-opacity=".92"/>')

legenda = [("Fundamentos", "20-Fundamentos"), ("Documentos e SDD", "30-Documentos-e-SDD"),
           ("Domínio e requisitos", "40-Dominio-e-Requisitos"), ("Modelagem visual", "50-Modelagem-Visual"),
           ("Arquitetura", "60-Arquitetura"), ("Dados e classes", "70-Dados-e-Classes"),
           ("Segurança e testes", "80-Seguranca-e-Testes"), ("Exemplo completo", "85-Projeto-Estacionamento"),
           ("Consulta rápida", "95-Consulta-Rapida")]
lx, ly = SW - 270, 90
out.append(f'<text x="{lx}" y="{ly - 30}" fill="#e6edf3" font-family="Segoe UI,Arial" font-size="18" font-weight="700">Mapa do cérebro</text>')
for i, (rot, p) in enumerate(legenda):
    y = ly + i * 30
    out.append(f'<circle cx="{lx + 8}" cy="{y - 5}" r="7" fill="{cor.get(p, "#999")}"/>')
    out.append(f'<text x="{lx + 24}" y="{y}" fill="#c9d1d9" font-family="Segoe UI,Arial" font-size="15">{rot}</text>')
y = ly + len(legenda) * 30 + 10
out.append(f'<line x1="{lx}" y1="{y - 5}" x2="{lx + 16}" y2="{y - 5}" stroke="#4fe3ff" stroke-dasharray="3 3" stroke-width="2"/>')
out.append(f'<text x="{lx + 24}" y="{y}" fill="#c9d1d9" font-family="Segoe UI,Arial" font-size="15">uso em projeto real</text>')
conceitos = sum(1 for n in nomes if pasta_de[n] not in ("hub", "proj"))
out.append(f'<text x="{lx}" y="{SH - 70}" fill="#8b949e" font-family="Segoe UI,Arial" font-size="14">{conceitos} notas · {len(E)} ligações</text>')
out.append(f'<text x="{lx}" y="{SH - 48}" fill="#8b949e" font-family="Segoe UI,Arial" font-size="14">tamanho do nó = nº de ligações</text>')
out.append("</svg>")
io.open(SAIDA, "w", encoding="utf-8").write("\n".join(out))
print(N, "nós", len(E), "arestas")
