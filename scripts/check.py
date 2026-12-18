#!/usr/bin/env python3
"""Check internal links, images, anchors, explain-button pairs and the section count in every markdown page."""
import pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAXURL = 2000
errors, pairs, pages = [], 0, 0


def anchors(f):
    out = set()
    for h in re.findall(r"^#+ (.+)$", f.read_text(encoding="utf-8"), re.M):
        h = re.sub(r"<[^>]+>", "", h); h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
        out.add(re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-"))
    return out


for f in sorted(ROOT.rglob("*.md")):
    rel = f.relative_to(ROOT)
    if ".git" in f.parts or ".github" in f.parts or f.name in ("CLAUDE.md", "CONTRIBUTING.md"):
        continue
    pages += 1
    t = f.read_text(encoding="utf-8")
    body = re.sub(r"```.*?```", "", t, flags=re.S)
    for l in re.findall(r"\]\(([^)\s]+)\)", body) + re.findall(r'(?:src|srcset|href)="([^"]+)"', body):
        if l.startswith(("http", "mailto")):
            if len(l) > MAXURL:
                errors.append(f"{rel}: link longer than {MAXURL} characters ({len(l)})")
            continue
        p, _, a = l.partition("#")
        target = (f.parent / p) if p else f
        if not target.exists():
            errors.append(f"{rel}: missing {l}")
        elif a and target.suffix == ".md" and urllib.parse.unquote(a) not in anchors(target):
            errors.append(f"{rel}: missing anchor {l}")
    c = re.findall(r"\]\(https://claude\.ai/new\?q=([^)\s]+)\)", body)
    g = re.findall(r"\]\(https://chatgpt\.com/\?q=([^)\s]+)\)", body)
    if c != g:
        errors.append(f"{rel}: Claude and ChatGPT buttons do not match ({len(c)} vs {len(g)})")
    pairs += len(c)
    if t.count("<details>") != t.count("</details>"):
        errors.append(f"{rel}: unbalanced <details>")

sections = len(list(ROOT.glob("part-*/[0-9].[0-9]-*.md")))
if sections != 36:
    errors.append(f"expected 36 section pages, found {sections}")
if errors:
    print(*errors, sep="\n")
    sys.exit(f"{len(errors)} problem(s)")
print(f"OK: {pages} pages, {sections} sections, {pairs} explain-button pairs, all links and images resolve")
