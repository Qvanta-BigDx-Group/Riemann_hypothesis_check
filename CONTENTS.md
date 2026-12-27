# Manuscript map

## 001 · Analytic number theory

**Reproducing the Lean checks for RH and Dirichlet GRH** · Qvanta Group

[Overview](overview.pdf) · [Verification note](preprints/Reproducing-the-Lean-checks-for-RH-and-Dirichlet-GRH-December-25-2026/paper.pdf) · [Source and citation](preprints/Reproducing-the-Lean-checks-for-RH-and-Dirichlet-GRH-December-25-2026/) · [Current run report](verification/REPORT.md) · [Port to Lean 4.37.1](https://github.com/Qvanta-BigDx-Group/Riemann_hypothesis_check/blob/mathlib-v4.37.1/PORT.md)

| Mathematical statement | Lean declaration in [Main](lean/src/Main.lean) | Local check in [Check.lean](verification/Check.lean) |
|---|---|---|
| Mathlib's Riemann hypothesis | `riemannHypothesis` | `Reproduction.rh` |
| Zeta zeros on the critical line | `riemannZeta_eq_zero_re` | `Reproduction.zeta` |
| Nonvanishing in the right half-plane | `LFunction_ne_zero_of_half_lt_re` | `Reproduction.halfPlane` |
| Dirichlet zeros in the critical strip | `LFunction_eq_zero_re` | `Reproduction.strip` |
| Primitive character case | `LFunction_eq_zero_re_of_isPrimitive` | `Reproduction.primitive` |

[Proof library](lean/src/) · [Upstream module guide](lean/CONTENTS.md) · [Formalization catalogue](lean/formalization.yaml) · [Comparator](lean/ComparatorChallenges/) · [Figure methods](METHODS.md)
