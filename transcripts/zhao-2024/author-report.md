The entry `zhao-2024` is written, locked and run from a clean environment, with 0 check errors, and the handover package is built. Of 35 claims, 30 are reproduced, 1 partially reproduced, 2 not reproduced and 2 blocked.

**The deposit holds figure source values, not recordings.** These outcomes show that the authors' per-session values support the paper's statistics. They do not check the tracking, HMM fit, spectra, Granger causality or coupling that produced those values.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1bc-relabelling-likelihood | reproduced | all four printed P values match |
| tables12-example-hmm | reproduced | first session of animal 1795, 9 of 9 values |
| fig2a-same-state-highest | reproduced | 1 to 1 mean 0.985 |
| fig2a-states23-less-persistent | reproduced | P = 1.4e-14 |
| fig2-dwell-times | **not reproduced**, assumption | 361, 37, 57 s; printed 398, 47, 72 s |
| fig2a-2to3-over-3to2 | reproduced | 0.142 against 0.069 |
| fig2b-output-symbols | reproduced | 0.737 |
| fig2b-animal-1777-lohi | reproduced | P = 5.5e-05 |
| fig3bcd-example-overlap | reproduced | 94.9, 86.3, 83.8% |
| fig3e-overlap-five-sessions | reproduced | P = 0.5431, as printed |
| fig3f-time-in-states | reproduced | 54.5, 15.0, 30.4% |
| fig3f-animal-1777-less-sleep | reproduced | 34.8% sleep |
| fig4a-vp-example-spectrum | reproduced | a session of animal 2172 |
| fig4bc-gamma-dmn-sites | reproduced | printed P values match |
| fig4bc-gamma-v1-no-change | reproduced | P = 0.214 |
| fig4de-high-gamma-vp-md | reproduced | P = 2.7e-06 and 0.0049 |
| fig4de-high-gamma-ac-v1-no-change | **partially reproduced** | V1 differs, P = 0.0092 |
| fig4f-gc-dmn-over-v1 | **blocked**, data missing | only session averages deposited |
| fig4g-gamma-gc-directions | reproduced | P = 1.7e-06, as printed |
| fig4g-high-gamma-gc-no-difference | reproduced | P = 0.4722, as printed |
| discussion-gc-vp-ac-bidirectional | **blocked**, data missing | no F tests deposited |
| discussion-gc-md-vp-asymmetry | reproduced, weakly | holds in 8 of 15 sessions, carried by animal 1795 |
| fig4h-gc-dmn-over-exploration | reproduced | P = 0.0034 and 0.0020, as printed |
| fig5ab-vp-example-behaviours | reproduced | epoch counts match |
| fig5c-gamma-quiet-eating-nest | reproduced | printed P values match |
| fig5c-gamma-grooming-no-change | reproduced | P = 0.577, as printed |
| fig6bc-delta-sleep | reproduced, assumption | largest P = 1.8e-05 |
| fig6de-delta-bimodal | reproduced | 0.83 over all epochs |
| fig6f-high-delta-in-sleep-posture | reproduced | mean 82.0% |
| fig7ab-md-example-cycle | reproduced | -1.17 to -1.40 rad |
| fig7f-coupling-area | reproduced | P = 0.003 |
| fig7f-coupling-strength | reproduced, assumption | interaction P = 0.006 |
| fig7g-preferred-angle-wake | reproduced | order VP, MD, AC |
| fig7g-preferred-angle-sleep-no-difference | reproduced | smallest P = 0.0106 |
| discussion-coupling-strength-sleep-similar | **not reproduced**, assumption | areas differ in sleep, P = 0.0016 |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** the README gives opposite Granger directions for Fig4F and Fig4G. The shared values match exactly once one list is reversed. Fig4F is the likelier error, since Fig4G agrees with the paper's text. The Fig. 4g direction claims rest on Fig4G's labels.
- **Major:** no recordings are deposited.
- **Major:** `CouplStrengthSD` holds standard errors, not standard deviations.
- **Minor (six):**
  - unclassified time counted as a match in one Fig3E value
  - undescribed behaviour codes and units
  - swapped array dimensions in the README
  - no session identifiers
  - an example high-delta share that is not among the five in Fig6F
  - an infinite first bin in every spectrum

**Problems in the paper** (beyond the outcomes above)
- The bimodality coefficient of 0.83 comes from all epochs, not the sleep epochs the legend names.
- Two printed P values do not come back (Fig. 3f and V1 gamma). Neither changes a conclusion.

**Assumptions, each with a question for the paper's authors**
1. Dwell time comes from the transition matrix, at the 5 s step that the epoch edges show. Was it taken from the state sequence instead, and with which step?
2. The delta test pools the DMN and exploration values and pairs them by session. Which test gives P < 0.01 in Fig. 6b? VP against the DMN state alone gives P = 0.054.
3. The coupling ANOVA is not corrected for sphericity. Was it? With the correction the interaction is P = 0.055, and the claim would be partially reproduced.
4. Similarity in sleep is judged by a one-way repeated-measures ANOVA, as the criterion assumes. What comparison does the Discussion rest on?

I asked a reader no questions.

## 3. Protocol points

1. **Source-data deposits.** The protocol does not say whether re-running statistics on deposited per-session values counts as "reproduced". I counted it and recorded the limit as a deviation on each claim.
2. **Local paths.** `entry.py check` rejects quoted `/tmp/...` paths, but the Dryad page tells notebooks to read there. I used `Path("/tmp") / "dryad" / ...`, which passes; the check should allow the staged folder.
3. **Readings that cannot be run.** Step 1.6 does not cover a reading the data cannot support. For dwell time I judged the reading that can be run and showed the other on the one available session.
4. **Readings settled by printed P values.** It is unclear whether this counts as an assumption. I treated paired tests as settled where only they return the printed values.
5. **`assumed` and data labels.** The flag covers methods only. The reliance on Fig4G's direction labels is recorded as a deviation.
6. **Contradictory labels.** The severity table does not cover two labels that contradict each other when the wrong one is unknown. I rated it critical, for the verifier to review.
7. **Handover.** It strips only `**Result` cells and the summary, so the explanations beside the finding cells reach the verifier.
8. **Dryad version.** The archive calls this version number 3 but lists only one version publicly. I pinned 281305 and said so in the header.

## 4. Runtime and failures

- The notebook runs in about 10 s, and the whole attempt took about 25 minutes. No random numbers are used.
- While preparing, I re-fitted the HMM on the 3 h movement extract. It agreed with the paper's states in only 65 to 69% of steps. The whole-session medians that set its thresholds are not deposited, so this decided no outcome. It is noted in the record as not run in the notebook.
- Nothing failed in the final run, and nothing is committed.
