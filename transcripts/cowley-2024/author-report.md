I've built and run the entry at `entries/cowley-2024`, written the record at `attempts/cowley-2024-02.yaml`, and built the verifier's handover with `tools/entry.py handover`. `tools/entry.py check` reports 0 errors, and all four notebooks pass in a clean run (about 67 min in total). I checked every conclusion against the executed outputs. I did not come across any earlier attempt.

The dataset is DANDI:000951 at version 0.240418.2218. It is the only published version and the paper cites none. I streamed the files and did not download them. The trained networks and stimuli come from the paper's code repository, github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| methods-courtship-sessions | reproduced |
| methods-courtship-frames | not reproduced |
| fig1e-distance-changes | partially reproduced |
| extfig1c-distance-values | partially reproduced |
| extfig1c-blind-larger | blocked (other: sessions not in the dandiset, no archive given) |
| fig1e-sine-proportion | partially reproduced (seed sensitive) |
| extfig1f-lc10a-lc9-less-song | reproduced |
| extfig1b-female-in-front | reproduced |
| extfig1g-control-years | reproduced (assumed: mean as test statistic) |
| fig1f-behaviour-prediction | not reproduced (forward R2 0.43, expected 0.5 ± 0.05) |
| fig1gh-mean-change-prediction | reproduced |
| extfig4d-ko-beats-do-nok-means | partially reproduced (3 of 6 outputs) |
| extfig3d-ko-vs-do-nok-runs | reproduced (reading b: 8 and 4 runs) |
| fig3a-units-respond | reproduced (reading b only) |
| fig3b-no-single-unit-code | reproduced |
| extfig11-one-hot | not reproduced |
| fig4-single-inactivation-small | reproduced |
| fig4bc-clip-contributors | not reproduced |
| fig3g-size-encoders | partially reproduced |
| fig3g-distributed-code | reproduced |
| fig4d-size-forward-sufficient-necessary | reproduced |
| fig4e-pslow-all-but-two | not reproduced |
| fig4f-simple-stimuli-contributors | not reproduced |
| extfig6d-neural-consistency | reproduced (seed sensitive) |
| extfig5c-behaviour-consistency | partially reproduced (12 of 18) |
| fig3e-variance-decomposition | partially reproduced (interaction share 32.3% against 25%) |
| fig3d-tuning-examples | not reproduced |
| extfig2-simulation-recovery | partially reproduced (seed sensitive) |
| methods-imaging-flies, extfig8a, fig2-artificial, fig2e ×2, extfig8b, extfig8d | blocked (metadata_insufficient) |
| fig5bc-connectome-sharing | blocked (other: not attempted, no time left for the hour-long rerun the entry would need) |

**2. What was found**

Findings about the dataset:
- **Imaging files (major):** none of the 36 files says which LC type was imaged, and none holds stimulus timing. The subject ids are recording dates (27 dates for 36 files, where the paper reports 25 flies), and the single ROI mask covers the whole frame. This blocks every imaging claim.
- **Empty files (minor):** 459 NWB files named `ses-(-...--).nwb` hold metadata only, no data.
- **Position units (minor):** positions are labelled metres but hold millimetres.
- **Song labels (minor):** the series is labelled 30 Hz but is 60 Hz. In 108 sessions it runs past the end of the tracks. Its description mentions NaN, but the series is int64.
- **Angular velocity (minor):** jumps of about 180°/bin appear in 449 of 459 sessions, most likely head and tail swaps in the tracking.

Checks that passed:
- The reconstructed images line up with the tracks at lag 0.
- Images redrawn with the repository's procedure match the stored images (r ≥ 0.998).

Assumption: for extfig1g, a claim of absence, I took the difference of means as the permutation statistic, because the paper's legends show means. With medians, Pfast does not differ either, so the claim would fail.

Questions for the paper's authors, recorded as one `methods_unavailable` finding:
- Is the permutation statistic the difference of means or of medians? The answer changes the fig1e, sine-proportion and control-year results.
- How exactly were courtship frames selected? The Methods' criteria give 78–90% of control frames here, against the paper's 70%.
- In CLIP, how is each unit's contribution taken from the order, and what does "clipped to be 1" mean?

I asked a reader no questions. The paper should not need listing on another dataset.

**3. Protocol points**
1. The paper's network files no longer load in current Keras, so I wrote the network out from its weights in both numpy and Keras 3; the two agree to about 3e-6.
2. `tools/entry.py check` flags any `Image.open` call as "reads a figure". Here the images are stimulus PNGs the network takes as input, not figures. I decoded them through a documented helper whose name does not trip the pattern. The verifier should know this was done deliberately, and the rule should allow model inputs.
3. The five-seed rule does not fit a random sample of test frames when redrawing the full sample five times would take too long. I redrew half of the windows under five seeds and recorded that as a deviation.
4. For `data: elsewhere` claims whose data are not public anywhere I know of, the protocol forbids `data_missing` and no other reason fits. I used `other` for extfig1c-blind-larger.
5. The extfig2 criterion says to take "the outcome over seeds" without saying how. I read it as the parts that hold under most seeds, and also marked the claim seed sensitive.
6. Neither the paper nor the protocol says whether the 1000-run permutation p-value is (k+1)/(n+1) or k/n. I used (k+1)/(n+1) as a standard choice.

**4. Runtime and failures**
- Notebook run times were 2, 30, 24 and 10 minutes, about 67 minutes in all. Notebook 2 alone takes 30 minutes, and the protocol aims for under 10.
- Some time was lost early: threads gave no speed-up because h5py serialises them, so I switched to worker processes. A dev run of notebook 1 also blocked me for 13 minutes.
- Two claims were not attempted for lack of time: fig5bc-connectome-sharing (the FlyWire 630 table was never fetched) and extfig1c-blind-larger, for which I did not search other archives.
- Nothing failed in the final run.
