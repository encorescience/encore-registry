The attempt on `bullock-2026` is written, locked, checked (0 errors) and run from a clean environment, and the handover is built. Of 52 claims, I tested 22: 11 reproduced, 6 partially reproduced and 5 not reproduced. The other 30 are blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| participant-target-link (registry check) | reproduced |
| fig1d-lombard-intensity | reproduced |
| fig1e-lombard-every-participant | reproduced |
| figs1-f0-increase | reproduced (F0 over all voiced speech, not vowels) |
| epoch-durations | reproduced |
| fig1f-warping-aligns-intensity | reproduced |
| fig2b-lfp-positive-only | reproduced |
| fig2d-stn-gp-divergence | reproduced (assumed, seed-sensitive) |
| fig2d-gp-lfp-peaks-later | reproduced (assumed, seed-sensitive) |
| fig2c-su-stimulus-modulation | reproduced (assumed) |
| fig4e-lfp-encoding-independent | reproduced (the angle, 17 degrees, does not match) |
| fig2d-lfp-speech-activation | partial |
| fig2d-lfp-peak-times | partial (assumed, seed-sensitive) |
| fig4-first-component-condition-independent | partial |
| fig4-secondary-components | partial (seed-sensitive) |
| fig4a-lfp-component-time-course | partial |
| fig4c-lfp-noise-decoding-weak | partial |
| fig2d-stimulus-no-lfp-response | not reproduced |
| fig3e-lfp-proportions | not reproduced |
| fig4-noise-component-variance | not reproduced |
| fig4-noise-component-stable | not reproduced |
| fig4-su-noise-decoding | not reproduced (52.5% against 77%) |
| 29 others: lombard-spl-increase; figs1 vowel duration and space; figs2; figs4 (2); figs5; figs7; fig2c-su-inc-dec-counts; fig2e (2); fig2f; fig2g (3); fig3a (2); fig3b; figs10; fig3c (3); figs11; fig3d; fig3f (2); noise-coding-more-common-in-units; figs9; fig4-su-encoding-independent | blocked, `data_missing` |
| fig3e-lfp-independent | blocked, `other` (no noise-modulated site, so no test is possible) |

The neural outcomes say little about the full cohort in either direction. `fig2d-gp-lfp-peaks-later` and `fig2d-stn-gp-divergence` meet their criteria on one GP contact recorded in two runs, which is weak evidence.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Small part of the data (major):** the item has 3 of 23 participants, 10 of 100 LFP site-runs and 4 of 58 units. It has no coordinates, vowel timing, respiration or raw signals.
- **Empty unit file (major):** both DM1015 unit columns are empty. The file is run 2, but its columns are named run 3. These are the only GP units.
- **No region label (major):** nothing in the files says whether a participant is STN or GP. I took this from the subject table in the paper's code repository.
- **Late time zero (minor):** in the firing-rate files it falls 25 to 45 ms after the annotated stimulus onset.
- **Overlapping windows (minor):** rows repeat across trial windows, and no column has a description.

I could not establish the clock of DM1037's neural signals.

**Assumptions**
- The F-statistic decides which sites are significant.
- One observation in the sliding-window test is one 10 ms sample.

**Questions for the paper's authors**
1. Is one observation in the sliding-window t-test a trial's window mean or a single sample?
2. Was significance judged on the coefficient or on the F-statistic?
3. How many channels went into each bootstrap sample for the peak times?

I also recorded that the published code differs from the Methods. Its lambda range does not contain the value the paper reports for units, and it runs 500 unblocked permutations where the Methods say 1000 blockwise.

**Questions to a reader:** none.

## 3. Protocol points

1. There is no rule for samples too small to give more than one answer. I blocked a claim when no result could reach its threshold or tolerance, and said so in the notebook.
2. "Reproduced under any reading" conflicts with "adopt the best-supported reading". I used the first where the criterion says "under one reading", and an assumption elsewhere.
3. A criterion can be met on almost no data. I followed it as written and put the weakness in the notes.
4. Some criteria name no partial outcome. For `fig2d-lfp-peak-times` I used the general definition, because both nuclei peak after speech onset but the times do not match.
5. `seed_sensitive` does not cover a seed under which the test cannot run. I set it to true.
6. Authors may add only link claims, yet `data: with_labels` and `depends_on` must then go on existing claims. I added both to 21 claims and changed nothing else in them.
7. It is unclear whether a restricted archive counts as public. The deposit the paper names (DABI) gives an anonymous request an empty page, so I treated it as not public.
8. A claim that depends on a blocked claim is blocked even when part of it could be shown. I printed what the data say without deciding an outcome.

## 4. Runtime and failures

The notebook takes 57 s, and the attempt was finished at 09:12 UTC. No analysis failed in the final run. My first `entry.yaml` was malformed and I regenerated it before locking.
