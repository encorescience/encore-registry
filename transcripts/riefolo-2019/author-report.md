# Reproduction attempt riefolo-2019-01: report

The attempt is recorded and handed over: of 40 claims, 6 are reproduced and 34 blocked. The dataset holds only the source data of Fig. 3, so 31 of the blocked claims have no data to test. The entry passes its checks with 0 errors, and both notebooks ran from a clean environment. I did not verify my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig3a-ipx-response | Reproduced (assumed) | 130 cells, average F/F0 peaks at 1.212 |
| fig3bc-trans-pai-activates | Reproduced (assumed) | peaks of 1.132 at 30 pM (8 cells) and 1.178 at 10 pM (7 cells) |
| fig3bcd-uv-reduces | Reproduced (assumed) | 0.0463 to 0.0068 at 10 pM; 0.0376 to 0.0127 at 30 pM |
| fig3bc-blue-restores | Reproduced (assumed) | larger under 460 nm than 365 nm by every measure |
| fig3c-diverse-time-courses | Reproduced (assumed) | all three types seen in 7 cells, under 12 threshold pairs |
| picomolar-potency | Reproduced (assumed) | iperoxo (IPX) and both PAI doses give a response |
| fig3a-ipx-light-no-effect | Blocked, `metadata_insufficient` | nothing shows whether light was applied |
| figs5-1-docking-pose, tables1-docking-affinity | Blocked, `methods_underspecified` | mean affinities -8.7 to -9.4 kcal/mol, against -11.5 and -11.8 |
| The other 31 (chemistry, SI controls, rats, tadpoles, two-photon) | Blocked, `data_missing` | not in the workbook |

- **Weakest result, trans-PAI at 30 pM:** the response comes mostly from 3 cells of one experiment. The other 5 cells alone do not pass the rule.
- **UV reduction:** this repeats only the paper's last averaging step. On the 8 deposited cells at 30 pM, the peak falls under UV but the mean rises.

## 2. The dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** the last 20 minutes of the Fig. 3C sheet, titled 10 pM PAI, are the IPX recording from the Fig. 3A sheet (identical values, same cell names).
- **Major:** no sheet gives drug or light times.
- **Major:** the Fig. 3A sheet does not match the published trace. It has 20 and 10 min recordings where the figure shows 25 min, and it falls during the light periods.
- **Major:** traces exist for only 15 of the 649 PAI cells in Fig. 3d.
- **Minor:** the Fig. 3A averages use 60 of 70 cells but state n = 70. The Fig. 3B raw values are on two scales. The Fig. 3D sheet has gaps and no cell counts.

**Assumptions**
- A response is judged by the claims file's rule, because the paper gives none.
- Light and drug times are read from the figures.
- The Fig. 3D amplitudes are taken as the paper's response size.
- The definitions of the three time-course types are mine.

**Questions for the paper's authors**
- How are F0 and the dF/F0 of Fig. 3d computed?
- Which recording is shown in Fig. 3a, and was light applied to the two deposited ones?
- Which rotamers were used for Tyr-104, Tyr-403 and Tyr-426?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **No version name:** EBRAINS gives this dataset none, but the entry needs one. I recorded `v1` with the DOI, and the notebook prints the file's md5.
2. **Claim computable, but its condition not shown to exist:** the protocol does not say whether the IPX light claim is then "not reproduced" or "blocked". I blocked it and showed the numbers, which would not meet the criterion.
3. **Only derived values deposited (Fig. 3D):** the protocol does not say whether averaging them counts as a test. I counted it, marked it as assumed and stated the limit.
4. **Same data under two labels:** the severity table has no exact case for this. I rated it critical, for the verifier to review.
5. **Fig. 3c times:** the claims file gives none for this panel. I measured them from its scale bar.
6. **`assumed` on a blocked outcome:** the schema does not allow it, so those choices are listed as deviations.
7. **Seeds when a claim is blocked:** the five-seed rule does not cover this. I ran only the paper's three docking runs per isomer and model.
8. **README and the run stamp:** editing the README forces a full re-run. I finished it before the last run; the protocol could say so.

## 4. Runtime and failures

- **Runtime:** the main notebook takes 12 s and the docking notebook about 19.5 min. The work finished at 10:19 UTC.
- **Python version:** the entry is locked to 3.12, because AutoDock Vina would not install on 3.13.
- **EBRAINS metadata:** the Knowledge Graph record timed out on all three tries. I used the file listing, the data descriptor, DataCite and the registry's own list instead.
- **Search for sibling datasets:** a DataCite search by paper DOI found only this dataset. The search by author name timed out.
- **Docking bug, fixed before the final runs:** energy minimisation had turned the cis ligand into trans.
