# Qvanta Group verification report

**26 December 2026 · 803/803 modules compiled · 5/5 theorem targets passed · 803/803 modules replayed.** All five upstream theorems and all five Qvanta wrappers used exactly `propext`, `Classical.choice` and `Quot.sound`. Lean's own kernel (`leanchecker`) accepted every module in a full replay on 26 December. Comparator and external kernels were not run.

This report covers two local runs of the original edition by Qvanta Group: the source build of 25 December, and a second run of 26 December that repeated the build and checks and completed the kernel replay. It also covers a [port to the latest stable releases](#port-to-the-latest-stable-releases-26-december). A completed check is recorded only after the corresponding command returns successfully. Upstream results are not counted as ours.

## Inputs

| Item | Recorded value |
|---|---|
| Source | [lsernau/grh-lean, readable edition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh) |
| Source tree | `55fe9c6cb2e5be421c5871e772b6d736ecb5d164` |
| Lean | 4.35.0, arm64 macOS |
| Mathlib | `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Hardware class | 25 December: Apple M2, 16 GiB unified memory. 26 December: Apple M5 Max, 64 GiB unified memory |
| Build setting | 25 December: first 403 files at `LEAN_NUM_THREADS=4`, then resumed with `LEAN_NUM_THREADS=2`. 26 December: `LEAN_NUM_THREADS=8` |
| Replay setting | 25 December, Statements only: `LEAN_NUM_THREADS=1`. 26 December, all modules: `LEAN_NUM_THREADS=6` |

## Evidence from these runs

| Operation | Result |
|---|---|
| Compare the Git tree of the 803 Lean files with the pinned upstream tree | Passed, identical tree IDs |
| Obtain the readable edition's Mathlib cache | Passed |
| Compile the readable edition from source using Lake | Passed, 9,852 jobs completed |
| Preliminary replay with `lake env leanchecker -v Statements` | Passed, reported `replaying Statements` and exited with status 0 |
| Inspect all five theorem axiom lists | Passed, all five match the expected set |
| Check the explicit targets in [Check.lean](Check.lean) | Passed, all five targets and wrapper axiom lists match |
| Replay all local modules with Lean's kernel | Passed on 26 December, 803 of 803 modules accepted |
| Comparator and external kernels | Not run |

The preliminary replay covers only the definitions in Statements. The full replay covers every local module, including Main. The axiom test requires exactly `propext`, `Classical.choice` and `Quot.sound` for each of the five results. A failure or missing result prevents the script from reporting success.

### Full kernel replay, 26 December

The second run started without compiled project modules. `scripts/check.py` compiled all 803 modules and passed both sets of five axiom checks in about 17 minutes, on the same source tree, Lean version and Mathlib revision. The replay then ran

```sh
lake env leanchecker -v Lib New Statements Main
```

It exited with status 0 after 864.39 seconds. The 803 module names it reported match the source inventory exactly. These are the four module roots that `scripts/verify.py` uses, with six worker threads instead of one. An earlier attempt that day was stopped while it was still locating files, before any module was replayed, and is not counted.

The replay asks Lean's own kernel to check each module's declarations again, taking the module's imports as given. It guards against declarations that entered a compiled file without passing the kernel. It does not replay Mathlib, use a second kernel or compare the statements with a separate challenge.

The separate community cache check validated 818 downloaded project artifacts and returned `All targets up-to-date (33637 jobs).` The original and compact editions were used for the figures only.

## Port to the latest stable releases, 26 December

The runs above use the versions the proof was written for. We also tested it on the latest stable releases on 26 December 2026: Lean 4.37.1, Mathlib v4.37.1 (`58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`), Elan 4.5.0 and Python 3.15.3. The unchanged upstream files do not compile there, so Qvanta Group ported them. **On the ported source every check we ran passed.**

| | Original edition | Ported edition |
|---|---|---|
| Lean | 4.35.0 | **4.37.1**, latest stable release |
| Mathlib | pinned commit `56a00585` | **v4.37.1**, latest stable release |
| Proof source | Unchanged upstream files | 456 of 803 files modified by Qvanta Group |
| Compile | Passed, 803 of 803 modules | Passed, 803 of 803 modules |
| Five statement and axiom checks | Passed | Passed |
| Full replay with Lean's kernel | Passed, 803 of 803 modules in 864 s | Passed, 803 of 803 modules in 636 s |
| Comparator and external kernels | Not run | Not run |
| Where | [main branch](../lean/src) | [mathlib-v4.37.1 branch](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/tree/mathlib-v4.37.1) |

The files that state the five theorems are unchanged. The port repairs proof steps, rewords some internal definitions and lemma statements for the new Mathlib, and weakens one helper lemma. It has no `sorry` and no added axiom. Its source tree is `5d005eeb56366be18df59f284f099a754fbaf5fd`.

The replay used the same `leanchecker` command with six worker threads, exited with status 0 and reported all 803 modules. It takes the imported Mathlib as given. The modules were compiled incrementally during the port, so we give no clean build time. [Full list of changes](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/blob/mathlib-v4.37.1/PORT.md) · [Machine-readable results](port-4.37.1.json)

## Recorded output

[Machine-readable results](results.json) include the pinned revisions, expected types and both axiom reports. Lake returned `Build completed successfully (9852 jobs).` The total includes dependencies and other Lake jobs. All 803 project modules have individual timing records. The logs contain warnings, including linter suggestions. The completed build returned success.

## Timing evidence

The figures in this section and the timing file describe the 25 December build.

The source build spanned about 6 hours 16 minutes, including the interruption and restart. The resumed portion took 11,661.83 seconds. The upstream axiom script took 60.37 seconds. The wrapper file took 56.89 seconds, overlapping the axiom script. System-wide swap usage peaked at 8,060.62 MiB in samples collected roughly every ten seconds. Memory pressure reached warning level. These are host observations, not per-proof memory allocations.


The [timing file](timings.json) maps each completed module to a pair of numbers, elapsed seconds as reported by Lake and the run number. The first run was interrupted after 403 modules. Lake reused compiled modules in the second run. The longest recorded module in this build was [SphericalChainLemma](../lean/src/Lib/LocalGL/SphericalChainLemma.lean), at 1,422 seconds. These measurements include scheduling delays and memory pressure. Summing concurrent jobs would overstate elapsed time.

## Dependency extraction

[![Declaration graph with Mathlib boundary](../figures/declarations-55408-rh.png)](../visualization/Proof.html)

Extraction from the compiled Main environment took 787.97 seconds. We counted 25,686 local declarations and 29,722 Mathlib boundary declarations, for 55,408 total. There are 2,866,354 distinct directed references after collapsing selected local compiler auxiliaries. These are distinct from the 1,733 local file imports in the [803-module timing view](../figures/ProofSurface.html). The [viewer guide](../visualization/README.md) gives the precise scope of the dependency graph. Reading declaration references is a visualization step and contributes no additional proof verification.

## How to audit the source

Run `python3 scripts/audit_results.py` to compare the source tree identifier, pinned versions, 803 timing keys and both sets of five axiom lists. This is a consistency check of the published evidence.

In this checkout run `git rev-parse HEAD:lean/src`. In a checkout of the authors' repository run `git rev-parse 72fead102f663d5c7a407964a13dc0cf9d977207:grh/src`. Compare both identifiers with the table above. Check for uncommitted changes using `git status --porcelain`. The [README](../README.md) gives the commands for repeating the checks. We publish selected results rather than raw terminal logs because logs can contain machine-specific paths.
