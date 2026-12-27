The `linde-2025` attempt is finished and handed over for verification. Of the paper's 56 claims, 38 are reproduced, 4 partially reproduced, 6 not reproduced and 8 blocked. The checker reports 0 errors, all three notebooks pass from a clean environment, and nothing is committed.

A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

(a) means the outcome rests on a stated assumption. (s) means it changes with the random seed.

| Claim | Outcome |
|---|---|
| `fig1b-pv-spontaneous-rate` | reproduced (a) |
| `fig1c-all-spontaneous-rate` | reproduced (a) |
| `fig1d-pv-inhibition-weaker` | reproduced (a) |
| `fig1f-visual-peak-weaker` | reproduced (a) |
| `edfig1a-visual-peak-delayed` | reproduced (a) |
| `edfig1b-visual-response-broader` | not reproduced (a) |
| `edfig1c-fewer-responsive` (31.2% and 21.8%; paper 31% and 22%) | reproduced (a) |
| `edfig1c-lower-specificity` | reproduced (a) |
| `fig1g-control-laminar` | partially reproduced (a) |
| `fig1h-lfp-reduced` | reproduced |
| `fig1h-rebound-absent` | reproduced |
| `fig1ij-gamma-reduced` | reproduced |
| `fig1ij-low-frequency-shift` | reproduced |
| `edfig1de-s1-control-response` | blocked, data missing |
| `edfig1de-s1-response-altered` | blocked, data missing |
| `edfig1f-s1-pv-suppression` | blocked, data missing |
| `edfig2h-alm-visual-weaker` | blocked, data missing |
| `edfig2i-alm-pv-inhibition-weaker` | blocked, data missing |
| `edfig2bcd-water-maze` | reproduced (a) |
| `edfig2fg-task-learning` | reproduced (a) |
| `edfig2j-alm-pv-impairs-decisions` | reproduced (a) |
| `ed-tables-depression-models` | blocked, data missing |
| `fig2b-home-cage-activity` | reproduced |
| `fig2c-rotarod` | reproduced |
| `fig2d-wire-hang` | reproduced |
| `fig2e-body-weight` | reproduced (a) |
| `fig2f-nest-building` | reproduced |
| `fig2g-coat-state` | not reproduced |
| `edfig3-food-intake` | reproduced |
| `edfig3c-relative-intake` | not reproduced (a) |
| `edfig3d-hormones` | reproduced (a) |
| `edfig4-pv-hypothalamus-count` | reproduced (a) |
| `edfig5-pv-pomc-agrp` | blocked, data missing |
| `fig3a-wheel-running` | reproduced (a) |
| `fig3b-mounting` | not reproduced |
| `fig3b-social-sniffing` | reproduced |
| `fig3c-urine-sniffing` | reproduced |
| `fig3d-forage-near-walls` | blocked, data missing |
| `fig3e-arena-latency` | reproduced |
| `fig3f-home-cage-latency` | reproduced |
| `edfig6-weight-loss-consumption` | reproduced |
| `fig4ab-cell-types` | reproduced (a) |
| `edfig7-excitatory-proportions` | partially reproduced (a) |
| `fig4c-deg-layers-4-6` | reproduced (a) |
| `fig4d-layer4-go` | reproduced (a) |
| `fig4ef-pv-output-shift` | not reproduced (a) (s) |
| `fig4ef-pv-input-decline` | reproduced (a) (s) |
| `fig5a-perineuronal-oligodendrocytes` | reproduced (a) |
| `edfig8-perineuronal-genes` | partially reproduced (a) |
| `fig5b-pv-opc-decoupling` | reproduced (a) |
| `fig5de-incoming-more-altered` | reproduced (a) |
| `fig5d-pv-to-opc-pairs` | reproduced (a) |
| `fig5e-nrg1-erbb4` (agrees with Figure 5e, contradicts the text) | not reproduced (a) |
| `fig5e-glia-to-pv-pairs` | partially reproduced (a) |
| `fig6e-wfa-density` | reproduced (a) |
| `fig6f-enwrapped-fraction` | reproduced |

These outcomes are fragile:
- **`fig1h-rebound-absent`:** it depends on two KO recordings that have no evoked LFP. Without them the KO rebound is present.
- **`fig1c-all-spontaneous-rate`:** single units at cortical depth show no significant difference (p = 0.35). The strong effect comes from units deeper than 1.5 mm.
- **`fig2b`, `fig2e` and `fig6e`:** the paper's p-values come back only when repeated measurements count as independent. With one value per cage, mouse or brain, p is 0.68, 0.125 and 0.095.
- **`fig4ef-pv-output-shift`:** two of five seeds would give a partial reproduction. It was also partial under the claim's own seed in my draft environment; the locked environment decides.

## 2. Dataset, assumptions and questions

**Dataset (FIGSHARE:31245388 v2).** The paper cites no dataset, so I pinned the newest version. Its 54 files are identical to those of version 1.
- **Missing files:** 6 of 16 recordings lack some files, and the description does not say so.
- **Trial averages only:** there are no spike times, single trials or area labels, and nothing from S1 or ALM.
- **Undescribed variables:** no variable is explained, and 6,098 of 8,847 clusters are labelled noise.
- **Laser timing:** the laser lasts about 1.5 s in the files; the Methods say 3 s.
- **Minor:** the LFP unit and the licence are not stated, and the version 1 title names SOM-Cre mice.

**Other deposits.** The authors put the rest of the data in FIGSHARE:33752629, FIGSHARE:29432525 and GEO GSE312941, and I tested 35 claims there. **The paper should also be listed on FIGSHARE:33752629 and FIGSHARE:29432525.**

**Main assumptions**
- V1 is the top 1.5 mm of the probe, as in the authors' code.
- PV cells follow the rule in the authors' code.
- Clusters are named by fixed rules on the paper's marker genes.
- Trailmaker's steps are replaced by open tools.
- CellChat 1.6.1 is ported to Python, and I could not compare the port with the R package.

**Questions for the paper's authors** (all are in the record)
- How deep was V1 taken to be, and were deeper units meant to enter Figures 1b to 1d?
- What rules define a PV cell and an inhibited neuron?
- Were the two KO recordings without an evoked LFP part of Figure 1h?
- Which of the seven task mice are KO?
- Which values give p = 0.019 for mounting and p = 0.026 for the coat score?
- Are the six hormone values per genotype three mice measured twice?
- What was the unit of the tests on relative intake, hypothalamic density and WFA?
- Can the cluster labels and CellChat settings be shared, and where is the bulk RNA-seq?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Later version of record.** It names code and deposits that the preprint does not, and the protocol does not cover this. I used them only for details the preprint leaves open, and cited them.
2. **Who sets `data: elsewhere`.** The protocol does not say whether the author may. I set `data` and `where` on 35 claims and changed nothing else in the claims file.
3. **Findings about input deposits.** They have no place under `datasets`. I recorded them as findings about the paper.
4. **Yes/no criteria with conflicting readings.** I adopted the best-supported reading as an assumption and listed the others in the notes.
5. **Missing genotypes.** No rule covers this. I tested every possible assignment of the mice.
6. **Seeds in a multi-step pipeline.** The five-seed rule assumes one generator per claim. I varied the shared clustering seed, and for CellChat its permutation seed too.
7. **Package versions.** They can change an outcome as much as a seed does, and the protocol does not mention it. I used the locked environment and said so in the notes.
8. **Software that exists only in R.** The choice between porting it and blocking as `not_runnable` is not addressed. I ported it and marked those outcomes as assumptions.
9. **Figshare folders.** `docs/archives/figshare.md` does not mention the `folder_structure` field, which is the only place this dataset names genotype and recording. I read it from there.

## 4. Runtime and failures

- **Runtime:** the run took about 1 h 32 min, from 09:43 to 11:15 UTC. The notebooks take 14 s, 107 s and 655 s; the last is slightly over the 10-minute aim. A second clean run gave identical outputs.
- **Fixed along the way:** very small p-values were being rounded to zero, and a mixed model failed on mixed id types. Neither fix changed an outcome.
- **Not available:** the journal's supplementary files returned errors (503), so I could not compare with the published marker table.
