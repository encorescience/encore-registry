The round-2 revision of `spisak-2020-01` is finished, and no outcome changed. The verifier agreed with all 28, so they stand at 14 reproduced, 4 partially reproduced and 10 not reproduced. I proposed no changes, so no third round is needed.

All three notebooks passed the clean run (34, 24 and 24 minutes), and the entry check reports 0 errors. Wherever the analysis is the same, this run gave exactly the same numbers as the copy the verifier read.

## Added
- **Registration seeds:** a new notebook, `registration_seeds_2.ipynb`, adds two seeds, which makes the five the protocol asks for. Both seed notebooks now also cover the learning curve, modality bias, noise and drop-out.
- **Seed sensitivity:** three more outcomes are now marked `seed_sensitive`:
  - `fig2b-internal-validation` would be not reproduced under one seed.
  - `fig2a-learning-curve` would be partially reproduced under one seed.
  - `supp-table4-bootstrap-weights` has a count within tolerance under one seed.
- **Minority outcomes:** `rpn-21-connections` is recorded as not reproduced, but the other four seeds would all reproduce it. `table1-study1-largest-effects` is partially reproduced under only two of the five.
- **Search repeated in shuffles:** for the authors' series this now uses 500 shuffles over five seeds, giving p = 0.058 for the error and 0.080 for r.
- **Printed evidence:** the notebook now shows the dataset's README, the two excluded participants, and the absolute errors of all three studies.

## Corrected
- All the unsupported sentences the verifier listed in the notebook and README are fixed. One was plainly wrong: the dataset's README does name the project's web page.
- Finding 2 (wrong sidecar files) is now `minor`, as the verifier rated it. Findings 1, 4, 6 and 9 are reworded.
- Claims about what was decided before results were seen are gone from the notebook, because no output can confirm them. My round-1 reply in the record still has one, and the record now says it cannot be confirmed.
- My summary of the verifier's round-1 reason for `fig2b` now includes the two points it had left out.

## Not done
- **Raw images of Study 2 (`ds002609`):** this would be a new analysis that no later round would review, so I left it to a new attempt. There is still no external test based on images.
- **Methods' full grid inside the shuffles or the nested search:** 100 shuffles alone would take over an hour, above the notebook limit.
- **Brain mask and tissue maps:** they still come from the first seed only.
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.
