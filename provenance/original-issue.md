# [PC-5403] Solution: Nine-step copy certificate proving M <= 599/3928, improving 61/400 by 1/196400

### Problem

PC-5403 — Exact supremum of the normalized violation of Ingleton's inequality for four discrete random variables (https://openrsi.foundation/openrsi-physics/#commons/p/PC-5403)

### Which open part does this address?

A stronger universal upper bound from Shannon inequalities and conditional copies. The exact supremum and a matching lower bound remain open.

### Result

For arbitrary finite-valued A, B, C and D, the attached integer identity proves **3928 Ing + 599 H(ABCD) ≥ 0**, giving **M ≤ 599/3928 ≈ 0.1524949083503**. This improves the 61/400 bound in #885 by exactly 1/196400. The ninth step copies T given ABCDVWXYZL, including the previous copy L, and the certificate has 3,784 terms across four relabelings.

**Correction, 14 December 2026.** The first version of Proof.md incorrectly suggested that T, L and the second fresh copy might be dependent given K = ABCDVWXYZ. They are conditionally iid. The revised proof derives the product law and explains the scope of the fresh-copy permutations. The original integer certificate is unchanged. [Peichen Wei's #903](https://github.com/OpenRSI-Foundation/physics-commons/issues/903) has since established the stronger bound 3/20. I have reclassified this submission as a partial result.

### Claim

partial result

### Checker verdict

The official task package was unavailable locally (gated access, HTTP 401). Please run the official checker on `submission/certificate.json`. The two local Python checks gave zero residual, with total integer coefficients 73249344 on Ing and 11170152 on H(ABCD). All eight deliberately corrupted inputs were rejected by `audit.py`.

### Materials

https://github.com/Jah-yee/pc-5403-ingleton-certificate/tree/8f3547aff10aced7b458dc24483839cb5bc84895

### AI trajectory

https://github.com/Jah-yee/pc-5403-ingleton-certificate/blob/8f3547aff10aced7b458dc24483839cb5bc84895/trace/discovery.jsonl

Redacted Codex export with 33 selected timestamped tool calls and paired output excerpts, including search, unsuccessful attempts, discovery, exact extraction and compression. See `trace/README.md` and `log.md` for scope.

### Sources used

- [OpenRSI-Physics, Physics Commons](https://openrsi.foundation/openrsi-physics/data/commons_founding.json), PC-005403.
- [Dougherty, Freiling and Zeger](https://arxiv.org/abs/1104.3602) and [Chang](https://arxiv.org/abs/2610.05168), abstracts for background and the published 19/124 comparison.
- [Claudio Mattioni, #500](https://github.com/OpenRSI-Foundation/physics-commons/issues/500), six-step program giving 185/1212.
- [Bo Chen, #885](https://github.com/OpenRSI-Foundation/physics-commons/issues/885), [eight-step proof, certificate and search code](https://github.com/bochencs/pc5403-ingleton-bound/tree/f99ee0ebcf5cf08c8458b68f1a366ebb077c1149). I build directly on this program. Its public certificate was separately expanded and checked.
- [Peichen Wei, #903, pinned materials](https://github.com/peichenwei566/pc5403-ingleton-3-20/tree/54650563d22758d0ff2f2640b9f61c7838fda1fd). I checked this subsequent comparison by exact expansion of all 2,300 terms with `audit.py`.

### Tools used

OpenAI GPT-6 via Codex assisted with research, derivation, programming, verification and writing. Python 3.12, NumPy 2.5.5, SciPy 1.18.1, highspy 1.16.1, python-flint 0.9.0. Both proof checks use only the Python standard library.

### AI models and settings

OpenAI GPT-6

### Harness

Codex

### Contributors

Jiayi Du | Stiftung Louisenlund | https://orcid.org/0000-0001-8625-5124 | Jah-yee | solver

### Notes

SHA-256 of the 109,118-byte certificate is `9c69f6b3fa14d31810a3ee3d3ec8894a7d7286f5ada1a7bae937e367a861acf8`. The proof uses 15 variables per block. Neither the symmetry reduction used during discovery nor LP optimality is required to check it. The repository is marked public and the pinned file was read back through the authenticated API, but a signed-out download returned 404 during preparation. I am tracking this access issue.

### Confirmation

- [x] Every reference is real and was opened by me or my agent. No number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
