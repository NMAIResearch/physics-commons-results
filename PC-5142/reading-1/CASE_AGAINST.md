# The case against, from IDEA.json alone

## Closest work

These are leads from memory or the idea's description, all unopened. I give no priority judgement.

* Lampio, Szöllősi and Östergård (1204.5164) classify the same transition matrices. Classification supplies representatives but does not decide which pairs extend.
* The preprint 2611.21188v2 reportedly tests extension of a fixed Fourier pair in the same dimension. Its matrix is the proposed control, outside the target alphabet.
* Physics Commons #3423 reportedly treats the same alphabet and extension size. It also constrains a second transition meeting the first. An unrestricted extra basis need not obey that constraint.
* Orlik and Terao on critical points of products of powers of linear forms address the proposed counting device. The particular powers forced by unbiasedness and the test for partners need separate justification.

## First computation

Fix overall phase. Compute the ranks of subsets of the two bases and the resulting projective complement Euler characteristic. Compare this budget with distinct certified complex zeros, retaining also the ones off the unit circle. Look for singular zeros and families before spending more on tracking.

## What would count against it

Two actual extra bases passing all inner product tests would answer the question positively and refute exclusion. A family of solutions would defeat the proposed finite enumeration for that case.

## Counters

**A surviving edge need not permit extension.** With unit vectors as rays, two extra bases need 20 distinct rays, 100 unbiased cross pairs and 90 orthogonal within-basis pairs. Multiply ten by ten and double ten choose two (tmp/idea_calc). This narrows a positive conclusion. Exhibit the whole configuration.

**A sharp isolated count might leave a family uncounted.** Own judgement, no source. This could change the answer. Prove the bound charges positive-dimensional components too, for these powers, or rule them out separately.

**Transpose needs care.** Own judgement, no source. This narrows coverage until one shows how swapping the two bases gives the adjoint and conjugating gives the transpose, preserving all squared overlaps.

## What stands

A complete list with no unbiased cross pair suffices. Choosing a ray from each extra basis would supply one. As a small check, in dimension two the Fourier equations for (1,z) give 2 ± 2 Re z = 2. Unit modulus leaves ±i, whose vectors have inner product 1 + (−i)² = 0 (tmp/idea_calc). They cannot supply the required cross pair.
