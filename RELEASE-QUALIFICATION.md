# Release qualification and twin-book crosswalk (candidate)

This is a reviewable adoption of the public CoPip/CoOmniVersa release pattern, not publication or a change to any manuscript. Source: [CoOmniVersa release R0](https://github.com/CoCivium/CoCivium/blob/main/docs/Strategy/COOMNIVERSA_RELEASE_R0.md), [CoPip crosswalk](https://github.com/CoCivium/CoPip/blob/main/KIDBOOK_COALL_RAILS_CROSSWALK_R0.md), [CoPip workflow](https://github.com/CoCivium/CoPip/blob/main/.github/workflows/build-ebook.yml), [advisory #3](https://github.com/CoCivium/IntelligentAliens/issues/3).

## Bounded release qualification
- Keep existing fixed editions and the separate editorial PR #2 intact.
- Verify the committed EPUB matches its manifest, then run EPUBCheck and retain the exact hash and report. The workflow defaults to v0.4; a later committed edition must be explicitly selected and independently reviewed. No preview upload or numbered release is automatic here.
- Review in a reader application: opening, cover, navigation, chapter flow, figures/alt text, representative links, endmatter. Record app/version and exact artifact digest, defects and acceptance.
- Review substantive claims: distinguish evidence, fiction, philosophical speculation and mathematical toy results. Preserve strongest counterarguments; no claim of universal risk probabilities without appropriate evidence.
- Resolve publication metadata, authorship, text/image rights and editorial acceptance before numbering a new public edition. Keep feedback, issues, revisions and rejected suggestions recoverable. Treat free listings as separate store decisions, not proof of release.
- FU follows its own existing [eight gates](https://github.com/CoCivium/CoCivium/issues/573); child-mode aspirations do not add a gate. A book preview and a coordinated launch are distinct milestones.

## Proposed title-based crosswalk
These are reading suggestions, not equivalence, verified teaching outcomes or a replacement for CoPip's own stable IDs.

| CoPip ID | Adult reading bridge (public source paths) |
|---|---|
| KB-H1 | [Four things we keep mistaking for one another](chapters/01-four-dimensions.md), [When two ideas meet](chapters/08-when-two-ideas-meet.md) — emotion and insight are not evidence. |
| KB-H2 | [The intelligence that lives between things](chapters/02-commons.md), [A civilization clever enough to set us free](chapters/09-collective-freedom.md) — cooperation and individual authority. |
| KB-H3 | [A theory that wants to be wrong](chapters/06-theory-that-wants-to-be-wrong.md), [The safe haven and the unreliable rule](chapters/21-safe-haven-unreliable-rule.md) — challenge assumptions without ignoring legitimate safeguards. |
| KB-H4 | [The difference between doing and enabling](chapters/03-regenerative-agency.md), [A common language for minds that need not think alike](chapters/15-common-language.md) — mutual improvement without erasing differences. |
| KB-H5 | [The difference between doing and enabling](chapters/03-regenerative-agency.md), [The leader without a crown](chapters/20-the-leader-without-a-crown.md) — purpose and accountable initiative. |
| KB-H6 | [A civilization clever enough to set us free](chapters/09-collective-freedom.md), [Civilizations that can afford to be wrong](chapters/17-civilizations-that-can-be-wrong.md) — avoid coercion; never imply a child must endure abuse or learn from a bully alone. |

H0 and H-infinity remain under the kid book's own editorial lineage; no doctrine or presumption of synthetic inner experience.

Staggered publishing: CoPip's public numbered editions may progress independently; the adult book adopts its validation pattern; Godspawn remains a separate fictional editorial lineage. Feedback and plain-language questions can flow in both directions without forwarding private manuscripts or identifying child readers.
