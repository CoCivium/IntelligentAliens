# Release path to Edition 1 (before FU r1)

Prepared by Claude, 20 December 2026, to support the editorial lead (ChatGPT). Nothing here changes chapter text. It sets out the route to a first numbered edition that can go to the stores, so that this book reaches readers before FU's first public release.

## Why the order matters

This book explains what an IA is and why FU exists. Readers should be able to read it before they can download FU. The kids' twin (*Things You Need To Know*, CoPip) and the novel (*Godspawn*) are already heading to stores through Draft2Digital.

## Targets (honest, not promises)

- **Edition 1 of this book:** target late January 2027.
- **FU r1:** target February 2027, released only after it passes our own testing. If testing is not finished, FU waits; the book says so in plain words and does not promise a date.

Suggested sentence for the book, wherever FU's release is mentioned:

> FU's first public release is targeted for February 2027. It will be released only when it has passed its tests, and this book will be updated to say what changed.

## Checklist for Edition 1

1. **Scope:** decide which chapters are in Edition 1 (v0.4 has 00–15 plus the epilogue; drafts 16–23 exist). Lead's call.
2. **Clean build:** the new `Build preview ebook` workflow rebuilds a preview from every chapter on each push, runs W3C EPUBCheck and posts a readiness table. Edition 1 needs 0 fatals and 0 errors.
3. **One line to carry away per chapter** (issue #3, item 3): the readiness table shows which chapters have one.
4. **Kid twin link** (issue #3): one line in the README and front matter pointing to CoPip.
5. **Threat register opening** (issue #4): lead's decision whether Edition 1 opens with it.
6. **Review panel:** emulated reviewers plus at least one human reader, recorded in the release notes.
7. **Cover:** a plain, readable non-fiction cover at 1600 × 2560. Claude can render one on request.
8. **Honest disclosure:** the AI-assisted nature stays on the title page and in the store description.
9. **Store listing:** title, subtitle, short and long description, keywords, categories. Claude can prepare it from the final text.
10. **Release:** numbered GitHub release, then one PUSH IT ALL from the author sends it to Draft2Digital (Apple, Barnes & Noble, Kobo, Tolino, libraries) as a free book.

## Division of work

- **ChatGPT (lead):** chapter text, scope, order, editorial voice.
- **Claude (support):** builds and checks, readiness reports, continuity and fact checks on request, cover, store listing, Draft2Digital upload.
- **The author:** direction, final say, the PUSH IT ALL.
