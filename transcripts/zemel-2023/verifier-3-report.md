**Verifier report, round 3: Zemel et al. 2023 (doi:10.7554/elife.81992), Dryad 1zcrjdfvs v245933**

The attempt record (`zemel-2023-01.yaml`) proposes a change of outcome for two claims: figs1e-spine-density-profile and genomics-kcnc1l-paralog. No other claim has a `proposed` entry. Cell numbers are indices in the re-executed notebook `reproduce_zemel_2023.ipynb`.

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| figs1e-spine-density-profile | not_reproduced | Yes | — | See (1) |
| genomics-kcnc1l-paralog | partially_reproduced | Yes | — | See (2) |

**(1) figs1e-spine-density-profile, not_reproduced: I agree.**

- **The numbers come from the data.** Cell 37 reads sheet Fig1-SuppFig.1E. It splits the rows into runs where distance keeps increasing (`zemel.py:293`), averages density over all points in each 10 µm bin (`zemel.py:305`) and finds local maxima (`zemel.py:322`). That function counts a run of equal values once and only when it is higher on both sides, which is the round-1 fix.
- **The printed profile backs every maximum the proposal names:**
  - RA: the main peak is 0.452 at 70 µm. The 120 µm bin (0.258) is higher than the bins on either side, 0.252 at 110 µm and 0.243 at 130 µm. It is above half the main peak (0.226).
  - AId: the main peak is 0.805 at 50 µm, so half is 0.4025. The 90 µm bin (0.682) is higher than 0.670 at 80 µm and 0.548 at 100 µm. The 110 µm bin (0.599) is higher than 0.548 at 100 µm and 0.592 at 120 µm.
  - Averaging each run first and then across runs also leaves AId 0.675 at 90 µm and 0.537 at 120 µm.
  - None of this depends on the RA 50 µm bin, which beats its neighbour by only 0.00005.
- **The bin width was not chosen to get this result.** The 10 µm bin is the one the claims file names. The two readings that would pass, 20 µm bins (reading 3) and a 10% prominence rule (reading 4), depart from the criterion and are shown only as variants.
- **The criterion is applied as written.** The claims file (line 192) says "a second local maximum higher than half the main one makes it not reproduced" and defines no partial outcome. The rise near the soma and the fall at the distal end do hold.
- **A note on the claims file, reported, not corrected.** The criterion admits that its half-height threshold was "chosen here, since the paper defines unimodal by eye only". The second maxima that fail it are small. The RA bump at 120 µm is 0.006 to 0.015 above its neighbours. A reader judging Figure 1, figure supplement 1E by eye could well call these profiles unimodal. The outcome follows from how strict the claims file's rule is, more than from any clear difference from the paper.
- **A limit of the data.** The sheet has no branch column, so the profile averages over points, not over branches as the legend describes. The 59 RA and 53 AId runs stand in for the legend's 96 and 95 branches. This does not change the outcome under the criterion.

**(2) genomics-kcnc1l-paralog, partially_reproduced: I agree.**

- **The presence half is supported (cells 130 and 131):**
  - The three named loci are reciprocal best matches of each other, with scores 2098 to 2188.
  - Each one's best human match is KCNC1 (868 to 880, against 820 to 832 for KCNC3).
  - Each is 39.0 to 40.1% identical to its own species' KCNC1.
  - 8 of the legend's other 12 loci have a RefSeq protein. All 8 align best with a KCNC1L protein (2120 to 2290), well above any other Kv3 protein (at most 892). The chicken, mallard and hoatzin loci have no RefSeq protein, and the swan goose record is discontinued.
- **The anole support is weak.** The best anole score is 1006 to 1034, against a second best of 963 to 987. The notebook states this.
- **The absence half is not tested.**
  - The search in `zemel.py:406` returns only genes whose names NCBI gives as "potassium … subfamily C". It cannot show that a gene is missing from a genome. Cell 129 itself says that the legend's unannotated chicken and mallard loci would not be found by this search.
  - The paper bases absence on synteny and on looking only at songbird genome regions with no sequence gaps (Figure 7, figure supplement 1B legend; Methods, Comparative genomics). The attempt repeats neither check.
  - The six species where absence is checked were picked by the attempt.
- **No numbers were steered toward the result.** The outcome reflects a test that only partly matches what the claim says.
- **A note on the claims file, reported, not corrected.** Its criterion is "Not testable on the dataset" (`data: elsewhere`), so no rule decides between outcomes. partially_reproduced is a judgment, and the right one for "present … but absent" when only the "present" part was tested. The `assumed: true` flag should stay, because the alignment method and the choice of species are assumptions.
