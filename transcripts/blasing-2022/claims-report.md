I wrote `claims/blasing-2022.yaml`. The quote checker reports 15 claims, 13 quotes, 0 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC9534432, open access, flattened to `paper/10.1371-journal.pone.0274994.txt`). It has the main text, Methods, Results, Discussion, Tables 1 to 5 and the figure legends. There is no PDF and no supplement (S1 to S5 Figs). The numbers the claims test are all in Tables 3 to 5 and the Results text, so I went ahead with the claims.

**Code:** the only linked repository is https://github.com/hiraethus/Needleman-Wunsch (commit 6688535). It is the unmodified R global-alignment package the authors started from. Their modified version and their Matlab, R and Python analysis code are not linked.

**Claims:** 15 in total.
- **Quotes:** 13 have quotes. The other two are table readings, marked `inferred`: the Table 3 morphSQI values per phase and the Table 5 Smith-Waterman counts.
- **Statistics:** none. The paper says it ran no statistical tests because there were few participants.
- **Criteria:** all 15 have one. 14 have expected values with tolerances.
- **Data:** 14 claims use the dataset. One, on the S3 and S4 Figs noise stress test, is `data: elsewhere`, pointing to PhysioNet's Noise Stress Test Database.

**Non-default tolerances:**
- Shares near 100% (beats with morphSQ below 10%) are tested as the insufficient share, the way the Abstract states them.
- PPV gets 10% of (1 − PPV).
- Small integer counts get at least 1, or are matched exactly.
- Polar's 0.02% is judged at the rounding of the printed value.

**Open details and the readings named:**
- **O1, Eq 1:** the flattened text loses its structure. Readings: (1/a)·Σωd²/Σω as flattened; (1/a)·√(Σωd²/Σω); Σωd²/(a²Σω).
- **O2, morphSQ weights:** one weight per cycle segment, or one per sample across the window.
- **O3, signal and channel for morphSQ:** the signal is either unfiltered or 3 to 20 Hz bandpassed. The "best channel" is not named, so every channel is run.
- **O4, pooling:** mean over participants or pooled over beats. For the Overall column, the whole recording or the four phases together.
- **O5, eplimited:** the original OSEA C code, or the py-ecg-detectors port. Filter type and order are not given; a standard choice is stated.
- **O6, Polar beat times in Table 4:** the dataset's processed beat times, or RR cumulative sums aligned to the reference.
- **O7, per-device denominators:** Hexoskin's FNR of 0.008 does not equal 281/42364. Readings: reference beats within each device's recording, or all 42,364.
- **O8, Smith-Waterman:**
  - Global alignment (as in the code) or local (as the name says).
  - Deletion gap score 0 (the code's default) or −1 (the code's README).
  - How "misplaced" is counted next to a gap.
  - With or without the bandpass.
  - How phase limits map onto unsynchronized device time.
- **Claim-level details:**
  - Peak HR: three definitions.
  - Breathing rate source: two.
  - Participant versus record counts for Figure 5.
  - "Low F1" as below 0.99, or 0.90 to 0.99 only.
  - Pooled versus per-participant PPV.
  - The match reward is not open: the three points the paper gives fix it as 1 − d²/1000.

**Missing from the paper that claims needed:**
- **Eqs 2 to 4 and Figure 4:** lost in the flattening. They hold the Smith-Waterman gap penalties.
- **Figure 5:** not seen, only its legend. Two claims rest on it.
- **The reference list:** empty in the text, so references [34] (preprocessing and alignment), [43] (arrhythmia screening), [44] (eplimited) and [48, 49] (noise stress test method) cannot be identified.
- **The supplement:** S3, S4 and S5 Figs are not there. The noise stress test claim cannot have expected values without them.
- **Possible inconsistencies:** Table 5's Hexoskin P2 FP count (114) is larger than its Overall count (85), and Table 4's Overall counts are larger than the sum of the phases. I read both as the Overall column coming from separate whole-recording runs, and the criteria say so.
