from check_data import *
from fractions import Fraction as F
import random,itertools,struct
def cert():
 total=weak=checked=valid=0
 for p in range(3,5000,2):
  m=((p-1)&(1-p)).bit_length()-1;k=(p-1)>>m
  if prime(p):continue
  total+=1
  if C.proth_ok(p,(k,m,p-1),2,0):raise Exception('accepted composite')
  if pow(p-1,(p-1)//2,p)==p-1:weak+=1
  if k<2**m:
   valid+=1
   for a in range(1,p):
    checked+=1
    assert not C.proth_ok(p,(k,m,a),2,0)
 print('odd composite count',total,'minus-one witness without size guard',weak,'Proth-shaped composites',valid,'witness trials',checked)
 print('15 witness',pow(14,7,15),'accepted?',C.proth_ok(15,(7,1,14),2,0))
 p,(k,m,a)=C.proth(1000,12)
 print('true, altered k/m/a, wrong divisor, too small',*[C.proth_ok(p,cer,q,b) for cer,q,b in [((k,m,a),12,1000),((k+2,m,a),12,1000),((k,m+1,a),12,1000),((k,m,1),12,1000),((k,m,a),p,1000),((k,m,a),12,p)]])
def four(n):return dict(family='fourier',kind='butson',n=n,q=n,E=[[(j*k)%n for j in range(n)]for k in range(n)])
def matrix():
 for nm in ['g','g2','g3','g4','g5','g6','g7','g8','b3','b8','b12']:
  js=read(Path('checker/cases/'+nm+'.json'))
  a=js['a']
  def rotate(row,i):return row[-i:]+row[:-i]
  if len(a)==2:
   j,m=a;q=js['q'];z=j*(q//m);i=q//4
   A=[0,z,2*z,i+3*z,-i+4*z];B=[0,i+z,-i+2*z,2*i+3*z,i+4*z]
   adj=lambda v,neg:[2*i*neg-v[-k] for k in range(5)]
   norm=lambda x:x%q
  else:
   x,y,d=a;z=F(x,d),F(y,d)
   mul=lambda v,w:(v[0]*w[0]-v[1]*w[1],v[1]*w[0]+v[0]*w[1])
   def power(k,s):
    v=((1,0),(0,1),(-1,0),(0,-1))[s]
    for _ in range(k):v=mul(v,z)
    return v
   A=[power(k,s) for k,s in enumerate([0,0,0,1,3])]
   B=[power(k,s) for k,s in enumerate([0,1,3,2,1])]
   adj=lambda v,neg:[((-1)**neg*v[-k][0],-(-1)**neg*v[-k][1]) for k in range(5)]
   norm=lambda t:[int(t[0]*t[0].denominator),int(t[1]*t[0].denominator),t[0].denominator]
  H=[[norm(x) for x in rotate(u,i)+rotate(v,i)] for u,v in [(A,B),(adj(B,0),adj(A,1))] for i in range(5)]
  assert H==js['E']
  print(nm,'matches independently generated blocks')
 for nm in ['g','b3']:
  js=read(Path('checker/cases/'+nm+'.json'))
  js['name']='F2'
  print('label rebuilt',C.Case(js).name)
  js['a']=[1,12] if nm=='b3' else [5,12,13]
  Path('tmp/mismatch_'+nm+'.json').write_text(json.dumps(js))
  try:C.Case(js);raise AssertionError
  except ValueError as e:print('mismatch',nm,e)
 js=read(Path('checker/cases/b3.json'))
 js['a']=[True,3]
 print('boolean accepted as integer',C.Case(js).name)
 js['a']=[1.0,3]
 raw=json.dumps(js).replace('1.0, 3]', '1.00000000000000001, 3]')
 Path('tmp/noninteger.json').write_text(raw)
 print('noninteger',raw[0:110],C.Case(json.loads(raw)).name)
 js=read(Path('checker/cases/g.json'))
 js['a']=[3,5,5];Path('tmp/off.json').write_text(json.dumps(js))
def rounding():
 T=C.ONE
 C.init(C.Case(four(2)))
 for x in (1,2,T-1,T+1,-T+1,2**800):
  c=[(x,0),(T,0)];L=C.local(c,True)
  if L is None:print('refused denominator');continue
  B,g,J,hb=L
  exact=[[F(x,x+r*T),F(r*T,x+r*T)] for r in [1,-1]]
  err=max(abs(F(X,T)-e)+abs(F(Y,T)) for row,R in zip(B,exact) for (X,Y),e in zip(row,R))
  print('F2 x bits',abs(x).bit_length(),'max l1 error',float(err),'bound',float(F(hb,C.QONE)))
  assert err<=F(hb,C.QONE)
 print('zero denominator refused',C.local([(T,0),(T,0)],True) is None)
 for nm in ('g','g8'):
  js=read(Path('checker/cases/'+nm+'.json')); C.init(C.Case(js))
  rnd=random.Random(9);mx=0
  for trial in range(30):
   c=[(rnd.randrange(-T,T),rnd.randrange(-T,T)) for k in range(9)]+[(T,0)]
   if trial%2:c[0]=(1,0)
   B,g,J,hb=C.local(c,True)
   for b,col in zip(B,zip(*js['E'])):
    v=[(F(x*r+y*s,d),F(x*s-y*r,d)) for (x,y,d),(r,s) in zip(col,c)]
    R=sum(z[0] for z in v);S=sum(z[1] for z in v);D=R*R+S*S
    for (x,y),(a,b0) in zip(v,b):
     err=abs((x*R+y*S)/D-F(a,T))+abs((y*R-x*S)/D-F(b0,T))
     assert err<=F(hb,C.QONE);mx=max(mx,err*T)
  print(nm,'exact rational comparisons',30*100,'max l1 scaled',float(mx),'cap',hb*T//C.QONE)
def unity():
 T=1<<260
 for q in [2,3,4,6,8,12,24]:
  c=C.Case(dict(name='sample',kind='butson',n=2,q=q,E=[[0,1],[1,0]]))
  c.E=[list(range(q))];fx,eps=c.fixed()
  # cos/sin of 15 degrees from radicals. |sqrt(k) - floor(T sqrt(k))/T| < 1/T.
  def sc(k):return F(math.isqrt(k*T*T),T)
  cs=(sc(6)+sc(2))/4;ss=(sc(6)-sc(2))/4
  X=F(1);Y=F(0);mx=0
  for j in range(24):
   if j%(24//q)==0:
    x,y=fx[0][j*q//24]
    mx=max(mx,abs(X-F(x,C.QONE))+abs(Y-F(y,C.QONE)))
   X,Y=X*cs+Y*ss,Y*cs-X*ss
  assert mx+F(100,T)<F(eps,C.QONE)
  print('q',q,'max l1 in last-place units',float(mx*C.QONE),'cap',eps)
def partners():
 n=5;C.init(C.Case(four(n)));T=C.ONE
 raw=Path('../roots/f5.bin').read_bytes()
 for eps in [0,1e-8,1e-5]:
  moved=[(v[0]+eps,)+v[1:] for v in struct.iter_unpack('<8d',raw)]
  res=C.work(moved)
  if None in res:print('failed refinement',eps);continue
  U=[(c,ri) for c,ri,u in res if u]
  V=[]
  for c,ri in U:
   X=[x>>(160-50) for x,y in c];Y=[y>>(160-50) for x,y in c]
   V.append((X+Y,[-y for y in Y]+X))
  # tighter independent bound than code for actual F5 centres, 1.5 ulp plus inward root error
  assert all(ri<=C.QONE>>79 and all(x*x+y*y<4*T*T for x,y in c) for c,ri in U)
  e=F(3,2**51)+F(1,2**78);A=n*e*(2+e);W=int((2*n+A)*A*(1<<200))
  degrees=C.pairs((0,len(U),V,n,W))
  print('F5 shifted',eps,'units',len(U),'degree set',sorted(set(t for t,_ in degrees)),'pairs',sum(t for t,_ in degrees)//2,'tighter window',W/2**200)
  assert all(t==15 for t,_ in degrees)
 print('inclusive boundary check',C.pairs((0,1,[([1,0],[0,1]),([1,0],[0,1])],2,(2<<200)-1)))
if __name__=='__main__': cert();matrix();rounding();unity();partners()
