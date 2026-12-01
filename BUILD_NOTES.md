# Build notes — Keeping It Safe in the Age of AI

**Title:** *Keeping It Safe in the Age of AI: Cryptography After the 2026 Records Field*
**Author:** Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC
**Edition:** 2026 First Edition · Apache License 2.0
**DOI:** `10.5281/zenodo.24712179`
**Facts current as of:** 30 November 2026, 23:55 UTC

## 1. Extent

| | |
|---|---|
| Pages | 145 text pages, plus full-bleed front and back covers (147 leaves) |
| Words | 32,775 |
| Chapters | 18, in five parts |
| Figures | 15, all computed from the cited sources |
| Tables | 19 |
| Index | 52 headwords |
| Trim | 6.00 × 9.00 in |

## 2. Structure

- **I The Field at 30 November 2026** — five clocks; the 2026 records; what NIST standardised.
- **II The Cryptanalytic Clock** — RSA-896; the galactic attack; the Lean; the assessment; what an AI does to a complexity class.
- **III The Census** — the four censuses; the signature gap.
- **IV What Is Available, and What It Costs** — the technology landscape; the hybrid; the exposure model; the plan.
- **V The Long Tail** — agility; the next family; the blind spots; the conclusion.

## 3. The cover

Drawn at random from the fixed fourteen-item house pool. The first draw was
cyberpunk neon (seed `13319056574612721180`), which is the cover idiom of an
existing title in this set and does not suit a book about measurement, so
one redraw was taken: **ink and line art** (seed `12389713324479412565`).
Both draws are recorded in `research/cover_draw.json`.

## 4. Verification

| Check | Result |
|---|---|
| `grep -c '^!' main.log` | 0 |
| `grep -c 'Missing character' main.log` | 0 |
| `grep -c 'Overfull' main.log` | 0 |
| `grep -c 'Warning' main.log` | 0 |
| `build/geometry_sweep.py` | 0 escaped words, 0 overlapping pairs, 0 brace imbalance |

## 5. Defects found and fixed in the build

1. **Thirty-eight heading arguments lost their closing brace** in the
   chapter sources, which would have swallowed the paragraph beneath each
   one. Repaired mechanically.
2. **`\acute{e}` used in text mode**, which is a mathematics command and
   produced "Missing $ inserted" inside a table cell.
3. **A `\\` inside a table cell's bold heading**, which ends the row rather
   than breaking the line.
4. **Eleven tables wider than the measure**, because a fixed `l` column does
   not wrap and a long identifier squeezed the text columns.
5. **Two tables that did not fit on a page**, converted to `longtable`.
6. **The `\part` redefinition placed outside `\makeatletter`**, so the
   internal macros were read as text.
7. **Figure annotations overlapping**, in the ladder, the galactic chart and
   the deadline map.
8. **A figure's note drawn outside its own axes**, which put text on the
   page outside the text block.

## 6. Items for the owner

1. **The Zenodo record.** `10.5281/zenodo.24712179` is the owner's
   reservation and must be published before the book is released: the
   number is on the cover, the copyright page and the colophon.
2. **The title.** *Keeping It Safe in the Age of AI: Cryptography After the
   2026 Records Field*, from the owner's wording. The working title was
   *The Quantum Deadline*; both are recorded here. The repository was
   renamed to match.
3. The ISBN placeholder.
4. **The Zenodo record** must be published before release.

## 7. Files

`source/identity.tex` — the single identity file, read by the preamble and
both covers. `source/preamble.tex`, `source/frontmatter.tex`,
`source/body.tex`, `source/backmatter.tex`, `source/chapters/ch01–ch18.tex`,
`source/cover_front.tex`, `source/cover_back.tex`.
`build/make_figures.py`, `build/make_cover_art.py`, `build/mark_index.py`,
`build/geometry_sweep.py`, `build/make_covers.sh`, `build.sh`.
`research/PLAN.md`, `research/SOURCE_LEDGER.md`, `research/cover_draw.json`,
`research/sources/` — the primary documents themselves, with the text
extractions: the three NIST FIPS, NIST IR 8547, SP 800-57 and SP 800-131A,
the fourteen RFCs, the four Anthropic papers, the repository README, the CIRG
assessment, the Weis write-up, CryptoCensus, the internet measurement, the
exposure model and the four record papers. The Lean formalisation is
cloned locally at `research/lean-formal-math/` and is **not** redistributed
here: it is a third-party work under its own licence, and the book cites it
by its repository and commit.
