The round-2 revision is finished and no outcome changed. The verifier agreed with all 22, so nothing is `proposed` and no third round is needed. The final clean run took 289 s with 0 errors, and I checked the changed conclusions against its numbers. Nothing is committed or pushed.

## Outcomes
- **Totals:** 6 reproduced, 5 partially reproduced, 11 blocked.
- **`fig4a-sln-visible`** is now marked `assumed: true`, as the verifier suggested. It rests on medial being the right side of the live images, which is partly circular. The notes say what follows if that is wrong and ask the authors.

## Corrected
- **Fiducial distances:** I removed the comparison of plane spacings, because Cadaver 2 is counted in scanner frames and the others in volume planes.
- **Scale of Cadaver 2:** it is now stated as assumed in the conclusion, the deviations and finding 3.
- **Nodose region:** Cadaver 2 is no longer counted as showing it.
- **Weak trace step:** the last tracing step in Cadaver 2 is now described as weak.
- **Smaller wording points:** I fixed the recurrent laryngeal nerve search, the sympathetic trunk, the run time and the list of files read.
- **My own error:** the vagus size given for Live 2 (130 by 190 px) was a hand-placed outline inside the trunk. The trunk measures about 220 by 277 px, which makes the branch smaller still by comparison.

## Added outputs
- **Contrast at other scales:** the separation between cadaver and live subjects holds for every Cadaver 2 scale tried (0.7 to 1.3 times). It is lost if the live scales are 1.2 times larger or more.
- **Best location:** the conclusion now gives the sensitivity to the clock face. All three subjects stay within tolerance together in 4 of 6 shifted or resized faces.
- **Data shown:** the notebook now prints `samples.xlsx` and shows the nodose slide with and without reflection.

The round is recorded under `verifications` for all 22 claims. No finding is rated critical, so that round has no `findings` entries.

## Not done
- The matches to the printed figures, the keypoint counts, the figure labels and the linked protocol still cannot be checked from the outputs. They were established while preparing, and the notebook may not read the paper's figures.
- I added no question for a reader, because the verifier found no misreading in the claims file.
