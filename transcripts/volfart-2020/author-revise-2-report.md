**Round 2 revision of `volfart-2020-01`**

The entry passes its checks with 0 errors, and the notebook re-ran cleanly in 64 s. All previously printed results are unchanged; the new run only adds output.

**Outcomes**
- **No outcome changed.** The counts are still 26 reproduced, 4 partially reproduced and 9 blocked. The verifier agreed with all 39.
- **One change is proposed, so round 3 is needed.** For `exp2-roi-noise-equal` I propose `not_reproduced` in place of `partially_reproduced`.
  - The criterion needs no left-right noise difference in all three conditions. Under the adopted reading, all four versions find one in Face Only and Name Only.
  - The verifier said this is "not reproduced" if applied strictly, but kept "partial" as a judgement.
  - The verifier did not have the protocol, which says a claim of absence is not reproduced when the test finds the effect.
  - The notebook now also prints the size of the difference under every reading.

**Corrected or added**
- **Whole-scalp Z-scores:** "Most are higher" is replaced by counts. Of 29 values, 14 or 13 are above the printed level, depending on the bins used, and one is below. The notes now say this limits confidence in the two partial outcomes that rest on these scores.
- **Noise assumption:** the S1 Fig legend is now quoted separately for each experiment. For the Experiment 2 scalp data it does not support the adopted reading, which is carried over from Experiment 1.
- **SEEG notes:** P'2 to P'5 of P3 meet the paper's definition of a "pure" response. The notes now say so and give the passages that would exclude them. That P' is a temporal pole electrode is labelled as my inference from coordinates.
- **Exchanged coordinates (finding 7):** both contacts lie within 0.6 mm of their electrode's line in the files, and the printed positions are 26 to 27 mm off. The exchange is therefore more likely in the paper, though a swap of whole electrodes between the two patients' files is not excluded.
- **Missing outputs:** the notebook now prints:
  - the SEEG header sequence counts
  - the start time of the P6 segment
  - the repeated event lists
  - the sequence order for all 20 participants
  - P7's channel selection
  - the participants behind the high mean of ratios
- **Wording:** I also corrected the two over-broad summary sentences, the README row for the fixation-cross task and the round-1 response on `exp2-task-equal`.

**Not done**
- I left the verifier's own round-1 "Most" sentence as written, because reasons are recorded in its words. The correction is in round 2.
- There is no questions file, because the verifier found no misreading in the claims file.
- The round has no `findings` block, because no finding is rated `critical`.
- How the paper computed its whole-scalp spectrum is still unknown. It stays as a question for the paper's authors.
