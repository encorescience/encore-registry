**A. Outcomes**

The claims file has 21 claims: 7 reproduced, 2 partially reproduced, 2 not reproduced and 3 blocked. The 3 blocked rows cover 7 claims.

| Claim | Outcome | Reason |
|---|---|---|
| table1-sample | reproduced | Cell 20 counts 20 recordings (5 per task) and 12 scorers. Median time in bed is 7.47, 7.27, 6.53 and 8.09 h, all within 10%. Ages and numbers of men match, but they come from `subject-info.txt`, which repeats Table 1, so they do not test it independently. |
| time-sleep-staging, time-leg-movements, time-respiratory, time-arousals | blocked: data_missing | The dataset holds no scoring times (cell 16). I checked the archive myself (see below). |
| time-altogether | blocked: data_missing | Same reason. |
| time-task-ranking, time-gain-ranking | blocked: data_missing | Same reason. |
| kappa-sleep-staging | reproduced | Cell 24: median kappa 0.7566 manual and 0.8004 semi-automatic, n = 330, p = 1e-30, semi-automatic higher in 261 of 330 pairs. Cohen's D under reading (a) is −0.7162 against the paper's −0.7146. |
| kappa-leg-movements | reproduced | Cell 26: 0.7231 and 0.9090, p = 8e-56, D(a) −2.0355 against −2.0223. Cell 36 shows this is the largest absolute D of the four tasks. |
| kappa-leg-movements-wake-sleep | reproduced | Cell 28: wake 0.6656 and 0.8898, sleep 0.7491 and 0.9225. Both p < 1e-54. D(a) is −1.7257 and −1.6803. Sleep is higher than wake under both approaches. |
| kappa-respiratory | reproduced | Cell 30: 0.5547 and 0.6635, p = 2e-33, D(a) −0.8316 against −0.8315. Leaving out central hypopneas still passes (0.534 and 0.647, D −0.784). |
| kappa-apneas-hypopneas | reproduced | Cell 32, reading (a): apneas 0.7375 and 0.8811, D −0.3784; hypopneas 0.4606 and 0.6092, D −0.9570; all p < 1e-15. Reading (b) leaves n = 254 and gives a semi-automatic apnea median of 0.77, outside tolerance. The paper's n = 330 supports reading (a). |
| kappa-arousals | reproduced | Cell 34: 0.5834 and 0.6473, p = 3e-22, D(a) −0.6170 against −0.6166. |
| kappa-task-ranking | reproduced | Cell 36: leg movements and sleep staging are the top two under both approaches. The arousal–respiratory difference is 0.029 manual and 0.016 semi-automatic, both within 0.05. |
| icc-trend | not_reproduced | Under the claims file's WASO readings (a) and (b), the three highest ICCs are AI, SE and AHI, not WASO (WASO ICC 0.914, cell 49), so the ranking condition fails. Direction holds for the 8 computable indices, SOL is lower, HI then ArI are the lowest, and every p against r0 = 0 is ≤ 8e-12. ODI cannot be computed. Under the total-wake (TIB − TST) WASO variant every condition holds. |
| icc-sleep-indices | not_reproduced | Under WASO readings (a) and (b), the WASO ICCs (0.914–0.920) fall outside the paper's intervals (0.98–1.00 manual, 0.99–1.00 semi-automatic) and the WASO test gives p = 0.39 (cell 41). SE and SOL hold: SOL ICC is 0.8720 exactly, with p = 0.559. Under the TIB − TST variant the outcome is partial (WASO p = 0.0504), or reproduced (p = 0.0498) if wake epochs that overlap time in bed are counted. |
| icc-leg-movement-indices | reproduced | Cell 43: LMI 0.9226 → 0.9757 (p = 0.0163) and PLMI 0.9342 → 0.9768 (p = 0.0281), all inside the paper's intervals. |
| icc-respiratory-indices | partially_reproduced | Cell 45, events counted in sleep only (reading b): all six computable ICCs are inside their intervals; AI p = 0.0457 (significant, paper 0.0441), AHI p = 0.169 and HI p = 0.102 (not significant). ODI cannot be computed because no scoring holds desaturation events. AI is not significant under reading (a) (p = 0.083). |
| icc-arousal-index | reproduced | Cell 47: 0.6847 → 0.7784, inside both intervals, p = 0.207 (not significant, as in the paper). The same holds under every reading. |
| table4-index-distributions | partially_reproduced | Cell 51: 16 of 20 medians within tolerance under the claims file's readings. Both WASO medians fail (54.75 against 86.20), and the two ODI medians cannot be computed. The criterion gives partial for 12 to 17. |

The archive check for the blocked claims: `SHA256SUMS.txt` lists 1025 files, all PSG files, annotation files, `LICENSE.txt`, `RECORDS`, `subject-info.txt` and two `PSG_IPA_db_quickcheck*.xml` files. I opened `PSG_IPA_db_quickcheck_with_scoring.xml` (17 KB). It is a Polyman display layout (`<Polyman_Layout>`, open file list, panel settings), not a timing log. The project metadata mentions scoring times only in the abstract. No part of the seven time claims can be tested. The paper states no chance level, so there is nothing to compare there.

**B. Problems**

1. [affects a conclusion] Claims file, WASO definition (the notebook follows it in cells 38, 41 and 49). Neither of the claims file's WASO readings matches the paper. Total wake in time in bed (TIB − TST) reproduces the paper's medians to 0.1 min (86.26 and 79.26 against 86.20 and 79.18) and its ICCs (0.9921 against 0.9924, 0.9969 against 1.00). This is strong evidence that the paper's "WASO" includes sleep-onset wake. The claims file's readings decide the outcomes of icc-sleep-indices, icc-trend and table4-index-distributions. I report this and do not correct it. The notebook says a reader was asked about this reading and declined it; that record is not among my materials.
2. [affects a conclusion] Cell 41. Even under the TIB − TST reading, the WASO significance call depends on how edge epochs are handled: p = 0.0504, 0.0512 or 0.0498. Whether the WASO ICC rise is significant is therefore not robust.
3. [affects a conclusion] icc-respiratory-indices, cell 38. AI significance depends on the event reading: p = 0.0457 when only events in sleep count, 0.083 when all events in time in bed count. Only the in-sleep reading gives the paper's medians exactly (AI 1.26 and 1.57; AHI and HI without central hypopneas 5.86/6.54 and 3.10/4.55). The partial outcome rests on that reading. The claims file allows it, so the outcome stands.
4. [does not affect a conclusion] The central-hypopnea handling differs between parts of the paper. The kappa results match the paper's D only when central hypopneas count as hypopneas (−0.9570 against −0.9569). The index medians match only when they are left out. The notebook runs both readings everywhere, which is correct, but it never points out the inconsistency.
5. [does not affect a conclusion] `icc_row` (cell 38) widens every interval by ±0.005. For AI semi-automatic, whose bound is already the rounding interval 0.995, that makes the effective lower bound 0.990. The values (0.998 and above) pass either way.
6. [does not affect a conclusion] `kappas` for leg movements uses `np.nanmean` over the two legs. If one leg's kappa is undefined, the other leg's value is used silently, and the "undefined" counts do not show it. This matters only for the wake context, where one leg may have no movements.
7. [does not affect a conclusion] `kappas` for sleep staging checks only that the 12 hypnograms have equal length, not that their epoch onsets match. Three '?' epochs inside time in bed enter the kappa as a sixth class. The near-exact match to the paper suggests no misalignment.
8. [does not affect a conclusion] Cell 0 marks icc-trend as "tested", but the criterion's direction check covers nine indices and ODI is untestable. That would cap icc-trend at partial even under the TIB − TST WASO variant.
9. [does not affect a conclusion] Synthetic tests all agree:
   - `icc_a1` matches pingouin's ICC(A,1) value, F, df2, p and 95% CI.
   - `kappa` matches sklearn, and returns the given value when both scorers mark nothing.
   - `binary_grid` places the mini-epoch edges correctly.
   - `bilateral_lms` and `plm_flags` end a PLM series at a non-candidate LM and need at least 4 LMs.
   - The one-sided F test reproduces SOL p = 0.559 exactly, which supports the claims file's choice of test.

**C. What I could not check**

- The reader's decision on the WASO variant (the questions file the notebook cites) is not among my materials.
- Whether the WASM2016 handling of intermovement intervals under 10 s matches Ferri et al. 2016. I did not check the source. A printed count of series broken by short intervals, under both conventions, would settle it.
- Leg-movement kappas where only one leg's kappa is undefined. A per-context count of those pairs would show whether the wake results rely on single-leg kappas.
- Whether the 12 hypnograms of each sleep-staging recording share identical epoch onsets. A one-line assertion would confirm the epochs are aligned.
- The WASO definition used in the paper's supporting material (S3) and the S5 scoring files, which would show whether PhysioNet's files are the same as the paper's. Neither was supplied. A per-recording comparison of WASO against SOL and TIB − TST would make problem 1 easier to judge.
