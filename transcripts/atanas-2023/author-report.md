The Atanas 2023 reproduction attempt is ready for verification. Both notebooks pass from a clean environment, `entry.py check` gives 0 errors, and the handover is in `executed/atanas-2023/handover/`. I haven't verified my own results, committed or pushed anything.

Two limits apply to most of the results:
- **Data source:** DANDI:000776 has none of the SWF415 or GFP animals. Those recordings come from the authors' Zenodo deposit, 8150515.
- **Fitting method:** the authors' Gen program was not run. I sampled the CePNEM posterior with my own sampler, using 1,000 samples per fit instead of 10,001.

## 1. Outcome per claim

There are 98 paper claims and one link claim that I added.

| Outcome | Number |
|---|---|
| Reproduced | 55 (including the link claim) |
| Partially reproduced | 22 |
| Not reproduced | 13 |
| Blocked | 9 |

**Not reproduced**

| Claim | Result |
|---|---|
| `figs2d-wrong-behavior` | 10.4% against 2.7%; one animal gives most of it |
| `figs2i-forward-long-timescales` (S) | Medians 0.091 and 0.033 against 0.12 and 0.03, p = 0.11 |
| `figs2l-head-angle-range` | Medians differ by 11.2%, registry bound 10% |
| `fig3b-graded-axes` | Gradients 13 degrees apart; feedingness gradient weak |
| `fig3h-pc-mixtures` | 6.2%, registry bound 5% |
| `fig4a-reverse-uniform-head` | Reverse classes less uniform than forward ones (43 against 30) |
| `fig4a-feeding-pharyngeal` | 9 of 37 feeding classes are pharyngeal |
| `fig6-encoding-change-swf415` | 26.7% against 31 ± 3.1% |
| `fig6b-changing-interconnected` | 94th and 92nd percentile, 95th needed |
| `figs6d-cell-types` (S) | Interneurons 28.0%, random range ends at 26.7% |
| `fig6h-co-change-clusters` | p = 0.10, criterion p < 0.005 |
| `fig6h-clusters-connected` | One of three clusters at p = 0.04, criterion p < 0.0005 |
| `fig6i-co-change-connected` | Unidirectional pairs p = 0.003, electrical pairs p = 0.13 |

(S) marks an outcome that changes with the random seed.

**Partially reproduced**

| Claim | What falls short |
|---|---|
| `fig1h-timescale-range` | Range is 0.23 to 94 s against 0.9 to 31.7 s |
| `figs1f-model-degradation` | Removing feeding gives p = 0.011 |
| `figs2g-residual-decoding` | Angular velocity |
| `fig2b-conjunctive` | 29.5% or 31.6%, depending on how the halves are combined |
| `fig2d-no-future` | The two readings disagree |
| `figs4c-e-neuropal-activity` | Signal 18% lower |
| `fig4-left-right-asymmetry` | SAAD at 0.24, bound 0.2 |
| `fig4a-long-timescale-classes` (S) | AVK at 9.8 s, bound 10 s |
| `fig4bc-rmdd-switch` | Seen in the fractions, not in the slope |
| `figs4g-event-averages` | 11 or 12 of 14 classes, depending on the window |
| `figs5bc-labeling-confidence` | ROI match score not found, so half is untested |
| `fig5a-connected-more-correlated` | Bidirectional pairs not significant |
| `fig5b-inputs-outputs` | Inputs p = 0.13 |
| `fig5cd-localization` | Feeding more spread than velocity along the layers |
| `fig6a-within-across-overlap` | Pearson p = 0.06 |
| `figs6e-static-control` | 7 of 8 animals |
| `figs6i-behavior-change` | r = 0.49, p = 0.078 |
| `fig7b-immediate-avoidance` | Velocity over 30 s depends on the baseline used |
| `fig7b-persistent-state` | Reversals raised in minutes 1 to 3 only |
| `figs7c-response-location` | Inhibited classes also enriched, in the lowest layers |
| `fig7-heat-encoding-change` (S) | 30.4% against 35 ± 3.5%; difference significant (p = 0.028) |
| `fig7-stereotyped-changes` | 7 of 16 feeding classes |

**Blocked**
- **Data in none of the sources:** `figs1a-chemotaxis-normal`, `figs1b-tracking-error`, `figs4i-silencing-velocity`, `figs4i-asg-reversals`, `figs4i-saa-smb-ablation`, `figs4i-m4-mc-feeding`, `figs7a-recovery` and `figs7b-survival`.
- **Not runnable:** `figs2a-calibration`, because it concerns the authors' own Gen inference.

**Reproduced**
- **Figures 1 and S1:** `fig1f-gfp-narrower`, `fig1-neurons-per-animal`, `fig1-active-neurons`, `figs1e-ewma-best`, `fig1-encoding-count`
- **Figures 2 and S2:** `figs2d-gfp-control` (S), `figs2e-cross-validation`, `bgi-generalization`, `figs2f-nonencoding-active`, `figs2h-decoding-from-encoders`, `fig2a-velocity-most-prevalent`, `fig2b-encoding-fraction`, `fig2c-current-behavior`, `fig2d-past-velocity`, `figs2k-past-head-curvature`, `fig2e-velocity-rectified`, `fig2e-analog-slow-minority`, `fig2e-head-curvature-direction`, `fig2e-feeding-tunings`, `figs2m-angular-velocity`
- **Figures 3 and S3:** `fig3a-no-clusters`, `figs3e-two-clusters`, `figs3f-pca-variance`
- **Figures 4 and S4:** `fig4-neuropal-encoding-fraction`, `figs4b-neuropal-behavior`, `fig4-classes-recorded`, `fig4a-velocity-classes`, `fig4a-smd-head-curvature`, `fig4a-new-forward-classes`, `fig4bc-head-steering-antagonism`, `fig4bc-gain-by-direction`, `fig4bc-smd-smb-forward-tuning`, `fig4a-feeding-signs`, `fig4a-variability-index`
- **Figures 5 and S5:** `figs5e-generalization`, `link-connectome-classes`, `fig5e-lower-layers`, `fig5f-long-timescale-middle`, `fig5g-variable-community`, `fig5h-variable-interconnected`
- **Figures 6 and S6:** `fig6-encoding-change-neuropal`, `figs6a-simulated-control`, `figs6b-bleaching`, `fig6c-change-types`, `fig6fg-synchronous-changes`
- **Figures 7 and S7:** `fig7de-transient-responses`, `fig7g-sustained-responses`, `figs7d-sustained-location`, `fig7f-persistent-activity`, `figs7e-sharp-at-stimulus`, `figs7f-feeding-decoders`, `figs7h-heat-baseline-variability`, `fig7j-i2-mi-m1`, `fig7j-uncoupled-from-feeding`, `fig7j-mi-m1-pauses`

**Seed-sensitive outcomes**
- **`figs2d-gfp-control`:** its "reproduced" is weak. The three seeds give 2.06, 1.76 and 0.88%, and only the first is within tolerance. It also depends on counting before the correction over halves.
- **`fig7-heat-encoding-change`:** it would be reproduced at the second seed and not reproduced at the third.
- **`fig4a-long-timescale-classes` and `figs6d-cell-types`:** both would be reproduced at the second seed.
- **`figs2i-forward-long-timescales`:** it would be partially reproduced at the third seed.

## 2. Findings, assumptions and questions

**Dataset findings**
1. **Critical:** pumping rate is stored as integers in five files, with the fraction cut off. Two of those files hold only zeros although the animals pumped.
2. **Critical:** the heat stimulus interval in the 18 heat files uses a different clock from every other series. Counted from the first timestamp, it is still about 10 s early.
3. **Major:** two of the 40 NeuroPAL animals are missing (2023-01-19-01 and 2023-01-06-15), as are all SWF415 and GFP animals.
4. **Major:** units of velocity, head curvature and pumping are blank, and the sign of head curvature is not described.
5. **Minor:** per-neuron forwardness, dorsalness and feedingness are stored as time series.
6. **Minor:** label confidence and ROI match scores are absent.

**Paper and code findings**
- The paper reports that about 31% of SWF415 encoding neurons change. The authors' notebook prints 24.4%, and I get 26.7%.
- Heat recordings number 30 in the Results and 32 in the legend of Fig. 7B.
- Bleaching strengths are only typed into a published notebook, so they can't be recomputed.

**Main assumptions**
- The missing pumping fractions and the stimulus times were corrected from the Zenodo deposit and the authors' code.
- Several bounds and measures are the registry's, not the paper's. This matters most for `figs2l`, `fig3b`, `fig3h`, `fig4a-reverse-uniform-head` and `fig5cd`.

**Questions for the paper's authors**
1. Which 11 animals and pairs were used in the scrambled control of Fig. S2D?
2. Which three animals set the penalties in Fig. S1F and in Fig. S2G, and which 12 supplied the behavior for the UMAP of Fig. 3A?
3. Is the 2.1% of GFP neurons counted before or after the correction over halves, and how are the halves combined for the conjunctive neurons in Fig. 2B?
4. Which neurons does the half-decay range of 0.9 to 31.7 s describe?
5. What signal level was used for the simulated neurons in Fig. S6A, and what measure and shuffle are behind the connections within clusters in Fig. 6H?

**Reader questions:** none, so I did not write a questions file.

## 3. Protocol points

1. **Five seeds per random result:** this was too slow with refits. I used three seeds, with shorter chains for the two extra ones, and recorded this as a deviation. `seed_sensitive` therefore means "over three seeds".
2. **Authors' Zenodo deposit:** most claims rest on it, but `papers/datasets/atanas-2023.yaml` lists only DANDI. I used it, recorded it as an input and left that file unchanged.
3. **Text is part of the run stamp:** result text must be final before the full run, and correcting it afterwards needs a rerun. I wrote it from development runs and compared it with the final output. The per-seed values are only in the attempt record.
4. **`entry.py run` is sequential:** it can't rerun a single notebook. I ran both in full.
5. **Criteria with no "partially" clause, or with readings that disagree:** no rule is given. I chose partially reproduced.
6. **Claims with half the data missing (`figs5bc`):** no rule is given. I tested the available half and chose partially reproduced.
7. **Claims about the authors' own inference (`figs2a`):** no blocked category fits clearly. I used `not_runnable`.
8. **`depends_on` where the earlier claim was not reproduced:** only the blocked case is covered. I ran the later claim anyway and noted the weakness.
9. **Link claims:** adding one means editing `depends_on` in the reader's claims. I did that for 12 connectome claims and changed no statement, expected value or criterion.
10. **Self-contained finding cells:** this conflicts with evidence that needs the roughly 2 GB deposit. I split the pumping evidence into two cells.
11. **Registry tools need `nbformat`:** it is not in the entry's environment. I ran the tools with the system Python.

## 4. Runtime and failures

- **Final run:** SWF415 took 1,535 s and NeuroPAL 1,237 s, about 46 minutes in total, with no cell errors.
- **Lost hour:** one of my shell commands waited on input from 08:23 to 09:23. That is the main reason for three seeds instead of five.
- **Development timeouts:** two development runs hit their time limits, so I tested the remaining cells in parts before the full run.
- **Not checked:** older published versions of the dandiset, so I can't say when the file errors were introduced.
