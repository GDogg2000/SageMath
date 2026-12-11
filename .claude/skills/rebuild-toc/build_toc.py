"""Rebuild the table of contents in index.md from the headings in Section*.md.

Only the text between the START and END markers is replaced, so anything else
in index.md (title, introduction, demo links) can be edited by hand.
"""
import re
from pathlib import Path

# This file lives in <project>/.claude/skills/rebuild-toc/
ROOT = Path(__file__).resolve().parents[3]
INDEX = ROOT / "index.md"
START = "<!-- TOC START -->"
END = "<!-- TOC END -->"
LEVELS = (2, 3)  # heading levels listed under each section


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


def build():
    files = [p for p in ROOT.glob("Section*.md") if re.fullmatch(r"Section\d+", p.stem)]
    files.sort(key=lambda p: int(p.stem[len("Section"):]))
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


if __name__ == "__main__":
    main()
