I've revised the attempt for the round-2 report. No outcome changed and nothing needed a `proposed` entry. The entry was re-run with `python tools/entry.py all entries/rizza-2021`: no check errors, the notebook passes in 3.1 min, and the numbers are the same as before the edits.

**Outcomes:** all 25 stay as verified. The verifier agreed with every outcome.

**Corrections**
- **fig4:** a new cell now prints the 200 Hz floor under base (b) for each train, with and without Subject06's 200 Hz train. It shows the floor under base (b) rests on that one train in both windows, not only under w1. That train's first EPSC is about as large as the noise (5.6 pA against a noise SD of 5.6 under w2). Without it, the w2 mean drops to 0.33 and the floor fails. Facilitation (maximum 1.28) and depression still hold, so the outcome stays partially reproduced. The conclusion and record now say:
  - the data do not show the floor;
  - Subject06's 200 Hz train is listed among the trains whose first EPSC is at noise level;
  - the late-response point applies only to Subject06, Subject14 and Subject15 (Subject08 responds in 3.54 ms);
  - under the 3 SD variant, base (a) gives not reproduced and base (b) gives partially reproduced.

  The round-1 reply now says the 25 to 60 pA EPSCs are Subject06's 100 Hz train only.
- **spike-shape:** the notes and README now say the -20 mV rule misses 1 or 2 of about 2256 spikes, not none.
- **passive-properties:** the 30 ms charge variant is now called not a valid measurement, because it gives negative capacitances in two cells.
- **README:** the run time now reads about three minutes, and `entry.yaml` gives 3.

**Added**
- `assumed: true` on spontaneous-firing and fig2b-isi-peak. The deviations and conclusions state as an assumption that the 9 firing cells are the paper's 9.
- A new finding at the end of the list asks the paper's authors which cells they used, so the existing finding numbers are unchanged.
- The round-2 entry under `verifications`, with all 25 claims, and the verifier's view of finding 1 under that round's `findings`.

**Not done, and why**
- **Finding 1 (Subject13) stays `major`.** The verifier would rate it `minor` as a wrong unit label. I kept `major` and recorded why: the values are not mV either, and nothing in the file or the descriptor gives the factor to convert them, which the protocol rates major. The finding is not `critical`, so this rating does not change how the site shows it.
- **I deleted `questions/rizza-2021.yaml`.** Its only question was the fig6b point, which the verifier withdrew after reading the Fig. 6 legend ("mean ± SEM (n = 4)"). The fig6b notes now cite that legend. The deletion is in the working tree only; restore the file if the registry wants such a question kept and marked withdrawn.
