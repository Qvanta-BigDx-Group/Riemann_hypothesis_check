# Qvanta Group verification report

**Compilation checkpoint · 25 December 2026 · 733 of 803 modules (91.3%)**. Lake reported no errors through this snapshot. 70 modules remain. The full theorem and kernel checks are pending.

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
| Compile the readable edition from source using Lake | In progress |
| Preliminary replay with `lake env leanchecker -v Statements` | Passed, reported `replaying Statements` and exited with status 0 |
| Inspect all five theorem axiom lists | Pending |
| Check the explicit targets in [Check.lean](Check.lean) | Pending |
| Replay all local modules with Lean's kernel | Pending |
| Comparator and external kernels | Not run |

The preliminary replay covers the definitions in Statements. It does not check the proofs in Main. The full replay uses Lean's own kernel with the imported environment for each module. The axiom test requires exactly `propext`, `Classical.choice` and `Quot.sound` for each of the five results. A failure or missing result prevents the script from reporting success.

The separate community cache check validated 818 downloaded project artifacts and returned `All targets up-to-date (33637 jobs).` The original and compact editions were used for the figures only.

## Timing evidence

The [timing file](timings.json) maps each completed module to a pair of numbers, elapsed seconds as reported by Lake and the run number. The first run was interrupted after 403 modules. Lake reused compiled modules in the second run. The longest recorded module at this checkpoint was [SphericalChainLemma](../lean/src/Lib/LocalGL/SphericalChainLemma.lean), at 1,422 seconds. These measurements include scheduling delays and memory pressure. Summing concurrent jobs would overstate elapsed time.

## How to audit the source

In this checkout run `git rev-parse HEAD:lean/src`. In a checkout of the authors' repository run `git rev-parse 72fead102f663d5c7a407964a13dc0cf9d977207:grh/src`. Compare both identifiers with the table above. Check for uncommitted changes using `git status --porcelain`. The [README](../README.md) gives the commands for repeating the checks. We publish selected results rather than raw terminal logs because logs can contain machine-specific paths.
