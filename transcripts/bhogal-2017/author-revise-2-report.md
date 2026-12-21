All 15 outcomes are unchanged. The verifier agreed with every one in round 2, and no proposed changes were needed. The entry was re-run with `python tools/entry.py all entries/bhogal-2017`: the notebook passes (118 s), the checks show 0 errors, and no number changed.

**What I corrected, one item per point in the report:**
- **dfa-alpha-not-correlated:** the output cell printed p only to five decimals (0.00002). It now prints p in scientific notation, and shows 1.51e-05 under reading (c) and 2.41e-05 under (a) and (b). These are the values the conclusion and the notes already gave.
- **osv-entropy-vs-hrv-rrv:** I removed the statement that the literature values use m = 2, because nothing supported it. The conclusion and the notes now say the paper's 0.877 is the m = 0 estimate and that the paper does not give the m of the literature values.
- **table2-no-age-difference-spo2-sd-dfa:** the conclusion and the notes now say that under readings (a) and (b) some group means are outside the tolerances and some are inside, with examples from the printed table (young alpha1 1.396, old alpha1 1.441, young alpha2 0.929 under (b)).
- **fig7-mse-lower-in-old:** the conclusion now limits the per-scale Welch tests to reading b-i, the only reading they are printed for.
- **README and summary:** they no longer say the deposited script and PhysioNet's programs were run. They now say the measures are computed as those programs compute them, using the Python ports in `osv.py`, and that neither the script nor the programs were run.

**Recorded:** round 2 is now under `verifications` in `attempts/bhogal-2017-01.yaml`, with each claim's agreement, outcome, the verifier's reason and my response. The round-1 point that was missing is recorded there too: the verifier could not test `series` and `load` on the real data. I made no change for it, because the notebook runs both on all 36 records every time (`load` in cell 1, `series` in cells 4 and 7), and cell 4 compares each series with the record's text copy.

**Not done, and why:**
- No `findings` list for the round: no finding is rated `critical`. I noted in `reviewed` that the verifier would not rate any finding critical.
- No question added to `questions/bhogal-2017.yaml`: the verifier found no place where the claims file misreads the paper. The existing question about the DFA split stays.
- Nothing committed, as instructed.
