# Comparator challenge

[GRH.json](GRH.json) duplicates the upstream [configuration](../comparator.json) for the five theorems in [Main](../src/Main.lean). The separate [challenge](../Challenge.lean) contains intentional placeholders. These are expected statements, never imported by the proof.

For a separate external check, use a compatible Linux environment with [Comparator](https://github.com/leanprover/comparator), its sandbox and export tools installed. From the lean directory, after the source build, run

```sh
lake env comparator ComparatorChallenges/GRH.json
```

The upstream readable edition recommends allowing 64 GB of RAM for Comparator. Qvanta Group has not run this step. A successful local Lean build alone does not imply a successful Comparator run.
