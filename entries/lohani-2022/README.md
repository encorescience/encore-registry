# Lohani, Moberly et al. (2022) from dandiset 001172

Tests the findings of [Lohani, Moberly et al. (2022)](https://doi.org/10.1038/s41593-022-01202-6) that can
be tested on [DANDI:001172](https://dandiarchive.org/dandiset/001172/draft) (draft, last modified
2026-12-04), which holds wide-field imaging of acetylcholine (ACh3.0) and calcium (jRCaMP1b) across the
neocortex of 4 mice, with wheel speed, face movement and pupil size.

| Claim | Outcome |
|---|---|
| Allen parcels can be laid on the pixels | Partially reproduced (assumption) |
| R2 differs across areas | Reproduced |
| Inverted gradients | Reproduced |
| Face predicts ACh best | Reproduced |
| Face predicts calcium best | Reproduced |
| Transients at face onset | Partially reproduced |
| Transients at locomotion onset | Partially reproduced |
| ACh transients the same for both onsets | Reproduced |
| Calcium transients largest at locomotion | Partially reproduced |
| Gradient of transients for ACh only | Reproduced |
| Face movement raises ACh | Partially reproduced (assumption) |
| Locomotion adds nothing for ACh | Reproduced |
| Face movement and locomotion raise calcium | Not reproduced (assumption) |
| Gradients of sustained differences | Partially reproduced |
| ACh higher in frontal-motor than visual areas | Partially reproduced (assumption) |
| ACh correlations up with face | Not reproduced (assumption) |
| ACh correlations down with locomotion | Reproduced |
| Calcium correlations up with face | Reproduced |
| Calcium correlations down in posterior areas | Reproduced |
| ACh and calcium coupling up with face | Partially reproduced (assumption) |
| Coupling down in frontal cortex with locomotion | Not reproduced |
| Spatial regression removes blood signals better | Partially reproduced (assumption) |
| ECoG, drugs, sensor validation, cholinergic axons (4 claims) | Blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most outcomes marked as assumptions depend on a choice that the paper leaves open or that changed with the
data. The first in the table is different. The claims file asks that the paper's brain mask match every movie,
and one movie of 32 fails, because it has no data in part of right auditory cortex. The rule was relaxed after
this was seen, to the pixels of a session's two movies together. Read strictly, that outcome would be not reproduced.

For the other claims the main choice is the session grabAM07 11262019. The claims file leaves it out because it had no
air-puff table. The draft now has one and the paper used the session, so it is included, and every claim
that uses it is also shown without it (the parcel link and the blood signal claim are decided on other sessions).
Without it four outcomes would differ. The three marked claims on ACh (face movement raises ACh, ACh higher in
frontal-motor areas, ACh correlations up with face) would be reproduced, and the one on calcium partially
reproduced. The second choice is the quiet period after the last run, which is left out because only
then do the epochs match the paper's Supplemental Table 1; the published script keeps it.

With 4 mice, one of them with a single epoch per state, several outcomes are undecided more than negative.
This holds most for the ACh correlations with face movement.

Checks made on the data: the paper's parcel masks against the files' masks, pixels and parcel traces; LED
and camera pulses against frame counts and time stamps; the wheel table against the paper's method run on
the stored speed; face movement and calcium at the wheel's onset; visual responses with the stimulus times
shifted; recordings deposited twice; onset counts, epoch numbers and epoch durations against the paper's
Supplemental Table 1; the R2 values against those published with the paper's code; and the control ΔF/F
rebuilt from the raw movie against the stored one, which also fixes the frame offset between them and the length of the baseline filter.

`earlier_findings.ipynb` was added by the reconcile step after this attempt was verified. It checks the findings of the
earlier attempt `lohani-2022-01` that this one did not report on the draft; no outcome rests on it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lohani-2022-02.yaml`](../../attempts/lohani-2022-02.yaml).
