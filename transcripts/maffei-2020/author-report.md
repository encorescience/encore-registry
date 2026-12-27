The attempt on maffei-2020 is finished: of 42 claims, 18 are reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked for missing data. The checks report 0 errors, the notebook runs from a clean environment, and the handover package is built. I have not verified my own work or committed anything.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-language-left-fga`, `-right-ots`, `-precuneus`, `-pmvs-pmd` | reproduced |
| `table1-rendering-left-ips`, `-left-fgb`, `-right-ips`, `-pmvi` | reproduced |
| `table1-interaction-ifg-triang`, `-lingual` | reproduced |
| `fig3-fga-fgb-separate`, `minimum-effect-size`, `roi-language-absent`, `roi-interaction-absent` | reproduced |
| `roi-language-ffa-pits`, `fig4-iog-ots-like-fga`, `fig5a-pmvs-pmd-late-italian`, `fig4d-left-ips-trend` | reproduced, on an assumption |
| `fig4-fga-early-italian-late-arabic`, `fig4ef-early-forward`, `fig4g-ifg-triang-shifted`, `fig4h-lingual-deactivation` | partially reproduced, on an assumption |
| `roi-rendering-absent`, `roi-interaction-pmvi` | not reproduced |
| `fig4c-precuneus-opposite`, `fig5b-pmvi-italian-forward` | not reproduced, on an assumption |
| `fig2-visual-speech-network`, `fig4g-ifg-triang-no-preference`, `error-trials-weaken-effects`, `motion-energy-similar` | blocked, data missing |
| All 12 behavioural claims (`fig1a-*` to `fig1d-*`, `language-task-more-sensitive`, `task-sensitivities-uncorrelated`) | blocked, data missing |

## 2. The dataset, assumptions and questions

**What the record supports.** It holds three group-level SPM12 analyses: language, rendering mode and their interaction. All 22 peaks of Table 1 come out at their printed coordinates and F values, and all ten cluster sizes match to the voxel.

**Findings about the data**
- Major: the analysis of all stimuli against rest is missing.
- Major: the participants' images are missing.
- Major: the behavioural responses and the clips are missing.
- Minor: the direction of the contrasts is not documented.
- Minor: the record holds the same files as 3881470, the one the paper cites, and neither record names the other.

**Findings about the paper**
- The text reports a PMvi interaction and cites Table 1, which has no such row. In the deposited map F is 0.87 (p = 0.57) at that peak.
- The paper says no posterior region shows a rendering-mode effect. The left FFA passes the threshold at the peak level and the TVSA at the cluster level.

**Assumptions**
- *Tests per time bin* use the pooled error of the group model, because a test across participants needs the missing images. An approximate version of that test would lower three outcomes: `fig4-iog-ots-like-fga`, `fig5a-pmvs-pmd-late-italian` and `fig4d-left-ips-trend`.
- *Bin 1 is the first FIR bin*, from the Methods ("one TR at stimulus onset"). The other numbering would make `fig5a` and `fig4d` partial.
- *Small-volume correction is at the peak level.* This decides only `roi-language-ffa-pits`; the cluster level would make it partial. The paper's wording partly favours the cluster level, so the verifier should look at this one.

**Questions for the paper's authors**
- Were the post-hoc t-tests made across participants or in the group model, and which bin is bin 1?
- At which level was the small-volume correction applied?
- Where and how was the PMvi interaction tested?

I asked no questions of a reader.

## 3. Points where the protocol was unclear

1. It does not say what to do when one of two allowed readings cannot be run because data are missing. I ran the other, marked the outcome as assumed, and showed an approximation of the missing one.
2. It does not say how to judge a claim when part of its criterion cannot be tested. For `fig4g-ifg-triang-shifted` and `fig4h-lingual-deactivation` I used the partial outcome, whose own conditions were met, and noted the untested part.
3. For a claim of absence, it says the rule for several readings does not apply, but these criteria list two correction levels. For `roi-rendering-absent`, a different region is significant under each level, so the outcome is the same either way.
4. It asks each finding cell to load only what it needs and be easy to copy. Two finding cells reuse data already in memory, to avoid another slow download.
5. It does not say whether reduced arrays may be kept on disk during development. I kept a temporary file of the extracted arrays outside the repository; the notebook itself reads everything from Zenodo.

## 4. Runtime and failures

- The final notebook run took 228 s and an earlier one 318 s, nearly all of it reading from Zenodo.
- Zenodo returned one 504 error during development, so the loader now retries.
- The work ran from about 12:18 to 12:46 UTC, and no claim was blocked for time.

The record is `attempts/maffei-2020-01.yaml`, the entry is `entries/maffei-2020/`, and the handover package is in `executed/maffei-2020/handover/`.
