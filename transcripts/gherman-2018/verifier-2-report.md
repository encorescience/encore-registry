# Verifier report, round 2: gherman-2018 on ds002739 v1.0.0

The claims file has 46 claims and the attempt record has 46 outcomes: 29 reproduced, 5 partially reproduced, 12 not reproduced. Cells are numbered from 0, markdown included: BE is `behaviour_eeg.ipynb` and FM is `fmri.ipynb`. I worked from stored outputs and code; I did not re-run anything or download the dataset.

## 1. Outcomes and assumptions

**I agree with all 46 outcomes**, including the three that changed since round 1:

| Claim | Round 1 → now | Why I agree |
|---|---|---|
| fig2a-topography | partial → reproduced | Three sites meet the criterion's pass mark (BE41). About 5.8 are expected by chance, so this says little, as the text states. |
| component-autocorrelation | reproduced → not reproduced | R² is 0.0248 and the tolerance starts at 0.025 (BE62). See the omission in section 2. |
| fig2g-repeat-same-direction | partial → not reproduced | ANOVA p = 0.063 (BE69), and a partial needs p < 0.05. |

Two agreements hold only by the letter of the criterion:
- **vmpfc-not-in-ratings:** the highest Z is 2.538 against a threshold of 2.57, and O11 b would reverse the outcome (FM29).
- **response-regressor-control:** the sentence tested does hold here (r = 0.992, FM47).

**Assumptions**
- **O4 a and O5 a (decoder and peak window):** stated and reasonable.
- **GLM reading `cba`:** stated and reasonable for the ratings. The deposited y regressor does not follow y as it is (median r 0.70, against 0.998 with an offset, FM25). `cba` therefore matches the authors' ratings regressor but not their y regressor, and the text should say so.
- **PPI seed sphere and voxel reading d:** stated and reasonable. Readings a, c and d all give a partial.
- **Flags:** `assumed` is missing from fig2f-alpha-no-effect, although its note says p falls to 0.028 under O5 c. It is also missing from rating-phase-no-vmpfc, which lists the same peak-window assumption as fig5s2-rating-phase-clusters, where the flag is set. Neither outcome changes under a reading the claims file lists for its main test.

**Claims file**
- O5 still does not list the group-level reading of "ending, on average, at least 100 ms". The record says the gap was added to `questions/gherman-2018.yaml`, which I was not given.
- The topography pass mark (3 of 16) is below chance (5.8).
- I found no other misreading.

## 2. Sentences the outputs do not support

**These bear on how a conclusion is explained**

1. BE39: "so the decoder is not the source of the difference."
   - For the same 23 subjects, the authors' Az curves under O5 a average 597 ms. This attempt's curves give 509 ms, and the windows used average 711 ms (BE37).
   - About 88 of the 202 ms therefore comes from different Az curves, not from the window rule.
   - Subjects 2, 10, 13, 16 and 23 differ by 240 to 610 ms. The mean curve correlation is 0.889 (BE19).

2. README: "Most of the fMRI claims that fail share one cause", meaning the windows. This is shown for only part of the seven failed claims.
   - The authors' windows bring back the posterior cingulate effect (FM32).
   - They bring back the VMPFC cluster in three of four codings, but not under the adopted `cba` (Z 2.2, FM23).
   - They do not bring back the precentral cluster (FM24).
   - No output tests them for fig5s2, fig5s4, fig5s5 or the response regressor.

3. README, FM27 and the fig5-vmpfc note leave out a relevant row of FM23.
   - This attempt's own windows with shifted y reach Z 3.2 near the VMPFC peak, and the map correlates with the authors' at 0.67. No cluster is found there.
   - The authors' windows with y as it is reach only Z 2.2 and r = 0.34.
   - The coding of y therefore matters at least as much as the windows. FM33's "The outcome follows from the peak windows, as for fig5-vmpfc" is too strong for the VMPFC.

4. BE63 and the component-autocorrelation note list O5 b, O5 d and the authors' windows as falling inside the tolerance. They omit that both averaged-window decoders under O5 a are also inside, at 0.0252 and 0.0270 (BE62). The outcome therefore also depends on O4.

5. FM10: with missed trials apart, "centring makes no difference." The tables contradict this for `cba` against `aaa`: 11 and 12, 3 and 2, 20 and 18, 1 and 2 peaks (FM13, 14, 17, 18). In the code, RT is still centred in one and not the other, with no unmodulated response regressor.

6. BE72: "So the paper's result depends on details of the trial removal or pairing". Only one of the six ways was run on the deposited y (BE69), so this is a conjecture.

**Smaller errors**

7. BE51: "p from 0.036 to 0.69". The largest uncorrected p in BE47 to BE50 is 0.58.
8. BE5 says the EEG and fMRI event tables agree on stimulus onsets "in every run", and the README says "stimulus times agree". Four runs have jumps of 10 or 20 s (BE12). The `onsets_agree` column compares two lists from the same fMRI table.
9. FM27 and the y-offset finding (number 7) say the offset is close to minus the lowest y "in all 48 runs". The output shows a positive offset in 48 runs, a correlation of 0.76 with minus the lowest y, and only 12 runs in detail. Subject 13 has 4.57 against 3.41 (FM25).
10. FM27: "the lowest confidence of the run". The code shifts by the subject's minimum over both runs.
11. Finding 13 gives "up to 1.2e-8". BE13 prints 1.1e-08.
12. BE67: "The paper found p = 0.19 with the same sign". The paper's text gives no direction. The sign comes from the deposited values (BE65).
13. FM9 says the brain edge and ventricles match in all 24 subjects. The images are cut to the template's brain mask, so an overshoot at the edge could not show. The ventricles are clear only in the extra slices for subjects 6 and 9. I see no gross misregistration.

**Not checkable from the outputs**
- The vmpfc-not-in-ratings and fig6-ppi notes cite earlier unseeded passes. One pass gave 3 overlapping voxels, which would reverse vmpfc-not-in-ratings. FM52 says only that outcomes "could differ" under another seed. The notebook and README should say that one did.
- BE14's statement that the empty channel combinations moved a subject's peak has no printed comparison.

All other result sentences, summary rows, README rows and notes match the outputs. The README table accounts for all 46 claims.

**Round-1 reasons:** the record states them faithfully and in my wording, joining table rows with the numbered problems. `agrees: true` for the three changed claims refers to the round-1 outcomes.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, averaged-window decoder | Resolved. Every fold is refitted, and the adopted decoder is within 0.0002 in Az over 92 windows (BE36). Without a penalty, 78 of 2553 windows have no finite solution, which is disclosed. |
| B2, dependence on O10 | Resolved. All 12 readings are shown (FM19), and the unverifiable timing claim is gone. |
| B3, vmpfc-not-in-ratings | Resolved as reporting. The outcome remains fragile. |
| B4, PPI seed | Resolved by disclosure. |
| B5, window rule and missed trials | Mostly resolved. Group-level limits and a missed-trials model were added. Items 1 to 3 above and the O5 gap remain. |
| B6, B7, B8 | Resolved. |
| B9, custom code in place of FSL | Disclosed; no change needed. |
| B10, 24 subjects for part C | Resolved: 22 of 25 peaks (FM43). |
| B11, two unconfirmed runs | Resolved as far as possible. Without subjects 6 and 11, ratings-positive-rating-phase falls to partial, which FM21 states. |
| C, registration quality | Largely resolved, with the limit in item 13. |

**What remains that bears on a conclusion**
- The account of why the peak time and the VMPFC effect differ from the paper (items 1 to 3).
- The dependence of component-autocorrelation on O4 (item 4).
- The effect of the registration seed on vmpfc-not-in-ratings.

None of these changes an outcome.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1, EEG files under the wrong subjects: shown, and `critical` is right.**
- The named cell, `finding-eeg-files-misassigned`, is BE8. For both runs, the sub-02 and sub-03 files have equal sizes and five of five 1 MB pieces are identical.
- The files named sub-01 answer to sub-02's stimuli (z 11.7 and 12.5) and not to sub-01's (-0.9 in both).
- BE6 confirms that the sub-03 recording answers to sub-03's stimuli.
- The agreement with the deposited y (r 0.85) is printed in BE9, not in the named cell. The finding should cite both.
- "Repeat" rests on sampled pieces, not whole files, and the statement says so.
- Nothing in the files shows the error, and an analysis that trusts the labels would come out wrong.
- The finding gives no `versions` or `fixed_in`, so there is nothing to check there. 1.0.0 is the only snapshot.

I would not raise any other finding to `critical`. `major` is right for the missing EEG of subject 1. `minor` is acceptable for the clock jumps, because comparing the two event files reveals them and `tstim` stays correct.
