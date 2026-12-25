I finished steps 1 to 5 of the Author section for yang-2019 and ran the handover (step 6). The final clean run passed in 9.3 minutes and `entry.py check` reports 0 errors. Of the 33 claims, 18 were tested and 15 are blocked.

The entry is in `entries/yang-2019/` and the record is `attempts/yang-2019-01.yaml`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig1ij-muscarinic-ec50 | reproduced |
| fig3a-atropine-30um-no-effect | reproduced |
| fig3b-ct-depolarized-1mm | reproduced |
| fig3b-cc-no-response-1mm | reproduced |
| fig3c-nicotinic-ec50 | reproduced |
| fig3d-dhbe-blocks-nicotinic | reproduced |
| fig4b, fig4c, fig4e (mEPSC) | reproduced |
| fig4f-ct-mepsc-amplitude-unchanged | not reproduced: with DHbE the amplitude rises in 7 of 7 cells, p = 0.0156 |
| fig5-cc-uepsp-amplitude-down | reproduced |
| fig5-cc-ppr-up | reproduced, rests on an assumption |
| fig5e-cc-cv-failure-up | partially reproduced |
| supp-table1-kinetics-unchanged | reproduced |
| fig6-ct-uepsp-enhanced | partially reproduced |
| fig7ab-tropicamide-blocks-cc | reproduced, rests on an assumption |
| fig7b-tropicamide-ppr-below-control | partially reproduced |
| supp5-cc-ct-pair-pir-tro | reproduced |
| fig2-class-counts, fig2b morphology, fig2d | blocked: data missing |
| fig2c (CC and CT) | blocked: metadata insufficient |
| The 5 Figure 1 claims, supp2, supp3, ct-mepsc-atropine, supp4, fig7c | blocked: other |

**2. What I found about the dataset**

- **What it is:** EBRAINS 93YQ-6QM, pinned at v1, the only published version. It is the lab's working folder: 3215 files, 30.8 GB. The data descriptor documents only the two top folders, and nothing maps files to figures or cells.
- **Cell classes:** they appear only in 33 file names, in one workbook column and in per-cell lab notebooks. There are no morphological reconstructions.
- **Fewer cells than the paper:**
  - CC cells in Figure 3A and 3B: 4 of 5.
  - Depolarizing cells in the Figure 1J dose-response: 6 of 8.
  - CT-presynaptic connections: 4 of 7.
  - Connections with tropicamide (TRO): 5 of 6.
- **Mislabelled column:** for two connections, the workbook's "TRO" column holds the values of ACh with pirenzepine and tropicamide together.
- **sweep0:** in the Igor analysis files, `sweep0` is the stored average, not a sweep. This is undocumented.
- **Data sources I used:**
  - Nicotinic responses: measured from the traces.
  - uEPSP measures: recomputed from the sweeps (reading R) and also taken from the authors' summary workbook (reading W). Amplitudes agree (r = 1.00); CV and failure rate agree less well.
  - EC50s and mEPSC values: the authors' per-cell values from the summary files, not recomputed. The Apple Numbers event lists hold only the first 30 to 61 events of each condition.
- **Assumption I made:** where readings R and W give different outcomes (PPR, the TRO block), I adopted W, the authors' own measurements of the same sweeps. These outcomes are marked `assumed`.
- **Questions for the paper's authors:** recorded as a `methods_unavailable` finding. They cover how per-sweep amplitudes and noise were measured for CV and failures, how the second PPR response was measured, why 5 connections have no PPR, and whether the pirenzepine-plus-tropicamide pairs were counted in the TRO group.
- **Findings about the paper:**
  - The PPR n is 17 and 7 connections where the paper states 20 and 9.
  - The CC-interneuron CV and failure increases are not significant on the authors' own workbook values.
  - The text and Supplementary Table 1 disagree on CC-CC rise time; the data agree with the table.
  - The workbook uses paired t-tests where the Methods say Wilcoxon.
- **Questions to a reader:** none.

**3. Where the protocol was unclear or did not fit**

1. A dataset made of raw files, analysis files and summary values has no rule for which level to test. I tested on traces or sweeps where I could, used the summary values otherwise, and recorded each choice as a deviation.
2. When my recomputed values and the authors' stored per-cell values disagree, the protocol does not say what that counts as. I treated them as two readings and used step 1.6 (an assumption plus a question for the authors).
3. There is no `blocked_by` value for "not attempted in the time I had" when the data may be in unindexed raw files. I used `other` and explained it in the notes.
4. One Apple Numbers file can only be read from a path on disk, which the protocol forbids. I did not use it. supp4 is blocked on n = 4 of 5 cells, under the protocol's "too few units under the claim's own rule" case.
5. The criteria name sidedness readings, but most bounds at n = 4 to 7 can only be met one-sided. I applied the criterion as written and stated when a bound held only one-sided.

**4. Runtime and failures**

The work took about 1 h 45 min (11:34 to 13:15 UTC); the notebook runs in 9.3 minutes. The EBRAINS data proxy returned intermittent HTTP 500 errors, so the helper now retries each call up to five times and then raises the last error. Two runs failed on bugs in the finding cells; both were fixed and the final run passed. I did not read the raw HEKA files.
