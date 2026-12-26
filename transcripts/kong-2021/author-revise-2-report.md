The round 2 revision of `kong-2021-01` is finished, and no outcome changed. The verifier agreed with all 55 outcomes, and I propose no changes, so no third round is needed. The totals stay at 23 reproduced, 10 partially reproduced, 3 not reproduced and 19 blocked, with 16 resting on an assumption. The entry re-ran without errors and passes its checks. Nothing is committed.

**Corrected**
- **Wrong correlogram bin (finding 17):** it is now left out when the data are loaded, instead of only being reported. The false peak in the Figure 1 correlogram panel is gone. No main count or measured value changed. Some counts under the alternative Z-scores moved by one pair, and the text gives the new numbers.
- **Conclusions the outputs did not support:** the sentences on `figs2-3c` and `figs2-4eh`, and on blank Peak Z-scores, now say only what the numbers show. So do finding 13 and the README.
- **Unmarked assumptions:** the rate rule (`fig2gh-distal`, `figs2-3d`, `figs2-3e`) and the goodness-of-fit reading (`figs2-3e`) are now marked as assumptions. I also marked the use of the deposit's basal amygdala cell classes for four claims whose outcome depends on it, which the verifier had not asked for.
- **Missing dependence on the rate rule:** the notes for `figs2-3e` and `fig2gh-distal` now say that neither claim would be reproduced under the other two rate rules.

**Added**
- **Outcomes by selection:** a new table gives the outcome of seven claims on Robot-paired cells under every selection of pairs.
- **Duplicate cells:** the check now covers all three place cell tables, including both stimulation tables, and finds none.
- **Finding 19 (minor):** one cell in each stimulation table never exceeds the paper's 2 Hz limit.
- **Round 2 record:** all 55 claims have the verifier's view and my reply. No finding is rated critical, so there were none to review.

**Not done**
- **`assumed` flag:** I did not add it to `figs1i`, `fig2i`, `fig2j` and `figs2-4c`. The verifier saw no error there, because those outcomes hold under the alternatives shown.
- **Robot attempts within 10 s of the previous one:** these still cannot be excluded, because the deposit has no event times.
- **Questions for a reader:** I added none, because the verifier found no misreading of the paper that changes an outcome.

`tools/build_site.py` and two files in `tools/site_assets` were already modified when this run started. I did not touch them, so check them before the workflow commits.
