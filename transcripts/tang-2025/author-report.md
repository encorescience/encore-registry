The run is finished: entry written, locked, checked (0 errors) and run clean (pass, 180 s), and the handover is built in `executed/tang-2025/handover/`. Nothing is committed. I saw no earlier attempt on this paper, by accident or otherwise.

## 1. Outcomes (27 claims)

| Claim | Outcome |
|---|---|
| github-stallogram-link | reproduced |
| fig2ab-double-exponential-fits-better | reproduced |
| tables2-single-exponential-coefficients | reproduced (6/6 in tolerance) |
| tables3-double-exponential-populations | reproduced (8/8 in tolerance) |
| fig2c-downsampled-bessel-matches-oct | reproduced |
| fig2c-long-stalls-similar | reproduced |
| figs1-one-hour-shifts-to-slow | reproduced, rests on an assumption |
| figs7-10min-fits-equal | reproduced |
| fig3a-rates-exponential-minority-frequent | reproduced (low-rate reading (b) only) |
| fig3b-oct-fewer-low-rate | reproduced |
| figs3-duration-not-related-to-rate | reproduced, rests on an assumption |
| fig4-most-stalls-short | partially reproduced |
| fig4-duration-distributions-comparable | not reproduced |
| fig5a, fig5b, fig5-bessel-repeatability-rises-with-duration | blocked, metadata_insufficient |
| fig6c-frequent-stallers-repeat, fig6d-oct-more-frequent-stallers | reproduced |
| fig7a-stroke-incidence-differs | reproduced |
| tables4-stroke-prevalence | not reproduced (2/5 in tolerance) |
| fig7bc-stroke-shift-to-frequent | reproduced |
| fig7d-stroke-more-stalls | partially reproduced |
| fig7e-stroke-short-stalls-fraction | not reproduced |
| discussion-more-stalling-in-bessel, discussion-plasma-only-stalls | reproduced |
| figs4-imaging-sequence-no-effect, figs8-branch-order-venous | blocked, data_missing |

## 2. Dataset, assumptions and questions

**Version pinned:** 0.260921.1805, the only published version. The stall-o-grams come from GitHub BUNPC/OCTBesselStalls at commit 17dfa04, as the claims file directs.

**What was found about the dataset:**
- **No stall annotations (major).** The NWB files hold no stall-o-grams, although the processing module says they "contain angiograms and stallograms". The stall-o-grams are only on GitHub. The control mice and branch orders are nowhere.
- **No capillary identity or position (major).** None is deposited anywhere, so the 1-week and OCT-vs-Bessel repeatability of Figure 5 cannot be computed.
- **Ages (minor).** Files give 19, 20 or 30 weeks against the Methods' 12 to 16, and subject 002 is 20 weeks old both in 2023-11 and in 2024-08.
- **Time axis (minor).** Every image series stores time on the last axis, where NWB puts it first.
- **Missing metadata (minor).** No pixel size, depth spacing, devices, or offset between the OCT and Bessel recordings.
- **No duplicate recordings** were found, in the NWB images or the stall-o-grams.

**Problems in the paper's repository:**
- One Bessel stall-o-gram row (Mouse001_1) carries an undocumented code 3. Counting it as a stall gives 321 capillaries (Supp. Fig. S3); not counting it gives 320 (Figure 3a).
- The Figure 4 legend's n = 809 and 662 stalls are exactly the counts with each capillary's first stall left out. Figure4.m, which draws the figure, counts every stall (1056 and 982).
- The precomputed OCT repeat counts (OCTRepeatRate.mat) do not match the repository's own stall-o-grams.
- Equation (4), as written, cannot give the reported repeatability values.

**Assumptions:**
- figs3: the four readings disagree. I adopted a t-test on per-capillary mean durations (OCT p = 0.055, Bessel p = 0.68). The rank-sum and Spearman readings are significant.
- figs1: the code's start point gives two tied components. I broke the tie with the Results' rule that the slow population has tau above 20 min. Other start points give a slow share of 0.973, so the claim holds there too.
- Code 3 is read as not a stall.

**Questions for the paper's authors** (recorded as findings):
- Which test supports the Supp. Fig. S3 statement.
- How the Table S4 fits were made, since my fit is the minimum at every timepoint and still misses day 2, week 1 and week 2. Also which weighting the log-rank test used (all three common weightings agree here).

**Question for a reader** (`questions/tang-2025.yaml`): should fig4-most-stalls-short, fig7d and fig7e count stalls without each capillary's first stall? That count reproduces the paper's n and makes fig7e hold (week 2 p = 0.016, week 4 p = 0.015).

## 3. Where the protocol was unclear

1. **GitHub as `data: elsewhere`.** The protocol describes `elsewhere` as another public archive; GitHub at a commit is not one the registry reads. I used it as a pinned input, as the claims file directs.
2. **Claims only half testable.** fig5a has consecutive-period values I can compute but 1-week values I cannot. The protocol has no rule for this. I blocked the claim and put the computed values (which match the paper under reading (b)) in the notes.
3. **Problems in the paper's repository data.** It is unclear whether these are `about: data` or `about: paper`. I used `about: paper`, as they are not in the dandiset.
4. **Clock check against the time limit.** A full OCT volume is 31 GB, so I checked OCT on a subset of one file only and could not establish its clock. Bessel was checked on all 12 files, consistent with a shared clock but weakly.
5. **`measured` for fig4-most-stalls-short.** The claim has one expected fraction that covers two methods. I recorded OCT's value and gave Bessel's in the notes.

## 4. Runtime and failures

About 40 minutes in total, from 17:11 to 17:51 UTC. The notebook takes about 3 minutes, mostly streaming the Bessel stacks. Nothing failed. One conclusion was wrong in my first draft (which start point of the 1-hour fit had the lower error); I fixed it in the notebook and the record and re-ran.
