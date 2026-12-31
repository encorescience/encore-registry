`claims/peron-2015.yaml` is updated to the current protocol and nothing is committed. **It needs a second reader's check before an attempt.** I added a `checks` entry with `ready: false`, because the two earlier checks cover the old text.

## Text read
- I read the version of record: main text, Experimental Procedures, legends, and the full supplement (Figures S1 to S7, Table S1). The paper links no analysis code.
- I also viewed Figures 1 to 8 and S3 to S7 on the PDF pages, which earlier runs could not do.
- I did not open any data. The existing questions file mentions one measured value, the median sample-epoch length; no criterion uses it.

## Counts

| | Claims |
|---|---|
| Total | 51 (was 46; no ids removed) |
| With a quote | 49 (the other 2 are `inferred`, from Table S1 and Figure 8J) |
| With statistics | 14 |
| With a criterion | 49 (the other 2 are settled by expected values) |

Every quote passes the checker, but it exits non-zero on two p-values it cannot find: 0.003 (Figure 8E) and 0.358 (Figure 8I). They are printed only in the figures, and I confirmed both by eye.

`methods-event-detection` has no `datasets:` because it rests on another paper's recordings.

## What changed
- **Numbers from Figure 8:** the direction-map claims now have their r and p values, and the passive/active overlap claim has its percentages.
- **Settled by figures:**
  - direction of the neuropil-correction effect
  - kernel lags
  - the 0 to 10 s trial window
  - chance level for the passive/active overlap
  - per-mouse versus pooled fractions
- **New claims:** `figs4-manual-event-match` (split from `figs4-dendrite-soma`), `figs4d-dendrite-larger-briefer`, `fig4cd-l4-axon-sample-epoch`, `fig8j-neuropil-touch-overlap` and `discussion-no-position-tuning`.
- **Removed rules:** several thresholds the paper does not give, such as "at least six mice".
- **Corrections:** both stated sample-epoch lengths are now given, and one Discussion paragraph reference is fixed.

## Details the paper leaves open
- **Encoding model** (can change every class fraction):
  - penalty scale: one for all neurons, or one per neuron
  - tent knots: equal spacing, quantiles, or the plotted range
  - frames fitted: all, or the first 6 s
  - Rfit: joined folds, or the mean of five
- **Task-related shuffle:** within a trial, or across the session.
- **Trial-type ROC:** "respond-left" as the correct side or the licked side; the trial itself kept in or left out of the mean.
- **Directionality index:** taken at ±0.003 per mm or at the end knots; from the full or the curvature-only fit.
- **Figure 8E:** 45 µm bins overlapping or side by side (the printed p suggests overlapping); which mouse is missing from the seven.
- **Learning:** decoder input; which neurons enter the Rfit vectors; how sessions are split; which days are the psychometric "first two days".
- **Others:** d-prime, whisking amplitude, passive response window, reward-cue window, S5 map voxels, the RMS shuffle, the percentile used for baseline fluorescence, and the correlation-based classifier. Each has its readings in its criterion.

## Missing from the paper
- **No rule for hand-matching dendrite and soma events:** that claim is blocked unless the data record the matches.
- **No matching distance or pixel fraction for the nuclei counts:** `fig2e-fraction-imaged` is blocked unless the data hold the counts.
- **No test or cutoff for several findings stated only in words:** the remaining thresholds are the file's own. The main ones are in `fig7ab-salt-and-pepper`, `fig8b-direction-tuned`, `fig8h-passive-active-overlap` (partial outcome only) and `discussion-no-position-tuning`. Check these first.
