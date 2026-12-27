"""Check report consistency without compiling Lean or claiming a new proof check."""
from pathlib import Path
import json
import subprocess

root = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((root/path).read_text())

results = read('verification/results.json')
times = read('verification/timings.json')
targets = set(read('lean/comparator.json')['theorem_names'])
expected = {'propext','Classical.choice','Quot.sound'}
src = root/'lean/src'
names = {'.'.join(p.relative_to(src).with_suffix('').parts) for p in src.rglob('*.lean')}
tree = subprocess.check_output(['git','rev-parse','HEAD:lean/src'],cwd=root,text=True).strip()
assert tree == results['source_tree']
assert set(times) == names and len(names) == results['modules_built'] == 803
assert all(t > 0 and segment in (1,2) for t,segment in times.values())
assert set(results['types']) == set(results['axioms']) == targets
assert len(results['wrapper_axioms']) == len(targets) == 5
for key in ['axioms','wrapper_axioms']:
    assert all(set(a) == expected for a in results[key].values())
assert (root/'lean/lean-toolchain').read_text().strip() == results['lean']
assert any(x['name']=='mathlib' and x['rev']==results['mathlib']
           for x in read('lean/lake-manifest.json')['packages'])
port = read('verification/port-4.37.1.json')
assert port['ported_from_source_tree'] == tree
assert port['modules_built'] == port['replay']['modules_replayed'] == 803
assert port['types'] == results['types']
for key in ['axioms','wrapper_axioms']:
    assert port[key].keys() == results[key].keys()
    assert all(set(a) == expected for a in port[key].values())
print('Consistent source tree, toolchain, Mathlib, 803 timings, 10 axiom lists and port record.')
