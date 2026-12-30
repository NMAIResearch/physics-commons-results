import sys,math,json,struct
sys.path.insert(0,'../checker')
import check_pair as C
from collections import Counter
from pathlib import Path
from multiprocessing import Pool
def init(js):
 global H,radical
 case=C.Case(js);C.init(case)
 radical=case.kind=='butson'
 if radical:
  # cos/sin at multiples of 30 or 45 degrees. Each part within 2^-320.
  T=1<<320
  h=T//2
  if case.q==12:
   r=math.isqrt(3*h*h)
   cos=[T,r,h,0,-h,-r,-T,-r,-h,0,h,r]
  else:
   assert case.q==8
   r=math.isqrt(2*h*h)
   cos=[T,r,0,-r,-T,-r,0,r]
  H=[[(cos[e],cos[(e+case.q//4)%case.q]) for e in row] for row in zip(*case.E)]
  return
 H=[[(x*(D//d),-y*(D//d)) for x,y,d in col] for col,D in zip(zip(*case.E),case.den)]
# Retain original trial Y and c only. Recompute g and J for exact H.
def check(root):
 old=C.inverse
 def capture(a):
  nonlocal Y
  res=old(a); Y=[[(int(math.ldexp(v.real,60)),int(math.ldexp(v.imag,60))) for v in r] for r in res]
  return res
 Y=None
 C.inverse=capture
 c,_,_=C.prove(root)
 C.inverse=old
 T=1<<160; D=1<<60
 B=[]
 for col in H:
  a=[(u*x-v*y,u*y+v*x) for (x,y),(u,v) in zip(c,col)]
  u=sum(x for x,y in a);v=sum(y for x,y in a)
  den=u*u+v*v
  assert den>0
  if radical:
   # numerator and denominator errors both <= S in the scaled units
   S=2*sum(abs(p)+abs(q) for p,q in c)
   low=math.isqrt(den)
   high=max(abs(p)+abs(q) for p,q in a)
   assert low>S and S*T*(low+high)<low*(low-S)
  B.append([((x*u+y*v)*T//den,(y*u-x*v)*T//den) for x,y in a[:-1]])
 M=max(sum(abs(x)+abs(y)+3 for x,y in r) for r in B)
 assert M<=T<<21
 norm=max(sum(abs(x)+abs(y) for x,y in r) for r in Y)
 assert norm<=D<<30
 assert 400*norm*max(M,T)**3 < (D*T**3)<<74,(M/T,norm/D)
 g=[(T-sum(x for x,y in col),-sum(y for x,y in col)) for col in zip(*B)]
 def dot(a,b):
  u=v=0
  for (x,y),(p,q) in zip(a,b):
   u+=x*p-y*q; v+=x*q+y*p
  return u,v
 G=max(sum(map(abs,dot(r,g))) for r in Y)
 assert G*2**82 < T*D
 J=[]
 for j,b in enumerate(zip(*B)):
  row=[]
  for k,d in enumerate(zip(*B)):
   x,y=dot(b,d)
   if k==j:x-=(T-g[k][0])*T; y+=g[k][1]*T
   row.append((x,y))
  J.append(row)
 dev=0
 for i,r in enumerate(Y):
  t=0
  for j,b in enumerate(J):
   x,y=dot(r,b)
   if i==j:x-=D*T*T
   t+=abs(x)+abs(y)
  dev=max(dev,t)
 assert dev*16<D*T*T
 assert all(x or y for x,y in c)
 delta=max(abs(x*x+y*y-T*T) for x,y in c)
 unit=delta*2**78<T*T
 assert unit or delta*2**75>T*T
 return c,unit,M.bit_length()-160,norm.bit_length()-60,G.bit_length()-220,dev.bit_length()-380
def run(nm):
 js=getjs=json.load(open('checker/cases/'+nm+'.json'))
 raw=Path('roots_new/'+nm+'.bin').read_bytes()
 with Pool(6,init,(js,)) as pool:
  allc=list(pool.imap(check,struct.iter_unpack('<18d',raw),chunksize=64))
 print(nm,'centres',len(allc),'strict upper powers M, normY, residual, dev',*[max(z) for z in list(zip(*allc))[2:]],flush=True)
 sep=[];v=[]
 for c,u,*_ in allc:
  s=e=0
  for k,(x,y) in enumerate(c):
   p,q=977*k*k+3*k+1,1409*k*k+7*k+5
   s+=p*x+q*y;e+=(p+q)*(abs(x)+abs(y))
  sep.append((s,e))
  if u:
   x,y=zip(*c)
   x=[a>>120 for a in x];y=[a>>120 for a in y]
   v.append((x+y,[-b for b in y]+x))
 sep.sort()
 assert all(((t-s)<<78)>e+f for (s,e),(t,f) in zip(sep,sep[1:]))
 best=1<<180; degree=[0]*len(v)
 for j,(a,_) in enumerate(v):
  for k,(b,d) in enumerate(v[:j]):
   X=math.sumprod(a,b);Y=math.sumprod(a,d)
   gap=abs(X*X+Y*Y-(10<<160))
   if gap<=1<<130:degree[j]+=1;degree[k]+=1
   else:best=min(best,gap)
 print(nm,"candidate degrees among listed unit rays",Counter(degree))
 print(nm,'distinct, unit',len(v),'pairs',math.comb(len(v),2),'min abs(dot²-10) at 40 bits',best,'/2^160',best/2**160,flush=True)
if __name__=='__main__':
 for nm in ['b3','b8','b12','g5','g6','g7','g8']:run(nm)
