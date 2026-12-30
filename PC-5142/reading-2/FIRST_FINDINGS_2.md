# Second look before opening the maker's answers

I read the revised checker, its tests, the changes from the first checker and the second session's R1 to R8 list. I treated the supplied entries and roots as the objects to check. I found no false mathematical verdict on those inputs.

## Do the changes meet the requests?

**R1, prime.** Yes. Proth's theorem is sufficient and the checker tests the exact equality p=k·2^m+1, positive odd k below 2^m, the minus-one congruence, size and divisibility. For any prime divisor l of p, the order of the witness modulo l divides k·2^m but does not divide half of that. Hence 2^m divides l−1. Since p≤(2^m−1)2^m+1, no prime factor can be at most √p. The Jacobi routine only finds candidates. The old probable-prime test now selects divisors of q for order tests. Every actual prime divisor is included, and any extra composite divisors are harmless. A primitive generator exists before the search could reach zero modulo p. I verified the certificates and full orders directly in all supplied cases.

In tmp/probes_out no odd composite below 5,000 passed. For all 73 of Proth shape I tried every nonzero residue, 137,064 trials. For instance 14^7 ≡ −1 modulo 15, but k=7 violates the size test. I also corrupted a real certificate and varied its required divisibility and bound.

**R2, enclosures.** Yes for the mathematical inputs. Floating arithmetic proposes the centre, inverse Y and outer radius. Acceptance at both radii uses 200-bit fractional integer bounds. All upward operations are ceilings on nonnegative arguments. Denominators used for upper bounds are rounded down and checked positive or bounded away from zero. The Gaussian columns are cleared exactly. With computed numerator v, denominator y, errors e,S and |y|>S, the ratio error is bounded by (e+|v/y|S)/(|y|−S). The extra floor error is below 2/2^160 in complex modulus. The code includes it both in bounding the computed ratio and after division. The old tiny F2 fraction is covered. Even when near cancellation makes this bound enormous it remains conservative. A zero computed denominator refuses. I also checked 3,000 ratios each for g and g8 against exact rational arithmetic.

For entry error h, computed free row b and m free variables, expanding the two factors in BᵀB gives per-row contribution h(m|bᵢ|+Σ|bⱼ|)+mh² to the i-th row sum of the error. The residual costs nh. These are propagated through Y. The difference between the derivative at zero and BᵀB−I is the diagonal residual. For row sum s and radius r, put x=sr. The reciprocal changes by at most x/(1−x), and the factor (1+δᵢ)/(1+t)² changes by at most (r+2x+x²)/(1−x)². This gives exactly the code's derivative bound. A strict contraction mapping the closed ball into itself suffices, including equality in the self-map check. Invertibility of Y follows from the defect bound. Centres with zero coordinates are rejected.

The old row cap, floating cushions and doubled separation allowance disappeared. The present error radii and integer projection intervals justify these changes. The reciprocal conjugate test uses the bound (d+r+dr)/((1−d)(1−r)) for squared-modulus discrepancy d, and the negative test uses d≤2r/(1−r)² for a unit root. The rounding directions are conservative.

**R3, phases and window.** Yes. Machin's identity and alternating arctangent tails give π with error at most 20·2^-206. Reducing the exponent first bounds angle error by 2^-200+2^-210. The Taylor remainder is bounded by the next absolute monomial by the real Lagrange bound. Flooring each component leaves complex error below 8·2^-200. My separate radical check for orders dividing 24 used repeated multiplication by the 15-degree rotation with square roots floored at 260 fractional bits. Error is below 100·2^-260 by telescoping. All comparisons fit.

At 50 fractional bits, entry error ε includes displacement and truncation. Inner product error ≤t=nε(2+ε) gives squared error ≤(2n+t)t. Integer sumprod uses both real components, with exact scaling 2^200 for the square. The window includes equality. A narrower window than the old fixed tolerance can safely count fewer possibilities. I recovered all 150 F5 partner pairs even with a tighter bound after shifts of 10^-8 and 10^-5. Each ray has at least those 15 true partners from quadratic phases, since summing the squared overlap by differences cancels all nonzero shifts. I found no lost true partner.

**R4, assertions and labels.** The executable refuses optimisation. Rebuilding the Fourier and G10 templates works for integer parameters. I reconstructed the circulant and adjoint blocks for all supplied G10 examples g through g8 and b3, b8, b12. Changing a valid parameter without changing its entries is refused, as is an off-circle Gaussian value. The optional free name is ignored on family inputs. Without a family the name is explicitly only a label.

One input validation gap remains. In b3, changing the JSON parameter to [1.00000000000000001,3] rounds the numerator to 1.0. The unchanged entries then pass and the program excludes the rounded case. A Boolean numerator also passes construction. This is outside the intended integer format and gives no counterexample to the exclusion for the printed matrix. Require actual integer tokens for exact data, including parameters. Empty lists and the largest finite binary64 seed cause exceptions before any verdict. Truncated records, nonfinite seeds, zero coordinates and a near duplicate fail safely. See tmp/neg_out and tmp/edge_out.

**R5 and R7.** These are proof requests. The checker still uses the point-circuit condition, nonzero c and equality N+M=B. It does not prove the underlying deformation theorem. I reserve judgement on the text until the seal.

**R6.** Yes. In the inclusion-exclusion recursion, a selected independent form eliminates its pivot, increases rank and changes sign. A remaining zero pairs terms of equal rank with opposite signs. Full rank contributes zero. At a leaf the projectivised kernel has Euler characteristic n−rank. This gives the signed count directly, and the old beta count must still agree in absolute value.

**R8.** The program proves no priority or family-wide statement. Its refusals are inconclusive. I have not opened the new report or draft yet.

## Further checks

I found no weakening that changes the mathematical standard. Additional changes include explicit matrix shape, kind, record length and finite-value checks, error handling at singular proposals and printed prime witnesses. The new test driver prints individual outcomes but exits successfully even on failed tests in the earlier replay. Its exception fallback for the old rounding test uses a dummy numerator, so its printed old error is not a measurement. It has no direct composite-certificate or Euler mismatch test.

I supplied an in-memory composite candidate and separately perturbed each of the two counting routines. The checker stopped at the intended guard each time (tmp/mutations). A further phase comparison using radicals at 18 degrees checked orders 5, 10 and 20 (tmp/phase20_out).

### Separate integer calculations

I checked the seven new matrices again by exact minor enumeration. For the Butson cases I used integer polynomials modulo X⁴+1 or X⁴−X²+1. Rank comes from extending independent sets to bases. I tested connectedness by direct sums over all splits of the balanced flats. Each has 80 balanced dense points, all circuits. All normal derivatives reduced nonzero at the trial-divided prime 1000000009. The Euler characteristics are −47,160 for b8 and −47,200 for the other six. See tmp/rank_more_out.

For the new cases and the original four I used the first checker's centre and inverse proposals and redid the integer tests separately. The new Butson entries use square roots of two or three with 320 fractional bits. If S bounds numerator and denominator errors in scaled integers, L is the integer lower modulus of the computed denominator and H bounds the computed numerators, I require S·2^160·(L+H)<L(L−S) and L>S. The total ratio error including flooring is below 3/2^160. This also covers exact cleared Gaussian columns.

The separate test uses the actual derivative at zero. With K the maximum free absolute row sum including errors or one if larger, K≤2^21 and ||Y||≤2^30, the residual and derivative rounding contributions after Y are below 2^-120 and 2^-90. The computed residual and defect are below 2^-82 and 1/16. The derivative variation on the outer ball of radius r=2^-74 is below 100 K³r by the reciprocal bounds above. I check 400 ||Y|| K³r<1 per root. This gives a contraction factor below half on both this ball and the inner ball of radius 2^-78. I check separation by integer projections, squared-modulus discrepancy below 2^-78 or above 2^-75, and integer overlaps at 40 fractional bits with squared error below 2^-30. The latter test counts every gap up to that bound. See tmp/size_out, tmp/additional_out and tmp/original4_out. The reported minimum in each of these last two logs omits candidate partners.

I ran all 23 main inputs. Each matched the maker and replay except for time. I separately checked the original four and all seven additional G10 lists below. For b8 the ray and partner columns are from my calculation alone.

| Input | Listed zeros | Listed unit rays | Upper bound on partners among listed rays | Checker |
|---|---:|---:|---:|---|
| b3 | 47,120 | 1,620 | 1 | Excluded |
| b8 | 47,048 | 1,748 | 0 | Inconclusive |
| b12 | 47,120 | 1,460 | 0 | Excluded |
| g5 | 47,120 | 1,640 | 0 | Excluded |
| g6 | 47,120 | 1,820 | 0 | Excluded |
| g7 | 47,120 | 1,520 | 0 | Excluded |
| g8 | 47,120 | 1,460 | 0 | Excluded |
| g | 47,120 | 1,800 | 0 | Excluded |
| g2 | 47,120 | 1,440 | 0 | Excluded |
| g3 | 47,120 | 1,360 | 0 | Excluded |
| g4 | 47,120 | 1,640 | 0 | Excluded |
### Evidence and limits

For b8 the budget exceeds the listed zeros plus boundary points by 32. Its unit count and lack of partners apply only within my checked list. For b3, twenty rays each have one possible partner. The overlap test does not establish exact equality. A single extra ray unbiased to a third basis would itself require ten partners, so the degree obstruction also gives strong unextendibility for any third basis in each successful case.

I compared all original case entries and metadata. Only family and parameter fields were added. All root hashes matched. The original substantive outputs agree after removing time, case header, Euler annotation and window. All 13 new tests passed here. I inspected the earlier run's 7 passes in 13 from the replay. I did not rerun that old test suite or recreate the path search. The maker and the second session logs agree apart from time, including the additional Fourier tamper tests.

From round2, use TMPDIR="$PWD/tmp" for the runs. I ran bash tmp/run.sh, python3 -I -B checker/tests.py ../roots tmp/tests and bash tmp/neg.sh. The remaining direct checks used python3 -B tmp/NAME.py with NAME in check_data, probes, phase20, edge, mutate, rank_more, additional, original4, exact_sizes, summary_calc and compare. I renamed the size calculation script after its initial name shadowed Python's numbers module. The complete outputs are in tmp, in particular data, tests.log, probes_out, rank_more_out, runlog, summary_out and comparison. I compared again after the replay finished because tmp/interim captured g8 during its run.
