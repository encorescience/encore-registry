**Checker result:** `claims/moerel-2022.yaml: 16 claims, 16 quotes, 0 statistical values, 0 problems`. I ran it before and after the edits, with the same result.

**The file is ready for an attempt** (`ready: true`).

I checked every claim against the full text. I also read the four OSF scripts, whose hashes match the ones recorded, plus the LDA function and the Bayes factor wrapper. The expected values are the paper's numbers, and the tolerances are 10% of them. The shared EEG method matches the Methods and code. Each main finding has a claim, and all claims come from this paper. The paper reports no p-values or confidence intervals in numbers, so having no `statistics` fields is right.

**Changes, by claim**
- **Header:** corrected the path of the Bayes factor wrapper inside its repository.
- **`behaviour-hit-rate`:** added the two readings for a press within 2000 ms of both a target and a foil. Previously only the foil claim had them.
- **`behaviour-foil-false-alarms`:** noted that these readings can differ only at varied ISI, because events are at least 2400 ms apart at constant ISI.
- **`behaviour-nontarget-false-alarms`:** the rule for which presses count was cited to a passage that covers only targets and foils. It is now marked as the file's own reading, and the outcome rule is complete.
- **`fig2-initially-equal`:** the period now ends at 208 ms instead of 228 ms. Before, an attention onset of 212 to 228 ms would have passed `fig2b-attention-onset` but counted against this claim. The result up to 228 ms is still reported.
- **`fig2a-cued-maintained-uncued-decreases`:** both readings are now marked as the file's own choices.
- **`fig3a-constant-varied-onsets`:** fixed a case that counted as both partially reproduced and not reproduced. It is now partially reproduced.
- **`fig4c-few-points-varied-larger`:** removed "isolated" from the statement, as the paper does not say it.

**Still open** (recorded under `checks`, except the last)
- The paper gives no measure for "maintained" or "decreases", no count for "a few", and no threshold for "evidence" in the Figure 4C remark.
- It does not say where the search for an onset starts; both readings stay in the file.
- It does not give the denominator for non-target false alarms.
- No PDF or figure images were supplied, so nothing was checked against the plotted curves.
- I could not confirm the commit recorded for the LDA function (`8c328fba`), because the GitHub query returned nothing. The current code does match the file's description. This point is not in the `checks` entry.

Nothing was committed or pushed.
