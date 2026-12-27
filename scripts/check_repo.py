#!/usr/bin/env python3
"""Check the repository's own contracts: frontmatter, required sections, links, sources."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {
    "knowledge": ["Why this principle exists", "When to use it", "When not to use it", "Trade-offs", "Psychological effect",
                  "Common beginner mistakes", "Expert observations", "Decision heuristics", "Review signals"],
    "patterns": ["Problem", "Context", "Forces", "Options", "Decision heuristics", "Trade-offs", "Contraindications",
                 "Failure modes", "Accessibility and performance impact", "Review signals"],
}
RECORD = ["Context", "Problem", "Options Considered", "Decision", "Rationale", "Trade-offs", "Risks", "Review Checklist"]
problems = []


def slug(h):
    return re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")


def headings(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.findall(r"^#{1,6} (.+)$", text, flags=re.M)


skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", skill)
if not m:
    problems.append("SKILL.md: frontmatter must contain exactly name and description")
else:
    if not re.fullmatch(r"[a-z0-9-]{1,64}", m[1]):
        problems.append("SKILL.md: invalid name")
    if len(m[2]) > 1024 or re.search(r"[<>]", m[2]):
        problems.append("SKILL.md: description is over 1024 characters or contains angle brackets")
if len(skill.splitlines()) > 500:
    problems.append("SKILL.md: over 500 lines")

for folder, need in REQUIRED.items():
    for f in (ROOT / folder).glob("*.md"):
        if f.name != "index.md":
            have = headings(f.read_text(encoding="utf-8"))
            problems += [f"{f.relative_to(ROOT)}: missing section '{n}'" for n in need if n not in have]
record = (ROOT / "templates/decision-record.md").read_text(encoding="utf-8")
problems += [f"decision-record.md: missing '{n}'" for n in RECORD if f"\n## {n}\n" not in record]

for folder in ("knowledge", "patterns", "templates", "checklists", "prompts", "examples", "references"):
    index = (ROOT / folder / "index.md").read_text(encoding="utf-8")
    for f in (ROOT / folder).glob("*.md"):
        if f.name == "index.md":
            continue
        if f"]({f.name})" not in index:
            problems.append(f"{folder}/index.md: does not list {f.name}")
        if folder != "examples" and f"({folder}/{f.name})" not in skill:
            problems.append(f"SKILL.md: does not link {folder}/{f.name}")

for f in ROOT.rglob("*.md"):
    if "docs" in f.relative_to(ROOT).parts or ".git" in f.parts:
        continue
    text = re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:", link):
            continue
        path, _, anchor = link.partition("#")
        dest = (f.parent / path).resolve() if path else f
        if not dest.exists():
            problems.append(f"{f.relative_to(ROOT)}: broken link {link}")
        elif anchor and anchor not in [slug(h) for h in headings(dest.read_text(encoding="utf-8"))]:
            problems.append(f"{f.relative_to(ROOT)}: broken anchor {link}")

print("\n".join(problems) or "Repository checks passed")
sys.exit(bool(problems))
