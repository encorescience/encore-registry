**Scope.** I read the claims file, helper module, executed notebook with both figures, the paper and its supplement, and queried the DANDI API. I tested the helper functions on synthetic data. `docs/protocol.md` and the archive page under `docs/archives/` were not among my files. "64 readings" below means 16 settings × Dunnett on ranks or values × the ×1 or ×3 factor.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2e-hpc-power-onset | reproduced (weak in one of six pairs) | Main reading, Dunnett on ranks: all six pairs rise, p ≤ 0.0061 (cell 22). 50 of 64 readings give reproduced and 14 partial. NHP 2 at 1-7 Hz rises in rank (29 of 39 seizures), but its mean falls from 0.0209 to 0.0189. |
| fig2e-hpc-power-offset | partially_reproduced | The three required increases hold (p = 0.015, 0.0018, 0.00074), but 1-7 Hz is still raised in NHP 2 (p = 0.0013) (cell 24). Of 64 readings, 48 are partial, 6 reproduced and 10 not reproduced. |
| fig2e-sn-power-onset | partially_reproduced | 8-12 and 13-25 Hz rise in both animals (NHP 1 p = 0.035 and 0.015). 1-7 Hz also changes: up at onset in NHP 2 (p = 0.0034), down post-ictally in both (cell 26). All 64 readings are partial. |
| fig2e-sn-power-offset | partially_reproduced (reproduced under the main reading only) | Main reading: NHP 2 higher (p = 0.00094, 0.0018), NHP 1 not significant (p = 0.073, 0.33) (cell 28). Only 16 of 64 readings give reproduced, 24 are partial and 24 not reproduced. None is reproduced with extract normalization or with Dunnett on values. The criterion does not rank the readings, so I do not let the author's preferred one decide. |
| fig3b-hpc-sn-coherence-onset | partially_reproduced | 13-25 Hz rises in NHP 2 (0.483 to 0.615, p = 1.7e-06) but not in NHP 1 (0.516 to 0.572, p = 0.51). There is no increase in the lower bands, and all four means are within tolerance (cell 30). 60 of 64 readings are partial. With all ring contacts kept, the outcome is not reproduced (B1). |
| seizure-counts | blocked: metadata_insufficient | The criterion requires the authors' marks, and the files have none. The new count is 14 in NHP 1 and 40 in NHP 2, against 14 and 59 (cell 15). |
| fig4c-onset-patterns, fig5d-offset-patterns | blocked: metadata_insufficient | There are no pattern labels and the paper gives no numerical rule for them. |
| fig4d-sn-power-laf-has, fig4e-coherence-laf-specific, fig4e-preictal-coherence-has-higher | blocked: metadata_insufficient | These need the onset labels. |
| fig5e-sn-power-postictal, fig5f-coherence-postictal-increase, fig5f-bs-lower-offset-coherence, fig5f-postictal-coherence-no-difference | blocked: metadata_insufficient | These need the offset labels. |
| fig6b-si-power-laf-onset, fig6b-si-power-laf-above-has, fig6c-hpc-si-coherence-onset, fig6d-si-power-postictal, fig6d-si-power-arr-lower, fig6e-hpc-si-coherence-arr-postictal, fig6e-hpc-si-coherence-rhy-higher | blocked: metadata_insufficient | These need the labels and also the ECoG contacts, which no field identifies. |

That is 22 claims: 5 tested and 17 blocked.

**Archive check for the blocked claims.**
- The pinned version is the only published one. It has 10 NWB assets and no sidecar, annotation or video files.
- Session descriptions are empty in the two asset records I opened, and `relatedResource` is empty.
- Cells 5 and 6 show no intervals, no processing modules, and every location as "unknown".
- No blocked claim can be tested as its criterion is written. A label-free pooled test of SN power, post-ictal against offset, is possible and would bear on fig5e, but it would not test that claim.

## B. Problems

1. **[affects a conclusion]** `rings_used`, `live_contacts`, cells 9, 10, 19 and 30. The paper averages the three contacts of a level and mentions no contact exclusion.
   - The main analysis drops contacts by the author's own |r| ≥ 0.5 rule. This removes 8 or 9 of 24 contacts in NHP 2 and changes which rings are used between recordings: the odd pair is (39 41 43)−(51 53) in most files and (35)−(51 53) in 004 and 005.
   - The literal reading, "outermost rings, all contacts", turns fig3b into **not reproduced**. It is listed only as a variant, run at one setting, with no p values or means.
   - Excluding dead contacts is reasonable, but the reversal should be reported with the outcome.

2. **[affects a conclusion]** Cell 18, main reading. The claims file leaves the readings open without ranking them, so choosing one is the author's assumption, and it is stated as one. It decides fig2e-sn-power-offset. That the choice "was fixed before the tests were run" cannot be verified.

3. **[affects a conclusion]** `friedman`, `higher`, cell 22. Direction is taken from mean rank, while Figure 2E and S1 Table report means. For fig2e-hpc-power-onset, requiring the mean to rise too makes the main reading partially reproduced (28 of 32 rank readings stay reproduced). The notebook discloses this, and the outcome should carry the caveat.

4. **[affects a conclusion]** `measure(hpc="lead")`, cells 17 and 18. chan5 is treated as the chronic HPC lead, described as "the only lead contact that can be told from the signal".
   - Nothing in the files separates the lead from the two ECoG contacts, so chan5 could be an SI contact.
   - chan5 is also the NHP 2 marking contact. Under this reading the onset rise is partly built into the marks (higher in 38 of 39). Cell 17's statement that this does not apply to NHP 2 is wrong for the lead reading.
   - All 6 "reproduced" readings of fig2e-hpc-power-offset come from this reading, so they are weak evidence.

5. **[affects a conclusion]** `mark`, cells 14 to 16. Marks need the 5-45 Hz RMS to exceed 4 times the median, which can come late for low-amplitude fast onsets that grow gradually.
   - In my synthetic test, an 18 Hz ramp starting at 200 s was marked at 208.75 s. A step onset was marked correctly. The size of the delay depends on the ramp I chose.
   - Late marks would put early ictal activity in the pre-ictal period and shift the onset period. The paper calls most seizures LAF, so this could contribute to the NHP 1 coherence null.
   - Thresholds 3 and 6 leave the outcomes unchanged, which limits the concern. The notebook does not discuss the bias.

6. **[does not affect a conclusion]** `HPC_PARITY`, cells 12 and 13. The NHP 2 electrode assignment is weakly supported.
   - The even electrode has the larger bipolar signal in 25 of 39 seizures.
   - By the per-contact amplitude in the same table, the odd electrode is larger in 4 of 6 recordings (001, 004, 005, 006). The text does not mention this.
   - Exchanging the electrodes in NHP 2 leaves all five main outcomes unchanged. The NHP 1 assignment is well supported (14 of 14).

7. **[does not affect a conclusion]** Cell 30. The four coherence means being "within tolerance" is weak evidence. With independent noise, `spectra` gives a coherence of about 0.40 with 3/5 tapers and 0.53 with 2/3 tapers. The notebook reports no such floor. The paper's lowest values (0.41 to 0.44 for HPC/SI) lie below the 2/3 floor, which favours the 3/5 reading.

8. **[does not affect a conclusion]** Cell 30. S2 Table reports NHP 2 coherence at 1-7 Hz falling at onset (0.60 to 0.55, p < 0.05). The notebook finds no change (0.554 to 0.561, p = 1) and does not point out the difference. S2 Table also marks NHP 1 post-ictal coherence at 13-25 Hz as higher, while here it is lower (p = 0.051).

9. **[does not affect a conclusion]** Cell 19. Post-ictal HPC power in NHP 1 falls to 0.03-0.07 of pre-ictal, against 0.86, 3.8 and 18 in S1 Table. This large mismatch is printed without comment. It suggests the marks, normalization or contacts differ from the authors', and post-ictal ranks enter every Friedman test.

10. **[does not affect a conclusion]** Cells 15 and 17. NHP 2 has one recording day and 40 detected seizures against 59. The notebook does not say that the deposit may lack some of the NHP 2 seizures. The NHP 2 tests use 39 seizures, one day and one electrode placement.

11. **[does not affect a conclusion]** Cell 3. Samples at the ADC limit (1177 in session 001, 3859 in 006) are counted but not excluded from the whole-recording mean and SD. The notebook does not check whether any fall inside an analysed period.

12. **[does not affect a conclusion]** `by_reading`. Tukey's test appears in the tables but is never passed through the criteria. From the printed main-reading p values it changes no outcome. For fig2e-sn-power-onset, NHP 1 at 8-12 Hz becomes 0.062, which is still partial.

13. **[does not affect a conclusion]** NHP 1 stores one contact per ring, so the three-segment average cannot be made. In the July files the SN pair is (34)−(46), not the outermost rings. Both are stated.

**Claims file against the paper.** I found no misreading that changes a test. Every quote is in the paper's text, and the entries I compared with S1 to S6 Tables agree. The recomputed chi-square values for Figure 4C match (p = 0.75 and 0.89).

**Code checks that passed.**
- `dunnett_p` returns about 0.05 at standard critical values.
- The rank test's family-wise error on null data was 0.038 at n = 14.
- The period windows are placed correctly. The "centre" reading leaks slightly into the neighbouring period, as its definition implies.
- Reported numbers derive from the loaded data, and the S1 and S2 Table values are used only for comparison.

## C. What I could not check

- **Quality of the marks.** Cell 16 shows 6 of the 53 used seizures, on the marking contact only. Plots of all 53, with both bipolar signals and a spectrogram, would allow it, as would results with the start mark shifted 1 to 5 s earlier.
- **Why fig3b fails with all contacts.** This needs the full p value and mean tables for that variant, and the variant run over all 16 settings.
- **Which part of fig2e-sn-power-offset fails under extract normalization.** This needs the per-animal p values for each setting, not only outcome counts.
- **Identity of chan1, 3, 4, 5, 7 and 9.** A correlation matrix and example traces for these channels in NHP 2 would help. The notebook prints a matrix for one NHP 1 file only.
- **Clipping inside analysed periods.** This needs a count of ADC-limit samples per seizure and period.
- **Figure-based statements in the claims file.** These include the contact pair in Figure 1A, the nine columns in Figure 3A, and marks and pie charts. The figures are not under `paper/`.
- **When the main reading was fixed.** No output can show this; it would need a dated record.
