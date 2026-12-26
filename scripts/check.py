"""Check this repository's own source tree and run the five reproduction tests.

Run from the repository root: python3 scripts/check.py. Lake runs in lean/."""
from pathlib import Path
import os
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
os.chdir(root)
sys.path.insert(0, str(root / "scripts"))
import verify

TREE = "55fe9c6cb2e5be421c5871e772b6d736ecb5d164"
expected = {"Reproduction." + n for n in ("rh", "zeta", "halfPlane", "strip", "primitive")}
verify.require(verify.output("git", "rev-parse", "HEAD:lean/src") == TREE, "Wrong source tree")
verify.require(not verify.output("git", "status", "--porcelain", "--", "lean",
                                "verification", "scripts"), "Edited source or check files")
os.chdir(root / "lean")
os.environ.setdefault("LEAN_NUM_THREADS", "4")
subprocess.run(["lake", "exe", "cache", "get"], check=True)
subprocess.run(["lake", "build"], check=True)
print(verify.check_axioms(verify.output("lake", "env", "lean", "scripts/PrintAxioms.lean")))
out = verify.output("lake", "env", "lean", "../verification/Check.lean")
matches = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", out)
verify.require(len(matches) == 5 and {n for n, _ in matches} == expected,
               "Incomplete wrapper axiom report")
for name, axioms in matches:
    verify.require(set(map(str.strip, axioms.split(","))) == verify.AXIOMS, name)
print(out)
