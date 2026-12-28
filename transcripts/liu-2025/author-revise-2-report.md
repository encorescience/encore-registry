I've answered every point in the round-2 report. No outcome changed and nothing is under `proposed`. The new numbers support the verified outcomes. After the last edits I re-ran `python tools/entry.py all entries/liu-2025`: it passed with 0 errors and now takes about 11 minutes.

**Outcomes:** all 21 stay as round 2 agreed. The only change to an outcome entry is that `fig4-reperfusion-fsd-recovers` now has `assumed: true`, as the verifier asked. Its deviations now also say that it rests on taking the stored order of the three 1.5-h maps as the order they were recorded in.

**New outputs the verifier asked for:**
- **FSD and SSD alignment** (`finding-not-registered-fsd-ssd`): the FSD and SSD maps of the same time point are aligned as deposited. The best shift between them is 0 at 25 of 27 time points and 2 px at the other two. Finding 6 now cites this. Its "up to 46 px" now gives the right time point: (0, -46) at 24 h, and (44, -24) at 3 h.
- **SSD refit at every time point** (`refit-over-time`): I refit 225 pixels of the main core box in sub-001 and sub-003. The gap between the refit and the deposited maps is not the same at every time point. In sub-001 the median refit/deposited tau ratio is 1.188 at baseline and 0.958 to 1.105 after the occlusion, so it does not cancel in the ratios. The claims still come out the same on the refit maps:
  - fig3d: mean 0.508, with 3 of 5 time points within tolerance, so it holds with more margin than the deposited 0.453.
  - fig3b: 0.237 at 1 h, still below 0.25.
  - fig4d half-to-quarter: 0.785 and 0.284, still not reproduced.
  - fig4b-falls: the further decrease still holds.
  - fig4d-late: still above baseline.

  Finding 11 now says the gap changes with time.
- **Boxes at the image edge** (`roi-edge`): this cell shows how close the low-flow region comes to the image edge, and runs extra boxes centred on the lowest point with no edge limit, cut off by the edge. In sub-001 the region reaches the edge, so the stroke core may extend outside the field; the deviations now say so.
  - fig3a and fig3b still hold in that box.
  - fig3d: centre (c) gives a mean of 0.451, inside tolerance; centre (a) gives 0.435, outside.
  - fig4d: centre (b)'s cut box gives both expected values (0.509 and 0.236). It is now the second variant box that would reproduce the claim; the main box does not.

**Text corrections:**
- The fig3a range is now 0.145 to 0.192, in the notebook and the record.
- fig2c: I removed the deviation sentence saying the outcome "does not rest on that choice" of mouse. The record now says the measured values come from sub-003, picked because it is the only mouse that matches.
- The conclusion cells, the summary, the notebook intro, the README and the runtime in `entry.yaml` now match the new outputs.

**Round 2 record:** it is under `verifications`, with the verifier's agreement, outcome and reason for each of the 21 claims and my response.

**Not done:**
- I left the round's `findings` list empty, because no finding is rated `critical`. The verifier said it would not rate any of them critical, and its rule applies only to critical ones.
- I kept finding 6 at `minor`, which the verifier called acceptable; it also said it would accept `major`.
- The report raised no new misreadings of the paper by the claims file, so nothing was added to `questions/liu-2025.yaml`.
- Nothing is committed, as instructed.
