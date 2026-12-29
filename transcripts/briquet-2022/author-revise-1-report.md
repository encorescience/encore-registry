The round-1 revision is done: one outcome changed, `fig2a-mrfp-two-photon`. The entry re-ran cleanly in 106 s with 0 check errors, and the round is recorded under `verifications`. The record now has 36 claims reproduced, 2 partially reproduced and 2 blocked.

**Changes to outcomes**
- **`fig2a-mrfp-two-photon`**: changed from partially reproduced to reproduced, with low confidence and on an assumption.
  - My first box for the granule cell layer stopped short and missed a cell-sized object, 11 µm across.
  - The object lies about 13 µm inside the layer's measured border. On two of the six borders tried it sits on the line, and the outcome would go back to partial.
- **`fig5c-sepsc-frequency-rat`**: still reproduced, but now marked as resting on an assumption.
  - The per-cell event counts the verifier asked for disagree with the authors' frequency table for two rat cells.
  - Using those counts gives P = 0.095, where the paper has 0.018. The verifier has not seen this yet, so round 2 should look at it. I raised the related finding to major.

**What I added or corrected**
- **Patient data:** the search now covers every sheet, the embedded plot and external link in the human workbook, the CSV copies and the README, in English and French. It found no age, gender or region, so the block stands.
- **Knockout mRNA:** the claim now states both of its assumptions, the detection limit and the scale. The sheet's formulas are printed.
- **Age samples:** all 17 sample names are different, so they are read as separate mice.
- **Event counts:** they fill the recording times in the Methods, which confirms the millisecond axis and that they are full counts.
- **Knockout K-S tests:** the notebook now says the binning biases P upward, and tests how much that matters. P fell below 0.05 in 2 of 1000 draws for sEPSCs and in none for mEPSCs.
- **Normality:** checks and rank tests now sit beside the t tests and calcium ANOVAs. The human firing result conflicts with the paper's own rule for choosing tests, and the notebook says so.
- **CA3 image:** the red channel is shown alone, with nuclei measured per box.
- **New findings:** there are three. No rheobase value fits the stated 50 pA steps, the 2-photon files give a different objective from the Methods, and the normality conflict above.
- **Question for a reader:** `questions/briquet-2022.yaml` asks whether Figure 2(a) needs labelled cells or only signal.

**Not done, because the deposit lacks the data**
- The qRT-PCR replicate exclusion rule could not be checked.
- It cannot be told whether the late knockout values are real amplification.
- The bright band in CA3 could not be named.
- Event detection and the current at maximum firing could not be checked, as there are no recordings.

I did not ask a reader about the knockout detection limit, since the paper itself prints 0; that question is recorded for the authors.
