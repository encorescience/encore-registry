**Checker:** `claims/settell-2021.yaml: 22 claims, 20 quotes, 0 statistical values, 0 problems` (21 claims before my changes).

I checked the file against the full text. I also read Table 1 and Figures 1 to 7 as images from PubMed Central, because the text lacks them. All volunteer responses, averages, SDs, best locations and distances in the file match. No expected value, tolerance or existing claim id changed.

**Changes**
- **Header:** the legends' "wire fiducial two" is now identified as the cuff site. The Methods number the nodose ganglion 2 and the cuff site 3.
- **`fig567-bimodal-confirmed-histology` (new):** histology confirming the two groupings in all three cadavers is a main finding, but only one representative subject had a claim.
- **`fig1ij-3d-reconstruction`:**
  - Removed the "Live Subject 1" reading. The panels show the superior cervical ganglion, and live scans started below it.
  - Added the Figure 1J finding and a rule for partial results.
- **`trace-afferents-to-cuff`:** the quote now includes the words on the cuff region.
- **`fig2-nodose-hypoeechoic`:** the grey-level measure is not in the paper, so it may only be shown beside the judgement by eye.
- **`fig3-live-cadaver-fascicles`:** the Discussion passage is now cited by section.
- **`resolution-independent-of-state`:** the statement now says fascicles were clearly identifiable in both states.
- **`fig4a-sln-visible`, `fig4b-rln-visible`:** added that both branches are smaller in diameter than the vagus nerve. In `fig4b`, removed the unsupported remark that the muscle insertion was found by dissection.
- **`table1-average-subjects-1-2`:** noted that printed values are cut to the whole minute, not rounded.
- **`fig56-average-in-sensory-region`:** the criterion now says how "opposite the motor efferent grouping" is judged.
- **`fig7-undissected-tissue`:** the statement now follows the paper (tissue makes placement "problematic", not "covers" 10:15). The criterion asks for less tissue near 7 o'clock, not none.

**Still open**
- Figure 1 names Cadaver Subject 1, but panels B, G and H look like Subject 2, so that claim examines both.
- The paper gives no rule for a successful placement, for being in the sensory region, or for clustering. The readings in those criteria come from the figures.
- The supplementary videos were not supplied, so any volunteer instructions given only there are unknown.
- Only the abstract says fascicles could not be matched one to one with histology, so that has no claim.

**Ready:** yes, `ready: true` is recorded under `checks`. Nothing was committed or pushed.
