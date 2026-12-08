No outcome changed in this round. The verifier agreed with all 26 outcomes, and the revised record still has 4 blocked, 2 reproduced, 3 partially reproduced and 17 not reproduced. `python tools/entry.py all` passed (check: 0 errors; both notebooks ran), and the executed copies match the entry as it now stands.

**The network results depend on the machine.** The re-run happened on a different machine, in the same locked environment, and the localisation networks gave different values with the same seeds. With the claim's seed, scheme (a) mean correlations are now 0.024, 0.050 and 0.039. The run the verifier reviewed had -0.033, 0.017 and 0.113. A second run on this machine repeated the new values exactly. All six localisation outcomes are the same in both runs. The notes, measured values and conclusion cells now give this run's values, and the record also gives the values the verifier saw. The cause isn't established. Different maths-library code paths on different CPUs are a likely candidate, but I didn't test that.

**fig9-best-group (the verifier's open question).** I ran both cross-validation schemes with both regressors under all five seeds.
- With the claim's seed, the best-group correlation and slope are within tolerance only in scheme (b): 0.690 / 0.542 with the in-sample regressor and 0.772 / 0.586 with the out-of-fold one. The best group is at 10 Hz, not size 7 at 6 Hz, so it stays partially reproduced.
- Scheme (a) is below tolerance under every seed.
- Under the other four seeds both values are within tolerance only once: scheme (b), in-sample regressor, seed + 4000.
- So the partial holds under two of the five seeds. I set `seed_sensitive: true` and changed the measured values to 0.69 and 0.542, the first reading that matches.

**Text corrections the verifier asked for:**
- **Share of trials:** "about a third" and "about a quarter" now read "17 to 34% of the paper's trials" everywhere (both notebooks, README, `entry.yaml`, record notes).
- **R cell 42:** the p range now starts at 0.049.
- **R cell 27:** "a quarter to a half (ratios 0.25 to 0.49)".
- **fig5 (R cell 34 and notes):** the comparison group's median is -2.42 to -3.33 uV per epoch and -0.21 to -0.79 uV over pooled samples.
- **table5 notes:** removed the MC and LDA per-seed counts that no cell prints.
- **Environment sentence:** removed the unsupported "values vary between environments about as much as between seeds" from Loc cell 6 and the Loc summary, replaced by the observed dependence on the machine.
- **Clock offset:** the README, R cell 17 and the R summary now say the outputs bound the onset offset only to about 0.2 s.
- **Finding 1:** now says 20,814 of 74,400 images are annotated, so about 72% of trials cannot be used. Its severity stays `major`.

**Recorded:** round 2 is under `verifications`, with all 26 claims agreed, the verifier's reasons in its own words, and my responses. No finding is rated `critical`, so the round has no `findings` entries. The verifier reported no new misreading of the claims file, so `questions/matran-fernandez-2017.yaml` is unchanged.

**Not done:**
- The README and `entry.yaml` runtimes are now too low: about 46 and 28 minutes in this run, against the 30 and 8 they state. Correcting them would change the entry and force another 75-minute run, which would have finished after the 13:02 cutoff.
- The verifier says "the other 15 not_reproduced outcomes", but there are 17. I recorded each claim's reason against its own cell and did not repeat the count.

Nothing is committed.
