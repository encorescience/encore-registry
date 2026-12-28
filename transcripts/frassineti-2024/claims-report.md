I wrote `claims/frassineti-2024.yaml` with 26 claims. The checker reports 0 problems, and nothing was committed. I did not look at the dataset's data or files.

## Text read
- **Paper:** the version of record from PubMed Central (PMC11168720), main text and Methods, plus the supplement PDF (Figures S1 to S4).
- **Figures:** the main PDF was not supplied, so I read Figures 1 to 3 as images from Europe PMC.
- **Code:** the repository the paper links to returns 404. I read the same author's `Brain-Heart-Interaction-Indexes` instead, at `f538e7a` (2019) and `99069a5` (2025, after the paper). It holds only the brain-heart model, with none of the paper's preprocessing, statistics or figure code. The two versions differ in scaling and constants.

## Claims

| | Count |
|---|---|
| Claims | 26 |
| With a quote | 25 |
| Inferred from a figure only (`fig1-htb-hf-delta-small-cluster`) | 1 |
| With statistics | 21 |
| With a criterion | 26 |
| With expected values | 0 |

The five Figure 3 claims have no statistics because the paper reports no test for them. No claim has expected values because the paper reports no effect sizes.

## Details the paper leaves open
The shared test is written out once, in the criterion of `fig1-htb-lf-widespread`.

| Open detail | Readings named |
|---|---|
| Model version and power estimate | 2019 code with Wigner-Ville power for both signals at 1 Hz (best supported), or the 2025 code as shipped at 4 Hz |
| Value for a 10-min window | median over time, or a single estimate over the window (2025 code only) |
| Cluster correction | at least 2 neighbouring significant channels, or that plus a permutation test on cluster size |
| Which 38 seizures | both full windows recorded, or also no other seizure inside them |
| Z-score span (Figure 3) | the ten minutes displayed, or all twenty; each period separately is a variant only |
| Far window and event counts (28 and 25) | ends or starts 1 hour before the seizure; one event per recording or per seizure |
| "Main functional direction" | heart-to-brain exceeds brain-to-heart, or preictal exceeds postictal |
| Right lateralization | all 16 pairs pooled, or HF to theta alone |
| Scalp regions | narrow and broad channel lists for most; one list for temporal channels |

- **Standard choices:** FIR design, EEG reference, no EEG artifact rejection, Wigner-Ville smoothing and an equivalent of the Kubios correction are marked as standard choices.
- **Cut-offs for the second reader to check:** the paper gives no numbers for "most", "almost all", "limited", "several" or "concentrated". I set those cut-offs from its wording and figures, and the partial-reproduction rules are also mine.

## Missing from the paper
- **Not given:** the list of included seizures, the visual ECG edits, per-channel p values, the seizure counts for the other window lengths, and the linked code.
- **Garbled minimum p value:** the text prints "4.07 e ; five", which I read as 4.07e-5. It is reported for comparison, not used as a target.
- **Conflicting LF-to-delta trend:** the Results say it decreases and the Discussion says it increases, so that trend is reported but not judged.
