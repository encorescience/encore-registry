I wrote `claims/safari-2017.yaml` with 34 claims. The quote checker reports 34 quotes, 12 statistical values and 0 problems. Nothing is committed.

**Text read**
- I read the version of record in full (PMC5630625), including Methods, legends and Supplementary Figures S1 to S5.
- The numbers in Figure S2e and S2f exist only in the image, so I read them there.
- There is no PDF of the main paper, so Figures 1 to 8 were read from their legends and the Results only.
- The paper links no code.

**Exposure to the dataset**
- I opened no data files.
- I did see the registry's match record, which quotes the archive description, and one file name (`Demo.zip`). The opening comment says so.

**Counts**

| Claims | Quotes | Statistics | Expected values | Criteria |
|---|---|---|---|---|
| 34 | 34 | 12 | 30 | 34 |

**Details left open, with the readings named**
- **IPSC decay fit:** from the peak to baseline, or from 90 to 10% of the peak.
- **IPSC total charge:** ends at the first return to the baseline mean, or within 2 SD of baseline noise.
- **Population IPSCs in vivo:** the first light pulse or every pulse. The Methods describe 10 Hz trains, while Figure S1 shows pairs. The four measures are defined only for unitary IPSCs, so I applied the same definitions.
- **Light saturation:** peak amplitude or total charge.
- **Spike latency (S1l):** all pulses, or the first of each pair.
- **ChR2 expression (S2):** means over sections, over mice, or pooled counts.
- **Tetrodotoxin block (S3):** the largest value after the pulse, or the value at the time of the control peak.
- **Visual responses (Figure 8c):** all trials pooled, averages per direction, or visually responsive directions only. Sidedness, significance level and normality test settings are not stated, so standard choices are named.
- **Example pair (Figure 7):** 12 separate directions, or opposite directions merged.
- **Neighboring PV cells (S5):** no test is named. The readings are a 2 SD change within a pair, or a test across the three pairs.
- **Resting potential:** at the start of recording, or the mean over quiet periods.

**Missing or inconsistent in the paper**
- The Discussion says slice population IPSCs did not differ between PV and SOM connections. The Results means imply clear differences in amplitude, slope and charge. I kept the reported means and the "no difference" statement as separate claims.
- The Figure 4 legend does not say which panel has the single asterisk. I read it as decay, from the reported means and SEMs.
- Example cells and pairs have no identifiers, and no per-pair p-values are given for Figures 7 and 8.
- Trials per direction are given as 4 to 6 in the Methods and 15 per orientation in Figure 7.
- Resting potentials are printed without a minus sign, and I read them as negative.
