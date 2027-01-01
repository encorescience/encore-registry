**Materials checked:** the notebook, `tgf344.py`, `moradi-2023.yaml`, the paper and its supplement, and the OpenNeuro API.

I tested the helpers on synthetic data:
- **Exact or near-exact matches:** VR-d, ISI-d and ES-d match brute-force calculations. `spectrum` matches direct Welch to 1e-10, except the unused 0 Hz bin. `coupling` recovers imposed phases with the stated sign convention.
- **`sort_spikes`:** all three modes recover high-SNR (signal-to-noise) ground-truth units.

## A. Outcomes

These follow the claims file's criteria. I count 28 claims: 14 reproduced, 11 partially reproduced, 3 not reproduced, 0 blocked. "auto" is the notebook's deciding sort (seed 0).

| Claim | Outcome | Reason |
|---|---|---|
| fig1-gamma-separates-groups | reproduced | Both gamma overlaps are below delta and theta under both readings: (a) 0.279 and 0.195 against 0.325 and 0.719; (b) also holds. The slow gamma margin over delta is small. |
| fig2-broadband-trend | reproduced | TG is below WT in 4 of 4 bands and at 100% of frequencies from 1 to 100 Hz. |
| fig2-delta-no-difference | not_reproduced | U = 16, exact p = 0.0441, below 0.05. This is borderline: the channel median gives p = 0.104. |
| fig2-theta-no-difference | reproduced | p = 0.246. Means of 1.430 and 1.146 are within tolerance. |
| fig2-slow-gamma-reduced | partially_reproduced | p = 0.00025 and TG is lower. The WT mean of 0.159 is outside 0.13 ± 0.008. |
| fig2-fast-gamma-reduced | partially_reproduced | p = 6e-5 and TG is lower. The WT mean of 0.0575 is outside 0.048 ± 0.0024. |
| fig3c-fast-gamma-mi-reduced | partially_reproduced | Reading (a): 10.84 vs 5.31, p = 0.0028, TG mean just outside tolerance. Reading (b) is also partial. The code's absolute z would reproduce it. |
| fig3c-slow-gamma-mi-reduced | partially_reproduced | Reading (a): 9.61 vs 3.31, p = 0.0012, TG mean outside tolerance. Reading (b) is also partial. |
| fig3b-gamma-phase | partially_reproduced | The readings differ, and I adopt (a) because the Methods average over channels for Figure 3. Fast gamma is at 70° and holds; slow gamma is at −29° and fails. Reading (b) gives not reproduced. |
| figs2-channel-mi-higher-in-wt | reproduced | Slow gamma 9.62 vs 3.31, fast gamma 10.84 vs 5.31. |
| fig4-all-bands-best-gamma-removal-drops | reproduced | All three classifiers agree. All four bands vs theta and delta: RF 94.4 vs 61.1, SVM 88.9 vs 27.8, k-NN 83.3 vs 50.0. |
| disc-theta-delta-near-chance | reproduced | The mean is 46.3%, 3.7 points from 50%. It hides an SVM at 27.8%, and leaving out whole rats gives 38.9%, which fails. |
| disc-lfs-rf-highest | reproduced | RF is highest at 94.4%, and the averages span 8.4 points. One of five RF seeds gives only partial. |
| fig4d-gamma-importance | reproduced | Both gamma bands exceed delta and theta under both readings and all seeds. |
| table1-lfs-rf-accuracy | partially_reproduced | Total is 94.44%, but TG 100 and WT 85.7 are outside tolerance. The error is a WT session, not a TG one. |
| figs5-one-session-per-rat | reproduced | Day 1 gives 100% for RF, SVM and k-NN (k = 1 or 3). Only 33 to 82% of the 108 combinations do, depending on the classifier. |
| methods-unit-counts | not_reproduced | Found 20 TG and 7 WT; kept 18 and 6 (paper 36/19 and 29/18). No configuration passes. |
| fig5-vrd-tg-inconsistent | reproduced | WT has the lower mean and SD at every tau and seed. See B2. |
| fig5-isi-es-similar | partially_reproduced | The readings differ, and I adopt (a), the pairs Figure 5 displays: ISI p = 0.091, ES p = 0.0125. Reading (b) gives not reproduced. Seeds 2 to 4 give reproduced. |
| methods-pca-variance | partially_reproduced | 3 of 6 values are within tolerance. ES-d in TG is 33.7 against 72.7. |
| fig6-vrd-wt-cluster | reproduced | WT spread is smaller. k-NN is 87.3 for VR-d, against 66.8 and 61.8. |
| fig7a-vrd-best-isi-worst | partially_reproduced | At tau 10 s, VR-d is best for all three classifiers, but ES-d (62.3) is below ISI-d (64.4). |
| fig7c-wt-accuracy | not_reproduced | VR-d SVM in WT is 0 to 33%, not 100%. ISI-d and ES-d are both 0, so the order fails. |
| fig7b-tg-accuracy | reproduced | This holds only at tau 10 ms (TG maximum 97.5, WT 100). Sort seeds 1 to 3 give partial. |
| disc-isi-genotype-dissociation | reproduced | TG 76 to 98%, WT 0% for all three classifiers. This is mostly a bias towards answering TG. |
| disc-vrd-over-80-others-chance | reproduced | VR-d's best is 100%. ISI-d and ES-d average 63.3%, within 10 points of 58.8%. See B3. |
| table1-hfs-rf-accuracy | partially_reproduced | The total matches at some tau, but not all values do together. RF seeds 2 and 4 would give reproduced. |
| table1-stacked-perfect | partially_reproduced | Reading (b) at tau 10 s gives 100%, but each level-one model also scores 100% on these 11 sessions. Leave-one-out gives 72.7%, with WT at 0%. |

**Chance level:** the paper gives none. The claims file uses 58.8% (10 of 17 sessions). In the notebook's 11 sessions, always answering TG gives 72.7% (cell 72).

**Archive:** the notebook treats no claim as blocked. The API confirms that 1.0.0 is the only snapshot and that it has 20 EDFs. It contains no spike trains.

## B. Problems

1. **[affects a conclusion]** `sort_spikes`, cells 49 and 51: the peak detector is not the one the paper names.
   - Cell 49 says `auto` "follows the Methods". The Methods name "the global peak detection algorithm", while `auto` uses the geometrical one. Only the helper docstring says so.
   - The `global` variant gives 0 units in the 15 sessions where it completed, fails on two and is not run on TG2_D2. The notebook does not explain this.
   - On my synthetic data `global` finds units about as well as `auto`, so zero everywhere needed investigating.
   - Under the Methods' own detector, none of the 11 other spike claims could be computed.

2. **[affects a conclusion]** `NOISY`, `keep_units`, cells 51, 56 and 62: likely noise units may drive the VR-d results.
   - The helper says TG2_D2 has a noisy stretch with about 5000 detections/s. The notebook's data check never mentions it.
   - Kept TG units include 146,554 spikes (TG1_D1) and 135,559 (TG2_D2), about 150 to 160 Hz.
   - VR-d grows with spike count, so these could produce the TG "inconsistency" and spread. No run leaves them out.

3. **[affects a conclusion]** Cells 52 to 54: fitting a PCA per genotype leaks the label into the features.
   - The claims file prescribes this, and the notebook tests it properly.
   - With shuffled genotypes, RF on VR-d still averages 87.5%. One shared PCA gives about 64%.
   - So "reproduced" for the VR-d accuracy claims does not show that genotype can be decoded.

4. **[affects a conclusion]** Cells 51 to 76: the spike outcomes are unstable.
   - They rest on 6 WT units from 3 sessions, and on 4 WT units from 1 session under seed 1.
   - Outcomes change with the sort seed for fig5-isi-es-similar, pca-variance, fig6, fig7a, fig7b, vrd-over-80, table1-hfs and stacked.

5. **[affects a conclusion]** Cells 32 and 58: the two readings disagree and the cells print both without adopting one. The criteria require the author to state an assumption. It may be in the removed conclusion cells.

6. **[does not affect a conclusion]** Cell 51: sorting crashes with a `TypeError` on TG3_D2 and TG3_D3, and these count as zero units. No retry without the seven channels above 1 mV SD was made. The count claim would fail anyway because of WT. The effect on the other spike claims is unknown.

7. **[does not affect a conclusion]** `lfp`: second-order sections replace the code's transfer-function filter, and the notebook does not say so.
   - The choice is sound: in SciPy the transfer-function form diverged on my test signal.
   - It might contribute to the higher WT gamma means. I could not test MATLAB's behaviour.

8. **[does not affect a conclusion]** `run_all`, cell 49: "run under five seeds" is untrue for TG2_D2. Its first sort is reused, which understates the spread.

9. **[does not affect a conclusion]** Cells 5 and 8: the notebook says there is no behaviour stream. The snapshot has a `_video.avi` for every session.

10. **[does not affect a conclusion]** All group tests treat sessions as independent, although they come from 3 WT and 5 TG rats. This is the paper's design. Leaving out whole rats drops the LFS RF to 83.3%.

11. **Claims file, reported and not corrected:**
    - **[affects a conclusion]** Section (D) omits the Methods' "global peak detection" (see B1).
    - **[does not affect a conclusion]** It cites k = 1 to 9 as tried, but not the Results' "k from 3 to 13".
    - **[does not affect a conclusion]** fig3b calls channel averaging open, although the Methods state it for Figure 3.

## C. What I could not check

- **Why `global` finds nothing:** peak counts, thresholds and cluster counts before cleaning, per session.
- **Whether sorted units are neural:** waveforms, amplitudes and firing rate over time, mainly for TG1_D1 and TG2_D2.
- **How much noise units drive VR-d:** cells 56, 62 and 52 rerun without units above about 50 Hz, or without TG2_D2.
- **The TG3 failures:** the full traceback, and a sort without the bad channels.
- **The filter's effect on gamma means:** band powers using the original MATLAB filter.
- **Claims about the authors' code, and Figures 1 to 8:** neither was in my materials. I relied on the claims file for details such as the dropped channels 7, 9 and 14, and for the bars read from Figure S5.
- **Real-data numbers:** I did not re-run the notebook, as instructed.
