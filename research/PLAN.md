# The Quantum Deadline — research plan

**Working title:** *The Quantum Deadline: Cryptography After the 2026 Records Field*
**Author:** Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC
**Edition:** 2026 First Edition · Apache License 2.0
**DOI:** *unresolved — to be supplied by the owner; a placeholder is carried in the
identity file and printed as such*
**Facts current as of:** 30 November 2026, 23:55 UTC (the Anthropic papers were
published at 20:54 UTC on that date, so they are inside the stamp)

**Status:** research collected and reviewed → structure fixed below → drafting.

**This book is independent of *The RootSmith Handbook*.** No shared content, no
shared build, no cross-reference. The handbook was published on 30 November
2026 at a facts stamp of 14:20 UTC — before the Anthropic papers existed — and
is not touched by this project.

---

## 1. The thesis the evidence supports

The book's subject is a deadline. The research produced a finding that the
deadline is **not the one the title names**, and the finding is the spine:

> Four clocks are running. The quantum clock is the slowest of them. The
> binding one in 2026 is the clock set by the *cost of mathematical
> discovery* — and that cost fell twice in one quarter, by means that had
> nothing to do with quantum computers.

The evidence for each clock, in order of how well it is sourced:

| Clock | Set by | Status at 30 November 2026 | Evidence |
|---|---|---|---|
| **Cryptanalytic** | The cost of finding an attack | Moved twice in one quarter: RSA-896 factored in 10 days on idle GPUs (19 Sept 2026); a quasi-polynomial quantum algorithm for module-lattice problems published (30 Nov 2026) | Weis's write-up; the Anthropic papers and their Lean formalisation; the CIRG assessment |
| **Quantum** | The arrival of a CRQC | 100k–1M physical qubits to factor RSA-2048; 1–96 error-corrected logical qubits exist | Gidney 2021/2025; Webster 2026; Google 2025; Lavasani 2026 |
| **Standards** | NIST IR 8547's schedule | Quantum-vulnerable public-key cryptography deprecated after 2030, disallowed after 2035 | NIST IR 8547, final 27 Oct 2026 |
| **Deployment** | What is actually deployed | Key exchange is half-migrated; signatures have not started | CryptoCensus; the 32,011-domain measurement; Forescout; Sectigo |
| **Cost** | The exposure window | Starting the migration in 2030 instead of 2026 raises the expected exposed fraction of a 10-year confidentiality window from 0.37 to 0.54 | Gupta and Mittal, *Cybersecurity* (2026) |

The book does not claim the quantum threat is imaginary. It claims the
quantum threat is not the nearest one, and that a migration plan built only
around quantum timing will be late.

## 2. What must never be claimed

- **Not** that the Anthropic work breaks ML-KEM or ML-DSA. The papers say
  the opposite: "The algorithms are galactic: the bounds on their running
  times are asymptotic, and the algorithms are not practical for the
  parameter sets of ML-KEM and ML-DSA."
- **Not** that AI broke RSA. RSA-2048 remains unfactored, and the primary
  source says so: "It does not impact the security of deployed RSA-2048
  keys." What changed is the *engineering* cost of a 896-bit factorisation.
- **Not** that a quantum computer is close. The honest statement is that
  the physical-qubit estimate moved by two orders of magnitude in five
  years because the accounting improved, and that the machines do not
  exist.
- **Not** that the lattice conjecture is broken. Anthropic's own words are
  that the results "lower our long-term confidence in structured
  lattices", and the CIRG's that the significance is "asymptotic".
- **Not** that the census measures the whole internet. It measures
  container images, 32,011 domains, 160 million SSH hosts and 500
  security leaders — and the book says which is which, every time.

## 3. Structure — five parts, sixteen chapters

**Part I — The field, at 30 November 2026**
1. **Five clocks.** What a deadline is made of; the five that are running;
   which one binds and why the answer changed this quarter.
2. **The 2026 records field.** The surface-code threshold result, the
   LDPC architecture, the colour-code result, Gidney's two estimates, the
   logical-qubit range — and what "the records" does and does not mean.
3. **What NIST standardised, and what it did not.** FIPS 203, 204, 205;
   the three words *acceptable*, *deprecated*, *disallowed*, and *legacy
   use*; the schedule; the gap between a published standard and a deployed
   one.

**Part II — The cryptanalytic clock**
4. **RSA-896.** The 19 September 2026 record in full: the GNFS
   unchanged, the GPU port, the orchestration, the 2,048 H100s, the 30
   GPU-years, the ten days, and what the primary source says about
   RSA-1024 and RSA-2048.
5. **The galactic attack.** The four Anthropic papers: what a
   quasi-polynomial quantum algorithm for module lattices is, what
   "galactic" means, and the precise scope of the claim.
6. **The Lean.** 132 statements carrying the main theorems, 190
   intermediate, 63 about the definitions of P, BPP, PSPACE and BQP; what
   a machine-checked theorem is worth that a peer-reviewed one is not.
7. **The assessment.** Anthropic's own statement, the CIRG's, and the six
   recommendations — the last of which (standardise more families) is the
   one with the longest lead time.

**Part III — The census**
8. **The census of vulnerable systems.** CryptoCensus, the 32,011-domain
   measurement, Forescout across 160 million SSH hosts, and Sectigo's 500
   leaders, read against each other and against what each does not see.
9. **The signature gap.** Why key exchange is half-migrated and signatures
   are not: the certificate is the part with a trust anchor, a validity
   period and a revocation path, and all three are the reason.

**Part IV — The cost**
10. **The hybrid and the alternatives.** RFC 10024, the composite
    signature, and CIRG's "different mathematical foundations".
11. **The exposure model.** Gupta and Mittal's X, Y, T_q, T_s, T_c; the
    exposed fraction; what the numbers say about starting in 2026 rather
    than 2030, and what they say when the Q-day is early rather than
    midline.
12. **The plan.** Inventory first, then priority by confidentiality
    lifetime, then the hybrid at the edge, then the private PKI, then
    the archive. With the evidence each step requires.

**Part V — The long tail**
13. **Crypto-agility.** The only answer that survives a surprise, priced.
14. **The next family.** What CIRG asks for, what exists, and the gap
    between an additional scheme and a standard.
15. **What the census cannot see.** The blind spots: shadow PKI, keys in
    memory, vendor products, the archive.
16. **Conclusion: what the deadline is.** What the owner should do in
    2027, and what to stop doing.

## 4. Figures (14)

`fig_clocks` the five clocks · `fig_records` the physical-qubit cost curve
2021–2026 · `fig_logical` the logical-qubit range against the requirement ·
`fig_nist` the IR 8547 schedule as a timeline · `fig_rsa_ladder` the factoring
record ladder with the two AI-assisted records marked · `fig_rsa_cost` the GNFS
cost curve with the port marked · `fig_galactic` asymptotic against practical ·
`fig_lean` papers → PaperDefs → CryptoDefs → Challenge · `fig_census` the four
census sources side by side · `fig_sig_gap` key exchange against certificates ·
`fig_exposure` E[f] against migration start year · `fig_sensitivity` E[f]
against the confidentiality window · `fig_plan` the ordered migration plan ·
`fig_clocks2` the deadline map by data class.

## 5. Tables (18)

`tbl_clocks` · `tbl_records` · `tbl_logical` · `tbl_fips` · `tbl_8547` ·
`tbl_rsa_ladder` · `tbl_rsa896_compute` · `tbl_papers` · `tbl_lean` ·
`tbl_cirg` · `tbl_census` · `tbl_cryptocensus` · `tbl_cert_algs` ·
`tbl_factors` · `tbl_exposure` · `tbl_sensitivity` · `tbl_plan` ·
`tbl_competing`.

## 6. Primary sources, all in `research/sources/`

**The Anthropic work.** Four papers as PDFs with extracted text
(283 + 114 + 95 + 49 pages), the repository README, and a shallow clone of
`anthropics/formal-math` (123 MB) with the Lean sources, the `PaperDefs`
theorem statements and the `CryptoDefs` machine model.

**The CIRG assessment.** `Initial Assessment of Anthropic's Findings on
Lattice Cryptography`, 30 November 2026, saved as text. Note the disclosure
date it records: Anthropic shared the results with the group on **16
November 2026**, two weeks before the public release.

**The RSA records.** Weis's write-up of 19 September 2026 with the compute
breakdown, phases and sieve parameters; the factors.

**The standards.** FIPS 203, 204, 205, 197, 186-5; SP 800-57; SP 800-131A
Rev. 3; IR 8547; RFCs 10024, 7748, 8032, 9881, 10073, 8785, 9162, 9180,
9794, 8446, 6962, 8392, 9334.

**The census.** CryptoCensus (SBSeg 2026, 13 pages); the 32,011-domain
measurement (arXiv 2606.16473, 16 pages); the Forescout figures and the
Sectigo survey, both secondary and labelled as such.

**The cost.** Gupta and Mittal, *Post-quantum readiness and cryptographic
transition planning for enterprise cloud*, *Cybersecurity* 9:147 (2026),
DOI 10.1186/s42400-026-00579-2 — 13 pages with Tables 5 to 8 and the
Monte Carlo procedure.

**The quantum records.** Gidney 2021 and 2025; Webster 2026 (the Pinnacle
architecture); Lavasani 2026 (the colour-code result); Google 2025.

## 7. Decision log

- **D1 — The thesis is the finding, not the frame.** The title carries the
  search term; the argument is that the quantum clock is the slowest of the
  five. Written so that a reader who disagrees with the thesis can still use
  the book as the reference it also is.
- **D2 — The Anthropic papers are quoted, not characterised.** The book
  quotes the papers, the CIRG statement and Anthropic's own statement, and
  gives the Lean formalisation its own chapter, because the strongest thing
  in the story is that the result is checkable.
- **D3 — The census chapter says what each measurement cannot see.** Four
  census sources, four different universes; the chapter's job is to keep
  them apart.
- **D4 — The cost chapter reproduces the published tables** rather than
  re-deriving them, and states the model's assumptions: the Q-day
  distribution, the tail to 40 years, N = 200,000, the worst-case standard
  error of 1.1 × 10⁻³.
- **D5 — The competing books get a table, not a chapter.** Four titles,
  what each covers, and the date each predates. The honest claim is that
  the gap is the 30 November material, not the whole subject.
- **D6 — DOI unresolved.** A placeholder is printed and flagged in the
  build notes. It is one variable and one rebuild.

## 8. Open items

- **The DOI.** Reserved by the owner, or carried as a printed placeholder.
- **The title and subtitle** are as the owner specified them; the subtitle
  is accurate as far as it goes, and the argument of the book is the
  correction it carries.
- The ISBN placeholder follows the house convention.
