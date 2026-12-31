**Verifier report, round 2: Aminoff & Tarr 2015, ds000149 v1.0.0**

Cell numbers are 0-based indices in the current notebook. From the attempt record I count 30 claims: 9 reproduced, 5 partially reproduced, 8 not reproduced and 8 blocked. The README and Summary tables match the record. `docs/protocol.md` was not in my materials, so I could not check the author's citations of it.

## 1. Outcomes and assumptions

**I agree with all 30 outcomes, one of them conditionally.**

| Claims | View |
|---|---|
| 8 blocked claims | Agree. Cell 11 shows only runs 1 and 2, the localizer and T1, with no learning scores. |
| fig2a-overlap-scene-regions, fig2a-overlap-other-regions, spid-unique-regions | Agree, not reproduced. The SPID map is empty under both FDR readings and all seeds (cells 69, 72, 75, 81). |
| scenes-more-extensive | Agree, reproduced, but trivially: 7747 against 0 voxels (cell 78). |
| fig2b-association-main-effect | Agree, reproduced and fragile: LH PPA has p = .086 without sub-01 (cell 19). |
| fig2b-sp-above-na | Agree, partial (cell 22). |
| fig2b-spid-above-na | Agree, reproduced, though only 10 of 24 combinations give it (cell 25). |
| fig2b-id-not-above-na | Agree, not reproduced under the criterion's own rule and the main rule (cell 28). |
| fig2b-no-roi-prefers-na | Agree, reproduced (cell 31). |
| pattern-association-scene-correlation | Agree, reproduced and borderline: RH PPA has p = .043, and 5 of 12 combinations give it (cell 34). |
| pattern-scenes-over-objects | Agree, partial (cell 37). |
| lh-ppa-average-gradient | Agree, not reproduced (cell 42). |
| rh-ppa-average-no-gradient, s1fig-rh-pattern-no-interaction | Agree, reproduced under a substitute rule. Both are nearly uninformative, because the LH tests are not significant either (cells 45, 51). |
| fig3a-lh-pattern-gradient | Agree with the change to not reproduced: p = .24 for both tests. Seeds give not ×3, partial ×1, reproduced ×1 (cell 48). |
| s1fig-rh-spatial-gradient | Agree, partial (cell 54). |
| fig3b-cumulative-extent | Agree, reproduced under the claim's seed. Seeds give reproduced ×3, not ×2 (cell 57). |
| fig3a-gradient-within-halves | **Agree conditionally.** The criterion is met under the claim's seed (cell 60). If the protocol takes that seed and flags disagreement, as the author says, "reproduced, seed sensitive" is right. My round-1 objection was to an unflagged result. The evidence remains weak. |
| gradient-individual-participants | Agree with the change to not reproduced: 9/14 and 5/6 (cell 63). |
| ppa-subregion-voxel-counts | Agree, not reproduced (cell 66). |
| tables2-missed-trials-runs-1-2, tables3-movement-runs | Agree, partial (cells 84, 87). |

**Assumptions.** Every outcome with `assumed: true` states its assumption, and each is reasonable.
- **Region rule (O1 b, O2 a, Harvard-Oxford labels).** Reasonable. The weak point is the lingual label, which reaches the occipital pole: 8 of 30 PPA peaks lie behind y = −75 mm (cell 15, figure in cell 16).
- **New section rule.** Closer to the Methods than the old one, since every section is now masked by the localizer. It was adopted after the earlier results were known and it changed two outcomes. The record, the notebook and the README each disclose the change; the README does not say that the earlier results were already known.
- **Cost of the new rule.** Only 6 of 15 participants have the most anterior LH section, so the section means compare different people. With complete cases, fig3b and within-halves both drop to partial (cells 57, 60).

**Claims file.** I found no misreading of the paper.

## 2. Sentences against the outputs

The numbers I checked in the "**Result:" cells, Summary, README and notes match the outputs. These sentences are unsupported, imprecise or incomplete:

1. **Summary, cell 91:** "The mean pattern of that gradient has the paper's direction".
   - This holds only for the SP minus ID difference.
   - The claim also says that ID resembles scenes most in anterior sections. In cell 40 the LH ID correlation is lowest at the anterior end (−.006) and highest at the posterior end (.161), the opposite.
   - The anterior "ID preference" comes from a negative SP correlation (−.134).
   - Cells 49, 58 and 61 and their notes should say this too.
2. **Finding 8 (regions):** "With voxels behind y = -75 mm left out, two claims that hold only in part here are met in full".
   - This is true but one-sided. The same variant lowers pattern-association-scene-correlation from reproduced to partial, because LH PPA r = .303 is out of tolerance (cell 34).
   - Neither the finding, cell 35 nor that claim's note says so.
3. **Cell 64 and the gradient-individual-participants note:** the list of variants that "would be reproduced too" omits two: "PPA before y = -75 mm" (11/14 and 6/6) and "FreeSurfer, whole" (12/15) (cell 63). Cell 49 likewise omits that the y = −75 mm variant gives partial (interaction p = .047, cell 48).
4. **Cell 55 and the s1fig-rh-spatial-gradient note:** "with … FreeSurfer labels the claim would not be reproduced". The row "FreeSurfer labels (O7)" is "not testable". The row that fails is "FreeSurfer, whole", which fills empty sections without a functional mask (cell 54).
5. **Finding 6:** "The events have 8.00 s in every run". Cell 5 computes the gap for run 2 only. Cell 7 has the same gap in support.
6. **Finding 7:** "The localizer events hold no scrambled images". Cell 5 prints only first letters, and "S" could be Scene or Scrambled. Full labels are printed only for part of sub-06 (cell 10). This is probably true but not shown.
7. **Cell 14 and the deviations:** "before any contrast of the experimental runs was looked at" and "Fixed before the contrasts were looked at". The outputs cannot show this. Cell 14 admits it; the record does not.

**My round-1 reasons in the record.** They are stated faithfully, close to my own words, and the one disagreement is recorded correctly. Three points are missing:
- Problem 6: the labelling procedure of references 49 and 50 was not run. It appears only as a deviation.
- Problem 10: the RSC and OPA labels are broader than the paper's regions.
- Problem 12: the minimum r was misprinted.

## 3. Round-1 points

**Resolved**
- **Problem 1:** the rule is replaced, and thresholds and counts are printed per section (cell 40).
- **Problems 2 and 3:** seed sensitivity is flagged and each seed's result is given.
- **Problem 4:** the substitute rule is stated beside both RH absence claims.
- **Problem 5:** run 2 alone (p = .027) and block weighting (p = .029) show that LH PPA depends on the participant, not on the cut-off run.
- **Problem 7:** the readings are crossed. The O6(b) cut-off is now in the text (cell 39).
- **Problems 8 and 9:** the readings not run are named, and the wording is limited to 4 mm and the FDR as stated.
- **Problem 10:** cell 14 now says the labels are wider than the paper's regions.
- **Problems 11, 12 and 14:** the O4 rows are removed, r is corrected to 0.82, and the tension in the claims file is stated.
- **Problem 13:** needed no change.
- **Requests:** peak coordinates, overlays, unthresholded maps and motion plots are added (cells 15, 16, 70, 88).

**Remaining, bearing on a conclusion**
1. The LH ID pattern runs opposite to the claim's wording (item 1 above). No outcome changes, because the criteria use SP minus ID.
2. All LH gradient conclusions rest on 6 participants at the anterior end, and on the section rule and seed. This is disclosed.
3. The y = −75 mm variant helps some claims and hurts one. Only the help is reported in the findings.
4. The procedure of references 49 and 50 is still not run. This is disclosed and cannot be resolved from the supplied text.
5. Cell 61 and the within-halves note say "The verifier would give partially reproduced". This should be updated to my conditional agreement above.

**Remaining, not bearing on a conclusion:** the order in which the rules were chosen cannot be checked from these files.

## 4. Critical findings

**No finding is rated `critical`.** The list has 11 findings: three major, two minor and six about the paper without a severity. I would not raise any to critical.

- **Finding 1, truncated run (major):** agree. Cell 9 shows 132 of 224 volumes and an incomplete gzip stream in both named versions. The header contradicts the content, so a user would notice.
- **Finding 2, sub-06 event order (major):** cell 10 shows it, and shows the same file in both versions. I would lean to `minor`, because negative durations make it evident and sorting by onset repairs it. Major is defensible, since durations used as given would change that participant's localizer.
- **Finding 3, missing runs and scores (major):** agree (cell 11).
- **Finding 4, event codes (minor):** agree. The swapped colour code is exposed by the responses in the same file: 1057 of 1080 green trials against 18 of 3240 red (cell 12).
- **Finding 5, empty slices (minor):** agree (cell 13).
