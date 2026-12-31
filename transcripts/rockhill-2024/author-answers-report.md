The reader's answer changed no outcome. The claims file stands as it was, and all 28 claims have the same outcome as before.

I re-ran the full entry. The run and the entry's checks pass with 0 errors, and the handover is built in `executed/rockhill-2024/handover/`. Nothing is committed or pushed, and I did not verify my own work.

## The question and its answer

**Question (`fig3-significant-contact-counts`):** should the start of a sound count as time zero for spoken numbers and beeps, either as a separate reading or as the adopted one?

**Answer:** no. The Results place 0 s at the end of the sound for beeps, and the paper's code does so for both formats. The start of the sound stays a variant and decides no outcome.

**What it changed in the entry:**
- The notebook, README, helper module and record now say that the end of the sound is confirmed, and why.
- The notes of each affected claim say what the answer changed.
- The question to the paper's authors now asks whether the published figures were made with time zero at the end of the sound.

## Affected claims

| Claim | Earlier outcome | Outcome now | Variant: from the sound's start |
|---|---|---|---|
| `fig3-significant-contact-counts` | not reproduced | not reproduced | partial |
| `results-all-four-formats-74` | not reproduced | not reproduced | not reproduced |
| `fig5a-beeps-temporal-parietal` | reproduced | reproduced | reproduced |
| `fig5a-6a-left-putamen-best-subcortical` | not reproduced | not reproduced | reproduced |
| `fig6a-putamen-similar-to-superior-temporal` | not reproduced | not reproduced | not reproduced |
| `fig5b-beeps-top-three-contacts` | not reproduced | not reproduced | reproduced, among tied contacts |
| `fig5b-beeps-spectral-features` | partial | partial | partial (new) |
| `fig6a-spoken-superior-temporal-best` | partial | partial | partial |
| `fig6b-spoken-top-three-contacts` | reproduced | reproduced | reproduced (new) |
| `fig6b-spoken-spectral-features` | reproduced | reproduced | reproduced (new) |
| `fig9-auditory-high-frequency-increases` | reproduced | reproduced | reproduced (new) |
| `fig9-theta-beta-direction` | not reproduced | not reproduced | partial (new) |

## Two things for the verifier

- **A mistake in my earlier record, now fixed.** It said the variant was shown for all 12 of these claims, but the notebook did not show it for the five marked "new". It now does. For `fig9-theta-beta-direction`, spoken numbers timed from the sound's start show the paper's order of beta changes, an increase and then a decrease. From the end of the sound they do not.
- **Small shifts in the numbers.** Compared with the earlier run, one more trial is rejected in sub-79 and counts per format move by at most 2 contacts.
  - For example, Arabic numerals went from 345 to 346, dots from 212 to 214, and beeps from 272 to 271.
  - Today's two full runs gave identical results, so I think the cause is rounding on a different machine, but I did not confirm that.
  - The text and record use the new values and say that accuracies near the threshold are sensitive to this.
