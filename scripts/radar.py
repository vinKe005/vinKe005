"""Gera assets/skills-radar.svg: radar de skills calculado a partir dos commits por repositório."""
import json, math, os, re, urllib.request

USER = os.environ.get("USER_NAME", "vinKe005")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
cfg = json.load(open(os.path.join(os.path.dirname(__file__), "skills.json"), encoding="utf-8"))


def count_commits(repo):
    url = f"https://api.github.com/repos/{USER}/{repo}/commits?author={USER}&per_page=1"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req) as r:
        link = r.headers.get("Link") or ""
        m = re.search(r'page=(\d+)>; rel="last"', link)
        return int(m.group(1)) if m else len(json.load(r))


skills = cfg["skills"]
score = {s: 0 for s in skills}
for repo, info in cfg["repos"].items():
    n = info.get("commits", 0)
    if not info.get("private"):
        try:
            n = count_commits(repo)
        except Exception as e:  # repo renomeado/removido: usa o valor salvo
            print("aviso:", repo, e)
    for s in info["skills"]:
        score[s] += n

# escala log: 0 commits = 0, 150+ commits = 10
val = {s: min(10, round(10 * math.log1p(v) / math.log1p(150), 1)) for s, v in score.items()}
print(score, val)

W, H, cx, cy, R = 640, 510, 320, 285, 160
GREEN = "#00ff9c"
n = len(skills)


def pt(i, r):
    a = -math.pi / 2 + 2 * math.pi * i / n
    return cx + r * math.cos(a), cy + r * math.sin(a)


parts = [f'<rect width="{W}" height="{H}" rx="14" fill="#0d1117"/>',
         f'<text x="{cx}" y="38" text-anchor="middle" font-size="20" font-weight="700" fill="#fff">Radar de skills</text>',
         f'<text x="{cx}" y="58" text-anchor="middle" font-size="11" fill="#8b949e">calculado pelos meus commits · atualiza sozinho</text>']
for k in range(1, 6):
    ring = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, R * k / 5) for i in range(n)))
    parts.append(f'<polygon points="{ring}" fill="none" stroke="#30363d"/>')
for i, s in enumerate(skills):
    x, y = pt(i, R)
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#30363d"/>')
    lx, ly = pt(i, R + 26)
    anchor = "middle" if abs(lx - cx) < 5 else ("start" if lx > cx else "end")
    parts.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="{anchor}" font-size="13" fill="#c9d1d9">{s} '
                 f'<tspan fill="{GREEN}" font-weight="700">{val[s]}</tspan></text>')
poly = [pt(i, R * val[s] / 10) for i, s in enumerate(skills)]
pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in poly)
parts.append(f'<polygon points="{pts}" fill="{GREEN}" fill-opacity=".25" stroke="{GREEN}" stroke-width="2.5">'
             f'<animate attributeName="fill-opacity" values=".15;.35;.15" dur="4s" repeatCount="indefinite"/></polygon>')
parts += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{GREEN}"/>' for x, y in poly]

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Segoe UI,Ubuntu,sans-serif">{"".join(parts)}</svg>')
os.makedirs("assets", exist_ok=True)
open("assets/skills-radar.svg", "w", encoding="utf-8").write(svg)
