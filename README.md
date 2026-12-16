> **Historical archive.** See [account continuity and current status](ARCHIVE.md). This mirror preserves the original work and chronology; its numerical bound is not the current record.

# PC-5403 · A nine-step upper bound for normalized Ingleton violation

Jiayi Du · Stiftung Louisenlund · [ORCID](https://orcid.org/0000-0001-8625-5124)

For any four jointly distributed finite-valued random variables the enclosed certificate proves

$$3928\,\mathrm{Ing}+599\,H(ABCD)\ge 0.$$

At positive joint entropy this gives **M ≤ 599/3928 ≈ 0.1524949083503**. The improvement over [Bo Chen's 61/400](https://github.com/OpenRSI-Foundation/physics-commons/issues/885) is exactly 1/196400. The exact supremum remains open. The key step is a second copy of T conditioned also on the first copy L. The derivation and attribution are in [Proof.md](Proof.md).

[Peichen Wei, #903](https://github.com/OpenRSI-Foundation/physics-commons/issues/903) has since established the stronger upper bound **3/20**. This revision corrects the conditional independence discussion in the original proof. `python3 -I families.py` runs additional exact examples and counterexamples for that discussion.

## Check the proof

Run from this directory with Python 3.10 or later. The two checks use only the standard library and read the same certificate. Both are local checks. The official checker requires a gated task package and was unavailable during preparation.

```sh
python3 -I audit.py submission/certificate.json --expected 599/3928 --negative --sha256 9c69f6b3fa14d31810a3ee3d3ec8894a7d7286f5ada1a7bae937e367a861acf8
python3 -I sets.py
```

`audit.py` interprets the copy steps and expands integer coefficients in bitmask coordinates. It rejects eight corrupted inputs. `sets.py` fixes the nine-step program independently, uses named sets, expands each mutual information as a difference of conditional entropies and subtracts the target constructed from its definition. They share the mathematical copy lemma. See [check_output.txt](check_output.txt) and [sets_output.txt](sets_output.txt).

## Reproduce the search

The search is optional. The proof does not rely on LP optimality, symmetry assumptions or floating-point tolerances. [log.md](log.md) describes the experiments and [trace/](trace/) contains a redacted, timestamped extract of the Codex tool calls and outputs. The research, code and text were produced with OpenAI GPT-6 via Codex.

Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1, highspy 1.16.1 and python-flint 0.9.0 were used. Run these commands from a writable copy of `search/` with those dependencies. Alternative LP bases can yield different certificates. Always verify the resulting file separately.

```sh
python3 tower.py 2 1 2
python3 recover.py 212 599/3928
python3 lift.py 212 599/3928
python3 restrict.py
python3 shrink.py
python3 exact.py 212 599/3928 thin2.npy
python3 -I ../audit.py candidate212.json --expected 599/3928 --negative
```

`submission/` contains only the certificate. Text and data are CC BY 4.0 and code is Apache-2.0. Third-party sources remain subject to their respective terms.
