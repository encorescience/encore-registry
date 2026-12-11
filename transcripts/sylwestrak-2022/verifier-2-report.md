**Verifier report, round 2: Sylwestrak et al. 2022 (DANDI:000302, version 0.260825.0031)**

Counts come from the claims file and the attempt record. The claims file has 36 claims. The attempt record gives 36 outcomes:
- reproduced: 18
- partially reproduced: 3
- not reproduced: 1 (photometry) plus 2 (electrophysiology)
- blocked: 14 (1 `other`, 13 `data_missing`)

Four outcomes carry `assumed: true`: figs2gh, fig3c, fig3d and figs4.

Cell numbers below are the re-executed notebooks' indices. "E" is `reproduce_sylwestrak_2022.ipynb` and "P" is `photometry_elsewhere.ipynb`.

## 1. Outcomes and assumptions

**Agreed, no assumption involved:**
- ccf-region-link (E18), fig5jk (E21), figs5b (E24), fig5n MHb (E29), fig5n LHb (E32), fig5o (E35)
- fig7h-rewarded: not reproduced (E40)
- fig7h-no-integration: not reproduced (E43)
- fig7i (E46), fig7g (E49)
- fig2f-th (P10)
- fig2f-chat: not reproduced (P13)
- fig2g: partially (P16)
- fig2h (P19), fig2jk (P22), fig3b (P30), fig3jk (P39)
- all 14 blocked claims (E52 lists the photometry repository's FP folder and shows that NeMO returns 404 and an empty collection)

**fig4bc-tac1-ramping-photometry, partially reproduced.** In round 1 I said not reproduced. I now accept partially. The positive part fails after FDR (P42: BH 0.078, 0.065 over the script's five cohorts, and the two-stage method also not significant). The three absence parts hold. That matches the protocol's "holding in part".

**figs2gh, partially reproduced (assumed).** I agree. The assumed reading (mean over mice of each mouse's mean z trace, measured from the value at entry) is stated and reasonable. The outcome rests only on the order of the values, which holds under reading (b) in P25.

**fig3c, reproduced (assumed: two-stage FDR of Benjamini, Krieger and Yekutieli).** I agree. The assumption is stated, and Prism's default FDR method is the best-supported choice for statistics the script exports to Prism. P33 shows:
- L+NoR vs NoL+NoR: raw p 0.0417, significant by the two-stage method, BH q 0.063.
- The z-score variant gives the same result.

I checked the two-stage result by hand on the printed p-values and get the same.

**fig3d, reproduced (assumed: Greenhouse-Geisser).** I agree under the claims file's dF/F reading, and the assumption is stated. P36 gives ChAT ε 0.502, p 0.098 corrected, against 0.045 uncorrected. The helper's correction matches pingouin's `rm_anova(correction=True)` on synthetic one-way and two-way data (my check).

This is the weakest of the assumed outcomes. Finding 9 says Fig3_FPplots.m exports z scores to Prism. In z scores ChAT has a type effect with and without the correction (P36: 0.012 and 0.036). So the outcome depends on two choices together: dF/F, which is the claims file's reading of the legend (defensible, not a misreading), and the assumed correction. The notes show both, but they do not connect the z variant to what the script sent to Prism.

**figs4, reproduced (assumed).** I agree. The window and previous-trial assumptions are stated, and both previous-trial readings give the result (P45).

## 2. Text against the printed outputs

Everything checks against the outputs except the following.

**figs2gh fit values do not match.** P26 and the attempt record's notes say "rise 4715 s … decay 8378 s". The re-executed P25 prints `tau_on_fit 1454.475` (unrewarded rise) and `tau_off_fit 21151.779` (rewarded decay). These are the stale round-1 values. The conclusion that reading (a) is not evaluated still holds: three fitted taus are longer than their segments in P25.

**fig4bc wording is reversed.** P43 and the notes say "Tac1 late … exceeds early … 0.23 against 1.09 z". P42 has early 0.2256 and late 1.0926, so the order of the numbers is the reverse of the sentence.

**README undercounts the blocked photometry.** It says the photometry findings of Figures 2 to 4 are tested in `photometry_elsewhere.ipynb`, and lists the blocked claims as "STARmap, in situ hybridization, histology, two-photon imaging, behaviour and model". Four blocked claims are photometry: figs2j, figs3, figs3b and fig7k. The README's table counts them correctly ("Other claims … (13)").

Count checks: the README's "8 reproduced (3 resting on an assumed method), 3 partially, 1 not" for the 12 photometry claims matches the attempt record.

The attempt record states my round-1 reasons faithfully and in my words. The fig3c entry (agrees: false, my outcome "reproduced") and the fig4bc entry (agrees: false, not_reproduced) record my round-1 positions correctly.

## 3. Round-1 points

**Resolved:**
1. Sphericity correction: Greenhouse-Geisser is now printed for every ANOVA (P10, P13, P33, P36).
2. Omitted trials at the poke: P16 shows no omitted trial has a poke trace, in the stored matrices or the nested struct, and quotes Fig2_FPplots.m. The gap is recorded as finding 12.
3. FDR method: the two-stage method is printed next to BH (P33, P36, P42).
4. Recovery convention: stated in E48 and E50, with 0.45 as the lead figure.
5. Degenerate fits: they are now flagged (P25), but see section 2 for the stale numbers in the text.
6. The 1780 trials are stated (P44, P46).
7. The "28 animals" run is stated to be the same 25 (P29, P31).
8. The MTN variant for PVT is added (E35).
9. Each blocked claim now has a reason, NeMO was queried and the FP folder listed (E0, E52).

Also resolved from my "not checked" list: per-session and tagged-unit results for fig7h (E40), and the MATLAB code lines quoted in `habenula.py` for PSTH2_MHb.m, align_MHb.m and stim_tau_MHb.m.

**Remaining that bears on a conclusion:**
- fig3c and fig3d still depend on the FDR method and the sphericity correction. These are open questions to the authors (finding 11). For fig3d, the z scores the script exported fail the ChAT absence under either correction (see section 1).
- fig2g: Table S1's correct-vs-omitted comparisons at the poke cannot be run from the deposited files. The partial outcome stands.
- figs2gh: the fit numbers in P26 and in the notes must be updated to the re-executed output. The outcome does not change.

## 4. Critical findings

No finding in the attempt record is rated `critical`. Findings 1 to 5 are rated `minor`, and I agree; each is evident from the values (E12 to E16). Findings 6 to 12 are about the paper and carry no severity. The clock check (E10: after-lick 0.199 against pre-cue 0.007, after > before in 32 of 32 sessions) and the event checks (E7) show nothing that would call for a critical finding.
