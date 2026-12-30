import json,math,itertools
from collections import Counter
def masks(n,s):
 return [sum(1<<i for i in a) for a in itertools.combinations(range(n),s)]
def members(t):
 while t:
  yield (t&-t).bit_length()-1
  t^=t&-t
def verify(nm):
 js=json.load(open('checker/cases/'+nm+'.json'))
 n=js['n']; F=(1<<n)-1; full=(1<<(2*n))-1
 cycl=js['kind']=='butson'
 if cycl:
  q=js['q']
  assert q in (8,12)
  h=[[(-x)%q for x in row] for row in js['E']]
  # use powers of Z modulo Z^4+1 or Z^4-Z^2+1
  def timesZ(x):
   a,b,c,d=x
   return -d,a,b+(d if q==12 else 0),c
  P=[(1,0,0,0)]
  for _ in range(q+3):P.append(timesZ(P[-1]))
  assert P[q]==P[0]
  for u in h:
   for v in h:
    assert [sum(r[i] for r in (P[(x-y)%q] for x,y in zip(u,v))) for i in range(4)]==[int(u is v)*n,0,0,0]
 else:
  d=math.lcm(*(d for row in js['E'] for x,y,d in row))
  h=[[(x*(d//e),-y*(d//e)) for x,y,e in row] for row in js['E']]
  for u in h:
   for v in h:
    assert sum(x*r+y*s for (x,y),(r,s) in zip(u,v))==int(u is v)*n*d*d
    assert sum(x*s-y*r for (x,y),(r,s) in zip(u,v))==0
 R=bytearray(full+1)
 prev={(0,0):P[0] if cycl else (1,0)}
 R[F]=n
 for k in range(1,n+1):
  mk=masks(n,k)
  nxt={}
  for rows in mk:
   j=(rows&-rows).bit_length()-1
   row=h[j]; rr=rows^(1<<j)
   for cols in mk:
    if cycl:
     acc=[0]*4;sign=1
     for l in members(cols):
      for e,t in enumerate(prev[rr,cols^(1<<l)]):
       if t:
        mon=P[row[l]+e]
        for u in range(4):acc[u]+=sign*t*mon[u]
      sign=-sign
     nxt[rows,cols]=tuple(acc)
     if any(acc):R[(F^rows)|(cols<<n)]=n
    else:
     a=b=0;s=1
     for l in members(cols):
      x,y=row[l];u,v=prev[rr,cols^(1<<l)]
      a+=s*(x*u-y*v);b+=s*(x*v+y*u)
      s=-s
     nxt[rows,cols]=(a,b)
     if a or b:R[(F^rows)|(cols<<n)]=n
  prev=nxt
 print(nm,'Gram exact. bases',sum(t==n for t in R))
 # independent iff contained in some full basis. Then rank by subsets.
 for s in range(n,0,-1):
  for t in masks(2*n,s):
   if R[t]==s:
    for j in members(t):R[t^(1<<j)]=s-1
 for t in range(1,full+1):
  if R[t]<t.bit_count():
   R[t]=max(R[t^(1<<i)] for i in members(t))
 def connected(t):
  q=t&(t-1); u=q
  while u:
   if R[u]+R[t^u]==R[t]:return False
   u=(u-1)&q
  return True
 chi=sum((1 if t.bit_count()%2==0 else -1)*(n-r) for t,r in enumerate(R))
 dense=[]
 for t,r in enumerate(R):
  if not t or r==n or (F&t).bit_count()!=(t>>n).bit_count() or r==t.bit_count():continue
  if any(R[t|1<<j]==r for j in members(full^t)):continue
  if connected(t):
   assert r==n-1 and t.bit_count()==n and all(R[t^(1<<i)]==r for i in members(t))
   dense.append(t)
 print(nm,'chi',chi,'dense balanced',len(dense),'all circuits')
 # Check c by modular reduction over a separately trial-divided prime.
 p=1000000009
 assert all(p%i for i in range(2,math.isqrt(p)+1))
 i=next(w for j in range(2,100) if (w:=pow(j,(p-1)//4,p))**2%p==p-1)
 if cycl:
  assert (p-1)%q==0
  w=next(v for k in range(2,p) if all(pow((v:=pow(k,(p-1)//q,p)),l,p)!=1 for l in range(1,q)))
  H=[[pow(w,z,p) for z in row] for row in h]
 else:H=[[(x+i*y)%p for x,y in row] for row in h]
 L=[[int(j==k) for k in range(n)] for j in range(n)]+list(map(list,zip(*H)))
 def elim(mat,rhs):
  rows=[list(row)+[a] for row,a in zip(mat,rhs)]
  for j in range(n-1):
   q=next(k for k in range(j,n) if rows[k][j]%p)
   rows[j],rows[q]=rows[q],rows[j]
   b=pow(rows[j][j],-1,p)
   rows[j]=[(v*b)%p for v in rows[j]]
   for k in range(n):
    if k!=j:rows[k]=[(x-rows[k][j]*y)%p for x,y in zip(rows[k],rows[j])]
  assert not any(rows[-1])
  return [v[-1] for v in rows[:-1]]+[0]
 def mul(v,z):return sum(a*b for a,b in zip(v,z))%p
 def null(mat):return elim(mat,[-v[-1] for v in mat])[:-1]+[1]
 cnt=0
 for t in dense:
  ids=list(members(t))
  # choose last variable in support of null vector
  last=next(members(F^(t&F)))
  order=[j for j in range(n) if j!=last]+[last]
  mat=[[L[j][k] for k in order] for j in ids]
  z=null(mat); rel=null(list(zip(*mat)))
  assert all(mul(v,z)==0 for v in mat) and all(mul(v,rel)==0 for v in zip(*mat))
  dr=elim(mat,[(1 if j<n else -1)*pow(a,-1,p) for j,a in zip(ids,rel)])
  val=0
  for j in members(full^t):
   v=[L[j][k] for k in order]
   val+=(1 if j<n else -1)*mul(v,dr)*pow(mul(v,z),-1,p)
  assert val%p
  cnt+=1
 print(nm,'independently nonzero c',cnt,'prime',p,'sqrt(-1)',i,flush=True)
for nm in ('b3','b8','b12','g5','g6','g7','g8'):verify(nm)
