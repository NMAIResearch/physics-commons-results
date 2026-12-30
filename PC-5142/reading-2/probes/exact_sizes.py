from fractions import Fraction as F
import json,math,itertools
r=F(1,2**74); h=F(3,2**160); M=2**21; Y=2**30; n=10;m=9
print('Extra root checks K<=2^21, Y<=2^30, h=3/2^160, outer r=2^-74, inner r=2^-78')
print('Yg error',float(n*h*Y),'<2^-120',n*h*Y<F(1,2**120))
print('YJ error',float(n*h*Y*(2*m*M+1)),'<2^-90',n*h*Y*(2*m*M+1)<F(1,2**90))
v=M*r
print('Jacobian variation divided by K³ r at most',float(n*(1/(1-v)+(3+v)/(1-v)**2)),'<100')
print('max product test 400*normY*K³*r<1; residual test <2^-82 dev <1/16; nonunit discrepancy >2^-75')
print('40 bits coordinate cut. complex error <2^-39, squared norm error <2^-30',21*10*(F(2,2**39)+F(1,2**78))<F(1,2**30))
print('b8 budget difference',47160-47048-80)
print('nonempty example limits',5000,'step 7 actual Q=4PB=200','real-entry series target',200,'guard',6,'angle extra',10)
def mul(u,v):
 a,b,d=u;x,y,e=v
 p=a*x-b*y;q=a*y+b*x;r=d*e;t=math.gcd(p,q,r)
 return p//t,q//t,r//t
def inv(u):return u[0],-u[1],u[2]
def invs(name):
 j=json.load(open('checker/cases/'+name+'.json'));H=j['E'];S=set()
 for r,s in itertools.product(H,repeat=2):
  if j['kind']=='gaussian':
   a=[mul(x,inv(y)) for x,y in zip(r,s)]
   S.update(mul(x,inv(y)) for x in a for y in a)
  else:
   a=[x-y for x,y in zip(r,s)]
   S.update(F((x-y)%j['q'],j['q']) for x in a for y in a)
 print(name,'four-entry products count',len(S), 'rational denominators' if j['kind']=='gaussian' else 'phase denominators',sorted({x[2] if type(x)==tuple else x.denominator for x in S}))
 return frozenset(S)
sets=[invs(nm) for nm in ['g','g2','g3','g4','g5','g6','g7','g8','b3','b12','b8']]
print('distinct among successful Gaussian inputs',len(set(sets[:8])))
print('b3 vs b12 same invariant?',sets[8]==sets[9])
