**Verifier report, round 1: Garcia et al. 2025 (doi:10.1038/s41467-025-61020-9)**

The claims file holds 39 claims: 22 marked `dataset` and 17 marked `elsewhere`. My outcomes are 14 reproduced, 6 partially reproduced, 4 not reproduced and 15 blocked. No attempt record was among the materials. "nb1" to "nb4" are the four notebooks, and [n] is the cell index.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig3bd-a1-l4-rostral-mgv | reproduced | nb1 [13]: MGv 0.51 is the largest fraction and 90% of it is rostral; 4 of 4 mice agree. Reading (a) holds in 9 of 10 variants; it fails with the local-noise rule. |
| fig3ce-a2-l4-caudal-mgv | reproduced (weak) | nb1 [14]: MGv 0.57, 69% of it caudal, 4 of 5 mice. It fails if sections move 0.12 mm rostral (46%), which is as large as the anchor's uncertainty (B1). |
| fig3de-a2-l4-more-mgd | blocked (methods_underspecified) | nb1 [15]: 0.233 against 0.230, p = 1.00. The sign flips with the MGd border at 0.28, or when any of three A2 L4 mice is left out. The fifth, surplus mouse cannot be identified. |
| fig3f-mgv-border | reproduced (at the edge) | nb1 [16]: both readings give -3.18 mm, exactly 0.12 from -3.30, and pass only after rounding. The two distributions clearly separate, but the absolute position is set by the author's anchor (B1). |
| fig3be-l6-medial-inputs | reproduced (weak) | nb1 [17]: medial 0.60 and 0.57, MGv 0.26 and 0.24. It fails in both areas (medial 0.36 and 0.30) under the rule used for the L4 mice (B2). |
| fig3g-l6-overlap-caudal-bias | reproduced | nb1 [18]: A2 is 0.10 mm more caudal by the mean and 0.12 mm by the median; shared mass 0.81. This holds in all variants. Between mice p = 0.22. |
| disc-a2-l4-five-times-mgd | not_reproduced | nb1 [19]: ratios are 1.7 to 2.6 under all six readings. Only an MGd border at 0.28 with all of MGv reaches 4.7 to 5.1. My Allen CCF check gives MGd a larger share, not a smaller one (B3). |
| fig5c-rostral-mgv-cic | not_reproduced (low confidence) | nb2 [12]: CIC 0.20, and both readings fail in all 11 variants. The detector fails its own blank-channel control there, so this is not evidence against the paper (B4). |
| fig5c-mgd-shell | reproduced | nb2 [13]: shell 0.87, against 0.73 of the atlas IC volume. Rostral MGv injections also give 0.80, so the criterion discriminates poorly. |
| fig5c-caudal-mgv-like-mgd | reproduced (weak) | nb2 [14]: shell 0.91, CIC 0.09 against 0.20, distance 0.13 to MGd against 0.35 to rostral MGv, in all variants. The rostral MGv reference vector is the unreliable one (B4). |
| fig5g-mgd-cmgv-dcic | partially_reproduced | nb2 [15]: caudal MGv holds (0.59, 3 of 3 mice). MGd is a tie at 0.501, 2 of 4 mice, and falls below one half in three variants. |
| fig5e-starters-mgm-bic | reproduced | nb2 [19]: starters are present in all six mice. The strip holds 0.72 to 0.98 of the MGN-plus-strip count. Counting all sites, one mouse falls to 0.49 at 10 SD and two fall below 0.5 at 7 SD. |
| fig5f-trio-shell-input | reproduced | nb2 [16]: shell 0.89 and 0.88, CIC 0.11 and 0.13, in every variant. |
| fig5g-mgm-l6-ecic | reproduced | nb2 [17]: ECIC share of the shell 0.58, 0.51 of all IC, 6 of 6 mice. |
| fig5g-rostral-bias | partially_reproduced | nb2 [18]: the order holds (0.51, 0.37, 0.18) but the values miss 0.43, 0.20 and 0.12. A 0.1 mm caudal shift breaks the order. |
| figs8-cn-sparse | blocked (data_missing) | The archive has no cochlear nucleus images for HK210102 or MG240607. The other four mice give 0.9 to 1.1% at 15 SD, or 0.5 to 0.7% with missing sections filled in, against 0.3 ± 0.1%. |
| figs8-no-cre-control | not_reproduced | nb2 [20]: MG240910 keeps 26 green spots above 30 SD with no red counterpart. They are compact and as bright as TRIO cells. This is about 1% of TRIO density or less, but it is not "none". MG240913 looks clean. |
| fig7-cn-to-all-ic | reproduced | nb3 [8]: at least 10 cells in every mouse and division at 7 SD. Every group and division still has cells when pooled at 20 SD. |
| fig7c-cic-avcn | blocked (methods_underspecified) | nb3 [9]: AVCN 0.40 against DCN 0.39, and only 1 of 3 mice. It flips at 5 and 6 SD. Moving the nerve-root split takes AVCN from 0.18 to 0.54. |
| fig7c-dcic-cecic-dcn | partially_reproduced | nb3 [10]: caudal ECIC holds (DCN 0.46, 7 of 8 variants). DCIC is a tie (0.35 against 0.34) that flips in 4 of 8. |
| fig7b-vcn-margins | reproduced | nb3 [12]: 0.375 against 0.520 for CIC (p = 6e-13) and about 0.46 for even points. Both readings agree at all thresholds. It rests on the assumed measure, and the p value treats cells as independent. |
| fig7c-rostral-ecic-more-avcn | blocked (methods_underspecified) | nb3 [11]: 0.246 against 0.221, p = 0.63. The sign flips in 2 of 8 variants, and one of three rostral mice (0.10) is below every caudal mouse. |
| fig1g-csd-latency-l6-before-l4 | reproduced | nb4 [10]: A1 L4 against A2 L4 p = 8e-4; L6 before L4 p = 3e-7 (A1) and 1e-9 (A2); L6 against L6 p = 0.93. Stable in all variants. This is reading (b), all of L6. |
| fig1i-spike-latency-l6-before-l4 | blocked (data_missing) | Spike times are whole seconds; I confirmed this in the archive. |
| fig1jm-tone-latency | partially_reproduced | nb4 [11]: CSD medians have L6 before L4 in both areas. Reading (b) passes for A1 L6 only (1.95 ms); the mean is 1.55 ms. Spikes are untestable. |
| fig1pq-l6-preference | not_reproduced (CSD half) | nb4 [12]: directions agree, but area p = 0.050 to 0.22 and sound p = 0.31 to 0.73. Spikes are untestable. |
| fig2-l6-broad-tuning | blocked (data_missing) | Spikes are rounded, and there is one CSD per tone file, not one per frequency. |
| fig2dg-intensity | blocked (data_missing) | As above; there is no CSD per intensity. |
| figs2-l6-waveform-clusters | blocked (data_missing) | It needs spike latencies. Clustering alone is possible but does not test the claim. |
| figs3-rs-fs-broad | blocked (data_missing) | It needs spike timing. |
| fig4d-mgn-latencies | blocked (data_missing) | Spike times are rounded. |
| fig4e-caudal-mgv-slower | blocked (data_missing) | Spike times are rounded, and there is no rostrocaudal field. |
| latency-5th-percentile | blocked (data_missing) | Spike times are rounded. |
| fig4fi-mgm-two-populations | partially_reproduced | nb4 [13]: the elbow is 2 for k up to 6 and 8, but 3 or 4 for k up to 10. The boundary is 0.437 or 0.375 ms, within 0.4 ± 0.04. Response onsets are untestable. |
| figs6-bic-mgv-mgd-waveforms | partially_reproduced | nb4 [14]: 83% of MGv and 97% of MGd units exceed 0.4 ms. The BIC elbow is 3 for all units, and 2 only for 16 "good" units with k up to 6. Onsets are untestable. |
| figs5-mgv-amplitude-rate | reproduced | nb4 [15]: MGv exceeds MGd, MGm and BIC in both measures (corrected p ≤ 0.0022). Correcting for 15 pairs instead of 6 does not change this. |
| fig6d-ic-latencies | blocked (data_missing) | Spike times are rounded. |
| fig6g-rostral-ic-faster | blocked (data_missing) | Spike times are rounded, and there is no rostrocaudal field. |
| figs4-rostral-bic-thalamic | blocked (data_missing) | No TRN axon images appear in any of the seven file lists. The calbindin half could have been tested (B9). |

## B. Problems

1. **[affects a conclusion] The MGN position anchor is unchecked** (`borders._ANCHOR`, `mgn_ap`; nb1 [14], [16]).
   - "Optic tract first beside MGv = -3.00 mm" cites no source, and the 0.12 mm spacing is assumed.
   - In the Allen CCF, the optic tract label ends at -2.75 mm and is never lateral to MGv from -2.6 mm caudally. The Allen MGN also ends about 0.4 mm more rostral than the plates the paper's code uses, so I can neither confirm nor refute the anchor.
   - An error of one section decides `fig3ce` and `fig3f`. The conclusions should say the absolute border is not independently measured.

2. **[affects a conclusion] L4 and L6 mice use different cell rules** (`RULES`, nb1 [11]).
   - The L6 rule scales its threshold to local noise, which suppresses detection in the hazy MGv, the region the claim calls minimal.
   - Excluding haze is justified by the Fig. 3b legend, but no check shows that real MGv cells survive the rule. `fig3be` reverses under the other rule.

3. **[affects a conclusion] One fixed MGd border (0.36 of the height) is used at all levels** (`mgn_division`).
   - The value has no source. In the Allen CCF the height at which MGv takes over runs from about 0.33 (-2.7 mm) to 0.59 (-3.6 mm).
   - A fixed border therefore probably undercounts caudal MGd, where A2 L4 cells lie. This bears on `fig3de` and `disc-a2-l4`. The paper notes that MGv looks smaller in the Allen atlas than in histology.

4. **[affects a conclusion] The detector fails its negative control for the 001345 tracers** (nb2 [12]).
   - Rostral MGv tracer channels give 157 to 622 spots at 7 SD. Channels without a tracer give 63 to 1,288.
   - At 15 SD the figures are 8 to 106 against 12 to 622, so raising the threshold does not fix it.
   - All claims on 001345 rest on these counts. The detector does work on clean synthetic spots (139 to 146 of 150 found, none in blank images).

5. **[affects a conclusion] No-Cre spots are called autofluorescent** (nb2 [8] text, [20]).
   - The notebook's own figure shows compact green spots absent from the red channel. Their brightness (mostly 2,600 to 13,000) is in the range of TRIO cells (10th to 90th percentile 1,481 to 9,182).

6. **[affects a conclusion] Rostrocaudal fractions ignore missing sections** (nb2 [18]).
   - Fragments were dropped, and series such as MG220318 stop at -4.90 mm, so its rostral share is 0 by construction.
   - Filling in was done for the cochlear nucleus claim but not here.
   - Positions also lean on the superior colliculus landmark set at about -4.8 mm, 0.1 mm from the split.

7. **[affects a conclusion] Ties need one standard across notebooks.**
   - `fig3de` is declared blocked because open choices decide its sign. The same is true of `fig7c-cic-avcn`, the DCIC half of `fig7c-dcic`, `fig7c-rostral-ecic` and the MGd half of `fig5g-mgd-cmgv-dcic`, all listed as "tested".

8. **[does not affect a conclusion] Tone CSD trials are not those of the criterion** (nb4 [8], [11], [12]).
   - The archive describes the tone CSD as averaged "at the best frequency". The criterion asks for the best frequency and its two neighbours.
   - The notebook does not say so. The intensity readings also could not be run, and this is not stated.

9. **[does not affect a conclusion] The `figs4` block is incomplete** (nb4 [0]).
   - The notebook gives only the missing axon images as the reason. The calbindin images named in the claims file (experiment 100142355, sections 139, 154 and 162) are listed by the Allen API and were not tried.

10. **[does not affect a conclusion] Rostral BIC is never bounded** (nb2 [19], nb1 [11]).
    - The -3.5 to -4.1 mm limits are not applied, and the TRIO MGN sections have no position. "Medial strip" stands in for MGm, SG and BIC at every level.

11. **[does not affect a conclusion] Outlines without DAPI** (nb3 [0]).
    - The text says cochlear nucleus outlines were drawn on DAPI. The 10x and 20x images of HK210303 and HK210304B hold only Alexa 488 and 555, so those outlines were drawn on tracer or background signal and were not blind to it.

12. **[does not affect a conclusion] The MGN unit set is larger than the paper's** (nb4 [13], [14]).
    - The notebook clusters 143 MGm and 81 BIC units. The paper's cluster sizes sum to 105 and 47. The mismatch is not mentioned and could explain the BIC elbow of 3.

13. **[does not affect a conclusion] Spontaneous rates rest on 2 to 11 s of silence** per recording, with rounded spike times (`ephys.channels`).

14. **[does not affect a conclusion] MZMG is counted inside MGv or MGd.** The criterion asks for it to be excluded and shown separately. The notebook discloses this.

15. **[does not affect a conclusion] Weak claims-file criteria.**
    - `fig5c-mgd-shell` asks for a shell fraction above 0.5, but the shell is 73% of the atlas IC, so evenly spread spots would pass.
    - The `fig3f` tolerance equals one section step. The claims file already calls its reason weak.
    - I found no misreading of the paper in the passages I compared.

**Checks that passed**
- `anova2` and `tukey` match statsmodels, and `sink` recovers a synthetic 8.3 ms onset.
- Sound onset is stored as 0.05 s in all 16 cortical files I opened. The notebook assumes this without showing it.
- Spike times were whole seconds in all 23 NWB files I sampled across the three dandisets.
- Tracer-to-channel assignments match the READMEs and stain names.
- Each dandiset has only one published version.

## C. What I could not check

- **Hand-drawn landmarks, outlines and pial lines.** Only a few example sections are shown. Contact sheets of every section with borders and counted cells would allow it.
- **Whether counted spots are labelled cells.** A hand-counted subset per tracer, with precision and recall, would settle B2 and B4. So would the CIC, DCIC and ECIC fractions of the blank channels.
- **The -3.00 mm anchor.** A match of the MGN sections to an atlas, as done for the IC, would allow it.
- **Atlas alignment of the IC.** Eleven of 134 matches score below 0.6. Results without them, and overlays for all sections, are not shown.
- **Injected layer.** It is inferred from tracer depth. Measured depths (155 to 371 µm and 443 to 965 µm) differ from the paper's targets (320 to 360 and 700 to 800 µm). The split does give the paper's group sizes, except for one extra A2 L4 mouse.
- **Chance overlap of starter markers.** The count after shifting one channel would show how many green and red pairs within 8 µm are accidental.
- **Recording positions.** The 001420 and 001421 files I opened contain histology images of the probe track, which the notebook does not mention. They might give rostrocaudal positions, but the rounded spike times still block `fig4e` and `fig6g`.
- **Paper bar heights and p values.** The Source Data and the main-text PDF were not supplied.
