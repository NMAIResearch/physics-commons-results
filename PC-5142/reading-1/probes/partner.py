from small import *
from pathlib import Path
C.init(C.Case(fourier(5)))
def chirp(a,b):
 w=complex(math.cos(math.tau/5),math.sin(math.tau/5))
 return [w**((a*(j*j-16)+b*(j-4))%5) for j in range(5)]
def record(v):
 return tuple(x for z in v[:-1] for x in (z.real,z.imag))
def vectors(v):
 x=[a.real for a in v];y=[a.imag for a in v]
 return x+y,[-b for b in y]+x
def gap(u,v):
 a,_=vectors(u);b,d=vectors(v)
 return abs(math.sumprod(a,b)**2+math.sumprod(a,d)**2-5)
def asvec(c):
 return [complex(x/C.ONE,y/C.ONE) for x,y in c]
L=[chirp(a,b) for a in range(1,5) for b in range(5)]
print('F5 distinct quadratic coefficients, true partners',sum(1 for i in range(20) for j in range(i) if i//5!=j//5))
for eps in [0,1e-8,1e-5]:
 R=[v[:] for v in L]
 for r in R:r[0]+=eps
 V=[vectors(v) for v in R]
 print('eps',eps,'max raw gap',max(gap(R[i],R[j]) for i in range(20) for j in range(i) if i//5!=j//5),'raw step7 counts',sorted(set(k for k,d in C.pairs((0,len(V),V,5)))))
 results=C.work([record(r) for r in R])
 if None not in results:
  A=[asvec(c) for c,r,u in results]
  print('certified unit',sum(u for c,r,u in results),'max refined gap',max(gap(A[i],A[j]) for i in range(20) for j in range(i) if i//5!=j//5),'refined step7 counts',sorted(set(k for k,d in C.pairs((0,len(V),[vectors(v) for v in A],5)))))
 else: print('not all approved')
raw=list(struct.iter_unpack('<8d',Path('roots/f5.bin').read_bytes()))
with open('tmp/f5shift.bin','wb') as out:
 for r in raw:
  out.write(struct.pack('<8d',r[0]+1e-8,*r[1:]))
