I wrote `claims/medina-aguinaga-2023.yaml` with 23 claims. The checker finds 0 problems.

**Text read**
- I read the version of record (Europe PMC JATS, PMC10382500): main text, Methods and figure legends.
- I also read the Supplementary Information PDF (Supplemental Tables 1 and 2).
- The paper links no code. I did not look at the dataset's data or files.

**Counts**

| Field | Claims |
|---|---|
| Quote | 22 |
| Inferred (Supplemental Table 2 only) | 1 |
| Statistics | 3 |
| Expected values | 10 |
| Criterion | 23 |

**Details the paper leaves open, with the readings named**
- **Šídák comparisons:** the family is all combinations against baseline, or only the five frequencies at 300 µA.
- **Printed p-values (0.0283 and 0.0488):** each is either the post hoc p for that combination or the overall effect. Sphericity correction is not mentioned, so both are run. The check for non-parametric data is not named, so Friedman/Dunn is a variant.
- **Urethral opening pressure:** bladder pressure at the first expelled fluid, or at the onset of phasic EUS activity.
- **Cycles where stimulation prevented a void:** time to overflow counts as the ICI, or the cycle is left out.
- **Burst frequency (7.5 and 12 Hz):** one example void, or the group mean for shams.
- **Burst duration during stimulation:** all phasic activity, or endogenous bursting only.
- **A void in an overflow rat:** each small contraction, or each cluster of drops.
- **"Immediate" void:** ICI shorter than baseline, or a void within the first few trains.
- **Trends and "increased" filling activity:** the readings are in each criterion.
- **No alternative readings to offer:** burst and non-voiding contraction detection, stimulus artifact handling, and the tolerance for EUS activation "matching" the trains. I set that last one at 10%, the protocol's default. I also assumed contraction amplitude is peak minus the pressure before the contraction.

**Contradictions in the paper, recorded in the file**
- **DSD volume at 5 Hz/300 µA:** significant in the Figure 6 legend, not significant in the Results. No p is printed, so I recorded p < 0.05 from the Methods threshold; the second reader should look at this entry.
- **Partial burst baseline in-out ratio:** 1.27 in one passage, 1.01 in another and in the table.
- **The value 2.47 s:** inactivity between bursts in the text, burst duration in the table.
- **DSD baseline volume:** "similar" in the Results, reduced in the Figure 1 legend.
- **Sham burst duration and in-out ratio:** the Discussion says they increase with frequency; the Figure 3 legend says they are reduced.
- **Sham bursts per void at baseline:** 0 in the table, although shams burst.
- **Time after injury:** 6 weeks or twelve weeks.

**Missing**
- **Figure images:** these were not supplied, so no bar values or significance marks were read from the plots.
- **Exact p-values:** none are printed for the DSD effect or for the non-significant results.
