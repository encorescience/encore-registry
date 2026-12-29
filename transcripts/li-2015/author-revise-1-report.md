The round-1 revision of `li-2015-03` is finished: no outcome changed. The full re-run passed in 680 s with 0 check errors. The conclusions I revised match the new numbers, and the other outputs did not move.

## Outcomes
The verifier gave the same outcome as the record on all 38 claims: 21 reproduced, 3 partially reproduced, 3 not reproduced and 11 blocked. `fig3f-pt-contra-selectivity` stays not reproduced but is now marked as resting on an assumption.

## Corrected
- **Second-pulse jitter (`ed5g-it-second-pulse-jitter`):** the verifier was right that the collision rule removed the wrong pulses. With only spontaneous spikes counted, jitter falls from 0.277 to 0.216 ms, in 17 of 23 neurons. Rows with collisions kept, conditioned pairs only, and per-neuron counts are added.
- **PT contra-selectivity (`fig3f-pt-contra-selectivity`):** the verifier put the two passing DANDI rows down to unmarked test light, but they still pass without those trials.
  - They come from one session whose clock restarts, where DANDI's spikes land in the wrong trials. With alm-1's trial numbers, no DANDI row passes.
  - One combination outside the script's own settings does pass, at P = 0.051 for all task-selective neurons. It is disclosed, and it is why the claim now rests on an assumption.
- **Imaging distances:** these are now in micrometres, using the zoom recorded in the raw image headers. P is 0.029 for both the mean and the median.

## Added
- **Clustering without each mouse:** the two clustering results rest on mouse an022. Without it, neither is significant when labels are shuffled within fields.
- **Light check:** it now covers all 99 sessions, and the main counts are also shown without ANM210862_20130627.
- **Authors' scripts:** the lines behind each setting are quoted in the notebook.
- **Smaller points:** I added what the verifier asked for on jitter against random spikes, spike-width convention, undefined cell labels, uneven early-lick rates and how fragile the PT majority is.
- **Findings:** several dataset findings are updated, and one is new (the undefined cell labels).

## Not done
- **No question for a reader:** the verifier's point about the one-tailed test for `fig2e-equal-contra-ipsi` is a limit of the paper's own test, not a misreading. It is noted in the record.
- **Raw images only sampled:** I read two images per imaging day, not all 197 GB. The notebook assumes the zoom was constant within a day; cell sizes in the deeper fields agree with the conversion.
- **Nothing committed or pushed.**
