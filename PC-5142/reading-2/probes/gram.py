from check_data import *
js=read(Path('tmp/Gaussian.json'))
c=C.Case(js)
H=[[complex(x,y) for x,y,d in row] for row in js['E']]
def gram(v):
 return [[int(sum((x.conjugate()*y).real for x,y in zip(u,w))) for w in v] for u in v]
print('denominator-cleared H',H,'column gram',gram(list(zip(*H))),'row gram',gram(H),'passed',c.hadamard())
print('new files excluding Gaussian',sorted(f.stem for f in Path('roots_new').glob('*.bin') if f.stem.startswith('b')))
print('new lists',len(list(Path('roots_new').glob('*.bin'))),'successful',sum('VERDICT: excluded' in Path('tmp/'+f.stem+'.log').read_text() for f in Path('roots_new').glob('*.bin')))
print('old roots number',len(list(Path('../roots').glob('*.bin'))))
print('matrix name field',read(Path('checker/cases/b3.json'))['name'])
print('10x10 complete bipartite pair count',10*10)
for n in ['g','g2','g3','g4']:
 print(n,[l.strip() for l in Path('outputs/mended_'+n+'.txt').read_text().splitlines() if l.startswith('seconds')])
print('pocket info',len(Path('tmp/manifest').read_text().splitlines()),'manifest records')
