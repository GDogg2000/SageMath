"""Combine index.md and Section1.md ... Section7.md into SageMathNotes.pdf.

Requires Node.js (for md-to-pdf) and an internet connection (for MathJax).
"""
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "SageMathNotes.pdf"
COMBINED = ROOT / "_combined.md"  # temporary; must be here so image paths work
CONFIG = ROOT / "_pdf_config.json"  # temporary

MATHJAX_SETUP = (
    "window.MathJax = {tex: {inlineMath: [['$', '$']], displayMath: [['$$', '$$']]},"
    " svg: {fontCache: 'global'}};"
)

SETTINGS = {
    "launch_options": {"args": ["--no-sandbox", "--disable-setuid-sandbox"]},
    "script": [
        {"content": MATHJAX_SETUP},
        {"url": "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"},
    ],
    "css": "img { max-width: 100%; } pre code { white-space: pre-wrap; }",
    "pdf_options": {
        "format": "Letter",
        "margin": "20mm",
        "printBackground": True,
        "displayHeaderFooter": True,
        "headerTemplate": "<span></span>",
        "footerTemplate": (
            "<div style='width:100%; font-size:9px; text-align:center;'>"
            "<span class='pageNumber'></span></div>"
        ),
    },
}


def slug(text):
    """Same anchor rule that the table of contents uses."""
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def protect_math(text):
    """Stop the Markdown converter from eating backslashes and underscores in math."""
    parts = re.split(r"(`[^`\n]*`)", text)  # odd-numbered parts are inline code
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(
            r"\$\$.+?\$\$|\$[^$\n]+?\$",
            lambda m: re.sub(r"([\\_*])", r"\\\1", m.group(0)),
            parts[i],
            flags=re.S,
        )
    return "".join(parts)


def fix_links(text):
    """Turn links between files into links within the PDF."""
    # Section3.md#polar-plots -> #s3-polar-plots, and Section3.md -> #s3
    text = re.sub(r"\]\((?:\./)?Section(\d+)\.md#([^)]*)\)", r"](#s\1-\2)", text)
    text = re.sub(r"\]\((?:\./)?Section(\d+)\.md\)", r"](#s\1)", text)
    # Web pages in the repository can't be opened from a PDF, so name the file
    return re.sub(r"\[([^\]]*)\]\((?:\./)?(html/[^)]*)\)", r"\1 (`\2`)", text)


def convert(path, prefix=None):
    """Return the file's Markdown, adding an anchor before each heading."""
    out, prose, seen = [], [], {}
    in_code = False

    def flush():
        if prose:
            out.append(protect_math(fix_links("\n".join(prose))))
            prose.clear()

    page = path.read_text(encoding="utf-8-sig")
    # Previous / Next links make no sense inside a single document
    page = re.sub(r"<!-- NAV START -->.*?<!-- NAV END -->", "", page, flags=re.S)
    for line in page.splitlines():
        if re.match(r"\s*(>\s*)?```", line):
            flush()
            in_code = not in_code
            out.append(line)
        elif in_code:
            out.append(line)
        else:
            match = re.match(r"(#{1,6})\s+(.*?)\s*$", line)
            if match and prefix:
                anchor = slug(match.group(2))
                count = seen.get(anchor, 0)
                seen[anchor] = count + 1
                if count:
                    anchor += f"-{count}"
                if len(match.group(1)) == 1:
                    prose.append(f'<a id="{prefix}"></a>')
                prose.extend([f'<a id="{prefix}-{anchor}"></a>', ""])
            prose.append(line)
    flush()
    return "\n".join(out)


def main():
    npx = shutil.which("npx")
    if not npx:
        raise SystemExit("npx was not found.  Install Node.js first.")

    sections = sorted(
        (p for p in ROOT.glob("Section*.md") if re.fullmatch(r"Section\d+", p.stem)),
        key=lambda p: int(p.stem[7:]),
    )
    pages = [convert(ROOT / "index.md")]
    pages += [convert(p, f"s{p.stem[7:]}") for p in sections]

    try:
        COMBINED.write_text('\n\n<div class="page-break"></div>\n\n'.join(pages), encoding="utf-8")
        CONFIG.write_text(json.dumps(SETTINGS), encoding="utf-8")
        subprocess.run(
            [npx, "--yes", "md-to-pdf@5.2.5", COMBINED.name, "--config-file", CONFIG.name],
            cwd=ROOT,
            check=True,
        )
        COMBINED.with_suffix(".pdf").replace(OUTPUT)
        print(f"Created {OUTPUT}")
    finally:
        COMBINED.unlink(missing_ok=True)
        CONFIG.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
