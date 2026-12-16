"""Check the published reference tree, independent of private site sources."""
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "docs/public"
GUIDES = {p.resolve(): p.read_text("utf-8") for p in (ROOT / "guide").glob("*.md")}
expected = {p.name for p in PUBLIC.glob("*.md")}
def anchors(text):
    """Include explicit guide anchors and GitHub's numbered duplicate headings."""
    names = set(re.findall(r'<a (?:id|name)="([^"]+)"', text))
    for title in re.findall(r"(?m)^#+ (.+)", text):
        plain = re.sub(r"\]\([^()]*\)", "", title.strip().lower())
        base = re.sub(r"[^\w\- ]", "", plain).replace(" ", "-")
        candidate = base
        suffix = 0
        while candidate in names:
            suffix += 1
            candidate = f"{base}-{suffix}"
        names.add(candidate)
    return names


errors = []
pages = [ROOT / "README.md", *GUIDES]
for lang in ("ru", "en", "es", "zh"):
    folder = PUBLIC if lang == "ru" else PUBLIC / lang
    refs = sorted(folder.glob("*.md"))
    if missing := expected ^ {p.name for p in refs}:
        errors.append(f"{lang} reference mismatch: {sorted(missing)}")
    pages.extend(refs)

contents = {page: page.read_text("utf-8") for page in pages}
sections = {page: anchors(text) for page, text in contents.items()}
for page, text in contents.items():
    if re.fullmatch(r"(?:RELEASE_.*|.*_\d+_\d+(?:_\d+)?)\.md", page.name):
        errors.append(f"{page}: historical file belongs in GitHub Releases")
    visible = re.sub(r"\]\([^)\n]*\)", "]", text)
    if re.search(r"(?im)^(?:#+\s+.*|.*ConsoleCrypt(?: Sync Server)? +v?)\b[01]\.\d+\.\d+\b", visible):
        errors.append(f"{page}: product release label")
    for href in re.findall(r"\]\(([^ )\n]+)\)", text):
        if href.startswith(("https://", "http://", "mailto:", "ssh://")):
            continue
        path, _, anchor = unquote(href).partition("#")
        target = (page.parent / path).resolve() if path else page
        if not target.is_relative_to(ROOT) or not target.is_file():
            errors.append(f"{page.name}: missing {href}")
        elif anchor and target in sections and anchor not in sections[target]:
            errors.append(f"{page.name}: missing section {href}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(pages)} pages and {len(expected)} reference topics per locale")
