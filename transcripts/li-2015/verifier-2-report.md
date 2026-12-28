# Verifier report, round 2: li-2015-03

Cell numbers are 0-based indices in the current notebook. I did not re-run it or open the authors' MATLAB files. I recomputed a few figures from its printed tables and read the helper code.

## 1. Outcomes and assumptions

**I agree with all 38 outcomes.** The claims file and the attempt record hold the same 38 claims: 21 reproduced, 3 partially reproduced, 3 not reproduced and 11 blocked (10 `data_missing`, 1 `methods_underspecified`). The README and the notebook Summary match the record, including which outcomes are marked as resting on an assumption.

| Outcomes | Verdict | Reason |
|---|---|---|
| behaviour-performance; fig2-selective-fraction; fig2d; both fig2c claims; ed2c; fig2e; ed1-no-population-contra-bias; contra-ipsi-selectivity-forms; fig3e | agree: reproduced | Each criterion is met in the printed tables. The contra-ipsi majority is only nominal (53.5%, P = 0.32), and the text says so. |
| fig3f-pt-contra-preferring | agree: reproduced | It holds in 7 of 8 readings with the first-to-last-spike rule. It also holds in one reading without it (e2,t1,r1, P = 0.041), so it needs no `assumed` flag. |
| units-classification; tagging-counts | agree: partially reproduced | Measured widths give 158 and 9 units, not 124 and 39. The groups that failed the collision test are not labelled. |
| imaging-task-related, -trial-type-selective, -overall-contra-majority; fig4f-both-types-every-fov; fig4g; the three fig4h claims | agree: reproduced | All values are within tolerance with the script's settings. |
| reaction-time | agree: blocked | The match depends on a threshold the paper does not give. |
| 10 `data_missing` claims | agree: blocked | Light traces now cover the 23 sessions I had noted as lacking one in NWB. No blocked experiment is present. |

**Outcomes marked `assumed: true`** (all six assumptions are stated)

| Claim | Is the assumption reasonable? |
|---|---|
| ed1-fast-spiking-properties: "less selective" means relative to rate | Yes. The opposite result in spikes/s is shown. |
| antidromic-latencies: spikes in the evoked peak | Yes. The latencies also match with the first spike within 10 ms, so the partial outcome barely depends on it. |
| ed5g-it-second-pulse-jitter: same peak reading | Yes. The 10 ms reading gives 0.89 ms where the paper has 0.2 ms, and would give only a partial result. |
| fig3f-pt-contra-selectivity: the script's trials, lick early out | Yes, but the text understates how close other choices come (section 3, point 1). |
| fig4f-nearest-neighbour: the script's cell set | Yes. It is the set closest to the paper's counts, and all four versions give P < 0.05. |
| fig4f-nearest-same-type-distance: same cells, field size from zoom | Yes. The absolute scale cancels. The ratio between zooms is an inference, but pixels give the same result. |

**Claims file.** I found no place where it misreads the paper. The one-tailed test in fig2e is a limit of the paper's test, not a misreading.

## 2. Text against printed outputs

The other numbers I checked in the Result cells, Summary, README and notes agree with the outputs. These sentences do not, or are incomplete:

**Bears on a conclusion**

1. **Cell 67:** "without the two restarted sessions alm-1 gives P = 0.029". This leaves out that all three tests then pass in window (ii): PT 0.029, IT 0.536, all task-selective 0.805 (cell 66). The record's note has the same gap.
2. **Cell 67:** "A window that runs about 0.5 s past the cue gives P = 0.011, 0.27 and 0.15." It does not say that this is also the paper's pattern. Windows ending about 0.2 and 0.3 s after the cue pass too (0.017, 0.234, 0.084).
3. **Cell 90:** the distance result depends "on mouse an022". Cell 89 shows it is not only that mouse. Without an023 the mean gives P = 0.11 within fields, and without an026 the median gives 0.14. The record's note also names only an022.
4. **Record, fig3f-pt-contra-preferring, deviation:** "this outcome depends on it" (the first-to-last-spike rule). This contradicts the note, where one named reading holds without the rule. The main reading and the robustness depend on it; the outcome under the criterion does not.

**Does not bear on a conclusion**

5. **Cell 22:** "The pyramidal group is clearly apart." Cell 21 has unclassified widths up to 0.431 ms and pyramidal widths from 0.438 ms. The pyramidal group is apart from the fast-spiking units only.
6. **Cell 103:** "this changes the preference of a PT neuron". The neuron stays ipsi-preferring (-8.4 against -2.0 spikes/s, cell 66). The size changes, not the preference.
7. **Cell 70 and the reaction-time note:** the mean across mice runs "from 35 ms at 2 s.d. … to 141 ms at 20 s.d." The 35 ms is the average of per-mouse medians and the 141 ms the average of per-mouse means. The matching low end for means is 38 to 39 ms (cell 69).
8. **Cell 58:** "It holds for every peak width tried". This is true of the direction and the majority of neurons. At 1.5 ms the Wilcoxon P is 0.096 (cell 57), which should be stated.
9. **README:** "It takes about eleven minutes". Cell 101 prints 12.3 min.
10. **Record, fig2c-selectivity-time-course:** it cites `analysis_ALM_population_selectivity.m` for the 15-trial rule. Cell 5 quotes that rule from `analysis_compile_all_data.m`.
11. **Statements with no printed support:**
    - Cell 0: the DANDI draft "lists the same number of files (158)".
    - Cell 8: most of the four weak sessions "have few units".
    - Record, fig1d note: the imaging sessions have no light.
    - Cell 63: mice are resampled "as in the authors' script"; no line is quoted.

**My round-1 reasons.** They are in my own words. For all 38 claims the recorded reason matches my table text, and the attached problem texts (1 to 10) match my report. My qualifiers ("weakly", "provisional", "borderline", "on an assumption") are kept. The cell numbers in those reasons refer to the round-1 notebook, which the record implies but does not say.

I cannot check the response that the "both pulses" rows changed by "about 0.01 to 0.02 ms", because the round-1 outputs are not in my materials.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Collision rule | **Resolved.** The code now excludes the first pulse's evoked spikes. The result holds at 0.277 to 0.216 ms (17 of 23), with collisions kept, and with conditioned pairs only. |
| 2. DANDI rows that pass | **Resolved; my explanation was wrong.** Removing test-light trials leaves P = 0.036. The cause is the restarted clock, and with alm-1's trials no DANDI row passes. |
| 3. Pixel distances | **Resolved.** Micrometres give P = 0.029 and 0.029. The assumption of one zoom per day is stated. |
| 4. Unchecked light | **Resolved.** The three missing mice were read. Leaving out ANM210862_20130627 changes no conclusion. |
| 5. First-to-last-spike rule | **Resolved,** apart from the wording in item 4 above. The script lines are quoted. |
| 6. Peak width sets jitter | **Resolved.** It is stated, with a random-spike comparison. |
| 7. Width convention | **Resolved.** A one-sample shift does not close the gap. |
| 8. `pn` and `in` labels | **Resolved.** |
| 9. One-tailed test | **Resolved.** |
| 10. Uneven early licks | **Resolved.** |
| Section C: script settings, leave-one-mouse-out | **Resolved** as far as quoted lines and printed tests allow. |

**What remains that bears on a conclusion**

1. **fig3f-pt-contra-selectivity is a near miss.** The three tests come out as in the paper in three situations outside the adopted readings:
   - the script's 15-trial minimum with lick early trials kept (P = 0.051);
   - alm-1 without the two restarted sessions, in window (ii);
   - windows ending about 0.2 to 0.5 s after the cue.

   I still agree with "not reproduced". None of these is a reading of the claims file, and none of the 64 alm-1 combinations passes. The conclusion should say plainly that the second and third also give the paper's pattern.
2. **The two spatial claims rest on small effects.** The neighbour result disappears without an022. The within-field distance result loses significance without an022, and for one of its two summaries without an023 or an026. The outcomes stand under the criterion, but the distance text should name all three mice.
3. **ed5g compares different peaks in 9 of 25 neurons.** This is disclosed but not tested. From the printed table I took the 16 neurons whose second-pulse peak is not more than 1 ms earlier than the first. Their mean jitter falls from about 0.25 to 0.19 ms, with 12 of 16 lower, so the outcome holds. Adding this row would close the point.

None of these changes an outcome.
