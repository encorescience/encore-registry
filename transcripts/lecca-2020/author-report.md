The reproduction attempt on Lecca et al. (2020) is complete, and its notebook passes a clean run. Of the 40 claims, 19 are reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. The handover ran, and nothing is committed or pushed. I have not verified my own work.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper leaves open. "Seed" means it changes across the five random seeds.

| Claim | Outcome | Main result |
|---|---|---|
| fig1-runaway-predominates | reproduced | 56 runaway and 23 action-locking trials |
| fig1c-speed-changes | partial | signs hold; tracks give 9.28 and -1.14 against 4.1 and -0.76 |
| fig1d-distance-strategy | reproduced, assumed | p 0.0025 to 0.022 over four readings |
| fig1d-distance-correlation | reproduced, assumed | r ∓0.834 (printed -0.883 and 0.884) |
| figs1a-shadow-strategy | not reproduced, assumed | p = 0.074 at the looming, 0.0025 at the behaviour |
| fig1e-onset-similar | reproduced | p = 0.597 |
| fig1e-action-locking-lasts-longer | reproduced | 9.59 against 1.53 s |
| figs1bc-responses-stable | reproduced | p 0.14 to 0.83 |
| fig2b-runaway-increase | reproduced | p = 5.8e-16 |
| fig2b-action-locking-decrease | partial, assumed | signal falls, ANOVA p = 0.43 (n 15) |
| fig2b-auc-runaway-larger | not reproduced, assumed | 27.6 against 10.9, p = 0.245 |
| figs2b-pre-onset-auc-similar | reproduced | p = 0.677 |
| figs2c-looming-increase | reproduced | p = 0.0018 and 1.5e-05 |
| figs2c-looming-auc-similar | reproduced, assumed | p = 0.308 |
| figs2d-frontal-looming-fewer-reactions | blocked | data missing |
| figs2e-frontal-looming-no-response | blocked | data missing |
| figs2e-overhead-auc-larger | blocked | data missing |
| figs2f-frontal-reaction-larger | blocked | data missing |
| figs2g-speed-increase-without-looming | reproduced | 1.187 against 1.002 (authors' episode values) |
| figs2h-speed-decrease-without-looming | reproduced | 0.920 against 0.981 (authors' episode values) |
| figs2l-gfp-no-transients | partial, assumed | runaway ANOVA is significant, p = 0.0011 |
| fig2d-silencing-impairs-defense | blocked | data missing |
| figs3cd-jaws-inhibits-firing | blocked | data missing |
| figs3f-mice-consistent | blocked | data missing |
| figs3gh-light-no-effect-on-speed | blocked | data missing |
| fig3a-neurons-imaged | reproduced | 248 cells, 4 mice |
| figs4a-population-response | reproduced | opposite directions in all four mice |
| figs4b-response-categories | reproduced, assumed | 73, 61, 47, 33 (printed 73, 62, 47, 35) |
| figs4b-runaway-action-locking-correlation | partial, assumed | r = -0.166 (printed -0.208) |
| figs4c-single-trial-reliability | partial, assumed | 32.6% and 33.4% (printed 38.0% and 32.7%) |
| fig3c-eight-clusters | not reproduced, assumed, seed | best number 6, 8, 6, 8, 6 |
| figs4f-clusters-in-every-mouse | partial, assumed | 3 of 32 cluster and mouse pairs are empty |
| fig3c-clusters-1-5-follow-bulk | reproduced, assumed | all seeds |
| fig3c-clusters-7-8-weak | partial, assumed | cluster 8 only |
| fig3c-clusters-3-6-pre-action | reproduced, assumed | all seeds |
| figs4h-no-locomotion-response | blocked | data missing |
| fig4c-decoding-all-neurons | reproduced, assumed | corrected p ≤ 0.0021 in all three epochs |
| fig4d-clusters-3-6-predict | partial, assumed, seed | clusters 3 and 8 decode, 6 does not |
| fig4d-other-clusters-after-action | reproduced, assumed, seed | cluster 7 holds in two of five seeds |
| figs4g-predictive-clusters-caudal | blocked | data missing |

## 2. Dataset, assumptions and questions

**Dataset findings** (1 critical, 8 major, 3 minor):
- **Critical:** one recording is in both the runaway and the action-locking onset sets, shifted by 1.33 s.
- **Labels and titles:**
  - Two onset traces have the opposite label in the looming table.
  - Two Prism tables have each other's title.
  - One cluster table contradicts the authors' notebook.
- **Missing data:**
  - Frontal looming, Jaws silencing and its validation, and locomotion episodes are absent.
  - There are no positions or cluster labels per cell.
  - Mouse POG481 has no tracks, and three other trials lack them.
  - The looming-aligned photometry has only 1.5 s of baseline, against 3 s in the Methods.
- **Threshold:** the authors' single-trial flags follow 1.5 SD, not the 2 SD of the Methods.
- **Minor:** two binary Prism files that could not be read, wrong axis labels, and a readme without column definitions.

**Findings about the paper:**
- 20 mixed trials were left out without mention.
- The nine response classes sum to 250 for 248 cells.
- The p-values of Figure 4C are doubled in the authors' code.
- The number of clusters depends on the seed; the authors' seed gives 8.

**Main assumptions:**
- The nest and shadow borders are inferred from the tracks and Figure S1A.
- Photometry uses the 1.5 s before the looming, for the 46 runaway and 15 action-locking trials that could be matched.
- Single-cell classes use the 2 s before the behaviour, as in the authors' sheets.
- Clusters are recomputed and numbered by the authors' printed table; at least 17 to 20 of 248 cells would have to move to match it.

**Questions for the paper's authors:**
1. Which baseline and which trials were used for Figures 2B, S2B and S2C?
2. Were distance and zone taken at the looming or at the behaviour, and where are the nest and the borders in pixels?
3. Which trial and smoothing give the peak speeds in Figure 1C?
4. Was the single-cell baseline the 2 s before the behaviour, and which values give r = -0.208?
5. Are the clustering settings in the deposited notebook the ones used?

**Questions for a reader:** none. I found no case where the claims file misreads the paper.

## 3. Protocol points

1. **Authors' processed tables:** it is unclear whether they count as data when raw data are partial. I used raw data where present and showed the tables for comparison. Figures S2G and S2H rest on the tables alone.
2. **Seeds:** the claim's seed conflicts with a seed fixed in the authors' code. I followed the protocol and also showed the authors' seed.
3. **Unlinked code:** the protocol covers code the paper links, not code found only in the dataset. I treated the deposited notebook as the authors' code and said so.
4. **My own operational choices:** there is no rule for readings that differ only through these, such as the borders in Figure S1A. I fixed one, showed 12 variants and marked it assumed.
5. **Dataset against Methods:** no finding kind fits this mismatch. I used `other`, about the data.
6. **Self-contained finding cells:** this conflicts with costly shared loading. The cells reload through the helper module, which keeps files in memory.
7. **Claims that depend on a claim that was not reproduced:** the protocol covers only blocked ones. I still tested the later cluster claims on an 8-cluster solution, as their criteria state.

## 4. Runtime and failures

- **Runtime:** the notebook took 118 to 141 s over four clean runs, all of which passed. The last had 0 checker errors.
- **Fixed on the way:** a finding cell that relied on earlier cells, a pandas warning and a chart legend that covered a line.
- **Stray files:** `git status` here also lists placeholders from my sandbox (`.bashrc`, `.mcp.json`, `scripts` and similar). The workflow should commit only `entries/lecca-2020/` and `attempts/lecca-2020-01.yaml`.
