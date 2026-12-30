# First findings (Step 1, from STATEMENT.md alone)

## Argument

Taking Varchenko's Lemmas 4.1 and 4.2 as given in projective space, the statement holds with equality: all critical points of Phi in U are isolated and their Milnor numbers sum to B-M.

Perturb weights by w_j(eps)=w_j+eps*a_j (real a_j, sum a_j=0, a(E)!=0 on every dense edge E, possible since every projective edge omits at least one hyperplane). Blow up all dense edges of codimension >=2 to form the De Concini-Procesi minimal wonderful compactification X of P^(n-1). Near any q in X\U where normal-crossings divisors t_i=0 for dense edges E_i meet, Phi_eps = sum_i w_eps(E_i)*log(t_i) + Phi_hol,eps. If any w(E_i)!=0, dPhi_eps/dt_i = w_eps(E_i)/t_i + O(1) cannot vanish near t_i=0 for small eps (including eps=0).

Any critical points of Phi_eps (eps->0 or eps=0) approaching X\U must therefore approach the open stratum D_p \ union_{j in I_p} D_{H_j} of one of the M weight-0 points p. Because I_p is an n-circuit, no other dense edge strictly contains p, so blowing up p resolves the arrangement locally. In blowup coordinates (t,d) with z=p+t*d, sum_{j in I_p} w_j=0 cancels log(t) at eps=0:
Phi_eps = eps*a_p*log(t) + Psi_eps(d) + t*g_eps(d) + O(t^2).
In x_j=lambda_j*l_j(d) (sum x_j=0) on chart x_n=-1, Psi_0(x)=sum w_j*log(x_j) has unique critical point x_j=-w_j/w_n (direction d*), with Hessian determinant (-1)^(n-1)*w_n^(2n-3)/prod_{i=1}^{n-1} w_i != 0. At (0,d*), g_0(d*)=c_p!=0:

1. At eps=0, dPhi/dt=c_p!=0 prevents accumulation on D_p; hence Crit(Phi) is compact in affine U, so finite and isolated.
2. For small eps!=0, (t*dPhi_eps/dt, dPhi_eps/dd)=0 has invertible block-triangular Jacobian diag(c_p, Hess Psi_0(d*)) at (0,d*,0). The implicit function theorem yields one simple branch leaving U into p along d*, with t(eps)=-(a_p/c_p)*eps+O(eps^2).
3. Around each isolated q in Crit(Phi), holomorphic local degree (Milnor number mu(q)) is conserved under perturbation, including mu(q)>1. Summing over U and the M points gives sum mu(q)+M=B.

Working projectively avoids chart-infinity artefacts: chart z_n=1 sends any p on z_n=0 to infinity, whereas h(z)=1 with h(p)!=0 keeps p finite.

## Small-case tests

Python/NumPy scripts (`tmp/run_step1_v3.py`, `tmp/run_step1_n8_v2.py`, `tmp/check_c6_mult.py`, `tmp/check_f4_curve.py`, `tmp/check_toy_n4_v2.py`; outputs in `tmp/`) compute exact flats, B=|chi(U)|, weight-0 dense edges, c_p, and critical-point counts with multiplicity via two-stage homotopy from real-arrangement bounded chambers:

- n=2, 3, 5: F2 (B=2), F3 (B=6), F5 (B=70) have M=0 and 2, 6, 70 simple roots.
- n=4: F4(0), F4(0.7) (free parameter) have B=16 and 4 weight-0 dense circuit points with c_p=0 (hypothesis fails); both carry the non-isolated curve z(t)=(1,t,-1,t) approaching p along d*.
- n=6: F6(0,0) (B=156), F6(0.3,0.7) (B=204), D6(0.37) (B=240), Tao S6 (B=162) have M=0 and B simple roots. Bjork C6 (B=228, M=0) has 222 isolated roots: 220 simple and 2 of Milnor number 4 (sum 228=B). Algebraically, no 6x6 complex Hadamard matrix has M>0: a 3x3 unimodular rank-2 minor with all-nonzero null vectors needs three distinct unit-circle roots of |alpha+beta*t|=1, impossible for a quadratic.
- n=7: Petrescu P7(0) (B=726), P7(0.4) (B=842) have dense weight-0 lines or 8-form points (hypothesis fails).
- n=8: Two numerically refined members H8_det0_a, H8_det0_b of a continuous 8x8 complex Hadamard family (orthogonality error <=1.7e-15) have B=3430, M=2, all three properties met (|c_p|=1.0923, 0.2053), B-M=3428. Generic-chart homotopy confirms one branch leaving U into each p along d* (direction error <=9.7e-5) and 3419 and 3415 distinct interior roots (9 and 13 Stage-1 paths failed near minors 1.2e-4 to 3.9e-4, so incomplete lower checks). A non-Hadamard 4x4 matrix (B=18, M=2) gave complete tracking: 16 interior roots and 2 branches hitting p_0, p_1 along d* (error <=5.9e-6).

All complete tests satisfy sum mu(q)=B-M; M>0 cases support the statement only for those cases.

## Counters

- **Unopened external theorems.** The proof assumes Varchenko SIGMA 7 (2011) 032 Lemmas 4.1-4.2 cover projective perturbed mixed-sign weights (including chart-infinity edges) and uses the De Concini-Procesi pullback without opening either paper.
  - Grounding: own judgement, no source (neither paper opened in Step 1).
  - Weight: would narrow or break the proof if either failed here.
  - Answer: verify exact hypotheses in Varchenko (2011) and De Concini-Procesi (1995).

## What stands

- Conditional on those two theorems, direct calculation proves isolation and sum mu(q)=B-M.
- Direct checks show c_p!=0 is necessary (F4(a)), multiplicities >1 occur (C6), and no tested matrix exceeds B-M (`tmp/`).
