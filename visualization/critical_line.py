import math,cmath
from pathlib import Path
Z=[14.13472514173469,21.02203963877155,25.01085758014569,30.42487612585951,32.93506158773919]
a=[(-1)**k*sum(math.comb(n,k)*2**(-n-1) for n in range(k,110)) for k in range(110)]
def mag(t):
 s=.5+1j*t
 return abs(sum(x*(k+1)**-s for k,x in enumerate(a))/(1-2**(1-s)))
print([mag(t) for t in Z])
assert max(map(mag,Z))<1e-11
o=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="645"><rect width="100%" height="100%" fill="#071a25"/><g font-family="Arial" fill="#e9f4fa">']
def text(x,y,t,size=17,c='#e9f4fa',anchor='middle'):
 o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{t}</text>')
def line(x,y,u,v,c='#29424e',w=1):
 o.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def Y(t):return 560-12.7*t
text(460,37,'The first five nontrivial zeros above the real axis',27)
text(238,77,'Complex plane    s = a + bi',20)
text(702,77,'Distance from zero    |ζ(½ + bi)|',20)
for i in range(0,36,5):
 line(76,Y(i),400,Y(i));line(531,Y(i),876,Y(i));text(58,Y(i)+5,i);text(511,Y(i)+5,i)
for i in [0,.5,1]:
 x=76+324*i;line(x,105,x,560,'#51e2ce' if i==.5 else '#7796a6',3 if i==.5 else 1);text(x,589,'½' if i==.5 else i,20)
for i in range(5):
 x=531+85*i;line(x,105,x,560,'#7796a6' if i==0 else '#29424e');text(x,589,i)
text(55,106,'b');text(510,106,'b')
text(238,623,'Real part  a');text(700,623,'Magnitude of ζ')
text(220,480,'a = ½',22,'#51e2ce','end')
points=sorted([i/40 for i in range(1431)]+Z)
o.append('<polyline fill="none" stroke="#67d0fc" stroke-width="2.8" points="'+' '.join(f'{531+85*mag(t):.3f},{Y(t):.3f}' for t in points)+'"/>')
for t in Z:
 for x in [238,531]:
  o.append(f'<circle cx="{x}" cy="{Y(t)}" r="6" fill="#ffca6e"/>')
 text(254,Y(t)+6,f'{t:.5f}',17,'#ffca6e','start')
o.append('</g></svg>');Path(__file__).resolve().parents[1].joinpath('figures/critical-line.svg').write_text(''.join(o))
