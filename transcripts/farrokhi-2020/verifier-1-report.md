**Verifier report, round 1: Farrokhi & Erfanian (2020) on CRCNS mc-1**

The claims file has 36 claims; the notebook tests 35 and blocks 1. My outcomes are 18 reproduced, 15 partially_reproduced, 2 not_reproduced and 1 blocked.

`docs/protocol.md` was not in my materials. Where readings disagree I used the rule in the `judge.py` docstring: the base reading decides. Such rows are marked "base".

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig4-informative-sites-low-bands | reproduced (base) | Cell 27: 10/10 pairs, but gamma1 is marginal (region/outside 1.04 and 1.05). Region reading (b) gives 8/10; 8 bins and the centred window give 9/10. |
| fig4-high-bands-widespread | reproduced | Cell 29: high-band coverage exceeds low-band in both paradigms (0.98 vs 0.61; 0.89 vs 0.45) under every reading. |
| fig4-ipsi-contra-maps-differ | partially_reproduced (base) | Cell 31: against delta and beta, by shape, only gamma1 differs more (r 0.46; theta-alpha 0.91). The other three contrast/measure combinations give not_reproduced. |
| fig5-lda-patterns-differ | reproduced (base) | Cell 35: 7/7 bands with all correlations below 0.5. Unit-norm weights and the high threshold give 6/7. |
| fig5-idle-weights-opposite-sign | reproduced | Cell 37: opposite-sign fraction is above 0.5 in 7/7 bands under all readings. |
| fig6-lda-separates-states | reproduced | Cell 39: 6/6 sessions, including on testing samples (LDA 1.32–1.99, low-level 0.23–0.52). |
| fig7-erd-theta-alpha-beta | reproduced | Cell 43: 4/4 falls, −0.79 to −1.00 z, p=0.0002, in all readings. |
| fig7-weak-ers-delta | partially_reproduced | Cell 45: contralateral +0.33 (p=0.0002), ipsilateral +0.03 (p=0.9). |
| fig7-ers-gamma-after-movement | not_reproduced | Cell 47: 0/8 in the base, at most 1/8 in any reading. Rests on how "movement end" is detected (B2). |
| fig8-contra-better-high-bands | reproduced (base) | Cell 51: all four bands p≤0.02 with session × direction units. Per-session units fail for gamma2 (p=0.2). p<0.001 is not reached for gamma2. Confounded (B3). |
| fig8-ipsi-better-low-bands | partially_reproduced (base) | Cell 53: theta-alpha p=0.001, beta p=0.2. The pooled test gives reproduced; centred window and random folds give not_reproduced. |
| fig8-ipsi-best-bands | partially_reproduced (base) | Cell 55: beta is in the top two and above the median band (p=9e-6). Gamma2 is itself the median band. |
| fig8-contra-best-bands | partially_reproduced (base) | Cell 57: gamma3 is best (p=0.004). Gamma2 is third and does not differ from the median band (p=0.94). |
| fig9a-ipsi-example | partially_reproduced | Cells 9, 60: session S5 matches uniquely (0.017 min; next 0.148). The state-based method wins all six comparisons, with 14/18 values within tolerance. |
| fig9b-contra-example | not_reproduced (base) | Cell 62: 3/15 values. State-based NRMS is worse than PLSR in X (0.112 vs 0.105) and Z (0.161 vs 0.141). Four readings give partial. |
| fig10-contra-reach-example | blocked (metadata_insufficient) | The archive has no reach or trial labels, and the path match is not unique (cell 65). See B6 for a part that could be tested. |
| fig11ab-r-all-above-diagonal | partially_reproduced (base) | Cell 68: 118/120, at least 29/30 per panel. Two speed-label readings give 120/120. |
| fig11ab-nrms-below-diagonal | partially_reproduced (base) | Cell 70: contralateral 29/30 and 27/30, where all 30 are required. |
| fig12-ipsi-performance | reproduced | Cell 72: 0.739, 0.610, 0.624 against 0.76, 0.66, 0.63; all readings agree. |
| fig12-ipsi-improvement | partially_reproduced (base) | Cell 74: gains +0.129 and +0.116, both significant. The Kalman gain and, just barely, the PLSR gain are outside tolerance. |
| fig12-contra-performance | partially_reproduced (base) | Cell 76: state-based 0.767 and Kalman 0.699 fit. PLSR 0.721 is outside 0.62±0.08. |
| fig12-contra-improvement | partially_reproduced | Cell 78: +0.067 and +0.046 against 0.05 and 0.16; both positive and significant. |
| fig12-unilateral-nrms | reproduced | Cell 80: 0.133 and 0.133 against 0.12±0.03 and 0.12±0.02. |
| fig12-unilateral-nrms-improvement | reproduced (base) | Cell 82: 4/4 in the base. The other three unit/test choices give 2/4 or 3/4. |
| ipsi-contra-no-difference | reproduced (base) | Cell 84: r p=0.41, NRMS p=0.15. The centred window finds a difference in r (p=0.003). |
| fig13-bilateral-example | partially_reproduced (base) | Cell 89: 7/12, but only after exchanging the file's hand names (B1). The 4 min window gives 1/12. |
| fig11c-bilateral-better-than-others | reproduced (base) | Cell 87: better on both measures against both methods. Per-session rank-sum gives partial (NRMS against PLSR, p=0.073). |
| fig14-right-hand-performance | reproduced (base) | Cell 91: 6/6. The two other test windows, and exchanged hands, give 5/6. |
| fig14-left-hand-performance | reproduced (base) | Cell 93: 6/6. Speed labels and the other test windows give 3/6 to 5/6. |
| fig14-average-performance | reproduced (base) | Cell 95: 4/4. Three readings give 3/4. |
| fig14-right-hand-improvement | partially_reproduced (base) | Cell 97: all signs right and significant. NRMS against Kalman is +0.043, not 0.10. |
| fig14-left-hand-improvement | partially_reproduced | Cell 99: all signs right and significant. NRMS against Kalman is +0.032, not 0.08. |
| left-right-hand-no-difference | reproduced (base) | Cell 101: p=0.53 and 0.97. With hands exchanged, r differs (p=0.014) (B1). |
| fig15-right-hand-lda-pls-better | reproduced (base, fragile) | Cell 105: all four within tolerance, two only just (0.318 against a 0.315 limit; 0.032 against 0.030). Most readings give partial, one gives not. |
| fig15-left-hand-lda-pls-better | partially_reproduced (base) | Cell 107: r gain over PLS is 0.222, just under the 0.225 limit. All signs right and significant. |
| fig15-lda-pca-no-difference | reproduced | Cell 109: no p below 0.05 in any reading. The paper's p>0.5 is not met for three of four pairs (0.21, 0.27, 0.49). |

## B. Problems

1. **[affects a conclusion] Hand names are treated inconsistently (cells 9, 12, 89 against 91–107).**
   - Figure 13 matches S1 only with the hands exchanged (0.039 min). Under the file's names the best match is 0.165 min, so read strictly the claim "cannot be judged".
   - The exchange is well supported, because the heights and the Y direction also agree.
   - All other bilateral claims keep the file's names in the base, although S1 is then shown to be mislabelled relative to the paper.
   - With S1, S3 and S4 exchanged, three outcomes drop from reproduced to partial: fig14-right-hand-performance, left-right-hand-no-difference and fig15-right-hand-lda-pls-better.
   - For S3 and S4 the evidence is only the sign of Y. That is weak, because ipsilateral S3 has a reversed Y with one hand recorded. Exchanging S1 alone was not run.

2. **[affects a conclusion] "Movement end" is every downward threshold crossing (`changes`, cell 41; `decode.moving`).**
   - Nothing merges brief dips or sets a minimum duration. In my synthetic test a 0.3 s dip inside one reach counted as an extra movement end.
   - Speed labels are heavily fragmented (figure in cell 19), so the O1b rows of cell 47 do not measure "after the movement".
   - For isolated movements, cell 47 shows contralateral gamma3 and hfECoG about 0.5–0.6 z above idle at 1–3 s. The tested means are only +0.15 and +0.05.
   - No test was run on isolated or merged movements, so not_reproduced is less secure than its uniform rows suggest.

3. **[affects a conclusion] Recording quality is confounded with paradigm in Figure 8 (cells 14, 15, 49).**
   - Median 50 Hz interference is 2958 in ipsilateral and 104 in contralateral sessions. Seven ipsilateral sessions also clip.
   - Against the three cleaner ipsilateral sessions, only gamma3 and hfECoG remain better contralaterally. Gamma1 reverses sign (−0.019).
   - The criterion is met, but the result cannot be attributed to the hand used. This must accompany the outcome.

4. **[affects a conclusion] Random folds (O3b) are not run as the claims file asks (`Moments.fit`, `Lmax=40`).**
   - The file says to search "until the error stops falling". Cell 19 shows 100% of ipsilateral and 93% of contralateral position models at the limit of 40.
   - The unilateral O3b rows are therefore truncated.
   - O3b is the only dissenting reading for fig12-contra-performance and fig11ab-nrms-below-diagonal, so their "rests on the base reading" label depends on it. Base outcomes are unaffected.

5. **[affects a conclusion] The bilateral test window is uncertain (`split`, cells 9, 13).**
   - Four bilateral sessions last 16–17 min, not 12.
   - The Figure 13 stretch runs to about 12.11 min, slightly past the base window. That rules out "last 4 min" for S1 but does not confirm 8–12 min.
   - Using all data after training lowers both fig14 single-hand performance claims to partial. This is disclosed as an assumption.

6. **[does not affect a conclusion] fig10 could be partly tested (cell 65).**
   - The closest five paths overall, and four of the closest five in testing data, come from contralateral S7.
   - Reading (b), NRMS over the session's testing data, needs only the session. Those values are already computed in `G["base"]` but not printed.
   - The criterion still requires the reach itself, so blocked stands. The spot-checked path vertices agree with the PDF drawing.

7. **[does not affect a conclusion] Units are not independent.** Three directions of one session count as three values (n=30, 18 or 36). This is the claims file's base reading, but several results weaken with one value per session: fig8-contra-better-high-bands, fig12-unilateral-nrms-improvement and fig15-right-hand-lda-pls-better.

8. **[does not affect a conclusion] A statement in cell 0 needs qualifying.** It says no outcome rests on random numbers. In cell 93 the O3b row changes with the seed (6/6, 5/6, 5/6, 6/6, 5/6), so that reading's outcome does depend on it.

9. **[does not affect a conclusion] Rounding is inconsistent.** `perf`, `nrms`, `hand` and `f14` round before the tolerance check; `gain`, `four`, `example` and `f13` do not. The O3b contralateral NRMS (0.142) passes only through rounding.

10. **[does not affect a conclusion] There is a small overlap at the train/test boundary (`split`).** The first test windows share up to 0.9 s of ECoG with the last training windows, about 9 of 3000 samples. Normalisation, LDA, PLS and model fits otherwise use training data only.

**Checks that passed**
- On synthetic data, AR band power agreed with an independent fit to 0.012 log units, and PLS and the state posterior agreed with scikit-learn.
- Mutual information was close to the Gaussian value (0.309 and 0.329 against 0.322 bits). The Tukey-Friedman test was not anti-conservative, and the Kalman filter improved on its raw input.
- The electrode layout follows Figure 1(c), and cell 25 supports the channel order.
- I found no misreading of the paper in the claims file for the passages and figures I compared (sections 2–4.5; Figures 1, 7–10 and 13).
- No chance level is stated in the paper for any selection.

## C. What I could not check

- **Protocol wording:** `docs/protocol.md` and `docs/archives/` were absent, so the base-reading rule is taken from `judge.py`.
- **Raw data:** loading, clipping and clock results are taken from the outputs. The archive's file list and checksums confirm one `data.tar.gz` with the MD5 sum in cell 3, and no annotation files.
- **Movement ends:** needed are the number of ends per session, the gaps between them, and the cell 47 test repeated on merged or isolated movements.
- **Hand exchange:** needed are the bilateral claims with S1 alone exchanged, and independent evidence for S3 and S4.
- **Session matches for Figures 9(b) and 13:** needed are measured traces drawn over those stretches, as cell 60 does for Figure 9(a).
- **PLS and PCA orders:** needed are random-fold results with a higher limit, and the largest PCA order. Cell 19 prints only every sixth value, up to 70 of 100.
- **fig10:** needed are the NRMS of the three decoders for contralateral S7, over all testing data and for the 13.90 min reach.
