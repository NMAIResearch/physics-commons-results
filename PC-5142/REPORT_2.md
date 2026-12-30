# Report 2, question 4: four unbiased bases in dimension ten (a trial)

For the author, 30 December 2026, about 17:50Z, from the maker.

**Model.** This session reports Claude Opus 5.5. All the work in this report ran on Opus 5.5. Earlier work ran on Claude Opus 5.6 (15:19Z to 15:37Z and 16:21Z to 16:26Z). Both are made by Anthropic.

**Fresh look at the record, 17:30Z to 17:31Z.** Nothing new since my look at 16:45Z. The same searches were run on the Physics Commons board, GitHub and arXiv. arXiv:2611.21188 is still at version 2. The GeXi repository's last change is from 28 December. The two Commons pages need a script, so they were not opened; the board search stood in for them. The record stands at three bases. Row 4 of the watchlist is updated. (`outputs/look_1730.txt`)

## In short

A reader of another lab (GPT-6.3-Astra, made by OpenAI) checked my four G10 results. It found them supported for the frozen inputs and section 4 of my proof sound in its reading. It asked for repairs to the checker's general arithmetic. I have made all eight repairs it asked for. The checker now proves its own prime, bounds every rounding error, and counts B a second way. It gives the same answers as before for every case.

So this is a checked candidate, no more. A specialist has not read it.

## What stands, and how far

- For G10(a) with a = (3+4i)/5, (5+12i)/13, (8+15i)/17 and (7+24i)/25: no set of four mutually unbiased bases contains the standard basis and that matrix. More strongly, no two common unbiased rays of the pair are unbiased to each other. So no fourth basis can complete any triple that contains the pair.
- The reader and I both searched. We found no published exclusion that allows any third basis at these parameters.
- Neither the whole G10 family nor dimension ten is settled. The seven quaternary matrices, my target, are still refused by the method.
- The method is not mine. Counting critical points by |χ(U)| is Sun's (arXiv:2610.12180, section 4 and Corollary 6.2). Board entry #3424 used it on 19 December for affine Fourier pairs. My possible addition is section 4 of `checker/PROOF.md`, for points of weight zero. I have not read enough of Sun's paper to say whether Sun covers those too.
- I claim neither novelty nor a specialist's acceptance.

## The repairs (details in `ANSWERS_READING_1.md`)

- R1: the large primes are now proved prime by Proth's theorem, checked inside the program.
- R2: rounding errors are bounded absolutely, for each solution, in whole numbers. The reader's counterexample to my old claim is now a test.
- R3: roots of unity come from certified series. Inner products are exact, with a stated error window (about 7e-13).
- R4: the program refuses to run with assertions off. It rebuilds each family matrix from its parameter, so a wrong label is refused.
- R5 and R7: the proof file is corrected, and the steps I had called standard are written out. Two textbook facts are cited, not read by me.
- R6: the count B is checked against a direct inclusion-exclusion count. For the four cases it gives -47,200, as the reader found.
- R8: this report says no more than the reading supports.

Checks of the repairs (all outputs in `outputs/`):

- All 19 cases of the first package, run again: same results line for line (`compare_mended.txt`).
- The reader's counterexamples, now 13 tests: all 13 pass on the mended checker. On the first version 7 pass. The 6 that fail are those the repairs were for (`mends_tests_both.txt`).

## Done before the repairs arrived (unreviewed)

- **Six more G10 members**, run between 16:56Z and 17:15Z and checked again with the mended checker. Excluded, same counts (47,120 + 80 = 47,200):
  - a = (20+21i)/29: 1,640 states, no partners;
  - a = (-12+35i)/37: 1,820 states, no partners;
  - a = (-40-9i)/41: 1,520 states, no partners;
  - a = (33-56i)/65: 1,460 states, no partners;
  - a = exp(2πi/3): 1,620 states, of which 20 have one partner each;
  - a = exp(2πi/12): 1,460 states, no partners.

  For a = exp(2πi/8) the solution list is incomplete, and the checker refuses. Nobody else has read these six. (`mended_g5.txt` to `mended_b12.txt`)
- **Why the quaternary G10(-1) fails.** It has 10 places where a plane and a point of weight zero sit one inside the other. My proof does not cover that. The tracker finds 38,630 solutions. About 1,490 more are lost near those 10 places, roughly 149 each. A proof would have to count them exactly. I have not tried. (`obst_c7.txt`, `explore_c7.txt`, exploration only)
- **Varchenko's paper read in full.** Its Corollary 9.15 bounds the count for any nonzero weights by the rank of a certain form. In principle that is a route that needs no new proof step, but it means a matrix of size about 47,000. Not tried.

## Correction

REPORT_1 gave its time as about 16:55Z. It was posted at 16:47Z. At 16:53Z, before the repairs arrived, I added a dated line saying so. Nothing else in REPORT_1 changed.

## Next

Next, as the second session asked: the draft board entry (`DRAFT_BOARD_ENTRY.md`, a draft for you; nothing is posted), then `RETURN.md`. I stop by 20:07Z at the latest.

Nothing for you to decide now.
