**Verifier report, round 2: jercog-2019-01 (Jercog et al. 2019, CRCNS hc-22)**

The claims file has 22 claims and the attempt record has 22 outcomes, one for each. Cell indices count notebook cells from 0.

## 1. Outcomes and assumptions

| Claim | Agree? | Comment |
|---|---|---|
| recorded-and-analysed-neurons | yes | Cell 23. |
| fig1a-spatial-information | yes | Blocked, data missing (spike times). |
| fig1a-place-variance-small (assumed) | yes | The assumption is stated and reasonable: the cells with the highest spatial information stand in for the "most significant" ones (cell 27). |
| fig1d-hd-tuning | yes | Cell 30: untuned cells come out above the 95th percentile in 21–70% of cases, so blocking as methods underspecified is justified. |
| supfig3-angular-sampling | yes | Cell 41. |
| supfig4-time-shift | yes, blocked | The supporting "one clock" argument is circular; see §2. |
| fig1f-not-behavioural | **not as stated** | See below. |
| fig2b-rh-tuning | yes | Cell 32. |
| model-fit | yes | Cell 47. |
| fig2cd-variance-increase | yes | Cell 52: both readings now run, and neither is within tolerance. |
| other-environments-similar | yes | Cell 73. |
| fig3b-preferred-angle-zero | yes | The criterion is met (cell 55). The interpretation overstates the case; see §2. |
| fig3a-negative-modulation | yes | Cell 58. |
| fig3c-reference-point-locations | yes | Cell 61. |
| significant-cells-same-parameters | yes | Blocked through fig1d. |
| fig3f-distal-south-east | yes, blocked | The one S-E bin is marginal; see §2. |
| fig3e-no-central-clustering | yes, under the literal rule | Cell 67. |
| fig3g-no-place-reference-correlation (assumed) | yes, now | Reading (a) is stated as an assumption and is reasonable: the paper's r and p imply 462–489 neurons (cell 70). I withdraw my round-1 partially_reproduced. |
| supfig9-distal-all-environments | yes | Cell 76: B and C fail under either orientation. |
| supfig9c-global-remapping (assumed) | yes, with a caveat | The assumption that the circular arenas share the square's centre is stated and reasonable. See §3 for a confound in the test. |
| supfig9d-reference-point-stability (assumed) | yes | Same assumption, stated and reasonable. |
| cutoff-robustness | yes | Cell 38. |

**fig1f-not-behavioural.** The numbers meet the claims file's rule, which accepts either pairing. They match only with velocity at about 11.2% and direction of motion at about 13.4% (cell 35: 10.6% and 13.0%). The notebook (cell 36) and the attempt record call this "the pairing of the Methods and Supplementary Fig. 5". That is wrong:
- The Methods give "direction of motion (11.2%) and velocity direction (13.4%)".
- The Supplementary Fig. 5 legend gives the same pairing, as do the Results.
- Only the Fig. 1f legend is ambiguous: it describes "the velocity of the animal's motion" and then says "13.4% ... direction of motion".

Under the paper's consistent pairing (velocity 13.4%, direction 11.2%), no reading or measure in cell 35 comes within tolerance. Two further problems:
- The matching occupancy reading, xyH_total_dropxy with selection (b), is not the main reading and gives 593 cells, outside 697 ± 69.7 (cell 23).
- On the main reading the actual cells equal the untuned cells (for example 11.7/14.1 against 13.0/13.2).

At minimum the outcome must carry `assumed: true`, and the attribution must be corrected.

**Claims-file misreading (reported, not corrected).** The checks note says the pairing differs between "the Results and the Fig. 1f legend" and "the Methods and Supplementary Fig. 5". In fact the Results, the Methods and Supplementary Fig. 5 all agree, and only the Fig. 1f legend is ambiguous. My round-1 readings (fig3g neuron set, the fig3f window, the fig3e multiple-bin rule) still stand and have been passed on to the authors and a reader.

## 2. Sentences the outputs do not support

- **Cell 4:** "four sessions are longer than 40 min". Cell 3 lists 13, which is what the finding says.
- **Cell 9:** "The ratio 0.999 of counts computed with 30 Hz shows the frames are at 29.97 Hz". Cell 8 prints ratios of 0.94–1.14, and no share of whole counts at 30 Hz is printed to compare with 29.97 Hz. The same unshown comparison sits behind the README's "which fixes the frame rate at 29.97 Hz" and the speed-rule finding.
- **Cell 9:** "the heading tuning peaks at zero shift ... which is consistent with this [one clock]".
- **Cell 45:** "With single spikes, pairs, or Q's groups, the strength peaks at zero shift, consistent with rates and headings sharing one clock".
  - Both are circular. Pseudo spikes are placed on frames of their own (x, y, H) bin, so zero shift rebuilds the stored map by construction (0.4237 against 0.4234), and any shift can only lower it.
- **Cell 28:** xyH_visit_dropH "keeps a median of 5 spatial bins per cell". No output prints this.
- **Cell 36 and the record's fig1f notes:** "in the pairing of the Methods and Supplementary Fig. 5". This is wrong (§1).
- **Cell 65 and the record's fig3f notes:** "Only the bin at bearing 180 ... meets the criterion, and only with +y south and distal beyond 150 cm".
  - That bin holds 15 points against upper limits of 14–15.
  - In cell 76, which runs the same Environment A test with another draw, it drops out under surrogate (b) at 150 cm and appears under (b) at 75 cm.
  - The bin is marginal and depends on the draw.
- **Cell 68:** "27 is far more" than the 5 expected by chance. Smoothing with a standard deviation of 2 bins makes neighbouring bins strongly correlated, so the chance count is very spread out, and its distribution over the surrogates is never computed. "Most of them outside the box" (reading (b)) is not printed either.
- **Cell 56 and the record's fig3b notes:** "the procedure itself makes this peak ... the result does not show that the cells' preferred angles are peaked".
  - The recovery test (cell 49) gives 33–40% of fitted θp within ±18° from uniform true values.
  - The data give 63.1%, or 78.8% for converged fits (cell 55).
  - So the outputs show that the fit inflates the peak, not that it produces all of it. The test's synthetic mix (a third of points distal) also differs from the data (about 12% distal).
- **Cell 80:** "Centres of mass of whole-arena maps lie near the middle of the box". This is not printed.
- **Cell 84 summary and the README table:** supfig9c and supfig9d are not marked as resting on an assumption, though the record has `assumed: true` for both.

Every other conclusion number, the Summary, the README and the record's notes match the printed outputs. The record states my round-1 reasons faithfully, in substance in my own words. It also records my disagreement on fig3g, supfig9c and supfig9d correctly.

## 3. Round-1 points

**Resolved:**
- 1: fig2cd reading (b) is computed.
- 2: supfig9c and supfig9d are tested.
- 3: a recovery test was added, though its interpretation is overstated (§2).
- 4: the distal points' origin in stopped searches is now stated.
- 5: StdRate is decoded as the sum of squared counts per frame, which is a major improvement.
- 6: the permutation is without replacement, and its false-positive rate is now quantified.
- 7: the start is the rate-weighted centre of mass.
- 8: the affected sessions are listed.
- 9: reading (b) surrogates are drawn in the box.
- 10: the claims-file readings were referred to a reader or the authors.
- All of section C (what I could not check) was addressed.

**Remaining, bearing on conclusions:**
1. **fig1f:** wrong pairing attribution, a non-main reading chosen after the fact with 593 cells, and no assumption flag (§1).
2. **supfig4 and the frame clock:** the zero-shift argument is circular (§2). The blocked outcome stands.
3. **fig3f:** the only S-E-compatible bin is marginal and depends on the draw. This would matter if the orientation of +y were settled.
4. **fig3e:** the "far more than chance" reasoning needs the surrogate distribution of the count of bins above. The outcome under the literal rule is unchanged.
5. **supfig9c:** a confound and a missing check.
   - Shuffling the neuron index lowers the true-pair mean distance whenever cells differ in how compact their fields are and that difference holds across environments, even under fully random remapping.
   - The x and y correlations (A–B r = 0.58 and 0.61) are the stronger evidence against remapping.
   - Rate maps of the same cell across environments were never compared for duplication; cell 16 checks rate maps within A only.

## 4. Critical findings

No finding in the attempt record is rated `critical`, and I would not rate any of them critical. All the data problems are evident from the values: the 4008 against 1244 cells in RateBigBinsXYLMAnimalDay, the trajectory units, the missing arrays, the NaN frames and the speed rule. The undocumented +y direction is correctly rated major.
