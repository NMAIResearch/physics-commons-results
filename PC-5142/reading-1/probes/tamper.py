from small import *
from pathlib import Path
def get(c):return json.load(open('checker/cases/'+c+'.json'))
def put(name,obj):json.dump(obj,open('tmp/'+name+'.json','w'))
js=get('g')
js['E'][0][1]=[1,0,1]
put('one',js)
js=get('g')
# G family via circulant blocks
def mul(z,w):
 x,y,d=z
 a,b,e=w
 return [(x*a-y*b),(x*b+y*a),d*e]
def family(a):
 I=[0,1,1]
 m=[1,0,1]
 z=[m,a]
 for _ in range(3):z.append(mul(a,z[-1]))
 b=[m,mul(I,a),mul([0,-1,1],z[2]),mul(I,z[3]),[-z[4][0],-z[4][1],z[4][2]]]
 # sign of a^3? compare
 def adj(v,s):return [[s*x,-s*y,d] for x,y,d in (v[:1]+v[1:][::-1])]
 return [(z[-i:]+z[:-i])+(b[-i:]+b[:-i]) for i in range(5)]+[(adj(b,1)[-i:]+adj(b,1)[:-i])+(adj(z,-1)[-i:]+adj(z,-1)[:-i]) for i in range(5)]
for nm in ['g','g2','g3','g4']:
 js=get(nm); a=js['E'][0][1]
 print(nm,a,'family match',family(a)==js['E'],family(a)[0],js['E'][0])
js['E']=family([3,5,5])
put('off',js)
raw=Path('roots/g.bin').read_bytes()
x,=struct.unpack('<d',raw[:8])
near=struct.pack('<d',math.nextafter(x,math.inf))+raw[8:144]
Path('tmp/near.bin').write_bytes(raw[:144]+near+raw[288:])
print('near copy',x,math.nextafter(x,math.inf))
