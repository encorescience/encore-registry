**A. Outcomes** (36 claims in `cowley-2024.yaml`)

| claim | outcome | reason |
|---|---|---|
| methods-courtship-sessions | reproduced | NB01 cell 13: total 459, control 75, all 24 per-genotype counts match. |
| methods-courtship-frames | not_reproduced | NB01 cell 14: under all four readings the control share is 78 to 90% and LC9 is 59 to 86% (target 42 ± 4.2). LC9 is the lowest only under angle reading a. |
| fig1e-distance-changes | partially_reproduced | NB01 cell 16, difference of medians: LC10a, LC6 and LC26 are BH-significant in the stated direction, and LC9 has the stated sign (p 0.055). With the difference of means, none of the 23 types survives BH. |
| extfig1c-distance-values | not_reproduced | NB01 cell 17: LC10a +1.05 mm is within tolerance, but LC6 is −1.82 mm (outside −2.15 ± 0.215), and the largest decrease is LC26 (−2.08), not LC6. |
| extfig1c-blind-larger | blocked (data_missing) | The dandiset holds only the 23 LC lines and PDB-control (NB01 cell 3). The CSTul and blind sessions are not in it. |
| fig1e-sine-proportion | partially_reproduced | NB01 cell 18, difference of means, claim seed: 5 of 6 are significant (LPLC1 p 0.023, not significant after BH). Other seeds give 6 of 6 in 3 of 5, so this is borderline. |
| extfig1f-lc10a-lc9-less-song | reproduced | NB01 cell 19: all 6 comparisons are below control. |
| extfig1b-female-in-front | reproduced | NB01 cell 20: LC9, LC10a, LC10ad and LC21 are all below control (0.58 to 0.65 vs 0.685). None is significant, which the criterion does not require. |
| extfig1g-control-years | reproduced | NB01 cell 21, difference of means: only Pfast differs (p 0.032), the same under all 5 seeds. With medians nothing is significant, including Pfast. |
| fig1f-behaviour-prediction | not_reproduced | NB02 cell 7: forward R2 is 0.431, 0.426 and 0.444 across the three readings, all below 0.45. Lateral (0.16) is within tolerance, angular (0.09) is not. Forward under control-only is 0.006 short, so this is borderline (problems 1 and 2). |
| fig1gh-mean-change-prediction | reproduced | NB02 cell 9: Pearson r is 0.912 for forward and 0.803 for sine, both p = 0.001, under all seeds and also with Spearman. |
| extfig4d-ko-beats-do-nok-means | partially_reproduced | NB02 cell 11: KO beats both DO and noKO for Pfast, Pslow and sine only (3 of 6), under all seeds. |
| extfig3d-ko-vs-do-nok-runs | reproduced | NB02 cell 12, reading b (higher mean R2): KO is above DO in 8 runs and above noKO in 4, both within tolerance. Under reading a the counts are 5 and 1. |
| methods-imaging-flies | blocked (metadata_insufficient) | No LC type in the file names. I checked the archive API: no asset metadata of the 36 imaging files names an LC type or genotype. There are 27 subject IDs, which are dates, not flies. |
| extfig8a-reliable-combinations | blocked (metadata_insufficient) | Needs the LC type per file (absent, as above). Not attempted in any notebook. |
| fig2-artificial-responses | blocked (metadata_insufficient) | Same reason. |
| fig2e-noise-corrected-r2 | blocked (metadata_insufficient) | Same reason. |
| fig2e-ko-beats-other-networks | blocked (metadata_insufficient) | Same reason. |
| extfig8b-all-runs | blocked (metadata_insufficient) | Same reason. |
| extfig8d-linear-mapping | blocked (metadata_insufficient) | Same reason. |
| extfig6d-neural-consistency | reproduced | NB03 cell 13, reading a: KO is significantly above DO and noKO for all 3 sequences at the claim seed. Vary position vs noKO has p 0.048, and seed +2000 gives only 2 of 3, so this is fragile. |
| extfig5c-behaviour-consistency | partially_reproduced | NB03 cell 15: 12 of 18 with inactivation to zero, the minimum for partial. It is 0 of 18 with inactivation to the mean. |
| fig3a-units-respond | reproduced (weak) | NB02 cell 14: under reading a, position (10) and rotation (11) are not above 11. It passes only under reading b (23 of 23 units have nonzero variance), and that reading cannot fail (problem 9). |
| fig3b-no-single-unit-code | reproduced | NB02 cell 15: the all-unit R2 values (0.94, 0.87, 0.53) exceed every single unit's, and 11 of 69 unit-parameter values are above 0.30. |
| fig3e-variance-decomposition | not_reproduced | NB03 cell 18: the mean interaction share is 32.3% (target 25 ± 2.5). The position, size and rotation parts hold. |
| fig3d-tuning-examples | not_reproduced | NB03 cell 19: none of the three examples holds. LPLC2's size marginal has Spearman ρ = −1.0, and LC10a's front tuning is larger at small sizes. |
| fig3g-size-encoders | partially_reproduced | NB03 cell 6: the 8-unit part holds (7 of 8), as do LC10a and the LC17 lag (peak R2 only 0.096). LC13 fails: speed R2 0.045. |
| fig3g-distributed-code | reproduced | NB03 cell 7: every feature with any entry above 0.30 has at least 2 units above it, and 18 of 23 units exceed 0.30 for at least 2 features. |
| extfig11-one-hot | not_reproduced | NB02 cell 16: it works for 21 units under reading a and for 15 under reading b (4 of the named 5 plus 11 others). |
| fig4-single-inactivation-small | reproduced | NB02 cell 18: all 138 normalized changes are below 0.30 (largest 0.21), and inactivating all units lowers every output. |
| fig4bc-clip-contributors | not_reproduced | NB02 cell 19: 2 of 6 parts hold under reading a and 1 of 6 under reading b. The last three units for forward velocity are LC6, LC4 and LC21. |
| fig4d-size-forward-sufficient-necessary | reproduced | NB03 cell 9: under both readings, the first 10 give 0.07 or 0.06 and the other 13 give 1.11 or 0.93. |
| fig4e-pslow-all-but-two | not_reproduced | NB03 cell 10: LC25 is 13th in the order, and no third unit raises the change above 0.14. |
| fig4f-simple-stimuli-contributors | not_reproduced | NB03 cell 11: 1 of 4 parts hold under both readings. LC12 contributes to 9 sequence-output pairs. |
| fig5bc-connectome-sharing | blocked (other: not attempted) | No notebook mentions it or gives a reason. The data is FlyWire release 630, outside the dandiset. |
| extfig2-simulation-recovery | not_reproduced | NB04 cell 4: the criterion holds for 1 of 10 seeds. The KO-better parts hold in nearly every seed. The failing part is "units 9 to 16 below 0.3 for both" (KO maximum 0.22 to 0.75). |

**B. Problems**

1. [affects a conclusion] NB02 cell 7 and `sample_session`: the angular velocity target was never cleaned of the ±180°/bin wrap jumps the notebook itself reports (NB01 cell 10; present in 449 of 459 sessions, median 4.3e-4 of frames). The jumps are about 30 SD in size, so at that rate they could make up roughly a third of the angular variance in the test frames. Removing them could raise the angular R2 from 0.094 towards 0.15. This was not checked.
2. [affects a conclusion] `sample_session`: each session contributes 4 windows from a single 1,664-frame chunk, and only courtship reading a is used (reading b of shared detail C is not run). The seed checks in NB02 cell 7 only take halves of the same windows; no fresh windows are drawn. Forward R2 for control-only (0.444) is 0.006 below tolerance, so a different draw could change fig1f.
3. [affects a conclusion] NB01 header: the imaging files are declared to "hold no stimulus timing", yet NB01 cell 11 shows 32 series under `stimulus/presentation` per file, and their names and timestamps are never printed. The LC-type absence is better supported (my archive check agrees), so the imaging claims stay blocked, but the stated reason is only half shown.
4. [affects a conclusion] fig5bc-connectome-sharing is silently omitted. It has no cell and no blocked statement.
5. [affects a conclusion] NB03 cell 17: the code-scale size variant that the claims file requires for fig3e and fig3d was not run. NB03 cell 16 shows the repository's frames are drawn with width = size, which makes the run as drawn plausible. Even so, the interaction share (32%) and the LPLC2 and LC10a results are untested under the other scale.
6. [does not affect a conclusion] `perm_test` and `paired_perm_test` use p = (k+1)/(n+1). I checked the BH outcomes in fig1e and the sine claim with k/n, and none changes.
7. [does not affect a conclusion] fig4e (NB03 cell 10): CLIP ties among units silent on vary rotation (LC11, LC4, LC24 at 0.00) are broken by index order. The reading-a test (every third unit gives a change below 0.14) fails regardless.
8. [does not affect a conclusion] extfig11 (NB02 cell 16): the candidate pool is 26,640 control test frames, not the 500,000 the criterion names. A larger pool would only add units that "work", so the failure would stand.
9. [claims file, affects fig3a] Reading b of fig3a ("nonzero response variance over the sequence") is not specific to any parameter and cannot fail. The claim passes only through this reading.
10. [claims file, does not affect a conclusion] extfig1b readings a and b are identical: position is angle/180, so |position| < 0.25 is the same test as |angle| < 45°.
11. [does not affect a conclusion] Helpers on synthetic inputs, all correct: `perm_test` gives 5.0% false positives under the null; `paired_perm_test` has the right one-sided direction; `bh` matches statsmodels on 500 random cases; `female_angle` returns 90/0/−90/180 for the four cardinal positions; `visual_params` size matches 2·arctan(2/d)/π; `_centred_mean` covers a 600-frame centred window; `courtship_mask` gives all True for a female in front and 0 for a still, far female behind; `r2` and `bce` are correct. The numpy forward pass agrees with Keras 3 (4e-6, NB02 cell 4), and the prediction correlations (forward r = 0.66) support the weight loading. Rendering reproduces the stored images (r ≥ 0.998, NB03 cell 16).

**C. Could not check, and the output that would have let me**

- Imaging: the names, sizes and timestamps of the 32 `stimulus/presentation` series, and `general/subject/genotype`, `general/experiment_description` and the imaging-plane description or location for each of the 36 files. These would settle whether any imaging claim, or the per-file part of extfig8a, could be tested.
- fig1f: the number of angular wrap frames in the test windows, and angular R2 with those frames excluded; R2 on independently redrawn windows across chunks; R2 under courtship reading b.
- methods-courtship-frames: per-criterion shares (distance, song, angle, approach speed) pooled per genotype across all sessions, not two example sessions, to see which criterion admits the extra frames.
- fig3e and fig3d: the tuning bank redrawn under the code size scale.
- fig5bc: any attempt or block statement.
- I did not open the paper's repository, so the layer order, the output constants and the claim that the Pslow example uses the vary-rotation sequence rest on the helper's docstrings and the claims file.
