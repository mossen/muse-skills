#!/usr/bin/env python3
"""Generate the searchable Muse Skills catalogue site into docs/ for static hosting.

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
BASE = "https://muse-skills.netlify.app"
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
.nav{display:flex;justify-content:space-between;align-items:center;padding:16px 20px;gap:16px;flex-wrap:wrap}
.brand{font-weight:800;letter-spacing:-.02em;color:var(--ink);font-size:1.05rem}
.brand span{color:var(--accent)}
.nav nav{display:flex;gap:18px;font-size:.95rem}
.hero{padding:56px 0 28px}
.hero h1{font-family:Georgia,"Times New Roman",serif;font-weight:600;letter-spacing:-.02em;
font-size:clamp(2.1rem,5.5vw,3.6rem);line-height:1.08;margin:0 0 16px;max-width:16ch}
.hero h1 em{color:var(--accent);font-style:italic}
.lede{font-size:1.15rem;color:var(--muted);max-width:52ch;margin:0 0 26px}
.intro{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:48px;align-items:center}
.intro h1{max-width:none;font-size:clamp(2.1rem,4.4vw,3.25rem)}
.intro h1 em{display:block}
.intro h1 .kicker{display:block;font-size:.46em;line-height:1.3;color:var(--muted);letter-spacing:0;margin-bottom:12px}
.hero-art{width:100%;height:auto;max-width:420px;justify-self:end;margin-bottom:26px}
.hero-art .ink{fill:var(--ink)}.hero-art .paper{fill:var(--paper)}.hero-art .muted{fill:var(--muted)}
.hero-art .accent{fill:var(--accent)}.hero-art .on-accent{stroke:var(--accent-ink)}
.hero-art .card-bg{fill:var(--card);stroke:var(--line);stroke-width:1.5}
.hero-art .flow{fill:none;stroke:var(--accent2);stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.hero-art .rule{stroke:var(--line);stroke-width:1.5}
.hero-art text{font-size:15px}
.hero-art .mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-weight:700}
@media(max-width:860px){.intro{grid-template-columns:1fr}.hero-art{display:none}}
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
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
code{overflow-wrap:anywhere}
.doc{max-width:72ch;padding:8px 0 8px}
.doc h2{font-size:1.25rem;margin:28px 0 8px}
.doc li{margin:0 0 6px}
.doc table{display:block;overflow-x:auto;border-collapse:collapse}
.doc th,.doc td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}
.related{padding:8px 0 40px}
.related ul{display:flex;flex-wrap:wrap;gap:6px 18px;padding:0;list-style:none}
@media(max-width:720px){.filters{flex-wrap:nowrap;overflow-x:auto;padding:4px}.chip{flex:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = """
const q=document.getElementById('q'),cards=[...document.querySelectorAll('.card')],
chips=[...document.querySelectorAll('.chip')],count=document.getElementById('count'),
empty=document.getElementById('empty');let group='All';
function apply(){const words=q.value.trim().toLowerCase().split(' ').filter(Boolean);let shown=0;
for(const c of cards){const ok=(group==='All'||c.dataset.group===group)&&
words.every(w=>c.dataset.search.includes(w));c.style.display=ok?'':'none';if(ok)shown++}
count.textContent=shown+' of '+cards.length+' skills';empty.style.display=shown?'none':'block'}
if(q){q.addEventListener('input',apply);
for(const chip of chips)chip.addEventListener('click',()=>{group=chip.dataset.group;
chips.forEach(c=>c.setAttribute('aria-pressed',c===chip?'true':'false'));apply()});
apply();}
document.addEventListener('click',async e=>{const b=e.target.closest('button.copy');if(!b)return;
try{await navigator.clipboard.writeText(b.dataset.copy);const old=b.textContent;
b.textContent='Copied';setTimeout(()=>b.textContent=old,1600)}catch(_){b.textContent='Copy failed'}});
"""


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="14" fill="#0f766e"/>'
           '<path d="M14 46V18l18 18 18-18v28" fill="none" stroke="#faf6ef" stroke-width="7" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg>\n')


def hero_step(y, label):
    return (f'<circle class="accent" cx="56" cy="{y}" r="10"/>'
            f'<path class="on-accent" d="M51 {y}l3.5 3.5 6.5-7" fill="none" stroke-width="2.2" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text class="ink" x="76" y="{y + 5}">{label}</text>')


# Shows the product in one picture: a plain-words request loads a matching skill.
# The three steps are the real section headings of that skill.
HERO_ART = (
    '<svg class="hero-art" viewBox="0 0 420 360" role="img" '
    'aria-label="You ask Muse to grill you on a business plan, and it loads the matching skill">'
    '<rect class="ink" x="96" y="8" width="316" height="52" rx="26"/>'
    '<text class="paper" x="254" y="39" text-anchor="middle">“Grill me on this business plan”</text>'
    '<path class="flow" d="M254 72v44" stroke-dasharray="2 8"/>'
    '<path class="flow" d="M245 110l9 10 9-10"/>'
    '<text class="muted" x="238" y="100" text-anchor="end">Muse finds the skill</text>'
    '<rect class="card-bg" x="44" y="128" width="332" height="200" rx="16" transform="rotate(4 210 228)"/>'
    '<rect class="card-bg" x="36" y="132" width="348" height="208" rx="16" transform="rotate(-2 210 236)"/>'
    '<rect class="card-bg" x="28" y="136" width="364" height="216" rx="16"/>'
    '<text class="accent mono" x="48" y="170">grill-me-plan-stress-test</text>'
    '<text class="muted" x="372" y="170" text-anchor="end">SKILL.md</text>'
    '<path class="rule" d="M48 188h324"/>'
    + hero_step(222, "Map the decision tree")
    + hero_step(264, "Ask one sharp question at a time")
    + hero_step(306, "Close every branch")
    + '</svg>')


def esc(text):
    return html.escape(str(text), quote=True)


def head_text(text):
    """Escape for <title> and <meta>, writing non-ASCII as character references."""
    return esc(text).encode("ascii", "xmlcharrefreplace").decode("ascii")


def json_ld(data):
    return ('<script type="application/ld+json">'
            + json.dumps(data).replace("<", "\\u003c") + "</script>")


def inline(text):
    out = esc(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', out)
    # Other targets are paths inside Muse; show the label only, not a dead link.
    return re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", out)


def render_markdown(text):
    """Render the Markdown subset used in SKILL.md bodies.

    Covers headings, bullet lists, pipe tables, fenced code and paragraphs.
    The level-one heading is skipped because the page already has an h1.
    """
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    out, items, rows, para, code = [], [], [], [], None

    def flush():
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
        if rows:
            head, *rest = rows
            out.append("<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                                 for r in rest) + "</table>")
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
        items.clear(), rows.clear(), para.clear()

    for line in text.splitlines():
        heading = re.match(r"^(#{1,4}) (.+)$", line)
        if code is not None:
            if line.startswith("```"):
                out.append(f"<pre>{esc(chr(10).join(code))}</pre>")
                code = None
            else:
                code.append(line)
        elif line.startswith("```"):
            flush()
            code = []
        elif heading:
            flush()
            level = len(heading[1])
            if level > 1:
                out.append(f"<h{level}>{inline(heading[2])}</h{level}>")
        elif line.startswith("- "):
            if rows or para:
                flush()
            items.append(line[2:])
        elif line.startswith("|"):
            if items or para:
                flush()
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                rows.append(cells)
        elif not line.strip():
            # Blank lines between bullets keep them in one list.
            if rows or para:
                flush()
        else:
            if items or rows:
                flush()
            para.append(line.strip())
    flush()
    return "\n".join(out)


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
            "body": render_markdown((folder / "SKILL.md").read_text(encoding="utf-8")),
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


def page(title, description, canonical, body, depth=0, not_found=False):
    # 404.html is served at any depth, so it needs full addresses.
    prefix = f"{BASE}/" if not_found else "../" * depth
    if not_found:
        address = '<meta name="robots" content="noindex">'
    else:
        address = (f'<link rel="canonical" href="{esc(canonical)}">\n'
                   f'<meta property="og:url" content="{esc(canonical)}">')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{head_text(title)}</title>
<meta name="description" content="{head_text(description)}">
{address}
<meta property="og:title" content="{head_text(title)}">
<meta property="og:description" content="{head_text(description)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Muse Skills">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Muse Skills: curated agent skills, rebuilt for Muse">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
{('<meta name="google-site-verification" content="' + GOOGLE_SITE_VERIFICATION + '">') if GOOGLE_SITE_VERIFICATION else ''}
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<header><div class="wrap nav">
<a class="brand" href="{prefix}">Muse <span>Skills</span></a>
<nav><a href="{prefix}#catalogue">Catalogue</a><a href="{prefix}guides/install-muse-skills/">Guides</a><a href="{REPO}">GitHub</a>
<a href="{REPO}/blob/main/CONTRIBUTING.md">Contribute</a></nav>
</div></header>
{body}
<footer><div class="wrap">
<p>Original Muse-native rewrites of popular Claude and AI-agent skills. MIT licensed. Not affiliated with Meta.
<a href="{REPO}">mossen/muse-skills</a> · Install in Muse with one prompt, or anywhere with
<code>npx skills add mossen/muse-skills</code>.</p>
<p>Guides: <a href="{prefix}guides/install-muse-skills/">How to install Muse skills</a> ·
<a href="{prefix}guides/native-vs-paste-in-chat/">Native skills vs paste-in-chat</a> ·
<a href="{prefix}guides/are-muse-skills-safe/">Are community Muse skills safe?</a></p>
</div></footer>
<script src="{prefix}assets/app.js"></script>
</body>
</html>
"""

GUIDES = [
    {
        "slug": "install-muse-skills",
        "title": "How to install Muse skills",
        "description": "Install native skills in Meta's Muse agent with one copy-paste prompt, or in Claude Code, Cursor and Codex with npx skills add. Step by step, with safety checks.",
        "body": """## The short answer

There are two ways to install skills from this collection, and both take about a minute.

- In Muse (Meta's personal AI agent): paste one install prompt into a chat. Muse reads each skill first, checks it for anything unsafe, copies it into `~/workspace/custom-skills/`, and verifies it can find the skill with skill search.
- In Claude Code, Cursor, Codex and other agents that support the Agent Skills format: run `npx skills add mossen/muse-skills`.

## Install in Muse, step by step

- Open the [catalogue](https://muse-skills.netlify.app/) and pick a skill, for example the [Instagram post creator](https://muse-skills.netlify.app/skills/ig-post/) or [project-ledger](https://muse-skills.netlify.app/skills/project-ledger/).
- Copy the install prompt from that skill's page (or the install-all prompt on the homepage).
- Paste it into a Muse chat and send it. The prompt tells Muse to read `SKILL.md` and `skill.yaml` first, check for anything unsafe, copy the folder into `~/workspace/custom-skills/` without deleting your existing skills, and verify discovery with skill search.
- Ask for the task in plain words, for example the "try saying" example on the skill page. Muse loads the matching skill on demand; skills are not plugins and there is no marketplace step.

## Install with npx

- All skills: `npx skills add mossen/muse-skills`
- One skill: `npx skills add mossen/muse-skills --skill ig-post`
- List first: `npx skills add mossen/muse-skills --list`

Folder and frontmatter names are standard kebab-case, so the npx route works in agents that follow the Agent Skills format.

## What gets installed

Each skill is exactly two files: `SKILL.md` (the instructions Muse follows) and `skill.yaml` (name, title, description). There are no scripts, no binaries and no copied imports in this collection, and every skill is MIT licensed, so you can read everything before it runs. See [Are community Muse skills safe?](https://muse-skills.netlify.app/guides/are-muse-skills-safe/) for the checks worth doing on any collection, including this one.

## Updating

Re-run the same install prompt or npx command. Both fetch the latest `main`, so updates overwrite the old copies. A versioned release ZIP is also published on GitHub for manual or offline installs; it is a frozen snapshot and does not auto-update.
""",
    },
    {
        "slug": "native-vs-paste-in-chat",
        "title": "Native Muse skills vs paste-in-chat",
        "description": "Pasting SKILL.md text into a chat works once. Native Muse skills install as folders, load on demand via skill search, update cleanly and carry approval gates. Here is the honest comparison.",
        "body": """## The short answer

Many Muse skill catalogues tell you to copy a skill's text and paste it into a chat. That works for a one-off, but the instructions live and die inside that conversation. A native Muse skill is installed as a folder (`SKILL.md` plus `skill.yaml`) under `~/workspace/custom-skills/`, is discovered by skill search when your request matches, and keeps working across chats, side chats and scheduled runs.

## Side by side

| | Paste in chat | Native skill (this collection) |
| --- | --- | --- |
| Setup | Copy text into every new chat | One install prompt, once |
| Triggering | Only while the text is in context | Skill search loads it when the task matches |
| Updates | Re-paste and hope you got the new version | Re-run the install; latest main overwrites |
| Safety review | You eyeball a wall of text | Muse audits the files before copying; two files per skill, no scripts or binaries |
| Approval gates | Whatever the pasted text remembers to say | Built into every skill: vet first, wait for explicit approval before posting, pushing, purchasing or connecting |
| Portability | Muse chat only | Also installs with `npx skills add` in Claude Code, Cursor, Codex and other Agent Skills tools |

## When paste-in-chat is fine

Trying an idea once, or using a skill from a catalogue that has no native install route. Just treat pasted instructions like any third-party text: read them first, and check for shell commands, credential requests or hidden instructions. The [safety guide](https://muse-skills.netlify.app/guides/are-muse-skills-safe/) lists what to look for.

## When native matters

Anything you will use twice. A skill like [project-ledger](https://muse-skills.netlify.app/skills/project-ledger/) only works because it is there in every chat, reading the same ledger. The [Instagram post creator](https://muse-skills.netlify.app/skills/ig-post/) carries its approval-before-publishing gate every time, not just in the chat where you pasted it.

## Install the native way

Follow [How to install Muse skills](https://muse-skills.netlify.app/guides/install-muse-skills/) — one prompt in Muse, or `npx skills add mossen/muse-skills` elsewhere. Browse the [catalogue](https://muse-skills.netlify.app/) first if you want to see what is available.
""",
    },
    {
        "slug": "are-muse-skills-safe",
        "title": "Are community Muse skills safe?",
        "description": "How to safety-check a community Muse or agent skill before installing: scripts and binaries, credential requests, approval gates, licence, and what this collection does differently.",
        "body": """## The short answer

A skill is instructions your agent will follow, so treat community skills like untrusted code until you have read them. The good news: a well-formed skill is short, readable text. Five checks catch almost everything.

## The five checks

- Files: a skill should be `SKILL.md` plus metadata such as `skill.yaml`. Be wary of bundled scripts, binaries, installers or archives you cannot read. In this collection every skill folder contains exactly those two files — no scripts, no binaries, no copied imports.
- Credentials: a skill should never ask you to paste API keys, passwords or tokens into chat, and should not send your data to unknown servers. If it needs a service, it should use a proper connector or secure vault flow.
- Approval gates: before posting publicly, pushing code, purchasing, deploying, or installing and connecting other tools, the skill should stop and wait for your explicit approval. Every skill here vets any API or MCP server it finds (publisher, code and docs, access needed, where data goes), tells you what it found, and waits for approval before installing, connecting or building anything.
- Licence and provenance: check the licence covers the skill text, and that adapted work credits its source. This collection is MIT licensed original rewrites, with upstream projects credited in the README and `skills.json`.
- Tests and transparency: look for a validator, tests in CI, and a public catalogue you can read before installing. This repo runs its test suite and benchmarks in CI on every push, and every skill page shows the full `SKILL.md`.

## How the install prompt protects you

The Muse install prompt in this collection tells Muse to read each `SKILL.md` and `skill.yaml` first and check for anything unsafe before copying anything into `~/workspace/custom-skills/`. That audit step is the point: installation is reviewed, not blind. See [How to install Muse skills](https://muse-skills.netlify.app/guides/install-muse-skills/).

## Red flags in any catalogue

- Skills that run shell commands without explaining why
- Instructions to disable safety checks or approval prompts
- No licence, or mixed licences with no per-skill attribution
- Thousands of imported skills with no curation, tests or review
- Pressure to install everything at once instead of one skill at a time

## Start with one

Pick a single skill from the [catalogue](https://muse-skills.netlify.app/) — [project-ledger](https://muse-skills.netlify.app/skills/project-ledger/) or the [Instagram post creator](https://muse-skills.netlify.app/skills/ig-post/) are good first installs — read its page, install it, and watch how it behaves before adding more.
""",
    },
]


def skill_faq(s):
    """FAQ entries for a skill page: install, safety, and what it produces."""
    try_line = f' Try saying: \u201c{s["try"]}\u201d.' if s["try"] else ""
    return [
        (f"How do I install the {s['title']} skill in Muse?",
         f"Copy the install prompt on this page and paste it into a Muse chat. Muse reads "
         f"skills/{s['name']}/SKILL.md and skill.yaml first, checks them for anything unsafe, copies "
         f"the folder into ~/workspace/custom-skills/ without deleting your existing skills, and "
         f"verifies it can find the skill with skill search. In Claude Code, Cursor, Codex and other "
         f"Agent Skills tools, run: npx skills add mossen/muse-skills --skill {s['name']}. "
         f"Full walkthrough: {BASE}/guides/install-muse-skills/"),
        (f"Is the {s['name']} skill safe to install?",
         "The skill folder contains exactly two readable files, SKILL.md and skill.yaml — no scripts, "
         "no binaries and no copied imports. It is MIT licensed, and it carries approval gates: before "
         "posting, pushing, purchasing, deploying, or installing and connecting other tools, Muse "
         "vets what it found, tells you, and waits for your explicit approval. "
         f"See {BASE}/guides/are-muse-skills-safe/ for the checks to run on any community skill."),
        (f"What does the {s['title']} skill do?",
         s["description"] + try_line),
    ]


def faq_section(faqs, heading="Frequently asked questions"):
    items = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faqs)
    schema = json_ld({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs],
    })
    return f'<section class="doc faq"><h2>{esc(heading)}</h2>{items}</section>' + chr(10) + schema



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
    (DOCS / "assets" / "favicon.svg").write_text(FAVICON, encoding="utf-8")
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
<button class="copy" aria-label="Copy Muse prompt for {esc(s['title'])}" data-copy="{esc(muse_prompt(s['name']))}">Copy Muse prompt</button>
<button class="copy ghost" aria-label="Copy npx command for {esc(s['title'])}" data-copy="npx skills add mossen/muse-skills --skill {s['name']}">Copy npx</button>
</div></article>""")

    item_list = json_ld({
        "@context": "https://schema.org", "@type": "ItemList",
        "name": "Muse Skills catalogue",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": s["title"],
             "url": f"{BASE}/skills/{s['name']}/"}
            for i, s in enumerate(skills)],
    })
    website = json_ld({"@context": "https://schema.org", "@type": "WebSite",
                       "name": "Muse Skills", "url": BASE + "/"})
    body = f"""<main class="wrap">
<section class="hero">
<div class="intro">
<div>
<h1><span class="kicker">Not thousands of random skills.</span> Curated agent skills, <em>rebuilt for Muse.</em></h1>
<p class="lede">The most popular Claude and AI-agent skills, rewritten for Muse, Meta's
personal AI agent. Install all of them or just one: with a prompt in Muse, or with npx in
Claude Code, Cursor, Codex and other agents.</p>
</div>
{HERO_ART}
</div>
<div class="install">
<div class="box"><h2>Install in Muse</h2>
<pre>{esc(muse_prompt())}</pre>
<button class="copy" data-copy="{esc(muse_prompt())}">Copy install prompt</button></div>
<div class="box"><h2>Install with npx</h2>
<pre>npx skills add mossen/muse-skills</pre>
<button class="copy" data-copy="npx skills add mossen/muse-skills">Copy npx command</button></div>
</div>
</section>
<section class="doc" style="padding-bottom:28px">
<h2>Guides</h2>
<ul>
<li><a href="guides/install-muse-skills/">How to install Muse skills</a> — one prompt in Muse, or npx elsewhere.</li>
<li><a href="guides/native-vs-paste-in-chat/">Native Muse skills vs paste-in-chat</a> — why installed skills beat pasted text.</li>
<li><a href="guides/are-muse-skills-safe/">Are community Muse skills safe?</a> — the five checks before you install.</li>
</ul>
</section>
<section class="tools" id="catalogue">
<h2 class="sr-only">Skill catalogue</h2>
<input class="search" id="q" type="search" placeholder="Search skills — try “security”, “video”, “grill me”…" aria-label="Search skills">
<div class="filters">{chips}</div>
<p class="count" id="count" aria-live="polite"></p>
</section>
<section class="grid">{''.join(cards)}</section>
<p class="empty" id="empty">No skills match that search yet. Try a shorter word, or
<a href="{REPO}/issues">request the skill</a>.</p>
</main>
{item_list}
{website}"""
    (DOCS / "index.html").write_text(page(
        "Muse Skills — Top Claude & AI Agent Skills Rebuilt for Muse",
        "Searchable catalogue of Muse skills rebuilt from popular Claude and AI-agent "
        "skills. Install in Muse with one prompt, or elsewhere with npx skills add.",
        BASE + "/", body), encoding="utf-8")

    for s in skills:
        folder = DOCS / "skills" / s["name"]
        folder.mkdir(parents=True, exist_ok=True)
        source = re.match(r"^([\w.-]+/[\w.-]+)(.*)$", s["inspired"])
        inspired = (f'<a href="https://github.com/{source[1]}">{esc(source[1])}</a>{esc(source[2])}'
                    if source else esc(s["inspired"]))
        related = "".join(
            f'<li><a href="../{o["name"]}/">{esc(o["title"])}</a></li>'
            for o in skills if o["group"] == s["group"] and o["name"] != s["name"])
        crumbs = json_ld({
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Muse Skills", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": s["title"],
                 "item": f"{BASE}/skills/{s['name']}/"}],
        })
        body = f"""<main class="wrap">
<section class="skill-hero">
<a class="back" href="../../#catalogue">← All skills</a>
<div class="group" style="color:var(--accent2);font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:.78rem;margin-top:18px">{esc(s['group'])}</div>
<h1>{esc(s['title'])}</h1>
<p class="lede">{esc(s['description'])}</p>
<div class="meta"><span><code>{esc(s['name'])}</code></span>
{f"<span>Try saying: “{esc(s['try'])}”</span>" if s['try'] else ''}
{f"<span>Inspired by {inspired}</span>" if s['inspired'] else ''}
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
<article class="doc">
{s['body']}
</article>
<p>Source:
<a href="{REPO}/blob/main/skills/{s['name']}/SKILL.md">SKILL.md on GitHub</a> ·
<a href="{REPO}/tree/main/skills/{s['name']}">skill folder</a></p>
{faq_section(skill_faq(s))}
<nav class="related" aria-label="Related skills"><h2>More {esc(s['group'])} skills</h2><ul>{related}</ul></nav>
</main>
{crumbs}"""
        (folder / "index.html").write_text(page(
            f"{s['title']} skill for Muse | Muse Skills",
            s["description"], f"{BASE}/skills/{s['name']}/", body, depth=2), encoding="utf-8")

    if (DOCS / "guides").exists():
        shutil.rmtree(DOCS / "guides")
    for g in GUIDES:
        folder = DOCS / "guides" / g["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        crumbs = json_ld({
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Muse Skills", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": g["title"],
                 "item": f"{BASE}/guides/{g['slug']}/"}],
        })
        article = json_ld({
            "@context": "https://schema.org", "@type": "Article",
            "headline": g["title"], "description": g["description"],
            "url": f"{BASE}/guides/{g['slug']}/",
            "author": {"@type": "Person", "name": "Mohsen", "url": "https://github.com/mossen"},
        })
        others = "".join(
            f'<li><a href="../{o["slug"]}/">{esc(o["title"])}</a></li>'
            for o in GUIDES if o["slug"] != g["slug"])
        body = f"""<main class="wrap">
<section class="skill-hero">
<a class="back" href="../../#catalogue">\u2190 All skills</a>
<h1>{esc(g['title'])}</h1>
<p class="lede">{esc(g['description'])}</p>
</section>
<article class="doc">
{render_markdown(g['body'])}
</article>
<nav class="related" aria-label="More guides"><h2>More guides</h2><ul>{others}</ul></nav>
</main>
{crumbs}
{article}"""
        (folder / "index.html").write_text(page(
            f"{g['title']} | Muse Skills", g["description"],
            f"{BASE}/guides/{g['slug']}/", body, depth=2), encoding="utf-8")

    urls = ([BASE + "/"] + [f"{BASE}/guides/{g['slug']}/" for g in GUIDES]
            + [f"{BASE}/skills/{s['name']}/" for s in skills])
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (DOCS / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    # Extra addresses to submit when Search Console cannot read sitemap.xml.
    (DOCS / "sitemap").mkdir(exist_ok=True)
    (DOCS / "sitemap" / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (DOCS / "sitemap.txt").write_text("".join(f"{u}\n" for u in urls), encoding="utf-8")
    (DOCS / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    llms = ["# Muse Skills", "",
            "> Native Muse skills rebuilt from the most popular Claude and AI-agent skills. "
            "Install in Muse with the copy-paste prompt in the README, or in other agents with "
            "`npx skills add mossen/muse-skills`.", "",
            f"Repository: {REPO}", f"Catalogue: {BASE}/", "", "## Guides", ""]
    llms += [f"- [{g['title']}]({BASE}/guides/{g['slug']}/): {g['description']}" for g in GUIDES]
    llms += ["", "## Skills", ""]
    llms += [f"- [{s['title']}]({BASE}/skills/{s['name']}/): {s['description']}" for s in skills]
    (DOCS / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    (DOCS / "404.html").write_text(page(
        "Not found — Muse Skills", "That page does not exist.",
        BASE + "/404.html",
        '<main class="wrap"><section class="hero"><h1>That skill wandered off.</h1>'
        f'<p class="lede"><a href="{BASE}/">Browse the catalogue</a> instead.</p></section></main>',
        not_found=True),
        encoding="utf-8")
    index = {
        "name": "muse-skills",
        "title": "Muse Skills",
        "description": "Curated agent skills rebuilt as native, installable Muse skills.",
        "repository": REPO,
        "catalogue": BASE + "/",
        "license": "MIT",
        "install": {
            "muse": "Paste the install prompt from the README into a Muse chat.",
            "npx": "npx skills add mossen/muse-skills",
        },
        "skills": [
            {
                "name": s["name"],
                "title": s["title"],
                "description": s["description"],
                "category": s["group"],
                "example_prompt": s["try"],
                "inspired_by": s["inspired"],
                "page": f"{BASE}/skills/{s['name']}/",
                "source": f"{REPO}/tree/main/skills/{s['name']}",
                "install_npx": f"npx skills add mossen/muse-skills --skill {s['name']}",
            }
            for s in skills
        ],
    }
    (ROOT / "skills.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Built catalogue site: {len(skills)} skills, {len(groups)} groups -> docs/")


if __name__ == "__main__":
    build()
