**Verifier report, round 2: Peron et al. 2015 on CRCNS ssc-1 and ssc-2**

M, L, N and C are the main, learning, neuropil and controls notebooks; `[n]` is the cell index. The claims file and the attempt record both hold 51 claims:

| Outcome | Claims |
|---|---|
| reproduced | 9 |
| partially reproduced | 3 |
| not reproduced | 5 |
| blocked | 34 (21 metadata_insufficient, 12 data_missing, 1 methods_underspecified) |

`docs/protocol.md` was not among my materials, so I could not check the rules the author cites from it.

## 1. Outcomes and assumptions

**Tested claims: I agree with all 17 outcomes.**

| Claim | Position |
|---|---|
| table-s1-roi-counts, results-trials-per-session, results-imaging-sampling, fig6d-psychometric-improves | Agree, reproduced (M[18], M[24], M[27], M[36]). |
| table-s1-learning-mice | Agree, partially reproduced (M[21]). |
| discussion-neurons-per-subvolume, fig1e-days-to-criterion, results-whisking-amplitude | Agree, not reproduced (M[30], M[33], M[42]). |
| fig1g-early-stereotypy | Agree, reproduced. The assumption (the claims file's two measures) is stated and reasonable. |
| fig6b-touch-fraction-stable | I now accept partially reproduced. The first mean is about 0.0988 against a bound of 0.10. See R1 for a listed reading that may pass. |
| fig6b-whisking-fraction-early | Agree, reproduced on all neurons with one seed. The seed dependence is stated. |
| fig6d-neurometric-flat | I now accept partially reproduced (final mean 72.98 against 73). The support is weak and no chance level is computed. |
| fig6efg-rfit-vectors-stabilize | Agree, reproduced (L[20]). |
| fig6h-days-different | Agree, not reproduced (L[23]). |
| fig8b-direction-tuned | Agree, reproduced but weak. The first reading meets 3 of 3 conditions on 1,062 red-nucleus touch ROIs (M[48]). |
| figs7-direction-stable | Agree, not reproduced (L[26]). |
| figs3d-neuropil-correction | Agree, reproduced under both baselines and all seeds (N[6]). |

**Blocked claims**
- I agree with 31 of the 34 without reservation.
- **discussion-correlation-more-touch and discussion-no-position-tuning:** I accept blocked only if the protocol's dependency rule is as quoted.
  - The second reason in their notes, that L2/3 excitatory neurons "are not labelled", no longer holds. The same red-nucleus stand-in is accepted for fig8b and figs3d.
  - On that stand-in, the first claim would be reproduced (0.165 against 0.113, in all seven mice). The second would not be met (M[51]).
- **methods-event-detection:** blocked is right. My round-1 reason was data_missing. The record's `agrees: true` hides that we differed on the reason. I accept methods_underspecified on the author's account of the protocol.

**Assumptions**
- All nine outcomes marked `assumed: true` state their assumptions, and these are reasonable.
- The red-nucleus cutoff of 3 is supported by a two-peaked index in M[13], and by a red share (78,403 of 98,180) close to the paper's 76%.
- Reading red as excitatory in an194181 contradicts Table S1. This is stated, and results without that mouse agree.
- The weakest assumption is the rebuilt event detector, on which every encoding-model result rests.

## 2. Text against outputs

**Not supported by the outputs**

1. L[24]: "touch relative to day 1 is not, in any reading."
   - False. With selected neurons, touch from day 1 is 96% and 98% (L[23]), inside 51 to 103. There it is the f-5 value (55% and 65%) that fails. The record's note has this right.
2. Record, fig6h and figs7 deviations: "The result with the session as deposited is shown and leads to the same outcome." L[8] likewise says the deposited results "are given beside them."
   - Neither L[23] nor L[26] prints a deposited-session result.
3. Record, fig6efg, fig6h and figs7 deviations: "The other readings are shown on 100 random neurons per session."
   - In L[20] the other readings use all neurons.
   - L[23] shows no other tent, frame or penalty reading.
   - L[26] shows only the data-range tents, on all neurons.
4. M[7], on the four an171923 sessions: "their values are flat, with no clear peak at any shift."
   - Not true of an171923_2012_06_04. M[6] gives 0.464 at shift -1, while every other shift is between 0.371 and 0.418. See R5.
5. Record, fig2-core-counts: "The files give no layer or cell class for any ROI, and no depth." fig7ab says the files do not give "the depth or the alignment of the planes."
   - M[11] prints plane depths from an NWB file (90, 120, 225), and finding 4 says so. It should say no usable depth. The outcomes stand.
6. L[27]: "With looser cutoffs the mean RMS difference is near the paper's."
   - Only two of six values (0.272, 0.299) are within tolerance of 0.273. The others are 0.309 to 0.392 (L[26]).
7. N[7] and the record's figs3d note give 0.166 for uncorrected red-nucleus ROIs. N[6] prints 0.167.
8. C[6]: "the image shows short stubs." Finding 10: "whiskers cut to stubs."
   - The image in C[5] shows one clearly longer whisker, with its tip near row 195, among short ones. It does not reach the pole in that frame. "Cut short of the pole" is supported; "stubs" is too strong for that whisker.

**Misleading or out of date**

- README row "Share of later days that differ falls during learning | Not reproduced." The fall is present (41% to 5% and 41% to 20%, L[23]). What fails is the size for touch from day 1.
- M[0] "Three notebooks" and M[56] "the two other notebooks." There are now four notebooks.
- M[55] calls the 8% task-related share "far below" 40% but does not say it is at chance. With two trial types each tested at the 95th percentile, about 10% is expected from noise.
- Finding 9 cites M[21], which does not print the 1,144 and 1,141 ROI counts. They are in M[11].

All other result, Summary, README and note sentences that I checked against a printed output agree with it. Statements about searches outside the two datasets, the DataCite registration and cai-1 have no printed output, so I could not check them.

**My round-1 reasons in the record**
- They are stated faithfully, mostly in my words and shortened.
- One omission matters. For fig3a, fig3b and fig3d-population-encoding, my reason also said that parts were testable. The record drops this, though its response acts on it.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1 Neurometric chance level | Partly resolved. Disclosed, but no shuffled-label control was run. |
| 2 Direction tuning not specific to touch | Resolved by disclosure. |
| 3 Stand-in for excitatory neurons | Resolved in M and N. Not applied in L. |
| 4 Red channel and NWB files missed | Resolved in M and N. Not applied in L. |
| 5 Testable parts of blocked claims | Resolved (M[54]). |
| 6 Possible trimmed session | Resolved (C[5], and values without it in M[24], M[42], M[45]). |
| 7 Noisy event detector | Open. Disclosed; its effect on Rfit was not measured. |
| 8 figs7 labelled blocked | Outcome corrected. The extra readings were not run. |
| 9 Penalty grid | Partly resolved. The curvature optimum is still at the grid edge (0.01), and mean Rfit is negative at every scale (C[3]). |
| 10 Seeds of fig6b on all neurons | Open. Disclosed. |
| 11, 12, 13 Time lag, tracking outliers, corrected trace at chance | Resolved by disclosure. |
| 14 Documentation errors | Resolved. |
| 15 DOI given to ssc-1 | Referred as a question. The claims file still misassigns doi:10.6080/K0TB14TN to ssc-1. |

**What remains that bears on a conclusion**

- **R1, fig6b touch.** "Rfit as the mean over folds" is a reading listed in M5. It gives 0.100, 0.105 and 0.101 with no differences (L[11]). If the first mean is at least 0.1000, that reading meets every condition. Neither the note nor L[12] mentions it. Print it to four decimals.
- **R2, fig6b whisking.** Significance on all neurons rests on one seed. All five seeds give p = 0.052 to 0.115 on 100 neurons per session.
- **R3, fig6d neurometric.** Without a chance level, "exceeds behaviour early" is not evidence of discrimination.
- **R4, event detector.** It may explain the low Rfit behind figs7, and it may affect fig6h and the fractions in fig6b.
- **R5, new.** an171923_2012_06_04 peaks one trial early, the same sign as the confirmed fault in an194672_2013_01_31. The windowed check and the file-number check of L[7] should be run on it. It enters the all-ROI volume fits, but not the red-nucleus result of fig8b.
- **R6, learning claims.** They use all ROIs, although the claims are about L2/3 excitatory neurons and red nuclei are available.

## 4. Critical findings

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`.

**Finding 1, copied trial table of an198503_2013_03_21** (`finding-copied-trial-table`, M[9])
- **Shown: yes.**
  - Start times, trial types and reward cue times are identical over 348 trials, as are the experiment date and time.
  - Video trial counts, touches and imaged subvolumes differ.
  - The clock check gives 0.359 at shift 0, with no peak there, against 0.492 on 2013_03_20.
- **Rating: `critical` is right.** The only hint in the file is a `dateOfExperiment` that disagrees with the file name, and it does not point to the trial table.

**Finding 2, imaging trials one too high in an194672_2013_01_31** (`finding-imaging-trial-offset`, L[7])
- **Shown: yes.**
  - All seven windows ending before trial 163 peak at -1, and every window starting after it peaks at 0.
  - The whisking share rises from 0.072 to 0.130 after realignment.
- **Two details to correct.**
  - The output places the file-number change at trial 164, not 163. This fits if 163 was not imaged, but the text should say so.
  - The 7% and 13% come from a fixed third of the neurons, which the finding does not state.
- **Rating: `critical` is right.** Imaging is silently paired with the wrong trial's behaviour and video.
