# Neurofeedback of sharp-wave ripples in rats (Gillespie et al. 2024)

Tests the claims in `claims/gillespie-2024.yaml` on DANDI:000629 (neurofeedback cohort, version
0.240627.0646) and DANDI:000115 (control cohort, version 0.210914.1732). The files hold raw
voltage, port events, position and the behaviour logs, and no trial table, ripple times, spikes or decoded
position. `neurofeedback.py` builds the trials from the logs and detects sharp-wave ripples (SWRs) in the
parts of the voltage recorded at the center ports. The notebook streams about 0.75 TB and
takes most of an hour.

20 of the 36 claims are reproduced, 9 partially and 1 not. 6 are blocked, as decoding replay would need 6 TB
of raw voltage. The main result holds. Before reward, SWR rates are higher on neurofeedback than on
delay trials in every rat, by median 1.8 to 2.1 times in three rats and 4.4 times in bernard, and about twice
over the cohort. They are also higher than in the control cohort. The clearest difference from the
paper is that neurofeedback trials keep a higher SWR rate than control trials over the whole time at the
port.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Differences from the paper's method**

- Trials are rebuilt from the behaviour logs. Counts are within 3% of the paper's in every rat.
- SWRs are detected on one channel of every CA1 tetrode, and the epoch mean and sd are estimated from
  the port time and a sample of the rest.
- The stable period is chosen by its trial counts. A comment in the public code gives the same sessions
  for two rats, and one session fewer for a third.
- The pre-reward period starts at the first poke of the visit, as the behaviour programme's own clock does.
- Leaving the port is the last beam release before the rat pokes elsewhere, an assumption.
- Head speed is smoothed by a 0.1 s gaussian, an assumption, for the speed of a trial and for the rule that
  SWRs fall in immobility. Four outcomes would change with raw speed for that rule.
- The epochs with good decoding, which the paper's Figures 4 and 5 use, are not marked, so all are used.
- The mixed models are written for this entry. They were compared with statsmodels and with a
  numerical likelihood while preparing (not run here).

**Checks of the data**

- Rewarded arm visits agree with the logged goal on over 99% of trials in the epochs used.
- Port events in the logs and in the files agree within 50 ms on over 95% of events in every epoch used
  for the stable period and the controls.
- Online triggers fall inside an SWR on 85 to 99.7% of neurofeedback trials once the known delay is taken
  off, and on 2 to 13% when shifted by 0.3 s in three rats (22% at most in remy).
- The pre-reward period is within 50 ms of the time the behaviour programme logs on over 99% of
  neurofeedback trials.
- Two epochs read in full give SWR counts within 5% of those from the sampled reading.
- The timestamps of the voltage keep to 30 kHz in every epoch but two (gus session 18, bernard session 26).
- No recording was found twice.

Run with `python tools/entry.py run entries/gillespie-2024`.
