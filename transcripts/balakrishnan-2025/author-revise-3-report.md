The verifier agreed with both proposed changes, so I applied both and no proposals stand. Round 3 is recorded, and nothing is committed. All four notebooks ran cleanly, but `03_imaging.ipynb` took 61.5 minutes, over the 60-minute limit. `entry.py check` gives 0 errors.

## Outcomes changed

| Claim | Before | Now | Why |
|---|---|---|---|
| fig4b-tg-novel-clustered | partially reproduced | reproduced | With H2 read as the paper's hot and heating type, both intervals lie above 1 under all five seeds. |
| fig4c-decode-temperature | partially reproduced | not reproduced | Median R2 is 0.877 and 0.861. The criterion needs more than 0.9 and has no partial rule. |

The record now has 60 reproduced, 12 partially reproduced, 5 not reproduced and 1 blocked.

The limits the verifier asked for are in the notes and the notebook. I removed `seed_sensitive` from fig4b, since its outcome is now the same under every seed. It stays marked as assumed.

## Points to know
- **Run time:** the plain `entry.py all` command failed at 62 minutes on this machine, only because of the limit. I made one step of the notebook parallel, with identical output, but that saved only 30 seconds. The final run therefore used `--max-minutes 80`. The previous run took 42 minutes on a different machine.
- **Processor dependence:** the redraws of the neuron selection vary more between processors than the README said. All main outcomes are the same on both types seen, but two of the four redraws give other clusters.
    - For fig4c, two redraws pass 0.9 on this machine, against one before, so it is weak evidence against the paper.
    - The README, the notebook and the notes of both claims now say this. The text still quotes the run the verifier reviewed, where the fig4c medians are 0.877 and 0.861; this run gives 0.875 and 0.862.
- **Left as it was:** the verifier noted that the average of the change types in fig7c-general-weights leaves H2 out. Including it gives about -0.222 in place of -0.236, and the verifier expects no change of outcome. That claim was not under review, so I only recorded the point in the round 3 response.

The changes under `tools/` were there before this run, and I did not touch them.
