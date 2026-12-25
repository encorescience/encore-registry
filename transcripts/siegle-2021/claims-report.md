`claims/siegle-2021.yaml` is now up to the current protocol, and the quote checker reports 0 problems. I left out the old `checks` entry because it covered the previous text, so the file still needs its second-reader check.

## Text and code read
- **Text:** the NIH author manuscript (PMC10399640), with the main text, Methods and all figure and Extended Data legends. I did not read the version of record.
- **Missing:** there was no PDF or Supplementary Information. The paper cites no supplementary figure or table, so no claim rests on one.
- **Code:** the paper's figure repository (commit `4f8bcc2`), `ccg_jitter` (commit `6559a4d`) and AllenSDK v1.8.0. The repository includes images of some panels and printed notebook outputs, which I saw before writing criteria. The file's opening comment says so, and none of those numbers is an expected value.

## Counts

| | Claims |
|---|---|
| Total | 41 (40 findings, 1 link) |
| With a quote | 40 |
| With statistics | 14 (23 p-values) |
| With expected values | 23 |
| With a criterion | 41 |

## Datasets
- **000021 and 000022:** the claims on all 58 experiments rest on both. The cross-correlogram (CCG) claims rest on 000022 alone.
- **000253:** no claim rests on it. Its archive description is of a later OpenScope oddball experiment, and the paper never names it. Its listing as a primary dataset for this paper should be reviewed.
- **No dataset given:** the anatomy and behaviour claims are `elsewhere`, except `fig4b-behaviour-performance`. The paper names no deposit for those raw behaviour sessions.

## What changed
- **Data fields:** claims on the 58 experiments moved from `elsewhere` to `dataset`, or to `with_inputs` where the test needs hierarchy scores or layer labels.
- **New claims:** `survey-total-units`, `methods-area-targeting`, `ed7a-offset-spread`, `ed7d-median-offset-vs-hierarchy` and `ed10b-layerwise-hierarchy`.
- **Details now settled by the paper or its code:**
  - The 15,713 units are counted after the latency cut.
  - All flashes, dark and light, enter the latency.
  - The baseline rate is the overall firing rate.
  - CCGs use the 2 s presentation in 1 ms bins, and the 25 mice are listed by ID.
  - The notebook's zero-lag convention matches the Methods.
  - The 332 probes come from the 58 experiments.
- **Corrections:** the 5.7 probes per mouse is restored, since the Methods do state it. The link claim no longer credits the wrong script for a table.
- **Dependencies:** `depends_on` now names the claim that selects the units or pairs.

## Details left open

| Claim | Open detail | Readings named |
|---|---|---|
| `fig2-sharp-peak-pairs` and its dependents | Unit filter for CCGs | Significant receptive field; all non-noise units; Extended Data Fig. 1j filters |
| `fig2d` | Which example mouse | Each of the 25 |
| `ed7a` | Central offset | Mean (Methods); median (legend) |
| `ed7e` | Number of area pairs | 21 decide; 15 shown |
| `ed7fg` | Trial length and units in the grey period | 2 s segments, 1 s shown; units above 2 Hz in that period, grating-selected units shown |
| `ed9bc` | Part of the 1 s grey interval searched | 30 to 250 ms; 30 ms to the end |
| `fig1g` | How the 1.4% is averaged | Pooled units; mean across mice |
| `methods-area-targeting` | Denominator | 58 experiments; probes inserted per area |
| `ed10ce` | How areas are combined | Mean over areas; pooled offsets |
| `fig4b` | How the mean is taken | Over sessions; over mice |
| `fig4f` | Active above passive | In every area; in the mean over areas |
| `ed9p` | Test for "better than chance" | Mean minus s.e.m. above 0.5; one-sided t-test |
| `methods-gaze-stability` | Distance measure | Radial; larger of the two axes |

For `ed10b-layerwise-hierarchy`, the paper gives no rule for "similar". I read it as the same sign of correlation in each layer.

## Missing from the paper
- **Values given only in figures:** the Extended Data Fig. 7d and 7e coefficients and the pairwise p-values of Extended Data Fig. 9.
- **Not in the repository:** the per-mouse unit tables behind the CCG analysis.
- **Mismatch between paper and code:** the paper gives a peak offset SD of 3.7 ± 0.2 ms, but its notebook prints 4.23 ± 0.14. The expected value follows the paper.
