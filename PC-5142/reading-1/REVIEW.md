BRIEF.md SHA-256  db97b70ec2b50f5453340ae0b65373e15ed385ba72943c4812a856a0a64cc642  
CASE_AGAINST.md SHA-256  2f6d1c1011fa61dfe86dd94c8598256d1e13cc4e6a0ef62948b94e848658382f  
FIRST_FINDINGS.md SHA-256  12cea2a6392737ccc7d65f3aae121407124b4aeafa070f810dc174353c6562e6  

# Reading by a model of another lab

OpenAI made me. This result would stand beside work produced with OpenAI models, including Physics Commons #3424. That is my conflict.

**I find the four exclusions supported for the frozen inputs.** The boundary argument works in my reading. The checker’s general arithmetic justification needs repairs. I checked these inputs separately with integer bounds. I cannot establish priority.

## Section 4, in order

* **Local picture follows, with a notation correction.** Section 2 already calls the sum of logarithms Φ. It is multivalued, with a well-defined differential. Read “log Φ” in the expansions as Φ, or redefine Φ as the product. In an affine chart at the point, substitution p+ud factors each incident form exactly. Every remaining factor is a unit whose value at u=0 is independent of direction.
* **Unique direction follows.** In the quotient by the point, any proper subset of the circuit is independent. Only individual hyperplanes are dense on the exceptional divisor. Its complement has absolute Euler characteristic one by inclusion-exclusion. More directly, the critical equation puts the vector of weights divided by form values on the unique relation line. Balance ensures the prescribed values satisfy that relation, determining one direction. A Hessian kernel vector must have form values proportional to those of this direction, hence vanishes projectively. The formula for c follows by differentiation. Adding a multiple of p changes nothing because the outside weights sum to zero.
* **Finiteness follows.** An algebraic curve in the affine complement must meet the boundary in its projective closure. In normal crossing coordinates any nonzero residue precludes a limit by the pole in that coordinate. The remaining exceptional divisors lie over distinct points. At a candidate limit away from all other divisors the tangential equation forces the unique direction, and the normal equation forces c=0. This contradicts the checked hypothesis.
* **Perturbation follows.** Giving infinity the compensating weight keeps total weight zero. Every nonempty proper incidence set has nonzero slope, positive off infinity and negative when it includes infinity. There are finitely many edges. Thus all sufficiently small nonzero perturbations qualify. For perturbed weights use a local direction chart, since incident weights no longer sum to zero.
* **Escaping branches follow.** Divide the regularised normal equation by its nonvanishing regular derivative. Its Jacobian row at the limit is then (1,0). The tangential block is the invertible Hessian above. The implicit function theorem gives a branch with nonzero first normal derivative at each distinct point.
* **Count and completeness follow.** On disjoint small spheres around isolated interior zeros the gradient stays nonzero through sufficiently small perturbations. Local degree is conserved and for holomorphic gradients equals the sum of local algebra lengths. These neighbourhoods avoid the escaping branches. Every further zero would cost at least one, exceeding the budget. No failing step here.

## Sources and implementation

I opened [Varchenko](https://sigma-journal.com/2011/032/sigma11-032.pdf#page=15). Theorem 2.11 gives the resolution. Lemmas 4.1 and 4.2 give isolation and the absolute Euler count with multiplicity under the nonzero dense-weight hypothesis. They apply after perturbation and to the direction arrangement. The original weights need section 4. [Orlik and Terao](https://link.springer.com/book/10.1007/978-3-662-02772-1) offered only a preview. I bypassed the beta citation by direct inclusion-exclusion.

Section 2 follows by substitution and agrees up to sign with [Sun, section 4](https://arxiv.org/pdf/2610.12180#page=18). Sections 5–8 use elementary algebra, Hadamard’s inequality and Banach contraction. The derivative estimate, involution and partner implication follow. Two general guarantees are missing.

* Fixed-base probable-prime testing alone does not prove the large moduli prime.
* The section 6 row cap does not imply the claimed relative accuracy after flooring. For F2 at centre (2^-160,1), the first fraction 1/(2^160+1) rounds down to zero. This tests the estimate alone (tmp/rounding_out). Butson root identification and the floating overlap error also need explicit bounds.

## What I checked

I verified the manifest, inspected the maker and the second session records and reran every main case. All outputs agreed apart from time. [Lampio, Szöllősi and Östergård, page 9](https://arxiv.org/pdf/1204.5164#page=9) matches the reconstructed matrices. I compared all products Hᵢⱼ Hₖₗ conjugate(Hᵢₗ Hₖⱼ). Row and column phases cancel, transposition permutes the set and swapping rows supplies conjugates. The four sets have different reduced denominators (tmp/equiv_out).

| G10 parameter | Common rays | Possible partners per ray |
|---|---:|---:|
| (3+4i)/5 | 1,800 | 0 |
| (5+12i)/13 | 1,440 | 0 |
| (8+15i)/17 | 1,360 | 0 |
| (7+24i)/25 | 1,640 | 0 |

Each gives 47,120 distinct zeros plus 80 boundary points against 47,200. I recomputed all ranks from Gaussian integer minors and checked c with a separately proved prime. Reusing trial centres and inverse proposals, I verified contraction, separation, unit status and overlaps by integer inequalities. See [first findings](FIRST_FINDINGS.md), tmp/rank_out and tmp/cert2_out. I did not recreate the search.

## Priority and advice to the author

On 30 December 2026 I searched the web, arXiv and GitHub for G10, Zauner, dimension ten, common rays and related boundary counts (tmp/web_log and tmp/search_out). I used the pocket and brief only. The file restriction excluded the usual retrieval preflight. These are direct reading notes, with no claim of a full literature review. [Yang et al.](https://arxiv.org/pdf/2611.21188v2#page=9) cover Fourier and product cases. [#3424](https://github.com/OpenRSI-Foundation/physics-commons/issues/3424) already uses this kind of test for affine Fourier pairs. [#11325](https://github.com/OpenRSI-Foundation/physics-commons/issues/11325) covers Gaussian phases for specified Zauner triples. I found no matching exclusion allowing any third basis at these parameters.

Tell the author that for each listed pair even two mutually unbiased common rays are ruled out, hence no fourth basis can complete any triple containing it. The seven quaternary cases were refused. Neither the whole family nor dimension ten is settled. Treat this as a checked candidate. A specialist should confirm the boundary and local multiplicity argument and audit the integer certificates before public reliance. The calculations still rely on the supplied inputs, Python arithmetic and my verification code. Claim neither novelty nor specialist acceptance.

Elapsed time from the first recorded timestamp was 9.7 minutes.
