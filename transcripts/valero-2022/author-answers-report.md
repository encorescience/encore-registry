I re-ran every claim on the amended claims file. Two outcomes went down, one went down and lost its assumption, one lost its assumption, and one now rests on a new one; the rest are unchanged. The entry is locked, the check reports 0 errors, the notebook passed in a clean run (1750 s), and the handover is in `executed/valero-2022/handover/` without the conclusions or summary. Nothing was committed or pushed, and I did not verify my own work.

The cohort-counts answer had a wide effect. The criteria now say "the sessions with pulse times and laps", which is 24 sessions (fCamk1, fCamk3 and fCamk5). Before, I used the 19 fCamk1 and fCamk3 sessions as a stated deviation. Those 19 are now a variant shown next to each claim.

## The questions and what each answer changed

1. **fig2b (theta phase):** phase now comes from the stratum oriens channel at 6 to 12 Hz, taken at pulse onset, in eight 45° bins, using high light-responsive cells. The paper does not say how it found that channel. I took the pyramidal layer as the site with the most ripple power on each shank and chose the site above it with the most theta power.
2. **figs11 (place-field rule):** the supplement's rule now applies to every place-field claim: 8.75 to 75 cm wide, peak at least 3 Hz, spatial coherence above 0.7.
3. **cohort-counts:** cell types come from the deposited classification, with the rate rule only in the four sessions that have none. A reading (c) was added: the 19 sessions the dataset description names. The main sessions are now the 24 with pulse times and laps.
4. **fig1i (cell population):** the later light analyses use the "high light-responsive" cells, whose light rate is more than twice their control rate. That is 573 of 712 responsive cells here; the paper has 485 of 611.
5. **figs9, fig3h, fig4ef, fig4gh:** the criteria are now written from the supplement.

## Outcome per claim

| Claim | Earlier | Now |
|---|---|---|
| cohort-counts | partially reproduced | partially reproduced (4 mice, 44.4 per session, but 1198 cells; reading (c) gives 822 cells but only 2 mice) |
| fig1c-pulse-protocol | partially reproduced | partially reproduced |
| fig1e-responsive-fraction | reproduced (74.0%) | reproduced (75.1% over all stimulation epochs; 66.3% over PreStim alone, just outside tolerance) |
| fig1i-swr-decrease | reproduced | reproduced (573 cells, p = 1.3e-43) |
| figs10-swr-gain-vs-baseline-rate | partially reproduced | partially reproduced (rho = -0.497) |
| fig2b-theta-trough-gain | not reproduced (p = 0.097) | not reproduced (p = 0.24) |
| figs11-place-cell-fraction | partially reproduced | **not reproduced**: 49.0% against 37.8%, p = 0.0006 |
| fig2e-infield-gain | reproduced | reproduced (452 fields, p = 6.9e-46) |
| figs12-gain-rate-correlations | not reproduced | not reproduced |
| fig3a-place-cells-more-excitable | reproduced (p = 0.046) | reproduced (p = 4.0e-5) |
| fig3c-unmasked-fields | reproduced (70.8%) | **not reproduced**: 2.4% |
| fig3e-ghost-fields | reproduced | reproduced, now resting on an assumption |
| fig3f-light-stability | not reproduced | not reproduced |
| fig3g-spatial-information | reproduced | reproduced |
| fig4c-swr-cofiring-place-pairs | partially reproduced | partially reproduced |
| fig4d-light-unmasked-cofiring | reproduced | reproduced (p = 0.035; the control maps give the same correlation) |
| figs9-excitatory-vs-inhibitory-swr | reproduced, assumed | reproduced, no longer assumed (p = 0.028) |
| fig3h-position-decoding | not reproduced, assumed | not reproduced, assumed (light makes decoding worse) |
| fig4ef-assemblies | partially reproduced, assumed | **not reproduced**: mixed assemblies are above chance, and the interaction p = 0.87 |
| fig4gh-replay | partially reproduced, assumed | partially reproduced, no longer assumed (11.5% of events significant; Friedman p = 0.41) |
| fig1j, fig1km | blocked: data missing | blocked: data missing (no answer bears on them) |

## Why figs11 and fig3c changed

- **figs11:** the 19-session cohort still shows no difference (p = 0.54). The difference comes from the fCamk5 sessions, where only 25% of non-responsive cells are place cells.
- **fig3c:** light maps rest on about a quarter of the lap time, so their unsmoothed maps almost never pass the coherence rule (median coherence 0.148 for non-place cells). Taking coherence on the smoothed light map gives 67.7%, and the buzcode rule gives 70.0%, both close to the paper's 69.3%.

The same problem leaves only 16 unmasked field directions for fig3e to fig3g. For fig3e I counted every direction with no control field and a light field, which matches the paper's per-direction count of 417. Counting only the directions of non-place cells (9 of them) gives p = 0.070, which would make fig3e partially reproduced; that is why it is marked as resting on an assumption.

## Added for a reader and the paper's authors

- **A new question for a reader** in `questions/valero-2022.yaml`, on fig3c: should light fields use the coherence rule, and should light maps be built from pulses in 5 cm bins as the supplement's light-stimulation section says?
- **New questions for the paper's authors** in the record's findings: how coherence was computed for light maps, how fig3h handled ties and control rates, and the choices behind the fig4gh templates. I also reworded the figs9 question on the peak window.

The README, `entry.yaml` (runtime now 30 minutes) and `valero.py` are updated. The helper now holds the header's field rule, the stratum oriens channel finder and a variable bin count for the 5 cm decoding bins.
