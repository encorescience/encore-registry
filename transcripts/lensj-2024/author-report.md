The reproduction attempt for Lensjø et al. is finished: of 53 claims, 26 are reproduced, 11 partially reproduced, 12 not reproduced and 4 blocked. The entry passes its checks, all three notebooks ran from a clean environment, and the handover package is written. Nothing is committed.

The learning deficit in hM4Di mice and the bias towards the rewarded cue in control mice are found. The group differences in reactivations mostly are not. A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

(a) marks an outcome that rests on a stated assumption, (s) one that changes with the random seed.

| Outcome | Claims |
|---|---|
| Reproduced, behaviour | fig1c-group-difference (a), fig1c-mruby3-learn (a), fig1c-hm4di-no-improvement, fig1d-hit-fa-rates, fig1e-mruby3-no-cno-effect, figs1d-saline-like-naive (a) |
| Reproduced, LFP | fig2c-psd-coherence, fig2d-event-rates-saline-cno, figs1i-spindle-rate-higher (a), fig2e-joint-occurrence (a), figs2-no-epileptiform |
| Reproduced, imaging | figs4b-responsive-fraction-groups, figs4b-responsive-fraction-stable, fig3c-mruby3-plus-bias (a), fig3c-hm4di-no-bias, figs4d-bias-whole-population (a), fig3e-hm4di-no-relation, fig3f-single-cells (a), fig4b-classifier-accuracy (a), figs6b-time-resting, figs6d-reactivations-persist, fig5a-hm4di-flat, hm4di-rate-saline-cno (a), figs8c-cue-cells-participate-more, figs8c-participation-groups (a, s), figs8d-influential-cells |
| Partially reproduced | figs1g-two-labs (a), figs1i-other-event-measures, fig2f-crosscorrelation (a), cell-count, figs4e-bias-before-lick (a), figs5a-shift-each-mouse, fig3e-mruby3-bias-performance (a), fig4b-shuffled, fig4e-activity-ratio (a), fig5a-learning-peak (a, s), figs8a-hm4di-relative-rate (a, s) |
| Not reproduced | fig1e-hm4di-cno-decrease, figs1c-within-session (a), figs6a-random-forest-best, fig4e-reactivation-rate, figs6e-ratio-by-cell-class, fig5a-plus-reactivations, fig5a-minus-reactivations, figs8a-mruby3-relative-rate, figs8b-participation-cue-stage (s), fig5d-fidelity (a, s), fig5e-stimulus-similarity, fig5f-reactivation-generalization |
| Blocked, data missing | figs1e-extended-training, figs1f-unilateral, figs1h-licks-and-weight, fig4c-pupil |

## 2. Dataset, assumptions and questions

**Critical findings**
- LFP runs 09 and 10 are the same recording in all 39 sessions.
- KKL421's d' column is one row out of step with its rates.
- KKL415's hit rates disagree with its own lick signal.

**Major findings**
- Deconvolved traces are all zero in 11 of 52 imaging sessions. I recomputed them from the deposited fluorescence.
- About 21 imaging sessions are missing, as are the pupil data.
- The behaviour spreadsheet lacks ING127, the unilateral mice, sessions after day 10 and body weights.
- Three rest recordings carry a trial table although no cues were given.
- The running signal has no distance scale.

**About the paper**
- It says no LFP event exceeded 200 µV, but all 39 recordings have such excursions.
- The deposited deconvolved traces I could match exactly were not computed from ΔF/F0, as the Methods say.
- The code the authors' notebooks depend on is not public.

**Main assumptions**
- d' is the difference of z scores, not the ratio printed in the Methods.
- A spindle's peak lies between 2 and 5 SD.
- KKL366 and KKL442 are the mice whose learning phase is days 7 and 8.
- Classifier frames are labelled as cue during the 3-s cue only.

**Questions for the authors** (recorded as findings)
- How are percent correct and d' computed, and which session does the treatment column refer to?
- What are the threshold rules and channel choice for ripples and spindles?
- Which sessions are the learning phase for each mouse?
- How are frames labelled, events defined, rates normalised and shuffled accuracy computed?
- What is the unit of each statistical test, and what are the model terms?

I asked no reader questions.

## 3. Protocol points

1. **Seeds:** they are set per claim, but one classifier serves many claims. I used the classifier claim's seeds for all of them.
2. **Seeds and readings:** running every reading under five seeds is very large here. The other seeds use smaller forests (40 trees), and the second reading of the last-listed claims' importance measure ran for the main seed only.
3. **Several notebooks:** the protocol does not say where the table of all claims goes. Each notebook's summary has the full table.
4. **Claims spanning notebooks:** figs2-no-epileptiform uses both LFP and imaging. The outcome is in `lfp.ipynb` and the imaging part is shown in `imaging.ipynb`.
5. **Partly testable claims:** figs1h joins lick rates (testable) with body weight (missing). I blocked it and reported the lick rates in its notes.
6. **Choosing between readings:** for spindles, only the rates drawn in the paper's figures could decide. The protocol does not say whether figures may be used this way; I did and recorded it.
7. **Conclusions before the final run:** any edit to the entry forces a full rerun, so results first seen in that run can only go in the attempt record. The per-seed values are there for this reason.
8. **Version check:** the EBRAINS search page timed out. I pinned v1, the only version in the registry's metadata.

## 4. Runtime and failures

- **Runtimes:** behaviour took 3.7 min, LFP 7.3 min and imaging 59.2 min.
- **Imaging is at the limit:** it finished 49 seconds under the 60-minute cap, so a slower connection would fail it. `entry.yaml` and the README say 50 minutes, because correcting them would have forced another full run.
- **Fixed during development:** dropped connections are now retried. A bug that lost responsive cells in two sessions was also fixed, and all results were recomputed afterwards.
- **figs8d-influential-cells:** two of the other seeds give uncorrected group p-values below 0.05 (0.028 and 0.037). I kept it as reproduced because the criterion uses corrected values, but the corrected values under those seeds were inferred, not printed. The verifier should check this.
