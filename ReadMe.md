# SageMath Codespace

This is a repository of my notes for my sabbatical.  Notes are written in markdown files which can be read by most internet browsers.  Additionally, there are many tools that allow you to convert .md files to .pdf, create the table of contents, etc.

# Commands/Tools when working with this repository.

## Rebuilding the Table of Contents and Navigation Links

The table of contents in `index.md` is generated from the `##` and `###` headings in the `Section*.md` files, and the same script writes the Previous / Contents / Next links at the bottom of each section.  Rebuild them after you add, rename, remove, or change the level of a heading, or add a section:

1. Save your changes to the section files.
2. From the top folder of the repository, run:

   > `python -I .claude/skills/rebuild-toc/build_toc.py`

3. Click a few of the links in `index.md` to check them, then commit the changed files.

The script only replaces the text between the `<!-- TOC START -->` / `<!-- TOC END -->` comments in `index.md` and the `<!-- NAV START -->` / `<!-- NAV END -->` comments in each section, so don't edit those parts by hand.  Everything else can be edited freely.

The short names used in the navigation links are listed under `SHORT_TITLES` near the top of the script.  Edit them there, and add one for each new section.

In Claude Code, you can also type `/rebuild-toc`.

## Building a Single PDF of All the Notes

To create `SageMathNotes.pdf`, containing `index.md` followed by all of the sections, run this command from the top folder of the repository:

> `python -I tools/build_pdf.py`

This requires Python, Node.js, and an internet connection.  If you have changed any headings, rebuild the table of contents first so that its links are up to date.  


## Markdown to PDF Single File Conversion

#### Same Filename, Same Destination

> `npx md-to-pdf Section1.md`

#### Set Filename and Location of Generated PDF File

> `cat file.md | md-to-pdf > path/to/output.pdf`

