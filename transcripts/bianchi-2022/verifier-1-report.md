**A. Outcomes** (16 claims in the claims file; no attempt record was among my materials)

| Claim | My outcome | Reason |
|---|---|---|
| lab2-recordings | reproduced | Cells 7 and traces 350 match exactly (cell 4, 12). Input resistance under reading (a) is 159.2 MOhm, inside 141.6 ± 25.95; reading (b) gives 191.4, outside. Resting potential uncorrected is -68.0 mV, inside -67.4 ± 3.9. The observed range (-75.5 to -60.2 per series, -75.2 to -60.8 per cell) is a little wider than the stated -74 to -62, but the outcome rule does not use the range. |
| fig1-dbl-increases-with-current | reproduced | 7 of 7 cells rise under every minima × repeat × "increased" reading. Smallest rise is 9.9 mV and smallest rho is 0.926 (cell 14). Every cell's maximum is at 450 pA, with values from -44.8 to -22.4 mV. |
| fig2a-dbl-up-to-60mv | reproduced | Largest depolarization is 57.1 mV (cell means) or 64.6 mV (single trace), both inside 60 ± 6. The cell spread at 450 pA is 22.4 mV, above the 20 mV bar (cell 16). Lab 2 only. |
| fig1-ap-amplitude-unchanged | reproduced | No difference at p < 0.05 under both readings: peak_voltage p = 0.080, AP_amplitude p = 0.629. Cell-mean variants agree (cell 18). Lab 2 subset only. |
| fig2a-labs-differ | blocked (data_missing) | I queried the data proxy myself: 35 lab-2 ABF files and 2 PDFs, no lab-1 data. The one lab-1 cell in ModelDB gives n = 1 against 7, and a Mann-Whitney test cannot reach p < 0.001 with that. |
| fig2b-threshold-increases-with-current | reproduced | 7 of 7 cells have a higher threshold at their top current, under both 10 and 20 mV/ms and both repeat readings. Rises are 9.4 to 25.6 mV. Spearman rho with DBL is 1.0 in every cell. The eFEL-default variant also gives 7 of 7 (cell 20). |
| fig3a-threshold-shift-10mv | blocked (data_missing) | The 0.4 nA trace of cell 203030003_R is in neither archive (ModelDB has 0.05 to 0.35 nA). A 0.1 vs 0.35 nA proxy would test a different quantity. |
| fig3bc-conventional-model-depolarization-block | blocked (data_missing) | The model is not deposited, according to the claims file and notebook. I could not list the ModelDB mirror myself (GitHub API call failed). |
| fig4a-shift-11mv-initial-dbl | blocked (data_missing) | Same reason. |
| fig4b-nap-increases-excitability | blocked (data_missing) | Same reason. |
| fig9-synaptic-theta-lost-without-dbl | blocked (data_missing) | Same reason. |
| fig5-dynamic-model-fits-two-cells | partially_reproduced | DBL is within 5 mV at all 6 currents (largest gap 2.56 mV). Spike counts miss the "within one" rule at 0.30 and 0.35 nA (+2 each) under every reading (model nb cell 10). Cell 170518_4e cannot be run. |
| fig6-dbl-deviation-few-mv | reproduced (cell 203030003_R only) | Largest DBL gap is 2.56 mV, within both the 5 mV and 3 mV bars. Mean frequency is 43.2 Hz in the model against 41.1 Hz in the recordings (model nb cell 12). The conventional model and the other cell are untestable. |
| fig6-cells-differ-dbl-range | partially_reproduced | The pairing holds: 203030003_R has both the higher frequency (41.1 vs 21.1 Hz) and the larger range. The > 5 mV range gap (5.7 / 5.6 mV) holds only because 203030003_R's range includes 100 pA, where 170518_4e has no DBL. Over the currents where both cells have a DBL (150 to 350 pA), the cell 22 table gives 11.3 vs 9.4 mV, a gap of 1.9 mV, which fails. |
| fig7-predicted-shifts | reproduced | Using shifts at the step end: E_Na 9.0 to 16.2 mV, E_K 29.3 to 50.5 mV, kinetic shifts at most 8.4 mV with Na largest. The criterion accepts either timing. Using the maximum over the step, Ca's 9.34 mV exceeds Na's 8.96 mV, so the "Na largest" part fails under that timing (model nb cell 14). |
| fig8-ion-concentration-change | not_reproduced | At 0.35 nA the Na+ change is 4.2 to 8.0 mM and the K+ change 10.9 to 14.2 mM (expected 20 ± 2). External K+ rises 5.3 to 6.7-fold (expected 10 ± 1). Internal K+ falls 9 to 22% (expected 15 ± 1.5). This holds under both concentration readings (model nb cell 16). I re-ran it with concentrations matched to the model's own E_Na = 71 and E_K = -104 mV: Na +7.2 to 8.1 mM, K -12.6 to 14.1 mM, external K+ ×6.0 to 6.6. Same outcome. |

**B. Problems**

1. [affects a conclusion] Cell 22, fig6-cells-differ-dbl-range: each cell's DBL range is taken over a different set of currents (100 to 350 pA for one cell, 150 to 350 pA for the other). The criterion's "over the currents both cells share" also allows using only the currents where both cells have a DBL. Under that reading the gap is 1.9 mV (a) or 1.7 mV (b), and with the 170518_4 mean it is about 2.8 mV, so the claim fails. Only one reading was run. Separately, the lab-1 window is 400 ms and the lab-2 window 500 ms, and this difference was not discussed.
2. [does not affect a conclusion] Cell 18: 3 traces at 400 pA have no eFEL AP_amplitude and were silently dropped from reading (b), so n = 32 against 35. The drop is probably not random: it is likely cell 170529_2, where eFEL detection breaks. The own-onset variant with n = 35 gives p = 0.882, so the outcome stands.
3. [does not affect a conclusion] Cells 18 and 20, and fig1/fig2a: tests at trace level treat 5 repeats per cell from 2 animals as independent. The criterion asks for trace-level tests, and the cell-level variants agree.
4. [does not affect a conclusion] `dbl.ap_onsets`: it was checked against eFEL only at 10 mV/ms (median difference 0, max 2.34 mV). The 20 mV/ms reading is the author's own implementation and was not checked against eFEL with that setting; 9 onsets are missing under it. The rises are large enough that this cannot change the outcome.
5. [does not affect a conclusion] `dbl.spikes`: detecting peaks by a 20 mV prominence instead of eFEL's -20 mV crossing is the author's choice. It is justified: eFEL finds up to 130 "spikes" where the notebook finds 24 in cell 170529_2. The eFEL-default variants are shown and give the same outcomes.
6. [does not affect a conclusion] `dbl.step_window`: on an ideal synthetic step at samples 1001/6001 it returns 997/5997, i.e. 0.4 ms early. On the real data it returns 1001/6001, so the effect here is nil. Synthetic tests of `minima`, `dbl` (NaN for a single spike under reading (a)), `resting` and `steady_state` behaved as documented.
7. [does not affect a conclusion] Cell 4: the current of each sweep is inferred from its index, since no current channel was recorded. The checks support this, but 1 of 35 files has a spike count that falls with sweep index, and the notebook does not say which file.
8. [does not affect a conclusion] `dbl.py` docstring: it gives the pre-step mean as -67.6 mV, but the notebook computes -68.0 mV (stale text).
9. [does not affect a conclusion] Model nb cell 16: neither initial-concentration reading matches the model's E_Na = 71 / E_K = -104 mV (reading 1 gives E_Na 87.6, reading 2 gives E_K -81.8). My matched-concentration recomputation gives the same outcome.
10. [does not affect a conclusion] Model nb cell 14: "Na largest" depends on the timing reading. Under the step maximum, Ca's peak comes from a transient (9.2 mV at its maximum against 5.7 at the step end at 0.15 nA). The criterion accepts the end-of-step reading.
11. Claims file, where it misreads the paper:
    - fig8: the expected values (20 mM, 10-fold, 15%) are pooled over two cells. They match a roughly 65 mV K+ shift, which belongs to cell 170518_4e (the notebook's reference line gives 21.8 mM, -16%, ×9.7). Testing them against 203030003_R alone, whose shift is 30 to 50 mV, cannot succeed by construction.
    - The opening comment says the deposited model uses a 500 ms step. ttt.ses sets 400 ms, which the notebook found.

**C. What I could not check**

- Whether the 170529_2 events at 400 to 450 pA, where DBL is about -22 mV, are full APs. A plotted trace, plus the per-trace peak-minus-trough distribution, would settle it.
- Which 3 traces lacked AP_amplitude and which file had a non-monotonic spike count. Printing their identifiers would settle both.
- The eFEL version used. Printing `efel.__version__` would settle it.
- The lab-1 spike counts against the model: these were not cross-checked against the paper's Fig. 5/6, because the figures were not rendered.
- Which cell the paper shows with the larger DBL range in Fig. 6. A digitized Fig. 6 / Fig. 2A for cells 170518_4e and 203030003_R would settle it.
- The ModelDB file list, which I could not retrieve (GitHub API error). For fig6-cells-differ, adding the range over the currents where both cells have a DBL (150 to 350 pA) would have settled the outcome.
