The round 1 revision is finished: no outcome changed, and the verifier had agreed with all 26. The entry was re-run from a clean environment (12 minutes, passed), its checks report 0 errors, and the conclusions match the new numbers. Nothing is committed.

## Outcomes
The counts are still 8 reproduced, 4 partially reproduced and 14 not reproduced. What changed is which outcomes are marked as resting on an assumption:
- **Now marked:** `fig1-htb-hf-theta-right-posterior` and `fig1-htb-hf-alpha-frontal`. A few variants with 2 s EEG power now give a different answer.
- **No longer marked:** `figs4a-far-vs-preictal-limited`, because every reading now agrees.

## Corrected
- **Dropped sample (problem 7):** the first brain-to-heart value, lost by a slip in the port, is back.
- **Lag window (problem 8):** it was half the length that MATLAB's documentation implies. It is now full length, and the old length is kept as a variant. The new power code matches a brute-force calculation.

## Added
- **Smoothing (problem 1):** shorter smoothing of the heart rate power alone gives no heart-to-brain effect in 10-min windows. A few channels appear only when it is combined with 2 s EEG power.
- **EEG amplitude (problem 3):** it does not explain the brain-to-HF effect. The effect stays at all 29 channels in every band once the EEG level is removed, and comes mainly from a heartbeat measure that all channels share.
- **Power computed on whole recordings:** this would reproduce three more Figure 3 claims and lose one (`fig3-hf-theta-recovery`). It would also make `fig1-bth-hf-central` fully reproduced. I did not adopt it, because the paper's Methods cut the windows first; it is now a question to the authors.
- **Seizure times (problem 9):** moving 20 seizures by 20 s changes only `fig3-theta-hf-time-course`, in four of six combinations.
- **ECG traces:** the two worst windows are shown with the detected beats.
- **Wording (problems 2 and 4):** the text now says which outcomes hold for the 2019 code only, and that `fig3-hf-theta-recovery` is weak evidence.

## Not done
- **MATLAB reference output:** I could not run MATLAB here.
- **The paper's exact seizures:** the paper does not list its 38, 28 and 25 events, so the seizure set stays as it was (problem 5).
- **Independence of seizures (problem 6):** unchanged; the variant with one value per subject was already there.
- **Questions for a reader:** none added, since the verifier found no misreading in the claims file.
- **Critical findings:** the record has none for round 2 to review.
