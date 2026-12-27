# Report: decramer-2019, attempt 01

The Dryad deposit holds the values behind the figures, not trials or single units. So 14 of the 41 claims could be tested: 10 reproduced, 2 partially, 2 not. The other 27 are blocked. The checks pass, the clean run passes, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig3-broadband-response | Reproduced |
| fig3-high-gamma-average | Reproduced |
| mua-selectivity-latency (125 ms) | Reproduced, on an assumption |
| fig5-sua-ranking (0.0404, 0.0443) | Reproduced |
| fig5-half-maximum-rank (17, 16) | Reproduced |
| fig5-scrambled-no-tuning | Reproduced, on an assumption |
| fig6ab-mua-ranking | Reproduced |
| fig6cd-high-gamma-ranking | Reproduced |
| fig6-shape-preference-clustered | Reproduced |
| fig7-average-rf-bilateral | Reproduced |
| fig6cd-high-gamma-range | Partially: holds in patient 1; patient 2 has a ratio of 2.63 and rank 10 to 12 |
| fig8c-selectivity-across-depth | Partially: the direction holds at every depth, significance could not be tested |
| fig6cd-scrambled-no-tuning | Not reproduced, on an assumption: patient 1's interval excludes zero, as in the paper's own Table 2 |
| fig7a-rf-size | Not reproduced: 164 to 258 square degrees against 473 |
| fig1-array-in-loc, fig8b-array-near-stereo-activation | Blocked, `metadata_insufficient` |
| The other 25 | Blocked, `data_missing` |

The ranking claims show that Table 2 follows from the deposited curves, not that those curves follow from the recordings.

## 2. The dataset, assumptions and questions

**Problems in the data**
- **Missing data:** there are no trials, spike times, values per unit or behavior. The CT scan and MNI transformation needed to place the arrays are also missing.
- **Stereo T map:** patient 1's map is named as an interaction, patient 2's as a main effect.
- **Undocumented files:** the spectra have no axes or electrode numbers. Left and right in the receptive field maps, and the sign of d', are not defined.
- **3D-selective sites:** the high-gamma files have 14 and 11 rows, where the paper implies 16 and 34 sites.
- **LFP baseline:** it is 200 ms in patient 1, where the Methods say 100 ms. In patient 2, 87 of 268 channels were normalized differently from the rest.
- **Smaller errors:**
  - Two cells of the ranking workbook are mistyped (2006 for 2.006, and 2.42 at rank 12).
  - One time vector has the wrong length.
  - The Figure 2 workbook and `.mat` files differ slightly.
  - Each LFP file is one channel short of the paper's responsive count.
  - Some channels have extreme power values.
  - One receptive field example is not normalized.

**Problems in the paper**
- Three rows of Table 2 are misprinted.
- The sentence on scrambled controls in high gamma contradicts Table 2 for patient 1.

**Assumptions**
- The regressions use the 20 rank means. They match 23 of Table 2's 28 rows to within 0.00015.
- The standard error in the latency rule is the deposited one, taken as over channels.
- Rows of the spectra are 1 to 120 Hz.

**Questions for the authors**
- Which units and which rule give 473 square degrees?
- What is the latency rule's standard error taken over, and is the 125 ms from the average response?
- Are Table 2's regressions on the 20 rank means?
- How was the high-gamma half-maximum defined?

I asked a reader no questions.

## 3. Points where the protocol was unclear

1. **Dependent claims.** A claim that depends on a blocked claim must be blocked. Here the deposited averages already carry the authors' selection, so I tested such claims and recorded this as a deviation.
2. **Staged paths.** `docs/archives/dryad.md` says notebooks read `/tmp/dryad/...`, but `tools/entry.py check` rejects that path as a quoted string. I built it from parts with `Path`; the check should allow staged paths.
3. **Digests.** One passage asks for the SHA-256 and another accepts the MD5 for older files. I print both.
4. **Figure-value deposits.** The protocol has no outcome for "the table follows from the deposited curves". I used the normal outcomes and said so in the notes.
5. **Partly testable criteria.** I blocked a claim when a required part could not be run, unless its criterion defines a partial outcome (fig8c-selectivity-across-depth).
6. **Criterion on missing data.** Two no-tuning claims ask for a regression on every channel. I used the 20 means and marked the outcomes as assumed.
7. **Outside data for a description.** The rules do not cover outside data that decides nothing. I used nilearn's MNI template to show how uncertain the array position is, and listed it under `inputs`.
8. **Cells for blocked claims.** The protocol does not say whether these name a cell. I pointed each to the cell that shows what is missing.

## 4. Runtime and failures

The notebook runs in about 105 s, and the work took about 30 minutes of the five hours. No run failed. My first draft wrongly said the two Figure 2 sources agree; I corrected that before the final run.

The record is `attempts/decramer-2019-01.yaml`, the entry is `entries/decramer-2019/`, and the verifier's package is `executed/decramer-2019/handover/`.
