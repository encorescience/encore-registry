**Verifier report, round 2: sicardi-2026-01**

Cell numbers are 0-based indices into `reproduce_sicardi_2026.ipynb`, counting markdown cells. Counts come from the claims file and the attempt record: 34 claims, 12 tested and 22 blocked (`data_missing`).

The main problem is that the ICA outputs in the re-executed notebook do not match the text written about them. Cells 48–50 and 54–56 give different components, seed counts and dual-regression results from those in the conclusions, the Summary and the record. The record's fix for this (float64 on one BLAS thread) did not make the ICA reproducible across machines. The FC numbers all match.

### 1. Outcomes and assumptions

- **fmri-dataset-link, partially_reproduced: agree.** Cells 3, 7 and 9 show 12 mice (7 F, 5 M), each with 2 runs × 400 frames at TR 1.5 s. Table S5 in the paper does list 6 F and 6 M for fMRI, as the notes say.
- **atlas-24-nuclei, partially_reproduced: I now accept it.** The criterion asks for 24 nuclei with separate left and right labels, and cell 18 shows 20 of the 24 with both plus the extra ZI.
  - Claims-file issue, reported and not corrected: the claim takes "left and right labelled apart" to cover midline structures (ME, MnPO, SuM, VOLT). The paper cannot mean that.
- **fig8b-excluded-nuclei, partially_reproduced: agree.** Cell 21 shows 5 of the 6 excluded nuclei below 6 voxels, and 4 of the 18 retained nuclei also below 6.
- **fc-no-sex-difference, reproduced: agree, with little power.** Cell 26: smallest BH p 0.675; the floor of 264 pairs is shown, and 12 reach it.
- **fig8cd-significant-connections, reproduced: agree, under reading (b) only.** Cell 30: 59 of 153 (8c) and 120 of 2556 (8d) under (b); reading (a) gives 0 for 8d; the t-test variant gives 42 and 13.
- **fc-arh-vmh, reproduced: agree on the deposited placement.** Cell 34. The atlas-shift variant makes it not significant (cell 44), and the notes say so.
- **fc-subiculum-mpoa and fc-lha-dmh, not_reproduced: agree.** Cells 36 and 38.
- **fli-no-lateralization, reproduced: agree, with little power.** Cell 41.
- **figs3-known-networks, partially_reproduced: agree on the main seed.** Cell 48 finds 3 of 4 networks. But cell 50 shows **all four** other seeds finding 4 of 4, so the outcome depends more on the seed than the record says.
- **fig8a-novel-hypothalamic-components, reproduced: agree.** Cell 49 has 10 qualifying components, and the rule is weak.
- **ica-no-sex-difference, not_reproduced: agree.** The outputs support it more strongly than the notes do (see section 2).
- **The 22 blocked claims: agree.**

On the assumptions (`assumed: true`):
- **All stated and reasonable:**
  - FD computed from the rigid parameters
  - CSF mask from the DSURQE ventricles
  - HypoAtlas labels replacing DSURQE labels where both are set
  - z maps scaled by spatial SD, and a 3-class GMM standing for Melodic's mixture model
  - reading (b) for 8c/8d, which the claims file allows
- **Not supported by the outputs:** the statement that float64 on one BLAS thread makes the ICA stable (cell 46, ICA deviations, README). This re-execution gives different components from the author's run.

### 2. Sentences the printed outputs do not support

**Cell 51 (fig8a result), and the same text in the fig8a notes:**
- "eight components have suprathreshold voxels in both the LPO and the basal forebrain": cell 49 lists 10, [0, 2, 11, 12, 15, 17, 18, 20, 22, 28].
- "the four network components (8, 12, 13, 14, 18, 20, 22, 26)": cell 48 names them 7, 13 and 26.
- "component 18: 243 of its 1405 voxels in the basal forebrain and 9 in the LPO, with the piriform cortex, amygdala and olfactory tubercle": in cell 49 component 18 has LPO 4 and BF 1 of 881 voxels. The component described is component 0 (LPO 8, BF 229 of 1406).
- "4.7 of 30 expected" and "the 8 found": cell 49 prints 4.8, and 10 were found. The notes also give "27.3", where cell 49 prints 27.2.

**Cell 52 (figs3 result), and the same text in the figs3 notes:**
- "default mode, component 16; hippocampus, 11; lateral cortex, 0": cell 48 gives 7, 13 and 26 under (a), and 7, 8 and 26 under (b).
- "With the other four seeds the count under (a) is 3, 3, 4 and 3, so one seed of five finds all four": cell 50 prints 4, 4, 4 and 4.
- The notes' "component 16 with 575 of 1109": cell 48 shows component 7 with 579 of 1092.
- The notes' "names 24 of 30 components after the lateral cortex": cell 48 shows 23.
- The notes' "median 2.8%": cell 47 prints 0.027.

**Cell 57 (ica-no-sex-difference result), the ica notes, Summary row (cell 60), finding 6 item (5), and the ica response in the verification record:**
- "one component-direction ... (component 4, male > female, p 0.023)": cell 55 shows two, component 5 M>F (p 0.0013) and component 14 M>F (p 0.0063).
- "the voxelwise variant finds one other (component 29, F>M, p 0.025)": cell 55's voxelwise test finds the same two components, 5 and 14.
- "1, 1, 3 and 2 component-directions pass": cell 56 prints 2, 2, 2 and 2.
- "Corrected over all 60 ... the smallest p is 0.756": cell 55 prints **0.008, with 1 below 0.05**.
- "weak evidence ... at chance level" and the Summary's "1 of 60 tests, at chance level": both are contradicted. In this run one component-direction survives correction across all 60.
- Finding 6's "1 of 60 component-directions passes here; corrected across all 60, none does": cell 55 shows 2 passing within components and 1 across all 60.

**Cell 46, README and Summary:** the statement that float64 on one BLAS thread was the fix is undercut by this re-run. The Summary's "this one names three" happens to still hold for the main seed (cell 48).

**Cell 16:** "The contrast measure cannot tell an offset of this size from the shape of the ventricles at this resolution". No output shows this.

**Trivial mismatches:**
- "2 of 9600 frames" in the Summary and the fc notes: cell 13 says 2 of 9576.
- README "about 43 minutes": cell 59 prints 46.2 min.

**Everything else checks out.** The other FC conclusions, the fmri/atlas/fig8b text, the README table and the other record notes match the outputs.

**My round-1 reasons are stated faithfully in my own words.** The fig8cd reason correctly folds in my point B6.

### 3. Round-1 points

**Resolved:**
- B1: z-offset profile, figure and shift variant added. Only fc-arh-vmh changes, and that is recorded.
- B2, B6, B7, B8, B9 and B10.
- B5: chance level computed, though the number quoted in the text differs from the output.

**Remaining, bearing on a conclusion:**
- **B3, B4 and the new non-determinism (bears on figs3, fig8a and ica-no-sex-difference).** The ICA substitute still gives different results on different machines. The three ICA conclusions, the notes, the finding 6 question (5) and the verification responses describe a run that is not the one deposited. They need rewriting from these outputs, or the ICA needs making deterministic.
  - With these outputs, ica-no-sex-difference is no longer "at chance level": a difference survives correction across all 60 component-directions, though this is on a Python substitute with 5 vs 7 mice.
  - figs3 reaches 4 of 4 networks under 4 of the 5 seeds.
- **fc-arh-vmh (bears on the outcome).** The reproduced outcome depends on the atlas placement. This is disclosed. The README row "Reproduced" carries no caveat, though the Summary does.
- **Section C, still open:** no TFCE comparison against FSL randomise, no Melodic maps, and the sex of female51 and female52 cannot be checked.

### 4. Critical findings

**No finding in the attempt record is rated `critical`.** None should be:
- Finding 1 (subject count, `major`): cell 9 shows 12 mice, 7 F and 5 M. The gap is evident from the files and changes the sex analyses, so `major` is the right rating.
- Findings 2–4 (`minor`) are rated appropriately.
- Finding 2 cites `sanity`; cell 7 shows the 24 motion-table columns, as stated.
