I've finished the round-1 revision. The re-run with `python tools/entry.py all entries/jercog-2019` passes the checks, and the notebook runs in 12.9 min (up from 7). The conclusions, README, record and summary all match the new outputs. Nothing is committed.

**The main change.** The verifier asked what `StdRateBigBinsXYDirectionAnimalDay` measures (problem 5). It is the standard deviation, over each bin's frames, of the rate frame by frame. Combined with the spike counts, it gives the sum of squared spike counts per bin as a whole number in 99.3% of bins. That settles how many spikes share a frame, which was the question that blocked the shuffle claims. So the paper's heading shuffle now runs as the Methods describe it: headings are permuted over the session's frames, without replacement (this also fixes problem 6). Next to every result the notebook shows the same procedure applied to cells with no heading tuning, as a chance level.

**Outcome changes:**
- **fig1d-hd-tuning:** stays blocked, now as `methods_underspecified` instead of `data_missing`. 73–97% of cells pass the shuffle's 95% limit against the paper's 46%. But the same procedure passes 21–70% of untuned cells against the 5% a 95% limit implies, so the paper's procedure must differ in a way it does not state. A question to the authors is added as a finding.
- **fig2b-rh-tuning, other-environments-similar, significant-cells-same-parameters, cutoff-robustness:** still blocked, now `methods_underspecified`, through fig1d. Their numbers are shown.
- **fig1f-not-behavioural:** blocked → **reproduced**. With the cosine measure on one occupancy reading, 10.6% and 13.0% of cells are significant, within tolerance on all five seeds. On that reading untuned cells give 7.8% and 6.6%, close to the paper's 5%. Three other readings also match, but there untuned cells score as high as real ones, so those matches count for nothing.
- **supfig9c-global-remapping:** blocked → **not reproduced**. A cell's place-field centres are closer across environments than a shuffle gives, on all seeds. This rests on one assumption: the three arenas share a centre in the room.
- **supfig9d-reference-point-stability:** blocked → **not reproduced**. 61–90% of reference points are under 50 cm apart against 40%, but a shuffle gives 71%, so the measure is close to chance.
- **supfig9-distal-all-environments:** still blocked, now `metadata_insufficient`. Environments B and C fail under either north/south orientation of the y axis.

**Added or corrected:**
- **fig2cd-variance-increase:** the spike-count-per-frame reading is now computed exactly (problem 1). Neither reading is within tolerance, so the outcome stays not reproduced and is no longer provisional.
- **fig1a-place-variance-small:** the same per-frame reading is added. Medians are under 0.5%, so it stays reproduced.
- **Model fit:**
  - It now starts from the rate-weighted centre of mass of the place map, as the Methods and claims file say (problem 7).
  - New variant lets the search run to 10,000 evaluations: 97.8% converge, against 73.3% with the default 800.
  - The fit is also run in Environments B and C.
- **Parameter-recovery test (problem 3):** the fit as the paper specifies it puts 33–40% of fitted preferred angles within 18° of zero when only 8% of the true values are there. **fig3b stays reproduced** because its criterion is met, but the notes now say the fit itself produces the peak. The test also shows the reference point is recovered poorly.
- **fig3c:** the conclusion now says every distal point comes from a search that hit the evaluation limit (problem 4).
- **fig3e:** prints the map of significant bins (one central block). The wide-grid reading now draws its comparison points inside the box (problem 9).
- **fig3g:** prints the neuron count the paper's p-values imply (about 460–490), adds an "inside or near the box" variant, and reports how much the start point adds to the correlation.
- The seven sessions where my binning differs from the file's occupancy array are listed (problem 8). The notebook no longer wrongly says the file lacks `StdRate...LM`.
- **Findings:** finding 1 is restated to say the heading shuffle can be run. Three are added at the end: a minor one that the data description does not say the standard deviation is over frames, and two questions for the authors (the shuffle's chance level, and the fit's bias).
- **Reader questions:** a new `questions/jercog-2019.yaml` asks about the fig3g neuron set, the S-E direction window against "almost due south", fig3e's rule needing no correction for 100 bins, and why supfig9c and supfig9d depend on other-environments-similar.
- The round is recorded under `verifications` with the verifier's reasons and my responses.

**Not done, and why:**
- **fig3g:** I kept not reproduced and recorded the verifier's disagreement (it would give partially reproduced). Its own point, that the paper's p-values imply about 470 neurons, supports the inside-the-box reading I adopted.
- **supfig4-time-shift and fig1a-spatial-information:** still blocked as `data_missing`. Both shift spike trains in time, and which frames within a bin carry the spikes is still unknown.
- **fig3f:** still blocked as `metadata_insufficient`, since the y-axis orientation is undocumented.
- I did not compute the significant-cells comparison, since it depends on a blocked claim.
