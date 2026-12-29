The blind repeat attempt on `chartrand-2023` is finished. The entry passes `tools/entry.py check` and ran from a clean environment in 22 minutes, and the handover package is built. I did not verify my own work, did not commit, and came across no earlier attempt's results.

Files, relative to the repository root:
- `entries/chartrand-2023/`: the entry
- `attempts/chartrand-2023-02.yaml`: the record
- `questions/chartrand-2023.yaml`: one question to a reader

## 1. Outcomes

There are 41 claims: 17 reproduced, 16 partially reproduced, 2 not reproduced and 6 blocked. "FDR p" means corrected for multiple tests.

| Claim | Outcome | Key result |
|---|---|---|
| dandiset-cell-link | reproduced | 210 of 210 files match |
| mouse-cell-link | partial | 250 of 272 cells have a file |
| patchseq-counts | reproduced | 194; 96, 35, 33, 15, 15 |
| fig1a-human-types-separated | not reproduced | median d' 3.45 human, 3.60 mouse |
| fig1b-three-subclasses | partial | 10 human types, 9 mouse types, 1 subclass (paper 10, 8, 3) |
| fig1d-four-homology-subclasses | reproduced | all 8 mouse types match |
| fig1e-subclass-proportions | partial | MC4R and deeper types miss 0.001 |
| figs1d-marker-correlation | reproduced | r = 0.842 |
| figs2a-patchseq-vs-snrnaseq | reproduced | all three differences found |
| fig2b-subclass-ephys-profiles | reproduced | all three orderings hold |
| fig2c-subclass-ephys-differences | reproduced | FDR p 8e-20 and 3e-9 |
| fig2c-lamp5-gradient | partial | sag FDR p 0.002, above 0.001 |
| fig2d-subclass-morphology | partial | dendrite branch number misses 0.001 |
| figs3a-sag-adaptation | not reproduced | R² 0.36, paper 0.74 |
| fig3b-l1-cytoarchitecture | reproduced | human L1 thicker, cell bodies smaller |
| figs3c-size-similar | partial | human dendrites are narrower |
| fig3d-ephys-species | blocked, methods_underspecified | directions hold; the two ANOVA readings disagree at 1e-38 |
| fig3d-morphology-species | reproduced | three features below 1e-7 |
| fig3e-tea-validation | blocked, data_missing | no mouse TEa recordings found |
| figs3e-k-channel-genes | reproduced | higher in mouse |
| fig3f-a-type-conductance | blocked, data_missing | no patch sizes |
| fig3g-variability-dimensions | reproduced | both conditions hold |
| figs3g-morphology-input-resistance | blocked, not_runnable | Brain Image Library times out |
| fig4b-mc4r-sag-irregularity | reproduced | FDR p 5e-19 and 6e-5 |
| fig4b-adarb2-irregular-firing | partial | irregularity FDR p 0.11 |
| fig4b-mc4r-axon | partial | path distance FDR p 0.003, above 1e-4 |
| fig4c-mc4r-genes | partial | HTR1F also high in two VIP types |
| fig4d-mouse-no-rosehip-ephys | partial | irregular firing is not mainly in LAMP5 |
| fig5b-tnfaip8l3-ephys | reproduced | 2 cells |
| fig5b-tnfaip8l3-dendrites | partial | branch number FDR p 0.085 |
| fig5c-cacna1g | partial | CDH12 only partly fits the α7 signature |
| fig5d-mouse-pax6-doublets | partial | initial rate below L1 VIP |
| figs6-donor-condition-ephys | reproduced | no feature significant; condition known for 86 of 194 cells |
| figs6a-tumor-dendrite-branching | blocked, metadata_insufficient | condition known for 20 of 71 cells |
| figs6c-region-ephys | reproduced | FDR p 0.02 |
| fig6a-ephys-dprime-subclass-structure | partial, seed-sensitive | reproduced under 3 of the 4 other seeds |
| fig6b-dprime-correlation | partial | r 0.41 to 0.64 |
| fig6c-subclass-distinctness-species | partial | mouse part holds, human part does not |
| fig6d-gmm-subclass-f1 | reproduced | 0.81, 0.67, 0.86, 0.51 |
| figs8a-classifier-cv | reproduced | 84.6% |
| figs8b-classifier-holdout | blocked, data_missing | published features give 77% |

## 2. Findings, assumptions and questions

**Dataset, major**
- The 50 Amsterdam and Szeged cells the paper uses are absent.
- 38 files have nucleated-patch sweeps but no patch size.
- Donor medical condition is in no file, and is incomplete in the paper's table.

**Dataset, minor**
- The files carry no cell type, layer or region labels.
- No field marks which sweeps passed quality control.
- Six files have a date in place of the cell name.
- One file has malformed units, and one has sex `unknown`.

**Paper and code**
- The authors' own saved notebook also gives R² = 0.36 for fig. S3A, not 0.74.
- The Methods and the code differ on adaptation ratios, sweep quality control, the ANOVA and the d' calculation.
- 22 mouse cells are missing from DANDI 000020.

**Assumptions**
- The paper's marker gene lists are not public, so I derived them from the Methods' description. The ZINB curve fits are not public either, so I refitted them.
- 13 claims have no criterion. I named a rule for each and recorded it.

**Questions for the paper's authors**
1. Which ANOVA gave p < 1e-38 in Fig. 3D?
2. Where are the mouse TEa recordings?
3. Can the patch diameters be released, and are the mouse recordings of Fig. 3F those in DANDI 000020?
4. Can the medical condition be given for every donor?
5. Will the Amsterdam and Szeged recordings be deposited?

The missing marker lists, the ZINB fits and the fig. S3A R² are recorded as findings, not as questions.

**Question for a reader:** in `figs3a-sag-adaptation`, does "inverse relationship" mean less adaptation, or a falling ratio? The answer does not change the outcome.

## 3. Protocol problems

1. The `fig3d-ephys-species` criterion orders a block when readings disagree, while step 1.6 allows a stated assumption. I followed the criterion.
2. `fig6d` fixes seed 0, while the protocol wants seeds from the claim name. I used seed 0 and ran the five claim seeds on the 30 best feature sets only.
3. Many `elsewhere` claims have no criterion, so their outcomes rest on my rules.
4. The `fig1a` measure saturates with cell number, so its outcome says little against the paper. I applied it as written and said so.
5. Several criteria define no partial outcome. I used the protocol's general definition.
6. `not_runnable` has to be shown in the notebook, so that section makes one 25-second request to the host.

## 4. Runtime and failures

- **Runtime:** 22 minutes, above the 10-minute aim. About 5 minutes is streaming the 460 recordings; most of the rest is the d' and mixture fits.
- **Failed runs:** two full runs failed before the final one. One was a temporary GitHub 503, so downloads now retry. The other was a bug in a check I had added, now fixed.
- **Not reachable:** the Brain Image Library download host timed out on every try, and Data S1 to S4 could not be obtained.
