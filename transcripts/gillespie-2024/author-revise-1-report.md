The round-1 revision of `gillespie-2024-02` is finished, and no outcome changed. The count is still 20 reproduced, 9 partially reproduced, 1 not reproduced and 6 blocked. The entry was re-run in full with `entry.py all` (45 minutes, passed), and I checked the conclusions against the new outputs. Nothing was committed or pushed.

**Outcomes**
- The verifier gave the same outcome as mine on all 36 claims.
- Five more outcomes are now marked as resting on an assumption:
  - `fig2s1c-control-prereward-swr-counts`
  - `fig2s1e-prereward-rate-excluding-suprathreshold`
  - `fig2c-postreward-rate`
  - `fig2d-swr-counts`
  - `fig3bc-speed-matched-rates`

**An error of mine that the verifier did not report**
- For gus, the variants using the last 10 and 7 training days reached days that had been read only in part. Those days are now read in full.
- In fig2s1e with the last 10 days, delay against control is now p = 0.018 (was 0.14).
- In fig2d with the last 10 days, the whole-time test is now p = 0.039 (was 0.23).
- The gus trend in fig2s1a is now r = 0.63 (was 0.59).

**Added for the verifier's points**
- **Pre-reward start:** the period used is within 50 ms of the time the behaviour programme logs on over 99% of neurofeedback trials, so it is no longer an assumption.
- **SWR immobility rule:** it was also run on raw speed and with 0.25 s smoothing. Raw speed would change four outcomes, and 0.25 s smoothing changes none.
- **gus in Figure 5:** there is now a table of every epoch. The neurofeedback port never switches, and the fig5b result depends on which 14 of the 20 epochs the paper used.
- **Missing variants:** these are now shown for fig2b, fig2s1a and fig2s1b, with tetrode counts. Tetrode number explains part of the rise in trigger size, and the rise is weak in gus when only epochs with 8 tetrodes are used (p = 0.07).
- **Other checks:**
  - SWR counts are set beside the paper's.
  - Two epochs were read in full, and their counts are within 5% of the sampled ones.
  - A search of the 400 run logs found no online threshold.
- **Corrected text:** a weak argument in fig2s1g is removed, and the assumption about the control port is now stated.

**Records**
- The attempt record has the new notes, deviations and findings, and the round-1 verification for every claim.
- `questions/gillespie-2024.yaml` is new and asks a reader about the two places where the claims file differs from its sources. The claims file is unchanged. It mentions an earlier open question on fig1s1c that is not in this checkout, so the questions may need merging.

**Not done**
- **Replay decoding:** the six blocked claims need 6 TB of voltage. gus alone (0.24 TB) was not run, because one rat could not decide any of them.
- **Extra SWRs in remy and gus:** both have 17 to 30% more than the paper reports, and I did not find the cause.
- **bernard's sessions:** a comment in the public code gives bernard one session fewer, which would bring fig1s1c within its limit. The trial counts do not support it, so it is shown only as a variant and raised as a question for the paper's authors.
