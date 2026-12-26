# Bullock, Vissani, Bush et al. (2026) from figshare 32209947

Tests the findings of [Bullock et al. (2026)](https://doi.org/10.1038/s41467-026-77937-8) that can be
tested on [figshare 32209947, version 1](https://doi.org/10.6084/m9.figshare.32209947.v1), which holds
high-gamma LFP power and unit firing rates of 3 of the paper's 23 participants.

| Claim | Outcome |
|---|---|
| Participants spoke louder in NOISE than in QUIET | Reproduced |
| Every participant showed the increase | Reproduced |
| F0 was higher in NOISE | Reproduced |
| STIMULUS 1.97 s, reaction time 0.97 s, SPEECH 2.3 s | Reproduced |
| Warping sharpens the intensity rise and fall | Reproduced |
| No LFP site decreased around speech | Reproduced |
| LFP activity rose before speech and stayed raised | Partially reproduced |
| LFP activity did not respond to the stimulus | Not reproduced |
| STN and GP diverged at stimulus offset for about 1 s | Reproduced (rests on an assumption) |
| LFP peaked after speech onset, STN 0.85 s, GP 1.3 s | Not reproduced (rests on an assumption) |
| LFP peaked 0.52 s later in GP than in STN | Partially reproduced (rests on an assumption) |
| Unit rates rose or fell during the stimulus, unlike LFP | Not reproduced (rests on an assumption) |
| 26 INC, 12 DEC, 20 other of 58 units | Not reproduced (rests on an assumption) |
| GP highest for middle loudness, then loud, then soft | Not reproduced |
| 44% of LFP sites modulated by speech, 10% by noise | Not reproduced (depends on the seed) |
| The top dPCA component is condition-independent (26.3%, 35.6%) | Partially reproduced |
| Second and third such components explain more in units | Not reproduced (rests on an assumption) |
| LFP component dips, rises 500 ms before speech, peaks mid-speech, declines | Partially reproduced |
| First NOISE component explains twice as much in units | Not reproduced |
| First NOISE component is a stable offset | Not reproduced |
| NOISE decoded from units throughout, 77% on average | Not reproduced |
| LFP decoding above 50% nearly throughout, rarely significant | Partially reproduced |
| LFP speech and noise weights not significantly related | Reproduced |
| The DBS targets can be taken from the paper's subject table | Reproduced |
| 27 other findings: Speech at 67.6 and 70.9 dB SPL; Vowels longer in NOISE; Larger vowel space in NOISE; Deeper breathing in NOISE; Lombard effect unrelated to UPDRS; Lombard effect unrelated to UPDRS change; Similar behaviour for STN and GP; Beta desynchronization; Unit peaks at 0.33 s (STN), 0.64 s (GP); No peak time difference between regions; Active LFP sites not clustered; Active units clustered; Active STN units lateral and dorsal; Active GP units lateral; LFP does not scale with loudness; Units do not scale with loudness; GP loudness effect mid-sentence; GP higher in NOISE at baseline; GP higher in NOISE in speech; No NOISE effect in STN; Effect gone with shuffled labels; No group NOISE effect in units; 41% of units modulated by speech, 31% by noise; NOISE modulates more units than LFP sites; Units with either sign of NOISE effect; Speech units less often noise units; Unit speech and noise weights unrelated | Blocked: data missing |
| 1 other finding: Speech and noise modulation independent in LFP | Blocked: other |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

GP is one participant here, and there is no GP unit. The outcomes on GP timing rest on one contact
recorded in two runs and are weak evidence.

The published code's sliding-window test finds responses in 41% of LFP sites and 69% of units from
which the response was removed. The notebook measures this and uses a reading with few false alarms
where it can. For the types of units the paper's Results name a bootstrap, which finds responses in 42% to
70% of such units, and the notebook uses the t-test of the Methods and the code. That choice decides the
outcome of the unit counts.

The nucleus of each participant is not in the files. It comes from the subject table of the paper's
code repository, which the link claim checks. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/bullock-2026-01.yaml`](../../attempts/bullock-2026-01.yaml).

Checks made on the data: MD5 of every file; 80 trials per run, half in each condition; a 100 Hz
sampling step; channel, run and trial counts against the paper's subject table; the voice intensity of
the LFP and rate files against each other in time; and activity against the speech marks, which
could not establish the clock of DM1037's neural signals.

- `reproduce_bullock_2026.ipynb`: the analysis. It takes about six minutes.
- `lombard.py`: loading the files, trial events, the channel model, the sliding-window test, and dPCA
  after the MATLAB toolbox the paper used. Other notebooks on this item can import it.
