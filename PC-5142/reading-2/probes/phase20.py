from check_data import *
from fractions import Fraction as F
T=1<<260
r=math.isqrt(5*T*T)
c=F(math.isqrt(10*T*T+2*r*T),4*T)
s=F(r-T,4*T)
for q in [5,10,20]:
 z=C.Case(dict(name='phase',kind='butson',n=2,q=q,E=[[0,1],[1,0]]))
 z.E=[list(range(q))]
 fx,eps=z.fixed()
 x=F(1);y=F(0);mx=0
 for j in range(20):
  if j%(20//q)==0:
   a,b=fx[0][j*q//20]
   mx=max(mx,abs(x-F(a,C.QONE))+abs(y-F(b,C.QONE)))
  x,y=x*c+y*s,y*c-x*s
 assert mx+F(100,T)<F(eps,C.QONE)
 print('order',q,'maximum absolute component sum discrepancy scaled by 2^200',float(mx*C.QONE),'limit',eps)
