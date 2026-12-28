Revision done. Both notebooks re-ran cleanly with `tools/entry.py all` (main 46 min, simulations 38 min), `check` reports 0 errors, and nothing in the entry has changed since that run, so the executed copies are current.

**Outcomes**
- No recorded outcome changed: still 30 reproduced, 1 partially reproduced, 3 not reproduced, 10 blocked.
- **figs3-gaba-synapse-threshold:** the verifier disagreed with the `too_large` block, so I ran it in a new section of the simulation notebook (30 runs on the paper's synapse grid). Spiking first drops at 24 synapses, outside 20 ± 2. With M1 the cell keeps its 3 spikes at every synapse count, and the GABA-only PSP rises at every step. The outcome stays blocked under the round-2 rule, and `not_reproduced` is written under `proposed` for round 3.
- The impedance part of figs3 was not run. One computation of the paper's impedance measure took about 91 s, and the paper's runs need 9,400 of them (about 79 h with three workers). The threshold part fails whatever the impedance does.

**Added or corrected**
- **figs2:** slow GABA is now also run at N = 12 and 10. Like fast GABA, it first spikes at 12 and 10, so the outcome stays not reproduced under the claims file's definition. Read as "the largest N without a spike", the model gives exactly the paper's 11 and 9 for both GABA types. The notebook prints both readings.
- **Finding 10:** rewritten from `paper_inconsistency` to `other`, about the paper. Its thresholds seem to mean the last value before the change, and the paper never says so. Its place in the findings list is unchanged.
- **Reader questions:** three added to `questions/belal-2026.yaml`: the threshold reading for figs2, the same for figs3, and which ratio Figure 4d plots for fig4cd.
- **Text the outputs did not support:**
  - The `too_large` notes now carry the estimates printed in this run, in place of the old "about 200 s per run" and threading remarks.
  - The README and simulation notebook header no longer quote run times that are not printed.
  - The unprinted remark in the fig9g notes is removed.
  - The S12 and summary sentences about the paper contradicting itself now say this holds only under the claims file's reading.
- **NEURON version:** the deviation now says 9.0.1 was taken as the current release, and that 8.2.7 (which also has a Python 3.13 wheel) was not tried.
- **Round 2 is recorded** under `verifications` for all 44 claims, with the verifier's reasons and my responses. No finding is rated `critical`, so the round has no `findings` entries.

**Not done**
- **fig4cd:** the outcome and its P2/P1 assumption are kept. The verifier called the choice contestable but agreed with the outcome; it is now a reader question. The paper's 1 ms grid of timings was not run.
- **dSPN fast-decay fits (B1):** not reworked.
- **rlmer (B2):** not run, since the locked Python environment has no R.
- **Mixed-model optimizer (B3):** not changed.
- **Figure 7 dF/F:** why the per-ROI values differ from the paper's table was not traced.
- **dSPN estimates are rough:** they scale by a dSPN/iSPN timing ratio that moved between runs (0.80, 1.07, 1.55). The notes say so.
- `entry.yaml` still gives 56 min for the main notebook, which took 46 min this time. Editing it would have made the executed copies stale.
