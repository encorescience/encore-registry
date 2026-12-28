I've responded to every point in the round 1 report. No outcome changed. I re-ran the entry with `python tools/entry.py all entries/zynudheen-2026`: it passes, the notebook takes 552 s, and the checker reports 0 errors. Nothing is committed.

**Outcomes.** All 15 stay as they were, and the verifier agreed with every one. One claim, figs2-kc-basal-ring-compound, now also rests on an assumption (`assumed: true`):
- Its criterion says KC_br responds "only during the compound". KC_br, a cell type in the paper's model, also fires after the compound stimulus ends, as strongly as at its start.
- I read the criterion as "only for the compound, not for a light or an odour alone", which the Figure S2 legend supports. Read as "only while the compound is on", it fails under every seed.

The round is recorded under `verifications`. Each claim has the verifier's reason in its own words and what I changed under `response`.

**What I added to the notebook and records:**
- **Threshold from single trials** (problem 1): the claims file's variant, which the report noted was never run, is now run for the response categories, the compound responders and the unimodal contrasts. It leaves 118 to 137 of the 140 units with no response and at most 1 bimodal, so it moves further from the paper.
- **Chance responses** (problem 2): I re-ran the categories with every stimulus onset moved 0.5 s earlier, before any stimulus. The response test then makes 5 of the 140 units bimodal by chance. That explains part of the excess (31 bimodal units against the paper's 15 to 18), not all of it.
- **Bimodal unit list:** a new table shows, for each bimodal unit, which stimuli crossed the threshold and by how much. In 22 of the 31, the weaker modality's peak is at most 1.5 times the threshold.
- **Which units count as compound responders** (problem 3): every later claim now also shows units responding to either compound, beside the units responding to the compound containing their own element.
  - This changes one result. For bimodal latency (fig4b), the "either" selection gives p = 0.0030, which fails the p < 0.001 test.
  - fig4b now rests on the own-element choice too, and the notes say only 4 of 30 reading combinations pass, at p = 0.0009.
- **Kernel** (problems 6 and 7): the authors' kernel description from the data files is now printed. The kernel widths are now called nominal: the kernels are truncated, so the actual widths are about 7% narrower (26.3 ms instead of 28.3 ms). I kept the truncation because the files describe the authors' kernel with the same 141 samples. The 33 ms shift is kept and recorded, since the authors' stored rates have it too (problem 8).
- **New finding 7:** a question for the paper's authors about the model's response after the compound ends.

**One correction to the verifier.** It said the compound is faster than the odour "in every one of the 30 rows" of the odour-latency test. That holds only under the adopted crossing test; under the mean-rate test, some per-unit rows show the compound up to 4 ms slower. The response records this.

**What I did not do, and why:**
- **Kernel width by the Nawrot et al. (1999) method:** not run. That paper gives no single rule for the width, and the authors' script fixes it. The record says this replaces the claims file's reading.
- **Questions for a reader:** none added. The verifier reported no place where the claims file misreads the paper, so `questions/zynudheen-2026.yaml` was not created.
- **Figure values:** not compared. No figure page could be rendered (no PDF renderer here), so I could not read the KC_br trace in Figure S2.
