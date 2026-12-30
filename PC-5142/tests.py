#!/usr/bin/env python3
"""tests.py ROOTS_DIR WORK_DIR : the counterexamples of the first reading (reading-1/FIRST_FINDINGS.md, REVIEW.md) as tests.
Each test says what the checker must do; the line ends in PASS or FAIL. Written 30 December 2026 by claude-kg3.
ROOTS_DIR holds g.bin, g2.bin, f5.bin (the frozen root lists); WORK_DIR receives the inputs made here.
Changed 30 December 2026, from 18:05Z, after the second reading (S4 of MENDS_READING_2.md): the program exits with 1 if
any test fails; test 3 no longer prints an error for a version that has no bound (that was a dummy, not a measurement);
tests 13 to 20 added (composite certificate, Euler mismatch, float and Boolean parameters, a float entry, an empty
list, the largest finite seed, --drop outside the list). 18:15Z: test 13 counts a version without proth_ok as failing
instead of stopping with a traceback."""
import sys,os,json,struct,math,subprocess,itertools
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); CASES=os.path.join(HERE,'cases')
CK=os.environ.get('CHECKER',os.path.join(HERE,'check_pair.py'))   # CHECKER=path runs the same tests on another version
R,Wd=sys.argv[1],sys.argv[2]; os.makedirs(Wd,exist_ok=True)
def run(case,roots,*extra,opt=False):
    cmd=[sys.executable]+(['-O'] if opt else [])+['-I',CK,case,roots,'--procs','4']+list(extra)
    p=subprocess.run(cmd,capture_output=True,text=True); return p.returncode,p.stdout+p.stderr
def wr(name,obj): f=os.path.join(Wd,name); json.dump(obj,open(f,'w')); return f
def wbin(name,roots):
    f=os.path.join(Wd,name)
    with open(f,'wb') as o:
        for r in roots: o.write(struct.pack('<%dd'%len(r),*r))
    return f
def rd(f):
    raw=open(f,'rb').read(); return [list(struct.unpack('<18d',raw[i:i+144])) for i in range(0,len(raw),144)]
res=[]
def test(name,want,code,out):
    last=[l for l in out.strip().splitlines() if l][-1] if out.strip() else ''
    key=[l for l in out.splitlines() if l.startswith(('REFUSED','VERDICT','Traceback'))]
    ok=want(code,out); res.append(ok); print(f'{"PASS" if ok else "FAIL"}  {name}: exit {code}; {key[0] if key else last}',flush=True)
four=lambda n:dict(name=f'F{n}',family='fourier',kind='butson',n=n,q=n,E=[[(i*j)%n for j in range(n)] for i in range(n)])
# 1, 2: F2 and F3 by hand (reader: F2 gives +-i; F3 six solutions; in dimension 3 four bases exist)
f2=wr('F2.json',four(2)); b2=wbin('F2.bin',[(0,1),(0,-1)])
c,o=run(f2,b2); test('F2, roots +-i: excluded (dimension 2 has at most 3 bases)',lambda c,o:c==0 and 'VERDICT: excluded' in o,c,o)
w=complex(-.5,math.sqrt(3)/2); r3=[]
for a,b in itertools.product(range(3),repeat=2):
    if (a+b)%3: x,y=w**a,w**b; r3.append((x.real,x.imag,y.real,y.imag))
f3=wr('F3.json',four(3)); b3=wbin('F3.bin',r3)
c,o=run(f3,b3); test('F3, six roots: NOT excluded (dimension 3 has four bases)',lambda c,o:c==3 and 'NOT excluded' in o,c,o)
# 3: the rounding counterexample: F2 at centre (2^-160, 1). The bound hb of local() must cover the true error.
sys.path.insert(0,os.path.dirname(os.path.abspath(CK))); import check_pair as C
true=F(1,2**160)/(F(1,2**160)+1)            # B[0][0] = c_0/(c_0 + c_1) for column 0 (both entries 1)
try:
    cs=C.Case(four(2)); C.init(cs); c0=[(1,0),(C.ONE,0)]
    B,g,J,hb=C.local(c0,err=True)
    errB=abs(F(B[0][0][0],C.ONE)-true)
    test('F2 at centre (2^-160,1): computed B[0][0] within the bound hb of the true value',lambda c,o:c,hb>0 and errB<=F(hb,C.QONE),
         f'computed {B[0][0][0]}/2^160, true 1/(2^160+1), error {float(errB):.2e}, bound {hb/C.QONE:.2e}')
except Exception as e:
    test('F2 at centre (2^-160,1): computed B[0][0] within the bound hb of the true value',lambda c,o:c,False,
         f'this version gives no bound ({type(e).__name__}); nothing was measured')
# 4: one entry of G10 changed (unit modulus kept): refused, with and without the family field
g=json.load(open(os.path.join(CASES,'g.json'))); gb=os.path.join(R,'g.bin')
g1=json.loads(json.dumps(g)); g1['E'][0][1]=[-g1['E'][0][1][0],-g1['E'][0][1][1],g1['E'][0][1][2]]
c,o=run(wr('one_family.json',g1),gb); test('one entry of G10 negated, family given: refused (entries disagree with family)',lambda c,o:c==1 and 'REFUSED' in o and 'family' in o,c,o)
g1n={k:v for k,v in g1.items() if k not in ('family','a')}
c,o=run(wr('one_label.json',g1n),gb); test('one entry of G10 negated, no family: refused (not Hadamard)',lambda c,o:c==1 and 'not a complex Hadamard' in o,c,o)
# 5: an entry not of modulus one, (3+5i)/5: refused by an explicit check, no traceback
g2n={k:v for k,v in g.items() if k not in ('family','a')}; g2n=json.loads(json.dumps(g2n)); g2n['E'][0][1]=[3,5,5]
c,o=run(wr('off.json',g2n),gb); test('entry (3+5i)/5: refused explicitly',lambda c,o:c==1 and 'not of modulus one' in o and 'Traceback' not in o,c,o)
# 6: the family parameter changed, entries kept: refused
g3=json.loads(json.dumps(g)); g3['a']=[5,12,13]
c,o=run(wr('label.json',g3),gb); test('parameter (5+12i)/13 with the entries of (3+4i)/5: refused',lambda c,o:c==1 and 'do not agree' in o,c,o)
# 7: a root replaced by a one-ulp neighbour of another: refused (not told apart)
rt=rd(gb); rt[5]=[math.nextafter(x,math.inf) for x in rt[4]]
c,o=run(os.path.join(CASES,'g.json'),wbin('near.bin',rt)); test('root 5 replaced by a neighbour of root 4: refused',lambda c,o:c==1 and 'not told apart' in o,c,o)
# 8: the roots of g given for g2: refused (not proved)
c,o=run(os.path.join(CASES,'g2.json'),gb); test('roots of g given for g2: refused',lambda c,o:c==1 and 'not proved' in o,c,o)
# 9: one root dropped: refused (below B)
c,o=run(os.path.join(CASES,'g.json'),gb,'--drop','1'); test('one root dropped: refused (N + M below B)',lambda c,o:c==1 and 'below B' in o,c,o)
# 10: assertions off: refused
c,o=run(os.path.join(CASES,'f5.json'),os.path.join(R,'f5.bin'),opt=True); test('python -O: refused',lambda c,o:c==1 and 'assertions' in o,c,o)
# 11: F5 with the first coordinate of every root moved by 1e-8: refinement restores the partners, NOT excluded
r5=[]; raw=open(os.path.join(R,'f5.bin'),'rb').read()
for i in range(0,len(raw),64):
    v=list(struct.unpack('<8d',raw[i:i+64])); v[0]+=1e-8; r5.append(v)
c,o=run(os.path.join(CASES,'f5.json'),wbin('f5_shift.bin',r5)); test('F5 roots moved by 1e-8: NOT excluded (15 partners kept)',lambda c,o:c==3 and '{15: 20}' in o,c,o)
# 12: the certified roots of unity agree with the floating ones, for q = 4, 5, 8, 10, 12, 20
worst=0
for q in (4,5,8,10,12,20):
    cq=C.Case(dict(name='t',kind='butson',n=2,q=q,E=[[0,1],[1,0]])); cq.E=[list(range(q))]; fx=cq.fixed()
    if not isinstance(fx,tuple): worst=1; print('  (this version has no certified roots of unity)'); break
    f,eps=fx
    for e in range(q):
        v=f[0][e]
        worst=max(worst,abs(complex(v[0],v[1])/2**200-complex(math.cos(2*math.pi*e/q),-math.sin(2*math.pi*e/q))))
test('certified exp(-2 pi i e/q) agree with math.cos/sin to 1e-15 for q in 4,5,8,10,12,20',lambda c,o:c,worst<1e-15,f'largest difference {worst:.1e}')
# 13: no composite of Proth shape below 5000 has a certificate that proth_ok accepts, for any witness; and a forged
#     composite candidate (the reader's 15 = 7 2^1 + 1 with witness 14) makes the program refuse
bad=0; tried=0
for m in range(1,13):
    for k in range(1,1<<m,2):
        N=k*(1<<m)+1
        if N>=5000: break
        if all(N%r for r in range(2,math.isqrt(N)+1)): continue
        for a in range(1,N):
            tried+=1
            try: bad+=C.proth_ok(N,(k,m,a),1,0)
            except AttributeError: bad+=1          # a version with no certificate check fails this test
WR=os.path.dirname(os.path.abspath(CK))
def patched(patch,case,roots):
    code=f"import sys; sys.path.insert(0,{WR!r}); import check_pair as C; {patch}; sys.argv=['check_pair.py',{case!r},{roots!r},'--procs','1']; sys.exit(C.main())"
    p=subprocess.run([sys.executable,'-I','-c',code],capture_output=True,text=True); return p.returncode,p.stdout+p.stderr
c,o=patched("C.proth=lambda b,q:(15,(7,1,14))",f2,b2)
test(f'composite certificates: none of {tried} accepted below 5000; forged 15 = 7 2^1 + 1 refused',lambda c,o:c==1 and 'no proof that the modulus is prime' in o and bad==0,c,o+f' (accepted {bad})')
# 14: the inclusion-exclusion count off by one: refused
c,o=patched("o=C.euler; C.euler=lambda n,X,p:o(n,X,p)+1",f2,b2)
test('Euler count changed by one: refused (the two counts disagree)',lambda c,o:c==1 and 'counts disagree' in o,c,o)
# 15, 16: the b3 parameter as a float that rounds to 1, and as a Boolean: refused
b3=json.load(open(os.path.join(CASES,'b3.json'))); t=json.dumps(b3); assert '"a": [1, 3]' in t
fb=os.path.join(R,'b3.bin') if os.path.exists(os.path.join(R,'b3.bin')) else b2
for lab,rep in (('float numerator 1.00000000000000001','[1.00000000000000001, 3]'),('Boolean numerator true','[true, 3]')):
    f=os.path.join(Wd,'b3_'+lab.split()[0]+'.json'); open(f,'w').write(t.replace('[1, 3]',rep))
    c,o=run(f,fb); test(f'b3 with the {lab}: refused',lambda c,o:c==1 and 'whole numbers' in o and 'Traceback' not in o,c,o)
# 17: a float entry in a Butson matrix: refused
x=four(2); x['E']=[[0.0,0],[0,1]]
c,o=run(wr('float_entry.json',x),b2); test('a float entry 0.0 in F2: refused',lambda c,o:c==1 and 'whole numbers' in o,c,o)
# 18: an empty list for F2 (B = 2): checked, refused as incomplete, no traceback
c,o=run(f2,wbin('empty.bin',[])); test('empty list for F2: refused (N + M below B), no traceback',lambda c,o:c==1 and 'below B' in o and 'Traceback' not in o,c,o)
# 19: the largest finite seed: not proved, no traceback
c,o=run(f2,wbin('huge.bin',[(sys.float_info.max,1.0),(0,-1)])); test('largest finite seed for F2: refused (not proved), no traceback',lambda c,o:c==1 and 'not proved' in o and 'Traceback' not in o,c,o)
# 20: --drop outside the list: refused
c,o=run(f2,b2,'--drop','7'); test('--drop 7 for a list of 2: refused, no traceback',lambda c,o:c==1 and 'outside the list' in o and 'Traceback' not in o,c,o)
print(f'{sum(res)} of {len(res)} tests pass')
sys.exit(0 if all(res) else 1)
