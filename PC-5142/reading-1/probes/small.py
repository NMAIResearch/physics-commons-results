import sys,json,math,struct,itertools
sys.path.insert(0,"checker")
import check_pair as C
def probe(js):
 c=C.Case(js)
 C.zinit(c)
 from multiprocessing.dummy import Pool
 with Pool(1) as p:
  print(js['name'],'had',c.hadamard(),'B',C.beta(c.n,[tuple(x) for x in zip(*c.h)],c.p),'edges',C.zero_edges(c,p))
def fourier(n): return dict(name='F'+str(n),kind='butson',n=n,q=n,E=[[(i*j)%n for j in range(n)] for i in range(n)])
def output(js,roots):
 f='tmp/'+js['name']
 json.dump(js,open(f+'.json','w'))
 with open(f+'.bin','wb') as fo:
  for r in roots:
   for z in r[:-1]: fo.write(struct.pack('<dd',z.real,z.imag))
if __name__=='__main__':
 for n in [2,3,4,5,6]:
  js=fourier(n)
  probe(js)
  if n==2: output(js,[(1j,1),(-1j,1)])
  if n==3:
   w=complex(-.5,math.sqrt(3)/2)
   output(js,[(w**a,w**b,1) for a,b in itertools.product(range(3),repeat=2) if (a+b)%3!=0])
 probe(dict(name='paley',kind='butson',q=4,n=6,E=[[0 if i==j else 1 if i*j==0 or (i-j)%5 in (1,4) else 3 for j in range(6)] for i in range(6)]))
 probe(dict(name='tao',kind='butson',q=3,n=6,E=[list(map(int,s)) for s in ['000000','001122','010221','012012','022101','021210']]))
