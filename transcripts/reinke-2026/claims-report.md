I wrote `claims/reinke-2026.yaml` with 57 claims. No text a claim needed was missing.

**Text read**
- I read the version of record from PubMed Central (PMC13627375): main text, Methods, Tables 1 to 5 and legends.
- I also read both supplements, text and figures. Supplement A covers the P1 analysis and Supplement B covers other amplitude measures.
- There was no PDF, so I did not see main Figures 1 to 7. Every value used is in the text, tables or supplement figures.
- The paper links no code for its own analysis. Its OSF project holds one R script (2025-02-27) from the group's original study, which settles nothing here. I did not open any data folders.

**Counts**

| | Claims |
|---|---|
| Total | 57 |
| With a quote | 57 |
| With statistics | 22 |
| With a criterion | 57 |
| With expected values | 34 |

**Quote check:** there are 0 problems when the checker gets the paper's text plus the extracted text of both supplements. With only the paper's `.txt`, as in your command, it reports 15 problems. All are in the 11 supplement claims, whose source is the two `.docx` files. The file's header explains how to check them.

**Settled from the paper's own numbers:** rerunning the tests on the printed tables gave the printed values in only one form of each. This fixed the type of residual, the Holm families (3 tasks, 18 binomial tests, 6 pairs) and the counting of empty patterns.

**Left open, with the readings named**
1. **Preprocessing:** the ICA component choice and rejection thresholds are not given.
   - the authors' preprocessed data, if the dataset holds them
   - the raw data run through the MNE-BIDS-Pipeline with the stated settings
2. **Definition of a peak:** the extreme sample in the window, or a local extremum.
3. **Trials in the ERP:** all valid epochs, or non-targets only.
4. **Emotional faces ERP:** all epochs averaged together, or one average per expression and then their mean.
5. **Participant excluded for bad data:** not named. The file takes whoever fails the rule of more than 100 valid epochs.
6. **Task errors:** the time in which a press counts, and whether the two face tasks are pooled.

**Not available**
- Reinke et al. (2026), which the paper cites for full preprocessing, was not supplied. This is why item 1 is open.
- The OpenNeuro page could not be reached, so the dataset description comes from the paper.
- The paper says the handedness scores are on OSF. The author must find out whether the dataset also holds them.

**For the second reader**
- **Tolerance:** it is 10% or one participant of the group, whichever is larger, because the percentages are counts of people.
- **Contradictions in the paper:** the header lists them. Two affected how a claim is judged:
  - Supplement B says typical segregation falls in every group, but its figures show no change in some.
  - The text says reversed language is the most common single reversal in every male group and in females, but Table 5 does not show this for left-handed females and has a tie in right-handed males.
