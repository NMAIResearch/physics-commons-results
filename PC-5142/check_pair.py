#!/usr/bin/env python3
"""check_pair.py CASE.json ROOTS.bin [--procs N] [--drop K]

Checks that no set of four mutually unbiased bases of C^n contains the standard basis and the columns of H/sqrt(n).
Python standard library only. The steps, and the facts used, are explained in PROOF.md beside this file.

 1 H is a complex Hadamard matrix                                  (whole numbers modulo one large prime, exact by a norm bound;
                                                                     the prime is proved prime here by Proth's theorem)
 2 B = |Euler characteristic| of the complement of the 2n hyperplanes  (same prime, exact: inclusion-exclusion over all
                                                                     intersections, checked against deletion-contraction)
 3 M = number of places where exactly one solution branch must leave   (same prime, exact)
 4 N = number of listed solutions, each proved to exist, all distinct  (integer arithmetic; every error bound computed
                                                                     for each solution, rounded upward)
 5 N + M = B: the list is complete
 6 which solutions have all entries of modulus one                 (decided by the involution z -> 1/conj z)
 7 for each of those, how many others can be unbiased to it: fewer than n means that no fourth basis exists
   (integer inner products with an explicit error bound)
Changed 30 December 2026 after the first reading (findings R1 to R4 and R6 of MENDS_READING_1.md); the first state is
in the frozen copy, SHA-256 2cb3bb24b7c092fd76a863acbe07755488482aa13943eb7f8bc726ac87e4b88c.
Changed again 30 December 2026, from 18:05Z, after the second reading (S4 of MENDS_READING_2.md): whole-number tokens
required for n, q, the entries and the family parameter (a float or a Boolean is refused); a seed that cannot be
proved for any arithmetic reason (an overflow) counts as not proved; an empty list is checked like any other (N = 0)
and a --drop out of range is refused, instead of raising. The state after the first reading has SHA-256 bc16a22b779026dfafc1be8236f0b95fd7d7cf186a260d4a67b6d1c615d3fb00.
"""
import sys,json,struct,time,math
from itertools import combinations
from multiprocessing import Pool
P=160; ONE=1<<P; YB=60
# bounds are nonnegative integers at scale 2^Q; "up" rounds toward larger values, "lo" toward smaller ones
Q=200; QONE=1<<Q
def up(a,b): return -((-a<<Q)//b)                 # >= a/b (a >= 0, b > 0), at scale 2^Q
def lo(a,b): return (a<<Q)//b                      # <= a/b
def mulu(a,b): return -((-a*b)>>Q)                 # >= product of two scaled numbers
def mull(a,b): return (a*b)>>Q                     # <= product
def divu(a,b): return -((-a<<Q)//b)                # >= a/b for scaled a >= 0, b > 0
def absu(x,y,s): return up(math.isqrt(x*x+y*y)+1,1<<s)  # >= |x+iy| 2^-s
def absl(x,y,s): return lo(math.isqrt(x*x+y*y),1<<s)    # <= |x+iy| 2^-s
def isprime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if n%p==0: return n==p
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def jacobi(a,n):
    a%=n; t=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): t=-t
        a,n=n,a
        if a%4==3 and n%4==3: t=-t
        a%=n
    return t if n==1 else 0
def proth(bound,q):
    """p = k 2^m + 1 > bound with k odd, k < 2^m, q | p - 1, and a witness a with a^((p-1)/2) = -1 mod p"""
    e=(q&-q).bit_length()-1; qo=q>>e; m=max(e,(bound.bit_length()+3)//2)
    k=-(-bound//(1<<m)); k+=(-k)%qo
    if k%2==0: k+=qo
    while k<(1<<m):
        p=k*(1<<m)+1
        if p>bound and all(p%r or p==r for r in (3,5,7,11,13,17,19,23,29,31,37,41,43,47)):
            for a in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73):
                if jacobi(a,p)==-1:
                    if pow(a,(p-1)//2,p)==p-1: return p,(k,m,a)
                    break                          # Euler's criterion fails: p is composite
        k+=2*qo
    raise ValueError('no Proth prime found')
def proth_ok(p,cert,q,bound):
    """Proth's theorem: p = k 2^m + 1, k odd, 0 < k < 2^m, a^((p-1)/2) = -1 mod p  =>  p is prime (PROOF.md, section 5)"""
    k,m,a=cert
    return p==k*(1<<m)+1 and k%2==1 and 0<k<(1<<m) and pow(a,(p-1)//2,p)==p-1 and (p-1)%q==0 and p>bound
# ---------------------------------------------------------------- the family templates (the label is rebuilt, not trusted)
def g10_exponents():
    """G10(a) of Lampio, Szoelloesi and Oestergaard (arXiv:1204.5164, page 9): entry i^e a^x, as (e, x)"""
    r1=[(0,0),(0,1),(0,2),(1,3),(3,4)]; r2=[(0,0),(1,1),(3,2),(2,3),(1,4)]
    r3=[(0,0),(3,-4),(2,-3),(1,-2),(3,-1)]; r4=[(2,0),(3,-4),(1,-3),(2,-2),(2,-1)]
    ci=lambda r:[[r[(k-s)%5] for k in range(5)] for s in range(5)]
    X,Y,Z,W=ci(r1),ci(r2),ci(r3),ci(r4)
    return [X[s]+Y[s] for s in range(5)]+[Z[s]+W[s] for s in range(5)]
def rebuild(js):
    """the entries and the name of a family case, from its parameter alone"""
    from fractions import Fraction as Fr
    fam=js['family']; n=js['n']
    if fam=='fourier': return 'butson',n,[[j*k%n for k in range(n)] for j in range(n)],f'F{n} (Fourier)'
    if fam!='G10' or n!=10: raise ValueError('unknown family')
    T=g10_exponents()
    if js['kind']=='butson':                       # a = exp(2 pi i j/m)
        j,m=js['a']; q=math.lcm(4,m)
        return 'butson',q,[[(e*(q//4)+x*j*(q//m))%q for e,x in r] for r in T],f'G10(a = exp(2 pi i {j}/{m}))'
    x,y,d=js['a']
    if not(d>0 and x*x+y*y==d*d): raise ValueError('parameter not of modulus one')
    a=(Fr(x,d),Fr(y,d)); I=[(Fr(1),Fr(0)),(Fr(0),Fr(1)),(Fr(-1),Fr(0)),(Fr(0),Fr(-1))]
    mul=lambda u,v:(u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0])
    def pw(u,k):
        if k<0: u=(u[0],-u[1]); k=-k
        r=(Fr(1),Fr(0))
        for _ in range(k): r=mul(r,u)
        return r
    E=[]
    for r in T:
        row=[]
        for e,k in r:
            v=mul(I[e%4],pw(a,k)); dd=math.lcm(v[0].denominator,v[1].denominator); row.append((int(v[0]*dd),int(v[1]*dd),dd))
        E.append(row)
    return 'gaussian',4,E,f'G10(a = ({x}{y:+d}i)/{d})'
# ---------------------------------------------------------------- the matrix
class Case:
    """butson: entry = exp(2 pi i e/q).  gaussian: entry = (x + i y)/d with x^2+y^2=d^2."""
    def __init__(s,js):
        I=lambda x:type(x) is int                  # a whole number token: not a float, not a Boolean
        s.kind=js['kind']; n=s.n=js['n']
        if s.kind not in ('butson','gaussian'): raise ValueError('unknown kind')
        E0=js['E']
        if not(I(n) and n>=2 and type(E0) is list and len(E0)==n and all(type(r) is list and len(r)==n for r in E0)): raise ValueError('the matrix is not n by n')
        if s.kind=='butson' and not(I(js['q']) and js['q']>=1 and all(I(e) for r in E0 for e in r)): raise ValueError('q and the entries must be whole numbers')
        if s.kind=='gaussian' and not all(type(e) is list and len(e)==3 and all(I(x) for x in e) for r in E0 for e in r): raise ValueError('each entry must be three whole numbers')
        if 'family' in js:
            fa=js['family']; pa=js.get('a')
            if not(type(fa) is str and (fa=='fourier' or (type(pa) is list and len(pa)==(2 if s.kind=='butson' else 3) and all(I(x) for x in pa)))):
                raise ValueError('the family parameter must be whole numbers')
            if fa!='fourier' and s.kind=='butson' and pa[1]<1: raise ValueError('the family parameter must have m >= 1')
        if 'family' in js:                         # the label is rebuilt from the parameter; the entries must agree with it
            kind,q,E,s.name=rebuild(js)
            if kind!=s.kind or (kind=='butson' and q!=js['q']) or [[e%q for e in r] if kind=='butson' else [tuple(e) for e in r] for r in js['E']]!=E:
                raise ValueError('the entries do not agree with the family and parameter given')
        else: s.name=js['name']+' (label only: entries as given)'
        if s.kind=='butson':
            q=s.q=js['q']; s.E=[[e%q for e in r] for r in js['E']]
            phi=sum(math.gcd(j,q)==1 for j in range(1,q+1))
            bound=(n**n)**phi                      # every minor and every row sum has absolute norm below this
        elif s.kind=='gaussian':
            q=s.q=4; s.E=[[tuple(e) for e in r] for r in js['E']]
            if not all(len(e)==3 and e[2]>0 and e[0]*e[0]+e[1]*e[1]==e[2]*e[2] for r in s.E for e in r): raise ValueError('an entry is not of modulus one')
            s.den=[math.lcm(*(s.E[k][a][2] for k in range(n))) for a in range(n)]
            bound=n**n
            for d in s.den: bound*=d*d             # columns cleared of denominators; |minor|^2 <= product of column norms^2
        else: raise ValueError('unknown kind')
        p,s.cert=proth(bound,q)
        if not proth_ok(p,s.cert,q,bound): raise ValueError('no proof that the modulus is prime')
        s.bound=bound
        f=[r for r in range(2,q+1) if q%r==0 and isprime(r)]; g=2
        while True:
            w=pow(g,(p-1)//q,p)
            if all(pow(w,q//r,p)!=1 for r in f): break
            g+=1
        s.p=p; s.w=w
        if s.kind=='butson': s.h=[[pow(w,(-e)%q,p) for e in r] for r in s.E]; s.H=[[pow(w,e,p) for e in r] for r in s.E]
        else:                                      # column a multiplied by den[a]: the hyperplanes do not change
            s.h=[[(s.E[k][a][0]-s.E[k][a][1]*w)*(s.den[a]//s.E[k][a][2])%p for a in range(n)] for k in range(n)]
            s.H=[[(s.E[k][a][0]+s.E[k][a][1]*w)*(s.den[a]//s.E[k][a][2])%p for a in range(n)] for k in range(n)]
    def hadamard(s):
        n=s.n; p=s.p; d2=[1]*n if s.kind=='butson' else [d*d for d in s.den]
        return all((sum(s.H[k][a]*s.h[k][b] for k in range(n))-(n*d2[a] if a==b else 0))%p==0 for a in range(n) for b in range(n))
    def fixed(s):
        """conj(H), column a multiplied by a positive number, as Gaussian integers; and EPS (scale 2^Q) bounding the error
        of each entry divided by that number.  gaussian: exact (columns cleared of denominators), EPS = 0.
        butson: exp(-2 pi i e/q) to 2^-SW from certified series (PROOF.md, section 6), EPS bounds the error."""
        n=s.n
        if s.kind=='gaussian': return [[(x*(s.den[a]//d),-y*(s.den[a]//d)) for a,(x,y,d) in enumerate(r)] for r in s.E],0
        from fractions import Fraction as Fr
        q=s.q; SW=200; t=[]
        def at(x):                                 # atan(1/x), alternating series, error below the first omitted term
            r=Fr(0); k=0
            while True:
                u=Fr(1,(2*k+1)*x**(2*k+1))
                if u<Fr(1,2**(SW+6)): return r
                r+=u if k%2==0 else -u; k+=1
        pi=16*at(5)-4*at(239)                      # |pi - true pi| <= 20 2^-(SW+6) < 2^-(SW+1)
        for e in range(q):
            th=Fr(math.floor(2*pi*e/q*2**(SW+10)),2**(SW+10))   # |th - 2 pi e/q| <= 2^-SW + 2^-(SW+10)
            c=sn=Fr(0); term=Fr(1); k=0
            while not(k>8 and abs(term)<Fr(1,2**(SW+6))):        # Lagrange: the rest after degree k-1 is at most |th|^k/k!
                if k%4==0: c+=term
                elif k%4==1: sn+=term
                elif k%4==2: c-=term
                else: sn-=term
                k+=1; term=term*th/k
            t.append((math.floor(c*2**SW),math.floor(-sn*2**SW)))
        # error of each real part: 2^-SW + 2^-(SW+10) + 2^-(SW+6) + 2^-SW < 2^-(SW-2); of the complex entry < 2^-(SW-3)
        return [[t[e] for e in r] for r in s.E],1<<(Q-SW+3)
# ---------------------------------------------------------------- step 2
def euler(n,X,p):
    """sum over all sets S of the forms X of (-1)^|S| (n - rank S): the Euler characteristic of the complement in P^(n-1)
    by inclusion-exclusion (the intersection of the forms in S is a projective space with Euler characteristic
    n - rank S; PROOF.md, section 3).  A branch in which a remaining form lies in the span of the chosen ones sums to 0
    (pair S with S plus that form: same rank, opposite sign); a branch of full rank sums to 0."""
    def rec(rest,r,sign):
        if r==n or any(not any(v) for v in rest): return 0
        if not rest: return sign*(n-r)
        v=rest[0]; piv=next(i for i,x in enumerate(v) if x); iv=pow(v[piv],-1,p)
        red=[[(x-w[piv]*iv*y)%p for x,y in zip(w,v)] if w[piv] else w for w in rest[1:]]
        return rec(rest[1:],r,sign)+rec(red,r+1,-sign)
    return rec([list(v) for v in X],0,1)
def beta(r,X,p):
    """beta invariant of the matroid of e_1..e_r and the vectors X, no two of them parallel (contraction of the last vector, summed)"""
    if r==1: return 1
    if r==2: return len(X)
    t=0
    for j,v in enumerate(X):
        k=next(i for i in range(r) if v[i]); iv=pow(v[k],-1,p); m=[x*iv%p for x in v]; new=[]; seen=set()
        cand=[tuple(-m[i]%p for i in range(r) if i!=k)]
        for u in X[:j]:
            c=u[k]; cand.append(tuple((u[i]-c*m[i])%p for i in range(r) if i!=k) if c else u[:k]+u[k+1:])
        for u in cand:
            nz=[x for x in u if x]; assert nz,'parallel vectors'
            if len(nz)<2: continue
            c=pow(nz[0],-1,p); key=tuple(x*c%p for x in u)
            if key not in seen: seen.add(key); new.append(key)
        t+=beta(r-1,new,p)
    return t
# ---------------------------------------------------------------- step 3
def rref(M,w,p):
    rk=0; piv=[]
    for c in range(w):
        t=next((i for i in range(rk,len(M)) if M[i][c]),None)
        if t is None: continue
        M[rk],M[t]=M[t],M[rk]; iv=pow(M[rk][c],-1,p); M[rk]=[x*iv%p for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]: q=M[i][c]; M[i]=[(x-q*y)%p for x,y in zip(M[i],M[rk])]
        rk+=1; piv.append(c)
    return rk,piv
def kernel(rows,w,p):
    """basis of {x in F_p^w : r.x = 0 for every r in rows}"""
    M=[r[:] for r in rows]; rk,piv=rref(M,w,p); free=[c for c in range(w) if c not in piv]; B=[]
    for f in free:
        v=[0]*w; v[f]=1
        for i,c in enumerate(piv): v[c]=-M[i][f]%p
        B.append(v)
    return rk,B
def connected(vecs,p):
    """matroid of vecs connected: the fundamental graph for one basis is connected (PROOF.md, section 3)"""
    k=len(vecs); w=len(vecs[0]); M=[v[:]+[int(i==j) for j in range(k)] for i,v in enumerate(vecs)]
    # row reduce the transposed problem: express every vector in a basis chosen greedily
    basis=[]; coords={}; red=[]
    for i,v in enumerate(vecs):
        x=v[:]; c=[0]*k; c[i]=1
        for (pv,bv,bc) in red:
            f=x[pv]
            if f: x=[(a-f*b)%p for a,b in zip(x,bv)]; c=[(a-f*b)%p for a,b in zip(c,bc)]
        pv=next((t for t in range(w) if x[t]),None)
        if pv is None: coords[i]=[j for j in range(k) if c[j] and j!=i]
        else:
            iv=pow(x[pv],-1,p); red.append((pv,[a*iv%p for a in x],[a*iv%p for a in c])); basis.append(i)
    par=list(range(k))
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for i,js in coords.items():
        for j in js: par[find(i)]=find(j)
    return len({find(i) for i in range(k)})==1
def zw_part(arg):
    s,K=arg; n=NN; p=PP; h=HH; R=[k for k in range(n) if k not in K]; out=[]
    for A in combinations(range(n),s):
        rows=[[h[k][a] for k in R] for a in A]; rk,B=kernel(rows,n-s,p)
        if s+rk>=n: continue
        if any(all(v[i]==0 for v in B) for i in range(n-s)): continue          # some z_j, j not in K, vanishes on the edge: not a flat
        if any(all(sum(h[k][b]*v[i] for i,k in enumerate(R))%p==0 for v in B) for b in range(n) if b not in A): continue
        vecs=[[int(i==k) for i in range(n)] for k in K]+[[h[i][a] for i in range(n)] for a in A]
        if connected(vecs,p): out.append((K,A,s+rk))
    return out
def zinit(C):
    global NN,PP,HH
    NN=C.n; PP=C.p; HH=C.h
def zero_edges(C,pool):
    """every dense edge of weight zero (as many z-forms as y-forms); each must be a point whose forms are a circuit, with c != 0"""
    n=C.n; work=[(s,K) for s in range(1,n) for K in combinations(range(n),s)]
    E=[e for part in pool.imap_unordered(zw_part,work,chunksize=8) for e in part]
    good=0; other=[]
    for K,A,r in E:
        if r==n-1 and 2*len(K)==n:
            c=circuit_c(C,list(A),[k for k in range(n) if k not in K])
            if c: good+=1; continue
        other.append((len(K),r))
    return len(E),good,other
def circuit_c(C,A,R):
    """c for the point where the z-forms off R and the y-forms in A vanish (|A| = |R| = n/2); 0 if it is not a circuit point"""
    n=C.n; s=n//2; p=C.p; h=C.h
    M=[[h[r][a] for a in A]+[int(i==j) for j in range(s)] for i,r in enumerate(R)]
    rk,piv=rref(M,s,p)
    if rk!=s-1: return 0
    z=[0]*n
    for r,x in zip(R,M[s-1][s:]): z[r]=x
    fc=next(c for c in range(s) if c not in piv); right=[0]*s; right[fc]=1
    for i,c in enumerate(piv): right[c]=-M[i][fc]%p
    K=[k for k in range(n) if k not in R]; e=[sum(h[k][a]*x for a,x in zip(A,right))%p for k in K]
    B=[a for a in range(n) if a not in A]; y={a:sum(h[k][a]*z[k] for k in R)%p for a in B}
    if not(all(z[r] for r in R) and all(y.values()) and all(right) and all(e)): return 0
    d=[0]*n
    for k,x in zip(K,e): d[k]=pow(-x,-1,p)
    T=[[h[r][a] for r in R]+[(-pow(x,-1,p)-sum(h[k][a]*d[k] for k in K))%p] for a,x in zip(A,right)]
    rk,pv=rref(T,s,p); assert rk==s-1 and T[s-1][s]==0
    for i,c in enumerate(pv): d[R[c]]=T[i][s]
    return (sum(d[r]*pow(z[r],-1,p) for r in R)-sum(sum(h[k][a]*d[k] for k in range(n))*pow(y[a],-1,p) for a in B))%p
def escapes(C):
    """places p where exactly s z-forms and s y-forms vanish, these 2s forms are a circuit, and c != 0 (n = 2s)"""
    n=C.n
    if n%2: return 0
    s=n//2; p=C.p; h=C.h; found=0
    for A in combinations(range(n),s):
        for R in combinations(range(n),s):
            M=[[h[r][a] for a in A]+[int(i==j) for j in range(s)] for i,r in enumerate(R)]
            rk,piv=rref(M,s,p)
            if rk!=s-1: continue
            z=[0]*n
            for r,x in zip(R,M[s-1][s:]): z[r]=x
            fc=next(c for c in range(s) if c not in piv); right=[0]*s; right[fc]=1
            for i,c in enumerate(piv): right[c]=-M[i][fc]%p
            K=[k for k in range(n) if k not in R]; e=[sum(h[k][a]*x for a,x in zip(A,right))%p for k in K]
            B=[a for a in range(n) if a not in A]; y={a:sum(h[k][a]*z[k] for k in R)%p for a in B}
            if not(all(z[r] for r in R) and all(y.values()) and all(right) and all(e)): continue
            d=[0]*n                                # the direction: l_j(d) = (exponent of j)/(coefficient of j in the relation)
            for k,x in zip(K,e): d[k]=pow(-x,-1,p)
            T=[[h[r][a] for r in R]+[(-pow(x,-1,p)-sum(h[k][a]*d[k] for k in K))%p] for a,x in zip(A,right)]
            rk,pv=rref(T,s,p); assert rk==s-1 and T[s-1][s]==0
            for i,c in enumerate(pv): d[R[c]]=T[i][s]
            c=sum(d[r]*pow(z[r],-1,p) for r in R)-sum(sum(h[k][a]*d[k] for k in range(n))*pow(y[a],-1,p) for a in B)
            found+= c%p!=0
    return found
# ---------------------------------------------------------------- steps 4 and 6
def inverse(M):
    n=len(M); A=[r[:]+[complex(i==j) for j in range(n)] for i,r in enumerate(M)]
    for c in range(n):
        t=max(range(c,n),key=lambda i:abs(A[i][c])); A[c],A[t]=A[t],A[c]; iv=1/A[c][c]; A[c]=[x*iv for x in A[c]]
        for i in range(n):
            if i!=c:
                f=A[i][c]
                if f: A[i]=[x-f*y for x,y in zip(A[i],A[c])]
    return [r[n:] for r in A]
def local(c,err=False):
    """B[a][k] = h_ka c_k / sum_j h_ja c_j, floored to 2^-P; g = 1 - column sums of B; J = B^T B - 1 (scaled by 2^-2P).
    With err: also hb (scale 2^Q) >= |B[a][k] - true B[a][k]| for all a, k (PROOF.md, section 6)."""
    n=NN; m=n-1; B=[]; hb=0
    if err: cs=sum(absu(x,y,P) for x,y in c)       # >= sum_k |c_k|
    for a in range(n):
        t=[(h[0]*x[0]-h[1]*x[1],h[0]*x[1]+h[1]*x[0]) for h,x in zip(HC[a],c)]
        u=sum(x[0] for x in t); v=sum(x[1] for x in t); d=u*u+v*v
        if d==0: return None
        B.append([(((x*u+y*v)<<P)//d,((y*u-x*v)<<P)//d) for x,y in t])
        if err:                                    # floor: each part off by < 2^-P, so the entry by < 2^(1-P)
            if EPS==0: hb=max(hb,1<<(Q-P+1)); continue
            # entries of conj(H) (scale 2^HS) off by <= EPS: t_k off by <= EPS |c_k|, the column sum y by <= S;
            # |t_k/y - t~_k/y~| <= (EPS |c_k| + |t~_k/y~| S)/(|y~| - S), and |t~_k/y~| <= |floored B| + 2^(1-P)
            S=mulu(EPS,cs); ya=absl(u,v,P+HS)       # |computed column sum| >= ya
            if ya<=S: return None
            for k in range(n):
                num=mulu(EPS,absu(*c[k],P))+mulu(absu(*B[a][k],P)+(1<<(Q-P+1)),S)
                hb=max(hb,divu(num,ya-S)+(1<<(Q-P+1)))
    g=[(ONE-sum(B[a][k][0] for a in range(n)),-sum(B[a][k][1] for a in range(n))) for k in range(m)]
    J=[[None]*m for _ in range(m)]
    for i in range(m):
        bi=[b[i] for b in B]
        for j in range(i,m):
            x=y=0
            for (p,q),b in zip(bi,B): r,s=b[j]; x+=p*r-q*s; y+=p*s+q*r
            if i==j: x-=ONE*ONE
            J[i][j]=J[j][i]=(x,y)
    return (B,g,J,hb) if err else (B,g,J)
S2=2.0**(-2*P+100)
def cf(x): return complex((x[0]>>100)*S2,(x[1]>>100)*S2)
def fl(x): return x/ONE
def prove(root):
    """returns (centre, r_in, r_out): exactly one solution with |z_k/c_k - 1| <= r_out for all k, and it has |z_k/c_k - 1| <= r_in"""
    n=NN; m=n-1; c=[(int(math.ldexp(x,P)),int(math.ldexp(y,P))) for x,y in zip(root[::2],root[1::2])]+[(ONE,0)]
    for it in range(4):                            # Newton steps: they only propose a centre c and a matrix Y
        L0=local(c,err=True)
        if L0 is None: return None
        B,g,J,hb=L0
        try: Y=[[(int(math.ldexp(v.real,YB)),int(math.ldexp(v.imag,YB))) for v in r] for r in inverse([[cf(x) for x in r] for r in J])]
        except (ZeroDivisionError,OverflowError,ValueError): return None
        st=[(sum(y[0]*q[0]-y[1]*q[1] for y,q in zip(r,g)),sum(y[0]*q[1]+y[1]*q[0] for y,q in zip(r,g))) for r in Y]
        if max(abs(x)+abs(y) for x,y in st)<2**(YB+70): break
        for k,(x,y) in enumerate(st):              # c_k := c_k (1 - step)
            x>>=YB; y>>=YB; a,b=c[k]; c[k]=(a-((a*x-b*y)>>P),b-((a*y+b*x)>>P))
    else: return None
    if any(x==0 and y==0 for x,y in c): return None
    # Every bound below is an integer at scale 2^Q, rounded upward (PROOF.md, section 6). hb bounds the error of each
    # entry of B; the true B, g and J = B^T B - 1 are those of the exact matrix at the centre c.
    gB=[[absu(x,y,P) for x,y in b[:m]] for b in B]                 # >= |computed B[a][k]|, k free
    ab=[[x+hb for x in r] for r in gB]; bs=[sum(r) for r in ab]    # >= |true B[a][k]| and their row sums
    g0=max(absu(x,y,P) for x,y in g)+n*hb                          # >= max |true g_k|
    rs=[sum(r) for r in gB]
    dJ=max(sum(mulu(hb,m*gB[a][i]+rs[a])+m*mulu(hb,hb) for a in range(n)) for i in range(m))   # >= row sums of |J~ - J|
    U=1<<(2*P+YB); dev=0
    for i,r in enumerate(Y):
        t=0
        for j in range(m):
            x=y=0
            for (p,q),Jk in zip(r,J): u,v=Jk[j]; x+=p*u-q*v; y+=p*v+q*u
            if i==j: x-=U
            t+=abs(x)+abs(y)
        dev=max(dev,up(t,U))                       # >= row sums of |Y J~ - I|
    ny=up(max(sum(abs(x)+abs(y) for x,y in r) for r in Y),1<<YB)     # >= |Y| (row sums)
    dev+=mulu(ny,dJ)                                                 # >= |Y J - I|
    eta=up(max(abs(x)+abs(y) for x,y in st),1<<(P+YB))+mulu(ny,n*hb)  # >= |Y g(0)|
    def ok(r):
        if any(2*mulu(b,r)>=QONE for b in bs) or 2*r>=QONE: return False
        # row sums of J'(delta) - J on |delta_k| <= r; derivation in PROOF.md, section 6
        f=[]
        for b in bs:
            x=mulu(b,r); om=QONE-x                 # x >= |B row| r, om <= 1 - x
            f.append(divu(r,om)+divu(r+2*x+mulu(x,x),mull(om,om)))
        L=g0+max(sum(mulu(mulu(ab[a][k],bs[a]),f[a]) for a in range(n)) for k in range(m))
        q=dev+mulu(ny,L); return 10*q<9*QONE and eta+mulu(q,r)<=r
    fl_=lambda x:x/QONE
    ro=int(QONE/(8*fl_(ny)*(1+max(sum(fl_(ab[a][k])*fl_(bs[a])**2 for a in range(n)) for k in range(m)))))
    ri=max(4*eta,QONE>>80)
    for _ in range(8):
        if ro>0 and ok(ro): break
        ro//=2
    else: return None
    return (c,ri,ro) if ri<=ro and ok(ri) else None
def work(chunk):
    out=[]
    for root in chunk:
        try: t=prove(root)
        except (OverflowError,ValueError,ZeroDivisionError): t=None   # a seed that cannot even be handled is not proved
        if t is None: out.append(None); continue
        c,ri,ro=t; mxn=max(abs(x*x+y*y-ONE*ONE) for x,y in c)
        mx=up(mxn,ONE*ONE); mxl=lo(mxn,ONE*ONE)    # bounds for max_k | |c_k|^2 - 1 |
        # unimodular iff fixed by z -> 1/conj z (PROOF.md, section 7). The image of the zero z = c (1 + delta), |delta| <= ri,
        # is c (1 + delta') with |delta'| <= (mx + ri + mx ri)/((1 - mx)(1 - ri)); if that is <= ro, the image is the zero.
        if 2*mx<QONE and mx+ri+mulu(mx,ri)<=mull(mull(ro,QONE-mx),QONE-ri): u=1
        # if z had all |z_k| = 1, then | |c_k|^2 - 1 | <= 2 ri/(1 - ri)^2 for every k
        elif mull(mxl,mull(QONE-ri,QONE-ri))>2*ri: u=0
        else: out.append(None); continue
        out.append((c,ri,u))
    return out
def init(C):
    global NN,HC,EPS,HS
    NN=C.n; f,EPS=C.fixed(); HS=0 if C.kind=='gaussian' else 200
    HC=[[f[k][a] for k in range(NN)] for a in range(NN)]
PB=50                                              # bits kept of each coordinate for the inner products of step 7
def pairs(arg):
    i0,i1,V,n,W=arg; res=[]                        # |<u,v>|^2 against n for vectors with entries of modulus one
    S=n<<(4*PB)                                    # x, y at scale 2^(2 PB); squares at 2^(4 PB)
    for i in range(i0,i1):
        a=V[i]; a1=a[0]; cnt=0; near=None
        for j,b in enumerate(V):
            if j==i: continue
            x=math.sumprod(a1,b[0]); y=math.sumprod(a1,b[1]); d=abs(x*x+y*y-S)   # exact integers
            if d<=W: cnt+=1                        # cannot be told from unbiased: counted as a partner
            elif near is None or d<near: near=d
        res.append((cnt,near))
    return res
def main():
    a=sys.argv[1:]; pr=int(a[a.index('--procs')+1]) if '--procs' in a else 8; drop=int(a[a.index('--drop')+1]) if '--drop' in a else None
    t0=time.time(); say=lambda *x: print(*x,flush=True)
    if not __debug__: say('REFUSED: assertions are switched off (python -O); run without -O'); return 1
    try: C=Case(json.load(open(a[0])))
    except (ValueError,KeyError,TypeError) as e: say('REFUSED: bad case file:',e); return 1
    n=C.n; k,mm,aw=C.cert
    say('case',C.name,'n',n,'prime with',len(str(C.p)),f'digits, proved prime: p = {k} 2^{mm} + 1, {aw}^((p-1)/2) = -1 mod p (Proth)')
    if not C.hadamard(): say('REFUSED: H is not a complex Hadamard matrix'); return 1
    say('1 Hadamard matrix: yes')
    X=[tuple(C.h[k][x] for k in range(n)) for x in range(n)]
    B=beta(n,X,C.p); chi=euler(n,[tuple(int(i==j) for i in range(n)) for j in range(n)]+list(X),C.p)
    if abs(chi)!=B: say('REFUSED: the two counts disagree:',B,chi); return 1
    say('2 upper count B',B,'(Euler characteristic of the complement by inclusion-exclusion:',chi,')')
    with Pool(pr,zinit,(C,)) as zp: tot,M,other=zero_edges(C,zp)
    say('3 dense edges of weight zero',tot,'of them circuit points with c != 0: M =',M)
    if other: say('REFUSED: a dense edge of weight zero that this method does not cover, {(#z=#y, rank): how many}',dict(__import__('collections').Counter(other))); return 2
    raw=open(a[1],'rb').read(); w=16*(n-1)
    if len(raw)%w: say('REFUSED: the list of solutions is not a whole number of records'); return 1
    roots=[struct.unpack('<%dd'%(2*n-2),raw[i:i+w]) for i in range(0,len(raw),w)]
    if not all(math.isfinite(x) for r in roots for x in r): say('REFUSED: a listed value is not a finite number'); return 1
    if drop is not None:
        if not 0<=drop<len(roots): say('REFUSED: --drop is outside the list'); return 1
        del roots[drop]
    with Pool(pr,init,(C,)) as pool:
        res=[x for ch in pool.imap(work,[roots[i:i+64] for i in range(0,len(roots),64)]) for x in ch]
        bad=sum(x is None for x in res); say('4 listed',len(roots),'not proved',bad)
        if bad: say('REFUSED: some listed solutions are not proved'); return 1
        # distinct: one linear form with fixed whole coefficients separates all of them. |s(z) - s(c)| <= e (PROOF.md, section 7)
        co=[(977*k*k+3*k+1,1409*k*k+7*k+5) for k in range(n)]; v=[]
        for c,ri,u in res:
            s=sum(p*x+q*y for (p,q),(x,y) in zip(co,c)); e=-((-sum((p+q)*(abs(x)+abs(y)) for (p,q),(x,y) in zip(co,c))*ri)>>Q); v.append((s,e))
        v.sort(); gap=min(((t[0]-s[0])-(s[1]+t[1]) for s,t in zip(v,v[1:])),default=1)
        if gap<=0: say('REFUSED: two listed solutions are not told apart'); return 1
        N=len(res); say('  proved and distinct N',N,'smallest separation %.2e'%(gap/ONE),'largest enclosure %.1e'%(max((x[1] for x in res),default=0)/QONE))
        if N+M>B: say('REFUSED: more solutions than the upper count, so something is wrong'); return 1
        if N+M<B: say(f'REFUSED: N+M={N+M} is below B={B}; the list may be incomplete'); return 1
        say(f'5 complete: {N} + {M} = {B}')
        U=[(c,ri) for c,ri,u in res if u]; say('6 solutions with all entries of modulus one',len(U))
        # coordinates cut to PB bits: each entry off from the true one by <= eps = |c_k| ri + 2^(1-PB); then
        # | |<u~,v~>|^2 - |<u,v>|^2 | <= (2n + n eps (2+eps)) n eps (2+eps)  (|u_k| = |v_k| = 1; PROOF.md, section 7)
        eps=max((max(mulu(absu(x,y,P),ri) for x,y in c) for c,ri in U),default=0)+(1<<(Q-PB+1))
        t2=mulu(eps,2*QONE+eps); E=mulu(2*n*QONE+n*t2,n*t2)
        Wn=-((-E)>>(Q-4*PB)) if Q>=4*PB else E<<(4*PB-Q)   # the same bound at scale 2^(4 PB), rounded upward
        if E>=QONE>>20: say('REFUSED: the error bound for the inner products is too large'); return 1
        sh=P-PB; F=[([x>>sh for x,y in c]+[y>>sh for x,y in c],[-(y>>sh) for x,y in c]+[x>>sh for x,y in c]) for c,ri in U]
        st=max(1,len(F)//(4*pr)); pp=[x for ch in pool.imap(pairs,[(i,min(i+st,len(F)),F,n,Wn) for i in range(0,len(F),st)]) for x in ch]
    from collections import Counter
    near=min((x[1] for x in pp if x[1] is not None),default=0)/2**(4*PB)
    mx=max((x[0] for x in pp),default=0); say('7 possible partners per solution {partners: solutions}',dict(sorted(Counter(x[0] for x in pp).items())),'(window %.1e)'%(Wn/2**(4*PB)),'nearest other value of |<u,v>|^2/n^2 to 1/n: %.3e'%(near/n**2))
    if mx<n: say(f'VERDICT: excluded. A fourth basis needs {n} partners, no solution has more than {mx}.'); r=0
    else: say(f'VERDICT: NOT excluded by this test (a solution has {mx} partners).'); r=3
    say('seconds %.0f'%(time.time()-t0)); return r
if __name__=='__main__': sys.exit(main())
