The attempt on Lakhani et al. (2024) is finished: of the paper's 51 findings, 18 are reproduced, 8 partially reproduced and 25 not reproduced. None is blocked, and the label link I added also holds.

**These outcomes don't settle whether the paper is right.** The sorted units are not public, so I used my own automatic spike sorter in place of Kilosort 2.5 with hand curation. It keeps fewer units than the paper: 22 against 71 for P16 WT L5/6 RS, and 58 against 88 for P21 WT. A real effect can be missed, and "no difference" is weak evidence. All 51 findings are marked `assumed: true`.

The final clean run passed with 0 errors, and the handover is built in `executed/lakhani-2024/handover/`. Nothing is committed.

## 1. Outcomes

R = reproduced, P = partially reproduced, N = not reproduced. CW = columnar whisker, BW = best whisker, WD = whisker deprivation. "Curve" is the mean difference in the velocity response over the six velocities above 0.

| Claim | Outcome | Main numbers |
|---|---|---|
| session-label-link | R | 62 of 62 mice match |
| fig1c-rs-fs-boundary | P | boundary 0.719 ms (paper 0.72); overlap 25.6% or 12.8% (about 10%) |
| overlap-units-robust | P | 3 of 4 comparisons hold |
| fig2a-spontaneous-same-p16 | R | 0.68 vs 0.45 Hz, p = 0.082 |
| fig2b-overall-vrc-lower-ko-p16 | R | curve -7.3 Hz, p = 0.003 |
| fig2c-responsive-vrc-same-p16 | N | curve -6.9 Hz, p = 0.02 |
| fig2d-proportion-lower-ko-p16 | R | 71% vs 53%, p = 0.23 |
| figs1a-any-whisker-lower-ko-p16 | N | 77% vs 56%, p = 0.096 |
| figs2a-bw-vrc-same-p16 | N | curve -5.5 Hz, p = 0.021 |
| fig3a-wt-spontaneous-decrease-p16 | R | 0.68 to 0.36 Hz, p = 0.008 |
| fig3b-wt-overall-vrc-increase-p16 | N | curve -1.3 Hz, p = 0.64 |
| fig3c-wt-responsive-vrc-increase-p16 | N | curve -3.7 Hz, p = 0.17 |
| fig3d-wt-recruitment-p16 | N | 71% to 83%, p = 0.30 |
| fig3e-ko-spontaneous-decrease-p16 | N | 0.45 to 0.24 Hz, p = 0.16 |
| fig3f-ko-overall-vrc-increase-p16 | R | curve +5.9 Hz, p = 0.013 |
| fig3g-ko-responsive-vrc-increase-p16 | P | curve +4.5 Hz, p = 0.096 |
| fig3h-ko-recruitment-p16 | P | 53% to 76%, p = 0.10 |
| fig3dh-ko-wd-recruits-less-p16 | N | 76% vs 83%, p = 0.57 |
| fig3bf-ko-increase-smaller-p16 | N | WT -1.3 Hz, KO +5.9 Hz |
| fig4a-spontaneous-same-p21 | R | 0.42 vs 0.35 Hz, p = 0.54 |
| fig4b-overall-vrc-shape-p21 | N | curve -1.4 Hz, interaction p = 0.054 |
| fig4c-responsive-vrc-low-velocities-p21 | P | curve -6.4 Hz, interaction p = 7e-5 |
| table1-threshold-higher-ko-p21 | N | 308 vs 408 deg/s, p = 0.17 |
| table1-threshold-same-p16 | P | 267 vs 368 deg/s, p = 0.16; the BW units differ, p = 0.022 |
| table1-threshold-lower-wt-wd-p16 | N | 267 to 199 deg/s, p = 0.43 |
| table1-threshold-lower-ko-wd-p21 | N | 408 to 357 deg/s, p = 0.52 |
| fig4d-proportion-same-p21 | R | 23% vs 28%, p = 0.60 |
| fig5a-wt-spontaneous-decrease-p21 | N | 0.42 to 0.46 Hz, p = 0.49 |
| fig5b-wt-overall-vrc-increase-p21 | N | curve +2.0 Hz, p = 0.18 |
| fig5c-wt-responsive-vrc-same-p21 | R | curve -1.8 Hz, p = 0.64 |
| fig5d-wt-recruitment-p21 | N | 23% to 36%, p = 0.15 |
| fig5e-ko-spontaneous-same-p21 | R | 0.35 to 0.58 Hz, p = 0.12 |
| fig5f-ko-overall-vrc-increase-p21 | R | curve +4.8 Hz, p = 0.002 |
| fig5g-ko-responsive-vrc-increase-p21 | P | curve +4.8 Hz, p = 0.10 |
| fig5h-ko-recruitment-p21 | R | 28% to 46%, p = 0.06 |
| fig5-ko-wd-weaker-low-velocities-p21 | N | vs WT WD: slow -0.1 Hz, fast +2.9 Hz |
| fig5bf-ko-increase-smaller-p21 | N | WT +2.0 Hz, KO +4.8 Hz |
| fig6a-fs-overall-vrc-ko-p16 | P | curve -8.6 Hz, p = 0.013 (paper: not significant) |
| fig6b-fs-proportion-ko-p16 | R | 65% vs 40%, p = 0.058 |
| fig6c-fs-wt-overall-vrc-increase-p16 | N | curve -6.8 Hz, p = 0.067 |
| fig6d-fs-wt-recruitment-p16 | N | 65% to 58%, p = 0.59 |
| fig6e-fs-ko-overall-vrc-increase-p16 | N | curve +2.6 Hz, p = 0.29 |
| fig6f-fs-ko-recruitment-p16 | R | 40% to 53%, p = 0.24 |
| figs1b-wt-any-whisker-same-p16 | R | 77% to 83%, p = 0.59 |
| figs1cf-ko-any-whisker-same | N | P16 56% to 89%, p = 0.011; P21 35% to 53%, p = 0.034 |
| figs1d-any-whisker-same-p21 | R | 36% vs 35%, p = 0.91 |
| figs1e-wt-any-whisker-increase-p21 | R | 36% to 55%, p = 0.018 |
| figs2b-wt-bw-vrc-increase-p16 | N | curve -3.2 Hz, p = 0.17 |
| figs2c-ko-bw-vrc-same-p16 | R | curve +1.1 Hz, p = 0.60 |
| figs2d-bw-vrc-low-velocities-p21 | N | curve +0.5 Hz, p = 0.89 |
| figs2e-wt-bw-vrc-same-p21 | R | curve +2.1 Hz, p = 0.33 |
| figs2f-ko-bw-vrc-increase-p21 | N | curve +1.0 Hz, p = 0.55 |

- **Robustness:** 26 of the 49 claims run through all eight analysis variants keep the same outcome in every one.
- **Power:** with the paper's shares and my unit counts, the two WT recruitment tests had power 0.61 (P16) and 0.81 (P21). Most of the "no difference" tests on shares had power below 0.25.

## 2. Dataset, assumptions and questions

**Dataset findings** (version 0.240917.1434)
- **Critical:** the trial times of three mice do not match their recordings.
  - They are 240131 step 3, 240209 step 3, and 240629 steps 2 and 3.
  - Adding +203.13, -599.46 and +7.06 s restores a response 18 to 41 times baseline.
  - Eight blocks could not be tested because they did not stimulate the best whisker.
- **Major:** there are no sorted units.
- **Major:** genotype, deprivation, columnar whisker and layers are not in the files. All but the layers come from the paper's code repository.
- **Major:** recording 221005 is deposited twice, so the 63 files are 62 mice.
- **Minor:** the signal is labelled mV but holds microvolts, two files have wrong reference dates, and every session starts at 01:01:01.
- **Minor:** day 230718 is in the code's table but not in the dandiset.

**Assumptions**
- The substitute sort samples the same cells as the paper's. Its settings were fixed on yield and isolation before any comparison between conditions.
- The L4/L5a boundary is read by rule from the current source density, and L5/6 is the 700 um below it.
- The trial times of the three mice are corrected as above. Leaving those mice out is one of the variants.
- Where the ANOVA, Tukey or Table 1 method is open, every reading was run and one adopted.

**Questions for the paper's authors**
1. What were the L5/6 channel limits for each recording?
2. Which ANOVA term and which Tukey family were used, and how were the WT and KO increases compared?
3. Which test and which units are behind Table 1?
4. Were the trial times of the three mice right in the published analysis? The code's table has the same errors.

The record also notes that the code's missed-spike function does not return the share the Methods describe, and that its CSD source radius is very small. I asked no questions of a reader.

## 3. Protocol points

1. **Substitute method or block:** it does not say whether to block (`not_runnable`) or substitute when the core method cannot run but a substitute can. I substituted and marked every such outcome as assumed.
2. **Low power:** no outcome separates "differs" from "too few units to tell". I followed the criterion and gave the power in the notes.
3. **Wrong data times:** it does not say whether an author may correct them. I corrected them, recorded a critical finding, and added a variant without those mice.
4. **`with_labels` or `with_inputs`:** genotype and deprivation are labels, but the dataset holds no codes for them. I used `with_inputs`.
5. **Editing claims:** authors may write only link claims, yet dependent claims need `depends_on` and `data`. I added only those fields and changed no existing line.
6. **Duplicate files:** there is no finding kind for them. I used `other`.
7. **Runtime:** ten minutes is not realistic for streaming about 340 GB of raw signal. I accepted 22 minutes, under the limit of sixty.
8. **Edits after the run:** any wording change to the notebook or README forces a full re-run. I grouped my edits and re-ran once.

## 4. Runtime and failures

- **Runtime:** the final clean run took 1308 s (22 min). Work ended at about 07:00 UTC, before the 08:16 limit.
- **Lost hour:** an early script had no time limit and hung for about an hour.
- **Sorters that did not work:** `mountainsort5`, `tridesclous2` and `spykingcircus2` gave no units or contaminated ones, so I wrote my own.
- **Crash in development:** one full sort died, probably from memory, though I did not confirm the cause. Each session now runs in its own process.
- **First clean run:** it failed after 114 s on a worker start-up error, which I fixed. The next two passed.
- **Late corrections:** I changed plot legends and formatting before the last run. After it I corrected one number in the attempt record (noise about 5 units, not 4), and the check still gives 0 errors.
- **Stray names in `git status`:** `.bashrc`, `.idea`, `scripts` and similar are sandbox placeholders, not part of the entry, and should not be committed.
