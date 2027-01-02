The attempt is finished: of the 33 claims, 18 are reproduced, 1 is partially reproduced, 6 are not reproduced and 8 are blocked. The entry's checks pass with 0 errors, the notebook runs cleanly and the handover package is built. I did not verify, commit or push anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| table1-sample-and-attrition | reproduced | all six counts exact |
| table1-groups-differ-premorbid-iq | reproduced | 105.38 vs 94.51, p = .0007 |
| table1-neuropsychology | reproduced | all means within tolerance |
| table2-injury-characteristics | reproduced (assumption) | motor vehicle share 48.1% vs 52% |
| fig1-more-symptoms-in-mtbi | reproduced | group F values identical to Table 3 |
| table3-only-nsi-converges | reproduced | NSI interaction p = .009 |
| rivermead-no-change | reproduced | ANOVA p = .885 |
| table3-questionnaire-reliability | reproduced | 7 of 7 within tolerance |
| nsi-dimensions-correlated | reproduced | all four readings agree |
| fig3b-slower-rt-in-mtbi | **not reproduced** | p = .097 |
| fig3a-accuracy-not-different | **not reproduced** | groups differ, p = .011 |
| table3-no-control-specific-deficit | reproduced | accuracy near the threshold, p = .069 |
| table3-task-reliability-range | **not reproduced** | 3 or 4 of 8 within tolerance; 6 if the RT and accuracy rows are exchanged |
| fig4ac-theta-power-cue-effect | reproduced (seed-sensitive) | cluster p = .016 to .018 |
| fig4eg-theta-synchrony-cue-effect | **not reproduced** | effect about 0 |
| fig4d-theta-power-no-group-effect | reproduced | smallest p .114 |
| fig4h-bilateral-synchrony-no-group-effect | reproduced | smallest p .055 |
| table3-left-synchrony-group-by-session | **not reproduced** | interaction p = .29 and .19 |
| table3-right-synchrony-no-group-effect | reproduced | smallest p .089 |
| table3-eeg-reliability | partially reproduced (assumption, seed-sensitive) | power .38 and .10 vs .68 and .85 |
| fig5-synchrony-predicts-recovery | **not reproduced** | r = .09 vs -.34 |
| suppfig7-recovery-by-hemisphere | reproduced (assumption, seed-sensitive) | weak: 2 of 5 seeds |
| suppfig6-f5-misses-peak-session3 | reproduced | also true at sessions 1 and 2 |
| suppfig11-no-posterior-difference | reproduced (assumption, seed-sensitive) | depends on the sites |
| suppfig8-no-subject-specific-abnormalities | reproduced | from the authors' deposited cluster counts |
| suppfig8-no-fa-group-difference, fig6ab, fig6b, topf, fig6c (two claims), fig6d, fig6e | blocked, `data_missing` | no participant FA maps |

**Limit on the synchrony results:** my left synchrony correlates only r = .45 and .36 (the two blink rules) with the values the authors deposited. The synchrony failures may therefore come from this attempt and not from the paper.

## 2. What was found

**Dataset**
- **Critical:** one session 1 recording is stored under both sub-036 and sub-037.
- **Critical:** `trial_type` in `events.tsv` labels 7,636 of 9,590 B cues as `STATUS`. It labels bX probes as bY or `STATUS`.
- **Major:** there is no diffusion data.
- **Major:** 25 recordings are incomplete.
- **Major:** session 1 of sub-056 and sub-079 has unusable triggers.
- **Minor:** the behavior files and the blink component list are missing, the channel metadata has gaps, and three participants are missing from `participants.tsv`.

**Assumptions**
- Blink components: where the two automatic rules differ, I used the frontopolar template.
- Posterior sites: I used CP3 and CP4, which the authors' revision script names.
- Motor vehicle accidents: I counted car, motorcycle and hit by car.

**Questions for the paper's authors**
1. Are the RT and accuracy rows of Table 3 exchanged? The data and scripts s1 and s4b suggest so.
2. Did they notice that the scripts score trigger 62 as bX and 63 as bY, the reverse of the task program?
3. Can the hand-picked blink components, or the preprocessed data, be shared?
4. Which cluster-forming threshold was used for Figure 4, and were the shuffles run? They are commented out in the deposited code.
5. What were the repeated and random terms of the bilateral model?
6. Which posterior sites does Supplemental Figure 11 use?
7. Which accidents make up the 52%?
8. What were the joint ICA algorithm, number of runs and input layout?

The blocked TOPF claim may not hold in full. TOPF and FrSBe change correlate at r = -.49 (p = .009) in the 27 joint ICA patients with both scores, but not across all 40 patients with both (r = -.16).

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Blocked dependencies.** The protocol blocks any claim that depends on a blocked one. The deposited component maps would allow fig6d to be tested, and they show its pattern. I followed the rule and put the numbers in the notes.
2. **Deposited results.** It does not say whether an author's deposited per-participant results can test a claim. I used them for the cluster claim and recorded that as a deviation.
3. **Claims of absence.** The protocol says the readings rule does not apply to these, but the suppfig11 criterion lists readings. I followed the criterion and adopted the sites in the authors' script.
4. **New method evidence.** It does not cover a script in the dataset that the reader never saw. I treated it as the paper's code.
5. **Code errors.** It does not say what to do when the claims file repeats an error in the authors' code. I kept the file's codes as the main test and ran the corrected ones as a variant.
6. **Seed sensitivity.** It does not say which reading the five-seed check applies to when readings differ. I applied it to the adopted one.
7. **Unversioned share.** It does not cover using the paper's unversioned shared folder for debugging. I compared eight participants' files while preparing and disclosed this as not run in the notebook.

## 4. Runtime and failures

- The final run took 1,324 s (22 minutes) and processed 183 recordings (49 GB) with no failures. Two full runs gave identical results and plots.
- I could not fully match the authors' lists of bad channels. I kept the rule as the claims file and the EEGLAB source define it.
- One clean-up command on my own temporary figures was refused by the permission system. I wrote to a new folder instead, so nothing was affected.
- The clock check could not confirm 23 of 181 recordings one by one. They are named in the notebook.
