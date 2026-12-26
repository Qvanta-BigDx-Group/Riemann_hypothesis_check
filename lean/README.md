# Lean library

The [803 files](src) are the unchanged readable edition from [lsernau/grh-lean](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh). Start with [Main](src/Main.lean), [Statements](src/Statements.lean) and the [reading guide](GUIDE.md). The [catalogue](formalization.yaml) maps all five results to the [Comparator challenge](ComparatorChallenges/README.md).

From this directory, with Elan installed, run

```sh
export LEAN_NUM_THREADS=4
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
lake env lean ../verification/Check.lean
```

The first three commands after setting the thread count reproduce the upstream workflow. The last runs Qvanta Group's separate checks. For automated axiom comparison run `python3 scripts/check.py` from the repository root. Use one working directory for builds to avoid duplicating caches. See [results](../verification/REPORT.md) for the current status.
