# Verifier report, round 2: Li et al. 2021 (eLife 10:e67638), Dryad 8931zcrq7 v124618

The claims file has 47 claims. The attempt record gives 37 reproduced, 2 partially reproduced, 1 not reproduced and 7 blocked (data_missing). Cell 151 agrees.

## 1. Outcomes and assumptions

I agree with all 47 stated outcomes. Each one matches the printed outputs of its claim cell (cells 20 to 145) and the criterion in the claims file.

Four outcomes carry `assumed: true`. Each assumption is stated, and each is reasonable:
- **fig2e and fig3h.** Both rest on the pooled-covariance Tukey test. That form gives the printed post hoc p values 0.033/0.975 (cell 65) and 0.046/0.307 (cell 82). The unpooled alternatives (0.162 and 0.183) are stated.
- **figs5-2.** Calling this outcome partial is the author's own rule, and the record says so as a deviation. On substance I reach the same outcome (cell 129).
- **fig6eh.** This outcome is judged under reading A1. A1 reproduces 52 of 60 printed F values and A2 reproduces 2 (cell 134). The A2 result (p = 0.0443) is stated.

No other outcome needs the flag:
- figs5-1 (T1), fig1h (G1) and the photometry claims (W3) pass under the criterion's "under one reading".
- fig6fg is now judged under both A1 and A2 (cell 142).
- The other Tukey-based outcomes hold under the unpooled variant too (cells 29, 35, 62, 68, 79, 85, 88).

## 2. Conclusions, Summary, README and notes against the outputs

Most sentences are supported. These are not, or only in part:

- **Summary, cell 150:** "In Figure 3, five values (four with 5 or more significant digits) are each held by two different animals." Cell 11 lists 8 shared values. Three of them are in Figure 3 supplement 2C (1674.03, 1858.72, 3120.83), and the figs3-2 note relies on those three. Finding 5's statement also leaves out supplement 2C.
- **README:** "the male 24 h values of Figure 2 supplement 2 are another group's values". Cell 9 shows this only for allogrooming time. Cell 13 lists the frequency and chasing columns, and they are not shown to be copies.
- **README and Summary, cell 150:** "the male values of 6C and 6D … do not give the printed F values". In cell 134 the 6C male treatment 2 F matches (4.9265 against 4.926). The two 6C male mismatches are about 2% (8.398 against 8.230, 4.789 against 4.680). Finding 12 itself states this precisely.
- **Cell 80, and the record notes for fig3g:** "Dio (p = 0.991 and 0.971) … the printed values". The Figure 3G legend prints female Dio_Saline vs Dio_CNO p = 0.977. The Tukey deviation text also lists 0.977 among the printed p values that are reproduced. The outcome is unaffected.
- **Cell 137:** "Three interaction F values match (4.789, 4.319, 5.437 against 4.680, 4.320, 5.437)". 4.789 is within tolerance but is not the printed value, and cell 134 marks it as not reproduced.
- **Cell 48 and the figs1-5 notes:** −7.550 is called "the printed t". The legend prints −7.548. This is trivial.

The record states my round-1 reasons in my own words. Where it adds text to a reason, that text comes from my numbered problems (1, 3, 4, 5).

## 3. Round-1 points

**Resolved:**
- **Problem 1:** the `integrity-by-claim` cell (148) flags 15 of 40 claims, and each conclusion and note now says what reproduced means on those panels.
- **Problems 2 and 3:** cell 134, finding 12, and the question for the claims file.
- **Problem 4:** fig6fg is now judged under both readings; fig6eh is marked assumed, with the 52/60 reason.
- **Problem 5:** stated as a deviation and marked assumed.
- **Problem 7:** cell 10 now uses a kernel-density chance level (0.11 against 88 distance pairs; 14 to 15 against 73 centre-time pairs).
- **Parsing:** cell 13 lists each anomalous panel as read and as parsed. I checked the parsed values against the sheet listings and they agree.
- **Digests:** cell 3 shows 17 of 17 match Dryad's list.

**Unchanged and uncheckable:** the photometry windows and baseline.

**Remaining point that bears on a conclusion: fig2g.** The rule in cell 148 flags open-field panels only for repeated (OFF, ON) pairs, so Figure 2G is not flagged. Cell 6 shows that 2G equals the first block of Figure 2 supplement 1E. Cell 13 prints that block, and it holds 5 single values shared between different animals within the panel:

| Value | Animals |
|---|---|
| 27.76 | male mCherry 8 off, female ChR2 5 on |
| 19.5 | male mCherry 8 on, female ChR2 6 off |
| 13.83 | male mCherry 4 off, female mCherry 8 off |
| 9.07 | male mCherry 7 off, female ChR2 4 on |
| 10.31 | male mCherry 4 on, male ChR2 2 off |

Scaling cell 10's chance rate (about 14 coincidences in 31,125 pairs) to 2G's 2,016 pairs gives roughly 1 expected. Several 2G values also recur in 1K and 2H. fig2g should carry the same caveat as fig1k, and the count of flagged claims should be 16.

**Minor:** finding 12 is rated `minor`, but it changes the fig6cd outcome. That fits `major` better.

## 4. Critical findings

None of the findings gives `versions` or `fixed_in`; the dataset has one version.

1. **finding-fig2h-female-groups-shared.** Shown in cell 8: 6/8 OFF and 4/8 ON centre times, and 5/8 and 5/8 distances, are identical. The differences 1, −10, 1000, 2000 and 3000 appear. Other differences that the statement does not list (4, −300, and non-integer ones) also appear. Critical is right: one group's values are filed under another group's label, and nothing in the files shows it.
2. **finding-fig2-s2-male-24h-is-female-control.** Shown in cell 9: 7 of 7 are equal in order. Critical is right: another group's data are filed under these subjects.
3. **finding-open-field-values-recur.** Shown in cell 10: 43 of 188 distinct distances repeat; 0.11 coinciding pairs are expected against 88 found; 73 centre-time pairs are found against 14 to 15 expected; 17 (OFF, ON) pairs are shared, 8 of them outside 2H and its supplement; the named examples check out. Critical is right.
4. **finding-photometry-derived-values.** Shown in cell 12:
   - female approaching after-onset values are the sniffing values plus 1, 0, 2 and 1;
   - before-onset values for animals 1 and 2 are the sniffing ones divided by 10 and 100;
   - three Figure 4 selfgrooming after-onset values equal Figure 5's, a fourth with its sign flipped;
   - three before-onset values are also equal;
   - Figure 5 approaching animals 5 and 6 differ from animals 1 and 2 by −1.0 and 0.4.

   Critical is right.
5. **finding-fig3-values-shared.** Shown in cell 11 for 3I, where the shared values have 6 to 9 significant digits. Critical is right for 3I. Two caveats:
   - The 3G part is weak evidence: 7.389 has 4 digits and sits in two adjacent animals of the same group, and 6.7041 has 5 digits.
   - The statement leaves out the three supplement 2C values that cell 11 also shows.
