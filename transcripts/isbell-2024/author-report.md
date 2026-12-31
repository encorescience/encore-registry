# Reproduction attempt isbell-2024-01: report

I tested all 26 claims: 21 are reproduced, 4 partially reproduced, 1 not reproduced and none blocked. The attempt record is written, `entry.py check` gives 0 errors, and the handover package is built. Nothing was committed or pushed.

**I edited conclusion text after the clean run.** The code cells are identical to the executed copies. The header, six conclusions and the summary differ in the main notebook, so the run stamp no longer matches. A re-run takes about 87 minutes, which does not fit before 11:17.

## 1. Outcomes

(A) marks an outcome recorded as resting on an assumption. No outcome changes over the five seeds.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| osf-participants-link (added by me) | partial | 86 of 86 matched; 1 of 75 visual recordings missing |
| sample-characteristics | reproduced | n 86; 21.67, 12.64, 4.86 (21.84, 12.52, 4.89) |
| one-task-vs-both-tasks | reproduced | all p ≥ .145 |
| mmn-amplitude | reproduced | -2.25 uV (-2.18) |
| mmn-condition-amplitudes (A) | reproduced | 0.70, -1.55 uV |
| p3b-amplitude | reproduced | 5.92 uV (5.94) |
| p3b-condition-amplitudes | reproduced | 6.13, 12.05 uV |
| artifact-free-trial-counts (A) | reproduced | 189.0, 67.9, 148.7, 33.3 |
| erp-data-quality | partial | 4 of 6 within tolerance; visual aSME 0.71, 1.41 (0.87, 1.75) |
| dprime-performance | reproduced | 3.41 (3.42) |
| ses-measures-correlated | reproduced | r .385, p < .001 |
| p3b-parent-education-correlation (A) | reproduced | r .25, p .032 (.26) |
| p3b-parent-education-step1 (A) | reproduced | B 0.21, p .032 |
| p3b-parent-education-step2 (A) | reproduced | B 0.25, p .022 |
| p3b-subjective-ses-null | reproduced | p .39 |
| mmn-parent-education-null | reproduced | p .34, .18 |
| mmn-subjective-ses-null | reproduced | p .28 |
| subjective-ses-erp-zero-order-null | reproduced | r .06, .02 |
| mmn-p3b-correlation | **not reproduced** | r -.229, p .075, n 61 (-.26) |
| mmn-p3b-data-quality-correlation (A) | partial | r .345, p .006 (.31 ± .031) |
| ses-data-quality-null | reproduced | smallest p .27 |
| age-gender-null (A) | reproduced | smallest p .059 |
| participant-education-null | reproduced | p .97, .21 |
| p3b-dprime-null | reproduced | r -.02 |
| ses-dprime-null | reproduced | p .27, .72 |
| robust-to-dprime-outlier | partial | results stable, but no z is below -3.29 (lowest -2.11) |

- **The main finding depends on the sample.** Parent education relates to the P3b in the paper's own sample. Among everyone in the dataset who passes the stated rules (n = 86), r is .18 and p is .095.
- **The one failure is at the threshold.** The paper's own amplitudes give p = .045, or .0505 without the participant whose recording is missing. With the processing choices in the paper's scripts, I get r = -.255 and p = .047, which would meet the criterion.

## 2. Dataset, assumptions and questions

**Found in the dataset** (no critical problems)
- **Major:** `Highest_Adult_Edu` counts siblings, which raises the level for 5 participants, 2 of them in the paper's sample.
- **Minor:**
  - The visual recording of sub-072 is missing.
  - All 212 oddball headers name a data file that is not there.
  - 86 of 98 visual recordings start with 10 unmarked practice trials, and two others lost task trials.
  - There is no channel or electrode file.
  - Nothing says which participants or recordings the paper used.
  - Ages and a few questionnaire answers differ from the paper's table.

**Found in the paper**
- Table 3 prints a beta of .87 that should be about .26.
- The d' outlier it reports is not in its own table.
- The exclusion counts and the start date do not agree with its OSF table.
- Two aSME values in that table are negative, which is impossible.
- The scripts differ from the Methods in the filter edges and the ICA.

**Assumptions**
- The sample is the paper's own, taken from its OSF exclusion flags.
- Only frequent tones that do not follow a rare one are averaged.
- Artifacts are checked on all 26 scalp channels.
- Eye and mastoid electrode positions are assumed for ICLabel. This decides `mmn-p3b-data-quality-correlation`: with scalp channels only, r is .294, which is within tolerance.
- For d', missing responses count as errors.

**Questions for the authors**
1. Which frequent tones does the undeposited bin file select?
2. How were the visual cluster aSME values scored?

I asked a reader no questions.

## 3. Where the protocol was unclear or lacking

1. **Link claim for a participant list.** It is unclear whether `with_labels` covers an outside list of participants. I treated it as such and added a link claim.
2. **Editing the claims file.** It is unclear whether an author may add `depends_on` to existing claims. I added it to four; no statement, expected value or criterion changed.
3. **Link criterion.** It can only be written after seeing the data. I disclosed this as a deviation.
4. **`assumed` for the paper's own sample.** It is unclear whether using that sample counts as an assumption. I marked it where the wider sample changes the outcome, except for `sample-characteristics`, whose criterion fixes the sample.
5. **Processing variants.** The protocol does not say what to do when a variant, as opposed to a listed reading, changes an outcome. I kept the Methods' version and reported the variants.
6. **Assumptions no reading covers.** Electrode positions are an example. I marked `assumed` where they change the outcome.
7. **Five seeds with ICA.** This nearly doubles the run time. I put four seeds in a second notebook.
8. **Text edits invalidate the run stamp.** The protocol asks for conclusions to be checked after the run, but any correction then needs a full re-run. I edited the text and disclosed it.
9. **Visual judgement.** The wider sample needs someone to look for a visible evoked potential. I used the aSME outlier rule and the accuracy rule instead.

## 4. Runtime and failures

- **Clean run:** both notebooks passed, in 49 and 38 minutes. All ICA fits converged.
- **First development run:** it timed out after an hour with nothing saved, because the Python ICA was slow. I replaced it with a compiled version and checked that against the original on four recordings.
- **Errors fixed along the way:** a tolerance check gave false partial outcomes, and a file check wrongly reported the missing recording as present in version 1.0.0. Both were fixed before the clean run.
- **Timing check:** 11 auditory and 2 visual recordings had evoked responses too weak to confirm event timing one by one, so timing is confirmed only at group level.
