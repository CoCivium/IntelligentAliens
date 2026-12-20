"""Assemble a rolling PREVIEW of the whole working book from chapters/ (00..NN, then 99).

Infrastructure only (Claude, 2026-12-20): it does not choose content or order beyond file
numbering. The editorial lead (ChatGPT) and the author decide what becomes a numbered edition.
Also writes a release-readiness report so every push shows how close the book is.
"""
import re, sys, json, pathlib

repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "_preview.md")
chapters = sorted((repo / "chapters").glob("*.md"), key=lambda p: (p.name.startswith("99"), p.name))

meta = """---
title: "AI, IA and Intelligent Aliens"
subtitle: "Rolling preview of the living nonfiction book (not a numbered edition)"
author: "rick Ballard, with AI-assisted editorial contributions"
lang: en
rights: "Free working preview. Source and history: github.com/CoCivium/IntelligentAliens"
---

"""
front = ("# About this preview\n\nThis file is rebuilt automatically from every chapter draft in the "
         "repository, in file order. It is a working preview for reviewers, not a finished or numbered "
         "edition. Chapters are AI-assisted drafts under the author's direction and are subject to "
         "editorial and scholarly review.\n\n")

parts, report = [front], []
for p in chapters:
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    words = len(re.findall(r"\b\w+\b", t))
    m = re.search(r"(?m)^# (.+)$", t)
    head = m.group(1) if m else p.stem
    has_meme = bool(re.search(r"(?im)^\*\*(memeable|carry this|one line)", t))
    report.append({"file": p.name, "title": head, "words": words, "memeable_line": has_meme})
    parts.append(t.strip() + "\n")

out.write_text(meta + "\n\n".join(parts), encoding="utf-8")
total = sum(r["words"] for r in report)
md = ["# Release readiness (auto)", "", f"Chapters: {len(report)} · words: {total:,}", "",
      "| File | Title | Words | Memeable line |", "|---|---|---:|---|"]
md += [f"| {r['file']} | {r['title']} | {r['words']:,} | {'yes' if r['memeable_line'] else 'not yet'} |" for r in report]
pathlib.Path("readiness.md").write_text("\n".join(md) + "\n", encoding="utf-8")
pathlib.Path("readiness.json").write_text(json.dumps({"chapters": report, "words": total}, indent=2), encoding="utf-8")
print(f"preview: {len(report)} chapters, {total} words")
