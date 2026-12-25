The round-2 revision of `nossenson-2016-01` is finished: 15 claims are now reproduced, 4 partially and 6 not, with none blocked. Before, it was 16, 6 and 3. The clean run passed in 50 minutes, the entry check gives 0 errors, and the conclusions were written from numbers identical to that run's output. Nothing is committed.

## What was wrong
The verifier was right that the text and the outputs came from different runs. The likelihood has many local maxima, and which one a search reached depended on rounding, which differs between processors.
- **Fits:** each main fit is now the best of twelve starts instead of two.
- **Repeatability:** the arithmetic is pinned to one instruction set. The main fits repeated exactly here, but I could not test a second machine.

## Outcomes that changed
All three were the verifier's disagreements, and I adopted its outcome each time.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig9b-model-better-after-removal` | reproduced | not reproduced | It holds at the best of the twelve fits. Added restarts found fits 119 to 222 higher in log likelihood, and four of the five, including the highest, reverse it. |
| `model-better-in-19-of-20` | partially | not reproduced | The best count is 11 of 20, and 10 without file 5, which fails at its highest-likelihood fit. |
| `gap-large-only-at-low-false-alarm` | partially | not reproduced | It holds in 10 or 12 of 20 recordings where 19 are needed, and the criterion has no partial outcome. |

The other 22 outcomes stand, and I proposed no changes, so no third round is needed. `fig7-energy-near-optimal-from-one-percent` stays partially reproduced: it is now just inside the limit over the whole recording (0.04399 against 0.044) and just outside after the first 10 stimuli (0.04415).

## Added or corrected
- **New output:** a table of every file 5 fit with its result, counts at each recording's second-best fit, and the authors' code lines behind finding 12.
- **Text:** conclusions, summary, README, notes and measured values now match the outputs. The dropped round-1 sentences are restored, and round-1 responses with outdated numbers are corrected.
- **Findings:** finding 2 is now `minor`, as the verifier suggested. A new finding 17 asks the authors how they ran the likelihood search and what parameters they got.

## Not done
- **Highest maximum not proven:** in files 2, 6, 8 and 19 the run the verifier read had reached fits 4 to 235 higher than now. The record says so. File 1's search also stopped at its step limit.
- **Code's gains on files 10 to 12:** still left out to stay under 60 minutes, so what those gains would give for the gap claim remains conditional.
- **Reader questions:** none added, because the verifier found no misreading that changes an outcome.
