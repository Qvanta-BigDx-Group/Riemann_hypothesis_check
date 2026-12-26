"""Draw the readable edition's file-level dependencies from libraries to results."""
from pathlib import Path
from functools import cache
from html import escape
import re
from collections import defaultdict

root = Path(__file__).resolve().parents[1]
src = root / "lean/src"
files = {str(p.relative_to(src).with_suffix("")).replace("/", "."): p
         for p in sorted(src.rglob("*.lean"))}
imports = {}
for module, path in files.items():
    text = re.sub(r"/-.*?-/|--[^\n]*", "", path.read_text(), flags=re.S)
    imports[module] = list(dict.fromkeys(re.findall(
        r"^[ \t]*(?:public +)?(?:meta +)?import\s+([^\s;]+)", text, re.M)))
external = sorted({n for targets in imports.values() for n in targets if n not in files})
assert all(n == "Mathlib" or n.startswith("Mathlib.") for n in external)
@cache
def rank(n):
    return 0 if n in external else 1 + max(map(rank, imports[n]), default=0)

levels = defaultdict(list)
for n in [*external, *files]:
    levels[rank(n)].append(n)
assert rank("Main") == 54 and len(files) == 803
assert sum(map(len, imports.values())) == 1742 and len(external) == 7
pos = {}
for r, names in sorted(levels.items()):
    if r:
        names.sort(key=lambda n: sum(pos[j][0] for j in imports[n])/len(imports[n]))
    width = 1050 if not r else min(1060, 160 + 27*len(names))
    for i, n in enumerate(names):
        pos[n] = (round(620+width*(i/max(1,len(names)-1)-.5),1) if len(names)>1 else 620,
                  1180-17*r if r else 1250)
out = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 1440" width="1240" height="1440" role="img" aria-labelledby="heading">
<title id="heading">Readable GRH, from Mathlib to five theorem statements</title>
<rect width="1240" height="1440" fill="#081923"/>
<g font-family="Arial, sans-serif" fill="#e0f1f2" text-anchor="middle">
<text x="620" y="48" fill="#84decb" font-size="16" letter-spacing="3">QVANTA GROUP   /   READABLE GRH</text>
<text x="620" y="103" font-size="42">From Mathlib to five theorems</text>
<text x="620" y="140" font-size="19">803 local modules  ·  1,733 local imports  ·  9 direct Mathlib imports</text>''']
def line(a,b,color,alpha,width):
    x,y=a
    u,v=b
    out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-opacity="{alpha}" stroke-width="{width}"/>')
for n, targets in imports.items():
    for m in targets:
        lib = m in external
        line(pos[n],pos[m],"#c7a0fa" if lib else "#62d8ca",.65 if lib else .19,2 if lib else 1.1)
for n,(x,y) in pos.items():
    lib=n in external
    color="#d4afff" if lib else "#ffcb72" if n=="Main" else "#7fe6d2" if n.startswith("New.") else "#72b4ef"
    out.append(f'<circle cx="{x}" cy="{y}" r="{8 if lib or n=="Main" else 4}" fill="{color}"><title>{escape(n)}</title></circle>')
for i,n in enumerate(external):
    out.append(f'<text x="{pos[n][0]}" y="1286" fill="#d4afff" font-size="16">{n.split(".")[-1]}</text>')
for i,label in enumerate(["Riemann hypothesis","Zeta zeros","Half-plane","Strip zeros","Primitive case"]):
    x=180+i*220
    line((x,201),pos["Main"],"#ffcb72",.8,1.6)
    out.append(f'<text x="{x}" y="190" fill="#ffcb72" font-size="19">{label}</text>')
out.append('''<text x="690" y="269" fill="#ffcb72" font-size="18">Main.lean</text>
<text x="620" y="1340" font-size="24" fill="#d4afff">Mathlib imports · 7 distinct entry points</text>
<text x="620" y="1382" font-size="17">Read upward from dependencies to users. Each row adds one step on the longest prerequisite chain.</text>
<text x="620" y="1412" font-size="17">Blue = library and statements   ·   Mint = New modules   ·   Gold = results declared in Main</text>
</g></svg>''')
(root/"figures/foundations.svg").write_text("\n".join(out))

import json
names = list(files)
ids = {n:i for i,n in enumerate(names)}
timings = json.loads((root/'verification/timings.json').read_text())
assert set(timings) <= set(names)
payload = [names, [[ids[j] for j in imports[n] if j in ids] for n in names],
           [rank(n) for n in names], external,
           [[ids[n],external.index(j)] for n in names for j in imports[n] if j in external],
           [timings.get(n) for n in names]]
(root/'figures/ProofSurface.html').write_text(
    (root/'visualization/surface.html').read_text().replace("GRAPH_DATA",json.dumps(payload)))
