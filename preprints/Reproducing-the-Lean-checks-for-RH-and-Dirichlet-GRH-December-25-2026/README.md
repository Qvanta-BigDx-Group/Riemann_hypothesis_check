# Reproducing the Lean checks for RH and Dirichlet GRH

[Verification note](paper.pdf) · [TeX source](build/paper.tex) · [Current evidence](../../verification/REPORT.md) · [Lean proofs](../../lean/src/)

This is Qvanta Group's verification protocol. The underlying proof is credited in the [main README](../../README.md). Build the note with `pdflatex build/paper.tex` in this directory. Build the illustrated overview with `pdflatex overview.tex` at the repository root.

```bibtex
@techreport{qvanta2026grh,
  author = {{Qvanta Group}},
  title = {Reproducing the Lean checks for {RH} and Dirichlet {GRH}},
  institution = {Qvanta Group},
  year = {2026},
  url = {https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check}
}
```

## Supporting figures

[Proof anatomy](../../visualization/Proof.html) · [Timed surface](../../figures/ProofSurface.html) · [Bottom-up diagram](../../figures/foundations.svg) · [Figure methods](../../METHODS.md)

The organism opens with 25,686 local declarations and 29,722 Mathlib boundary declarations. The readable source build and all five statement checks passed; Lean's kernel accepted all 803 modules in a full replay on 26 December 2026. A version ported to Lean 4.37.1 and Mathlib v4.37.1, the latest stable releases on that date, passed the same checks. See the [recorded results](../../verification/results.json) and [critical-line figure](../../figures/critical-line.png). The irregular surface encodes local dependency density. The layered surface also uses build times. For the status of the checks, consult the [verification report](../../verification/REPORT.md).
