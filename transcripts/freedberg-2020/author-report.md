# Attempt freedberg-2020-01: report

I finished Author steps 1 to 6. The last full run passed in 1581 s, `check` gives 0 errors, and the handover is in `executed/freedberg-2020/handover/`. I committed and pushed nothing.

**5 claims are reproduced, 8 partially reproduced, 3 not reproduced and none blocked.**

Most outcomes turn on one detail. The Methods size a cluster by its summed p-values, and taken literally this discards the strongest effects. The claims file makes that test decide. The usual summed statistic is shown as a variant and comes closer to the paper on several claims.

## 1. Outcomes

"n of 64" counts the combinations of the open analysis choices O1 to O5 that give the stated outcome.

| Claim | Outcome | Test as written | Summed statistic (does not decide) |
|---|---|---|---|
| fig1-active-amplitude | partially | 13.0, 12.3, 25.8 uV (paper 13.9, 12.9, 23.0) | no test involved |
| fig1-sham-lower-amplitude | partially, assumed | 9.3, 10.9, 15.9 uV (paper 10.9, 12.5, 17.9); below active everywhere | no test involved |
| fig4-topographies-converge | reproduced, assumed | map correlation about 0 to 0.12 up to 60 ms, 0.88 at 80 ms, 0.92 to 0.93 at 100 to 200 ms | no test involved |
| fig5-repeatability-peaks-early | reproduced | peaks at 22, 20, 19 ms | no test involved |
| fig5-repeatability-duration | not reproduced | 0 of 64 | partially; from 15 ms to 334, 289, 425 ms |
| fig5-repeatability-drop | reproduced, assumed | mean 136 ms (paper 136) | supplies the end of significance |
| fig6-common-epochs | partially, assumed | 2 of 64; first epoch only | partially; first epoch in 64 of 64 |
| fig6-rise-onsets | partially, assumed, **seed-sensitive** | 3 of 64; no second onset | reproduced in 19 of 64 |
| fig6-early-similarity-by-comparison | not reproduced, assumed | same in 60 of 64 | not reproduced; paper's pattern in 7 of 64 |
| fig6-no-common-early-epoch | partially, assumed | none common; at most 1 at once (paper 4) | partially; at most 5 |
| fig6-first-onset-by-comparison-type | partially, assumed | 15 of 64 have Figure 6's order | partially in 42 of 64 |
| fig6-similarity-decay | reproduced, assumed | 253.5 ms (paper 263), but only 2 of 64 | reproduced in 38 of 64 |
| fig6-m1-ppc-early-similarity | partially, assumed | 15 of 64; first is 49 to 163 ms | partially; 29 to 42 ms |
| fig6-m1-dlpfc-dissimilar-until-112 | reproduced, assumed | 101 ms, but only 5 of 64; main combination 181 ms | 4 of 64; main combination 58 ms |
| hjorth-does-not-change-results | partially, assumed, **seed-sensitive** | 3 of 4 dependent claims unchanged; 4 of 4 under one seed | 3 of 4 |
| early-components-site-specific | not reproduced, assumed | no common epoch early or late | reproduced in 62 of 64 |

The last two reproduced claims in Figure 6 (similarity decay and M1 against DLPFC) have thin support, because their criteria accept any one combination.

## 2. Dataset, assumptions and questions

**Dataset findings, all rated minor**
- **Missing files:** there is no README, participants, events or electrodes file, and the event `R128` is undescribed.
- **Wrong file name in headers:** all 120 `.set` files name a data file that is not in the dataset.
- **Short recording:** sub-07 active M1 has 101 usable pulses, where the paper gives 150.
- **Markers without a pulse:** there are nine, in four recordings.
- **Saturated electrodes:** in five recordings an electrode is at the amplifier's limit for over half the time, with no flag.

The counts, pulse timing, hemisphere of the coil and duplicate checks showed no other problem. They cannot separate M1 from PPC, or prove which recording is sham.

**Main assumptions**
- The pipeline is Python, not EEGLAB, with TESA's default rules from its October 2017 code.
- The channel threshold of 5 is a kurtosis z score.
- Electrode positions come from a standard template.
- The paper's rejection by eye is not reported. The main reading uses the automatic rules, and the other adds my own review of the components.

**Questions for the paper's authors**
- Was cluster size the sum of p-values or of the test statistic? Which pointwise test and baseline value were used?
- Which channels and components were removed, and by which rules? Were removed channels interpolated? Which Hjorth neighbours were used?
- How were the 136, 90 and 196 ms latencies and the peak-to-peak amplitude measured?
- Is the 30 and 89 ms onset order that of the text or of Figure 6, which show opposite orders?

**Question for a reader** (`questions/freedberg-2020.yaml`): should O5 include a first ICA round that rejects only pulse-related components, as the Methods suggest? Sham amplitudes would then be 11.0, 12.5 and 17.3 uV and that claim reproduced. Active DLPFC would fit worse (28.6 uV).

## 3. Protocol points

1. **Best-of-combinations is only defined for "reproduced".** I applied "under one combination" to partial outcomes too. The protocol could ask for the share of combinations.
2. **It is unclear when `assumed` applies to a best-of outcome.** I set it for all of them.
3. **The paper's literal test conflicts with the article it cites.** I followed the claims file and showed the other test beside it.
4. **Seeds are per claim, but many claims share curves.** I used the seeds of `fig5-repeatability-duration` and `fig6-common-epochs`, and said so in the deviations.
5. **Seed sensitivity is undefined for best-of outcomes.** I compared the best-of outcome across seeds; the combinations behind it can change.
6. **"No embedded numbers" conflicts with a review by eye.** I kept the review as a list in `tep.py`, with fingerprints checked against the data.
7. **`measured` cannot hold a missing value.** I left it out where an expected quantity had no result, and explained in the notes.
8. **The drop claim needs an end of significance that the test does not give.** I used the summed statistic's end and also ran the paper's.
9. **The ban on downloads does not mention derived results.** I cached about 4 GB of those in the temporary folder during development, but no raw recordings.
10. **Any text edit forces a full re-run.** Correcting one count in a markdown cell cost 26 minutes.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 26 minutes and streams 48 GB: 19.8 minutes for the data and 5.8 for the cluster tests. This misses the protocol's ten-minute aim.
- **Runs:** all three full runs passed (1508, 1533 and 1581 s). The last two gave identical printed results apart from timings.
- **Fixed during development:** flat channels were being kept, and two loader checks ran after interpolation instead of before it. A deprecated template name that flooded the output with warnings was replaced by an identical one.
- **For the commit:** `git status` also lists sandbox placeholders such as `.bashrc`, `.vscode` and `scripts`. Stage only `attempts/freedberg-2020-01.yaml`, `questions/freedberg-2020.yaml` and `entries/freedberg-2020/` by name.
