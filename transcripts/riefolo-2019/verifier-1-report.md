## A. Outcomes

There are 40 claims in the claims file. The notebooks test 6 and treat 34 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig3a-ipx-response | reproduced | The rule holds for the 130 pooled cells (peak 1.212 ± 0.010, bound 1.017). It also holds for each recording alone and under both F0 readings (cell 23). |
| fig3a-ipx-light-no-effect | blocked, metadata_insufficient | Only the 70-cell recording reaches the light periods, and nothing shown says whether or when it was lit. It falls where published Fig. 3a rises. At the figure's light times it fails all four readings: the 365 nm mean is 0.044 to 0.056 below the prior level, against an SEM of 0.008 (cell 25). That would be not_reproduced if the times were confirmed. See B2. |
| fig3bc-trans-pai-activates | reproduced | The rule holds at 30 pM (1.075 against 1.051) and 10 pM (1.116 against 1.030) (cell 27). The evidence is thin: exp_5 (5 of the 8 cells at 30 pM) fails alone, and the 10 pM cells are the paper's 7 example traces. |
| fig3bcd-uv-reduces | reproduced | The authors' per-experiment amplitudes fall from 0.046 to 0.007 at 10 pM (5 of 5 experiments) and from 0.038 to 0.013 at 30 pM (6 of 6 pairs) (cell 29). This checks their summary values, not a recomputation from traces. See B3. |
| fig3bc-blue-restores | reproduced | P, M and T are all larger under 460 nm at both doses. Peak minus SEM exceeds the 365 nm mean (1.098 against 1.046, and 1.080 against 1.011) (cell 32). |
| fig3c-diverse-time-courses | reproduced | All three types appear under all 12 threshold pairs (cell 34), and the plotted traces agree by eye. The step type rests mainly on cell18. |
| picomolar-potency | reproduced | Both claims it depends on hold. At 30 pM the peaks are 1.212 (IPX) and 1.132 (PAI) (cell 36). |
| figs5-1-docking-pose | blocked, methods_underspecified | The paper does not give the rotamers, and the criterion calls the receptor model open. The poses shown are mislabelled (B1), so they support neither side. |
| tables1-docking-affinity | blocked, methods_underspecified | Same open receptor model. In the two models docked, all four means (-8.69 to -9.87) are out of tolerance (docking cell 10). |
| The other 31 claims (listed below) | blocked, data_missing | The archive has three files: the workbook, `DataDescriptor.pdf` and a licence. The workbook's data sheets cover Fig. 3a to 3d only. |

The 31 data_missing claims are:
- **Chemistry:** scheme1-photobromination-yield, figs2-1a-absorption-peaks, figs2-2-pai-photoconversion, fig2c-no-photofatigue, figs2-3-thermal-stability, figs2-1d-nai-refractory
- **Calcium controls:** figs4-1a-light-alone-no-response, figs4-2a-3pm-no-response, figs4-2b-cis-half-at-10pm, figs4-2c-cis-tenfold-at-30pm, si43-m2-over-m1
- **Rats:** fig4-dose-dependent-effects, fig4-low-doses-similar, fig4-pr-longer-trans, fig4-hr-lower-trans, fig4-trans-deaths, rat-no-photoswitching, figs6-1-atropine-reverses
- **Tadpoles:** figs7-2-control-rate-constant, fig5-trans-reduces-rate, fig5-cis-recovers-rate, fig5-cis-below-control, fig5e-reversible-cycles, fig5e-dim-light-onset, figs7-1-red-light-keeps-cis, fig5e-dark-stable, figs7-3-variability-score
- **Two-photon:** fig6-2p-alone-no-response, fig6c-cis-equals-control, fig6c-2p-activates-pai, fig6c-2p-near-ipx

Parts of these that could be explored, without unblocking any claim:
- **si43-m2-over-m1:** the Fig. 3D sheet has an IPX row, so M2 amplitude over IPX could be computed. There is no M1 column.
- **figs4-2b and figs4-2c:** trans-PAI traces exist for 7 and 8 cells, but there are no directly applied cis-PAI traces.

## B. Problems

1. **[affects a conclusion] `docking.pose_xyz` puts coordinates on the wrong atoms.**
   - **Cause:** Meeko's `REMARK SMILES IDX` numbers follow the SMILES that Meeko writes, which starts at the iperoxo end. The function treats them as the input molecule's atom order.
   - **Test:** I passed each ligand's own PDBQT through the function under Meeko 0.6.1, 0.7.1 and 0.9.0. All 46 heavy atoms were wrong, by up to 20 Å. The "iperoxo" centre fell 0.8 to 0.9 Å from the true phthalimide, and the reverse. Using Meeko's SMILES order fixed it to within 0.2 Å.
   - **Effect:** the labels in docking cell 8 are in effect swapped. The best trans poses put the phthalimide in the orthosteric site, contrary to the paper. Two of three cis runs in m-30/t80/m-85 do the same, as the paper says, though that model's best cis run is still "neither".
   - **Scope:** any statement that trans agrees with the paper and cis does not must be withdrawn. Affinities are unaffected, and my blocked outcome stands.

2. **[affects a conclusion] The search for light times is incomplete (cells 10 and 11).** The heading says no sheet gives drug or light times, but the code searches only Fig. 3A to 3C. The `Overview` sheet's text is never printed. `DataDescriptor.pdf` is in the archive and never mentioned. The code also drops any text starting with "cell". Either source could settle fig3a-ipx-light-no-effect.

3. **[affects a conclusion] The 30 pM traces disagree with fig3bcd-uv-reduces under reading M (cell 29).**
   - The claims file calls M over experiments the best supported reading. Over the 8 cells, M rises under 365 nm from 0.029 to 0.046, driven by the 3 exp_2 cells. P and T fall.
   - M also climbs from 0.017 to 0.077 across the UV period, so recovery starts before the 460 nm light.
   - The Fig. 3D sheet does not state its measure, so the best supported reading cannot be confirmed. My outcome holds, but this must be reported with it.

4. **[does not affect a conclusion] The docking has no positive control and shows poor convergence.** Iperoxo is not redocked. Affinity differs by up to 0.97 kcal/mol between seeds, and the site found differs too (docking cell 8).

5. **[does not affect a conclusion] The docked receptor models are a narrow choice.**
   - Four Lovell mean rotamers are used where the SI names UCSF Chimera's rotamer libraries.
   - The 2.3 Å clash limit was loosened because no turned rotamer passes 2.6 Å. Both docked models have a 2.34 Å contact, so they are strained.
   - Only 2 of the 12 combinations that pass were docked. Requiring all three tyrosines to turn is a fair reading of SI 5.2.

6. **[does not affect a conclusion] The first IPX recording is not from untreated cells.** Seven of its 70 cells are the 10 pM PAI cells, recorded 26.4 min after that recording began (cell 9). The field had probably already received PAI and light. The notebook reports the duplicate but not this consequence. The second recording passes alone (1.157 against 1.023).

7. **[does not affect a conclusion] The Fig. 3B sheet is not compared with published Fig. 3b.** By eye the published peaks are both about 1.12. The notebook gives 1.132 before light and 1.167 under 460 nm. The sheet's MEAN and SEM columns are never checked, although those of Fig. 3A are.

8. **[does not affect a conclusion] `classify` departs from the criterion in two ways.** Under 460 nm it compares with the last minute of UV instead of the baseline. It also has no test for a sharp rise: in my synthetic test a slow drift of 0.02 per min was called "step" in 291 of 300 traces. Cell18 is a real step by eye.

**Checks that passed:**
- Period frames, F0, P/M/T and the response rule behave as described. The rule gave about 1% false positives on noise.
- The Fig. 3D means recompute, and tyrosine rotamer angles are set correctly.
- The PAI formula matches the SI, and the workbook's md5 and size match the archive.
- Fig. 3c's scale bar gives the stated light times.
- Every quote in the claims file is in the paper. I found no misreading in the claims I checked against it.

## C. What I could not check

- **Light times:** I did not open the workbook or `DataDescriptor.pdf`, as instructed. Printing all text in `Overview` and the descriptor's protocol section would settle B2.
- **EBRAINS metadata:** the knowledge graph search API timed out on every try. I used the file listing and the DataCite record. DataCite describes only one-photon imaging in HEK cells.
- **Corrected docking poses:** the notebook prints no coordinates or package versions, and I did not rerun Vina. Its Python 3.12 kernel fits the affected Meeko 0.7.1 or later, but 0.5.0 did not run here. The Meeko version, a round-trip check of `pose_xyz` and the pose PDBQTs would settle it.
- **Fig. 3D amplitudes:** the measure and cells per experiment are not given. The IPX row's values and the sheet's formulas for the amplitudes, if any, would help.
- **Fig. 3B average:** printing the sheet's MEAN column beside the 8-cell mean would explain B7.
- **Protocol documents:** `docs/protocol.md` and `docs/archives/` were not in my materials, so I worked from the task text.
