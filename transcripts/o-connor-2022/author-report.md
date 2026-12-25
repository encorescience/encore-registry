I finished the reproduction attempt on O'Connor et al. (2022): of the 29 claims, 10 are reproduced, 8 partially reproduced, 11 not reproduced and none blocked. The entry ran from a clean environment, `entry.py check` gives 0 errors, and the handover is in `executed/o-connor-2022/handover/`. I haven't committed anything.

A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

"Assumed" marks an outcome that another reading or variant I ran would change.

| Claim | Outcome | Assumed | Main number |
|---|---|---|---|
| fig3-within-above-between | partial | | T = 13.1, paper 26.73; within is above between in 31 of 31 sessions |
| fig3-connectomes-similar | reproduced | | 25 of 25 correlations, smallest r 0.69 |
| fig3-somatosensory-visual-lower-within | reproduced | yes | 10 of 10 |
| suppfig1-within-higher-infraslow | reproduced | yes | 5 of 5 groups |
| fig4-range-greater-infraslow | reproduced | | 15 of 15 maps |
| fig4-seed-maps-bilateral | reproduced | yes | 18 of 18 maps |
| fig4-retrosplenial-anesthesia | partial | | holds in delta, not infra-slow |
| fig4-somatosensory-anesthesia-infraslow | not reproduced | | opposite sign in 7 of 8 mice |
| fig4-somatosensory-anesthesia-delta | reproduced | yes | very weak: differences of -0.003 and +0.001 |
| fig4-visual-anesthesia | not reproduced | | none of the three signs holds |
| suppfig2-covariance | partial | yes | maps alike in 6 of 6; no change of direction at the seed |
| fig5-seed-maps-bilateral | reproduced | | 24 of 24 maps |
| fig5-interneurons-differ-alike-infraslow | not reproduced | | no cell type shows the full pattern |
| fig5-interneurons-delta | reproduced | yes | SOM posterior difference only +0.011 |
| fig5-som-distinct-from-pv-vip | not reproduced | yes | SOM and VIP are closest in infra-slow |
| suppfig3-4-som-distinct | not reproduced | | at most 1 of 4 |
| fig6-differ-from-random | partial | yes | 38 of 40, same under five seeds |
| fig6-wakefulness-infraslow-no-change | not reproduced | yes | efficiency and transitivity differ, 8 of 8 mice each |
| fig6-wakefulness-delta | partial | yes | 3 of 4 measures; modularity does not differ |
| fig6-som-distinct | not reproduced | yes | direction 17 of 18; 2 of 6 significant against SLC |
| fig6-pv-vip-lower-modularity | not reproduced | | lower in 5 of 8, same under five seeds |
| fig6-pv-vip-similar | not reproduced | yes | infra-slow modularity differs, p = 0.0011 |
| fig6-pv-vip-transitivity-trend | not reproduced | yes | lower in 3 of 6 |
| fig6-pv-vip-band-dependent | reproduced | yes | 3 infra-slow comparisons, none in delta |
| suppfig6-7-threshold-trends | reproduced | yes | 13 of 13 keep their sign |
| suppfig8-disjoint-above-60 | partial | yes | 2 of 10 graphs already split at the 60th percentile |
| fig7a-wakefulness-infraslow | not reproduced | yes | anesthetized higher by 0.24 SD |
| fig7a-wakefulness-delta-biphasic | partial | yes | flips, but does not revert |
| fig7b-cell-types | partial | | delta order holds; infra-slow groups differ |

## 2. Dataset, assumptions and questions

**Dataset problems, all rated minor:**
- It holds 25 mice where the paper has 23. SLC03 is there only anesthetized and SLC08 only awake.
- 11 runs are incomplete or short, and PV03 and VIP11 have less than 60 minutes in total.
- Cyan and violet frame counts differ by more than 2 in 13 of 670 file pairs, with no timestamps.
- Every series starts at time 0, and session start times are file-writing times.
- The grid spacing is 0.25 mm; landmarks give about 0.019 mm.
- Age, sex and genotype are missing, and every line has the same indicator name.
- The PV04 and PV05 images are turned about 90 degrees, with no note.

**Main assumptions:**
- **Runs:** I used 99 of the 226 runs, the first three full runs per session. This lowers statistical power.
- **Atlas:** it is my own projection of the Allen CCFv3, aligned by two landmarks per session that I read by eye.
- **Graphs:** they have 40 regions, not 56, with none in the temporal association or auditory networks.
- **Open method details:** I took the reading the claims file marks (a), or the nearest that could be run.

**Questions for the paper's authors:**
- Can they share the 2D atlas, masks and registrations, and name the four excluded regions?
- What were the filter's order and phase?
- For Figure 6, is an observation a run or a mouse? What do the Bonferroni family and the percentile cover, and which partition gives modularity?
- Which bins normalize the spectra, and at which frequencies does the Figure 7A difference flip and revert?
- Which four runs were left out for motion?

I also recorded two inconsistencies in the paper: "60 regions per hemisphere" against 56 in total, and two p-values for the same T. I asked a reader nothing.

## 3. Protocol points

1. **Subsets of large datasets:** there is no rule for when a subset is acceptable instead of `too_large`. I fixed the subset before seeing results and recorded it on every claim.
2. **Hand-read landmarks:** "no embedded numbers" does not say whether these are allowed. I listed them as an input and drew the atlas fit for every session.
3. **Link claims:** it is unclear whether registering to an outside atlas needs one. I judged not, since no records are matched.
4. **`assumed`:** the text covers readings of the paper, not variants of my own such as the mask or the mouse selection. I set it when either changed the outcome.
5. **Readings that cannot be run:** O2 (a), with 112 nodes, does not fit the atlas. I ran the nearest version and said so.
6. **Text edits:** changing one sentence of a conclusion forces a full re-run. I did two full runs for this reason.
7. **Checks outside the notebook:** they may be mentioned but not supply numbers. Leaving out the 7 runs with mismatched cyan and violet frames turned `fig5-interneurons-delta` partial, so I recorded that without numbers. That check did not cover `suppfig8-disjoint-above-60`.

## 4. Runtime and failures

- **Runtime:** the notebook takes 41 minutes, about 37 of them streaming.
- **Failures:** neither full run failed. The second corrected a wrong description of the motion reference frame and gave the same numbers.
- **Not available:** the supplement, so claims that cite supplementary figures were tested without seeing them.
