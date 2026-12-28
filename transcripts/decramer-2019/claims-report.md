I wrote `claims/decramer-2019.yaml` with 41 claims, and the checker reports 0 problems. Nothing was committed, and I did not open the dataset's files.

**Text read**
- I read the version of record (PMC6759181 text) with its full Methods. The supplement is S1 to S4 Fig; I read the legends only.
- There was no PDF under `paper/`. I fetched the publisher's XML for the d′ formula and viewed Figures 2, 3 and 5 to 9 on the PLOS site. I used them for axes and conventions only; no expected value was measured from a figure.
- The paper links no analysis code, only "custom-written Matlab", so nothing settles what the Methods omit.

**Counts**

| | Claims |
|---|---|
| Total | 41 |
| With a quote | 41 (none inferred) |
| With statistics | 11 |
| With expected values | 27 |
| With a criterion | 41 |

**Details left open, with the readings named**
- **Spike window:** 50 to 300 ms, or the whole presentation.
- **High-gamma window:** 0 to 400 ms (0 to 900 ms for stereo), or 50 to 300 ms.
- **Spike baseline:** 200 ms or 100 ms before onset.
- **d′ sigma:** root of half the summed variances, or half the root of the sum.
- **Permutation tests:** one-sided or two-sided. For averages, trial labels or channel means are permuted.
- **Comparison set:** shapes and outlines pooled, or shapes only.
- **Responsive for spikes:** tested on intact shapes, or on all conditions.
- **High-gamma channel threshold:** p < 0.001 or p < 0.05.
- **LFP artifact cut:** 95th percentile per channel, or over all channels.
- **Latencies:** bin centre, bin start, or 25 ms steps. The standard error is over trials, bins or units, depending on the claim.
- **Ranking:** regression on every channel's response or on the 20 means. Several half-maximum definitions are named.
- **Position ANOVA:** three sets of factor levels.
- **3D structure:** two meanings of "no reversal in selectivity".
- **Receptive fields:** the unit of the Gaussian sigma, the interpolation method, and which neurons are averaged.
- **Terms with no definition:** "broad-band" and its correction, "lower frequency bands", "in the hotspot" and "close to the hotspot".

**Contradictions in the paper, noted in the file**
- 3D selectivity latency is 275 ms in the Results and 225 ms in the Discussion. Either is accepted.
- Patient 2 has 242 selective channels in one place and 240 in another.
- Two Table 2 entries for scrambled lines in patient 1 look misprinted and are not used.
- The paper reports "no significant tuning" for scrambled controls, but one Table 2 interval excludes zero.

**Missing from the paper**
- The example neurons (Figures 2A, 4, 7A and 8C) and the example channel (8D) are not identified. Claims resting only on them can be tested only if the dataset names them.
- The spike-sorting settings and the receptive-field presentation time are not given.
- There are no numbers for multi-unit clustering, and the counts of 3D-selective high-gamma channels appear only as percentages.
