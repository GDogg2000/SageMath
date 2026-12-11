# SageMath Codespace

This is a repository of my notes for my sabbatical.  Notes are written in markdown files which can be read by most internet browsers.  Additionally, there are many tools that allow you to convert .md files to .pdf, create the table of contents, etc.

# Commands/Tools when working with this repository.

## Rebuilding the Table of Contents

The table of contents in `index.md` is generated from the `##` and `###` headings in the `Section*.md` files.  After adding, renaming, removing, or changing the level of a heading, rebuild it by running this command from the top folder of the repository:

> `python -I .claude/skills/rebuild-toc/build_toc.py`

Only the text between the `<!-- TOC START -->` and `<!-- TOC END -->` comments in `index.md` is replaced, so the rest of that file can be edited by hand.  In Claude Code, you can also type `/rebuild-toc`.

## Building a Single PDF of All the Notes

To create `SageMathNotes.pdf`, containing `index.md` followed by all of the sections, run this command from the top folder of the repository:

> `python -I tools/build_pdf.py`

This requires Python, Node.js, and an internet connection.  If you have changed any headings, rebuild the table of contents first so that its links are up to date.  


## Markdown to PDF Single File Conversion

#### Same Filename, Same Destination

> `npx md-to-pdf Section1.md`

#### Set Filename and Location of Generated PDF File

> `cat file.md | md-to-pdf > path/to/output.pdf`

