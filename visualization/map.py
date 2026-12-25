from pathlib import Path
import re,json,collections,os
os.chdir(Path(__file__).parent)
data=[]
for folder in ['riemann-hypothesis-original','grh-lean/grh','riemann-hypothesis','grh-lean/grh-compact']:
 root=Path('sources')/folder/'src'
 paths=sorted(p for p in root.rglob('*.lean') if p.name!='Challenge.lean')
 names=[str(p.relative_to(root))[:-5].replace('/','.') for p in paths]
 ids={n:i for i,n in enumerate(names)}
 edges=[]; lines=[]
 for p in paths:
  s=p.read_text()
  lines.append(s.count('\n')+int(bool(s) and not s.endswith('\n')))
  s=re.sub(r'/-.*?-/|--[^\n]*','',s,flags=re.S)
  edges.append(list(dict.fromkeys(ids[n] for n in re.findall(r'^[ \t]*(?:public +)?(?:meta +)?import\s+([^\s;]+)',s,re.M) if n in ids)))
 q=collections.deque([ids['Main']]); depth={q[0]:0}
 while q:
  i=q.popleft()
  for j in edges[i]:
   if j not in depth: depth[j]=depth[i]+1;q.append(j)
 print(folder,len(names),sum(map(len,edges)),len(depth),max(depth.values()),sum(lines),flush=True)
 data.append([folder,names,edges,lines])
Path('graph.json').write_text(json.dumps(data,separators=(',',':')))
Path('Proof.html').write_text(Path('template.html').read_text().replace('BODY_CODE',Path('body.js').read_text()).replace('GRAPH_DATA',Path('graph.json').read_text()))
