I've answered every point in the round-2 report for `dunn-2025-02`, and no outcome changed. There are no `proposed` changes, so nothing needs a third round. The clean `tools/entry.py all` run passed in 22 minutes with 0 check errors, and I matched the conclusions against its outputs. Nothing is committed or pushed.

## Outcomes
There are still 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. The verifier agreed with 29 of 30.

**Disagreement kept:** Figure 2F stays partially reproduced; the verifier would say not reproduced. SMDD, SMDV and the spread over 12 or more neurons hold, and only the count of classes fails. The conclusion now says this is a judgement, as it does for Figure 3E/F.

## Added
- **Figure 5K:** the correlation over the 180 reversals longer than 30 s, close to the paper's 167, is -0.17 to -0.07. The outcome stands.
- **Figure 2F:** the SMDV filter that the Methods use "in some cases" gives 3 or 4 classes. The criterion needs at least 5.
- **Figure 5M:** the headswing projection from the paper's own decoder code, not run before, gives 0.68. The paper has 0.693.
- **Figure 5C to 5F:** the frame-rate rounding alone decides whether SMDD passes, not the 1 s rule. The conclusion and the finding are corrected.
- **Figure 4 fits:** 4% to 46% of the fits from the paper's start values, depending on settings and window, stop more than 5% short of the best fit.

## Corrected
- All nine unsupported statements and all five omissions the verifier listed are fixed, as are the two gaps in the round-1 record.
- A few fits land differently on another machine. I updated the numbers this moved for Figures 4F–H, 4J/K and 5K.
- In `questions/dunn-2025.yaml`, the Figure 5K question now quotes the legend's "rise constant", and there is a new question about the SMDV filter.

## Please look at finding 2 (rated critical)
- **Evidence is stronger:** with more time points read, the image brightness matches the deposited traces in all 27 half-brain files (r at least 0.94).
- **A sign the verifier had not seen:** each of these files has a `dimension` field saying 4 planes, while its array has 12.
- **Rating:** I kept `critical`, because that field doesn't say the axis is time. A stricter reader could call it `major`; the record says so.

## Not done
- The SMDV filter was not run for Figures 2H, 2J, 3H and 4, where it could matter.
- Which 167 reversals the paper used, its curation of recordings for Figure 4, and the projection scale for Figures 2J and S1D still can't be established from what is deposited.
