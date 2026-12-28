**Round-2 verifier report: moeinzadeh-2020-01 (Moeinzadeh et al. 2020, PhysioNet wctecgdb 1.0.1)**

Cell indices count from 0 in the re-executed notebook. Cells were added since round 1, so the indices have shifted.

### 1. Outcomes

The claims file has 16 claims, and the attempt record gives one outcome for each. I agree with all 16:

| Claim | Outcome | Assumed | Comment |
|---|---|---|---|
| dataset-composition | reproduced | – | Cell 25. |
| table1-signals | reproduced | – | Cell 28. |
| table2-diagnoses | not_reproduced | – | Cell 31. Reading (s), the criterion's, gives NSTEMI 21, AF 4, stable angina 6. |
| table3-reconstructed-precordials | reproduced | – | Cell 34. |
| table4-correlation | not_reproduced | – | Cell 37: 0 of 12 readings pass. |
| table4-sprague-geers | not_reproduced | – | Cell 41: 0 of 24 readings, and no reading has every M below 0.05. |
| fig7a-wct-amplitude | not_reproduced | yes | Cell 52. The assumptions (QRS window R ± 60 ms, first three beats, the R-peak detector) are stated and reasonable. |
| fig7b-ra-amplitude | partially_reproduced | yes | Cell 56: 0.967 against a limit of 0.968. The assumption is stated and reasonable, but the outcome depends on the QRS width: with windows of 140 or 160 ms no reading is inside tolerance (cell 48), and the outcome would be not_reproduced. The record says so. |
| fig7c-la-amplitude | partially_reproduced | yes | Cell 59. Rests on the full-cycle readings, so the QRS assumption does not matter. |
| fig7d-ll-not-negligible | not_reproduced | yes | Cell 62. |
| limb-mean-order | reproduced | yes | Cell 65: 8 of 8 readings. The outcome does not actually depend on the assumption. |
| fig6-ra-above-la | reproduced | yes | Cell 68. Rests on segment reading (b); the first-segment counts are 32 and 37. Stated and reasonable. |
| fig5-patient13-ra-dominant | partially_reproduced | yes | Cell 71. Stated and reasonable. |
| fig3-patient32-large-wct | partially_reproduced | yes | Cell 75. The assumption is that "the mean" means the mean measured the same way. It is stated and defensible, but the claims file's "(0.78 in Figure 7a)" reads at least as naturally as the fixed value 0.78, which gives not_reproduced. The record says this and asks a reader. |
| fig4-wct-polarity | partially_reproduced | yes | Cell 78: 57 positive, 29 negative, 6 neutral; patient 67 is negative (0.38). Stated and reasonable. |
| wct-p-and-t-waves | reproduced | yes | Cells 81–82. The reading (SD of the averaged WCT) follows the criterion's wording, and the assumption is stated. But the rule does not separate signal from noise: with the WCT averaged at random times it still finds waves in "most" patients (43–50 of 77 and 62–72 of 92, cell 82). Under the stricter noise readings it finds them in a minority (25 of 77 and 31 of 92). This is a weakness of the claims file's criterion, which I report rather than correct. |

### 2. Statements the printed outputs do not support

- **Cell 84 (Summary):** "checks with only checked beats, slow drift removed and QRS windows of 80 to 160 ms are shown and change no outcome." Cell 48 shows that with QRS windows of R ± 70 and R ± 80 ms every RA mean is 0.974–0.989, above the 0.968 limit, so fig7b would be not_reproduced. Cell 57 itself says the reading "leaves it with windows of 140 and 160 ms".
- **Cell 84** ("table2-diagnoses | not reproduced (matches version 1.0.0)"; "The paper's Table 2 and Table 4 match version 1.0.0"), and the same sentence in the **README**:
  - Table 2 matches 1.0.0 only under the grouped reading (g). Under the criterion's reading (s), 1.0.0 matches 27 of 32 rows (cell 31), and the notebook itself says (g) goes beyond the criterion.
  - The Sprague and Geers columns of Table 4 do not match 1.0.0: 0 of 24 readings, P 0.018 to 0.041 (cell 42).
  - The attempt record's paper finding words this correctly ("Table 4 correlations", "under the grouped reading").
- **README:** "It takes about three minutes, about two of them reading the two versions' 1080 files." Cell 85 prints a total runtime of 77 s, and each version loads in 20 s (cells 1 and 20). Two versions are 2 × 1080 files.
- **Cell 18:** "the recorded precordials V1 to V6 equal UVi minus that average to a correlation near 1." For V1 the 5th percentile is 0.675 (cell 16), and 117 records fall below 0.9 (cell 22). The README and Summary use the same wording but qualify it in the next sentence.
- **Cell 21:** "The raw signals are the same in both versions (except V2-raw …)". Cell 20 prints 1.000 for V2-Raw as well. The reconstructed raw leads added in 1.0.1 also include V1-raw (flag differences, cell 20).
- **Cell 0:** "Every data file differs between the two versions." No per-file comparison is printed.
- **Cell 12** and the record's fig7a deviation: "GQRS skips the first beat of most records … which accounts for the rest." No count of skipped first beats is printed.
- **Attempt record, fig5 notes:** "of 106 beats in 5 segments." Cell 71 searched 106 beat windows, which is 53 beats in two window types; the same cell prints "of 53 beats".
- **Cell 43 and the record (table4-sprague-geers):** "In version 1.0.0 the absolute M is 0.015 to 0.032." That range holds only for averaging over segments; other readings reach 0.049 (cell 42). Neither text says that on 1.0.0 every cleaned reading has all |M| below 0.05, which is the claim's partial tier (cell 42).
- **Assumed markers:** the README and the cell 84 Summary mark "(assumed)" only on fig6, fig3 and wct-p-and-t-waves. The record sets `assumed: true` on seven more: fig7a–d, limb-mean-order, fig5 and fig4.

Every other sentence I checked in the "Result" cells, the Summary, the README and the record's notes matches the printed numbers.

**My round-1 reasons in the record:** they are stated in my own words, close to verbatim, and each of problems 1–10 is attached to a claim. Two small omissions: the link from problem 2 to fig7a and fig4 is not carried over, and neither is my note under fig7b that ratio (y) is flagged outside tolerance.

### 3. Round-1 points

**Resolved:**
- **Point 3:** the common component is measured (cell 47). Drift removal moves the ratios by 0.04 or less (cell 48). The RA floor is explained by the bound RA/II + LL/II ≥ 1, minimum 1.000 (cell 47).
- **Point 4:** each beat used is now checked (cell 11), and a checked-beats variant is run (cell 48).
- **Point 6:** reading (s) now decides table2.
- **Point 7:** the PR baseline is now R − 110 to R − 60 ms (cell 78).
- **Point 8:** the TP overlap is counted (2 patients) and a random-alignment control is added (cells 81–82).
- **Point 9:** the release notes are printed (cell 20). They name patient061; in the files patient060 changed.
- **Point 10:** V1 is investigated (cell 22).
- **Section C requests:** plots of the beat windows (cell 49), patient lists for fig6 (cell 68), and the printed release notes.

**Resolved as documentation only:**
- **Point 2:** now finding 1.
- **Point 5:** the choice is stated as an assumption and asked of a reader.

**Still bearing on a conclusion:**
- **Version (point 1).** The claims file names no version. On 1.0.0:
  - table2 matches under (g);
  - table4-correlation is reproduced;
  - table4-sprague-geers reaches the partial tier;
  - fig7d's QRS-window means are within tolerance;
  - fig6 fails (33 to 38).

  The outcomes are correctly judged on 1.0.1, the version named.
- **fig7b** sits at the edge (0.967 against 0.968) and flips with QRS width (140/160 ms).
- **fig3** depends on how "the mean" is read.
- **wct-p-and-t-waves** follows a claims-file rule that its own null control also passes.
- **fig6** holds only under the per-patient segment reading.
- **Not checkable:** Figures 3 to 7 were not supplied.

### 4. Critical findings

Exactly one finding is rated `critical`: **finding 1**, "the 1.0.1 WCT is not the mean of LA, RA and LL".

- **Named cell (finding-wct-not-mean-of-limbs, cell 16).** Its output shows what the finding states for 1.0.1:
  - median correlation 0.623, 5th percentile 0.224;
  - 440 of 540 records below 0.9;
  - SD ratio 0.490;
  - V4 against UV4 minus the limb mean 1.000, against UV4 minus the WCT 0.888.
- **Statements shown in another cell.** Two parts are in cell 20 (finding-versions), not the named cell: that 1.0.0's WCT equals the mean (r = 1.000), and the 1–40 Hz comparison (0.978 against 0.804).
- **Versions.** `versions: [1.0.1]` is shown, and 1.0.0 serves as the contrast. There is no `fixed_in`, which is correct because no later version exists.
- **Rating.** `critical` is right. The paper says "As the WCT is the average of the limb potential, we only added the cleaned WCT" (Section 2). No header flags the difference. Any analysis of the stored WCT (fig7a, fig4, Vi = UVi − WCT) silently comes out wrong. The outputs show the signals disagree but cannot show which one is stale; the statement hedges this with "apparently".

Not asked, but I would rate **finding 9** (V1 ≠ UV1 minus the limb mean in 117 records, rated `major`) as critical by the same definition. It is the same kind of silent disagreement between signals in one record, and nothing in the files shows it.
