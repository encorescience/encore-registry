I checked `claims/scholl-2013.yaml` against the paper and corrected it. The file is ready for an attempt.

**Checker:** before my edits it reported `25 claims, 25 quotes, 18 statistical values, 0 problems`. After them it reports `26 claims, 26 quotes, 17 statistical values, 0 problems`.

**Changes, by claim:**
- **lgn-direction-selectivity:** removed the bootstrap p < 0.05 statistic. It is the threshold used to count the 83% of significant neurons, which is a method, not a result. Added the SD of 0.25.
- **lgn-osi-population:** the criterion did not judge the SD, which was in the expected values. The count of 53 had tolerance 0, so it could never hold under the 72-cell reading. The SD is now judged, and the count only under the 53-cell reading.
- **lgn-sine-square-same:** since 48 + 24 = 72, each cell is in one group. The paper does not say which group holds the 11 cells measured with both gratings. This is now named as open, with three readings.
- **lgn-horizontal-overrepresentation:** the 30-degree bins and the "at least four of six bins occupied" test for a broad range are not from the paper. The criterion now says they are the file's own choices.
- **lgn-tuning-width:** added the SD of 22 degrees. Noted that "sigma" is read from a symbol the text extraction lost.
- **lgn-rf-orientation-match:** added the SD of 32. The criterion assumed an absolute angle difference, which the paper does not state, so a signed difference is now a second reading.
- **muscimol-lgn-osi:** added the SD of 0.17. The criterion's reasoning was backwards: 19 + 53 = 72 means no cell is in both groups. How to treat a neuron the dataset holds both with and without muscimol is now open, with two readings.
- **Wrong paragraph numbers:** six sources (lgn-tuned-fraction, cat-lgn-osi, cat-lgn-less-than-mouse-lgn, cat-v1-vm-higher, cat-v1-spike-osi, mouse-no-lgn-to-v1-increase) pointed to paragraphs 4 and 5 of the comparison section instead of 5 and 6.
- **cat-lgn-less-than-mouse-lgn:** with 35 cells, the tolerance of 0.01 on the 10% tuned fraction allowed no possible count (3 cells is 8.6%, 4 is 11.4%). Widened to 0.015, with the reason given.
- **Five V1 and cat claims:** added the SDs their statements already give.
- **mouse-v1-extracellular-osi:** noted that the reported simple and complex means combine to 0.31, not the reported 0.33. They are reported, not judged.
- **peak-rate-not-related-to-osi:** the paper does not say which variable is on which axis for the slope. Named as open.
- **fig4b-tuning-curves:** stated that comparing responses at the orthogonal orientation is the file's own measure. Added that the cat LGN curves come from 13 of 35 cells.
- **fig3-example-cells:** a new claim for the Figure 3B and 3C example cells recorded with cortex silenced (OSI 0.32 and 0.07).

**Still open:**
- The PDF could not be rendered here, and the text extraction drops every =, <, > and ± sign. So reading "p ... 0.001" as p < 0.001, and the 0.20 cut-off as "greater than", rest on context.
- Three method details are the file's assumptions, not the paper's: the ANOVA alpha, the cut-off for "high spontaneous rate", and using the 250 ms pre-stimulus blanks as a fallback for spontaneous rate.
- In two V1 claims, the paper's subgroup means do not agree with its pooled means, and the paper does not explain why.

I added the `checks` entry with `ready: true`. Nothing is committed or pushed.
