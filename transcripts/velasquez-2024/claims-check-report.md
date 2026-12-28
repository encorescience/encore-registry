**Checker:** `claims/velasquez-2024.yaml: 21 claims, 21 quotes, 24 statistical values, 0 problems`

**Ready:** yes. The file is marked `ready: true`, and nothing was committed. The statements, sources, quotes, statistics, expected values and tolerances match the paper, and every main finding has a claim. My changes are to criteria and the opening comment.

## Changes, by claim
- **`n100-mean-amplitude-simon`, `n450-mean-amplitude-simon`, `n100-difference-direction`, `p200-p300-mean-amplitude`:** I removed the reading with 22 participants. The supplement's group means show that nobody is missing from the Simon mean amplitudes. That reading stays for peak, latency, slope and area.
- **`n450-mean-amplitude-stroop`, `p200-p300-mean-amplitude`:** these are now judged after Benjamini-Hochberg correction, which gives the q values the paper prints for mean amplitude. Holm is shown beside it.
- **`n100-peak-amplitude-stroop`:** the difference between the two condition peaks no longer decides the outcome. The Methods take peaks on the difference wave, and the supplement's numbers disagree with that reading.
- **`n450-latency-simon-pz` and the other claims on difference-wave peaks:** these now warn that the printed latency SDs are too large for the stated windows. The file had said this only of single-condition waves.
- **`condition-waves-no-group-difference`:**
  - I added the Methods sentence on congruence, with a two-way ANOVA as a variant.
  - The supplement's own means and SDs give two Stroop differences at Fz that survive correction (N100 latency and P200 area). This contradicts the paper's claim of no difference.
- **`f7-f8-no-interactions`:** I added a second uncorrected p of 0.01 in the supplement, for Stroop N450 mean amplitude.
- **Opening comment:**
  - More inconsistencies in the paper are recorded, including a Simon t of -3.38 that does not give the printed p < 0.001.
  - The notes on correction and on missing peaks are also revised.

## Still open
- The peak windows actually used are not stated. The Methods' windows are the test.
- The correction behind the q values for peak amplitude and latency could not be recovered. It could decide `other-peak-amplitudes`: from the supplement's figures, the Simon N100 at Cz and Pz passes 0.05 under Benjamini-Hochberg but not under Holm.
- The paper does not fix the slope start, area sign, peak rule, preprocessing details, placement of participants at exactly 2 years, or the Gold-MSI test. The criteria give readings or state assumptions.
- Section 4.4 reports an association between years of training and the Simon effect without a test. It is read as `simon-effect-group`.
- No PDF was supplied, so no figure was checked.
