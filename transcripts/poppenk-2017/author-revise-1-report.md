No outcome changed in the round 1 revision of `poppenk-2017-01`, and the verifier agreed with all 31. The count is still 13 reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. The final clean run passed in 45 minutes and `entry.py check` gives 0 errors. Nothing is committed.

## What I corrected
- **Unstable masks (B3):** the cause was an error in my image alignment, which moved by up to 11.6 mm depending on the seed. The replacement matches the anatomy better in all 19 participants who have a T1w image. The lowest overlap between seeds is now 0.65 to 0.95 by participant (median 0.89), up from 0.36 to 0.67.
- **Mask labels (B4):** the verifier was right. The old rule dropped 12 to 20% of the mask, and this is fixed.
- I chose both fixes on alignment and mask quality alone, before seeing any results from them.

| Claim | Main ratio before | Main ratio now | Paper |
|---|---|---|---|
| `fig3b-classifier-load` | 1.17 | 1.51 | 2.05 |
| `fig3b-classifier-lures-lower` | -4.72, -4.14 | -4.76, -4.33 | -3.95, -4.48 |
| `fig4d-classifier-five-targets-reduced` | -0.95 | -1.24 | -2.58 |

- **`fig3b-classifier-load`** is still borderline: two of the five seeds would now give "reproduced", up from one.
- **`fig3b-classifier-lures-lower`** now gives the same outcome under every seed, so I removed its `seed_sensitive` mark.

## What I added
- **Outputs the verifier asked for:**
  - registration quality for each seed
  - mask sizes and results under both label rules
  - mask overlays for all 21 participants
  - a behaviour table by participant
  - the missing response-time readings
- **Conclusions:** they now state the limits raised in B1 to B3, B5, B6 and B8 to B10. For example, the two results not reproduced are weak evidence against the paper.
- **Distortion (B7):** the evidence that the images were already corrected is now stronger, though still not proof.

## Kept as they were, with reasons
- **`phase5-one-target-faster` stays partial.** Taking the median within each run gives -2.41, the paper's value, but the criterion says "over the three runs". I added this as a question for a reader in `questions/poppenk-2017.yaml`.
- **`fig4-weakening-greatest-five-targets` stays partial.** Counting late answers as wrong would reproduce it under all five seeds, but the criterion doesn't name that scoring.

## Not done
- **The 23 damaged files were not repaired.** Each lost more than a thousand bytes at unknown places, and a repair could not be confirmed. The classifier therefore still covers 21 participants, and 20 in Phase 6.
- **The masks for sub-02 and sub-16 are still coarse.** Their T1w images can't be read, so results without them are shown as well.
