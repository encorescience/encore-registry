**The claims file is ready for an attempt (`ready: true`).** All 32 claims match the paper, and I changed two recorded p-values and three notes in the opening comment. No statement, quote, expected value, criterion or id changed.

**Checker**
- **Main text only:** `32 claims, 32 quotes, 41 statistical values, 1 problems`. The problem is `VALUE NOT FOUND (confirm by reading) alphabetic-greater-vwfa 0.047`. This is expected, because that value is printed only in Supplemental Table 3, where I confirmed it.
- **Main text plus the text extracted from the supplement PDF:** 0 problems.

I also checked the file against the supplement tables, both OSF analysis scripts (hashes match those recorded) and the pipeline diagram. I did not open any data files or rendered OSF reports, and I have not seen the figure images.

**Changes**
- **`alphabetic-greater-vwfa`:** p was recorded as the threshold (< .05); it is now the printed .047.
- **`logographic-greater-clusters`:** for the right parahippocampal cluster, p was also recorded as < .05; it is now the printed .030.
- **Opening comment, open imaging details:** it now says how the possible readings combine, following the protocol. All must agree, unless a criterion says one is enough.
- **Opening comment, O8:** in-scanner trials with no response are not outliers below 500 ms. Removing them would remove the misses and correct rejections that d-prime needs.
- **Opening comment, inconsistencies:** the peak at 24, -51, 54 now carries its printed label, `Postcentral_R`.

**Coverage:** each main finding has a claim, and every claim comes from this paper.

**Still open (recorded under `checks`)**
- **ROI p-values:** Table 1 calls them Bonferroni corrected, but the printed t values give them as uncorrected one-sided values. Only the authors can settle this.
- **Accuracy interactions:** in reading aloud and reading comprehension, the signs contradict the paper's own sentences. The claims are judged on the printed coefficients.
- **Imaging methods:** box-car duration, run weighting, masking and the ROI summary are not given in the paper or on OSF. The file lists the possible readings.
- **Search tasks:** the three search-task claims have no expected values. Their numbers are only in a rendered OSF report, which I left unopened because it prints results from the data.
