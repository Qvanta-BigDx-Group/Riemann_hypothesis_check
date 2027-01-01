"""Embed the published timing snapshot and readable Mathlib boundary."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
v=root/'visualization'
def enhance(graph):
    deps={}
    for p in (root/'lean/src').rglob('*.lean'):
        found=re.findall(r'^import (Mathlib[.\w]*)',p.read_text(),re.M)
        if found:
            deps['.'.join(p.relative_to(root/'lean/src').with_suffix('').parts)]=found
    if (v/'terms.json').exists():
        graph=graph.rstrip()[:-1]+','+(v/'terms.json').read_text()+']'
    extra=dict(times=json.loads((root/'verification/timings.json').read_text()),deps=deps)
    html=(v/'template.html').read_text().replace('/* BODY_CODE */',(v/'body.js').read_text())
    html=html.replace('EXTRA_DATA',json.dumps(extra)).replace('GRAPH_DATA',graph.replace('<',r'\u003c'))
    (v/'Proof.html').write_text(html)
if __name__=='__main__':
    enhance((v/'graph.json').read_text())
