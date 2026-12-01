"""Gera assets/trophies.svg com troféus calculados pela API REST do GitHub."""
import json, os, urllib.request

USER = os.environ.get("USER_NAME", "vinKe005")
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


user = get(f"https://api.github.com/users/{USER}")
repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner")
own = [r for r in repos if not r["fork"]]
stars = sum(r["stargazers_count"] for r in own)
langs = {r["language"] for r in own if r["language"]}
commits = get(f"https://api.github.com/search/commits?q=author:{USER}&per_page=1")["total_count"]
years = 2026 - int(user["created_at"][:4])


def rank(v, steps):
    for letter, lim in zip(["S", "A", "B", "C"], steps):
        if v >= lim:
            return letter
    return "—"


trophies = [
    ("Commits", commits, rank(commits, [500, 200, 100, 20])),
    ("Repositórios", len(own) + len(repos) - len(own), rank(len(repos), [30, 15, 10, 3])),
    ("Linguagens", len(langs), rank(len(langs), [8, 5, 3, 1])),
    ("Estrelas", stars, rank(stars, [100, 30, 10, 1])),
    ("Seguidores", user["followers"], rank(user["followers"], [100, 30, 10, 1])),
    ("Anos no GitHub", max(years, 1), rank(years, [6, 4, 2, 1])),
]
color = {"S": "#00ff9c", "A": "#3ddc97", "B": "#e3b341", "C": "#c9d1d9", "—": "#6e7681"}

W, H = 130, 150
cards = []
for i, (name, val, r) in enumerate(trophies):
    x, c = i * (W + 10), color[r]
    cards.append(f'''<g transform="translate({x},0)">
<rect width="{W}" height="{H}" rx="12" fill="#0d1117" stroke="#203a43"/>
<text x="{W-14}" y="24" text-anchor="end" font-size="14" font-weight="700" fill="{c}">{r}</text>
<g transform="translate({W/2-18},22)" fill="none" stroke="{c}" stroke-width="2.5" stroke-linejoin="round">
<path d="M8 2h20v12a10 10 0 0 1-20 0z" fill="{c}" fill-opacity=".15"/><path d="M8 6H2v3a7 7 0 0 0 7 7M28 6h6v3a7 7 0 0 1-7 7M18 24v8M10 36h16"/></g>
<text x="{W/2}" y="96" text-anchor="middle" font-size="22" font-weight="700" fill="#fff">{val}</text>
<text x="{W/2}" y="122" text-anchor="middle" font-size="12" fill="#8b949e">{name}</text></g>''')
w = len(trophies) * (W + 10) - 10
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" font-family="Segoe UI,Ubuntu,sans-serif">{"".join(cards)}</svg>'
os.makedirs("assets", exist_ok=True)
open("assets/trophies.svg", "w").write(svg)
print("ok", trophies)
