The revision is finished and `entry.py check` gives 0 errors. Two fig5 outcomes changed, but I did not run `entry.py all` as you asked, and a mistake of mine moved some numbers in the main notebook. Both need round 2's attention.

## Outcomes changed
`fig5-pei-most-sensitive` and `fig5-pee-reversed` go from partially reproduced to **not reproduced**, as the verifier judged. Their criteria define no partial outcome, and both fail under every reading. The verifier agreed with the other 18, which stand.

## Added or corrected
- **Choice of lambda (point 3):** with 1000 seeds at lambda 0.5, the median error is 0.002293 against a limit of 0.002262. The rule therefore gives 0.1 under both readings. It is close: 11% of resamples would pass 0.5.
- **Equal seed comparisons (point 7):** all five seeds and the code's penalty now have 1000 fits for the five example subjects. For `fig5-pei-most-sensitive`, the claim's own seed is the only one of five that fails, and the notes say so.
- **Code's penalty (point 1):** it is now shown beside every regularized claim. Under it, seven outcomes would differ.
- **`gamma_i` (point 5):** the 2020 swarm now has all five seeds. It passes each time by a small margin, which I don't count as support.
- **Smaller points (2, 4, 6, 8, 9, 10):** text and outputs are corrected. Skipping unstable fits is now stated as an assumption, with a new finding asking the authors about it.
- **Exchanged labels (point 2):** I put a question to a reader in `questions/hartoyo-2020.yaml`. The claims file does copy the printed labels correctly.

## For round 2 to check
- **Seed draws changed by mistake:** in the main notebook I drew the own-seed starting values from a differently shaped array. The `p_ei` slope is now 0.098 (was 0.109), or 0.234 with the code's penalty (was 0.262). No recorded outcome changed, but with the code's penalty `fig4-no-response` now passes. There was no time to rerun it with the old draws; the record gives old and new values.
- **`entry.py all` not run:** this runner is slower, so I split the entry into three notebooks. Together they take about 143 minutes, over the 120-minute limit for one command. I ran each through `entry.py run` from a temporary copy; they passed in 53, 35 and 56 minutes. There is no valid clean-run stamp, so the next run will execute everything.
- **Text edited after the runs:** I changed explanatory text in two notebooks and copied it into the executed versions. The code is identical.

## Not done
- **1000 fits for all 82 subjects:** too long for the time limit. They keep 200 for the own seed and 100 for each other seed.
- **Lambda 0.1 at 1000 seeds:** not run, because it already passes with 100 seeds and with 600.
