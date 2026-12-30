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
| Face movement raises ACh | Reproduced (assumption) |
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
| ECoG, drugs, sensor validation, hemodynamic controls, cholinergic axons (5 claims) | Blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The outcomes marked as assumptions depend on a choice that the paper leaves open or that changed with the
data. The main one is the session grabAM07 11262019. The claims file leaves it out because it had no
air-puff table. The draft now has one and the paper used the session, so it is included, and every claim
is also shown without it.

Checks made on the data: the paper's parcel masks against the files' masks, pixels and parcel traces; LED
and camera pulses against frame counts and time stamps; the wheel table against the paper's method run on
the stored speed; face movement and calcium at the wheel's onset; visual responses with the stimulus times
shifted; recordings deposited twice; and epoch durations against the paper's Supplemental Table 1.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lohani-2022-02.yaml`](../../attempts/lohani-2022-02.yaml).
