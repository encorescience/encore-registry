**Verifier report, round 2: Johnson et al. 2017 on CRCNS pfc-5 (attempt johnson-2017-01)**

The claims file has 22 claims and the attempt record has 22 outcomes. By the record's own entries: 10 reproduced, 3 partially reproduced, 8 not reproduced, 1 blocked (other). Six outcomes are marked `assumed: true`.

### 1. Outcomes and assumptions

I agree with 21 of the 22 outcomes. I disagree with one.

**accuracy-no-hemifield-condition-effect, recorded as not_reproduced. I disagree.** The criterion says the claim is "judged on the paper's test", and that test is fitglme on the raw numeric codes, with condition as one degree of freedom. That test passes in cell 30:
- The linear model gives every p > 0.05 under hemifield 0/1 (condition p = 0.094) and under 1/2 (p = 0.602).
- The binomial model with the data's 1/2 codes gives condition p = 0.129. Its F values are the closest to Table S3: condition 2.32 against 1.74, interaction 0.62 against 0.39.

The centred model gives p = 0.007 (linear) and p < 0.001 (binomial). It is the right test of the sentence "accuracy does not differ between conditions", and the subject means do differ (0.879, 0.956, 0.922). But it is not the paper's test. The assumption is stated, but it replaces the criterion's test rather than filling a gap in it. I would record this claim as reproduced, resting on raw codes, and put the centred result in a finding. I accept the author's point that this claim has no partial level, so my round-1 "partially" was wrong.

The other assumptions:
- **erp-lesioned-maintenance (reproduced).** Coding A is stated and reasonable: it matches the trial counts to the trial, while coding B is off by one in two of the four numbers. But the outcome also rests on the segment clock: the criterion requires clusters "after 400 ms". The record lists the clock only as a deviation, and the Summary table names only coding A. It should be flagged as an assumption. The data also argue against the clock. The posterior cluster (754–863 ms) falls right after the first posterior response the data show (onset 656 ms, peak 684 ms, cell 7).
- **erp-intact-none (reproduced).** Coding A is stated and reasonable. Coding S1 fails (p = 0.022).
- **power-lowtheta-interaction (partially reproduced).** Padded windows and the 3–4 Hz band mean are stated and reasonable. Reading b is one of the claims file's own readings. The matched reading and codings A, B and S1 all give the same level: one hemifield passes.
- **psi-alphabeta-bottomup (not reproduced).** Nolte's PSI is stated and reasonable, since it is the only calibrated reading (cell 64).
- **psi-alphabeta-no-group-effect (reproduced).** Clustering readings a and b are stated and reasonable, and their low sensitivity is reported.
- **power-anterior-theta-controls (blocked).** I agree. The padded maximum of 3.74 sits on a noise bias of 2.55. The matched reading has its own bias of 0.50 and lands within 0.15 Z of the threshold.
- **PSI delta-theta claims.** Under Nolte's PSI, Z cannot reach ±9 (largest |Z| 2.87 on the surrogate). These outcomes therefore rest on direction alone. That is still a fair verdict, because the group means are about 0 (−0.21 to 0.12).

### 2. Text against outputs

Sentences the printed numbers do not support:
- **The "9 patients with one trial table" match.** Cell 9 says the docs file gives lesioned accuracy as hemifield 1 "in 9 of 14 patients (all those with one trial table)". The Summary (cell 86) says "in the 9 patients with one trial table", and the attempt-record finding (metadata_error) says "in all 9 single-block patients". Cell 5 shows the 9 matches are pfc01–pfc09. One of them, pfc03, has two trial tables. pfc14 has one table and does not match (0.838 against 0.82).
- **"The 4 patients recorded in two blocks".** Cell 22 and the record's notes call the misses "the 4 patients recorded in two blocks (pfc10 to pfc13)". Five patients were recorded in two blocks, and pfc03 matches.
- **ctrl08's trial table.** The finding says "ctrl08's first table has 240 rows of which 117 are empty". Cell 5 prints 123 rows numbered 1 to 240; the 240 and 117 are not printed.
- **Z spread of the code's PSI.** The PSI deviation says the code's PSI readings give "sd of 33 to 104 under the same nulls", where those nulls include the data. On the data the literal delta-theta Z has sd 106.11 (cell 64).
- **Nolte's Z called "sd near 1".** This is generous: 9–19% of pairs have |Z| > 1.96, and 12% of baseline connections count as true. No outcome changes.
- **Lateralised ERP.** The Summary's "gives no lateralised posterior ERP" was tested in the 14 patients only (cell 7).

Every other sentence I checked matches its cell: cells 13, 16, 19, 25, 28, 31, 36, 39, 42, 45, 48, 53, 56, 59, 62, 65, 69, 72, 75, 79, 82, 85, the Summary, the README, and all 22 notes. The 19 of 20 and 16 of 20 per-seed counts and the window-coverage counts in cell 78 recount correctly. The 0.60 PSI script diff and FieldTrip lines 305–317 are as described (cell 3).

**My round-1 reasons in the record.** The record states them faithfully, with these exceptions:
- **table-s1-patient-accuracy.** The added "(problem 12: the paper's labels are inconsistent with each other)" presents problem 12 as the explanation for the pfc10–14 misses. Problem 12 was that Table S1 matches only under coding S1, the opposite of the coding A used for the trial counts and the EEG.
- **Problems left out.** Problem 8 (the 0.60 script version) and problem 6's N1 evidence do not appear in any reason. Problem 6 is cited only by number. Problem 1 is attached only to the ERP claim, though it also bears on the power and PSI time windows.

### 3. Round-1 points

**Resolved:**
- Problem 2 (PSI calibration): Nolte's PSI adopted, with the calibration shown.
- Problem 3 (padding bias): measured on noise and on the data; the anterior-theta claim is now blocked.
- Problem 4 (per-seed test): its false-positive rate is measured with shuffled group labels.
- Problem 5 (processing-trial selection): run for power. It does not apply to PSI, which selects processing trials with their own trialinfo (`subtracterp.m`).
- Problem 7 (model parametrization): now stated; the outcome is disputed (section 1).
- Problems 8, 9, 10 and 12.
- All of section C, except the cause of the Table S1 misses, which is narrowed to "not missing rows". The neighbour template has a median of 7 neighbours per channel (range 3 to 8).

Problem 11 (the ERP baseline pooled across hemifields) is not addressed; it does not affect a conclusion.

**Remaining, bearing on a conclusion:**
1. **Segment clock and hemifield labels (problems 1 and 6).** The new checks deepen the concern rather than settle it:
   - The stimulus hemifield cannot be decoded at any point of either task segment.
   - No lateralised posterior ERP appears.
   - Yet the pretrial segment, recorded before the stimuli, decodes the hemifield above chance in all 4 windows (cell 7).

   So either the time axis or the trial labels may not line up with the stimuli. This bears on erp-lesioned-maintenance (reproduced, and its "after 400 ms" condition), and on every hemifield-split outcome: erp-intact-none and power-lowtheta-interaction. The clock should be marked as an assumption for erp-lesioned-maintenance.
2. **accuracy-no-hemifield-condition-effect.** The outcome rests on centred predictors, which replace the test the criterion names (section 1).
