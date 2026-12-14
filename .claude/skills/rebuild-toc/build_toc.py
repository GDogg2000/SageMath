"""Rebuild the table of contents and navigation links.

The contents in index.md come from the headings in Section*.md, and each section
gets Previous / Contents / Next links at the bottom.  Only the text between the
START and END markers is replaced, so everything else can be edited by hand.
"""
import re
from pathlib import Path

# This file lives in <project>/.claude/skills/rebuild-toc/
ROOT = Path(__file__).resolve().parents[3]
INDEX = ROOT / "index.md"
START = "<!-- TOC START -->"
END = "<!-- TOC END -->"
LEVELS = (2, 3)  # heading levels listed under each section
NAV_START = "<!-- NAV START -->"
NAV_END = "<!-- NAV END -->"
# Names used in the navigation links.  A section not listed uses its full title.
SHORT_TITLES = {
    1: "SageCell Basics",
    2: "CoCalc and Installing",
    3: "Graphing",
    4: "3-D Plots",
    5: "Precalculus to Integral Calculus",
    6: "Beyond Calculus II",
    7: "Interactive Cells",
}


def slug(text):
    """Return the anchor that GitHub generates for a heading."""
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def headings(path):
    """Yield (level, text, anchor) for every heading outside code blocks."""
    in_code = False
    seen = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if re.match(r"\s*(>\s*)?```", line):
            in_code = not in_code
            continue
        match = None if in_code else re.match(r"(#{1,6})\s+(.*?)\s*$", line)
        if not match:
            continue
        anchor = slug(match.group(2))
        count = seen.get(anchor, 0)
        seen[anchor] = count + 1
        if count:
            anchor += f"-{count}"
        yield len(match.group(1)), match.group(2), anchor


def section_files():
    files = [p for p in ROOT.glob("Section*.md") if re.fullmatch(r"Section\d+", p.stem)]
    return sorted(files, key=lambda p: int(p.stem[len("Section"):]))


def short_title(path):
    number = int(path.stem[len("Section"):])
    if number in SHORT_TITLES:
        return SHORT_TITLES[number]
    title = next((text for level, text, _ in headings(path) if level == 1), path.stem)
    return re.sub(r"^Section \d+:\s*", "", title)


def add_navigation(files):
    """Put Previous / Contents / Next links at the bottom of each section."""
    for i, path in enumerate(files):
        links = []
        if i > 0:
            links.append(f"[← Previous: {short_title(files[i - 1])}]({files[i - 1].name})")
        links.append("[Contents](index.md)")
        if i + 1 < len(files):
            links.append(f"[Next: {short_title(files[i + 1])} →]({files[i + 1].name})")

        page = path.read_text(encoding="utf-8-sig")  # newlines become "\n"
        body = re.sub(f"{NAV_START}.*?{NAV_END}", "", page, flags=re.S).rstrip()
        if len(re.findall(r"(?m)^\s*(?:>\s*)?```", body)) % 2:
            print(f"WARNING: {path.name} has an unclosed code block; links not added")
            continue
        new_page = f"{body}\n\n{NAV_START}\n\n---\n\n{' | '.join(links)}\n\n{NAV_END}\n"
        if new_page != page:
            path.write_text(new_page, encoding="utf-8", newline="\r\n")
            print(f"{path.name}: navigation links updated")


def build():
    files = section_files()
    out = []
    for path in files:
        number = int(path.stem[len("Section"):])
        found = list(headings(path))
        title = next((text for level, text, _ in found if level == 1), path.stem)
        title = re.sub(r"\s+", " ", title)
        title = re.sub(r"^Section \d+:\s*", "", title).replace(" -- ", ": ")
        out += [f"### {number}. [{title}]({path.name})", ""]
        entries = 0
        for level, text, anchor in found:
            if level in LEVELS:
                label = re.sub(r"\s+", " ", text).rstrip(":")
                indent = "  " * (level - LEVELS[0])
                out.append(f"{indent}- [{label}]({path.name}#{anchor})")
                entries += 1
        if entries:
            out.append("")
        print(f"{path.name}: {entries} entries")
    return "\n".join(out)


def main():
    page = INDEX.read_text(encoding="utf-8-sig")
    if page.count(START) != 1 or page.count(END) != 1 or page.index(START) > page.index(END):
        raise SystemExit(f"index.md needs one '{START}' line followed by one '{END}' line.")
    before = page.split(START)[0]
    after = page.split(END)[1]
    new_page = f"{before}{START}\n\n{build()}\n{END}{after}"
    changed = new_page != page
    INDEX.write_text(new_page, encoding="utf-8", newline="\r\n")
    print("index.md updated" if changed else "index.md already up to date")
    add_navigation(section_files())


if __name__ == "__main__":
    main()
