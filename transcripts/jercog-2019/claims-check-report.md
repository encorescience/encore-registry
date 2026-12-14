**Checker:** `claims/jercog-2019.yaml: 22 claims, 22 quotes, 7 statistical values, 0 problems`. It gave the same line before and after my edits. The paper text is `paper/10.1038-s41467-019-10139-7.txt`.

**Changes, by claim:**
- **Common method (header):** the file said the 500 ms occupancy rule is the total over visits. The paper doesn't say that, so it is now open: the total is the main reading and 500 ms on each visit is a variant.
- **fig1a-spatial-information:** the Methods don't say which map spatial information is computed on (the heading-averaged rate or a plain occupancy map), or whether the bin rules apply. Both maps are now named. I also added "all recorded neurons" as a denominator reading, because the sentence starts from "most of the recorded neurons".
- **fig1a-place-variance-small:** reading (b) computed variance explained on R, which gives about zero by construction, so it was not a reading of the text. I replaced it with variance explained on the spike counts per frame. The median rule is now marked as the file's own choice, and it now also applies to neurons with significant spatial information, because the statement is about "the most significant neurons".
- **fig1d-hd-tuning:** removed `n: 697 neurons` from the chi-square entry. The paper gives no n for that test.
- **supfig3-angular-sampling and supfig4-time-shift:** the decision rules are now marked as the file's own, since the paper reports no test for either.
- **fig1f-not-behavioural:** removed "well below a third of the neurons". The paper sets no such bound, and the tolerances already cover it.
- **fig3e-no-central-clustering:** which points enter is now open. The Results and Methods say points within the box (the main reading); the Fig. 3e legend says points "inside and near" the enclosure (a variant).
- I added a `checks` entry dated 2026-12-14 that lists each change and its reason.

I checked the other claims against the text and found nothing wrong: statements, sources, statistics, tolerances and criteria all hold. Every main finding has a claim, and none comes from outside the paper.

**Still open (recorded in the checks entry):**
- The supplied text is missing the equations for variance explained (Figs. 1a and 2c) and for spatial information. The criteria use named readings in their place.
- The paper pairs 13.4% and 11.2% with velocity and direction of motion in two different ways. The Results and the Fig. 1f legend give one pairing; the Methods and Supplementary Fig. 5 give the other. The claim accepts either.
- The paper's paired t test for the direction of distal reference points (fig3f-distal-south-east) is not described well enough to repeat. The claim is judged on the percentile-band test from the Methods instead.

**Ready:** yes, and the checks entry says `ready: true`. Nothing was committed or pushed.
