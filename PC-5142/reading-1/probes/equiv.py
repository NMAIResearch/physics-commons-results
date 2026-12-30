import json,itertools,math
def conj(z):x,y,d=z;return x,-y,d
def mul(z,w):
 x,y,d=z;a,b,e=w
 X=x*a-y*b;Y=x*b+y*a;D=d*e
 g=math.gcd(X,Y,D)
 return X//g,Y//g,D//g
def invariant(nm):
 H=json.load(open('checker/cases/'+nm+'.json'))['E']
 S=set()
 for a,b in itertools.product(H,repeat=2):
  ratios=[mul(x,conj(y)) for x,y in zip(a,b)]
  S.update(mul(x,conj(y)) for x in ratios for y in ratios)
 print(nm,len(S),sorted({d for x,y,d in S}))
 return S
sets=[invariant(nm) for nm in ['g','g2','g3','g4']]
print('distinct cross-ratio sets',len(set(map(frozenset,sets))))
