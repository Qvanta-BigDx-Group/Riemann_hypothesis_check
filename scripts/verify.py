"""Reproduce the readable GRH build in a clean, disposable checkout.

Run python3 scripts/verify.py from an empty working directory; it clones the
pinned upstream revision into work/ and runs every check there."""
from pathlib import Path
import json
import os
import re
import subprocess
import time

REV = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
LEAN = "leanprover/lean4:v4.35.0"
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
TYPES = {
    "riemannHypothesis": "RiemannHypothesis",
    "riemannZeta_eq_zero_re": "RiemannZetaZerosOnLine",
    "LFunction_ne_zero_of_half_lt_re": "DirichletLNonvanishingRightOfHalf",
    "LFunction_eq_zero_re": "DirichletLZerosOnLine",
    "LFunction_eq_zero_re_of_isPrimitive": "PrimitiveDirichletLZerosOnLine",
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def output(*args):
    return subprocess.check_output(args, text=True).strip()


def inputs():
    require(output("git", "rev-parse", "HEAD") == REV, "Unexpected source revision")
    require(not output("git", "status", "--porcelain"), "Modified checkout")
    require(Path("lean-toolchain").read_text().strip() == LEAN, "Unexpected Lean")
    require(output("git", "-C", ".lake/packages/mathlib", "rev-parse", "HEAD")
            == MATHLIB, "Unexpected Mathlib")
    require(not output("git", "-C", ".lake/packages/mathlib", "status", "--porcelain"),
            "Modified Mathlib")
    modules = {str(p.relative_to("src").with_suffix("")).replace(os.sep, ".")
               for p in Path("src").rglob("*.lean")}
    require(len(modules) == 803, "Unexpected module count")
    return modules


def check_axioms(text):
    matches = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", text)
    require(len(matches) == len(TYPES) and {n for n, _ in matches} == set(TYPES),
            "Missing or unexpected theorem")
    for name, values in matches:
        require(set(map(str.strip, values.split(","))) == AXIOMS, "Unexpected axioms")
    return {name: sorted(AXIOMS) for name in TYPES}


def statements():
    # Ask Lean to type-check each existing theorem at the expected proposition.
    source = "import Main\n" + "".join(
        f"example : {prop} := {name}\n" for name, prop in TYPES.items())
    subprocess.run(["lake", "env", "lean", "--stdin"], input=source,
                   text=True, check=True)


def replay(modules):
    env = dict(os.environ, LEAN_NUM_THREADS="1")
    result = subprocess.run(["lake", "env", "leanchecker", "-v", "Lib", "New",
                             "Statements", "Main"], env=env, check=True,
                            text=True, stdout=subprocess.PIPE)
    seen = set(re.findall(r"^replaying (\S+)$", result.stdout, re.M))
    require(modules <= seen, "Incomplete module replay")
    return len(modules)


def main():
    work = Path("work")
    work.mkdir(exist_ok=False)
    subprocess.run(["git", "clone", "https://github.com/lsernau/grh-lean.git",
                    "work/grh-lean"], check=True)
    os.chdir("work/grh-lean/grh")
    subprocess.run(["git", "checkout", "--detach", REV], check=True)
    subprocess.run(["elan", "toolchain", "install", LEAN], check=True)
    os.environ["LEAN_NUM_THREADS"] = "4"
    subprocess.run(["lake", "exe", "cache", "get"], check=True)
    modules = inputs()
    require(not list(Path(".lake/build/lib/lean").rglob("*.olean")),
            "Project already has compiled modules")
    start = time.monotonic()
    subprocess.run(["lake", "build"], check=True)
    elapsed = round(time.monotonic() - start, 2)
    axioms = check_axioms(output("lake", "env", "lean", "scripts/PrintAxioms.lean"))
    statements()
    count = replay(modules)
    inputs()
    print(json.dumps(dict(revision=REV, mathlib=MATHLIB, lean=LEAN,
                          build_seconds=elapsed, axioms=axioms, types=TYPES,
                          modules_replayed=count), indent=2))


if __name__ == "__main__":
    main()
