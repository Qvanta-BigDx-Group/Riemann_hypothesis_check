"""Check report consistency without compiling Lean or claiming a new proof check."""
from pathlib import Path
import json
import subprocess

root = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((root/path).read_text())

results = read('verification/port-4.37.1.json')
targets = set(read('lean/comparator.json')['theorem_names'])
expected = {'propext','Classical.choice','Quot.sound'}
src = root/'lean/src'
names = {'.'.join(p.relative_to(src).with_suffix('').parts) for p in src.rglob('*.lean')}
tree = subprocess.check_output(['git','rev-parse','HEAD:lean/src'],cwd=root,text=True).strip()
assert tree == results['source_tree']
assert len(names) == results['modules_built'] == 803
assert results['replay']['status'] == 'passed' and results['replay']['modules_replayed'] == 803
assert set(results['types']) == set(results['axioms']) == targets
assert len(results['wrapper_axioms']) == len(targets) == 5
for key in ['axioms','wrapper_axioms']:
    assert all(set(a) == expected for a in results[key].values())
assert (root/'lean/lean-toolchain').read_text().strip() == results['lean']
assert any(x['name']=='mathlib' and x['rev']==results['mathlib']
           for x in read('lean/lake-manifest.json')['packages'])
print('Consistent source tree, toolchain, Mathlib, replay record and 10 axiom lists.')
