---
name: rebuild-toc
description: Rebuild the table of contents in index.md and the navigation links at the bottom of the Section*.md files. Use when the user asks to rebuild, update, or refresh the table of contents (TOC) or navigation links, or after they add, rename, remove, or re-level headings or sections.
---

# Rebuild the table of contents

From the project root, run:

```
python -I .claude/skills/rebuild-toc/build_toc.py
```

The script replaces only the text between `<!-- TOC START -->` and `<!-- TOC END -->` in `index.md`. It lists each `Section<N>.md` file with its `##` and `###` headings. Do not edit that part of `index.md` by hand.

It also writes Previous / Contents / Next links between `<!-- NAV START -->` and `<!-- NAV END -->` at the bottom of each section. The names in those links come from `SHORT_TITLES` in the script; add an entry there for a new section.

Afterwards, run `git diff --stat` and `git diff index.md` and give the user a short summary of what changed. Apart from what the script writes, do not edit the section files; if you notice a problem in a heading (such as a repeated number or a typo), mention it and let the user decide.

To list different heading levels, change `LEVELS` in the script.
