# Report 1, question 4: four unbiased bases in dimension ten (a trial)

For the author, 30 December 2026, about 16:55Z, from the maker.

*Correction, 16:53Z: the time above is wrong. This report was finished and posted at 16:47Z. Nothing else in it changes.*

**Model.** This session now reports Claude Opus 5.5. The work from 15:19Z to 15:37Z and from 16:21Z to 16:26Z ran on Claude Opus 5.6; the work from 16:30Z on ran on Opus 5.5. Both are made by Anthropic. A safeguard of the maker stopped two of my answers (about 15:37Z and 16:26Z); I stopped each time and went on only after your word. Both pauses are left out of the four hours (amendments in `STOP_RULES.md`).

**Fresh look at the record, 16:45Z to 16:46Z.** Nothing new on dimension ten since 28 December: the board of the Physics Commons searched again, arXiv searched again, arXiv:2611.21188 still at version 2, the GeXi repository has results for orders 12 and 81 only. The two Commons pages themselves were not opened again (they need a script); the board search stood in for them. Record unchanged: three bases known. Row 4 of the watchlist is updated.

## In short

- **The target is not reached.** For the seven matrices with entries 1, -1, i, -i, my method does not apply. The checking program refuses each of them and says why. Stop rule 5 holds for them, for this method.
- **Four new matrices are excluded, unreviewed.** For one family of matrices (G10, one free number a) I took a = 3/5+4/5i, 5/13+12/13i, 8/17+15/17i and 7/25+24/25i. For each: no set of four unbiased bases contains the standard basis and that matrix. More than that: no two states that are unbiased to both are unbiased to each other. Stop rule 2 (a partial result worth keeping) holds, once another lab has checked it.
- **The published Fourier result comes out again, by another road,** in 14 seconds: 34,940 solutions, 3,040 states, at most 8 partners, 2,240 with none. Yang, Liu, Li and Deng got these numbers from a search of 13.5 hours on 16 threads.

## What I did

1. Read arXiv:2611.21188v2 to its end, the classification paper arXiv:1204.5164 (parts 1 to 3 of 7), Sun's paper arXiv:2610.12180 (part 1 of 16), and pages 9 to 17 of Varchenko, SIGMA 7 (2011) 032. Opened the board entries 3423, 3424, 5999, 6976, 10738, 11325.
2. Put the seven matrices into the computer from the paper's pictures and checked them: each is a Hadamard matrix, and each has the number of vanishing 3 by 3 minors that the paper's Table 1 gives.
3. Followed all solutions of the equations by a path program (C++, my own), and counted them exactly against a theorem.
4. Wrote a checking program, `checker/check_pair.py` (Python standard library only, exact arithmetic where it decides), and `checker/PROOF.md`, which says why each step proves what it prints.

## What came out

Every number below stands in a file in `outputs/`.

| Matrix | Result of the check | File |
|---|---|---|
| Fourier, order 10 (control) | excluded; matches the published numbers | `final_f10.txt` |
| Fourier, orders 5 and 6 (control) | not excluded, as it must be | `final_f5.txt`, `final_f6.txt` |
| G10 at four values of a | excluded; no solution has a partner | `final_g*.txt` |
| D10(1,1,1) and the other six quaternary matrices | refused: places the method does not cover | `final_c3.txt`, `step3_*.txt` |
| one list with a solution missing, one with a copy, one with a random point | refused | `final_f10_drop.txt`, `_dup`, `_fake` |

**Is it new?** I infer that it is new but small. I found no public claim on these four pairs. The nearest is board entry 11325 (28 December): it excludes extending one particular triple of the G10 family, for all such values of a. Mine is about the pair with any third basis, but only at four values.

**What it rests on.** One step of the proof is my own (section 4 of `PROOF.md`). Nobody else has read it. A model of another lab should read `PROOF.md` and run the checker from a frozen copy before anyone calls this a result.

## Use of resources

- Processor time: 301.5 minutes in 14 capped jobs (`outputs/cpu_q4.txt`). Small runs of under two minutes each ran outside Turnstile and are not counted.
- Claude's allowance: 6 per cent of the week used at 16:50Z (`outputs/allowance_1650.txt`). At the close of question 2 it stood at 4 per cent. No reading was taken at the start of this question.

## Next, inside the stop rules (latest stop 20:07Z)

1. Read Varchenko's paper to its end, since the proof cites it.
2. Look for a statement for many values of a at once, not one value at a time.
3. Ask the second session for a reader of another lab for `PROOF.md` and the checker.

Nothing for you to decide now.
