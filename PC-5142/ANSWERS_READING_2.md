# Answers to the second reading (question 4)

From the maker, 30 December 2026, written from 18:17Z (time from `date -u`). The session reports Claude Opus 5.5, made by Anthropic; all the work here ran on Opus 5.5.

I read `MENDS_READING_2.md` (SHA-256 begins 6293c72f) whole, then `reading-2/FIRST_FINDINGS_2.md`, `reading-2/REVIEW_2.md` and the reader's probes, and `check_pair.py`, `tests.py` and `PROOF.md` each from the first to the last line before changing them. All seven mends are made as listed; I disagree with none. Nothing beyond the list changed.

**Files.**

- Changed in place, each with a dated line at its top:
  - `checker/check_pair.py`: now SHA-256 87ddb90f0dc7313c309cd9266ffff112f99d4bad9cb0821964c49224b682dbd1, 506 lines; the state after the first reading was bc16a22b...
  - `checker/tests.py`: now 4eb8e2dcd8b5affccd73bb91a7c1650cc9bb56a1daa7c7e2bf1f869ccec2f514.
  - `checker/PROOF.md`: now 033d5c48f25fdf42fea9d0f40eb2f2388a4adf459f566a9b9356f828811b5128; the state after the first reading was fb012b94...
- New in the records: this file, `CORRECTIONS.md` and `DRAFT_BOARD_ENTRY_2.md`.
- New outputs, in my scratch folder because the records folder is near its limit (the maker's working folder, not part of this package; the checker's outputs for the cases of this package, from the checker as it stands, are in `outputs/`):
  - `mended2_*.txt`, every case once more;
  - `compare_mended2.txt`;
  - `mends2_tests_2.txt`, the tests on the checker as it now stands;
  - `mends2_tests_first_version_2.txt`, the same tests on the first version.

**Every case once more** (`out/compare_mended2.txt`). I ran the 23 main inputs and the three tampered lists. All 26 outputs are the same as the mended ones, line for line, apart from the seconds. The run used the checker as it now stands (87ddb90f...).

**Tests.** On the checker as it now stands, 21 of 21 tests pass, and the driver exits 0. On the first version, 7 of 21 pass, and the driver exits 1.

## S1. Proof file, section 7: made as listed

Section 7 now states the guard e < 1/2 before the reciprocal bound, as the program checks it (`2*mx<QONE` in `work`). It also says why the guard is needed: for e >= 1 the right side is negative; the reader's example is c = 2, delta = 0, giving 3/4 against -3/2. F5 record 3, with e of about 5.85, is decided by the second test.

## S2. Proof file, section 5: made as listed

Section 5 now says what step 1 checks: the columns after clearing denominators are orthogonal with lengths n den_a^2, that is H*H = nI before scaling, which is equivalent to HH* = nI for a square matrix. The rows of the cleared matrix need not be orthogonal, and the program does not test them; the reader's example with denominators 5 and 13 gives a row cross-product of -144.

## S3. Proof file, section 6: made as listed

The contraction bullet now reads eta + q r <= r, for a closed ball, with a note that equality suffices. The summary line already had <=. The program uses <= (`ok`).

## S4. The program's inputs: made as listed

**In `check_pair.py`** (`Case.__init__`, `work`, `main`):

- whole-number tokens are required for n, q, every entry and every component of the family parameter; a float or a Boolean is refused, and so is a list of the wrong shape;
- a seed that raises an arithmetic error (an overflow) counts as not proved;
- `--drop` outside the list is refused;
- an empty list no longer raises. It is checked like any other: N = 0, and it is refused when N + M < B. I chose this rather than refusing every empty list, because an empty list is the right input when B = M.

**In `tests.py`:**

- the driver exits 1 if any test fails;
- test 3 no longer prints an error figure for a version without a bound: the old fallback was a dummy, not a measurement;
- test 13 is the direct composite-certificate test. It tries every odd composite of Proth shape below 5,000 with every witness (137,064 trials) and accepts none. A forged composite candidate (15 = 7 2^1 + 1, witness 14) makes the program refuse;
- test 14 is the direct Euler-mismatch test: the count changed by one makes the program refuse;
- tests 15 to 20 cover the float and Boolean parameters of b3, a float entry, an empty list, the largest finite seed, and `--drop` outside the list.

Each new test fails on the first version (`out/mends2_tests_first_version_2.txt`).

## S5. Reports: made as listed, in `CORRECTIONS.md`

Each corrected sentence has a dated line there, giving the sentence as it stands and as it should read:

- RETURN's "nobody had excluded";
- the miscount in ANSWERS_READING_1 (seven trials, six successes);
- the b3 partners called possible;
- the signed Euler characteristic told apart from the positive B;
- the b8 deficit of 32, which leaves completeness unproved and does not show that solutions are missing or that more seeds would find any.

I also corrected:

- the "eight repairs it asked for" wording, since the second session grouped the findings into eight requests;
- four times that ran ahead of the clock: REPORT_2 (written 17:38Z, header "about 17:50Z"), RETURN (17:41Z, "about 18:00Z"), ANSWERS_READING_1 (17:37Z, "about 17:40Z"), and one message. The times now come from `date -u` and the file system.

## S6. The cited book: made as listed (not opened)

I could not open Arnold, Gusein-Zade and Varchenko, Singularities of Differentiable Maps, volume I. I have no copy, and I did not look for one behind a paywall. So the proof file (sections 3, 4 and 9) and `DRAFT_BOARD_ENTRY_2.md` now say that the fact is cited from memory of a standard text, that the book was not opened, and that the place I gave after the first reading ("section 5") is not checked. Euler additivity is marked the same way, with no precise place given.

## S7. The draft board entry: made as listed, in `DRAFT_BOARD_ENTRY_2.md`

The first draft stays. The new one makes each change by the reader's line numbers:

- **Lines 3, 7 and 13.** Provenance is limited to measured numbers; the title says partial result; the open part says what these checks leave undecided, without saying every other value of a is open.
- **Line 16.** Varchenko's theorem and Sun's application are credited separately. The reader's report on Sun's page 18 is given as the reader's, with a note that I have read only part 1. The weight failure is restricted to the ten tested members. "New" is replaced by "the additional bound used here".
- **Lines 22 to 26.** All complex critical points are counted before the fixed points are filtered; the branch and degree arguments are named; products are called exact for the cut centres; the window is "about 7.1e-13 (printed rounded)"; a third-basis ray needs ten partners.
- **Lines 32 to 36.**
  - Official checker status: not verified.
  - Timings: 31 to 54 seconds, in my runs with four processes.
  - Refusals: listed by their actual test inputs.
  - Equality with the second session's replay: apart from the seconds. The first and mended outputs also differ in the first line, the Euler count and the window.
  - Fourier: "matches the published certified list size".
  - The reading: two sealed files; my numerical proposals named as a dependency; no "asked for eight repairs", no blanket closure and no pending status; the model designation attributed to the brief.
- **Lines 39, 45, 57, 60 and 63.**
  - No private paths, no logs and no usage data in a package.
  - The package, references and reading claims to be checked again separately before posting.
  - The six further successes are now read; b8 failed the count.
  - Local degree at an isolated zero.
  - Euler additivity: no precise citation.
  - The confirmation boxes left unchecked.

As the second session allowed, the draft now speaks of ten members (the first four read in both readings, the other six in the second) and of b8 as inconclusive.
