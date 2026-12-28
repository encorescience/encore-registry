**Verdict:** I agree with the notebook that no claim can be tested: all 38 are blocked, 31 as data_missing and 7 as metadata_insufficient. I found no error that changes an outcome. The exploration in cells 17-19 has no positive control. On synthetic data with noise like the recordings', it misses a surround that is really there, so its null result carries no evidence.

**Archive check**
- The EBRAINS file list shows 12 `.dml` files, 2 PDFs and 6 empty folder objects, matching cell 3. It has no electrophysiology, no table and no label file.
- Each `.dml` is 8,380,416 bytes, which is exactly 682 × 64 × 96 × 2.
- DataCite describes voltage-sensitive dye recordings after "single-pulse" mossy fiber stimulation "(as in Soda et al., 2019)". It names no genotype, drug or plasticity induction.
- The EBRAINS Knowledge Graph pages timed out on every try.

## A. Outcomes

| Claim id | My outcome | Reason |
|---|---|---|
| table1-passive-properties | blocked (data_missing) | Needs whole-cell current transients. The archive holds only imaging files. |
| table1-resting-potential-similar | blocked (data_missing) | Needs whole-cell membrane potentials; none are present. |
| fig1b-higher-discharge-frequency | blocked (data_missing) | Needs current-clamp steps; none are present. |
| fig1b-leftward-shift | blocked (data_missing) | Needs the same current-clamp steps. |
| fig1c-larger-current-densities | blocked (data_missing) | Needs voltage-clamp steps; none are present. |
| fig1b-wt-blockers-no-effect | blocked (data_missing) | Needs current-clamp steps with blockers. |
| fig1b-ko-blockers-normalize | blocked (data_missing) | Needs current-clamp steps with blockers. |
| fig1c-blockers-outward-similar | blocked (data_missing) | Needs voltage-clamp steps with blockers. |
| fig2a-ampa-gaba-similar | blocked (data_missing) | Needs EPSCs and IPSCs; none are present. |
| fig2b-ampa-gaba-ratio-similar | blocked (data_missing) | Needs EPSCs and IPSCs from the same cells. |
| fig2a-nmda-epsc-larger | blocked (data_missing) | Needs NMDA EPSCs; none are present. |
| fig2b-nmda-ratio-larger | blocked (data_missing) | Needs NMDA EPSCs and a denominator current. |
| fig3ab-wt-center-surround | blocked (metadata_insufficient) | The right kind of data, but nothing marks a control/gabazine pair or a genotype (cell 6). With labels, this is the only claim that might be partly testable. |
| fig3c-core-diameter | blocked (metadata_insufficient) | As above, and it also needs KO recordings. The descriptor names one strain, Sv129 (see B3). |
| fig3-weaker-surround-inhibition | blocked (metadata_insufficient) | Same reason as fig3c-core-diameter. |
| fig3c-excitation-area | blocked (metadata_insufficient) | Same reason as fig3c-core-diameter. |
| fig3b-stovepipe-shift | blocked (metadata_insufficient) | Same reason as fig3c-core-diameter. |
| fig4-nmda-component-larger | blocked (metadata_insufficient) | No APV label and no genotype. |
| fig4c-nmda-core-diameter | blocked (metadata_insufficient) | No APV label and no genotype. |
| fig5b-more-spikes-during-hfs | blocked (data_missing) | Needs current-clamp recordings during HFS. |
| fig5d-larger-ltp | blocked (data_missing) | Needs EPSCs before and after HFS. |
| fig6b-current-threshold | blocked (data_missing) | Needs current-clamp steps before and after HFS. |
| fig6b-frequency-increase-smaller | blocked (data_missing) | Needs current-clamp steps before and after HFS. |
| fig6d-rin-high-increases | blocked (data_missing) | Needs input resistance before and after HFS. |
| fig6d-rin-low-unchanged | blocked (data_missing) | Needs input resistance before and after HFS. |
| fig7a-ltp-needs-nmda | blocked (data_missing) | Needs EPSCs with NMDA receptors blocked. |
| fig7c-gabaa-prevents-ltp | blocked (data_missing) | Needs EPSCs without gabazine. |
| fig8a-ppr | blocked (data_missing) | Needs paired-pulse EPSCs. |
| fig8a-cv | blocked (data_missing) | Needs EPSC amplitudes per sweep. |
| fig8b-quantal-plot | blocked (data_missing) | Needs EPSC mean and CV per cell. |
| fig8d-mepsc | blocked (data_missing) | Needs mEPSC recordings. |
| fig9ab-plasticity-center-surround | blocked (data_missing) | No HFS recording is documented. The longest interval within a folder is 13.2 min, against the 30 min needed (cell 12). See B4. |
| fig9c-ltp-magnitude | blocked (data_missing) | Same reason; also needs KO. |
| fig9-ltp-area | blocked (data_missing) | Same reason; also needs KO. |
| fig9-ltd-area | blocked (data_missing) | Same reason; also needs KO. |
| fig9c-ltd-magnitude | blocked (data_missing) | Same reason; also needs KO. |
| fig9c-ltp-core-diameter | blocked (data_missing) | Same reason; also needs KO. |
| fig9-surround-ltd | blocked (data_missing) | Same reason; also needs KO. |

No claim states a chance level, and the notebook trains no model, so neither chance nor leakage applies.

## B. Problems

1. **The exploration has no positive control and little or no power** (cells 17-19; `peak_map`, `balance`, `radial`). [does not affect a conclusion on any claim; does affect how cell 19 should be worded]
   - I passed a synthetic center/surround pair through the helpers, with per-pixel noise like the recordings' (SD 500) and a peak response of about 2% of background.
   - Without noise, the rings from 10 to 40 um run from about -0.3 to -1.
   - With noise, in the true order they became +0.6 to +0.9, with 88-98% "excitation area". Cell 18 shows the same pattern.
   - The per-pixel maximum over 598 or 50 frames is mostly noise, and the "center" landed at the wrong pixel.
   - At five times the amplitude, the surround and the difference between orders came back.
   - So "an averaged Mexican hat appears in neither order" would be expected even if the pairs were real gabazine pairs. Cell 19 admits the peak noise but not this consequence. It should say that this method cannot supply the labels, not that the recordings cannot.

2. **"Every assignment of the missing drug labels" is an overstatement** (cell 0, cell 18). [does not affect a conclusion]
   - Only ordered gabazine pairs within a folder are run. APV is not tried.
   - Pairs across Subject 03a and 03b are skipped, although cell 10 argues they are one slice.
   - Only the cut at -1 and 1 (reading a) and the mean over all directions (reading e) are run. Readings b, c and d are not. Cell 17 explains the choice of e but not the omission of b.
   - The "9 pairs" reuse recordings, so they are not independent.

3. **The missing KO animals are not weighed separately** (cells 0, 7). [does not affect a conclusion]
   - Drug labels alone would not unblock the KO-against-WT claims of Figures 3 and 4. The descriptor names one strain and no genotype.
   - The paper needs 5 recordings per genotype; the archive has 4 mice and 4 or 5 slices in total. For these claims data_missing is arguably as apt as metadata_insufficient.

4. **The reason given for Figure 9 is not fully consistent with that for Figures 3 and 4** (cells 11-13). [does not affect a conclusion]
   - Undocumented drugs lead to metadata_insufficient, but undocumented HFS leads to data_missing.
   - The notebook itself finds that S03a and S03b are probably one slice, recorded 27.7 to 41.1 min apart. One before/after pair therefore cannot be excluded.
   - The "single-pulse" description supports data_missing, but it does not prove it.

5. **The header search is incomplete** (`decode`, cell 6). [does not affect a conclusion as far as I can tell]
   - `decode` keeps only the first 66 of the 96 words in row 0. Words 66-95 and the other non-image columns are never compared or printed.
   - "In the headers only the name, the clock and one undocumented word differ" is therefore shown only for words 0-65. A comment or protocol field could sit in the rest.

6. **The label word search is narrow** (cell 6). [does not affect a conclusion as far as I can tell]
   - It is case-sensitive, so "Gabazine", "Wild-type" or "Knock-out" would be missed.
   - It omits "genotype", "mutant", "control", "bicuculline" and "SR 95531" with a space.
   - Text inside figures of the PDF is not extracted.

7. **"Every recording shows a brief fall of fluorescence" is too strong** (cell 4). [does not affect a conclusion]
   - In the cell 3 figure, S01-005 and S01-006 show no visible transient, and S01-004 is marginal. Its mean response is 0.13% (cell 18).
   - The onset detector in cell 15 fired somewhere in the sweep in 49% of my pure-noise simulations, but within frames 83-87 in only 1%. The agreement across all 12 recordings therefore supports a real common onset, though not a clear response in each one.

8. **The time zero is an assumption** (cells 15, 18). [does not affect a conclusion]
   - F0 is taken from the 50 ms before the detected response, not before the stimulus as the Methods say. One onset (frame 84) is used for all recordings.
   - The notebook says the stimulus time is unknown, but it does not say that this departs from the Methods.

9. **The link between dataset and paper is understated** (cells 0, 4). [does not affect a conclusion]
   - DataCite lists the dataset as "IsDocumentedBy" this paper's DOI. The notebook says only that the paper cites no dataset and that nothing in the recordings shows the paper used them.

10. **Claims file, fig3ab-wt-center-surround: "the sign is the same in both"** (readings a and b). [does not affect a conclusion]
    - This holds for a single pixel, but not after averaging over recordings or directions, which is what the criterion judges. Cutting at -1 and dividing by the largest value can give averages of opposite sign.
    - The printed values, n and p-values of the claims match the paper's text where I compared them. I found no misreading that would change an outcome.

**Helper checks that passed**
- `best_match` recovered a known shift.
- `depolarization` has the right sign, frame indexing and 3-frame kernel.
- `balance` follows the criterion's formula.
- The 3 × 3 kernels, the brightness mask and the image crop are stated as assumptions and are reasonable.

## C. What I could not check

1. **The descriptor's full text.** I did not open the PDF because it is one of the dataset's files, so I rely on the excerpts in cell 6. Printing its full text, with a note on its figures, would settle B3 and B6.
2. **The Knowledge Graph dataset card**, which might list specimen strain, genotype or protocol. Printing its metadata in the notebook would settle this.
3. **Header words 66-95 and the side columns.** Printing them, decoded as text and compared across recordings, would settle B5.
4. **The decoding against an independent reader.** The offset of 8188, the marker column and the fluorescence scale are inferred from the bytes. A comparison with the camera software or another `.dml` reader is needed.
5. **Whether a stronger exploration could separate the orders.** A synthetic positive control in the notebook, plus maps built from a time-averaged response instead of a single-frame maximum, would show it.
6. **Whether S03a and S03b are one slice.** The images in cell 9 look convincingly alike to me, but only the authors can confirm it.
