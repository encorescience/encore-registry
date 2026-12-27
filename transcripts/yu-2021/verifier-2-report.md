# Verifier report, round 2: Yu et al. 2021, FIGSHARE:14150336 v2

I counted 48 claims and 48 outcomes with matching ids: 9 reproduced, 1 partially reproduced, 3 not reproduced and 35 blocked. I worked from printed outputs, `tfus.py`, the claims file and the paper text, and re-ran nothing. Cell numbers are 0-based positions in the round-2 notebook. `docs/protocol.md` was not supplied.

## 1. Outcomes and assumptions

I agree with all 48 outcomes.

| Claim | Agree | Assumption stated and reasonable? |
|---|---|---|
| fig5ab-unit-classes, fig5a-rsu-prf-effect, fig5b-fsu-no-prf-effect, fig5c-interaction, fig5e-sshk100-rsu-no-effect, fig5f-sshk100-fsu-no-effect | yes, reproduced | None flagged, none needed. The script as written gives the same outcomes for the five rate claims (cell 22, cell 40). |
| fig5a-rsu-posthoc | yes, reproduced | Yes. The printed p-values are read as uncorrected, and the match in cell 34 supports this. |
| fig5eg-sshk-unit-classes | yes, reproduced | Yes. The durations are taken as unscaled, with 99.7% and 99.4% agreement with the labels (cell 43). |
| fig5gh-sshk43-no-effect | yes, partially reproduced, low confidence | Stated and defensible. It departs from the most literal reading of M2, where the deposited code is the main result. That reading gives "reproduced". |
| supp6ad-firing-only-with-tfus | yes, not reproduced | Yes. The claims file sets the rule, and the claim fails in both windows and on both time scales (cell 55). |
| fig3a-mua-time-locked | yes, not reproduced (SSHK part) | Yes. The dependence on the bin is stated. |
| arf-range | yes, not reproduced | None flagged. The missing Supplementary Table 1 is disclosed. |
| safety-low-mi-and-heating | yes, reproduced | None flagged. |
| The 35 blocked claims | yes, data_missing | Not applicable. |

**Claims file against the paper**
- M6 and fig5gh still omit that the Figure 5e–h legend describes the Kruskal-Wallis tests as "with Bonferroni correction". The Figure 6b text and legend use similar wording. The attempt handles this openly.
- I found no other misreading that affects a tested outcome.

## 2. Statements against the outputs

The numbers in the "Result" cells, the Summary, the README and the outcome notes match the outputs, with these exceptions.

**Not supported, or worded too strongly**
1. Cell 17: "No unit shares spikes with a unit of another animal." Cell 14 prints a largest shared fraction of 0.0119. It should say that no unit shares more than 1.2% of its pre-onset spikes.
2. Cell 21: the three SSHK groups respond at the same delay, "which supports the scale".
   - This supports the relative scales between groups. It does not support the absolute 0.1-sample scale, because any common factor would keep the alignment.
   - The equal 0.135 ms shortest intervals (cell 18) have the same limit.
   - Cell 19 and finding 14 correctly say the absolute scale is not known.
3. Cell 66: the fig5a and fig5c effects come mostly from the end of the window, "which on the restored scale lies after the ultrasound".
   - The first half holds whatever the absolute scale. The first 67 restored ms are the first 49.6 deposited ms, and the interaction is absent there (cell 40).
   - The second half depends entirely on the assumed absolute scale. The Summary does not say so, although cell 32 does.
4. Cell 53: "The outcome rests on the choice of own trials (assumption)." This is incomplete, because cell 52 shows other readings that change the result:
   - RSU p is 0.152 with the ratio per trial over 67 ms, and 0.0952 with z-scored classes.
   - FSU p is 0.00191 with the ratio per trial over 50 ms.
   - Neither the conclusion nor the record's note mentions these.
5. Cell 59 and the fig3a note call animal 2's shank shams "flat". They are 0.93 and 0.80 times baseline (cell 58), so they are below baseline.
6. Cell 4 and finding 8 give "for example 184 and 503" trials within one recording. Cell 3 prints only overall trial counts and the number of mixed recordings, so this pairing is not shown.

**Omissions**
- Cell 13 prints two pairs of SSHK_100 units from different recordings sharing 20% and 20.9% of spikes. No text or finding mentions them.
- On restored time, three tFUS recordings rise in the first 50 ms at each PRF (cell 58). Cell 59 reports only that no animal shows the full pattern at both PRFs.
- On restored time, tFUS FSUs rise in the first 50 ms (64.7 ± 4.2 against 57.9, cell 55). Cell 56 does not say so. The criterion concerns RSUs, so the outcome stands.

**Not checkable from the notebook**
- The 503 errors when fetching Source Data.
- The isoflurane level in "the archive's description" (finding 9). The README level is in cell 6.
- The question said to be in `questions/yu-2021.yaml`.

**My round-1 reasons in the record**
- They are faithful and close to my wording, with `agrees: true` correct throughout.
- One omission matters. The fig5gh entry gives my Bonferroni point without my conclusion: the printed p-values for 5e and 5f are uncorrected, so I kept the uncorrected reading.
- Problems 4 (R script), 8 (short intervals) and 9 (duplicate search) have no recorded response, although the notebook now addresses all three.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Script as written against own trials | Resolved. Both results are stated (cells 23, 53). |
| 2. The 76 copies | Resolved. The result without them is stated, as is "not good evidence for or against". |
| 3. Dependence on the 50 ms bin; late tFUS onset | Bin dependence resolved. The late onset is still unexplained, and this is disclosed. |
| 4. R script not shown | Resolved (cell 6). It uses `kruskal.test` with no correction, and leaves the Wilcoxon tail and the ANOVA open. |
| 5. supp6ad and fig3a without the copies | Resolved (cells 55, 58). |
| 6. Circular labels; z-scored failure | Resolved (cells 29, 44). |
| 7. Fragile absence results | Resolved. The animals are named (cells 38, 47, 50, 66). |
| 8. Doubtful single units | Resolved (cell 16, finding 3). |
| 9. Duplicate search across animals | Resolved (cell 14), apart from the wording in item 1 of section 2. |
| 10. Bonferroni wording | Resolved in the attempt: p × 2 = 0.043, p × 4 = 0.0861. The claims file is unchanged. |
| Requests: script and README printed, sample-grid check, p per omitted animal, exact and asymptotic p | All done (cells 6, 18, 31–52, 34). |

**What remains that bears on a conclusion**
- **fig5gh:** the result changes with own trials, copies, time scale, rate formula and correction. On restored durations without the copies, both classes show an effect (p = 0.0167 and 0.000338). The outcome label should carry little weight, and the conclusion should add the readings in item 4 of section 2.
- **Absolute time scale:** it is assumed, not measured. `time_step` tries only four candidate steps, so "largest step" means the largest of those four. Whether the tFUS response falls inside or after the ultrasound stays open. No outcome depends on it.
- **Onset alignment:** the late tFUS onset, 45 ms against 5 ms under SSHK_100, cannot be checked without a stimulus record. It bears on supp6ad and fig3a.
- **Supplement and Source Data:** neither was available. They bear on arf-range, supp6ad and possibly some blocked claims.

## 4. Findings rated `critical`

Two findings are rated `critical`: numbers 1 and 14.

**Finding 1 (76 SSHK_43 units are SSHK_100 units with altered times)**
- **Shown:** yes. It names `finding-scaled-copies`, which is cell 12. That cell prints:
  - 76 pairs, in animals 1, 2, 5, 6, 8, 9 and 10;
  - all pre-onset spikes, IP and AHP identical;
  - a post-onset ratio of 1.12500 throughout, with no trial where SSHK_43 has more spikes;
  - 54 pairs under another PRF, and 35 going from RSU to FSU.
- The link between 1.125 and the two time scales comes from cell 18, not cell 12: (1/12)/(2/27) = 1.125.
- **Limit:** the outputs show the same units filed twice. The fewer late spikes fit SSHK_43 being the truncated copy, but they do not prove which condition was really recorded.
- **Rating:** `critical` is right. One unit is deposited as two, under different conditions and often different PRFs and labels, and nothing in the files says so.

**Finding 14 (different time scales before and after onset)**
- **Shown:** yes. It names `finding-time-scales`, which is cell 18. That cell prints:
  - all 1,503 units assigned a pair of steps, with one pair per recording;
  - ratios of 0.9, 0.8 (292 units) and 0.741 (233 units);
  - matching ratios from shortest intervals (0.900, 0.800, 0.741) and from rates around onset (0.892 to 0.904, 0.792, 0.747);
  - the split by PRF in SSHK_43, with `SSHK43_Animal6_PRF300` the only exception.
- The README's silence on scaling is shown in cell 6. The window lengths are correctly presented as conditional.
- **Rating:** `critical` is right. Times before and after onset are on different clocks with no notice. Normalized rates are biased everywhere, and comparisons across PRFs in SSHK_43 are confounded. Comparisons across PRFs within tFUS and within SSHK_100 are unaffected.

**Versions**
- Both findings list versions 1 and 2, and neither gives `fixed_in`.
- The outputs show the problems only in version 2 (cell 1). Version 1 rests on the statement in cell 0 that both versions hold the same file with the same MD5. No output prints the version 1 listing, so printing it would close this.
