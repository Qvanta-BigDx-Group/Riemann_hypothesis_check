# Qvanta Group verification report

**25 December 2026 · 803/803 modules compiled · 5/5 theorem targets passed.** All five upstream theorems and all five Qvanta wrappers used exactly `propext`, `Classical.choice` and `Quot.sound`. The full kernel replay of every module was not completed, and Comparator was not run.

This report covers a separate local run by Qvanta Group. A completed check is recorded only after the corresponding command returns successfully. Upstream results are not counted as ours.

## Inputs

| Item | Recorded value |
|---|---|
| Source | [lsernau/grh-lean, readable edition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh) |
| Source tree | `55fe9c6cb2e5be421c5871e772b6d736ecb5d164` |
| Lean | 4.35.0, arm64 macOS |
| Mathlib | `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Hardware class | Apple M2, 16 GiB unified memory |
| Build setting | First 403 files at `LEAN_NUM_THREADS=4`, then resumed with `LEAN_NUM_THREADS=2` |
| Replay setting | `LEAN_NUM_THREADS=1` |

## Evidence from this run

| Operation | Result |
|---|---|
| Compare the Git tree of the 803 Lean files with the pinned upstream tree | Passed, identical tree IDs |
| Obtain the readable edition's Mathlib cache | Passed |
| Compile the readable edition from source using Lake | Passed, 9,852 jobs completed |
| Preliminary replay with `lake env leanchecker -v Statements` | Passed, reported `replaying Statements` and exited with status 0 |
| Inspect all five theorem axiom lists | Passed, all five match the expected set |
| Check the explicit targets in [Check.lean](Check.lean) | Passed, all five targets and wrapper axiom lists match |
| Replay all local modules with Lean's kernel | Not completed: the run was stopped before it finished, and no result is recorded |
| Comparator and external kernels | Not run |

The preliminary replay covers the definitions in Statements. It does not check the proofs in Main. A full replay would use Lean's own kernel with the imported environment for each module; `scripts/verify.py` runs it as its last step. The axiom test requires exactly `propext`, `Classical.choice` and `Quot.sound` for each of the five results. A failure or missing result prevents the script from reporting success.

The separate community cache check validated 818 downloaded project artifacts and returned `All targets up-to-date (33637 jobs).` The original and compact editions were used for the figures only.

## Recorded output

[Machine-readable results](results.json) include the pinned revisions, expected types and both axiom reports. Lake returned `Build completed successfully (9852 jobs).` The total includes dependencies and other Lake jobs. All 803 project modules have individual timing records. The logs contain warnings, including linter suggestions. The completed build returned success.

## Timing evidence

The source build spanned about 6 hours 16 minutes, including the interruption and restart. The resumed portion took 11,661.83 seconds. The upstream axiom script took 60.37 seconds. The wrapper file took 56.89 seconds, overlapping the axiom script. System-wide swap usage peaked at 8,060.62 MiB in samples collected roughly every ten seconds. Memory pressure reached warning level. These are host observations, not per-proof memory allocations.


The [timing file](timings.json) maps each completed module to a pair of numbers, elapsed seconds as reported by Lake and the run number. The first run was interrupted after 403 modules. Lake reused compiled modules in the second run. The longest recorded module in this build was [SphericalChainLemma](../lean/src/Lib/LocalGL/SphericalChainLemma.lean), at 1,422 seconds. These measurements include scheduling delays and memory pressure. Summing concurrent jobs would overstate elapsed time.

## Dependency extraction

[![Declaration graph with Mathlib boundary](../figures/declarations-55408-rh.png)](../visualization/Proof.html)

Extraction from the compiled Main environment took 787.97 seconds. We counted 25,686 local declarations and 29,722 Mathlib boundary declarations, for 55,408 total. There are 2,866,354 distinct directed references after collapsing selected local compiler auxiliaries. These are distinct from the 1,733 local file imports in the [803-module timing view](../figures/ProofSurface.html). The [viewer guide](../visualization/README.md) gives the precise scope of the dependency graph. Reading declaration references is a visualization step and contributes no additional proof verification.

## How to audit the source

Run `python3 scripts/audit_results.py` to compare the source tree identifier, pinned versions, 803 timing keys and both sets of five axiom lists. This is a consistency check of the published evidence.

In this checkout run `git rev-parse HEAD:lean/src`. In a checkout of the authors' repository run `git rev-parse 72fead102f663d5c7a407964a13dc0cf9d977207:grh/src`. Compare both identifiers with the table above. Check for uncommitted changes using `git status --porcelain`. The [README](../README.md) gives the commands for repeating the checks. We publish selected results rather than raw terminal logs because logs can contain machine-specific paths.
