**Checker:** `claims/garavaglia-2021.yaml: 30 claims, 30 quotes, 16 statistical values, 0 problems` (after the edits).

**Ready:** yes. I set `ready: true` in the new `checks` entry, and nothing is committed. The expected values, tolerances and statistics match the paper, and none were changed. Every main finding has a claim, so none were added or removed, and no id changed.

**Changes by claim**
- **`eq4-sdrr-below-12`**: reference 33 was left out of the pool although Table 7's note includes it, so I added it. The SDRR variant of `gender-independent-below-12` changed the same way.
- **`eq5-rmssd-below-12`, `eq6-pnn50-below-12`**: leaving out reference 33 from 10 to 12 years departs from Table 7's note. Adding it is now a variant.
- **`weaker-fits-above-12`**: the paper also says the variation continues within each gender, which I added. The criterion now tests each gender and the earlier studies, where before it tested only the new series.
- **`table9-gender-*` (three claims)**: the statements now say "slightly", as the paper does. The reason given for using reference 33 alone was not the paper's, so I replaced it with the sample sizes in Tables 7 and 9 and Figure 1C and 1D.
- **`fig23-rise-in-old-age`**: the quote covered only beta. I added the sentence on alpha and beta.
- **`fig3a-alpha0-dispersed`**: the paper says "widely dispersed" and compares it with nothing. I cut the statement to that and marked the comparison with alpha1 and alpha2 as the file's reading.
- **`fig23-agreement-with-pikkujamsa`**: the criterion left out alpha2, which Figure 3C plots. I added it.
- **`high-frequency-alpha-sensitive-to-m`**: "fall" as m increases misread the passage, which describes more dispersion and a faster decrease with age. I reworded it, and the criterion now tests this part.
- **Header**: I added the ANOVA named in the Procedure and three inconsistencies within the paper.

**Still open**
- The rule for beta's "optimal" frequency range is in reference 47, which was not read. The file runs three readings, and the search limits of the third are its own.
- Table 7 has 116 values for rMSSD below 12 years, fewer than the 131 volunteers, with no explanation.
- The literature behind Table 9 is given as references 33 and 35 there, and as 2, 33 and 34 elsewhere.
- The paper gives no measure for several findings:
  - the minimum near one year
  - the rise in old age
  - agreement with other studies
  - dispersion
  - the effect of m
  - the deviation of q

  The numeric rules for these are the file's own and are marked as such or as readings.

I read Figures 1 to 4 as images on the PLOS site, and they agree with what the criteria take from them. I did not recheck the preprint, the archive's description or the reference list, which is empty in the stored text.
