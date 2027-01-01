The blind attempt on `hristova-2025` is written, checked, run from a clean environment and handed over. Of 34 claims, 18 are reproduced, 4 partially reproduced, 4 not reproduced and 8 blocked.

It used DANDI:001888 version 0.261119.1736 and protocol pilot-21. The files are `entries/hristova-2025/`, `attempts/hristova-2025-02.yaml` and `executed/hristova-2025/handover/`. I have not verified or committed anything.

## 1. Outcomes

Het is *Grin2b*+/-. "424 as stored" means without my repair of that animal's event times (section 2).

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2b-swd-hourly | partially reproduced | Genotype F 57.9; hour p .049 (paper .16). Reproduced with 424 as stored (p .077) |
| fig2c-swd-number | reproduced | 715 against 31 per day, W 4.5, as in the paper |
| fig2c-swd-mean-duration | reproduced | 4.58 against 1.38 s, p .0003 |
| fig2c-swd-total-duration | reproduced | W 5, p .0002 |
| disc-het-swd-minutes | reproduced | 59.95 min (paper 59.97); WT 0.79 |
| figs5a-swd-light-dark | reproduced | Phase p .21 |
| figs8-swd-sex | reproduced | p .57, .97, .98 |
| fig2d-swd-spectrum-peak | reproduced | 17 of 17 animals, only 3 of them WT |
| fig2e-swd-delta-power | not reproduced (assumed) | Delta difference -0.009, p 1.0 |
| fig3d-rem-hourly | reproduced | F 6.77, p .016 |
| fig3g-rem-total | reproduced | 47 against 65 min, p .016 |
| fig3g-rem-bouts | reproduced | 40 against 67, p .0013 |
| fig3g-rem-bout-duration | reproduced | p .035; partial with 424 as stored (p .064) |
| fig3h-nrem-total | reproduced | p .51 |
| fig3h-nrem-bouts | reproduced | p .030 and .0035; partial with 424 as stored |
| fig3i-wake-total | reproduced | 821 against 926 min, p .0019 |
| fig3i-wake-bouts | reproduced | Reverses if SWD epochs are not taken out of wake |
| fig4a-rem-spectrum | not reproduced (assumed) | Het lower, F 50.1; no difference on the stored spectra (p .19) |
| fig4b-nrem-beta | not reproduced (assumed) | Beta difference -0.04, p 1.0; partial on the M2 channel |
| fig4c-wake-power | not reproduced (assumed) | p .42; reproduced on the M2 channel (F 7.08, p .009) |
| fig5a-swd-state-distribution | partially reproduced | 95.5, 4.3, 0.20%; REM is outside tolerance (paper 0.5%) |
| fig5a-het-more-nrem-swds | reproduced | NREM p .009 |
| fig5c-transition-swds | partially reproduced | 14 of 15 Het, 1 of 9 WT; the exception has 2 SWDs |
| figs5b-transition-percent | reproduced | 22.9% (paper 24.2%) |
| fig5f-swd-wake-correlation | reproduced | R -0.75, p .001 |
| fig5def-no-other-correlations | partially reproduced | Wake bout number and duration also correlate |
| fig1c, fig1df, figs4, figs1, fig6b, fig6c, fig6d, fig7c | blocked | Data not in the dandiset |

## 2. Dataset, assumptions and questions

**Findings about the data**
- **Critical:** the SWD event times of GRIN2B-424 are on another clock. They must be multiplied by 1.024, an error of 34 min by the end of a day. I applied this repair, and it decides three outcomes: Figure 2B, REM bout duration and NREM bouts.
- **Major:**
  - The paper says detection and scoring used a somatosensory electrode, but the files name an anterior M2 channel for the sleep scores. The lab's detector, rerun on the raw EEG, matches the stored SWDs better on that M2 channel in 4 of 5 animals.
  - The stored spectra of seven days are on a shifted scale. These are exactly the days with over 5% of epochs without signal.
  - The blots, development measures, visual scores and drug recordings are absent.
- **Minor:**
  - Some tables are incomplete.
  - The description says animal 424 is not there yet, but it is.
  - Noise and lost samples are not described.

**Assumptions:** the four spectral claims marked "assumed" use the claims file's S1_Tr_R channel and band limits, without the paper's spectral-slope step.

**Questions for the paper's authors**
1. Which EEG channel and band limits were used for the spectra?
2. In the slope and offset step, was the line fitted to power or to log power, and in which units?
3. Which type of sums of squares did the mixed models use?

**Questions for a reader:** none.

## 3. Protocol points

1. **An earlier attempt's summary was left in the checkout.** I saw the file name `summaries/hristova-2025-01.md` in a listing and did not open it.
2. **The claims file reveals earlier results.** Its opening comment gives 36.3% and 22.9% for figs5b. I followed the criterion and got 22.9%.
3. **The claims file describes other data.** It says 17 rats with 2 WT, while the version has 24 with 9 WT, although the task says the data are unchanged. I used all 24.
4. **Its rule on GRIN2B-132 is outdated.** It leaves the animal out for lack of a genotype, but the file says male WT. I included it and show results without it.
5. **The figs8 criterion says the interaction model cannot be fitted.** It can now. I kept the criterion's model and show both.
6. **The claims file calls S1_Tr_R the SWD-detection channel.** The data suggest otherwise. I used S1_Tr_R and show the M2 channel as a variant.
7. **"One storage chunk at ZT" is ambiguous.** I took the first chunk starting at or after each time.
8. **The ANOVA type is not fixed for unequal groups.** I used type III and show type II.
9. **No rule says whether to repair a wrong clock before testing.** I repaired it and show the stored version everywhere it matters.
10. **Absent recordings count as a major finding, which needs a code cell.** There is little to show for absent data, so I added a cell listing what the files hold.

## 4. Runtime and failures

- The final clean run took 425 s, mostly streaming, with no errors. `check` reports 0 errors.
- One earlier clean run failed on a quoting error in a print line, which I fixed.
- `check` once rejected the record because the missing-data finding named no cell (point 10).
- Work finished at 17:51 UTC.
