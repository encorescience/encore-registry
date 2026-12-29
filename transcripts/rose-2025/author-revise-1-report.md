The round-1 revision of `rose-2025-01` is finished: **no outcome changed**, and the verifier agreed with all 27. They stay at 2 reproduced, 9 partially reproduced and 16 blocked (`data_missing`). The full re-run passed with 0 errors in about 10 minutes, and the conclusions match its numbers.

**Corrected**
- **Network check (my error, not in the report):** the README said the rewritten network had been compared with the original utime 1.1.7 class. It left out that the published weights don't load into that class as it is. One layer has 6 filters in the weights and 3 in the class, which fits the paper's fine-tuning from a five-stage human model. The README, notebook, helper and deviations now say so.
- **Relabeling helper:** it now follows the authors' script when a recording both starts and ends with an artifact. No laboratory 3 recording does, so no number changes.
- **Wording:**
  - The two "reproduced" outcomes are now described as no evidence about held-out mice, and `tables4` as weak evidence.
  - The theta claim supports "little difference", not "no difference".
  - The random sets of 11 mice are presented as a sensitivity check only.

**Added**
- **Original network:** on one full recording, with that layer widened, it gives the same stage as the rewrite in all 3,597 epochs for both models.
- **Preprocessing order:** the notebook prints the order `psg_utils` uses, and adds the variants the verifier asked for under it:
  - `figs1c` passes on all three values, even with any one recording left out.
  - `figs1a` passes only without the poor recordings, or without either recording of sub-045.
- **Theta:** the interval for the paired difference is about 0.002 to 0.020, which excludes zero. With the `psg_utils` order it includes zero.
- **Missing table:** the dataset's scripts name a table linking subjects to their original directories, but it was not deposited. This is now in finding 2.
- **Question for a reader:** `questions/rose-2025.yaml` asks whether the claims file should allow the `psg_utils` order. If it did, `figs1c` would become reproduced.
- **Attempt record:** round 1 is under `verifications`, with the verifier's reason and my response for each claim.

**Not done**
- **Effect of the training mice:** I could not measure how much they inflate the results, because nothing public identifies the held-out mice of cohort F. The record asks the authors.
- **Network comparison:** it covers one recording, not all 53.
- **Critical findings:** no finding is rated critical, so there was nothing to record there.

I did not commit or push anything.
