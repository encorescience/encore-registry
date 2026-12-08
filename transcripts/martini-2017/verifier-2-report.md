**1. Outcomes and assumptions**

The claims file has 18 claims and the attempt record has 18 outcomes: 6 reproduced, 5 partially reproduced, 1 not reproduced and 6 blocked. I agree with all 18.

- **dataset-size** (partially reproduced): agree. Mice, fields and recordings match; the P1 count of 9 and the 2624 ROIs fail (cell 8).
- **stimulus-set** (partially reproduced): agree. 188 of 190 files share one order (cell 11).
- **responsive-fraction** (not reproduced): agree. The assumed readings are stated, and the record says the result is fragile (45.5% without the clock-check fields, cell 49).
- **fig2de-tuned-fraction** (reproduced): agree, but the match is weak. It holds pooled only. For exp8 to exp10, 6.3 to 11.4% of neurons are tuned here against the paper's 35 to 40% (cell 18). The record states this.
- **fig2e-all-categories**, **shuffle-significance**, **correlation-gradient-beyond-200um** and **fig3g-si-no-spatial-organization** (reproduced): agree.
- **tuning-consistency** (reproduced): agree. It holds only with all neurons as the denominator; with tuned neurons as the denominator, the all-three value is 43.8% or 11.3% (cell 24). The record states this.
- **fig3c-correlation-above-shuffle**, **neuropil-correlation** and **fig3e-correlation-falls-with-distance** (partially reproduced): agree.
- **fig2ab**, **fig3b**, **fig3d** and **fig3f** (blocked): agree, with problem 6 below.
- **fig4c** and **fig4d** (blocked): agree under the criterion, which pools three mice. The histology description is incomplete (see section 3).

On the assumptions (`assumed: true`):

- The ROI-detector assumption is stated as a deviation under dataset-size, and named in responsive-fraction, fig2e, fig3e and correlation-gradient-beyond-200um.
- It is not restated in the entries for fig2de, tuning-consistency, shuffle-significance, fig3c, neuropil-correlation and fig3g, although every one of them rests on it. It should be stated there.
- The main halo reading, (F − bg) − 0.7(H − bg), is stated in fig3c, fig3e and correlation-gradient-beyond-200um. Both halo readings are run. Both choices are reasonable.
- The tuning reading of fig2de (separate regressions, BH, all p-values of a field, either sign) is stated and reasonable.

**2. Sentences the printed numbers do not support**

- **Cell 40, and the attempt record's notes for correlation-gradient-beyond-200um:** "Fitted over all pairs of those fields, the slopes do differ from shuffled (p <= 3.1e-13)." Cell 39 prints p = 3.1e-13, 8.1e-09, 1.1e-14, 2.5e-13 and 1.1e-14, so the bound should be ≤ 8.1e-09.
- **Cell 50:** reading (a) "is 41.3 to 44.7% under the other variants". Cell 49 prints 39.5% for the strict ROIs with the literal halo.
- **Cells 50 and 53 (Summary):** "Only responsive-fraction moves across a bound there."
  - The beyond-200 µm true median is +0.074 with the strict ROIs and +0.077 with strict ROIs plus literal halo. Both are outside −0.30 to +0.04, while the main set's −0.027 is inside.
  - The shuffled median under the literal halo is −0.032, which is inside −0.194 to −0.024; the main set's value is just outside.
  - No outcome changes, because that claim is judged on its test. But the sentence is wrong as written.
- **Cell 50:** "The magnitudes that miss under the main set ... miss under every variant." This is false for the beyond-200 µm shuffled median under the literal halo (−0.032, cell 49).
- **Attempt record, fig3e notes:** "pairs up to 300 um give the same." On dF/F0 with the literal halo, all pairs give −0.225 (outside the tolerance) but pairs up to 300 µm give −0.246 (inside) (cell 36).
- **Attempt record, fig2de notes:** "the most permissive reading gives at most 54, 28 and 43." These are per-mouse maxima over all 16 readings (cell 18), not the counts of one reading.
- **Strict set count:** it is called "the 1054 strongest ROIs" throughout, but cell 49 prints 1053 (1052 with the literal halo), because of the F0 drops.
- **README:** "about 27 minutes, 17 of them streaming." Cell 52 prints 24.1 min in total and cell 1 prints 11.7 min of streaming.

Every other "Result" sentence, the rest of the Summary, the README table and the other notes match cells 3 to 49.

**My round-1 reasons in the attempt record.** They are faithful and close to my wording, and each problem is attached to the right claim. One error was mine: in round 1 I wrote that "12 of 16" tuning readings fall in tolerance. Cell 18 shows 10, and the record correctly says 10.

**3. Status of my round-1 points**

Resolved:

- **Point 2 (per-mouse tuned counts):** disclosed in cell 19 and the notes; the weakness remains.
- **Point 3 (halo formula):** the literal reading is now run.
- **Point 4 (neuropil on dF/F0):** now run.
- **Point 7 (stimulus order):** disclosed.
- **Point 8 (P1 presented 9 times):** shown to be the stimulus, not a parser miss.
- **Point 9 (clock check):** covered by the sensitivity run without the five fields.
- **Point 10 (SI test's effective n):** n = 32 is printed, with p = 0.623 under zsplit and pratt.
- **Point 11 (consistency denominator):** stated.

Not fully resolved, and bearing on conclusions:

1. **ROI set (point 1), partly resolved.** Overlays of all 49 fields and a strict set were added. But in the cell 5 overlay, many red markers (the strict set) sit in dark regions with no visible soma; examples are exp1 field 5, exp3 field 7, exp4 fields 2 to 5, and exp5 fields 3, 5 and 6. Ranking by detection strength on a locally normalised image matches the paper's count, not its selection of cells. So the sensitivity run does not test whether a soma-only set would change the borderline outcomes (responsive-fraction, fig2de, tuning-consistency) or the correlation magnitudes.
2. **Histology for fig4c/d (point 5), partly resolved.**
   - The full-page renders in cell 5 show more than the record describes. exp9 has neuron dots on the surface image and barrel outlines on the sections. exp10 has barrel outlines drawn over an in vivo surface image, not only "one dashed square".
   - exp8 places five fields alongside barrel outlines, but a test on exp8 alone was not attempted.
   - The blocked outcome is defensible, because the criterion pools three mice and exp9 and exp10 have no field labels. The descriptions in cell 6, cell 47 and the notes should be corrected.
   - This also bears on the claims file: fig4c lists per-mouse counts (167/102/117 imaged, 59/39/47 tuned) as expected quantities, but its criterion scores only the Fisher test. "Blocked" therefore leaves those counts unscored, although they fail (cell 47).
3. **Example-figure matches (point 6), not resolved.** The fig2ab and fig3b matches are still "not attempted". The notebook now gives a reason (Figure 2C and the Figure 3F inset are circles on a grey background). I find the reason plausible but did not check it against the figures. The blocked outcomes rest on that argument, not on a failed match.
