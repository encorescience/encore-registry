**Round 2 verification: Brandmeyer & Delorme (2020), ds004350 v2.0.0**

Cell numbers count every cell from 0. The claims file and the attempt record each hold the same 23 claims: 10 blocked, 8 reproduced, 1 partially reproduced and 4 not reproduced. I did not re-run anything. Statements about the archive that no cell prints (the Zenodo search, `code/bids_script.m`) are unchecked here.

## 1. Outcomes and assumptions

I agree with all 23 outcomes.

| Claim | Outcome | Agree | Assumption |
|---|---|---|---|
| fig7-nback-rt-group-session-interaction | not_reproduced | yes | Participant means and the 1500 ms limit. Stated and reasonable. |
| fig7-nback-rt-means | partially_reproduced | yes | None flagged. No reading changes the outcome. |
| nback-2back-rt-group-difference | not_reproduced | yes, borderline | The 1500 ms limit. Stated and reasonable, but one contrary number is left out (section 2, item 1). |
| table1-nback-correct-condition, -session, -response-type | reproduced | yes | None needed. |
| table1-nback-correct-no-group-effect | reproduced | yes | **Should be `assumed: true`.** It rests on leaving out the copies, the same choice that is flagged for the gamma interaction. With them in, p = .037, which is partially reproduced (cell 43). |
| sart-no-behavioural-change | reproduced | yes | None needed. |
| localglobal-no-behavioural-change | not_reproduced | yes | None needed. The text rightly says it is not evidence of a training effect on accuracy. |
| fig8-nf-gamma-increase-2back | not_reproduced | yes | No variant shows an increase. |
| fig8-sham-gamma-no-change-2back | reproduced | yes | All time ranges agree. |
| gamma-no-group-interaction-2back | reproduced | yes, weakly supported | Stated and reasonable (see below). |
| sart-localglobal-eeg-no-change | reproduced | yes | That the Figure 8 test applies. Stated and reasonable. |
| Nine training claims and strategy-self-report | blocked, data_missing | yes | None. |

**The gamma interaction choice, which the author asked round 2 to look at.**
- I accept leaving out both files. A copy is not a second participant. Sub-012's own recording is 184 s long, has no cleaning list, and gives no significant electrode without component removal.
- "Reproduced" here means only that no electrode passed at n = 10 and 12. The smallest corrected p is .057 to .088, and both alternatives give "not reproduced" (cell 62). The conclusion says this.

**Claims file.** I found no misreading of the paper that changes a criterion. O8 still says the removed electrodes and components "are not listed"; the dataset lists them.

## 2. Sentences against the printed outputs

The main numbers in the conclusions, Summary, README and notes match the outputs. These do not, or they leave out a number that matters.

**Bearing on a conclusion**

1. **Cell 31:** "The p = 0.030 found with no 1500 ms limit includes artefacts and is not counted as support."
   - Cell 30 also prints the no-limit result without letters before a gap: F = 4.81, **p = .040**. Removing the gap artefacts therefore does not remove the significance.
   - The attempt record's note has the same omission. For the all-levels claim, the matching gap-free value is given.
   - The outcome stands because of the 1500 ms response window, and the text should say so.
2. **Cell 44 and the attempt record's note:** "it depends on leaving out the copies."
   - It also depends on the measure. With hit and true negative rates and no copies, group by response has **p = .0027** (cell 43), and neither text mentions it.
   - Counts decide under the criterion, but cell 41 itself calls the paper's measure uncertain.
3. **Cell 51:** "The reaction time effect does not come from missing trials."
   - This is supported, but the session effect disappears with the log of the mean (**p = .74**, cell 50), and that is not mentioned. The count interaction still decides the outcome.

**Not bearing on an outcome**

4. **Finding 15:** "its and sub-007's component maps match those of sub-009 and sub-006 (|r| of 0.99 or more)."
   - This is wrong for sub-012. Only one of its six maps matches; the others have |r| of .28, .02, .14, .05 and .02 (cell 5). Cell 6 states it correctly.
   - The finding also omits that sub-007's list has 0 bad segments against sub-006's 5.
   - The inference that the authors had the copies still holds.
5. **Cell 57:** "so it is not a fixed difference between the days' recordings either."
   - This is too strong. It rests on r = .25 and .06 across both groups, while NF gamma also falls on average in the SART (-0.71 dB) and local-global task (-0.62 dB) (cell 56).
6. **Cell 67:** "The signals are unfiltered … except for sub-011's 2-back", and finding 6, "The .set files hold unfiltered signals".
   - Cell 11 prints seven files from three participants. Say "in the files checked".
7. **Cell 20:** "The recordings labelled post were made after those labelled pre."
   - Only the source dates of the 3-back were read (cell 19).
8. **Cell 16:** "the lists give much the same."
   - The medians are close, but the lists reach 18 electrodes and 11 components, against the paper's 15 and 5 (cell 15).
9. **Cell 28:** "On participant means three of the four group means are within 0.0075."
   - This is true for the mean of logs. With the log of the mean, none is (cell 27).
10. **Cell 55:** the NF result "without sub-011" is not a test. Sub-011 is in the sham group, so those rows repeat the main ones (cell 54).

**README.** I found no unsupported sentence.

**My round-1 reasons.** They are stated faithfully and close to my wording. Two details are missing:
- For local-global, the correct-rate result (group by session p = .67, session p = .040).
- For the NF gamma claim, that the fall stays near -2 dB without subs 18, 19 and 24.

Both appear in the author's notes or responses.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Copies decide two outcomes | Resolved in the text. The `assumed` flag is missing on the no-group-effect claim. |
| 2. Incomplete local-global recordings | Resolved. |
| 3. GLM error term | Resolved. Participant-level tests were added. |
| 4. README exclusions | Resolved. No outcome changes without sub-011's 2-back or sub-018's SART. |
| 5. No-limit artefacts | Partly resolved (section 2, item 1). |
| 6. 2-back event timing | Resolved by disclosure (cell 22). |
| 7. Component-removal fallback | Resolved. With n = 7 the NF decrease is not significant. |
| 8. Unexplained gamma decrease | Resolved as far as the data allow. The cause is still unknown. |
| 9. Sub-012's own 2-back | Resolved. |
| 10. Size of the response F | Resolved. |
| 11. O8 and the claims file header | Unchanged; no effect. |

The checks I asked for on sub-011 and sub-018, sub-012's own file, gamma levels and spectra, and local-global rates are done. The channel-order check is convincing for the blink component, and weaker for the other 368 components (median r .62, cell 17).

**What remains that bears on a conclusion**
- State the gap-free p = .040 for the 2-back reaction times.
- State the rate result, p = .0027, and set `assumed: true` for table1-nback-correct-no-group-effect.
- State the log-of-mean result, p = .74, for local-global reaction times.
- The gamma interaction and the 2-back reaction time outcomes remain sensitive to how sub-012 is handled. This is disclosed.
- The values read from the images of Figures 7 and 8 could not be checked, because only the paper's text was supplied.

## 4. Critical findings

Only **finding 1** (copied 2-back recordings) is rated `critical`. Its named cell, `finding-copied-recordings`, is cell 5.

- **Shown:**
  - Both pairs have the same onsets and codes, and a 0 uV difference over 2 s at Cz.
  - The source files have identical checksums.
  - The file under sub-007 is dated 15.03.16 15:32, between sub-006's recordings at 15:23 and 15:40. Sub-007's other files are from 12.01.16, and its "(bad)" file has 0 records.
  - The file under sub-012 is dated 15.03.16 10:39, between sub-009's recordings.
- **Shown in another cell:** the 184 s and 77 s remains of sub-012's own 2-back are in cell 7. The finding should name that cell too.
- **Versions:** same onsets are printed for 1.0.0, 1.1.1 and 1.1.2, and the full comparison for 2.0.0. In the three older versions only the onsets were compared, not the signals. No `fixed_in` is given, which fits.
- **Rating:** `critical` is right. The data are filed under the wrong participants and nothing in those participants' files says so. It changes two outcomes.

**Other findings**
- I would not raise any other finding to `critical`.
- Finding 4 (`major`) is acceptable, as the stimulus column exposes the error. Cell 10 shows the 1909 nontargets. It does not show that each follows a missed target, or what the conversion script does.
- Finding 5's statement about the "incorrect" label is not printed in cell 11.
- Finding 8 names no cell. Cell 15 shows its counts of 12 and 8.

## 5. Plots

I opened all 19 images. None contradicts the printed numbers, apart from the omission in cell 21.

**Problems**
- **Cell 62 (gamma interaction): misleads.** It shows seven named electrodes with uncorrected 1.96 SE bars. Four exclude zero, including C3, whose permutation p is .056. A reader would see a group difference where the outcome is "none significant". The deciding test, 64 ranked p-values against the FDR line as in cell 59, is not drawn, nor is the result with the copies in.
- **Cell 47 (SART), left panel: hard to read.** Two NF points near +220 and -335 flatten the rest. The title explains only sub-024, not sub-012 (112 digits before, 336 after). Correct rate would show the result.
- **Cell 21 (event alignment; not a claim or finding cell): incomplete.** The bins end at 280 ms, so sub-024 post, at 293 ms, is missing without notice.

**Minor**
- **Cell 43:** the variant with the copies in, on which the outcome depends, is not drawn.
- **Cell 30:** the left panel has 12 NF points and the right has 10, without saying so.

**Good and readable:** cells 5, 9, 10, 24, 27, 34, 37, 40, 50, 54, 56, 59 and 65. The cut axes in cells 24, 27 and 34 are labelled and suit the values.

**Missing plots:** every tested claim has one. The `critical` finding and two of the three `major` findings have one. The third, the absent training recordings (cell 13), has none, and the reason given there is sound.
