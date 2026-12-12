I've finished the round-1 revision. The entry re-ran cleanly with `python tools/entry.py all entries/inagaki-2022` (0 check errors, 15 minutes, 3.6 GB peak memory), and every conclusion matches the new outputs. Nothing is committed.

**Outcomes changed** (of 57 claims, 32 are now tested: 18 reproduced, 3 partially reproduced, 11 not reproduced, 25 blocked)
- fig1-selective-neurons: partially_reproduced → not_reproduced. I accepted the verifier's reason. The 2 spikes/s exclusion, the only reading where a fraction matches, leaves 2852 cells and cannot give the paper's pool of 5136. The dandiset holds 4873 putative pyramidal ALM units against 5136, and the notebook now says so.
- fig2-silenced-cell-depth: not_reproduced → partially_reproduced. Depth is within tolerance, the count is not. The notes say the depth tolerance does not discriminate (all pyramidal cells pass it too).
- fig6e-no-lick-and-omitted: not_reproduced → partially_reproduced. The omitted-trial part holds; the "much attenuated without lick" part does not.
- fig5a-fast-go-responses: blocked → reproduced, seed-sensitive. It holds under latency reading (a) only, and NLL and MGB each rest on 5 cells.
- figs5d-ppn-fast-fraction: blocked → not_reproduced. 8.4% (reading a) and 6.1% (b) of PPN/MRN cells are fast go-up cells, against 4.5%.
- fig2g: still reproduced, now marked seed-sensitive. At seed +2000 the lick-left D_go p is 0.018.
- fig7c-ppn: assumption flag removed, because the criterion itself names all midbrain units.
- fig7e: seed-sensitive flag removed. Under the adopted 0.6 s window no seed reaches p < 0.05; the 1.5 s window is now labelled as my own variant.

**Kept, with the disagreement recorded**
- **fig1f and figs1i:** still not reproduced with the 10 ms filter. The criterion takes it through the claims file's opening comment, and the paper's 5 ms filter does worse (25.9%). The new table crosses all four smoothings with every reading and prints time courses. The verifier's misreading report is added to `questions/inagaki-2022.yaml` for a reader.
- **fig6b:** still reproduced, seed-sensitive. With the paper's 1000 iterations the claim's seed gives 0 of 1000. The 10,000-iteration run the verifier asked for gives p = 0.0016 at the claim's seed and 0.0008 to 0.0020 over five seeds, so p sits right at the 0.001 threshold.

**Added or corrected**
- **New link claim, `ccf-coordinates-link`:** partially reproduced. I added it to the claims file, and fig5a and figs5d now depend on it, marked `data: with_labels`. Read as Allen CCFv3 micrometres, the midbrain coordinates land in the targeted structures (2124 of 2126 inside the brain). The NLL count fails: 5 cells against the paper's 23.
- **Allen atlas as an outside input:** the CCFv3 2017 annotation volume and ontology are listed under `inputs`. They come from a "current-release" URL, so the helper pins them by SHA-256 and stops if either file changes.
- **Two new findings:**
  - 316 midbrain units have no coordinates (rated major).
  - A question for the paper's authors on the latency method. As described, the ALM 1%-of-cells latency comes out at 12 to 13 ms against the paper's 25 ms, and 0.55 to 0.8% of simulated unchanged cells count as fast responders.
- **Outputs the verifier asked for:**
  - the full trial-table columns
  - the code-9 trials by Go cue delay, with outcomes
  - synthetic tests of the latency functions
  - the PPN/MRN-only variant of fig7c (still not reproduced)
  - the ALM part of fig3b and the per-area part of fig5f, both claims still blocked
  - fig2g under five seeds for every reading
- **fig7d:** added session-median trajectories, CD_response/D_go cosines and two variants. The negative control CD_response change is in the data (−0.14 on correct trials, −0.05 with CD_response orthogonal to D_go). It is not an artefact of the analysis, so the outcome stands.
- **fig6e:** CD_response is no longer compared signed against unsigned trials.
- **Records:** round 1 is recorded under `verifications` for all 57 claims, and the README and the notebook's header and summary are updated.

**Not done**
- fig5g stays blocked: no trial column records which tone was played, so the different-tone trials cannot be identified.
- fig3b and fig5f stay blocked: they need thalamus and SNr units that are not available.
- The round-2 review of critical findings does not apply to this round.
