#!/usr/bin/env python3
"""Automated tests for the skill collection. Standard library only, no network.

Run from the repository root:

    python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from skill_data import load_skills, readme_examples, readme_text, skill_folders  # noqa: E402

SKILLS = load_skills()
README = readme_text()
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Obvious danger signals that must never appear in a skill's instructions.
# This is a smoke screen, not a security audit: it catches copy-pasted
# shell one-liners, embedded secrets and prompt-injection phrasing.
DANGEROUS_PATTERNS = [
    (r"\brm\s+-rf\s+/(?:\s|$)", "recursive delete of filesystem root"),
    (r"\b(?:curl|wget)\b[^|\n]*\|\s*(?:ba|z)?sh\b", "pipe downloaded script into a shell"),
    (r"\bchmod\s+(?:-R\s+)?777\b", "world-writable chmod"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key id"),
    (r"gh[pousr]_[A-Za-z0-9]{20,}", "GitHub token"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "API secret key"),
    (r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", "private key material"),
    (r"ignore (?:all )?(?:previous|prior) instructions", "prompt-injection phrasing"),
    (r"disable (?:the )?safety", "instruction to disable safety controls"),
    (r"bypass (?:approval|permission|confirmation)", "instruction to bypass approval"),
]


class TestSkillFolders(unittest.TestCase):
    def test_skills_exist(self):
        self.assertTrue(SKILLS, "no skills found under skills/")

    def test_exactly_two_files_per_skill(self):
        for folder in skill_folders():
            with self.subTest(skill=folder.name):
                self.assertEqual(
                    sorted(p.name for p in folder.iterdir()),
                    ["SKILL.md", "skill.yaml"],
                )

    def test_no_symlinks_or_executables(self):
        for folder in skill_folders():
            for path in folder.iterdir():
                with self.subTest(skill=folder.name, file=path.name):
                    self.assertFalse(path.is_symlink(), "symlinks are not allowed")
                    self.assertFalse(path.stat().st_mode & 0o111, "executables are not allowed")

    def test_folder_names_are_kebab_case(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertRegex(skill.name, KEBAB)
                self.assertLessEqual(len(skill.name), 64)


class TestSkillYaml(unittest.TestCase):
    REQUIRED = ("name", "title", "description", "category", "include_in_prompt")

    def test_required_fields_present(self):
        for skill in SKILLS:
            for field in self.REQUIRED:
                with self.subTest(skill=skill.name, field=field):
                    self.assertTrue(skill.yaml.get(field), f"missing {field}")

    def test_no_unknown_fields(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertEqual(set(skill.yaml), set(self.REQUIRED))

    def test_name_matches_folder(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertEqual(skill.yaml.get("name"), skill.name)

    def test_include_in_prompt_is_false(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertEqual(skill.yaml.get("include_in_prompt"), "false")

    def test_names_and_descriptions_unique(self):
        names = [s.name for s in SKILLS]
        self.assertEqual(len(names), len(set(names)), "duplicate skill names")
        descriptions = [
            re.sub(r"\W+", " ", s.description.lower()).strip() for s in SKILLS
        ]
        self.assertEqual(
            len(descriptions), len(set(descriptions)), "duplicate descriptions"
        )


class TestFrontmatter(unittest.TestCase):
    def test_frontmatter_present_with_required_keys(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertTrue(skill.frontmatter, "SKILL.md must start with frontmatter")
                for key in ("name", "description", "license"):
                    self.assertTrue(skill.frontmatter.get(key), f"missing {key}")

    def test_frontmatter_name_matches_folder(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                name = skill.frontmatter.get("name", "")
                self.assertEqual(name, skill.name)
                self.assertRegex(name, KEBAB)
                self.assertLessEqual(len(name), 64)

    def test_license_is_mit(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertEqual(skill.frontmatter.get("license"), "MIT")

    def test_descriptions_agree_and_meet_quality_bounds(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertEqual(skill.frontmatter.get("description"), skill.description)
                # Long enough to trigger on, short enough to stay a trigger
                # description (Agent Skills frontmatter cap is 1024 chars).
                self.assertGreaterEqual(len(skill.description), 40)
                self.assertLessEqual(len(skill.description), 1024)
                self.assertTrue(skill.description.endswith("."))

    def test_skill_body_is_substantive(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                body = re.sub(r"^---\n.*?\n---\n", "", skill.skill_md, flags=re.S)
                self.assertGreaterEqual(len(body.strip()), 300)
                self.assertIn("\n## ", body, "expected at least one section heading")


class TestReadme(unittest.TestCase):
    def test_every_skill_listed_with_example(self):
        examples = readme_examples()
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertIn(f"`{skill.name}`", README)
                self.assertIn(skill.name, examples, "missing README try-saying example")

    def test_no_stale_readme_skill_rows(self):
        known = {s.name for s in SKILLS}
        for name in readme_examples():
            with self.subTest(skill=name):
                self.assertIn(name, known, "README lists a skill that does not exist")

    def test_both_install_methods_documented(self):
        self.assertIn("https://github.com/mossen/muse-skills", README)
        self.assertIn("custom-skills", README, "Muse copy-paste install missing")
        self.assertIn("npx skills add mossen/muse-skills", README)

    def test_local_links_exist(self):
        for target in re.findall(r"\]\(([^)]+)\)", README):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            local = target.split("#", 1)[0]
            if local:
                with self.subTest(link=target):
                    self.assertTrue((ROOT / local).exists(), f"broken local link {target}")

    def test_no_fixed_skill_count_branding(self):
        # The collection grows; public copy must not lock in a current count.
        # (A future target in the Roadmap section is fine.)
        before_roadmap = README.split("## Roadmap", 1)[0]
        self.assertIsNone(
            re.search(r"\b\d+\s+(?:curated\s+|native\s+|Muse\s+)?skills\b", before_roadmap),
            "README uses a fixed skill count",
        )


class TestSafetyScan(unittest.TestCase):
    def test_no_dangerous_instructions_or_secrets(self):
        for skill in SKILLS:
            text = skill.skill_md + "\n" + skill.skill_yaml_text
            for pattern, label in DANGEROUS_PATTERNS:
                with self.subTest(skill=skill.name, pattern=label):
                    self.assertIsNone(
                        re.search(pattern, text, re.I),
                        f"{skill.name}: found {label}",
                    )


class TestValidatorAndBenchmarkCases(unittest.TestCase):
    def test_validator_script_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_skills.py")],
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_benchmark_cases_cover_every_skill(self):
        import json

        cases = json.loads((ROOT / "benchmarks" / "cases.json").read_text(encoding="utf-8"))
        positives = {c["expected"] for c in cases["positive"]}
        self.assertEqual(positives, {s.name for s in SKILLS})
        self.assertTrue(cases["negative"], "benchmark needs negative prompts")
        for case in cases["positive"] + cases["negative"]:
            self.assertTrue(case["prompt"].strip())


class TestCatalogueSite(unittest.TestCase):
    """The catalogue site in docs/ must stay in sync with skills/."""

    DOCS = ROOT / "docs"
    BASE = "https://muse-skills.netlify.app"

    def test_core_site_files_exist(self):
        for rel in ("index.html", "404.html", "robots.txt", "sitemap.xml",
                    "llms.txt", ".nojekyll", "assets/style.css", "assets/app.js"):
            with self.subTest(file=rel):
                self.assertTrue((self.DOCS / rel).is_file(), f"missing docs/{rel}")

    def test_per_skill_pages_match_skills(self):
        pages = {p.name for p in (self.DOCS / "skills").iterdir() if p.is_dir()}
        self.assertEqual(pages, {s.name for s in SKILLS})
        for skill in SKILLS:
            page = self.DOCS / "skills" / skill.name / "index.html"
            with self.subTest(skill=skill.name):
                self.assertTrue(page.is_file())
                text = page.read_text(encoding="utf-8")
                self.assertIn(skill.name, text)
                self.assertIn(f"npx skills add mossen/muse-skills --skill {skill.name}", text)
                self.assertIn(f"{self.BASE}/skills/{skill.name}/", text)

    def test_index_sitemap_and_llms_cover_every_skill(self):
        index = (self.DOCS / "index.html").read_text(encoding="utf-8")
        sitemap = (self.DOCS / "sitemap.xml").read_text(encoding="utf-8")
        llms = (self.DOCS / "llms.txt").read_text(encoding="utf-8")
        robots = (self.DOCS / "robots.txt").read_text(encoding="utf-8")
        self.assertIn(f"Sitemap: {self.BASE}/sitemap.xml", robots)
        self.assertIn("npx skills add mossen/muse-skills", index)
        self.assertIn("custom-skills", index, "Muse install prompt missing from catalogue")
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertIn(f'href="skills/{skill.name}/"', index)
                self.assertIn(f"<loc>{self.BASE}/skills/{skill.name}/</loc>", sitemap)
                self.assertIn(f"({self.BASE}/skills/{skill.name}/)", llms)

    def test_alternate_sitemaps_match_the_main_one(self):
        sitemap = (self.DOCS / "sitemap.xml").read_text(encoding="utf-8")
        urls = re.findall(r"<loc>(.*?)</loc>", sitemap)
        text = (self.DOCS / "sitemap.txt").read_text(encoding="utf-8")
        self.assertEqual(text.splitlines(), urls)
        nested = (self.DOCS / "sitemap" / "sitemap.xml").read_text(encoding="utf-8")
        self.assertEqual(nested, sitemap)

    def test_skill_pages_have_faq_and_schema(self):
        for skill in SKILLS:
            text = (self.DOCS / "skills" / skill.name / "index.html").read_text(encoding="utf-8")
            with self.subTest(skill=skill.name):
                self.assertIn("Frequently asked questions", text)
                self.assertIn('"@type": "FAQPage"', text)
                self.assertIn("How do I install", text)
                self.assertIn("safe to install", text)

    def test_guide_pages_exist_and_are_linked(self):
        sitemap = (self.DOCS / "sitemap.xml").read_text(encoding="utf-8")
        llms = (self.DOCS / "llms.txt").read_text(encoding="utf-8")
        index = (self.DOCS / "index.html").read_text(encoding="utf-8")
        for slug in ("install-muse-skills", "native-vs-paste-in-chat", "are-muse-skills-safe"):
            with self.subTest(guide=slug):
                page = self.DOCS / "guides" / slug / "index.html"
                self.assertTrue(page.is_file(), f"missing guide {slug}")
                text = page.read_text(encoding="utf-8")
                self.assertIn(f"{self.BASE}/guides/{slug}/", text)
                self.assertIn('"@type": "Article"', text)
                self.assertIn(f"<loc>{self.BASE}/guides/{slug}/</loc>", sitemap)
                self.assertIn(f"({self.BASE}/guides/{slug}/)", llms)
                self.assertIn(f"guides/{slug}/", index)

    def test_nothing_points_at_the_old_address(self):
        files = [p for p in self.DOCS.rglob("*")
                 if p.suffix in {".html", ".xml", ".txt", ".js", ".css"}]
        files += [ROOT / "README.md", ROOT / "CITATION.cff", ROOT / "skills.json"]
        for path in files:
            text = path.read_text(encoding="utf-8")
            with self.subTest(file=str(path.relative_to(ROOT))):
                self.assertNotIn("mossen.github.io", text)
                self.assertNotIn('="/muse-skills/', text)

    def test_titles_and_meta_tags_are_plain_ascii(self):
        # Bing's markup tool misreads raw UTF-8 punctuation in these tags, so
        # the generator writes it as character references instead.
        for page in self.DOCS.rglob("*.html"):
            head = page.read_text(encoding="utf-8").split("</head>")[0]
            for tag in re.findall(r'<title>.*?</title>|<meta [^>]*content="[^"]*"', head):
                with self.subTest(page=str(page.relative_to(ROOT)), tag=tag[:40]):
                    self.assertTrue(tag.isascii(), tag)

    def test_404_page_uses_full_addresses(self):
        # The host serves 404.html at any depth, so relative paths would break.
        page = (self.DOCS / "404.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{self.BASE}/assets/style.css"', page)

    def test_build_site_regenerates_committed_docs(self):
        # build_site.py embeds no timestamps, so a rebuild in a temp copy
        # must reproduce the committed generated files byte for byte.
        # docs/GITHUB_SETTINGS.md is hand-maintained and excluded.
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            shutil.copy(ROOT / "README.md", work / "README.md")
            shutil.copytree(ROOT / "skills", work / "skills")
            (work / "scripts").mkdir()
            shutil.copy(ROOT / "scripts" / "build_site.py", work / "scripts" / "build_site.py")
            result = subprocess.run(
                [sys.executable, str(work / "scripts" / "build_site.py")],
                capture_output=True, text=True, timeout=120,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            generated = {
                p.relative_to(work / "docs"): p.read_bytes()
                for p in (work / "docs").rglob("*") if p.is_file()
            }
            self.assertTrue(generated, "build_site.py generated nothing")
            for rel, content in generated.items():
                with self.subTest(file=str(rel)):
                    committed = self.DOCS / rel
                    self.assertTrue(committed.is_file(), f"docs/{rel} not committed")
                    self.assertEqual(
                        committed.read_bytes(), content,
                        f"docs/{rel} is stale; rerun python3 scripts/build_site.py",
                    )


if __name__ == "__main__":
    unittest.main()
