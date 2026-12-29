I've finished the round-1 revision, but one thing to know first: the clean `python tools/entry.py all` run did not fully pass. Three notebooks passed: MEC (43 min), PaS/VIS (19 min) and Neuropixels (12 min). The new checks notebook failed at its sequences cell because of a missing `d["fmax"]`. I fixed that and ran the checks notebook on its own with nbconvert in the entry's environment (27 min, no errors). There was not enough time to rerun the whole entry, so there is no clean-run stamp. Since then I've only edited conclusion text and the summary. `entry.py check` gives 0 errors and the record passes the schema. Nothing is committed.

**Outcome changes** (now 14 reproduced, 13 partially reproduced, 18 not reproduced, 1 blocked):
- **The example session is now 60584 2019-01-29** (assumed). It matches the paper's 15.12 s oscillation bin and its 0.0066 Hz population peak. The old choice, 2019-01-30, rested only on getting 484 cells under the SNR reading I had picked. Results on 2019-01-30 are still shown where they were cheap to produce.
- **Now not reproduced:**
  - fig1b: no reading gets both fractions in range.
  - fig2b: circularly shuffled data score 1.0.
  - edf6f: approach 1 gives p = 0.098.
  - edf9j: 12 of 20 non-oscillatory sessions are significant, against 5 of 12.
  - edf2d: medians differ by 11%, above the 10% allowed.
  - edf8a: I now use the absolute PI difference, because the signed one takes its sign from cell order. That gives 3 of 7 significant sessions, and the result is seed-sensitive.
- **Now reproduced:**
  - fig1-oscillatory-cells-calcium, under reading (b), which had not been run: 3,180 of 3,274 cells (97.1%), scaled to 6,052 against 5,691 ± 569.
  - edf7h: no difference in the new example session under the main reading.
- **fig3d is now partially reproduced:** the new example has no cell at 0.36 or below.
- **Two claims that were blocked are now tested:**
  - edf9b is reproduced, under the descending PI.
  - edf8bc is not reproduced: preferred phases of nearby cells are more similar than chance, far above the 5% level.
- **Kept, with the verifier's disagreement recorded:** fig3b, edf7b, edf7c, edf7d, edf9gh and edf6g stay reproduced; fig1-primary-frequency-below-0p1 stays partial; fig3fg stays not reproduced. The verifier marked several of these down only because they rest on 7 of 15 sessions. I treat that as a deviation that is already recorded, not as a weaker effect.

**Added or corrected:**
- **New notebook `reproduce_cogno_2023_mec_checks.ipynb`.** It shows the outputs the verifier asked for:
  - cell counts and oscillation scores under every SNR reading;
  - which of the 11 distance bins pass, per session;
  - scores with the raw cross-correlation and with 0.52 s bins;
  - time spent on phase plateaus, and the sequence and ISI statistics with plateaus removed;
  - reading (b) of the single-cell test;
  - the edf8bc analysis.

  None of the score variants makes the score distribution bimodal. Dropping cells with no noise period gives 10 or 11 oscillatory sessions instead of 7.
- **MEC notebook:**
  - edf9b section added;
  - fig4d gets a per-sequence lap-counter reading;
  - fig4b's no-threshold reading now counts running as speed > 0, as the Methods say;
  - the round-1 example session is rerun as a variant where it was cheap;
  - conclusions and summary updated.
- **Neuropixels notebook:**
  - unit counts per shank and quality; the units table has no contamination metric, and no selection I tried gives 469 or 410;
  - reading (b) is now run, giving 604 of 1,517 units; the outcome is unchanged.
- **Record:** the round-1 `verifications` block is added, and a sixth question for the paper's authors (what "sustained activity" means) goes in the methods finding.
- **Questions file:** `questions/cogno-2023.yaml` now has the verifier's point on the edf11j co-activity reading, asked of a reader. The claim itself is unchanged.
- **Other files:** `osc.py`, `entry.yaml` (the new notebook and runtimes) and the README are updated.

**Not done:**
- edf12 stays blocked: the model is MATLAB and I did not translate it.
- I did not adopt the verifier's plateau reading. Removing plateaus changes the numbers a lot, but at neither threshold does it bring all of the paper's numbers into range. The Methods and legend wording ("ignored" when classifying sequences) also fits the main reading, so plateau removal is shown only as a variant.
- The locking null is still drawn with replacement, and the MI bias still uses 200 shuffles. Both are stated in the record.
- One repository observation: an untracked `scripts/` directory is in the checkout. It was not created by this session.
