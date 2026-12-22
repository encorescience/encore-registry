Round 1 is answered and recorded. One outcome changed, and I re-ran the entry twice with `tools/entry.py all`: both runs passed, gave the same numbers, and the checks show 0 errors. Nothing is committed.

**Outcome changed**
- **figs3-known-networks: reproduced → partially_reproduced.** The ICA gave different components with the same seed on different machines. My first run found all 4 networks; the run the verifier saw found 3. I made the ICA more stable (64-bit numbers, a single BLAS thread). Now the main seed finds 3 of 4 (no hypothalamic component), and the other four seeds find 3, 3, 4 and 3. That matches the verifier, and the notes say how unstable the ICA is.

**Outcomes kept, with the new numbers**
- **ica-no-sex-difference** stays not_reproduced: 1 of 60 tests now passes (p 0.023). The notebook now gives the chance level: about 3 would pass by chance, and at least one with probability 0.95. Corrected across all 60, the smallest p is 0.756.
- **fig8a-novel-hypothalamic-components** stays reproduced, with 8 components meeting the rule. The notebook now computes how often chance meets it: 0.91 per component for randomly placed voxels, 0.16 for a randomly moved map.
- **atlas-24-nuclei** stays partially_reproduced; I disagree with the verifier and recorded why. The criterion asks for 24 nuclei with separate left and right labels, and 4 have a single midline label.

**What I added in reply to the report**
- **Atlas alignment (B1):** the CSF contrast, checked in 40 µm steps, peaks with the atlas 0.20 mm lower on z, on a broad plateau. There is now a figure of the atlas edges on the mean EPI, and a variant with every label moved one voxel lower. That move pushes parts of the ARH, ME, PMv and PMd outside the voxels that hold data in every run, so the placement as deposited stays the main analysis.
  - With the atlas moved, ARH-VMH is no longer significant (BH p 0.022 and 0.059). The fc-arh-vmh outcome is kept, but its notes say it does not hold up to a one-voxel offset.
  - Every other outcome is the same under the moved atlas.
- **Statistical power:**
  - With 5 males and 7 females, the smallest possible Mann-Whitney p is 0.0025. Correction over 5214 pairs could only find a difference if 264 pairs reached that value; 12 do. This is now stated for the sex-difference claims.
  - The fLi index is unstable: 11 of 180 values exceed 5. Also stated.
- **Fig 8d:** the notes now say that 8d rests on the "compare with zeros" Mann-Whitney reading, which is not a valid one-group test. A one-sample t test, added as a variant, still finds 13 significant pairs.
- **Other outputs asked for:**
  - a table of every Table 1 region and CSF label with the DSURQE label it matched and its voxel counts;
  - the distribution of the ICA map values;
  - a note that the sex of female51 and female52 can't be checked from the files.
- **Reader questions:** I created `questions/sicardi-2026.yaml` with the verifier's two claims-file issues: the per-component correction in the ICA sex test, and the one-voxel rule in fig8a.
- **Record:** the round is under `verifications` with all 34 claims. I updated the notes and deviations to the new numbers and corrected finding 6 (from 4 of 60 tests passing to 1 of 60). No finding is rated critical, so there was no severity to review.
- **Environment:** I added `matplotlib` to the requirements for the figure and re-locked them. The runtime is now 43 minutes.

**Not done**
- I did not compare the TFCE against FSL randomise or produce Melodic's own maps. FSL can't be installed in the entry's pip-locked environment.
- I checked the hand-typed Table 1 list against Table 1's region names, but not entry by entry against its numbers 101 to 243.
