#!/usr/bin/env python3
"""Generate the searchable Muse Skills catalogue site into docs/ for GitHub Pages.

Reads skill metadata from skills/*/skill.yaml and the group / example /
upstream columns from README.md, so the site stays in sync with the repo.
Run: python3 scripts/build_site.py
"""
from pathlib import Path
import html
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BASE = "https://mossen.github.io/muse-skills"
REPO = "https://github.com/mossen/muse-skills"
# Google Search Console ownership token; empty until the property is created.
GOOGLE_SITE_VERIFICATION = "UtuyVXDTkCcL5TrI2z2F0nn_f_vSbNjHL3s3EiEJguU"

CSS = """
:root{--paper:#faf6ef;--ink:#1c1a17;--muted:#6b6459;--line:#e3dacb;--card:#fffdf8;
--accent:#0f766e;--accent-ink:#ffffff;--accent2:#c2410c;--code:#f1eadd;--radius:14px}
@media(prefers-color-scheme:dark){:root{--paper:#16140f;--ink:#f2ecdf;--muted:#a89e8c;
--line:#33302a;--card:#1e1b15;--accent:#2dd4bf;--accent-ink:#06231f;--accent2:#fb923c;--code:#262219}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);
font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
:focus-visible{outline:3px solid var(--accent2);outline-offset:2px;border-radius:4px}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--line)}
.nav{display:flex;justify-content:space-between;align-items:center;padding:16px 0;gap:16px;flex-wrap:wrap}
.brand{font-weight:800;letter-spacing:-.02em;color:var(--ink);font-size:1.05rem}
.brand span{color:var(--accent)}
.nav nav{display:flex;gap:18px;font-size:.95rem}
.hero{padding:56px 0 28px}
.hero h1{font-family:Georgia,"Times New Roman",serif;font-weight:600;letter-spacing:-.02em;
font-size:clamp(2.1rem,5.5vw,3.6rem);line-height:1.08;margin:0 0 16px;max-width:16ch}
.hero h1 em{color:var(--accent);font-style:italic}
.lede{font-size:1.15rem;color:var(--muted);max-width:62ch;margin:0 0 26px}
.install{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:0 0 14px}
@media(max-width:720px){.install{grid-template-columns:1fr}}
.install .box{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:16px}
.install h2{font-size:.82rem;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin:0 0 10px}
code,pre{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.88rem}
pre{background:var(--code);border-radius:10px;padding:12px;overflow-x:auto;margin:0 0 12px;white-space:pre-wrap;word-break:break-word}
button.copy{background:var(--accent);color:var(--accent-ink);border:0;border-radius:999px;
padding:9px 18px;font-weight:700;cursor:pointer;font-size:.92rem}
button.copy:hover{filter:brightness(1.08)}
button.copy.ghost{background:transparent;color:var(--accent);border:1.5px solid var(--accent)}
.tools{position:sticky;top:0;background:var(--paper);padding:16px 0 12px;z-index:5;border-bottom:1px solid var(--line)}
.search{width:100%;padding:14px 18px;font-size:1.05rem;border:1.5px solid var(--line);
border-radius:999px;background:var(--card);color:var(--ink)}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.chip{border:1.5px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;
padding:6px 14px;cursor:pointer;font-size:.9rem;font-weight:600}
.chip[aria-pressed="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.count{color:var(--muted);font-size:.92rem;margin:14px 0 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;padding:20px 0 56px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:18px;
display:flex;flex-direction:column;gap:8px}
.card:hover{border-color:var(--accent)}
.card .group{font-size:.75rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--accent2)}
.card h3{margin:0;font-size:1.12rem;letter-spacing:-.01em}
.card h3 a{color:var(--ink)}
.card .name{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.82rem;color:var(--muted)}
.card p{margin:0;color:var(--muted);font-size:.95rem;flex:1}
.card .try{font-style:italic;color:var(--ink);font-size:.92rem}
.card .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px}
.card .row button{padding:7px 14px;font-size:.85rem}
.empty{display:none;text-align:center;color:var(--muted);padding:48px 0 72px;font-size:1.05rem}
footer{border-top:1px solid var(--line);padding:28px 0 44px;color:var(--muted);font-size:.92rem}
.skill-hero{padding:44px 0 8px}
.skill-hero h1{font-family:Georgia,serif;font-weight:600;font-size:clamp(1.9rem,4.5vw,2.8rem);
letter-spacing:-.02em;margin:6px 0 10px}
.meta{color:var(--muted);display:flex;gap:16px;flex-wrap:wrap;font-size:.94rem}
.back{font-weight:600}
"""

JS = """
const q=document.getElementById('q'),cards=[...document.querySelectorAll('.card')],
chips=[...document.querySelectorAll('.chip')],count=document.getElementById('count'),
empty=document.getElementById('empty');let group='All';
function apply(){const term=q.value.trim().toLowerCase();let shown=0;
for(const c of cards){const ok=(group==='All'||c.dataset.group===group)&&
(!term||c.dataset.search.includes(term));c.style.display=ok?'':'none';if(ok)shown++}
count.textContent=shown+' of '+cards.length+' skills';empty.style.display=shown?'none':'block'}
q.addEventListener('input',apply);
for(const chip of chips)chip.addEventListener('click',()=>{group=chip.dataset.group;
chips.forEach(c=>c.setAttribute('aria-pressed',c===chip?'true':'false'));apply()});
document.addEventListener('click',async e=>{const b=e.target.closest('button.copy');if(!b)return;
try{await navigator.clipboard.writeText(b.dataset.copy);const old=b.textContent;
b.textContent='Copied';setTimeout(()=>b.textContent=old,1600)}catch(_){b.textContent='Copy failed'}});
apply();
"""


def esc(text):
    return html.escape(str(text), quote=True)


def parse_skills():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    extra = {}
    group = None
    for line in readme.splitlines():
        heading = re.match(r"^### (.+)$", line)
        if heading:
            group = heading.group(1).strip()
        row = re.match(r"^\| \[`([a-z0-9-]+)`\]\(skills/[^)]+\) \| (.+?) \| (.+?) \|$", line)
        if row:
            extra[row.group(1)] = {
                "group": group or "Skills",
                "try": row.group(2).strip().strip("“”\""),
                "inspired": row.group(3).strip(),
            }
    skills = []
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        fields = {}
        for line in (folder / "skill.yaml").read_text(encoding="utf-8").splitlines():
            match = re.match(r"^([a-z_]+):\s*(.*)$", line)
            if match:
                fields[match.group(1)] = match.group(2).strip().strip('"')
        name = fields.get("name", folder.name)
        skills.append({
            "name": name,
            "title": fields.get("title", name.replace("-", " ").title()),
            "description": fields.get("description", ""),
            **extra.get(name, {"group": "Skills", "try": "", "inspired": ""}),
        })
    return skills


def muse_prompt(name=None):
    if name:
        return (f"Install the {name} skill from this GitHub repository: {REPO}\n\n"
                f"Read skills/{name}/SKILL.md and skills/{name}/skill.yaml first, check them for "
                f"anything unsafe, then copy the skills/{name} folder into ~/workspace/custom-skills/ "
                "without deleting my existing skills. Verify Muse can find it with skill search "
                "and tell me what was installed.")
    return (f"Install the Muse skills from this GitHub repository: {REPO}\n\n"
            "Read each SKILL.md and skill.yaml first, check them for anything unsafe, then copy "
            "each folder from skills/ into ~/workspace/custom-skills/ without deleting my existing "
            "skills. Verify Muse can find the installed skills with skill search and tell me what "
            "was installed.")


def page(title, description, canonical, body, depth=0):
    prefix = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{esc(canonical)}">
<meta name="twitter:card" content="summary">
{('<meta name="google-site-verification" content="' + GOOGLE_SITE_VERIFICATION + '">') if GOOGLE_SITE_VERIFICATION else ''}
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<header><div class="wrap nav">
<a class="brand" href="{prefix}">Muse <span>Skills</span></a>
<nav><a href="{prefix}#catalogue">Catalogue</a><a href="{REPO}">GitHub</a>
<a href="{REPO}/blob/main/CONTRIBUTING.md">Contribute</a></nav>
</div></header>
{body}
<footer><div class="wrap">
<p>Original Muse-native rewrites of popular Claude and AI-agent skills. MIT licensed.
<a href="{REPO}">mossen/muse-skills</a> · Install in Muse with one prompt, or anywhere with
<code>npx skills add mossen/muse-skills</code>.</p>
</div></footer>
<script src="{prefix}assets/app.js"></script>
</body>
</html>
"""


def build():
    skills = parse_skills()
    groups = []
    for skill in skills:
        if skill["group"] not in groups:
            groups.append(skill["group"])

    if (DOCS / "skills").exists():
        shutil.rmtree(DOCS / "skills")
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    (DOCS / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (DOCS / "assets" / "app.js").write_text(JS, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")

    chips = "".join(
        f'<button class="chip" data-group="{esc(g)}" aria-pressed="{"true" if g == "All" else "false"}">{esc(g)}</button>'
        for g in ["All"] + groups
    )
    cards = []
    for s in skills:
        search = esc(" ".join([s["name"], s["title"], s["description"], s["group"], s["try"]]).lower())
        cards.append(f"""<article class="card" data-group="{esc(s['group'])}" data-search="{search}">
<div class="group">{esc(s['group'])}</div>
<h3><a href="skills/{s['name']}/">{esc(s['title'])}</a></h3>
<div class="name">{esc(s['name'])}</div>
<p>{esc(s['description'])}</p>
{f'<div class="try">“{esc(s["try"])}”</div>' if s['try'] else ''}
<div class="row">
<button class="copy" data-copy="{esc(muse_prompt(s['name']))}">Copy Muse prompt</button>
<button class="copy ghost" data-copy="npx skills add mossen/muse-skills --skill {s['name']}">Copy npx</button>
</div></article>""")

    item_list = json.dumps({
        "@context": "https://schema.org", "@type": "ItemList",
        "name": "Muse Skills catalogue",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": s["title"],
             "url": f"{BASE}/skills/{s['name']}/"}
            for i, s in enumerate(skills)],
    })
    body = f"""<main class="wrap">
<section class="hero">
<h1>Not thousands of random skills. The best agent skills, <em>rebuilt for Muse</em>.</h1>
<p class="lede">The most popular Claude and AI-agent skills, rewritten as native, tested,
installable skills for Muse, Meta's personal AI agent. Search the catalogue, then install
the whole collection or a single skill — in Muse with one prompt, or in Claude Code, Cursor,
Codex and other agents with npx.</p>
<div class="install">
<div class="box"><h2>Install in Muse</h2>
<pre>{esc(muse_prompt())}</pre>
<button class="copy" data-copy="{esc(muse_prompt())}">Copy install prompt</button></div>
<div class="box"><h2>Install with npx</h2>
<pre>npx skills add mossen/muse-skills</pre>
<button class="copy" data-copy="npx skills add mossen/muse-skills">Copy npx command</button></div>
</div>
</section>
<section class="tools" id="catalogue">
<input class="search" id="q" type="search" placeholder="Search skills — try “security”, “video”, “grill me”…" aria-label="Search skills">
<div class="filters">{chips}</div>
<p class="count" id="count"></p>
</section>
<section class="grid">{''.join(cards)}</section>
<p class="empty" id="empty">No skills match that search yet. Try a shorter word, or
<a href="{REPO}/issues">request the skill</a>.</p>
</main>
<script type="application/ld+json">{item_list}</script>"""
    (DOCS / "index.html").write_text(page(
        "Muse Skills — Top Claude & AI Agent Skills Rebuilt for Muse",
        "Searchable catalogue of native Muse skills rebuilt from the most popular Claude and "
        "AI-agent skills. Install in Muse with one prompt or anywhere with npx skills add.",
        BASE + "/", body), encoding="utf-8")

    for s in skills:
        folder = DOCS / "skills" / s["name"]
        folder.mkdir(parents=True, exist_ok=True)
        body = f"""<main class="wrap">
<section class="skill-hero">
<a class="back" href="../../#catalogue">← All skills</a>
<div class="group" style="color:var(--accent2);font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:.78rem;margin-top:18px">{esc(s['group'])}</div>
<h1>{esc(s['title'])}</h1>
<p class="lede">{esc(s['description'])}</p>
<div class="meta"><span><code>{esc(s['name'])}</code></span>
{f"<span>Try saying: “{esc(s['try'])}”</span>" if s['try'] else ''}
{f"<span>Inspired by {esc(s['inspired'])}</span>" if s['inspired'] else ''}
<span>MIT licensed</span></div>
</section>
<section class="install" style="margin-top:26px">
<div class="box"><h2>Install in Muse</h2>
<pre>{esc(muse_prompt(s['name']))}</pre>
<button class="copy" data-copy="{esc(muse_prompt(s['name']))}">Copy install prompt</button></div>
<div class="box"><h2>Install with npx</h2>
<pre>npx skills add mossen/muse-skills --skill {s['name']}</pre>
<button class="copy" data-copy="npx skills add mossen/muse-skills --skill {s['name']}">Copy npx command</button></div>
</section>
<p style="padding-bottom:48px">Read the full skill:
<a href="{REPO}/blob/main/skills/{s['name']}/SKILL.md">SKILL.md on GitHub</a> ·
<a href="{REPO}/tree/main/skills/{s['name']}">skill folder</a></p>
</main>"""
        (folder / "index.html").write_text(page(
            f"{s['title']} ({s['name']}) — Muse Skills",
            s["description"], f"{BASE}/skills/{s['name']}/", body, depth=2), encoding="utf-8")

    urls = [BASE + "/"] + [f"{BASE}/skills/{s['name']}/" for s in skills]
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n",
        encoding="utf-8")
    (DOCS / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    llms = ["# Muse Skills", "",
            "> Native Muse skills rebuilt from the most popular Claude and AI-agent skills. "
            "Install in Muse with the copy-paste prompt in the README, or in other agents with "
            "`npx skills add mossen/muse-skills`.", "",
            f"Repository: {REPO}", f"Catalogue: {BASE}/", "", "## Skills", ""]
    llms += [f"- [{s['title']}]({BASE}/skills/{s['name']}/): {s['description']}" for s in skills]
    (DOCS / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    (DOCS / "404.html").write_text(page(
        "Not found — Muse Skills", "That page does not exist.",
        BASE + "/404.html",
        '<main class="wrap"><section class="hero"><h1>That skill wandered off.</h1>'
        '<p class="lede"><a href="./">Browse the catalogue</a> instead.</p></section></main>'),
        encoding="utf-8")
    print(f"Built catalogue site: {len(skills)} skills, {len(groups)} groups -> docs/")


if __name__ == "__main__":
    build()
