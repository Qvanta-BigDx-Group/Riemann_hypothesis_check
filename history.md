# Release history

## 2026-12-26 · Port to Lean 4.37.1 and Mathlib v4.37.1

- Ported the proof to the latest stable releases on this date. This changed 456 of the 803 Lean files and left the files that state the five theorems unchanged.
- All 803 modules compiled, the five statement and axiom checks passed, and Lean's kernel accepted all 803 modules in a full replay. Comparator and external kernels were not run.
- Published the port on the [mathlib-v4.37.1 branch](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/tree/mathlib-v4.37.1). The main branch keeps the authors' source unchanged.
- Updated the documents and rebuilt both PDFs.

## 2026-12-26 · Kernel replay completed

- Repeated the 803-module build and the five statement and axiom checks on a second machine, an Apple M5 Max.
- Completed the full replay with `leanchecker`: Lean's kernel accepted all 803 modules. Comparator and external kernels were still not run.
- Updated the report, recorded results and TeX sources, and rebuilt `overview.pdf` and the preprint's `paper.pdf` from them.

## 2026-12-26 · Layout and status

- Followed the openai/math layout: the Lean project lives only in `lean/`, the verification note in `preprints/Reproducing-the-Lean-checks-for-RH-and-Dirichlet-GRH-December-25-2026/` with its TeX source under `build/`, and both check scripts in `scripts/`.
- Recorded that the full kernel replay was stopped before it finished and that Comparator was not run.
- Added secret and code scans and Dependabot, with every GitHub Action pinned to an exact commit.

## 2026-12-25 · Initial verification work

- Created the reproduction workflow and four import graph figures.
- Included the pinned readable edition, upstream attribution and separate Lean target checks.
- Published the Qvanta Group run report with check status by stage.
- Organized the single report family, Lean library and catalogue following the layout of [openai/math](https://github.com/openai/math). This is an independent Qvanta Group project.

See the [run report](verification/REPORT.md) for the current evidence.

- Completed the 803-module source build, five statement checks and both sets of five axiom checks.
