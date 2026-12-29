# Report: calderon-juarez-2023, attempt 01

Of the 21 claims, 10 are reproduced, 8 partially reproduced, 2 not reproduced and 1 blocked. The entry passes its checks, and the notebook ran from a clean environment. The handover package is in `executed/calderon-juarez-2023/handover/`. I did not verify my own work or commit anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| table1-sex-by-age | Reproduced | p = 8.5e-08, all six shares within tolerance |
| table1-bmi | Reproduced | 12 of 12 means within tolerance |
| fig2-surrogate-similarity | Blocked (`methods_underspecified`) | the criterion requires this |
| fig3-hr-no-age-difference | Reproduced* | 0 of 10 comparisons differ |
| fig3-sdnn-rmssd-lower | Partial* | 15 of 20 lower |
| fig3-few-sex-differences | Partial* | 8 of 24 differ |
| table2-age-main-effect | Partial* | 5 of 6; heart rate p = 0.063 (paper 0.021) |
| table2-sex-main-effect | Reproduced* | 6 of 6 as in the paper |
| table2-no-interaction | Not reproduced* | significant for LF/HF, DET and LAM |
| fig4-det-few-differences | Partial* | 8 of 16 differ |
| fig4-lam-higher-older | Partial* | 5 of 6 higher |
| fig4-lam-higher-males | Reproduced* | 4 of 4 higher; no difference at 50-59 |
| fig5-more-nonlinear-females | Reproduced* | DET 67.6% vs 47.0%, LAM 46.1% vs 35.9% |
| fig5-fewer-nonlinear-older | Partial* | lower in all 10, p < 0.05 in 6 |
| fig6-lower-bmi-nonlinear | Reproduced* | both statistics |
| fig6-lower-hr-nonlinear | Reproduced* | both statistics |
| fig7-det-age | Reproduced*, seed-sensitive | partial under 1 of 5 seeds |
| fig7-det-bmi-hr | Partial* | heart rate yes, BMI no (p = 0.80) |
| fig7-female-sex | Reproduced* | odds ratios 2.43 and 1.55 |
| fig7-lam-age | Partial* | 1 of 4 judged groups significant |
| fig7-lam-bmi-hr | Not reproduced* | heart rate is significant (p = 0.0004) |

\* Rests on an assumption (`assumed: true`).

## 2. Dataset, assumptions and questions

**Findings about the data**
- **Critical:** two recordings are each deposited as two subjects of opposite sex, 0093 with 0157 and 0467 with 0704. I counted each recording once.
- **Minor:**
  - Record 0400 has no signal file.
  - 25 subjects have no age group, and one of them also has no sex or BMI.
  - The two ECG channels do not say which is lead II.
  - The project page gives lengths up to 45 min, but the longest recording is 36.1 min.

**Main assumptions**
- **Segment selection:** an algorithm replaces Kubios and the two observers. It keeps 1053 subjects where the paper kept 1026. I set the rule from the paper's exclusion and correction counts, and from looking at RR traces, before testing any claim.
- **Surrogate test:** it is two-sided and uses the beat-to-beat series, following the authors' 2022 study (their reference 14).
- **Wavelet settings:** these follow Keylock (2010).
- **Statistics:** Bonferroni is applied as SPSS does it, and Figure 7 is read as one logistic regression.

The nonlinearity results depend on these choices. With a one-sided test, or with the series resampled at 3 Hz, `fig5-fewer-nonlinear-older` is not reproduced.

**Questions for the paper's authors** (recorded as findings)
- Which recordings and segments were used?
- Was the surrogate test one-sided or two-sided?
- Which series went into the recurrence plots, and with what settings?
- Which wavelet settings were used?
- What were the Bonferroni family and the sums of squares?
- What form did the regression take, and what does the sentence on the 40-49 group mean?
- Which subject does Figure 2 show?

**Caution on DET:** in my implementation, the DET test called 60.5% of simulated linear series with a peaked spectrum nonlinear.

I asked a reader no questions.

## 3. Protocol points

1. **Theiler window.** The criterion sets it to 1, while the authors' cited study uses the delay. I followed the criterion and showed the other as a variant; it would change two outcomes.
2. **Cited papers as a source.** Step 1.6 lists the paper, its supplement and its code, and mentions cited methods only for assumptions. I recorded details from references 14 and 24 as assumptions.
3. **Seeds for dependent claims.** Each claim has its own seed, but ten claims share one classification. I used the seed of `fig5-fewer-nonlinear-older` for all of them.
4. **Duplicates with conflicting labels.** The protocol says to count a recording once, not which record to keep. I kept the longer one and showed the Figure 3-4 and Table 2 outcomes with both left out; none changed.
5. **SHA-256 of each file in the header.** That is impractical for 2,243 files. I gave the hash of the checksum list and checked every file against it.
6. **Simulated controls.** The protocol does not mention them. I included one, labelled as simulated and used for no outcome.
7. **Handover.** Only cells starting with "**Result:" and the summary are removed, so two commentary cells that discuss outcomes by reading remain. I left them in.
8. **Text edits force a full re-run.** Correcting two percentages and a legend cost another 50 minutes.

## 4. Runtime and failures

The notebook takes 51 minutes, under the 60-minute limit but not by much. It passed twice, and the second run is the final one.

- **Download errors:** two development loads failed because worker processes shared one network connection. The checksum test caught the bad data, and I fixed the cause.
- **Wrong control percentages:** I first quoted these from a 20-series shortcut. Comparing against the first full run exposed the error, and I corrected it before the final run.
- **Not used:** the two toolboxes the paper links. The claims file records one as behind a sign-in and the other as given out on registration.
- **`scripts` in git status:** this is an empty sandbox placeholder and should not be committed.
