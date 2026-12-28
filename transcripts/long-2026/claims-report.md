I've written `claims/long-2026.yaml`. The quote checker passes: 48 claims, 48 quotes, 52 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record (Nat Commun, Europe PMC PMC13661945, JATS flattened to text): main text, Table 1, the legends of Figs 1 to 5, Methods, and data and code availability. There was no PDF. Several files are not under `paper/`:
- the Supplementary Information (Supp. Figs 1 to 12);
- Supplementary Data 1 / Supplementary File 1, which hold the detailed statistics, the behavioral outliers and the transform used for each data set;
- the behavior workbook `Long_NatComms_BehaviorData.xlsx`;
- the Source Data.

I went ahead because Figs 1 to 4, the main findings, are complete in the main text and legends.

**Code read.** github.com/manolilab/Long_et_al_NatComms2026 at commit b011f342 (2026-07-28). It has the MATLAB preprocessing, the neural scripts for Figs 1 to 4, the LME, Box-Cox and outlier functions, the Markov code, and BORIS scoring files for every assay. Several details the Methods leave open come from it:
- the modulation frequencies;
- AUC as `trapz` over samples at 95.37 Hz;
- the Box-Cox pooling table;
- the animals excluded from each figure;
- which voles are stranger-preferring (V5161, V5168, V5457) and the no-preference male (V3975).

The repository has no code for the behavioral statistics (Prism), the EMD or Poisson GLM tests, the per-animal regressions, or the R survival models.

**Claims.** 48 in total:
- 1 is a link claim (group sizes and Fig 1n trace counts);
- all 48 have quotes, none are inferred;
- 27 have statistics and 8 have expected values;
- all 48 have criteria.

**Details left open, with the readings named in each criterion:**
- **Behavioral outliers and transforms** (Supplementary File 1 missing): raw percentages or their log transform, each after the 3-MAD exclusion.
- **Figs 1o and 1p print the same F and p:** peak and AUC are each judged on their own test.
- **Survival regression:** a "sniff bout" is either an AG sniff onset or any sniff onset; latency runs either from onset to next onset or from end to next onset. Every combination is run.
- **Supp. Fig 5e reunion model:** a two-assay model or a three-assay model (adding stranger rejection).
- **Supp. 9c-f male grouping:** by genotype or by preference group.
- **Fig 3j-k:** with or without the no-preference male V3975.
- **Fig 4b:** t(15) implies 17 animals but the legend lists 16; both sets are run.
- **Fig 4e:** the degrees of freedom imply 7 and 6 animals; all mutant males, or each leave-one-out set of 6.
- **73.8% of side-by-side events preceded by sniffs:** pooled over all introductions, male only, or the Fig 4 males; and "preceded" as the directly preceding event or as within the same bout.
- **Supp. 6g-l mounting window:** 0 to 2 s or 0 to 5 s.
- **Supp. 12a-e rest periods:** read as scored "No interaction" lasting at least 30 s.
- **Supp. 12o-r "little effect" of motion:** a threshold I fixed myself (tdTomato peak below half the GCaMP peak). The paper gives no number, so that outcome rests on this choice.
- **Possible misprints:** the Fig 3c EMD values (0.64 against 0.068) are recorded but not used to judge.

**What claims lacked because of the missing supplement.** Fifteen claims stand on a Supplementary Figure: female reunion and mating, male mating, chamber transitions, trajectories, the transition correlations, and the Supp. 12 controls. They have Results quotes but no statistics, and their criteria use the test the Methods name for that kind of design. Behavioral outlier identities and transforms are also missing. The Results cite Fig 2j for chamber exits, but the legend puts exits in panels l to n; the claim notes this.
