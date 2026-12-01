# Source ledger — Keeping It Safe in the Age of AI

Every source this book rests on, with what it supports and how it was
checked. The documents themselves are in `research/sources/`, and the ones
that are not redistributable are cited by their identifier.

**Checked in full** means the document was downloaded and read, and the
quoted material was read out of the local copy. **Record** means the
bibliographic entry was confirmed and the full text was not read, and
nothing load-bearing rests on it. **Secondary** means a vendor or trade
source, used only for dated status figures and labelled as such where it
appears.

---

## A. The standards

| # | Source | Supports | Check |
|---|---|---|---|
| S1 | NIST, *FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard*, 13 August 2024. DOI `10.6028/NIST.FIPS.203` | The parameter sets of Table 2, the sizes of Table 3, the decapsulation-failure definition, the implicit rejection of §7.4 | checked in full (`fips203.pdf`, `fips203.txt`) |
| S2 | NIST, *FIPS 204: Module-Lattice-Based Digital Signature Standard*, 13 August 2024. DOI `10.6028/NIST.FIPS.204` | The ML-DSA parameter sets and the sizes of Table 2 | checked in full |
| S3 | NIST, *FIPS 205: Stateless Hash-Based Digital Signature Standard*, 13 August 2024. DOI `10.6028/NIST.FIPS.205` | The twelve parameter sets of Table 2, and the §11 security-strength claim quoted in Chapter 4 | checked in full |
| S4 | NIST, *FIPS 197: Advanced Encryption Standard*. DOI `10.6028/NIST.FIPS.197` | AES and the Grover margin | checked in full |
| S5 | NIST, *SP 800-57 Part 1 Rev. 5: Key Management*. DOI `10.6028/NIST.SP.800-57pt1r5` | The security-strength categories | checked in full |
| S6 | NIST, *SP 800-131A Rev. 3 (initial public draft)*. DOI `10.6028/NIST.SP.800-131Ar3.ipd` | The transition tables | checked in full |
| S7 | NIST, *IR 8547: Transition to Post-Quantum Cryptography Standards*, final, 27 October 2026. DOI `10.6028/NIST.IR.8547` | The deprecation and disallowance dates, the four terms of approval, the categories of Table 1, the signature families of Table 2, the recommendation of ML-KEM-768 as the default parameter set, and the statement that NIST has no current plans to select any additional KEMs | checked in full |

## B. The results of 30 November 2026

| # | Source | Supports | Check |
|---|---|---|---|
| R1 | Anthropic, *Galactic quasi-polynomial quantum algorithms for integral and module lattices*, paper 1 of four. `https://github.com/anthropics/formal-math` | 283 pages; the abstract's statement that the algorithms "are not practical for the parameter sets of ML-KEM and ML-DSA"; the definition of *galactic* | checked in full (`paper-01-galactic.pdf`) |
| R2 | Anthropic, *Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP*, paper 2 | 114 pages | checked in full |
| R3 | Anthropic, *A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates*, paper 3 | 95 pages | checked in full |
| R4 | Anthropic, *Public-key encryption from GapSVP within Õ(n), classically*, paper 4 | 49 pages | checked in full |
| R5 | Anthropic, *Four papers on lattices: a Lean 4 formalization*, repository README, `PaperDefs/`, `CryptoDefs/`, `Challenge/` | The counts of statements and theorems; the statement that no conjecture and no published theorem is assumed; the logarithmic-factor qualification; the two unformalised remarks; the conditional remark; the single admitted gap | checked in full (`anthropic-lattices-README.md`); the repository is cloned locally at `research/lean-formal-math/` and is **not** redistributed here, because it is a third-party work under its own licence |
| R6 | Anthropic, statement on the release, 30 November 2026 | The "no practical, real-world consequences" sentence; the lowering of long-term confidence in structured lattices; the recommendation to continue the transition; the account of the disclosure to outside cryptographers and the United States government | checked in full |
| R7 | Cryptography Incident Review Group, *Initial Assessment of Anthropic's Findings on Lattice Cryptography*, 30 November 2026. `https://cirg.org/statements/1/` | The date of the private sharing, 16 November; the assessment of the NIST standards; the six recommendations | checked in full (`cirg-statement-2026-11-30.txt`) |

## C. The factoring records

| # | Source | Supports | Check |
|---|---|---|---|
| F1 | Weis, S. A., *RSA-896*, 19 September 2026. `https://saweis.net/posts/rsa-896` | The factors; the compute — up to 2,048 H100s, about 30 GPU-years, 177,929 GPU-hours of sieving, 10.07 days; the sieve parameters; and the conclusion that RSA-2048 is unaffected while RSA-1024 is within reach of a datacentre | checked in full (`weis-rsa-896-2026-09-19.txt`) |
| F2 | *RSA numbers*, the challenge list | The list of factored numbers, the 2026 records, and the naming convention that Chapter 4 warns about | record |
| F3 | Castryck, W., and Decru, T. (2022) | The classical break of the isogeny family | record — the year and the family only; the technique is not described in the book |
| F4 | Beullens, W. (2022) | The practical break of Rainbow | record — the year and the family only |

## D. The census

| # | Source | Supports | Check |
|---|---|---|---|
| C1 | Kapelinski, C., and Kreutz, D., *CryptoCensus: Cryptographic Posture and Post-Quantum Readiness of Docker Hub*, SBSeg 2026 | 11,962 images, 4,211,380 public-key assets, 100 per cent quantum-vulnerable and none post-quantum, 801 images with a post-quantum library and no key, the weak-cryptography findings | checked in full (`cryptocensus-sbseg-2026.pdf`) |
| C2 | *Measurement Study of Post-Quantum Readiness of Internet: 2026*, arXiv:2606.16473 | 32,011 domains, 49.3 per cent hybrid key exchange, 0 per cent post-quantum certificates, the RSA and ECDSA shares | checked in full |
| C3 | Forescout Research — Vedere Labs, 24 June 2026 | The SSH and TLS adoption figures over 160 million hosts and the enterprise device breakdown | secondary |
| C4 | Sectigo, *2026 State of Crypto Agility Report*, 28 October 2026 | The survey of 500 leaders, conducted by Censuswide between 2 and 21 July 2026 | secondary |

## E. The cost model

| # | Source | Supports | Check |
|---|---|---|---|
| M1 | Gupta, A., and Mittal, S., *Post-quantum readiness and cryptographic transition planning for enterprise cloud*, *Cybersecurity* 9:147 (2026). DOI `10.1186/s42400-026-00579-2` | The exposure fraction and its formula; the two decision-support metrics; the Monte Carlo procedure with 200,000 samples and a worst-case standard error of 1.1 × 10⁻³; the two deterministic heuristics; and Tables 6, 7 and 8 | checked in full (`migration-cost-2026.pdf`) |

## F. The hardware record

| # | Source | Supports | Check |
|---|---|---|---|
| H1 | Gidney, C., and Ekerå, M. (2021), *Quantum* 5, 433 | The twenty-million-qubit estimate | record |
| H2 | Gidney, C., *How to factor 2048 bit RSA integers with less than a million noisy qubits*, arXiv:2505.15917 (2025) | The estimate, the unchanged assumptions, and the (0.5 + ε)n logical-qubit requirement | checked in full |
| H3 | Webster, P., et al., *The Pinnacle Architecture*, arXiv:2602.11457 (2026) | The hundred-thousand-qubit estimate, the error rate and timings on which it depends, and the claim of an order of magnitude fewer physical qubits | checked in full |
| H4 | Lavasani, A., et al., *Quantum error correction well below the color code threshold*, arXiv:2610.24077 (2026) | A second family's threshold result | checked in full |
| H5 | Google Quantum AI and Collaborators, *Quantum error correction below the surface code threshold*, *Nature* 638, 920–926 (29 January 2025) | The threshold demonstration | record — behind a paywall; the abstract and the press material were read |

## G. The Internet standards

| # | Source | Supports | Check |
|---|---|---|---|
| I1 | Kwiatkowski, K., et al., *Post-quantum hybrid ECDHE-MLKEM Key Agreement for TLSv1.3*, RFC 10024 (August 2026) | The construction, the 64-byte shared secret, the order of the two secrets, and the requirement that the all-zero check be performed | checked in full |
| I2 | Stebila, D., et al., *Hybrid key exchange in TLS 1.3*, RFC 9954 (July 2026) | The combiner design | checked in full |
| I3 | Massimo, J., et al., *Internet X.509 PKI — Algorithm Identifiers for ML-DSA*, RFC 9881 (October 2025) | That a lattice signature can go into a certificate | checked in full |
| I4 | Ounsworth, M., et al., *Composite ML-DSA for Internet X.509*, RFC 10073 (November 2026) | The composite form | checked in full |
| I5 | Langley, A., et al., *Elliptic Curves for Security*, RFC 7748 | The all-zero shared secret check | checked in full |
| I6 | Barnett, C., *Edwards-Curve Digital Signature Algorithm*, RFC 8032 | Ed25519 | checked in full |
| I7 | Laurie, B., et al., *Certificate Transparency*, RFC 6962; RFC 9162 | The append-only public log | checked in full |
| I8 | Rescorla, E., *The Transport Layer Security Protocol Version 1.3*, RFC 8446 | The transcript and the key schedule | checked in full |
| I9 | Gillmore, J., *PKCS#11 URI Scheme*, RFC 7512 | Naming objects in a token | checked in full |

---

## Method

1. Every technical number in the book is read out of a local copy of the
   document that states it, not from a summary, a press release or a
   cached memory. The extractions are kept in `research/sources/` so the
   reading can be repeated.
2. Every citation carries an identifier that resolves: an RFC number, a
   DOI, an arXiv identifier, a NIST document number, or a repository path.
3. Where two sources disagree, the book says so and cites both.
4. Claims about the software are checked against the code, not against its
   documentation.
5. Where a figure is a vendor's own survey of its own customers, it is
   labelled as such at the point of use.
