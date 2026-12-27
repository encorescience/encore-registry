## 1. Outcomes

The claims file has 30 claims and the attempt record has 30 outcomes: 12 reproduced, 3 partially reproduced and 15 blocked. **I agree with all 30.** The README and Summary tables match the record.

I recomputed the subject-level t-tests and correlations from the rounded per-subject table (cell 17). They agree with the notebook, within the effect of rounding. I could not recompute the ANOVAs, the hemisphere tests or the trial-level variants from that table.

| Claim | Outcome | Basis |
|---|---|---|
| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 22: BF+0 0.352 and 0.580 |
| `fig2ab-isi-similar` | reproduced | Cell 26: BFincl 0.24/0.162 (patients), 0.353/0.192 (controls) |
| `fig2-hemispheres-similar` | reproduced | Cell 29: 0.478/0.417, 0.81/0.667, paired 0.551 |
| `fig2c-sici-reduced-in-pd` | reproduced | Cell 32: BF+0 3.57, a thin margin over 3 |
| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 35: 0.488 and 0.727 |
| `fig3a-sst12-lower-in-pd` | reproduced | Cell 38: BF-0 7.98e4 |
| `fig3b-deficit-not-item-specific` | reproduced | Cell 42: 4.09e9, 8.27e3, 0.00686 |
| `anosmia-proportions` | partially reproduced | Cell 45: 51.1% matches; 5.7% is outside 9.3 ± 0.93 |
| `fig3c-sst12-updrs-no-correlation` | reproduced | Cell 48: 0.552 and 0.351 |
| `fig4a-sici-sst12-all` | reproduced | Cell 51: 1.46e4 and 5.55e3 |
| `fig4b-sici-sst12-patients` | reproduced | Cell 55: 38.4 and 39.1 |
| `fig4c-sici-sst12-controls` | reproduced | Cell 58: 34.6 and 10.6 |
| `supp-facilitation-not-increased` | reproduced | Cell 61: 0.217 and 0.0954 |
| `supp-icf-sst12-correlation` | partially reproduced | Cell 64: all-subject Pearson BF-0 is 3.09 to 3.10, above the maximum of 3 |
| `supp-sicf-sst12-correlation` | partially reproduced | Cell 67: patients' r is -0.237 or -0.318, outside -0.27 ± 0.027 |
| `fig4d-sici-sst12-levodopa-naive` | blocked (metadata insufficient) | Cells 8 and 10: no treatment field, and no prefix marks 20 patients |
| `tables1-groups-matched` | blocked (data missing) | Cells 7 and 8: no age or gender |
| `sici-lateralized-updrs-no-correlation` | blocked (data missing) | Cell 8: only the total score |
| The other 12 (`figs1a` to `figs1d`, both `partial-age`, `fig5a`, `fig5b`, both `fig5cd`, `supp-pd-not-moderator-facilitation`, `supp-only-sici-predicts-sst12`) | blocked (data missing) | Cells 7 and 8: no age, which each criterion needs |

**Assumptions.** No outcome in the record carries `assumed: true`. The assumptions are stated as deviations instead, and they are reasonable:
- **State codes and pooling of states 1 and 8:** well supported by cell 4.
- **Target hand:** well supported by cell 5, except for PD41's more-affected recording (ratio 1.8).
- **ICF claim:** its outcome depends on the PD41 choice (cell 19), so it has the strongest case for the flag. The record discloses the dependence in full. I was not given `docs/protocol.md`, so I cannot say whether the flag is required.

## 2. Text against the outputs

No number in a "**Result:" conclusion, the Summary, the README or the outcome notes contradicts the outputs. These passages are incomplete or loosely worded:

1. **SICF, cell 71 and the record's notes.** "No single interval gives the six printed values, and neither does either test state alone or the median." This is true, but two of these variants would meet the claim's full criterion (cell 67):
   - **1.4 ms interval alone:** patients' r = -0.277 (BF-0 1.85) and tau = -0.218 (3.31). All-subject BF-0 is 0.112/0.193 and controls' is 0.131/0.145. Neither the notebook text nor the record says this.
   - **Test state 8 alone:** r = -0.270 (1.7) and tau = -0.237 (4.96), with both absences holding. The record's notes say so, but cell 71 does not.
   - The main analysis still follows the claims file, so "partially reproduced" stands. The text should say that it depends on the pooling.
2. **Deviations, repeated under most tested claims.** "States 1 and 8 ... are pooled, which gives the '12-14 trials for the test stimulus'". Cell 4 shows a median of 14 and a range of 14 to 18. Pooling fits the paper far better than one state alone, but some recordings exceed its range. Cell 6 has the same wording.
3. **README.** "The recording with the least clear target hand was also run with the other hand and left out". Cell 19 leaves out the whole subject PD41, not only that recording.
4. **README.** "It takes about two minutes". The execution timestamps span about 75 seconds, of which about 46 are the loading cell.
5. **Cell 13 (not a conclusion).** The labels "would make most patients left-handed". Cell 11 gives 21 of the 39 patients whose thresholds differ, which is under half of all 45. The Summary and the finding give the correct "21 of 39".

**Round-1 reasons.** The record gives my reasons faithfully, in my wording or close paraphrase, and attaches my numbered problems to the right claims. The only changes are dropped cell numbers and small joining edits. The numbers in the responses match cells 10, 19, 67 and 69.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, SICF mismatch | Open. Cells 17, 67, 69 and 70 add the diagnostics I asked for. The cause is still unknown, and the question goes to the paper's authors. |
| B2, pooling states 1 and 8 | Resolved. Stated, with single-state variants shown. |
| B3, whether age belongs in the ICF and SICF moderation models | Open. The record says it is put to a reader; I was not given `questions/ammann-2025.yaml`. |
| B4, "in every recording" | Resolved. Cell 6 is corrected and cell 4 lists the five exceptions. |
| B5, PD41's target hand | Resolved. Cell 19 shows that only the ICF outcome changes. |
| B6, RMT side labels | Resolved. Disclosed, and only the mean is used. |
| B7, circular support for matching | Resolved. The sentence is removed. |
| B8, small SICI differences | Resolved as disclosure. The Summary calls them unexplained. |
| C, levodopa-naive prefixes | Resolved. Cell 10 shows no prefix is a candidate. |
| C, per-subject table | Resolved. Cell 17 supports my recomputation. |
| C, raw-data steps | Still unchecked by me. I did not download the data. |

**What remains that bears on a conclusion:**
- **`supp-sicf-sst12-correlation`:** the outcome depends on which intervals and test trials are used. The 1.4 ms result should be added to the text.
- **`supp-icf-sst12-correlation`:** the outcome depends on one recording and on a margin of 0.09 in a Bayes factor. Both are disclosed.
- **`supp-pd-not-moderator-facilitation`:** this is a possible over-reading in the claims file. Data S1 describes age as a confounder for the SICI and SST-12 models and does not repeat it for ICF and SICF. If age were dropped, the outcome would depend on the outlier: the largest BFincl is 1.53 with it and 3.75 without it (cell 73).

I found no other misreading of the paper in the claims file.

## 4. Findings

**No finding is rated `critical`**, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

| No. | Rating | Assessment |
|---|---|---|
| 1, missing variables | major | Agree. Cell 8 shows the columns; the recordings' fields are in cell 7. |
| 2, RMT side labels | major | Agree. Cell 11 shows every number stated. This is the closest to `critical`, since wrong side labels would mislead a per-side analysis. The error is inferred, the finding cannot say which labels are wrong, and the two-hemisphere mean is unaffected. |
| 3, state codes | minor | Agree. The named cell (7) shows the labels, the missing hemisphere field and 16 of 45. The key to the states and "155 of the 160" are in cell 4, which the finding does not name. |
| 4, mismatched names | minor | Agree. Cell 12 shows the eight controls. "The patients' codes carry a prefix the files lack" is too general: of its three examples, only `05_PD5_SICI` clearly shows this. |
| 5, SICF methods question | none given | Names no cell. Cells 64, 67 and 69 support it. |
| 6, 9.3% anosmia | none given | Names no cell. Cell 45 supports it. |
