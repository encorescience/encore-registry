No outcome changed in round 2. Both model claims are still reproduced with an assumption, `fig1b-natural-sparsity-varies` is still blocked (`other`), and the 39 dataset claims are still blocked (`data_missing`). The verifier agreed with all 42 outcomes and rated no finding critical, so nothing went under `proposed`. The final run of `python tools/entry.py all entries/gou-2024` passed in 304 s (the notebook prints 4.9 min), and `entry.py check` reports 0 errors.

**Corrected**
- **fig1b access text:** the verifier was right that the record had the runs reversed. The host's answer differs from run to run:
  - the notebook run the verifier reviewed got HTTP 200 with a bot check page;
  - a run during the first revision got HTTP 403;
  - both requests in the final run timed out.

  The notes and the round-1 response now give each of these. The cell 0 table, the Summary and the README now say the host served neither the record nor its files, naming the three answers, so they stay true whatever the next run gets.
- **Unit L2 norm argument:** dropped from the `figs3-lnl-model` deviation. The helper docstring now says the filter forms have unit norm in any time unit shared by t and τ, so the norm does not pick the unit.
- **README runtime:** now gives the last run's 4.9 min, 29 s of it reading the files' metadata; `runtime_minutes` in `entry.yaml` is set to 5.
- **Round-1 record:** the `figs3-lnl-model` reason now includes the two points it had left out: the narrow ms convergence pass (0.964 against 1.139) and `conv_a` failing for 2 of 5 seeds at N = 3600.

**Added**
- **Figure 1G comparison:** I read Figure 1G from the version-of-record PDF in `paper/` and added a markdown cell and a code cell before the conclusion. The new cell prints the model's positive filter peak at each fill fraction, for every reading and seed at N = 36,000.
  - In the model the peak falls with fill fraction: Spearman −0.83 to −1.0, and 0.061 to 0.031 in ms under the claim's seed.
  - In the data, read by eye, the peak rises from about 3 at 1/30 to about 4 at 30/30.

  So the model gets the ordering wrong, as the paper says. The conclusion cell and the notes now say this, and that the criterion does not test this part.
- **Round 2 under `verifications`:** all 42 results, in the verifier's words, each with a response. There is no `findings` block because no finding is rated critical. The verifier's comments on findings 2 and 4 are recorded under `reviewed`, and their severities are unchanged.

**Not done**
- The `figs3-lnl-model` outcome still rests on taking the model's time unit as milliseconds. The verifier called that reasonable but not compelled, and said the discrete 30 Hz reading is also plausible. That reading passes in only 2 of 5 seeds, and the notes and deviations say so.
- No new question went into `questions/gou-2024.yaml`. The verifier reported no new place where the claims file misreads the paper, and its open point 5 is already there.
- The record's `missing_datasets` entry for the Dryad deposit is unchanged.
