"""Package the extracted, reachable Lean terms for the organism viewer. Reads the extracted lines from standard input."""
import json
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
def pack(lines, sample=False):
    rows=sorted([json.loads(s) for s in lines],key=lambda a:(a[1],a[3],a[0]))
    names=[r[0] for r in rows]
    ix={n:i for i,n in enumerate(names)}
    assert len(ix)==len(names) and 'Main' not in names
    targets=json.loads((here/'../lean/comparator.json').read_text())['theorem_names']
    if sample: targets=['New.lambdaKResidueClass_nonneg']
    edges=[sorted(ix[x] for x in row[-1]) for row in rows]
    edges.append([ix[n] for n in targets])
    names.append('Main')
    origins=[r[1:5] for r in rows]+[['Main','entry point',1,22]]
    sizes=[max(0,b-a+1) if a else 0 for _,_,a,b in origins]
    counts=[0]*len(names)
    for a in edges[:-1]:
        for j in a: counts[j]+=1
    seen=set()
    front=[len(names)-1]
    while front:
        i=front.pop()
        if i in seen:continue
        seen.add(i)
        front.extend(edges[i])
    assert len(seen)==len(names)
    roots=[i for i,r in enumerate(origins) if r[0].startswith('Mathlib.')]
    assert roots and all(not edges[i] for i in roots)
    print('local',len(rows)-len(roots),'Mathlib',len(roots),'uses',sum(counts))
    print('most referenced',[(names[i],counts[i]) for i in sorted(range(len(names)),key=counts.__getitem__,reverse=True)[:8]])
    return ['declarations',names,edges,sizes,origins]
if __name__=='__main__':
    results=pack(sys.stdin.read().splitlines(),'--sample' in sys.argv)
    (here/'terms.json').write_text(json.dumps(results,separators=(',',':'),ensure_ascii=False))
