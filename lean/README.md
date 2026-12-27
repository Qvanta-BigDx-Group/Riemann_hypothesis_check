# Lean library

> **Ported version.** This branch is Qvanta Group's modification of the proof for the latest stable releases on 26 December 2026: Lean 4.37.1 and Mathlib v4.37.1. All 803 modules compiled, the five theorem and axiom checks passed, and Lean's kernel accepted all 803 modules in a full replay. See [PORT.md](../PORT.md). The text below describes the original edition on Lean 4.35.0, which is on the [main branch](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/tree/main).

The [803 files](src) are a port, with 456 files modified, of the readable edition from [lsernau/grh-lean](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh). Start with [Main](src/Main.lean), [Statements](src/Statements.lean) and the [reading guide](GUIDE.md). The [catalogue](formalization.yaml) maps all five results to the [Comparator challenge](ComparatorChallenges/README.md).

**Recorded run.** All 803 local modules compiled. Five upstream results and five wrapper terms each reported precisely the three standard axioms. [Machine-readable evidence](../verification/results.json) · [Run report](../verification/REPORT.md). Lean's own kernel accepted all 803 modules in a full replay on 26 December 2026. Comparator was not run.

From this directory, with Elan installed, run

```sh
export LEAN_NUM_THREADS=4
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
lake env lean ../verification/Check.lean
```

The first three commands after setting the thread count reproduce the upstream workflow. The last runs Qvanta Group's separate checks. For automated axiom comparison run `python3 scripts/check.py` from the repository root. Use one working directory for builds to avoid duplicating caches. See [results](../verification/REPORT.md) for the current status.

## Explore the dependencies

[Proof anatomy](../visualization/Proof.html) opens with 55,408 declarations. Select **Readable GRH** to switch to 803 local files and their imports. [The timed surface](../figures/ProofSurface.html) organizes the same readable modules by dependency level. Read the [viewer guide](../visualization/README.md) to distinguish file imports, declaration dependencies and Mathlib boundary nodes. The [recorded timings](../verification/timings.json) apply to files, including all proofs in each file.
