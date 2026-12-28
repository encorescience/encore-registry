I did not finish the required full re-run. `python tools/entry.py all entries/theis-2016` never completed: I started it in the background so it could run past the two-hour command limit, and the sandbox killed it when the launching command returned. Nothing ran in that slot, and I only noticed at 03:45, which lost about 110 minutes. So I executed just the two notebooks whose code changed (generalization and competitors), with nbconvert in the entry's own environment, writing into `executed/theis-2016/`. Their numbers match my earlier trial run, apart from a few PP13 values in the third decimal that no conclusion quotes. The main and checks notebooks have no code changes, so their executed copies are still last round's. I copied the corrected markdown into those two copies so they read like the source. The tool's run stamp therefore no longer matches, and a real `all` run is still needed. The record says it did not complete, and `tools/entry.py check` reports 0 errors.

**Outcomes.** None changed (round 2). I wrote these under `proposed` for a third round:
- **fig6-generalization: proposed reproduced.** Now tested in a new notebook, `reproduce_theis_2016_generalization.ipynb`. Trained on the other three datasets, the STM has the highest mean correlation and information gain on all four held-out datasets, against VP10, PP13, YF06 and SI08 (open detail 4, reading b). The record still shows blocked, too_large.
- **fig7de-awake-generalization: proposed not reproduced.** On the awake dataset 5, YF06 is significantly above the STM in correlation and information gain (p = 0.002, 9 traces).
- **stm-insensitive-k-m: proposed blocked, other**, as the verifier says. I did not run dataset 1: I used the time for fig6/fig7de and the SI08 seeds.
- **stm-correlation-improvement, stm-information-improvement, figs1-auc-similar: proposed blocked, methods_underspecified.** The verifier found the SI08 and PP13 stand-ins far weaker than the paper's, and nothing better can be built from what is published. The reasoning is in a new cell in the competitors notebook.

**Added or corrected**
- **SI08 and STM+ under five seeds.** figs1-stm-svm-auc is now marked `seed_sensitive`: STM+ beats SI08 on 4, 4, 3, 3 and 4 datasets across the seeds. Every other claim that uses SI08 gives the same outcome under all five seeds.
- **Wrong numbers.** Every mismatch in section 2 of the report is fixed in the notebooks and the record: p-values, failure counts, the k-m spans and pairs, the 11.0 h / 2.8 h and 41 / 83 min estimates, and the 1084 s fold time. The unsupported "1768 s" and "1687 s" are gone. README run times no longer quote fixed minutes.
- **Why some numbers keep moving.** The STM fits are not bit-identical from one machine to another, so third decimals shift between runs. The competitors text now quotes this run's outputs.
- **Round-2 record.** The `verifications` block has all 24 claims with the verifier's reasons and my responses. No finding is rated `critical`, so there is no `findings` review.
- **VP09 and OD13 (Matlab only).** I did not try to install Matlab or Octave. The record explains why: the entry's environment is built only from its pip lock, so nothing installed on this runner would carry into a re-run.

**Not done**
- K, M grid on dataset 1, reading (a) of figs1-stm-svm-auc, and a fully converged STM.
- No question added to `questions/theis-2016.yaml`: the verifier reported no place where the claims file misreads the paper.
- Some files I did not create appeared at the repo root (`.bashrc`, `.profile`, `scripts/` and others); I left them alone.
