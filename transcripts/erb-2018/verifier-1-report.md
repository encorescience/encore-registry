**A. Outcomes** (34 claims in `erb-2018.yaml`: 28 with_inputs, 5 elsewhere, 1 dataset. No claim is tested in the notebook.)

| Claim id | My outcome | Reason |
|---|---|---|
| fig1a-modulation-model-above-chance | blocked: metadata_insufficient | The runs carry no sound onsets or identities (cell 15: no .prt/.sdm/.mat/.txt/.tsv/.csv/.wav, empty header extensions and `descrip`), and the descriptor names none. The sounds are on Dryad, which returned HTTP 401 (cell 23). I confirmed both myself. |
| fig1a-tonotopy-model-above-chance | blocked: metadata_insufficient | Same as above. |
| fig1a-modulation-beats-tonotopy | blocked: metadata_insufficient | Same as above. |
| fig1b-mirror-symmetric-tonotopy | blocked: metadata_insufficient | CF maps need a per-sound GLM and sound features; same as above. |
| fig1b-posterior-low-frequency-area | blocked: metadata_insufficient | Same as above. |
| figs4-myelin-a1 | blocked: data_missing | No T1w or T2w image exists: all 187 files are 4-D EPI at 0.75 mm (cell 17). The claims file already says T2w acquisition is undescribed. |
| fig2b-temporal-modulation-topography | blocked: metadata_insufficient | Same as fig1a. |
| fig2c-spectral-modulation-topography | blocked: metadata_insufficient | Same as fig1a. |
| ctm-csm-negative-correlation | blocked: metadata_insufficient | Same as fig1a. |
| cf-ctm-positive-correlation | blocked: metadata_insufficient | Same as fig1a. |
| cf-csm-negative-correlation | blocked: metadata_insufficient | Same as fig1a. |
| maps-homologous-to-human | blocked: metadata_insufficient | It depends on three blocked macaque claims. |
| figs6a-macaque-temporal-highpass | blocked: metadata_insufficient | Decoding needs per-sound responses and features; same as fig1a. |
| figs6b-human-temporal-peak | blocked: data_missing | Not in the EBRAINS dataset. The human runs are in Dryad np4hs (Exp1_S1a…S5b, cell 23) but need a token. The notebook's label "not_runnable" is not a valid reason. |
| species-rate-interaction-whole-cortex | blocked: metadata_insufficient | It needs both the macaque and the human results. |
| fig3a-macaque-roi-low-frequency-temporal | blocked: metadata_insufficient | Same as fig1a. There are also no ROIs and no anatomy. |
| fig3b-human-roi-low-frequency-temporal | blocked: data_missing | Same as figs6b. |
| fig3-macaque-human-temporal-profiles-anticorrelated | blocked: metadata_insufficient | It depends on fig3a and fig3b. |
| fig3-species-rate-interaction-rois | blocked: metadata_insufficient | Same as above. |
| fig3-species-main-effect | blocked: metadata_insufficient | Same as above. |
| fig3-high-frequency-highpass-macaque | blocked: metadata_insufficient | Same as fig3a. |
| fig3-high-frequency-highpass-human | blocked: data_missing | Same as figs6b. |
| fig3-high-frequency-profiles-correlated | blocked: metadata_insufficient | It depends on the two claims above. |
| fig3-caudal-faster-modulations | blocked: metadata_insufficient | Same as fig3a. |
| figs6a-spectral-lowpass | blocked: metadata_insufficient | Same as figs6a. |
| figs8a-spectral-a1-only | blocked: metadata_insufficient | Same as fig3a. |
| figs8a-human-spectral-lowpass | blocked: data_missing | Same as figs6b. |
| spectral-no-species-interaction | blocked: metadata_insufficient | It depends on blocked claims. |
| accuracy-follows-stimulus-energy | blocked: metadata_insufficient | It needs the stimulus .wav files (Dryad, 401) and the decoding results. |
| figs6a-frequency-trough | blocked: metadata_insufficient | Same as figs6a. |
| figs8b-roi-frequency-trough | blocked: metadata_insufficient | Same as fig3a. |
| figs8b-human-frequency-profile | blocked: data_missing | Same as figs6b. |
| species-frequency-interaction | blocked: metadata_insufficient | It depends on blocked claims. |
| macaque-modulations-decodable | blocked: metadata_insufficient | Same as figs6a. |

**Archive check.** I queried the archive myself:
- **File list:** the data-proxy list and the bucket `p22717-hbp-d000016_MonkeyAuditory_pub` hold only the descriptor PDF, m1.zip, m2.zip and m3.zip (plus segments).
- **Zip contents:** I read each zip's central directory through range requests, without the helper. They hold 53, 77 and 57 `.nii` files plus one directory each. The per-sequence counts match cell 9.
- **Descriptor:** its text mentions no onsets, protocol files or Dryad.
- **Partial tests:** none is possible. Every macaque claim needs sound identity per volume, which only a protocol file supplies, and the myelin claim needs anatomy that is not there.

**B. Problems**

1. **[affects a conclusion] Cells 0, 23 and 24: the inputs the claims file pins were never obtained.** The claims file says "The author pins both" the Dryad stimuli and the human data. The notebook stops at a 401 from the Dryad API. I confirmed that 401, and got 403 from the web file_stream route. So the 28 with_inputs claims are blocked by the run's access to Dryad, not only by the archive.
   - Cell 9 shows each sequence name (train1–6, test1–2) has one fixed volume count in all three monkeys. That makes it plausible the runs map onto the Exp1 `.prt` files in `DesignProtocolsStimuli_Experiment1.zip`.
   - "metadata_insufficient" is right for the EBRAINS dataset alone. Whether the claims become testable with the pinned inputs was never checked.
2. **[does not affect a conclusion] Cell 0: "not_runnable" is not one of the allowed blocked reasons.** It is used for the 5 human claims. The human 7 T runs of Santoro et al. 2017 Exp1 (5 subjects, train and test runs) are listed in the Dryad deposit (cell 23 output). The reason should be data_missing or other (access), with that location stated.
3. **[does not affect a conclusion] The claims file misreads the paper on the human data.** The header comment and every `where:` field say "the paper names no archive" for the human data. But the paper cites dx.doi.org/10.5061/dryad.np4hs (Methods, Stimuli). That deposit is Santoro et al. 2017's, related to doi:10.1073/pnas.1617622114, and holds that study's human fMRI. Reported here, not corrected.
4. **[does not affect a conclusion] Cell 19: run counts are shown but not interpreted.**
   - M1 has 53 runs deposited against 60 in the paper, and M2 has 77 against 80 collected and 60 analysed. The deposit is neither the collected nor the analysed set, so reading O3(a) ("the runs as deposited") is not available.
   - A future attempt must apply a movement criterion and reselect M2's runs to reach 60, from 77 rather than 80, so it cannot be "the 20 lowest" as the paper says.
   - The notebook does not draw this conclusion for O3.
5. **[does not affect a conclusion] Not mentioned in the notebook: a sibling EBRAINS dataset.** It is 10.25493/9BGG-8QU, "Comparative analyses of Natural Sound-Encoding in Human and Monkey Auditory Cortex", in the same KG project `ea17adb8-…`. It is controlled access (the proxy returns 401) and may hold the protocols or the human data. It is outside the target, but it bears on whether the blocking is permanent.
6. **[does not affect a conclusion] Cells 21–22: the echo time is reported correctly but left unresolved.** The truncated `db_name` reads "TE:18" against 30 ms in the paper and descriptor. The notebook's wording ("begins with 18") is appropriate.
7. **[does not affect a conclusion] `monkeyaud.NAME` is loose.** It does not require the file's monkey prefix to match its folder; a synthetic `m2/m3_…` name parsed as m2. This changes nothing here, since every member parsed and none was left unmatched (cell 17).
8. **Checked and fine:** the `parse_name` regex on synthetic inputs, `list_objects` (25 objects, under the 500 limit), the CRC and first-volume duplicate check (cell 11), and the tSNR computation (cell 13). Every printed number comes from the files the notebook loaded.

**C. Not checked**

- **Whether the Dryad Exp1 `.prt` protocols match the macaque runs.** I could not download them. Adding the `.prt` files' per-run volume counts and their train/test naming next to cell 9's per-sequence volumes (243, 223, 232, 245, 235, 238, 233, 233) would show whether the macaque runs can be tied to sound identities. An all-sounds-versus-baseline GLM on one run per sequence would confirm the onsets fit.
- **What 10.25493/9BGG-8QU contains.** It is controlled access. Its file list, if obtainable with an account, would settle whether protocols, masks, ROIs or human data are available.
- **Whether the deposited runs are raw or preprocessed.** Cell 14 infers raw data from the integer values and per-run affines; nothing states it. A one-run motion trace, or a check for slice-time interpolation, would settle it.
