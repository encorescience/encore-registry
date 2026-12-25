**A. Outcome per claim** (27 claims in `aimon-2019.yaml`)

| Claim | My outcome | Reason |
|---|---|---|
| s2-psf-resolution | reproduced | Cell 25: the S1 Data bead widths fall inside the widened ranges for both objectives and both axes, and width rises with distance (ρ 0.92–0.99). I re-parsed the xlsx and the values match. These are the paper's own numbers, not CRCNS data (`data: elsewhere`). |
| methods-photobleaching | blocked (too_large), but partly testable | Cell 31 estimates 64 min for 215 GB, against a 60-min limit; the whole notebook took 11.1 min. The ArcLight half (6 files, about 32 GB, about 10 min at the measured 56 MB/s) and the 20x GCaMP6 reading both fit in time and were not run (problem 3). |
| fig2c-stimulus-regions | blocked (metadata_insufficient) | Cell 14: there are only fly landmarks and a background tif, with a different number of z-layers (34–37 against 9–11) and no transform or region masks. GOL8/TemplateAlignment.tar.gz was not opened (problem 4). |
| s9-calcium-voltage-similar | blocked (metadata_insufficient) | Depends on fig2c. |
| fig2a-walk-global-increase | blocked (metadata_insufficient) | Needs the 12 region averages. The variant without regions (cell 35) gives global walk minus rest positive in 4 of 5 flies (GSB7 −0.006). That is not the criterion. |
| walk-global-r2 | reproduced | Cell 32: reading (a), the annotated walk column, gives mean R² 0.379 (SD 0.207, N = 5). Reading (c), the sum of the ball columns, gives 0.373 (SD 0.193, N = 6). Both are within 0.37 ± 0.19. |
| norpa-walk-increase | blocked (data_missing) | Confirmed: no norpA fly in Renaming_notes or anywhere in the bucket listing. |
| groom-local-activation | blocked (metadata_insufficient) | Needs the small-region masks. |
| cha-walk-r2 | blocked (data_missing) | Confirmed: there is no Cha-Gal4-only behaving fly. Cha+GMR57C10 appears only in the odor/light flies (GOL1, 6, 7). |
| th-walk-locked | blocked (data_missing) | Confirmed in the listing: TGSB1/2 hold only raw and preprocessed volumes, plus a CombinedStacks movie each. |
| thddc-background-activity | blocked (data_missing / metadata_insufficient) | The comparison needs the TH flies, and walk minus rest needs regions. TDGSB1/2 have ball-only behaviour, so their R² was computable but would not decide the claim. |
| fig2b-turning-antisymmetric | blocked (metadata_insufficient) | Needs small regions per hemisphere. |
| fig4-components-match-anatomy | blocked (metadata_insufficient) | Region sorting needs masks. The visual part of the criterion could have been attempted on the deposited maps. |
| s14-stimulus-components | blocked (metadata_insufficient) | Main-region assignment needs masks. |
| s14c-pn-components | blocked (metadata_insufficient) | Same reason. |
| s17-walking-components | blocked (metadata_insufficient) | Same reason. |
| fig5-turning-components-r | partially_reproduced | Cell 38: the mean R over all components taken by the 0.85 rule is 0.567–0.629 under the four variants run, inside both tolerances. But the split by shape the criterion asks for exists only for GSB2, from the code's colours: claw 0.518 and V 0.524, N = 2 each against the paper's 12 and 8. Reading (b) was never computed. |
| fig5-v-precedes-lag | blocked (other: shapes not judged for the GCaMP6f flies) | Cell 42 tests only GSB2. That fly is GCaMP6m (Renaming notes), but the paper gives 68 ms "for GCaMP6F". The V component leads in 2 of 2 pairs, but the mean is 155 ms (pairs at 250 and 60 ms), outside 57–79. That is not evidence about the GCaMP6f value (problem 1). |
| s18-cha-turning-lag | blocked (data_missing) | No Cha-Gal4 behaving fly. |
| fig6b-ppl1-match | blocked (data_missing) | The TH-Gal4 flies have no components deposited. The notebook labels this metadata_insufficient. |
| s22-component-counts | blocked (metadata_insufficient) | Cell 18: the deposited sets are the full ICA (ArcLight 118–236), not the kept components (S1 Data 28–77). The automatic filter needs region masks. |
| s23-arclight-components-similar | blocked (metadata_insufficient) | Needs regions. |
| fig8-nodulus-pb-switches | blocked (metadata_insufficient) | No masks and no GFP controls deposited. PB and Nod landmarks exist but cannot be mapped onto the 10-layer volumes. |
| s25-spontaneous-spectra | blocked (metadata_insufficient) | Choosing AL/LH and PB/EB components needs regions. |
| s28-fast-activity | blocked (too_large / methods_underspecified) | Needs ICA re-run on all sets plus a hand artifact step. The notebook gives metadata_insufficient. |
| s27-two-photon-comparison | blocked (other) | The data are elsewhere and the source cannot be identified. |
| s26-thddc-arclight-spikes | blocked (data_missing) | All ArcLight flies are pan-neuronal (Renaming notes). |

**B. Problems**

1. **[affects a conclusion] Lag tested on the wrong indicator** (fig5-v-precedes-lag, cells 41–43). The paper's 68 ms (N = 6 pairs) is for GCaMP6f. The only GCaMP6f flies with behaviour files are GSB4, GSB5 and GSB7; three flies times two sides is 6 pairs, which fits the paper's N. The notebook tests only GSB2 (GCaMP6m).
   - Cell 43 gives lags for GSB4/5/7 without shape labels, so they cannot decide the claim.
   - The cross-correlation for the GSB2 left pair is almost flat near its peak (0.97–0.99 over 15 samples), so the 250 ms lag is poorly determined.
   - The claims file's criterion also leaves out the paper's GCaMP6f restriction. That is a misreading of the paper, reported rather than corrected.
2. **[affects a conclusion] Shapes judged in one fly only** (fig5-turning-components-r, cells 37–40). Claw and V shapes are taken from the code's colours for GSB2 alone. Maps of the other flies were plotted but not judged, and reading (b) appears only as a comment (end of cell 38).
   - The in-tolerance pooled mean mixes both shapes, so it is not the criterion's quantity.
   - What I confirmed in the cited code (`100106_for_turning_components.ipynb`): `Betas` has shape (2, n_components), so `Betas[:,0:3]=0` removes components 1–3. The plot colours `c`, `b`, `y`, `r` are components 4, 8, 5 and 3. The component file has the same 169 ICs as the deposit. The left/right colours match the Figure 5 legend.
3. **[affects a conclusion] Photobleaching marked too large when part of it fits** (methods-photobleaching, cells 27 and 31). The cost estimate uses a 36 s window for every recording, the worst case. Reading (a) needs about 30 s.
   - The ArcLight subset (about 32 GB) and the 20x GCaMP6 subset would each fit in the time budget, but neither was run.
   - The 64-min figure is extrapolated from 150 frames and is only marginally over 60.
4. **[may affect several conclusions] Two archive files never inspected** (cells 3 and 14).
   - `GOL8/TemplateAlignment.tar.gz` (291 kB) is listed but not opened. If it holds the template's landmarks or masks, landmark registration could unblock most of the region-based claims.
   - `TDGSB2/TDGSB2_psfproj_dff_kfAvROI.mat` (17 MB, apparently ROI-averaged series) is missed by the inventory altogether.
5. **[does not affect a conclusion] The all-voxel R² is not an independent check** (cell 32). The all-voxel mean is the masked mean times a constant (voxels outside the mask are zero), so its R² is identical by construction. In GSB7 the "mask" covers every voxel (143856 of 143856), so that fly is not masked at all.
6. **[does not affect a conclusion] Wrong block reasons.** fig6b should be data_missing (no components for TGSB1/2), not metadata_insufficient. s28 is closer to too_large / methods_underspecified.
7. **[does not affect a conclusion] Clock offsets** (cell 34). R² peaks at +0.6 s in GSB2 and +2.3 s in GSB7, which suggests misalignment. The R² readings stay within tolerance anyway.
8. **[does not affect a conclusion] Half-maximum threshold** (cell 35). The variant uses half of each column's maximum as the walk threshold instead of a value separating the annotated levels. It is a variant only.
9. **Helpers on synthetic inputs** (my own check):
   - `xcorr_peak_lag` returns +7 when a lags b by 7, so the sign convention is right. The one-sample difference from the code's `Center=len` is documented and confirmed.
   - `r2_ols` equals r².
   - Both S1 Data sheet slices (S2 and S22) are parsed correctly.
   - The 0.01 s sample interval matches the code (`Time=...*0.01`) for GSB2.

**C. What I could not check, and the output that would settle it**

- **Map shapes:** I could not see whether the claw and V shapes can be judged in GSB4, GSB5 and GSB7. Needed: a per-fly table of shape labels for the taken components, then the lag table on the GCaMP6f pairs only (with each cross-correlation curve), and claw and V means under reading (b).
- **GOL8 tarball:** I could not see its contents. Needed: a printed member list of `GOL8/TemplateAlignment.tar.gz`.
- **AvROI file:** I could not see its contents. Needed: the keys and shapes of `TDGSB2_psfproj_dff_kfAvROI.mat`, and any region labels in it.
- **Photobleaching:** no values exist. Needed: the mean decrease over 30 s for the 6 ArcLight raw files, under readings (a) and (b).
- **Sampling rate:** I could not verify that the preprocessed behaving-fly series are 100 Hz rather than the acquisition rate, since the resampling is undocumented. The lags in ms depend on this. Needed: frame timestamps, or the resampling factor from the preprocessing.
