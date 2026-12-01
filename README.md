# Keeping It Safe in the Age of AI

**Cryptography After the 2026 Records Field**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI `10.5281/zenodo.24688919` *(placeholder)*

Five clocks run against an organisation's keys. The quantum clock is the
slowest of them. This book measures the five against each other, with the
sources rather than with opinions, and ends with a plan.

## What is in it

- **Part I — The field at 30 November 2026.** The five clocks; the 2026
  records and what they do and do not mean; what NIST standardised, and the
  four words — *acceptable*, *deprecated*, *disallowed*, *legacy use* — that
  decide an organisation's obligations.
- **Part II — The cryptanalytic clock.** RSA-896, factored in ten days on
  spare GPUs with a coding agent doing the porting; the four lattice
  papers of 30 November 2026 and their Lean 4 formalisation; the
  Cryptography Incident Review Group's assessment; and what an assistant
  that finds proofs faster does to a complexity class.
- **Part III — The census.** Four independent measurements of deployed
  cryptography, read against each other, and the gap between key
  establishment and certificates.
- **Part IV — What is available, and what it costs.** The deployable
  technology, the hybrid, the exposure model that prices a four-year
  delay, and the ordered plan.
- **Part V — The long tail.** Crypto-agility, the second family, the
  blind spots of every census, and the conclusion.

## Sources

The primary documents are in `research/sources/`: FIPS 203, 204 and 205;
NIST IR 8547 and SP 800-57; the RFCs; the four Anthropic papers and a clone
of the Lean formalisation; the Cryptography Incident Review Group's
assessment; Stephen Weis's factorisation write-up; the four censuses; and
Gupta and Mittal's exposure model. The ledger is
`research/SOURCE_LEDGER.md`.

## Building it

```sh
./build.sh                 # the book
sh build/make_covers.sh    # the covers
python3 build/geometry_sweep.py
```

XeLaTeX is required. The build converges on the page count: the number in
the colophon is read, injected and re-read until it stops moving, and the
build fails loudly if it will not settle.

## Honest accounting

The DOI is a placeholder and must be replaced before release. The lattice
results this book reports were published on 30 November 2026 at 20:54 UTC,
and the assessment that accompanies them the same evening; the factorisation
record is from 19 September 2026. Nothing that matters to a deployed system
was broken in 2026, and the book says so — but the cost of finding out
changed, and that is what sets deadlines.

## Licence

Apache License 2.0. See `LICENSE`.
