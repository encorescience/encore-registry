**Scope.** I read the notebook with its outputs, `goard.py`, the claims file and the relevant parts of the paper. I tested the main helper functions on synthetic inputs and queried the Dryad API. `docs/` (the protocol and the archive page) and the attempt record were not in the directory, so I counted from the claims file. It has 46 claims: the notebook tests 31 and blocks 15. My outcomes for the 31 are 12 reproduced, 17 partially reproduced and 2 not reproduced.

## A. Outcomes

"First readings" means option (a) of each open point in the criterion.

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-performance-above-chance | reproduced | With rates moved half a trial, p is 9e-17, 2e-11 and 1e-10, and d' falls 2.62, 2.12, 1.99 (cell 14). With infinite values left out, n is 8 to 16 and the p bound is missed at 0 and 6 s. That reading alone would be partial. There are 26 sessions, not 80. |
| fig1-active-neurons | partially_reproduced | Sessions, mean, total, V1 and PPC are within tolerance. fMC is 2362 against 2903 ± 290 (cell 16). |
| fig1-responsive-neurons | partially_reproduced | The authors' lists give 2957 (34.3%), with V1 and PPC within and fMC 501 out (cell 18). This counts deposited lists. The selection test run on the deposited dF/F matches under none of 8 combinations. |
| fig3-suppressed-share | partially_reproduced | Overall 29.8%, V1 53.3% and PPC 9.3% are within, and fMC 27.5% is out (39 ± 3.9). PPC is lowest (cell 20). |
| fig3a-six-response-types | reproduced | Variance is 92.6% (98 ± 9.8), the split is 4 and 2, and the four patterns are visible in the cell 22 figure. The 6 s input with peak preference gives 3 and 3 and no Stim+Resp. |
| fig3c-v1-stim-only | reproduced | Stim only is 60.6 to 65.9% in all 8 combinations (cell 24). |
| fig3c-ppc-heterogeneous | partially_reproduced | One share is within at a time: Delay 11.7% with joined delays, or Stim+Resp 46.5% with the 6 s input (cell 25). |
| fig3c-fmc-response-and-delay | partially_reproduced | Resp only is largest in all 8 combinations, but both shares are never within together. The misses are narrow: 51.72 against a limit of 51.7, and 29.55 against 29.7 (cell 26). |
| fig3c-regional-differences | reproduced | 5 of 5 orderings hold and all six types are present in each region (cell 28). |
| fig2-sustained-delay-activity | reproduced | At least 98% of PPC and fMC Delay neurons have positive slopes in both windows. 87% of the class is in PPC and fMC (cell 30). |
| disc-steady-state-delay-activity | reproduced | 79% (a) and 92% (b) meet both conditions with the SD of the mean trace. With the SD over single trials it is 23% and 36%, which fails (cell 32). |
| fig4c-enhanced-more-selective | partially_reproduced | Enhanced is higher after correction in all 8 combinations, but at most 2 of 6 medians are within (cell 34). |
| fig4d-suppressed-latency-slow | partially_reproduced | Two regions exceed 400 ms under some criterion readings, such as the single-trial SD (V1 1244, fMC 2886). First readings give only PPC (86/462/273), which would be not reproduced (cell 38). |
| fig4d-latency-differs-v1-ppc | reproduced | Corrected p is 9e-27 and 7e-10 (cell 40). With the single-trial SD, PPC has 1 to 4 suppressed neurons and no test is possible. |
| fig4d-latency-same-fmc | reproduced | The criterion's test gives corrected p = 1.0 (cell 41). This is fragile, as 11 of the 24 variants find a difference. |
| fig4e-delay-modulation | partially_reproduced | Suppressed DMI is high everywhere (0.87/0.87/0.88). Enhanced DMI does not rise: V1 0.33, PPC 0.16, fMC 0.53 (cell 43). |
| fig5b-go-preference | reproduced | 64.8/94.3/96.4%, with V1 lowest (cell 45). |
| fig5c-regional-dynamics | reproduced | All three parts hold with the last second of the delay. With the whole delay at 3 s, fMC (0.178) is below V1 (0.260), which would be partial (cell 47). |
| fig5d-latency-order | partially_reproduced | The order holds at every delay with largest p 4e-4 (× 9 is below 0.05). The modes are 10/36/302 ms against 89/244/827 (cell 36). |
| fig6a-miss-hit-correlation | reproduced | 0.478/0.051/0.041 are all within, in 1 of 36 combinations (cell 49). See B2: this probably does not survive the paper's session criterion. |
| fig6a-hit-fa-correlation | partially_reproduced | First readings give 0.295/0.449/0.470. PPC and fMC exceed V1, but V1 and PPC are out of tolerance (cell 50). |
| fig6-v1-stimulus | partially_reproduced | The peak is 1.00 at 1.4 s, but significance ends at 5.0 s and not 9.2 s (cell 54). |
| fig6-v1-choice-weak | partially_reproduced | The two peak conditions hold in 6 of 16 combinations and the intervals in none. First readings peak at 0.4 s, which would be not reproduced (cell 56). |
| fig6-ppc-stimulus | partially_reproduced | PPC is below V1 in 32 of 32. Stimulus is significant in the stimulus epoch in only 2 of 16 (1.8 to 2.6 s). First readings give no interval, which would be not reproduced (cell 58). |
| fig6-ppc-choice | not_reproduced | 0 of 16 under the adopted session rule, because the lag on stimulus fails. Choice itself is strong (0.99 at 8.4 s). The 6 s session rule gives 3 of 16 partial (cell 60). |
| fig6-fmc-stimulus-absent | partially_reproduced | First readings give no significant sample before 8 s and no later interval (cell 62). |
| fig6-fmc-choice | partially_reproduced | fMC exceeds V1 and PPC in 4 of 16 combinations, and the interval never matches. In first readings PPC is higher (0.99 against 0.92), which would be not reproduced (cell 64). |
| fig7ad-v1-stimulus-axis | reproduced | Holds in all 16 readings, both session rules and all seeds (cell 68). |
| fig7be-ppc-mixed | partially_reproduced | Holds in 8 of 16 readings, so the readings disagree (cell 70). |
| fig7cf-fmc-choice-axis | partially_reproduced | Holds in two epochs with the choice axis kept and in none with the stimulus axis kept. It never holds in the stimulus epoch (cell 72). |
| fig7-suppressed-little-coding | not_reproduced | Both axes exceed chance in all three regions. Suppressed choice peaks are not below the matched enhanced ones in V1 (8.2 against 7.8) or fMC (8.6 against 7.2) (cell 74). |

**Blocked claims: 15, all data_missing.**
- fig1s1-no-delay-movement
- fig1s2-v1-orientation-tuning
- fig1s3-weak-interneuron-signals
- fig2s1-suppressed-units-ephys
- fig8b-complete-silencing
- fig8d-local-cfos-reduction
- fig8s1-v1-inhibition-control
- fig8s1-no-lasting-effect
- fig9c-v1-stimulus-needed
- fig9c-v1-delay-response-not-needed
- fig9c-ppc-stimulus-needed
- fig9c-ppc-delay-response-not-needed
- fig9c-fmc-all-epochs-needed
- fig9d-fmc-lick-rate
- fig9s1-brief-stimulus

I checked the archive. Dryad lists one version (464) with two files, `Goard_DFF_data.zip` (542,945,419 bytes) and a 1,213-byte README. The MD5 digests match the notebook's. The file arrays shown in cell 5 are dF/F, stimulus, outcome and neuron lists only. No part of these 15 claims can be tested: the recordings have two orientations and no laser, video, spike, histology or cell-type data.

## B. Problems

1. **[affects a conclusion] Stimulus onset is probably labelled up to one sample late, and the alternative was never run** (`ONSET = 5`, cells 6, 7, 36).
   - V1 is already raised at sample 5 (6.8 against about 3.8), which is placed at t = 0.
   - 43 to 50% of V1 enhanced neurons get a latency of exactly 0 ms (cell 36), which is not physiological.
   - V1 stimulus decoding is significant from 0.0 s, where the paper has 0.2 s.
   - Cell 7 admits an error of up to 0.2 s but runs no variant. That is larger than the 10 and 15 ms tolerances of fig5d.
   - A shift near 0.2 s could take the fMC suppressed mode (273 ms) above 400 ms, changing fig4d-suppressed-latency-slow under first readings.

2. **[affects a conclusion] Two sessions that fail the paper's criterion stay in every neural analysis** (cell 10, `population`, `errors_ok`).
   - fMC-5 (d' 0.90) and fMC-6 (d' 0.82) fall below d' > 1. The Methods say such imaging sessions were discarded.
   - The notebook applies the rule only to fig1c and shows no neural result without these sessions.
   - From the per-session values in cell 49, I estimate that removing them lowers the fMC miss-hit correlation from 0.041 to about 0.031. That is outside 0.06 ± 0.02, so the only matching combination would fail and the claim would become partial.
   - They also enter the fMC decoding and Figure 7 analyses. fMC-5 sets the smallest CR count drawn (6).

3. **[affects a conclusion] The rule in cell 51 for choosing between readings is the author's own.**
   - It says the first readings decide when no combination reproduces a claim. The criteria say "under one combination" for reproduced and do not restrict partial to first readings.
   - It decides fig6-v1-choice-weak, fig6-ppc-stimulus and fig6-fmc-choice: partial by the criterion as I read it, not reproduced by the notebook's rule. The same question arises for fig4d-suppressed-latency-slow.

4. **[affects a conclusion] The session rule for error trials is a further open point that changes outcomes** (`population`, cell 51).
   - Under the "6 s" rule one combination reproduces fig6-v1-stimulus (0.2 to 9.2 s), and fig6-ppc-choice becomes partial in 3 of 16.
   - The adopted rule is reasonable, since the other leaves 87 V1 and 74 fMC neurons, too few to draw 100.
   - Part of its stated justification is that it gives the paper's Figure 6A correlations. That is selection by the outcome of another claim, and it favours fig6a-miss-hit-correlation.

5. **[affects a conclusion] The selection test does not recover the authors' lists, and this is not followed up** (cell 18).
   - The paper required significance in both signals, so a correct test on the corrected dF/F alone should contain nearly all listed neurons. It finds 42 to 89% of them, and about half of what it finds is not listed.
   - Either the test details, the onset or the identity of the deposited signal is wrong.
   - fig1-responsive-neurons therefore rests on the lists, not on a reproduced selection.

6. **[affects a conclusion] 541 fMC neurons are missing from the deposit** (cells 8, 16). About 93 suppressed and almost no enhanced neurons are missing relative to the paper. This drives the fMC misses in the first three neuron-count claims and weakens every fMC suppressed result, including the "no difference" in fig4d-latency-same-fmc.

7. **[affects a conclusion] Latency results depend on a weak threshold** (`latency`).
   - The adopted SD comes from 5 samples of an averaged trace. In my test, autocorrelated noise with no response got a latency in 66% of traces, and in 34% before 2 s.
   - disc-steady-state-delay-activity, fig4d-latency-same-fmc and fig4d-latency-differs-v1-ppc (PPC) hold with this SD. With the single-trial SD the first fails, the second mostly reverses and the third has too few neurons.

8. **[affects a conclusion] Decoding has little power under the adopted rule** (cell 52). PPC and fMC draw one miss trial per iteration, and V1 draws two. The fMC bound averages 0.82, so finding no fMC stimulus coding before 8 s is weak evidence. The same limit applies to the missing PPC stimulus intervals.

9. **[does not affect a conclusion] V1 decoding is raised before the stimulus** (cells 52, 54, 56). Baseline auROC is 0.71 for stimulus and 0.70 for choice, and just before onset it reaches the bound of about 0.76. The adopted dF/F is not baseline-subtracted, so slow drift between correct and error trials enters. `runs` starts at onset, so this is not reported.

10. **[does not affect a conclusion] The chance level of the selection differs from the paper's** (cell 18). The paper states below 1e-9. The notebook gets 5.4e-15 assuming independent samples, but about 0.001 when trial signs are flipped, which keeps the correlation in time.

11. **[does not affect a conclusion] The criterion's second naming rule for clusters was not carried through** (cell 22). Under the 1 SD rule nearly every cluster, and every one in the adopted clustering, is "above" in all three epochs, so it gives no usable names. The notebook does not say so.

12. **[does not affect a conclusion] The rule for the 62 neurons on both lists was supported by its match to the paper's counts** (`neuron_table`). Those counts are what fig3-suppressed-share tests. Cell 20 shows the other assignments, and the outcome stays partial.

13. **[does not affect a conclusion] Ties are handled loosely.** `signed_rank_sign` breaks ties arbitrarily. It matched SciPy exactly on continuous data and agreed in 86 to 99% of cases on heavily tied data. `ranksums` has no tie correction, though many latencies are exactly 0. That makes its p-values conservative.

**Checks that passed**
- The decoder and the Figure 7 code recovered planted stimulus and choice signals and stayed near chance without them.
- Epoch masks have the expected sample counts, and numbers derive from the loaded data.
- I found no train/test leakage that bears on a claim.
- I found no place where the claims file misreads the paper in the passages I compared: behaviour, selection, clustering, latency, DMI, decoding, dimensionality reduction and the Figure 4 to 7 text.

## C. What I could not check

- **Onset (B1).** Needed: cells 36, 38, 40, 41 and 54 to 64 repeated with the onset one sample earlier.
- **Failing sessions (B2).** Needed: cells 49, 50, 52 to 64 and 66 to 74 without fMC-5 and fMC-6. My 0.031 is an estimate from rounded session means.
- **Pre-stimulus decoding (B9).** Needed: the observed auROC and bound at each sample before onset, for every reading.
- **Selection mismatch (B5).** Needed: for listed neurons that fail the test, the number of significant samples per delay and trial type, and the overlap by region.
- **Figure 7 against Mante et al. (2013).** I did not have that paper. The 12 components and the use of correct trials only are the notebook's statements. Quoting the passages would settle this.
- **Results by mouse.** The files carry no mouse identifier, so the paper's spread over mice cannot be examined.
- **Values shown only in the paper's plots.** No figures were supplied, so Figures 3C, 4D, 4E, 6D and 7D to 7F could not be compared.
