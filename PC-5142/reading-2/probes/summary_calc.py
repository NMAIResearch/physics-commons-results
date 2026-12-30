from pathlib import Path
import re,ast,math
text='| Input | Listed zeros | Listed unit rays | Upper bound on partners among listed rays | Checker |\n|---|---:|---:|---:|---|\n'
n=nr=nu=pairs=0
for f in ['additional','original4']:
 data=Path('tmp/'+f+'_out').read_text().splitlines()
 assert len(data)==(21 if f=='additional' else 12)
 for a,b,c in zip(data[::3],data[1::3],data[2::3]):
  name,_,N=a.split()[:3];N=int(N)
  deg=ast.literal_eval(b.split('Counter(')[1][:-1])
  U=sum(deg.values());r=max(deg)
  assert int(c.split()[3])==U and int(c.split()[5])==math.comb(U,2)
  s=Path('tmp/'+name+'.log').read_text()
  assert f'proved and distinct N {N} ' in s
  if 'REFUSED' in s:
   assert name=='b8'
   outcome='Inconclusive'
  else:
   assert 'VERDICT: excluded' in s and f'modulus one {U}' in s
   assert ast.literal_eval(re.search(r'\{\d+: [^}]+\}',s)[0])==deg
   outcome='Excluded'
   n+=1;nr+=N;nu+=U;pairs+=math.comb(U,2)
  text+=f'| {name} | {N:,} | {U:,} | {r} | {outcome} |\n'
print(text)
print('Successful cases',n,'zeros',nr,'unit rays',nu,'unordered within-case comparisons',pairs)
Path('tmp/table').write_text(text)
