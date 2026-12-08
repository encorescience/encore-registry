**Verifier report, round 2: Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0**

The claims file has 26 claims. The attempt record gives 26 outcomes: 4 blocked, 2 reproduced, 3 partially reproduced and 17 not reproduced. "R" is `reproduce_matran_fernandez_2017.ipynb` and "Loc" is `localisation_matran_fernandez_2017.ipynb`. Cell numbers are 0-based notebook cell indices.

### 1. Outcomes and assumptions

I agree with all 26 outcomes.

- **Blocked (4): lateral-target-counts, table1-plane-counts, fig5-epoch-counts-by-distance, fig5-no-refractory-effect.** R cells 8, 13, 21, 32 and 33 support all four.
- **Reproduced (2).** fig4-n2pc-latency-shortens meets the criterion's "under one reading" in the 200 to 400 ms window (R 28). The notes say it is fragile and that the onset alignment is unresolved. table2-no-rate-difference is reproduced (R 43).
- **fig6-gain-tracks-similarity: partially reproduced.** Read literally, the criterion is met under (b) at the claim's seed (R 64). Downgrading to partial is justified because (b) is circular and because (a) gives 0, 4, 3, 1 and 4 sizes across the five seeds. The record says so and sets `seed_sensitive`.
- **fig7-model-similar-gain: partially reproduced.** The size-2 part passes only under the circular reading (b) or the attempt's variant (d) (R 66). Partial is justified.
- **fig9-best-group: partially reproduced.** I agree under the criterion: 0.685 / 0.526 and 0.751 / 0.633 with the out-of-fold regressor, but the best group is at 10 Hz (Loc 16). This partial rests on one seed and one environment (see point 3).
- **The other 15 not_reproduced outcomes** follow from their criteria in R 26, 37, 39, 41, 45, 49, 52, 54, 56, 58, 60 and 62 and Loc 5, 7, 10, 12 and 14.

Assumptions (`assumed: true`): all are stated and reasonable.
- C grid 1e-3 to 1e3 without feature scaling. This is the claims file's choice. 63% of fits sit at the lower edge (R 37); that is disclosed and put to the authors.
- Participant ids mapped in sorted order. The missing cells match the paper (R 4).
- One trial split shared by all participants (claims-file reading b).
- Network training details.
- Fig 7 model form taken from the claims file.

Claims-file misreadings remain reported, not corrected. They are the Table 2 SD read as a fold-level SD, the fig5 distance definition, and fig6 reading (b) being partly circular.

### 2. Text the outputs do not support

- **R cell 42:** "The other readings give p from 0.067 to 0.846." R cell 41 prints Mann-Whitney p = 0.049 at 5 Hz (outer mean), so the range starts at 0.049. The attempt record has the right range (0.049 to 0.846).
- **R cells 0 and 68, Loc cells 0 and 18, README, and record notes for table2-no-rate-difference** say "about a third of the paper's trials." R cell 4 gives 25 to 49 lateral trials per participant and rate against 144, which is 17 to 34% (about a quarter at the median). R cell 38 says both "about a third" and "about a quarter" in one paragraph. R cell 68 says "about a third of the paper's data (a quarter of its training trials)", which contradicts itself: the training share is the same ratio.
- **Record finding 1:** "about two thirds of the trials … cannot be used." R cell 13 shows 20,814 annotated images out of 62 × 1200, so about 72% are unannotated.
- **R cell 34 and record notes for fig5-no-refractory-effect:** "rest −3.1 to −3.3 uV" (per-epoch minima). The record also gives "−0.32 to −0.79" for the pooled samples. R cell 33 also prints −2.42 and −0.21 (previous-lateral reading, epochs a).
- **R cell 27 / fig4:** "the 5 and 6 Hz peaks are a third to a half of the paper's." The ratios in R cell 26 are 0.25 to 0.49.
- **Record notes for table5-gain-over-average:** "MC and LDA under the other seeds have 0 within and 46 to 67 of 68 positive." No cell prints these numbers. R cell 56 prints per-seed counts for all three methods only.
- **Loc cell 6 and record notes for table7, snn-best-participant and fig9:** "values vary between environments about as much as between seeds." The development-run values are not printed. The quoted 10 Hz mean of 0.039 lies outside the five-seed range printed in Loc cell 5 (0.093 to 0.197). The outputs do not support this sentence.
- **README:** the clock "could not [be established] to better than about 100 ms." The fine scan (R 16) is flat over ±100 ms, and the coarse scan's target response peaks at 0 against ±0.2 s (R 15). The outputs therefore bound the offset only to about ±0.2 s.

All other sentences I checked match the outputs. This covers every "**Result:**" cell, both Summary sections, the README and the record notes, including the counts, p-values, seed ranges and the R 8 table.

The record's `reason` fields state my round-1 reasons faithfully, in my own words, for all 26 claims.

### 3. Round-1 points

Resolved:
- **1 (reduced data):** the notes now attribute the level mismatches to the published data.
- **2 (seed sensitivity):** fig6 is now partial and flagged; SC-cBCI has been run under five seeds at 6 Hz.
- **3 (circular reading b):** variants (c) and (d) were added and fig6 and fig7 downgraded to partial.
- **5 (parser):** a synthetic test now reads both annotations (R 9).
- **6 (C at the grid's lower edge):** the 63% share is reported and a question goes to the authors.
- **7 (fold SDs):** put to a reader.
- **8 (bad channels):** added as a finding (R 19).
- **9 (KS anti-conservative):** noted.
- **10 (distance definition):** the non-target variant was added (R 32 and 33).
- **"Could not check" items:** all now answered. The annotation byte dump (R 8) shows 114 bytes, at most 58 used, 2 TALs and 1 annotation per record. Also added: the fine clock scan, the Fig 4 waveform table, the trial ids of the 2-3 epochs (one trial, b02-043), and SC-cBCI under the other seeds.

Remaining issues that bear on a conclusion:
- **fig9 partial.** It rests on the out-of-fold regressor under one seed. The record also reports that the network outputs depend on the environment, and the printed outputs do not quantify that dependence. Running the out-of-fold regressor under the other four seeds would settle whether the partial holds.
- **fig4-n2pc-latency-shortens (reproduced).** It depends on the window, and the onset alignment is still open at the tens-of-ms scale (point 4). Both are disclosed; the outcome stands under the criterion but carries little weight.
- **R cell 42.** The misstated p-range does not change the outcome but should be corrected.

### 4. Critical findings

No finding in the attempt record is rated `critical`. None of them should be:
- **Annotation truncation** (finding 1, R 8): plainly visible in the files, and it blocks or alters the main analyses, so `major` is right.
- **Missing counts and channels** (finding 2, R 13): `major` is right.
- **Status channel, project-page description, bad channels, id mapping, 2014 start date:** each is evident from the values or easy to work around, so `minor` is right.

The onset-to-EEG alignment is the only candidate for a critical, hidden defect. The outputs neither show nor exclude a misalignment (R 15 and 16), so it does not support a finding.
