import re, glob

# Encolhe cada bloquinho do calendário (rect id="c-...") de 20x20 para 14x14,
# mantendo o centro — o vão entre os bloquinhos sobe de 2px para 8px.
padrao = re.compile(
    r'<rect id="c-(\d+)-(\d+)" x="([\d.]+)" y="([\d.]+)" width="20" height="20" rx="5"'
)

def encolher(m):
    x = float(m.group(3)) + 3
    y = float(m.group(4)) + 3
    return (
        f'<rect id="c-{m.group(1)}-{m.group(2)}" x="{x:g}" y="{y:g}" '
        f'width="14" height="14" rx="4"'
    )

for caminho in glob.glob("dist/*.svg"):
    with open(caminho, encoding="utf-8") as f:
        conteudo = f.read()
    novo, n = padrao.subn(encolher, conteudo)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(novo)
    print(caminho, "bloquinhos ajustados:", n)
