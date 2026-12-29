## Round 2 revision of `chang-2023-02`

**Outcomes:** none changed, and none is proposed for change. The verifier agreed with all 49: 40 reproduced, 8 partially reproduced and 1 not reproduced. The entry was re-run in full, all three notebooks pass, and the entry check gives 0 errors.

**Outputs added**
- **fig3s1b:** the shuffled values under ten-fold cross-validation, and ALM under the four other seeds. With that scoring the claim would be reproduced at its own seed. The outcome stays partial because the claims file follows the code's out-of-bag score. The conclusion, notes and finding 19 now say this.
- **fig4e:** p-values over the 100 splits with centered components. In S2, p is below 0.05 in 46 of them (median 0.051).
- **Lick outcomes against the authors' tables:** laser-only trials in respond-to-light blocks are now compared too, and all 404 further conditions are identical.
- **Trial type labels:** the finding's cell now shows that all twelve TTT to VVN columns are 0 in the 369 trials.

**Text corrected**
- **fig2c:** seed +4000 fails on MM (19.3%), not ALM.
- **fig4c:** the p-value also depends on smoothing.
- **fig4e:** the results from 100 splits and from one split are now stated separately.
- **fig4s1e:** the explanation by the authors' script is called a likely cause and a hypothesis, and 0.29 to 0.49 is called the central 95%. Finding 20 now gives the means that do not fit.
- **README:** both failing bounds of fig6s1b are given, and so is the recording whose clock could not be shown (YT085_200322).

**Record**
- Finding 2 (trial type labels) goes from major to minor, as the verifier would rate it. No finding is rated critical, but I recorded its comments on findings 1, 2 and 6.
- In round 1, I restored the verifier's "affects a conclusion" tags and attached problem 9 to every claim it concerned.

**Not done**
- **Regularization in fig5d, fig5e and fig5s1:** I did not flag it as an assumption, because no variant of it changes an outcome. The text now calls it a standard choice.
- **Question for a reader:** none was added, as the verifier found no misreading of the paper that changes an outcome.
- **L-ratio, drift and presence:** these still cannot be checked, because the files do not hold them.
