The round-1 revision is finished. The final `python tools/entry.py all entries/giancardo-2016` run passed with 0 check errors and took 24 minutes. Its numbers match those now in the record, notebook and README. Nothing is committed, as instructed.

**Outcomes changed.** Three claims change, each to the outcome the verifier gave:
- **fig3-aft-auc: blocked → partially reproduced** (AUC 0.833). The AUC half of the criterion was tested and met. Only the adjusted p-value needs the sex, age and education data, which the dataset lacks. The notes now say the AUC is above the paper's whole CI (0.64 to 0.83).
- **fig3-nqi-vs-aft-delong: blocked → not reproduced** (p = 0.33). nQi's AUC is below alternating finger tapping's in all 288 combinations of readings, and the deposited nqScore is below it too.
- **fig3-aft-vs-skt-delong: blocked → reproduced** (p = 0.0020, paper 0.008).

I had blocked the two DeLong tests because they depend on fig3-aft-auc. They use only its tapping scores, which the dataset holds, so the block did not apply. The verifier agreed with the other 21 outcomes, and they stay as they were.

**Outputs the verifier asked for, now in the notebook and record:**
- **Typing speed** (the one covariate the dataset has) is not significant in the nQi plus typing speed model: p = 0.50 with my recomputed nQi, 0.99 with the deposited score. table1-nqi-covariates-not-significant stays blocked, since the other three covariates are missing.
- **fig3-nqi-auc CIs** for all 288 combinations: the DeLong lower bound runs from 0.628 to 0.708 and the upper bound from 0.841 to 0.897. Every interval contains 0.81.
- **Other handling of the 9 subjects without the tapping test:** filling them with the mean or median gives an AUC of 0.811 to 0.815, still above the paper's 0.75. Per-cohort tapping means are printed too. The paper gives no per-cohort values to compare them with.
- **Table 2:** the matching combinations are now counted by how the UPDRS target is scaled (divided by 108 or by 132) for each row. The notes also say that the first matching combination for equal costs falls outside tolerance under 2 of the 5 random seeds, though some combination matches under every seed.
- **The long table of all combinations** is now split into three cells, so it is no longer cut off when read.

**Other corrections:**
- **Claims file question:** I added `questions/giancardo-2016.yaml` for a reader. The claim fig3-nqi-auc says nQi is "the best of the three motor measures", but its criterion tests only the AUC. The claim itself is unchanged.
- **Deviation:** v_de is computed across a dropped key such as Shift. Using the loader's key filter changes the AUC by less than 0.001.
- **Findings:** the data finding on the tapping scores now gives the paper's CI and the filled-in AUCs. The demographics finding no longer says fig3-aft-auc is blocked.
- **Text fixes:** the record had 42 to 55 for one Table 2 seed range; the output shows 42 to 53, now corrected. The notebook conclusions, header table, summary and README now match the new outcomes, and the README run time is corrected from 13 to about 25 minutes.
- **Round 1 recorded** under `verifications`, with all 24 claims: agreed for 21, not agreed for the three changed above.

**Not done:**
- No changes for the verifier's points 4, 6 and 7. The gap between my recomputed nQi and the paper's is already stated in the notes. The many-combinations concern is answered by the seed counts above. The 5 to 50 day visit gaps are already recorded as a data finding.
- No critical findings, so there was nothing for a severity review.
