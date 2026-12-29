The round-2 revision is finished. No outcome changed: of 78 claims, 59 are reproduced, 14 partially reproduced, 4 not reproduced and 1 blocked. Two changes are proposed for a third verification round. All four notebooks passed a full clean run on the final entry, `entry.py check` gives 0 errors, and nothing is committed.

## Proposed changes of outcome

| Claim | Now | Proposed | Why |
|---|---|---|---|
| fig4c-decode-temperature | partial | not reproduced | I accept the verifier's point. The criterion has no partial rule, and median R2 is 0.877 and 0.861 against the 0.9 needed. |
| fig4b-tg-novel-clustered | partial | reproduced | The verifier asked for H2 to be grouped as new in the medulla. Both intervals then lie above 1 under all five seeds. |

## Added or corrected
- **Processor dependence:** this machine first gave the round-1 bout counts again, not those of the run the verifier reviewed. The cause is the last digit of the smoothing weights. The helper now computes these weights the same way on every processor. This gives the counts of Table S1 and leaves the reviewed numbers of notebooks 01, 02 and 04 unchanged.
- **Dependence on the neuron selection:** a new cell in `03_imaging.ipynb` repeats most of the later claims with the four redraws of the selection and with the 0.5 cutoff the Methods print.
    - Five more claims are now marked as depending on the seed: fig4c-decode-temperature, fig4c-decode-temperature-change, figs5a, fig7c-reversal and fig7c-persistence.
    - The 19 later claims that use the 0.71 cutoff are now marked as assumed.
- **Text:** the unsupported sentences and omissions the verifier listed are corrected in the notebooks, README and record.
- **Record:** round 2 is entered for all 78 claims, along with the verifier's agreement on the critical finding. Round 1 now says which 11 outcomes changed after it.

## Not done, and why
- **fig7a-persistence is not marked as depending on the seed**, which the verifier had suggested. All four redraws, all five seeds and the 0.5 cutoff give the same outcome.
- **Two claims were not repeated with the redraws:** figs4f (nor with the 0.5 cutoff) and fig4c-decode-context, to keep the notebook under an hour. It took 49 minutes here. Their notes say so.
- **No question for a reader:** the verifier found no misreading of the paper in the claims file.
- **Remaining variation:** the network fits in notebook 03 still differ slightly between processors, mostly in the third digit. No outcome moved because of it here, but borderline ones could on another machine.
