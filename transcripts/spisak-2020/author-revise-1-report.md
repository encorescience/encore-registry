The round 1 revision of `spisak-2020-01` is finished. Both notebooks pass the full run (49 and 36 minutes), the entry check reports 0 errors, and the conclusions match the new numbers. Nothing is committed.

The 28 claims now stand at 14 reproduced, 4 partially reproduced, 10 not reproduced and 0 blocked. Before, they were 17, 3 and 8.

## Main finding: results from the images are not stable
The executed copy the verifier read had different image results from the record, although the code and ANTs seed were the same. The grid search picked K = 15 on one machine and 200 on the other.

I fixed the processor kernels so that machines should agree, but could not test that on a second type of processor. I also made two registration steps cheaper, to leave time for more seeds. I settled this before seeing the new results, and it changed the numbers of every claim on the images.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2b-internal-validation` | reproduced | partially reproduced | MSE 0.385, r 0.54; values out of tolerance, both p below 0.05 |
| `rpn-21-connections` | reproduced | not reproduced | 25 connections; two other registration seeds give 23 and 22, which would pass |
| `rpn-global-signal` | partially reproduced | not reproduced | no connection of the signal has a weight; the verifier's outcome |
| `supp-table4-bootstrap-weights` | reproduced | not reproduced | 11 connections against 16; the verifier said partially, on a count of 15 |
| `table1-study1-largest-effects` | not reproduced | partially reproduced | both R² at least 0.09; the verifier's outcome, but both other seeds would fail |

I kept `fig3-key-nodes` as partially reproduced, against the verifier's "not reproduced". The new run finds 4 of 7 regions, as do both other seeds, though that is no more than chance gives.

## Added or corrected
- **Registration seeds:** a second notebook, `registration_seeds.ipynb`, applies the criteria under two more seeds. Four claims change outcome and are marked seed sensitive.
- **Internal validation:** I added a permutation test that repeats the hyperparameter search in 100 shuffles.
  - For the images p is about 0.5, so they show no prediction beyond what the search itself finds.
  - For the authors' own series p is 0.079 (MSE) and 0.109 (r). I recorded this as a new finding about the paper.
- **Prediction by modality:** with the authors' series at the paper's hyperparameters, all six correlations fit. The claim stays not reproduced on the images.
- **Other outputs the verifier asked for:**
  - the half-of-variance share for the paper's own four pairs;
  - key regions counted by atlas name;
  - results by study for the pooled claims;
  - the head-motion comparison, which covered four participants, not three as the record had said.
- **Wording:** the conclusions now say that the network failures show sensitivity to preprocessing, not that the paper is wrong.

## Not done
- **Five registration seeds:** I ran three in all. A faulty command of mine hung for an hour, and the full run needed the remaining time.
- **mcflirt and `psych`:** not run, because an entry installs only from a Python lock file. The authors' motion files already come from mcflirt.
- **Nested search on the Methods' full grid:** too slow.
- **Study 2 raw images (OpenNeuro ds002609):** not processed. The archive titles it `RPN-signature_Study2`, so the paper should be listed on it for a later attempt.
- **Questions for a reader:** none added, as the verifier's only note on the claims file (the "MAE" values) affects no outcome. It was already a finding.
