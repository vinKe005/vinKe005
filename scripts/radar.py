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

W, H, cx, cy, R = 760, 470, 380, 270, 200
TILT = 0.55          # achatamento vertical -> visão em perspectiva
DEPTH = 18           # espessura da "peça" 3D
GREEN = "#00ff9c"
n = len(skills)


def pt(i, r, dz=0):
    a = -math.pi / 2 + 2 * math.pi * i / n
    return cx + r * math.cos(a), cy + r * math.sin(a) * TILT + dz


def poly(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


center = poly([(cx, cy)] * n)
parts = ['<defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/>'
         '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
         f'<linearGradient id="top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity=".55"/>'
         f'<stop offset="1" stop-color="{GREEN}" stop-opacity=".15"/></linearGradient>'
         '<radialGradient id="floor"><stop offset="0" stop-color="#00ff9c" stop-opacity=".12"/><stop offset="1" stop-color="#00ff9c" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="#0d1117"/>',
         f'<text x="{cx}" y="38" text-anchor="middle" font-size="20" font-weight="700" fill="#fff">Radar de skills</text>',
         f'<text x="{cx}" y="58" text-anchor="middle" font-size="11" fill="#8b949e">calculado pelos meus commits · atualiza sozinho</text>',
         f'<ellipse cx="{cx}" cy="{cy + DEPTH}" rx="{R + 40}" ry="{(R + 40) * TILT}" fill="url(#floor)"/>']
# grade em perspectiva
for k in range(1, 6):
    parts.append(f'<polygon points="{poly(pt(i, R * k / 5) for i in range(n))}" fill="none" stroke="#30363d"/>')
for i in range(n):
    x, y = pt(i, R)
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#30363d"/>')
# varredura de radar girando
sx, sy = cx + R, cy
parts.append(f'<g opacity=".5"><line x1="{cx}" y1="{cy}" x2="{cx + R}" y2="{cy}" stroke="{GREEN}" stroke-width="1.5">'
             f'<animate attributeName="x2" values="{";".join(f"{cx + R*math.cos(t/24*2*math.pi):.1f}" for t in range(25))}" dur="6s" repeatCount="indefinite"/>'
             f'<animate attributeName="y2" values="{";".join(f"{cy + R*TILT*math.sin(t/24*2*math.pi):.1f}" for t in range(25))}" dur="6s" repeatCount="indefinite"/></line></g>')

final = [pt(i, R * val[s] / 10) for i, s in enumerate(skills)]
alt = [pt(i, R * val[s] / 10 * (0.86 if i % 2 else 1.06)) for i, s in enumerate(skills)]
loop = 'begin="1.6s" dur="5s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"'
parts.append('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -8;0 0" dur="4s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/>')
grow = 'dur="1.6s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1"'
# laterais (extrusão) — camadas empilhadas dão volume
for d in range(DEPTH, 0, -2):
    shade = 0.10 + 0.25 * (1 - d / DEPTH)
    pts = poly((x, y + d) for x, y in final)
    parts.append(f'<polygon points="{center}" fill="{GREEN}" fill-opacity="{shade * .5:.2f}" stroke="{GREEN}" stroke-opacity="{shade:.2f}">'
                 f'<animate attributeName="points" from="{center}" to="{pts}" {grow}/>'
                 f'<animate attributeName="points" values="{pts};{poly((x, y + d) for x, y in alt)};{pts}" {loop}/></polygon>')
# tampa superior com brilho pulsando
parts.append(f'<g filter="url(#glow)"><polygon points="{center}" fill="url(#top)" stroke="{GREEN}" stroke-width="2.5">'
             f'<animate attributeName="points" from="{center}" to="{poly(final)}" {grow}/>'
             f'<animate attributeName="points" values="{poly(final)};{poly(alt)};{poly(final)}" {loop}/>'
             f'<animate attributeName="fill-opacity" values="1;.6;1" dur="3s" begin="1.6s" repeatCount="indefinite"/></polygon></g>')
for (x, y), (ax, ay) in zip(final, alt):
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#fff" stroke="{GREEN}" stroke-width="2">'
                 f'<animate attributeName="cx" from="{cx}" to="{x:.1f}" {grow}/><animate attributeName="cy" from="{cy}" to="{y:.1f}" {grow}/>'
                 f'<animate attributeName="cx" values="{x:.1f};{ax:.1f};{x:.1f}" {loop}/><animate attributeName="cy" values="{y:.1f};{ay:.1f};{y:.1f}" {loop}/>'
                 f'<animate attributeName="r" values="4.5;6;4.5" dur="2s" begin="1.6s" repeatCount="indefinite"/></circle>')
parts.append('</g>')
# partículas subindo
import random
random.seed(7)
for k in range(18):
    px = cx + random.uniform(-R, R); py = cy + random.uniform(-R * TILT, R * TILT); d = random.uniform(3, 7)
    parts.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{random.uniform(1, 2.2):.1f}" fill="{GREEN}" opacity="0">'
                 f'<animate attributeName="cy" values="{py:.0f};{py - 70:.0f}" dur="{d:.1f}s" begin="-{random.uniform(0, d):.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;.8;0" dur="{d:.1f}s" begin="-{random.uniform(0, d):.1f}s" repeatCount="indefinite"/></circle>')
# rótulos
for i, s in enumerate(skills):
    lx, ly = pt(i, R + 34)
    if i == 0:
        ly -= 6
    anchor = "middle" if abs(lx - cx) < 5 else ("start" if lx > cx else "end")
    parts.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="{anchor}" font-size="13" fill="#c9d1d9">{s} '
                 f'<tspan fill="{GREEN}" font-weight="700">{val[s]}</tspan></text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Segoe UI,Ubuntu,sans-serif">{"".join(parts)}</svg>')
os.makedirs("assets", exist_ok=True)
open("assets/skills-radar.svg", "w", encoding="utf-8").write(svg)
