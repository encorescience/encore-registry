Round 2 is finished: the verifier agreed with all 29 outcomes, and none changed or needs a `proposed` change. They stay at 26 blocked, 2 reproduced and 1 partially reproduced. The full clean run of the entry passed (13 min), and `entry.py check` reports 0 errors after the final edits. Apart from timings, all existing outputs match the previous run.

**Added to the notebook**
- **Fig. 3c:** I added field durations at the 50, 20, 10 and 5% edges, with and without theta, over 25 seeds.
  - At the 5% edge, the duration without theta is 3.50 s, longer than the 0.86 s with it. As the verifier said, that edge cannot show that removing theta disrupts fields.
  - The half-peak field length is still 3.01 cycles, above three in 14 of 25 seeds, so the outcome stays partial.
- **Fig. 3d:** I ran the conditions without theta over 25 seeds, for both noise structures at two amplitudes.
  - With independent noise, all 25 seeds hold at every speed.
  - With shared noise of s.d. 5 the result is borderline: at speed v, 14 of 25 seeds are above three cycles. The text now says so.

**Corrected**
- **Overstated conclusions:** I removed "the model appears to be the paper's" and limited "better supported" to fields with theta. The README now states the unexplained speed gap from Supp. Fig. 10b.
- **Noise deviations:** these now say which statements hold only for independent noise.
- **Data description:** I fixed all eight points, including the session counts (8 of 10 and six), wheel-run lengths and file names. "None in the data set" now reads "none identified".
- **Record:** round 2 is entered for all 29 claims. I also restored the two omissions from the round-1 reasons for Fig. 3c and Fig. 3d.
- **Reader questions:** the claims-file misreadings were already in `questions/wang-2014.yaml`. I expanded the Fig. 3c question with the Supp. Fig. 10c legend and the limit on the lower edges.

**Not done**
- **Supp. Fig. 10b speed gap:** it is still unexplained and is put to the paper's authors in the findings.
- **Supplementary figures:** I could not re-read them because no PDF renderer is installed, so values read by eye are still approximate.
- **Model name in the record:** `provenance` still lists `claude-opus-5-5`, but this revision ran on `claude-opus-5-6`. I left it for you to decide.
