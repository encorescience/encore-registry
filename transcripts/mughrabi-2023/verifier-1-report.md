Of the 28 claims in the claims file, the notebook tests 18 and treats 10 as blocked. My outcomes are 9 reproduced, 3 partially reproduced, 6 not reproduced and 10 blocked.

I did not re-run the notebook. I read the manifest, readme, metadata sheets and three `.db3` files. I also ran the helper on synthetic inputs, the authors' `data_table.mat` and their repository's Fig 2 example recordings.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| figs1a-eo-blood-above-pbs | blocked (data_missing) | The manifest has no in vitro recordings, and neither does the authors' repository. |
| figs1a-eo-spleen | not_reproduced | Mean Eo is 0.912 V (n = 3), outside 0.88 ± 0.02 (cell 26), and the comparison with blood cannot be made. This is weak evidence against the paper: only 3 of its 6 experiments are present, and all 6 in the authors' table average 0.88. |
| figs1bc-ne-transient-not-saline | reproduced | NE has a window and a higher Qo than saline in 3 of 3 sessions: 35.4, 38.4 and 52.3 against 0, 0.56 and 2.23 uC (cell 28). This rests on the authors' processed traces and windows. |
| fig1c-io-dose | reproduced | Peak io rises at each dose step in 3 of 3 animals, and 0.02 ug gives a window in 2 of 3 (cell 30). |
| fig1d-qo-linear-in-ne | reproduced | r = 0.785, p = 0.012, and r = 0.759, p = 0.029 without sub-threshold injections (cell 32). Both are within 0.79 ± 0.079. |
| fig1d-detection-threshold | reproduced | 3 of 3 injections are detected at 0.1 ug/mL and 2 of 3 at 0.01 (cell 34). This depends on the dose relabelling (B8). |
| fig2a-spns-transient-not-sham | not_reproduced | The contrast holds in 1 of 2 animals, which is not "most" (cell 36). DoseResponse1 at 4000 uA has a very large response (similarity 100583) but gets no window, because it had not returned to baseline when the recording ended. |
| fig2a-spns-latency | reproduced | Median latency is 0 s, and durations run from 40.2 to 169.2 s (cell 38). The latency is largely set by the algorithm (B4). |
| fig2a-magnitude-duration-intensity | not_reproduced | Both slopes are positive in DoseResponse2 and negative in DoseResponse1 (-35.5 nA and -30.5 s per 1000 uA), so 1 of 2 animals (cell 40). |
| fig2b-qo-spns-intensity | not_reproduced | The Qo slope is positive in 1 of 2 animals (27.1 and -1.65, cell 42). The sign in DoseResponse1 changes with the whole recording (+1.85), with zeros left out (+4.40), or with windows closed at the end (+13.65). |
| fig2c-reserpine-abolishes | reproduced | Qo is 0.61 against 15.70 uC, p = 0.019 (Welch p = 0.041, cell 44). "Absent" is not literally supported: all 5 reserpine animals have a valid window, and the only zero is a vehicle animal. |
| fig2d-lidocaine-reduces | partially_reproduced | The mean falls from 21.85 to 10.05 uC, p = 0.100, and is lower in 4 of 5 animals (cell 46). The p-value depends on one recording (B2). |
| fig3a-vns-transient-not-sham | blocked (data_missing) | No vagus nerve animal has a sham recording. |
| fig3b-qo-vns-intensity | reproduced | Both slopes are positive in both animals (cell 48), under the criterion's "all animals, most positive" fallback. Read strictly as 3 animals, it would be partial. In DoseResponse2 the trend rests on the two or three recordings at 90 to 100 uA. |
| fig3c-distal-vagotomy | blocked (data_missing) | No recording is labelled as vagotomy, and there is no heart rate. |
| fig3d-proximal-vagotomy | blocked (data_missing) | Same as above, and there is no breathing signal. |
| fig3e-efferent-not-afferent | partially_reproduced | A signal is present in 3 of 3 ChAT animals and 1 of 3 Vglut2 animals. The lowest ChAT Qo (2.56) is above the highest Vglut2 Qo (0.09) (cell 50). |
| fig3f-splanchnic-elicits | reproduced | Both animals have a signal at one or more frequencies (cell 52). Most recordings do not meet the criterion's parameters (B5). |
| fig3g-splanchnic-frequency | blocked (data_missing) | Only 3, 5, 10 and 30 Hz are present, from 2 animals. |
| fig4a-shape-consistent | reproduced | All 4 conditions have the peak and both troughs, with correlations of 0.868 to 0.955 (cell 57). |
| fig4c-eo-similar | not_reproduced | ANOVA p = 0.044 (cell 59). This is fragile: p is 0.083 with animal means, 0.057 with 5-sweep gaps, and 0.0065 with the whole recording. Two groups have n = 2. |
| fig4de-ranges | not_reproduced | At most 2 of 4 bounds are met, and no reading has all values inside the ranges (cell 61). |
| fig4de-vns-below-spns | partially_reproduced | VNS is lower on every measure, but the smallest main-result post hoc p is 0.239 (cell 64), with 2 VNS animals. |
| vns-heart-rate-drop | blocked (data_missing) | There is no ECG or airflow channel. |
| fig5b-spns-suppresses-tnf | blocked (data_missing) | No TNF values. |
| fig5b-non-responders | blocked (data_missing) | No TNF values. |
| fig5c-qo-tnf-correlation | blocked (data_missing) | No 3 min trains (the longest is 20 s) and no TNF values. |
| fig5c-variance-explained | blocked (data_missing) | Same as above. |

**Archive check of the blocked claims.** The version 1 manifest (1196 files) supports all ten.
- All 80 `.db3` files are 9216 bytes. The three I opened have empty channel and annotation tables, so no hidden ECG, airflow or stimulus marker was found.
- For fig3a, only the VNS half could be examined. Both electrical VNS animals have a window at their highest intensity.
- For fig3g, only a 30 against 3 Hz comparison in 2 animals is possible, and that is not the claim.

## B. Problems

1. **[affects a conclusion] Large unfinished signals are scored as zero (`window`, `analyse`; cells 20 to 22).** Six recordings that had not returned to zero at sweep 1800 get Qo 0, including DoseResponse1 at 3000 uA (twice) and 4000 uA.
   - This follows the criterion and `main.m`, and the notebook discloses it.
   - It drives fig2a-spns-transient-not-sham, fig2a-magnitude-duration-intensity and fig2b. These negatives reflect the window rule and recording length, and are not evidence that the response is absent.

2. **[affects a conclusion] Short recordings are treated differently, and this is not explained (`sweeps`, `window`; cells 20 and 46).** Recordings under 1800 sweeps are padded with NaN. The step from a positive value to NaN counts as a return to zero, so an unfinished signal gets a window.
   - A synthetic trace that never returns to zero gave a window when padded and none when not padded.
   - `main.m` has the same behaviour, so the port is faithful.
   - Lidocaine2-Stim2 has 1600 sweeps but a window ending at 1648, past its last sample. Its Qo of 43.39 keeps p at 0.100.
   - The "whole recording" variant (p = 0.008) scores this similarity-112540 response as zero, so it should not be read as support for the claim.

3. **[affects a conclusion] The archive's selection of animals is not reported (cell 17).** The notebook prints only the readme's "Completeness" line. The same readme says "Successful, representative subjects" are included and that subjects "that did not respond with increasing norepinephrine during stimulation were not included".
   - This makes "stimulation elicits a signal" close to guaranteed, most directly for fig3f and also for fig2a, fig3b and the ChAT half of fig3e.
   - The outcomes under the criteria stand, but this caveat is needed.

4. **[does not affect a conclusion] The latency test has little content (cell 38).** The algorithm uses stimulus onset as the lower bound, and 17 of 20 latencies are exactly 0. The time to half of peak similarity (median 8.8 s) is the more informative support.

5. **[does not affect a conclusion] Splanchnic parameters differ from the criterion without being stated as an assumption (cells 51 and 52).** The criterion asks for 10 s trains at 2, 4 or 30 Hz.
   - DoseResponse1 has 20 s trains, and most recordings are at 3, 5 or 10 Hz.
   - The only recording that meets the criterion, DoseResponse2-Stim3, has no window in the main result. It has one with the whole recording (Qo 42.91).
   - A strict reading would weaken fig3f.

6. **[does not affect a conclusion] The match to the paper's highest Qo is a coincidence (cell 61).** The notebook's 122.26 uC comes from a 20 s, 30 Hz splanchnic train. The authors' 121.70 uC is a splenic recording that is not in the dataset.

7. **[does not affect a conclusion] Optogenetic groups differ in frequency (cell 50).** ChAT animals were stimulated at 30 Hz and Vglut2 animals at 20 Hz, while the paper gives 30 Hz for both. The table shows this but the text does not mention the confound.

8. **[does not affect a conclusion] The dose relabelling is an assumption, and a reasonable one (cells 15, 16 and 24).** The labels are 20 times the paper's amounts. They equal the injected concentration times the 2 mL blood volume (10 ug/mL × 2 mL = 20000 ng), which supports the mapping. Pearson's r does not change with this scaling, but the threshold claim depends on it.

9. **[does not affect a conclusion] Linked example recordings were not used (cells 28, 35 and 45).** The repository's Fig 2 folder has more recordings of animals that appear to be in the dataset, since the window and Qo match.
   - `rescontrol3` matches Saline2 and adds a sham. By the helper, that sham has a window with Qo 5.75, against 11.56 and 48.38 for its two stimulations. The sham contrast then holds fully in 1 of 3 animals, so the outcome does not change.
   - `lido11.4.21` matches Lidocaine4 and has three more recordings. The statement in cell 45 that the two readings are the same holds only for the archive.

10. **[does not affect a conclusion] An unexplained mismatch in the authors' table (cell 28).** For session reserpine5, Qo from the stored trace and window is 52.3 uC, but the table gives 19.84. The notebook prints both without comment. NE is above saline either way.

11. **[does not affect a conclusion] Sham recordings of two NE animals give valid windows (cell 28).** Their Qo is not printed, so they cannot be compared with the NE doses.

12. **[does not affect a conclusion] Some "valid" windows have negative Qo (cell 20).** Examples are Reserpine5 (-0.70) and DoseResponse1-Stim8 (-0.81). They count as signals and set the lower bound under "every recording" in fig4de-ranges, which fails under the other readings too.

**Checks that passed**
- `smooth` matches a brute-force version, and `posthoc` with Tukey matches SciPy's `tukey_hsd`.
- `window` follows `bounddetect_v2.m`, including its handling of the stimulus start.
- The assumption "highest peak in the band" is harmless on the authors' data: all 39 of their stored voltammograms have exactly one peak in the band.
- Treating `sham1` as a sham is well supported by its file name, the lack of artefacts and the lack of a response.
- The 101 to 200 splenic timing is supported by the artefacts and the authors' table.
- I found no hard-coded results and no leakage, and units are consistent.
- I found no place where the claims file misreads the paper in the passages I compared.

## C. What I could not check

- **Values printed only in the main figures** (p and r2 in Figs 2 to 5). The figures are not in the materials.
- **True stimulus timing.** No file records it. For vagus and optogenetic recordings, an artefact table like the one in cell 10 would have helped. The Qo slope of VNS-DoseResponse2 turns negative (-10.9) if trains start at sweep 101.
- **How the authors handled signals that had not returned to baseline.** A table of Qo over one fixed window for every recording would show how far the fig2a, fig2b and fig2d outcomes depend on the window rule.
- **Which animals are the paper's three in Figs 2B and 3B.** The archive does not say.
- **Whether the saline and NE injections had equal volumes** in the three sessions used for figs1bc. The authors' table does not give volumes.
- **Raw sweeps behind figs1bc.** They are not public, so the authors' windows could not be recomputed.
