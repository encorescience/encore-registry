I've answered every point in the round-1 report, and the entry re-ran cleanly (632 s, 0 check errors). The conclusions, README and attempt record match the new numbers. Nothing is committed or pushed.

**Outcomes: 13 reproduced, 8 partially reproduced, 11 not reproduced, 2 blocked** (it was 15, 6, 11, 2). Two changed, both from reproduced to partially reproduced:
- **`vmh-intermediate-labeling`:** I agree with the verifier. The margin to the mPFC group is 0.3 points, and only 9 of 20 readings give the claim.
- **`fig5g-vmh-cea-labeling`:** the verifier gave a weak "reproduced". With the stria terminalis traced on the actual bundle, VMH is above only one of the three groups on the main comparison.

**One judgement call for round 2:** `fig7b-nlot-mpfc-dstr` stays not reproduced, as the verifier had it.
- At the new cell threshold it gives 37.4%, inside the tolerance.
- I chose that threshold after its overlaps had already been printed, and the criterion asks for one fixed beforehand. The outcome therefore rests on the original threshold (46.0%), and both values are reported.

**Corrected**
- **Cell threshold:** raised from 5 to 8, based on 396 cells marked by eye. This changes no outcome.
- **Mirrored circles:** eight background circles on the opposite hemisphere were misplaced. Fixing them moved group means by less than one point.
- **Bead colour check:** withdrawn, because each file holds only one colour channel. The paper's Figure 1 legend gives red beads for strategy 2, not green as the report says.

**Added**
- Precision and recall of the cell detector, channel alignment, and cell diameters, which support the TIFF pixel size.
- Brightness and saturation tables, and images of every circle, outline and strategy 2 thalamic body.
- More gray-value readings, the quarters reading of the corrected-threshold claim, and LA/BL/BM counts for the third stream.
- Reasons for the nine confocal fields left out, and a check that the overlay files carry no count marks.

**Not done**
- Regions were still placed by one observer who could see the label, with no second placement.
- The order in which choices were fixed can't be shown in the notebook, so the text now says it is only in the transcript.
- I raised no question about the claims file, since the missing bead colour affects no claim.

The working tree also has changes under `tools/` that were there before I started; I left them alone.
