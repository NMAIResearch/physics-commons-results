from small import *
from fractions import Fraction as F
js=dict(kind='butson',name='real',n=4,q=2,E=[[0,0,0,0],[0,1,1,1],[0,0,1,1],[0,1,0,1]])
probe(js)
case=C.Case(js);C.zinit(case)
print('real h',case.h,'p',case.p)
for K in itertools.combinations(range(4),2):
 for k,A,r in C.zw_part((2,K)):
  print('K A rank c',k,A,r,C.circuit_c(case,list(A),[i for i in range(4) if i not in k]))
print('A=2x-1 B=1+2z C=1+2w D=1, x=1+y+z+w; y=xA=zB=wC')
print('z+w=-1/2 -> x=1/2 rejected. z=w=t -> x=(1+t)(1+2t).')
def prod(a,b):
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return r
r=prod([1,1],[1,6,4]);r[1]-=1
print('low-degree first',r,prod([1,2],[1,4,2]))
assert r==prod([1,2],[1,4,2])
for s in (1,-1):
 t=-1+s*math.sqrt(.5)
 z=w=t;y=z*(1+2*z);x=1+y+z+w
 v=[x,y,z,w]
 Y=[sum(a*(-1)**e for a,e in zip(v,col)) for col in zip(*js['E'])]
 print('v',v,'forms',Y,'max residual',max(abs(1-a*sum((-1)**e/b for e,b in zip(row,Y))) for a,row in zip(v,js['E'])))
print('F4 v=(1,t,-1,t) gives y=(2t,2,-2t,2) for h=conj(F4), |t|=1')
for n in [2,3,4]:
 print('n',n,'ratios product 1, sums of shifts vanish')
