I revised `li-2020-01` after round 2, and no outcome changed. The verifier agreed with all 26: 12 reproduced, 4 partially reproduced, 8 not reproduced and 2 blocked. None needed a `proposed` change, so there is nothing for a third round to review. `entry.py all` passes with 0 errors, and nothing is committed.

## Ratings
- **Finding 1 (duplicate recording of sub-6110):** stays `critical`, as the verifier confirmed. Its cell now also shows the 25 samples missing at the end. It also shows that the scans file and CHANGES don't mention the copy.
- **Finding 3 (event times of sub-6101 run-1):** changed from `major` to `critical`, the verifier's rating. I also checked which clock is wrong. Against 20 recordings with the same trial order, the event times drift by -1.40 s and the trigger pulses by 0.00 s, so the event times are off. Using the pulse times changes no outcome.

## Corrected
- **Findings 2, 7 and 8:** their cells now check all 64 recordings, not one. Finding 2 now gives the within-run motion figure (0.86) and labels the pooled percentages as pooled.
- **Signed-rank check:** the group peak times and the HbR lag have no test, so the table now says "no test" for them. I corrected the round-1 response that said otherwise.
- **`exec-left-ipl-right-sts-uncorrected`:** its conclusion and notes now say the signed-rank test would make it reproduced.
- **Summary:** it now covers the seven claims it had left to the table. It also says the four effects that fail under every reading are not significant at the base even before correction. The notebook now prints each region difference across readings.
- **README:** in place of one "(assumption)" label, each claim shows how many readings and how many sets of 18 participants give another outcome.

## Not done
- **HOMER comparison in GNU Octave:** no notebook output shows it, so the verifier could not check it. It remains described as run outside the notebook.
- **Reader questions:** none added, because the verifier found no misreading in the claims file.
- **Left to the paper's authors:** whether the marked trials were used, which decides six outcomes, and which three participants may have been excluded.

**To check:** I recorded the verifier's view of finding 3 as `agrees: false` with severity `critical`, because it reviewed the finding when it was rated `major`. The site only presents a critical finding as verified when `agrees` is true, so this one won't be shown that way.
