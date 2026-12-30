from small import *
from multiprocessing.dummy import Pool
import random
random.seed(33)
with Pool(1) as p:
 for t in range(500):
  E=[[0]*4]+[[0]+random.choices(range(4),k=3) for i in range(3)]
  js=dict(name='toy',kind='butson',n=4,q=4,E=E)
  c=C.Case(js)
  if C.rref([row[:] for row in c.h],4,c.p)[0]!=4:continue
  C.zinit(c)
  t,M,o=C.zero_edges(c,p)
  if M and not o:
   print(E,t,M,C.beta(4,list(zip(*c.h)),c.p),c.hadamard(),c.p)
   if M==4: break
