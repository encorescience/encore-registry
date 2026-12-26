The round-2 revision of `horiuchi-2020-01` is finished: no outcome changed and none is proposed for change. The verifier agreed with all 18 outcomes: 8 reproduced, 5 partially reproduced, 1 not reproduced and 4 blocked. `python tools/entry.py all entries/horiuchi-2020` gives 0 errors and the notebook passes. Nothing is committed.

**Added to the notebook**
- **Time constants (Supp. Fig. 4b):** the two-term exponential is now a table with its signs and its fits to the stimulus end. It also gives the residuals at the printed constants, which are 2% to 13% above the best fit up to the peak if the slow part grows.
- **Selection effect:** the share of response-free noise that would pass the paper's sorting test is 0.8%, matching the verifier's figure. Supp. Fig. 4a shows nearly nine in ten pixels passing, read by eye.
- **Aberrant pixels:** the mean pH change per direction is shown with and without the aberrant rows, next to the finding that cites it.
- **Saline interval (b):** its width is given with and without the outlying saline rows.

**Corrected in the notebook, record, README or `entry.yaml`**
- **Supp. Fig. 4b:** the slow constants of the two-term form are negative, meaning growth. Its stimulus-end fits exceed 1 s in three of four cases. The paper "may have" fitted a form with a constant, not "probably".
- **Supp. Fig. 1c:** only the 0.03 and 0.05 V cuts would change the outcome. The largest p is now 9.5e-12.
- **Fig. 5c:** the Summary and the finding now name Student's test, with Welch's as a second possible origin of the printed p.
- **Fig. 1:** the partial grade is stated to be a judgment.
- **Selection caveat:** it is now in the README, the Summary, the notes and the finding.
- **Minor points:** all are fixed, including the optional one on the microknife incision in the histology section.

**Record:** round 2 is entered for all 18 claims with the verifier's reasons and my responses. No finding is rated `critical`, so that round has no `findings` list. I also restored two details missing from the round-1 reason for Supp. Fig. 4b.

**Not done, and why**
- **Omitted equation:** I did not ask a reader about the two-term exponential missing from the claims file. The verifier calls it an omission, not a misreading, and the record already asks the paper's authors for the equation.
- **Supp. Fig. 1d:** the misreading of the ± value was already in `questions/horiuchi-2020.yaml` from round 1, so that file is unchanged.
