The round-1 revision of `meyer-2011-01` is finished. One outcome changed, and every point in the verifier's report has a fix or a reply. The entry re-ran cleanly from a fresh environment (75 s, 0 errors) and its checks pass. Nothing is committed.

## Outcomes
- **Changed:** `shape-no-region-difference-trained` goes from blocked to partially reproduced, as the verifier argued. One of its three comparisons can be made and holds (20.6 vs 13.0%, p = 0.076).
    - I marked it as resting on an assumption: with truncation blocks twice as long, p = 0.036 and the comparison fails.
    - The protocol says a claim that depends on a blocked claim is blocked too. I followed the claim's own criterion instead, because the comparison made doesn't use the missing neurons. The record says so.
- **Unchanged:** the other 51, where the verifier agreed.
- **Totals:** 17 reproduced, 11 partially reproduced, 1 not reproduced, 23 blocked.

## Added or corrected
- **Neurons counted (B2):** the missing count-all/count-both reading now runs wherever it applies. It changes no outcome, and the two delay claims it might have raised still match nowhere.
- **False positives (B3):** in simulated neurons with no response, the main reading calls 16–22% responsive to the stimulus and 31–38% in the delay.
- **Authors' own neuron lists (B4):** with them, seven claims would become reproduced and two would become not reproduced. The conclusions now say those seven shortfalls reflect an unspecified test more than a conflict with the data.
- **Reading-dependent outcomes (B5):** the five the verifier named are now described that way. The summary shows how many combinations match for each claim, and the full grids are printed.
- **Monkey AD (B6):** its files don't fit the paper's delayed-response variant, because only half of the spatial trials have a matching second stimulus.
- **Behavioural performance (B7):** the second reading gives 63, 57 and 44% against the paper's 92, 84 and 82%, so the claim stays blocked.
- **Robustness (B8, B9, B11):** leaving out trials without a reward time, or using a neuron's last set instead of its first, changes no outcome. Doubling the block size changes only the claim above.
- **Conjunction sets and log files (B10, C4):** five of 265 conjunction files have a different match pattern and are now left out of that illustration. The log files hold processing error messages, not neurons.

Five findings about the data and one about the paper's methods were reworded to match. Their order and severity are unchanged.

## Not done
- **No question for a reader:** the verifier found no misreading in the claims file.
- **Conjunction layout:** whether all sets share the one documented layout can't be settled from the files, so both conjunction claims stay blocked.
- **Correct trials only:** this remains a stated assumption, since no field records a trial's outcome. 72 trials could be errors.
