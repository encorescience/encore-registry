**Verifier report, round 3: jercog-2019-01 (Jercog et al. 2019, CRCNS hc-22)**

The claims file has 22 claims and the attempt record has 22 outcomes. One outcome carries a `proposed` change: fig1f-not-behavioural, from reproduced (assumed) to blocked (methods_underspecified). Cell indices count notebook cells from 0.

| Claim | Proposed outcome | Agree? | My outcome | Reason |
|---|---|---|---|---|
| fig1f-not-behavioural | blocked (methods_underspecified) | **no** | reproduced, `assumed: true` (unchanged from round 2) | See below. |

**The numbers come from the data.** Cell 35 prints every reading. On xyH_total_dropxy with selection (b), under the cosine measure:
- Velocity is significant in 10.6% of cells and direction of motion in 13.0%.
- Over the four other seeds, velocity is 10.5–11.3% and direction 12.3–13.5%. All are within 11.2 ± 1.12 and 13.4 ± 1.34.
- Untuned cells give 7.8% and 6.6%, and 4.9–6.4% and 4.9–5.9% under the other seeds.

Cell 36 and the record's notes match these outputs.

**The criterion is met as written.** The claims file's fig1f criterion holds "when both values are within tolerance under one pairing and one reading", and it allows either pairing.
- xyH_total_dropxy is one of the claims file's listed occupancy readings: the rule applied per (x, y, H) bin, with the whole spatial bin dropped.
- Selection (b) is one of its listed selections.
- The reading was not built to reach this result. It is one of the four occupancy readings run for every shuffle-based claim (cell 30), and it was run alongside the others.
- The record states the post-hoc choice openly in its deviations and flags it with `assumed: true`.

**The three grounds in the proposal do not change that.**
1. *593 cells, outside 697 ± 69.7.* The fig1f criterion does not require the reading to match the count of recorded-and-analysed-neurons. The claims file sets no such link, so this goes to how plausible the reading is, not to the outcome.
2. *Pairing.* The claims file explicitly accepts the Fig. 1f legend's pairing. As I reported in round 2, that is a misreading of the paper: the Results, the Methods and the Supplementary Fig. 5 legend all give velocity 13.4% and direction 11.2%. It is to be reported, not corrected here, and it has been referred to a reader.
3. *Chance level far from 5%.* This holds only on the readings that do not meet the criterion. On the count-matched readings (cell 35), untuned cells give 9.2–15.0% (cosine) and 15.5–37.6% (dot product). On the matching reading, though, the procedure's chance level is 4.9–7.8%, near the paper's 5%. So the reason fig1d-hd-tuning was blocked does not carry over. For fig1d, the same occupancy reading gave untuned cells 21–30% above the 95th percentile (cell 30). The fig1f measure behaves differently.

   The procedure is also not underspecified to the point that the claim cannot be tested: it was run, and it gives a calibrated result on a listed reading.

**Remaining caveats.**
- Three other readings meet the criterion: xy_total (a), xy_visit (a) and xy_visit (c), all under the cosine measure. On those, untuned cells give 10.2–13.2%, about as many as the actual cells, so they are not evidence. The outcome rests only on xyH_total_dropxy (b), which keeps `assumed: true` justified.
- If a reader corrects the claims file to the paper's consistent pairing, no reading meets the criterion (cell 35, "Readings within tolerance in the Results/Methods pairing: []"). On the one reading with a calibrated chance level, that would make the outcome not_reproduced, not blocked.
