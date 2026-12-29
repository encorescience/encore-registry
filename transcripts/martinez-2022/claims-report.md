I wrote `claims/martinez-2022.yaml` with 72 claims from the full text, but I could not read the paper's analysis code. The code is only inside the Dryad deposit, which a reader may not open.

**Text read**
- I read the version of record (PMC9699698), with Methods, Table 1 and all figure-supplement legends.
- There was no PDF, so I saw no figures. Values that appear only in a plot are described as such and not given as expected numbers.

**Counts**
- All 72 claims have a quote and a criterion, 50 have statistics, and 23 have expected values.
- The checker found every quote and no schema errors. It exits non-zero on 8 p-values printed with trailing zeros (such as "6.10 × 10 –5"); I confirmed each one in the text.

**Disclosure:** while looking up the dataset's title, I saw part of the deposit's file listing in `targets/dryad.json`. I opened no data file and used nothing from the listing. The file's header says so.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Start of late training | 80% timely 8-lick trials for two days (Methods), or more than 70% correct for three sessions (Results); qualifying sessions counted as late or not |
| Reward rate | Per minute of the whole session, or from first entry to last exit |
| z-score SD, and trials used to classify units | Trial-averaged or single-trial bins; correct trials or all trials |
| Units analysed (Figures 3 to 5, 7H) | All 867 adult units, the legend's rats, or a subset by task |
| Outcome-neuron groups | Two assignment rules |
| Waiting-time analyses | All or 8-lick trials; the x value for each interval; late or all sessions; longest wait included |
| Movement start | End of the last still window, or start of the first moving one; the unit of the 3.5 threshold is not stated |
| Figure 4K normalization | Minus or divided by the timely mean, per neuron or per task |
| Absence claims with no test printed (4F, 4G, 5B, 6C, equal reward rate, adolescent and adult speed) | A test from the paper's Methods, or its confidence intervals for 6C; named as open |

Where the paper gives only words, such as "steep" or "plateaued", the criterion's decision rule is mine and is marked as such. Smaller open details are named in the individual criteria.

**Inconsistencies in the paper**

The header lists 11, and the statistics are recorded as printed. These matter most:
- **Neuron counts:** Figure 4B implies 331 port entry neurons, but Figure 7M has 124 for the same rats. Adolescents show 363 against 235.
- **Figure 7D:** the printed R² of 0.067 does not fit its F value, which gives 0.67. I left R² out of the expected values.
- **Figure 1G:** the printed p is ten times smaller than its F value gives.

**Missing or left out**
- The analysis code is what the claims most lacked. The author should check it for the open details first.
- The paper does not say which sessions were excluded (62 used against 79 in Table 1 for adults). For the 5-s task it reports 26 sessions, and Table 1 lists 19.
- I wrote no claims for the reward-rate and trial-duration panels of Figure 2, supplement 2, because the reference value for the reward-rate test is not given.
- I also wrote none for the training effects within non-implanted rats (Figure 7, supplement 4B, C, F and G).
