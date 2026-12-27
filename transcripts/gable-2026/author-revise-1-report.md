I've worked through every point in the round-1 report and re-run the entry. The four tested outcomes are unchanged, though the numbers behind three of them moved. The notebook ran cleanly (481 s), `entry.py check` reports 0 errors, and nothing is committed.

**What changed in the outcomes**
- **Mice, sessions and pairs:** still not reproduced. The verifier's point 2 was right: in session 219030_20130829 two more pairs of units share about 98% of their spikes, so each is one neuron counted twice. Under the adopted reading these are now counted once, the copy with fewer spikes left out. That drops the session below 18 units, so the adopted reading now gives 6 + 2 mice, 14 sessions, 417 same-range and 4,414 different-range pairs (round 1: 7 + 2 mice, 15 sessions).
- **Lowest bin:** kept as reproduced, resting on the adopted reading. The verifier would give partially reproduced, and that disagreement is recorded. The value is now 0.0566, in the middle of the 0.054–0.066 tolerance rather than 0.0007 inside it. The notes say plainly that two other defensible choices give partially reproduced: keeping the duplicate units (0.0507) and using the whole-recording firing rate (0.0496).
- **Three highest bins:** still not reproduced (0.0051, 0.0187 and 0.0483; the first is not significant). The verifier agreed.
- **Middle bins:** still reproduced (Holm p 0.29, 0.88, 0.55). A new check matters here: keeping the photostimulation trials in the sessions that record them makes two middle bins significant. The notes now say the outcome depends on treating the sessions with no photostimulation record as having no such trials.
- **30 imaging claims:** still blocked as data missing; the verifier agreed.

**Added or corrected**
- **Outputs the verifier asked for:**
  - The trials-table columns: there is no photostimulation column.
  - The adopted reading's sessions, units per session, pairs per bin and bin edges.
  - Units per session for every reading that keeps only units above 0.5 Hz: all fall in 18 to 25, as the authors' code prints.
  - A breakdown of the 906 trials that have no task events: 559 non-performing, 347 marked hit.
  - The correlation and bin of each near-duplicate pair.
- **Evidence for the adopted choices:**
  - Only 5 of the 9 Sim1 mice in the candidate pool have a photostimulation record, so the paper must have used sessions without one.
  - There are only two Cre-only Tlx mice, so the paper's three Tlx mice need an Ai32 cross.
  - The notes now also say that keeping the duplicate units comes closer to the paper's mice (7 + 3), so the paper may have kept them. I still count each unit once, as the protocol's rule requires.
- **Firing-rate reading:** I kept "rate within the analysed windows", citing the paper's two uses of "session-wide", and state the whole-recording rate as also plausible.
- **Two new findings, added at the end of the list:** the near-duplicate units, rated critical (round 2 will review the rating), and the trials without task events, rated minor. Each has its own notebook cell.
- **Corrections:**
  - The duplicate-units finding now gives 0.048 for the top bin without the duplicates (was 0.055).
  - The question to the paper's authors now covers the near duplicates.
  - The record wrongly said 9 sessions lack a photostimulation record; it is 13.
- **Round 1 is recorded** under `verifications`. The verifier's point about the 0.06 tolerance went into a new file, `questions/gable-2026.yaml`, as a question for a reader; it would not change any outcome now.

**Not done**
- **Finding photostimulation trials in the unrecorded sessions:** I tried to detect them from the spikes and couldn't. In the sessions that do record photostimulation, those trials don't differ in population firing rate (AUC about 0.5).
- **Claims file:** not changed.
