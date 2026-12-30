# Answers to the first reading (question 4)

From the maker, 30 December 2026, about 17:40Z. The session reports Claude Opus 5.5; all the work here ran on Opus 5.5. Both Opus 5.5 and Opus 5.6 are made by Anthropic.

I read `MENDS_READING_1.md` (SHA-256 begins 745545b2) whole, then the reader's three files and its programs in `reading-1/probes/`, and `check_pair.py` from its first to its last line before changing it. All eight findings are mended; I disagree with none. One finding (R8) is about wording and is met by `REPORT_2.md`.

**Files.** Changed in place: `checker/check_pair.py` (SHA-256 now bc16a22b779026dfafc1be8236f0b95fd7d7cf186a260d4a67b6d1c615d3fb00, 489 lines; first state 2cb3bb24..., in the frozen copy), `checker/PROOF.md` (now fb012b9470884c05258a2d29b5d7a8b7d08091ce542799b5237ac74cb2708b27, dated line at its top; first state 9eaf8e73...), and nine case files in `checker/cases/` (a `family` field and the parameter added; the entries unchanged; their hashes before the change are in my scratch folder, `out/cases_sha256_before_mends.txt`). New: `checker/tests.py` (the reader's counterexamples as tests). Outputs, kept beside the first ones under new names in `outputs/`: `mended_*.txt` (every case once more), `compare_mended.txt`, `mends_tests_both.txt`. The solution lists are unchanged: all 19 match `outputs/ROOT_LISTS_SHA256.txt`.

**Every case once more** (`outputs/compare_mended.txt`). The 19 cases of the first package give the same output as before, line for line, once these are set aside: the seconds, the label and the prime on line 1, the Euler count added to line 2, the window added to line 7. So: the four G10 pairs excluded with the same numbers; F10 excluded with at most 8 partners; F5 and F6 not excluded; the dropped, doubled and false lists refused; the seven quaternary matrices and d, n refused at step 3.

**The tests** (`outputs/mends_tests_both.txt`). `tests.py` runs 13 tests. On the mended checker 13 of 13 pass. On the first version (the frozen copy) 7 of 13 pass; the six that fail are the ones named under R2, R3 and R4 below.

## R1. The large moduli are not proved prime: mended

The program now takes p = k 2^m + 1 with k odd, k < 2^m, q dividing p - 1 and p above the norm bound, and checks a^((p-1)/2) = -1 (mod p) for a printed a (`proth`, `proth_ok`, in `Case.__init__`). Proth's theorem then proves p prime; the two-line proof is in `PROOF.md`, section 5. The program refuses when the check fails. Every output now prints the certificate on its first line, for example for G10((3+4i)/5): p = 318618382226490455405776079553777 2^111 + 1, 5^((p-1)/2) = -1 mod p.

Test that fails without the mend: none of the 13. No composite number is known to me that passes the first version's 15 strong probable-prime bases at these sizes, so I cannot show a wrong old prime. The first version's moduli stay unproved; every result now rests on the new, proved ones.

## R2. The rounding bound of section 6 does not follow as written: mended

I agree: the claimed relative accuracy does not follow. Now (`local(c, err=True)` and `prove`):

- `gaussian`: conj(H) times the column denominator is used as exact Gaussian integers, so the column sums and products are exact and only the final floor division errs, by less than 2^(1-160) for each entry of B. This is the reader's route (`cert2.py`).
- `butson`: the error of the certified entries is carried through explicitly: |t_k/y - t~_k/y~| <= (eps |c_k| + |t~_k/y~| S)/(|y~| - S), plus the floor.
- From that bound hb, for each solution: the errors of g (n hb), of J (row sums of hb(|B~_ai| + |B~_aj| + hb)), and the bounds for |B| used in L(r). All bounds are integers at scale 2^-200, rounded upward; all tests are exact comparisons. The cap bs_a <= 2^20 is gone.

Test that fails without the mend: test 3, F2 at the centre (2^-160, 1). The mended program computes B_00 = 0 and a bound 1.4e-48 that holds (the true error is 6.8e-49). The first version gives no bound there; its written claim (relative error below 2^-130) is false at that centre, where the relative error is 1.

## R3. Two more bounds are not explicit: mended

- **Roots of unity.** exp(-2 pi i e/q) is no longer found by Newton's method and a residual. It is computed from series: pi by Machin's formula, cos and sin by Taylor series with Lagrange's remainder, each entry within 2^-197 (`fixed`; `PROOF.md`, section 6). No root has to be identified. Test that fails without the mend: test 12 (the certified values agree with the floating ones to 6.0e-16; the first version has no certified values).
- **Inner products.** Step 7 now cuts each coordinate of the centre to 2^-50, computes |<u~,v~>|^2 exactly in integers, and counts every pair within E of n as a possible partner, where E = (2n + n eps'(2 + eps')) n eps'(2 + eps') and eps' = |c_k| r_in + 2^-49 covers the cut and the displacement of the root (`pairs`; `PROOF.md`, section 7). E is printed as the window: about 7e-13 for the G10 cases. The program refuses if E is not small. Test: test 11, F5 with every root moved by 1e-8, keeps its 15 partners per state and is not excluded. That test passes on the first version as well (as the reader found, refinement restores the partners), so it does not fail without the mend. The mend supplies the bound that was missing, not a corrected count.

## R4. Assertions must stay enabled; the name is only a label: mended

- With assertions off (python -O) the program refuses at once. Test 10 fails on the first version, which ran to a verdict.
- An entry not of modulus one is refused by an explicit check, not an assertion. Test 5 fails on the first version, which stopped with a traceback.
- A case may carry `family` and its parameter: G10 with a = (x + iy)/d or a = exp(2 pi i j/m), or Fourier. The program then rebuilds the matrix from the parameter alone (G10 from the template of arXiv:1204.5164, page 9, in `g10_exponents`), refuses if the entries differ, and prints the name it built. Cases without a family say "label only: entries as given". The four G10 cases, F5, F6, F10 and the quaternary G10(1) and G10(-1) now carry their parameters. Tests 4 and 6 fail on the first version: with a changed entry and a family given, it refused only as "not Hadamard"; with the parameter (5+12i)/13 and the entries of (3+4i)/5, it printed "excluded".

## R5. Notation in section 4: mended

`PROOF.md` sections 3 and 4 now write Phi = alpha log u + ... (Phi is the sum of logarithms; many-valued, with a single-valued differential). For perturbed weights, the branch paragraph now works in a direction chart: the point is p + u d with d in the affine hyperplane l_{j0}(d) = l_{j0}(d*), since the incident weights no longer sum to zero.

## R6. What is taken on trust from Orlik and Terao: mended (by the direct count)

The program now computes chi(U) = sum over all sets S of forms of (-1)^|S| (n - rank S) directly (`euler`, exact modulo the proved prime), and refuses unless its absolute value equals the beta invariant from deletion and contraction. For the four G10 cases it gives -47,200, as the reader found; for F10 -34,940, F5 70, F6 -156. The step from that sum to chi(U) is additivity of the Euler characteristic over the closed intersections. That is the reader's route too, a standard fact of topology, not taken from a source I have read; `PROOF.md`, sections 3 and 9, say so. No identification of beta with |chi(U)| is needed any more.

## R7. The steps called standard, written out: mended

`PROOF.md`, section 4, now writes out:

1. Why Psi on the exceptional divisor has exactly one critical point, and why it is nondegenerate. This is direct linear algebra on the one relation of the circuit, and it replaces the use of Lemmas 4.1 and 4.2 on E.
2. The branch through each point in the direction chart, with the triangular Jacobian.
3. The count. The isolated critical points are finite in number; around each, a ball in U; the Milnor number equals the local degree on the boundary sphere; that degree is unchanged for small t; the M branches stay outside the balls; Lemma 4.2 gives B in all. One fact is cited and not read by me in its source: the local degree of a holomorphic map with an isolated zero equals the dimension of its local algebra (Arnold, Gusein-Zade and Varchenko, volume I).

**Where my argument and the reader's differ** (its `FIRST_FINDINGS.md`, step 5, written before it saw mine):

- **Finiteness.** The reader works without a resolution. At a boundary limit it splits the vanishing forms into direct-sum components, and the critical differential, projected onto each component, gives that component's weight; so each is closed, balanced and dense, and a point circuit allows only one. I use Varchenko's resolution (his Theorem 2.11) and the normal-crossing form of Phi, as in his proof of Lemma 4.1. Both end in the same contradiction, c_p = 0. The reader's route needs no resolution; mine needs his Theorem 2.11, which I have read but not checked line by line.
- **The direction.** The same argument in both (the weights over the form values lie on the relation line); the reader also wrote it out for the Hessian.
- **The branches.** The reader writes the displacement as t times a direction with one incident form fixed. That is the direction chart I now use. The reader also shows that every incoming branch is captured. I do not need that, because only an inequality is used.
- **The count.** The same conservation of the local degree.

## R8. Priority and reach: met in `REPORT_2.md`

`REPORT_2.md` opens with a fresh look (17:30Z to 17:31Z; nothing new since 16:45Z; row 4 updated). It says that I found no matching exclusion allowing any third basis at these parameters, and neither did the reader. It says that neither the whole G10 family nor dimension ten is settled. It calls this a checked candidate, and claims neither novelty nor a specialist's acceptance.

## Also to report

- At 16:53Z, before the mends arrived, I added one line to `REPORT_1.md`: a dated correction of its time (16:55Z written; the record shows 16:47Z). Nothing else in it changed. `MENDS_READING_1.md` asks that `REPORT_1.md` stay untouched, so I have not touched it since. Whether the frozen copy holds it with or without that line, I cannot tell from here.
- Between 16:56Z and 17:15Z, before the mends arrived, I ran six more members of G10. The first checker excluded five of them (a = (20+21i)/29, (-12+35i)/37, (-40-9i)/41, (33-56i)/65, exp(2 pi i/3), exp(2 pi i/12)), and the mended checker gives the same (`outputs/mended_g5.txt` to `mended_b12.txt`). For a = exp(2 pi i/8) the list is incomplete and the checker refuses. These are not part of the frozen package and nobody else has read them. They appear in `REPORT_2.md` as unreviewed only.
- The reader notes that #3424 "already uses this kind of test for affine Fourier pairs". I looked again at my saved copy of #3424 (opened before REPORT_1). It credits Sun (arXiv:2610.12180, section 4 and Corollary 6.2) with "the logarithmic potential Phi_H (Varchenko's master function), critical-algebra identity, Varchenko |chi| framework (requiring an input-dependent weight check per family)". So the method of counting critical points by |chi(U)| is Sun's, and #3424 used it before me. My possible addition is section 4 of `PROOF.md` (dense edges of weight 0 that are circuit points), which the G10 cases need. I have read only part 1 of 16 of Sun's paper, so I cannot say whether Sun already covers such edges. `REPORT_2.md` and the draft board entry say exactly this.
