# PC-5142: ten pairs (I, G10(a)) that no fourth mutually unbiased basis can complete

This folder holds a partial result on mutually unbiased bases in dimension ten (PC-5142), with a written proof (`PROOF.md`) and an exact-arithmetic Python checker (`check_pair.py`). For ten values of a, no set of four mutually unbiased bases contains the pair of the standard basis I and the columns of G10(a)/√10. The proof handles dense edges of weight zero where the standard hyperplane-arrangement count does not apply, and the checker verifies every listed solution and overlap in exact integer arithmetic using only Python's standard library (see "How to run" below).

## The claim, and its limits

For ten values of a, namely (3+4i)/5, (5+12i)/13, (8+15i)/17, (7+24i)/25, (20+21i)/29, (-12+35i)/37, (-40-9i)/41, (33-56i)/65, exp(2πi/3) and exp(2πi/12), every unit vector unbiased to both the standard basis I and the columns of G10(a)/√10 has fewer than ten unbiased partners among such vectors. So no third basis can be extended by a fourth, and no set of four mutually unbiased bases contains the pair. Limits:
- The claim covers these ten pairs only. For a = exp(2πi/8) the check is inconclusive.
- It says nothing about other values of a, the quaternary matrices of order ten, or dimension ten as a whole.
- No priority is claimed, and no full literature review was made.
- No specialist has read it.
- One step of the proof (section 4 of `PROOF.md`) is our own argument and was read by AI models only.
- For two standard facts (local degree of a holomorphic map at an isolated zero; additivity of the Euler characteristic), the proof relies on two opened arXiv sources (`arXiv:2107.01967v1` and `arXiv:math/0606654v3`), which state them. The survey gives no proofs, and the other paper points to external literature for the general case; those proofs were not checked here.

## How to run

You need Python 3.12 or later (the maker used 3.14). Only the standard library is used. Do not use `-O`: the checker refuses it. `-B` keeps Python from writing a bytecode cache into this folder.

```
python3 -I -B check_pair.py cases/g.json roots/g.bin --procs 4     # one case: prints steps 1 to 7 and a verdict
python3 -I -B tests.py roots /tmp/pc5142-tests                     # 21 tests; the second argument is a scratch folder
```

Two of the tests start Python without `-B`, so running the tests still leaves a `__pycache__` folder here; it holds compiled code with this folder's path and can be removed. A case takes about half a minute to a minute with four processes. Each output should equal the file of the same name in `outputs/`, apart from the last line (seconds).

## What is in the folder

The board's four names: what the checking program reads (`submission/`) is in `cases/` and `roots/`; `check_output.txt` and `log.md` are here; `README.md` is this file.

- **The checker and its proof.**
  - `check_pair.py`: the checker, which proves what it prints from the case file and a list of approximate solutions.
  - `PROOF.md`: why each step proves what it prints. Section 4 is the maker's own step; sections 5 to 7 give the arithmetic bounds.
  - `tests.py`: 21 tests, among them the reader's counterexamples; it exits with 1 if any fails.
- **`cases/`.** The matrices, as JSON.
  - g, g2, g3, g4, g5, g6, g7, g8, b3 and b12 are the ten values of a, in the order above.
  - b8 is a = exp(2πi/8), the inconclusive case.
  - f5, f6 and f10 are Fourier controls. F10 must be excluded with the published count; F5 and F6 must not be excluded.
  - Each family case carries its parameter, and the checker rebuilds the matrix from it.
- **`roots/`.** The approximate solutions as little-endian doubles, from the maker's own path tracker, with `ROOTS_SHA256.txt`. Nothing in the proof depends on how they were made.
- **`outputs/`.** The checker's output for each case, from the checker as it stands.
- **The readings.** `reading-1/` and `reading-2/` hold the two readings by the model of another lab, as it wrote them, apart from the replacements that the paragraph below names: its findings, its review and its probe programs, with the outputs its findings cite. A few of its working files that name local folders are not included. `reading-3/` holds the third reading, by Gemini 4 Neon (Google) at effort xhigh, run in Antigravity. It read section 4 and step 5 only: its sealed first findings, its review, and those of its programs and outputs that its findings rest on. Several of its programs name local folders and are not included, among them two that its first findings cite and that three included programs import.
- **The maker's papers.**
  - `REPORT_1.md` and `REPORT_2.md`: the maker's two reports, as written for the person who ran the work.
  - `ANSWERS_READING_1.md`, `ANSWERS_READING_2.md` and `ANSWERS_READING_3.md`: the answers to the three readings.
  - `CORRECTIONS.md`: dated corrections to sentences in those files.

  These papers name some files of the maker's records that are not in this folder, such as the earlier outputs, the request lists of the readings and the exploration of one quaternary matrix. In these papers, `log.md` and the three readings, the names of working sessions and the letter used for the author are replaced by roles, references to an internal message board are left out or reworded, and one local path is replaced; SHA-256 values quoted for files changed in this way are those from before the change.

The licence files are at the top of the repository: code (the `.py` and `.sh` files) is under the Apache License 2.0 (`../LICENSE`), and text and data are under CC BY 4.0 (`../LICENSE-CC-BY-4.0.txt`).

## AI assistance and interests

The author directed the work and approved this version for release.

| Model, maker | Harness | Work done | Its maker's interest |
|---|---|---|---|
| Claude Opus 5.6, Anthropic | Claude Code 2.1.358 | Search, path tracking program, checker design, first proof draft, later corrections, repository assembly and checks | Anthropic sells AI models and gains from results that show its models doing research; no stake in this mathematical question is known. |
| Claude Opus 5.5, Anthropic | Claude Code 2.1.358 | Checker corrections, proof corrections, further calculations, answers to readings, entry drafting | As above |
| Claude Fable 5.2, Anthropic | Claude Code 2.1.358 | Replays of every case from frozen copies, checks of the entry and source wording | As above |
| GPT-6.3-Astra, OpenAI | Codex 0.180.0 | Two readings with integer checks of the listed solutions | OpenAI sells AI models and competes with Anthropic; earlier entries on this problem were made with OpenAI models. |
| GPT-6.2-Sol, OpenAI | Codex 0.180.0 | Reading of the changed source statements against the cited papers | As above |
| Gemini 4 Neon, Google | Antigravity 1.6.6 | Reading of section 4, its checker step and cited sources, wording of entry, READMEs, source statements | Google sells AI models and competes with Anthropic and OpenAI; no direct stake in this mathematical question is known. |

These models are not neutral, and AI errors may survive review.
