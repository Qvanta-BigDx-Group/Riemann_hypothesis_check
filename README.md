# Reproducing the Lean checks for RH and Dirichlet GRH

[![Check catalogue and source identity](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/catalogue.yml/badge.svg)](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/catalogue.yml)
[![Code Scan](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/code-scan.yml/badge.svg)](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/code-scan.yml)
[![Secret Scan](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/secret-scan.yml/badge.svg)](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/secret-scan.yml)
[![AI security scan](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/github-code-scanning/ai-scan/badge.svg)](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/actions/workflows/github-code-scanning/ai-scan)

**Qvanta Group** independently compiled the published Lean formalization of the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet L-functions. We built the readable edition from source and checked the types and axioms of five theorems. The [run report](verification/REPORT.md) distinguishes completed steps from pending checks.

The mathematical argument and Lean proofs are the work of the [upstream authors](#credit-and-provenance). Qvanta Group contributed the reproduction workflow, separate Lean checks, documentation and visualizations of the compiled declarations and source imports.

**26 December 2026 · 803/803 modules compiled · 5/5 theorem targets passed · 803/803 modules replayed.** All five upstream theorems and all five Qvanta wrappers used exactly `propext`, `Classical.choice` and `Quot.sound`. Lean's own kernel (`leanchecker`) accepted every module in a full replay on 26 December. Comparator and external kernels were not run. [Per-module times](verification/timings.json) · [Check status](verification/REPORT.md)

| Qvanta Group did | Qvanta Group did not |
|---|---|
| Compiled all 803 Lean files of the readable edition from source with Lean 4.35.0 and the pinned Mathlib, then replayed every module with Lean's kernel (`leanchecker`) | Prove the Riemann hypothesis or GRH: the mathematics and the Lean proof are the upstream authors' |
| Confirmed the source is byte-for-byte the pinned upstream tree (Git tree `55fe9c6c…`) | Replay Mathlib itself: the replay takes the imported Mathlib as given |
| Checked that the five theorems have the expected statements and use only `propext`, `Classical.choice` and `Quot.sound` | Run Comparator or an external kernel |
| Published the scripts, results, timings and figures needed to repeat these checks | Review the mathematical argument |

**Evidence** · [Recorded results](verification/results.json) · [Five explicit targets](verification/Check.lean) · [Build and memory report](verification/REPORT.md#timing-evidence)

The source build spanned about **6 h 16 min** on an Apple M2 with 16 GiB of memory, including a restart after 403 modules. A second run on 26 December, on an Apple M5 Max with 64 GiB, compiled the same source and passed the five checks in about **17 min**, then completed the full kernel replay in **14 min 24 s**. Qvanta Group did not run Comparator or external kernels.

## Also checked on the latest software releases

**On 26 December 2026 we also ran the proof on the latest stable releases on that date, Lean 4.37.1 and Mathlib v4.37.1, and every check we ran passed.** Elan 4.5.0 and Python 3.15.3 were also the latest stable releases.

| | Original edition | Ported edition |
|---|---|---|
| Lean | 4.35.0 | **4.37.1**, latest stable release |
| Mathlib | pinned commit `56a00585` | **v4.37.1**, latest stable release |
| Proof source | Unchanged upstream files | 456 of 803 files modified by Qvanta Group |
| Compile | Passed, 803 of 803 modules | Passed, 803 of 803 modules |
| Five statement and axiom checks | Passed | Passed |
| Full replay with Lean's kernel | Passed, 803 of 803 modules in 864 s | Passed, 803 of 803 modules in 636 s |
| Comparator and external kernels | Not run | Not run |
| Where | [main branch](lean/src) | [mathlib-v4.37.1 tag](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/tree/mathlib-v4.37.1) |

The original files do not compile on these newer versions, so Qvanta Group ported them. The files that state the five theorems are unchanged. The port is a modified version of the authors' proof and lives under its own tag, while this branch keeps their source unchanged. [What the port changed](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/blob/mathlib-v4.37.1/PORT.md) · [Recorded results](verification/port-4.37.1.json)

## Explore the proof in 3D

[![Proof anatomy, declarations reachable from five readable GRH results](figures/declarations-55408-rh.png)](visualization/Proof.html)

**[Open the 3D organism](visualization/Proof.html)** · **[Open the timed surface](figures/ProofSurface.html)** · [Viewer guide](visualization/README.md)

Download the raw HTML file and open it locally. The organism opens with **55,408 declarations** connected by **2,866,354 uses**. Choose a theorem and click **Locate result**. The first choice points to `riemannHypothesis`. Select **Readable GRH** for the 803-file view and its **Slowest file** control.

**The gold dot above marks [riemannHypothesis](lean/src/Main.lean#L5).** It is one of five results in Main. The graph contains 25,686 local declarations and 29,722 Mathlib declarations at the boundary. We stop at those Mathlib declarations, so their internal prerequisites are omitted.

| Longest arm · `MulZeroClass.toMul` | Most referenced root · `CommSemiring.toSemiring` |
|---|---|
| [![Longest arm, selected at center](figures/declarations-55408-arm.png)](figures/declarations-55408-arm.png) | [![Most referenced Mathlib declaration, selected at center](figures/declarations-55408-mathlib.png)](figures/declarations-55408-mathlib.png) |
| 2,548 users. The selected dot lies in the highest patch at full depth and default relief. | 19,328 users. This declaration has the most incoming references in the displayed graph. |

**All three pictures show one declaration graph.** The camera rotates to center the selected dot. Each edge records the use of a constant in a type or term, with local compiler auxiliaries collapsed. Nearby weights are smoothed together, so the most used declaration need not be on the longest arm. Neither length nor position establishes mathematical difficulty.

[How the surface was generated](METHODS.md#declaration-mode) · [Separate file-level comparisons and timings](visualization/README.md#file-level-comparisons)

## Navigating the collection

- [Overview PDF](overview.pdf) and [TeX source](overview.tex)
- [Manuscript map](CONTENTS.md) and [verification note](preprints/Reproducing-the-Lean-checks-for-RH-and-Dirichlet-GRH-December-25-2026/)
- [Lean library](lean/README.md), [formalization catalogue](lean/formalization.yaml) and [Comparator instructions](lean/ComparatorChallenges/README.md)
- [Mathematical reading notes](reasoning_traces/README.md) and [release history](history.md)

This layout follows [openai/math](https://github.com/openai/math). The checks and report are Qvanta Group's work.

## Where the zeros lie

The first result, [riemannHypothesis](lean/src/Main.lean#L5), concerns the real part of each nontrivial zero of the zeta function. The left panel marks five examples on the line **Re(s) = ½**. At the same heights in the right panel the magnitude of the zeta function falls to zero. These are five numerical examples of one statement. They are unrelated to the number of theorem declarations in Main.

![Five nontrivial zeros and the magnitude of zeta on the critical line](figures/critical-line.png)

[Figure calculation](visualization/critical_line.py) · [Numerical method](METHODS.md#critical-line-figure)

## Inspect the mathematics

This repository includes the **803 Lean files of the readable edition**. The Git tree ID of [src](lean/src) is `55fe9c6cb2e5be421c5871e772b6d736ecb5d164`, identical to the source tree at [the pinned upstream revision](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). Our own checks live outside that tree.

1. Start with [the definitions](lean/src/Statements.lean) and [the five results](lean/src/Main.lean). The first result uses Mathlib's own `RiemannHypothesis` proposition.
2. Follow [the symmetry argument](lean/src/New/Main.lean) from nonvanishing in the right half of the strip to the critical line. [OneSidedBound](lean/src/New/Reduction/OneSidedBound.lean) contains the upstream proof of `New.grh`.
3. Trace the estimates through [MainInequality](lean/src/New/Reduction/MainInequality.lean), [ShortAndEnough](lean/src/New/Reduction/ShortAndEnough.lean) and [LongForms](lean/src/New/Determinant/Twist/LongForms.lean). The authors' [guide](lean/GUIDE.md), [contents](lean/CONTENTS.md), [index](lean/INDEX.md) and [references](lean/REFERENCES.md) explain the route.
4. Compare [our explicit check targets](verification/Check.lean) with [the upstream challenge](lean/Challenge.lean). The challenge deliberately has placeholder proofs for Comparator. The proof modules and our checks do not import it.

## Run this checkout

With Git, Elan and Python 3.11+ installed, run from a clean clone

```sh
python3 scripts/check.py
```

To audit the recorded data without rebuilding, run `python3 scripts/audit_results.py`. This checks consistency only.

The build script checks the source tree ID, obtains the Mathlib cache, compiles the local proof, checks the upstream axiom list and type-checks our five wrappers. Each wrapper must accept the upstream theorem at the proposition written in our check file. The script requires the same three standard axioms for every wrapper. To inspect each step manually, use

```sh
cd lean
export LEAN_NUM_THREADS=4
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
lake env lean ../verification/Check.lean
```

## What we checked

| Edition | Evidence from this run |
|---|---|
| Original submission | Source import graph only |
| Readable GRH | All 803 modules built. The five statement and axiom checks passed. Lean's kernel accepted all 803 modules in a full replay |
| Compact GRH | Source import graph only |
| Community | Cache integrity and build freshness passed. All 818 project artifacts passed the cache script's checksum check. Lake reported all targets up to date |

The community cache took 1,009.87 seconds to fetch and prepare. A separate `lake build --no-build` took 10.91 seconds. Cache checks tell us that the published files arrived intact and that Lake considered the targets current. They do not recheck the proofs.

An independent local run of Lean uses the same underlying proof checker as the authors. We make no claim of an independent mathematical derivation, external kernel verification or review of every argument. [Michael Rubinstein's Waterloo page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) reports his own checks of both Lean proofs and links to checks by others.

## Repeat from a fresh upstream checkout

Use Git, Python 3.11 or later, Elan, a network connection and an empty working directory containing this repository's scripts. Review the pinned upstream code before running builds. From the repository root run

```sh
python3 scripts/verify.py
```

This fetches a fresh pinned checkout under `work/`, installs the specified Lean version through Elan, downloads the Mathlib cache and builds the project's own Lean files. The script stops on any failed check. Its local working files are ignored by Git. Keep the working directory separate from any existing Lean project.

The first theorem has Mathlib's type `RiemannHypothesis`. The second spells out the zero condition for the Riemann zeta function. The other three cover nonvanishing to the right of the critical line, zeros in the critical strip and the primitive character case for Dirichlet L-functions. See the pinned [statements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean) and [proof entry point](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean).

## Credit and provenance

- Levent Alpöge, with Claude, released the [original formalization](https://alpo.ge/remark.pdf). [homeowmorphism/riemann-hypothesis-original](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3) preserves the submission and adds verification infrastructure.
- Luke Sernau, colleagues at Anthropic and Claude produced the readable and compact editions in [lsernau/grh-lean](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207). We used their theorem statements, build configuration and axiom inspection script.
- The [Lean community maintainers](https://github.com/leanprover-community/riemann-hypothesis/tree/cd181234705059a5719c24808d66945e79a23cab) maintain the community edition derived from the readable proof and provide its cache workflow.
- The projects rely on [Lean](https://github.com/leanprover/lean4) and [Mathlib](https://github.com/leanprover-community/mathlib4). The community checkout also uses [Tau Ceti](https://github.com/TauCetiProject/TauCeti) and [Literature Links](https://github.com/mathlib-initiative/literature-links). [Elan](https://github.com/leanprover/elan) manages the toolchains.
- Mr. Mathematik's [Inside the 17-Million-Line Proof of the Riemann Hypothesis](https://www.youtube.com/watch?v=rO9WQuGAUh4) inspired the organism metaphor. We developed our own geometry and rendered the figures directly from source data. No video frames or creator code were used.

We redistribute the readable edition under its [Apache 2.0 license](LICENSE), with [NOTICE](lean/NOTICE) and [attribution](lean/ATTRIBUTION.md). The other editions are linked for comparison and visualization.

### Dependencies and checks

The readable edition's [NOTICE](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/NOTICE) and [attribution table](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/ATTRIBUTION.md) document the origins of individual declarations and dependencies. The [pinned manifest](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/lake-manifest.json) identifies the exact dependency repositories, including Batteries, Aesop, Qq, ProofWidgets, import-graph, LeanSearchClient, plausible and Cli.

The fresh-checkout script `scripts/verify.py` checks the resolved Mathlib revision, tests all five expected types with Lean and requires exactly the standard axiom set `propext`, `Classical.choice`, `Quot.sound` for every theorem. It runs `leanchecker` over the project's four module roots with one worker and compares the reported module names against the source inventory. Each module is replayed in its imported environment. This does not replay Mathlib from scratch or compare the statements against an independently supplied challenge using Comparator.

## How Qvanta Group conducted the checks

Qvanta Group used Lean 4, Mathlib, Lake and Python for this reproduction. Codex assisted with the scripts, build monitoring, figures and documentation. AI tools are not credited as authors of this report. Qvanta Group is responsible for its own verification report and welcomes corrections to the results or attribution.

Please report errors to [research@qvanta.io](mailto:research@qvanta.io). See [Qvanta Group mathematical research](https://qvanta.io/research/math) and our [Erdős collection](https://github.com/Qvanta-BigDx-Group/Erdos) for related work.

## Versions and citation

To cite this reproduction, use **Qvanta Group, Reproducing the Lean checks for RH and Dirichlet GRH**, with the [repository URL](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check) and the Git commit of the report you consulted. Cite the original proof and the shortened edition separately when discussing their mathematics.

The following notice applies to Qvanta Group's original contributions. The [upstream notices](lean/NOTICE) continue to apply to the redistributed material.

© 2024–2026 Qvanta® LLC. Qvanta® is a trademark of Qvanta® LLC.
