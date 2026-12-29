I wrote `claims/chang-2023.yaml` with 49 claims. The checker reports 0 problems; nothing was committed.

**Text read**
- I read the eLife version of record (6 June 2024, 10.7554/eLife.92620.3) in full: main text, Methods, Table 1 and the main figure legends.
- I also read the linked code, `YitingChang/cross_modal_task` at commit `227631e`. It differs from the commit the paper archives only in a licence and a README reference.
- Of the dataset, I looked only at its title and description on DANDI.

**Counts**

| Claims with | Number |
|---|---|
| Quotes | 49 |
| Criteria | 49 |
| Statistics | 28 |
| Expected values | 23 |

**Missing from the paper**
- **Figure supplements:** their legends are not in the supplied text, and there is no PDF. I judged this not to be a reason to stop, because every supplement number used is printed in the Results. What the supplement panels show comes from the code's READMEs.
- **Hit against false alarm test:** I did not find its code in the repository.
- **Stimulus decoding (Figure 3d, e):** the paper prints no accuracy values, so these claims are judged on whether the intervals overlap.
- **Inhibition experiments (Figure 6):** the paper prints intervals but no point values.

**Left open, with the readings named**
- **Trial outcomes and performance:** the code's lick exclusion from -1 to 0.1 s, or only the grace and censor periods.
- **97% of lick onsets:** first licks in tactile hit trials, or in all lick trials.
- **ALM and AMM evoked activity:** for ALM, the window mean or three consecutive bins; for AMM, visual hits or visual correct rejections.
- **Hits against false alarms:** 1000 permutations, or enough to resolve the corrected level.
- **No-lick share:** pooled trials, session means or mouse means.
- **Wrong-port licks:** scored trials or all lick onsets, each pooled or averaged over sessions.
- **Subspace overlap:** one random split per session, or one per neuron.
- **Stimulus coding dimensions:** all sessions, or only those with more than 10 units.
- **"Immediately after the cue":** up to trial 10 or up to trial 14.

**Where the Methods and the code disagree** (the Methods or legend are used, the code is a variant)
- The normalization constant differs.
- The Figure 4 windows start 10 ms early in the code.
- Figure 5 ranks posterior probabilities, not the fraction of trials classified.
- The inhibition bootstrap does not resample false alarm trials and uses 10000 iterations, not 1000.
- The Figure 6i script appears to select the long laser trials; Figure 6h draws the short ones.

**For the second reader:** some thresholds are my own because the paper gives none. These are the partial-reproduction cut-offs, the tolerances for counts at or near zero and for the 97% lick share, the 100-fold rule for "orders of magnitude", and the trial windows compared in Figure 5a.
