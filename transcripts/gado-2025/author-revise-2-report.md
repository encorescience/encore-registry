I've answered every point in the round-2 report and re-run the entry (`python tools/entry.py all entries/gado-2025`: 0 errors, notebook passes in 722 s). The numbers that changed are in the cluster-test outputs and the conclusions now match them. Nothing is committed.

**Outcomes:** none changed and I proposed no change. There are still 34 reproduced and 2 partially reproduced.

- **acq-hr-exp1 stays reproduced, with `seed_sensitive: true`.** The verifier would rate it partially reproduced, and that disagreement is recorded under round 2.
  - The verifier was right that the notebook judged significance by the code's rule (p < .05) and not by the criterion's (length above the 95th percentile of the null). The cluster tests now apply the criterion's rule and print the code's rule beside it.
  - Under the claim's own seed the early cluster is 11 samples against a critical length of 10.0, so the claim holds.
  - It fails under the other four seeds (critical length 11 or 12), all five runs with 10,000 permutations, the pooled 50,000 permutations (critical length 11.0) and the five reruns in the acq-physio-no-spai section.
  - I kept the outcome because the protocol takes the outcome under the claim's seed with the criterion's 1,000 permutations and uses `seed_sensitive` to flag this kind of case. The notes, conclusion, summary and README now say plainly that every more precise estimate gives one significant cluster, which would mean partially reproduced.
  - No other claim changes under the criterion's rule. In one variant the verdict differs: the code's OLS model for Experiment 1 heart rate drops its early cluster with 1,000 permutations. It decides no outcome, and it is noted.

**Added or corrected:**
- **New `provenance` cell for the three statements that had no printed output.** It prints:
  - that all 24 pinned files are still the current version on OSF, with the same hashes;
  - that versions 1 and 2 of `pupil.csv` have no `Proportion` column;
  - the 88.23% (SD 3.09%) pupil value that the paper's code printed;
  - the lines of the paper's code (`plot_physio.py`, lines 285–286) that decide a cluster is significant, and that scipy counts ties at half weight there.
- **Text the verifier showed was wrong, now fixed:**
  - The acq-pupil conclusion: the legend's N of 48 is met.
  - The previous-behavior participant variance is "at or near zero", not "at zero".
  - The skin conductance mixed-model cluster is at 3.7 to 4.6 s.
  - Test-phase gaze windows run 0.85 to 1.04 times the phase duration. This is fixed in the notebook and in finding 3.
  - The 13,930 left-out distance samples now have a printed breakdown: 13,924 with the friendly and unfriendly agents, 2 with all three agents, and 4 with the neutral agent alone.
  - "17 and 18" participants with both skin conductance interactions is now labelled as the file as deposited. The judged test runs on 17 and 16. This is fixed in the summary, the README and finding 2.
- **New question for a reader** in `questions/gado-2025.yaml`. It covers the verifier's report that the acq-scr-none criterion misattributes the Figure 3 legend's N of 37 and 41 to the code's skin conductance response check. The claim is unchanged, and the outcome is the same either way.
- **Round 2 recorded under `verifications`:** all 36 claims, with the verifier's reasons and my responses. No finding is rated `critical`, so the round has no `findings` list. Its `reviewed` text notes the verifier's view that finding 2 (major) is not critical.

**Not done:** the claims file is untouched, as required.
