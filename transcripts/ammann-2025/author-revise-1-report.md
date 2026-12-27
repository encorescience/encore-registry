The verifier agreed with all 30 outcomes in round 1, and none has changed: 12 reproduced, 3 partially reproduced and 15 blocked. The entry was re-run and passes with 0 errors. The conclusions match the new outputs, and nothing is committed.

**One result is more fragile than round 1 showed.** The partial outcome of `supp-icf-sst12-correlation` depends on one recording, PD41's more-affected side, where the target hand is least clear. The claim would become not reproduced in any of these cases:

| Change | Patients' BF-0 (r, tau) | Controls' BF-0 (tau) |
|---|---|---|
| None (as used) | 12.2, 6.0 | 0.45 |
| Other hand read as the target | 1.68, 1.73 | not affected |
| PD41 left out | 3.52, 2.87 | not affected |
| Test state 1 only | 4.95, 4.32 | 1.24 |
| Medians over trials | 3.37, 2.36 | 0.45 |

I kept the original choice of hand. It has the larger response, and it is the opposite of the hand PD41's other recording shows clearly. No other claim's outcome depends on this recording. The conclusion and the record's notes state all of this; the summary and README give only the PD41 dependence.

**Added at the verifier's request**
- **Per-subject table:** all measures for the 80 subjects, with SICF at each interval.
- **PD41:** every affected result with the other hand and without the subject.
- **Code prefixes:** PD has 33 patients, SMACR 8 and STN 4, so no prefix marks the 20 levodopa-naive patients.
- **SICF:** mean waveforms, and further checks by hemisphere, pooling, log ratio and without the largest control.

**Corrected**
- The text no longer says the artifacts name the states in every recording. The SICF order shows in 155 of 160, and the other five are listed.
- The circular argument for the subject matching is removed.
- The small unexplained differences in SICI are now in the summary.

**Question for a reader:** `questions/ammann-2025.yaml` asks whether `supp-pd-not-moderator-facilitation` should require age, since Data S1 does not say those models included it. The claim stays blocked as written.

**Not resolved**
- The SICF mismatch in controls (r = 0.20 against -0.01 printed) is still unexplained. It remains a question for the paper's authors.
- The small differences in SICI (134.9% against 137.7% for the outlier) are stated but not explained.

Round 1 is recorded under `verifications`. No finding is rated critical, so round 2 has none to review.
