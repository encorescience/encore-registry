# Verifier report, round 2: kim-2025-collateralization (DANDI:001514/0.250712.1457)

Counted from the claims file and attempt record: 34 claims, 34 outcomes. They are 13 reproduced, 8 partially reproduced, 11 not reproduced and 2 blocked. The README and Summary [129] agree with these counts. Numbers in brackets are notebook cell indices. I did not download the data or re-run anything.

## 1. Outcomes and assumptions

**I agree with all 34 stated outcomes.** The ones that need a comment:

| Claim | Outcome | Comment |
|---|---|---|
| first-stream-cea-stria-terminalis | reproduced | Holds by criterion (b) only. Tracing on the label favours (b), but the first strip, which was not traced around the bundle, also gives it at all three sites [26]. The notes rightly say "largely restricted" is not shown. |
| first-stream-cortex-striatum-reciprocal | reproduced | Marginal: IL 15.5 against Ent-L 14.3 [29]. |
| fig4-no-thalamic-label-strategy2 | not_reproduced | Rests on filled neurons in sub-IH23R21 and sub-ATImPFC1, which the images show [38]. The counts are less secure than stated (section 2). |
| fig5cd-lacunosum-moleculare | reproduced | Still rests on circles moved after the first result. The two added columns support the mean [50]. |
| vmh-intermediate-labeling | partially_reproduced | Matches my round-1 outcome. |
| fig5g-vmh-cea-labeling | partially_reproduced | I agree with the change. Reading (a) gives 0 of 3 groups and the mean of rat ratios gives 1 of 3 [62]. The ratio of group means would give 3 of 3, and the notes say so. |
| fig7b-nlot-mpfc-dstr | not_reproduced | Defensible, but the least secure outcome. It is 46.0% at threshold 5 and 37.4% at 8, with tolerance 36.9 to 45.1 [91]. The criterion requires a detection choice fixed before overlaps are counted, and only 5 meets that. |
| first-stream-cells-anterior-bl | reproduced | Weak. Reading (b) compares two fields with one; per field, p = 0.16 [110]. |
| fig7d, fig7e | not_reproduced | Detector precision in the red channel is 0.31 [81]. This shows disagreement between methods, not an error in the paper. |
| third-stream-cell-distribution | blocked, other | Agreed. The nine panels support it [126]. |

**The threshold change alters no other outcome.** At threshold 5, the printed results give the same outcome for every other cell-count claim [85 to 122]. The record could say this directly, since fig7b is judged at 5 and the rest at 8.

**Assumptions.** All 32 tested outcomes carry `assumed: true`, and the assumptions are stated and reasonable. Two need repair:
- **fig7b:** the first deviation says cells are blobs "above 8 times the noise", while the last says the outcome uses 5. The first should be changed for this claim.
- **Thalamic counts (both fig4 thalamus claims):** the deviation does not say that the count depends on the crop given to the detector (section 2).

**Claims file.**
- I found no misreading that changes an outcome.
- Its header says retrobeads mark the retro-AAV site but gives no colour, and the paper conflicts on this. The Methods say green beads were mixed into the infusate, without distinguishing strategies. The legend of Figure 1 gives green for strategy 1 and red for strategy 2.

## 2. Sentences against outputs

The outcome notes match the notebook's conclusions word for word, apart from the serotype claim, which has no "Result" cell. The numbers in them match the printed outputs, except as follows.

**Not supported, or contradicted**

1. Record, response on fig4-no-thalamic-label-strategy2: "Every detected body in the strategy 2 rats is now shown at high zoom".
   - Cell 38 draws 74 bodies, while its own table counts 113 at the same threshold.
   - By rat, drawn against counted: sub-ATImPFC1 23 and 56, sub-IH23R24 22 and 31, sub-IH23R21 20 and 19, sub-OU23I2 7 and 5, sub-OU23I3 2 and 2.
   - The code explains it. `_thal` detects on one crop spanning all circles of a slide, while the figure uses one crop per circle. Background and noise come from the crop.
2. Same cause, conclusion [39]:
   - "sub-IH23R24 (dStr) has 16 in CMT": the figure's detection finds 11.
   - "sub-IH23R21 (dStr) has 11 in PVT": the figure finds 12.
   - "Counts per section in the three rats are 9.5, 28 and 31": these depend equally on the crop.
   - Some marks in sub-IH23R24 are hollow ring artefacts, which the notes do not mention.
   - The outcome does not change.
3. [39]: "the one drawn in sub-OU23I3 is the rim of a bubble". Two are drawn for that rat, and both lie at bubble rims.
4. README: "It takes about 11 minutes". Cell 130 prints 13.6 min.

**Not shown by any printed output**

5. [108]: "as cells are denser there". No cell density by nucleus is printed. The rest of the sentence is correct.
6. [17]: "Ent-L of sub-OU23A10 73% in place of 35%". Only the 35% is printed.
7. [129]: "the group means moved by less than one point", also in the response on first-stream-common-targets. No before-and-after comparison is printed.
8. [129]: "Twelve other circles with extreme values were then looked at, which is how the background error was found". This is history that the notebook cannot show.

**Needs a qualifier**

9. [129] and finding 11: "5 to 18% of the cells overlap by chance at the main choice". This fits the Figure 7 percentages with three fields. It is 3.5% for VMH and CeA over all fields [113], and as low as 2.7% for Table 1 pairs [103].

**My round-1 reasons in the record.** They are my wording, shortened and with cell numbers removed, and they are faithful. Agreement flags and outcomes are correct for all 34. Three points were left out:
- B7: the weighting has almost no effect, and clipping may compress it. Cells 6 and 17 answer it.
- B12: saturation was not reported. It is mentioned only in a response.
- B13: the claims-file remarks.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 bead colour | Resolved for the outcome. The colour check was withdrawn, and the author is right about the Figure 1 legend. The conflict with the Methods is alluded to in a response but is not recorded as a finding. |
| B2 pixel size | Resolved. Fast blue diameters support the tag [11]. CTB is less clear: with the sidecar value it gives 8.6 to 10.7 um, touching the 10.7 to 12.3 um of the reference rats. |
| B3 quarters reading | Resolved. It was run, would be partial, and is reasonably set aside (correlation 0.87) [77]. |
| B4 stria outline | Resolved. It was traced, drawn, and the outcome changed. |
| B5 moved circles | Disclosed and tested with two more columns. The order of events cannot be undone. |
| B6 detector | Largely resolved. Precision is 0.81 and recall 0.82 on 396 marks [81]. It remains poor for the VMH tracer. |
| B7 weighting | Resolved by disclosure. The BLA circle is clipped by up to 93% in sub-OU23A10 [6], so the ratio stays uncertain. |
| B8 area or gray value | Resolved by added readings and disclosure. |
| B9 third stream | Resolved. |
| B10 fields left out | Resolved. Reasons and images are given [3]. |
| B11 placement | Partly resolved. All circles are shown and the PL mirror is explained. Placement remains unblinded, by one observer. |
| B12 saturation | Resolved [6]. |
| B13 claims file | The bead colour is still missing from its header. No effect on outcomes. |
| Channel alignment | Resolved for sub-IH23R29 and for field S10b of sub-OU24R12 [82]. Field S9a of sub-OU24R12 has no peak at zero shift, which fits noise in its red channel. |
| Overlay files | Resolved. No coloured count marks were found [82]. |
| Order of choices | Cannot be checked from the materials. The notebook now says so for the main density reading. |

**What remains that bears on a conclusion**
- **fig7b** depends on which threshold is used.
- **collateral-weaker-than-infusion-site** depends on area or gray value: all 12 area readings are partial and all 6 usable gray readings reproduce it [32].
- **fig7d and fig7e** cannot be judged well with this detector.
- **sub-IH23R29** has 554 detected NLOT cells, but its only checked CTB crop holds one marked cell. Its 7.9% overlap, and so the pooled 29.6%, may be diluted by false detections.
- **Thalamic counts** depend on the crop. This should be fixed or stated, for strategy 1 as well. It does not threaten the strategy 2 outcome.
- **All density outcomes** rest on unblinded circles placed by one observer.

## 4. Critical findings

**No finding is rated `critical`.** Of the 12 findings, 4 are `major`, 5 are `minor` and 3 carry no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`. The two closest are both visible in the files:
- **Finding 2, slide scale:** the image widths show it [10].
- **Finding 3, confocal scale:** the TIFF tags contradict the sidecars [11]. The finding could add that five files carry unusable tags: four of 1.0 um in sub-IH23R32 and one of 0.014 um in sub-OU24R9.

`major` is reasonable for both, because lengths taken from the sidecars alone would be wrong by a factor of 3 or 1.3.

Finding 9 (two rats lacking regions) names no notebook cell. Cell 4 prints the missing rat and region pairs and could be cited. The torn tissue in sub-AD24 is stated in the text of cell 66 but not shown by an output.
