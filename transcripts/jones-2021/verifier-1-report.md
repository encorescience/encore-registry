**A. Outcomes (42 claims, as listed in `jones-2021.yaml`)**

| Claim | My outcome | Reason |
|---|---|---|
| fig1-tables1-expression | blocked (data_missing) | I checked the archive API. The version has 572 assets, all NWB files, and each lists only position, LFP and units (spike times). It holds no histology. |
| figs1ef-exvivo-cno | blocked (data_missing) | The same archive check finds no slice recordings. |
| fig2ef-csd-sr | partially_reproduced | Cell 17: PV source and sink increase (p 2.5e-14, 5.8e-11) and SST sink increases (p 0.0012, Holm-significant). SST source has p 0.0026, above 0.05/24, so it fails. Both genotype tests are non-significant, as claimed. That is 3 of 4 treatment effects. Cohort 1 is not affected by problem 1. |
| fig3b-mua-during-swr | not_reproduced | Cell 19: all six tests are non-significant, both as deposited and after moving spikes onto the LFP clock. Problem 3 affects this claim. |
| fig3c-swr-rate-bidirectional | not_reproduced | Cell 21: SST shows no decrease (p 0.55 and 0.69) and the genotype test has p 0.74 to 0.82. PV increases only under the all-log reading. |
| fig3d-swr-chains | not_reproduced | Cell 23: PV p 0.026, SST p 0.068, neither significant. The criterion's own definition, which the notebook ran as a variant, gives p 0.016 and 0.042, also not significant. |
| fig3e-swr-length-sst | not_reproduced | Cell 25: SST p 0.0032 is not significant, PV decreases significantly, and the genotype test has p 0.032. |
| swr-longer-100ms-sst | not_reproduced | Cell 27: CNO is higher (p 0.011), but the values are 34.0% and 37.1% against 38.5% ± 3.85 and 49.6% ± 4.96 under every reading. Only 14 mice are paired. |
| fig3f-swr-frequency-pv | reproduced | Cell 29: PV increases (p 4e-6) and SST is not significant (p 0.024). |
| fig3g-sw-amplitude-pv | partially_reproduced | Cell 31: PV increases, but SST also increases significantly (p 5e-4) and the genotype test has p 0.78. The result is the same at every CA1-sr site. |
| figs2a-swr-size-pv | reproduced | Cell 33: PV decreases (p 1.7e-5). |
| tables2-fast-ripples-pv | blocked (data_missing) | The LFP is 1 kHz (cell 5) and filtered at 0.1 to 300 Hz. Mean file size of about 170 MB rules out 30 kHz raw data, and units hold spike times only. No part can be tested. |
| tables2-detection-unchanged | reproduced | Cell 35: all ten tests have p ≥ 0.20. |
| tables2-rest-sg-pv | partially_reproduced (notebook: not_reproduced) | Cell 37: every PV part holds under both readings (CA1 mean p 0.0005; SD in CA1, CA3, DG p ≤ 0.035). SST means change in CA3 (p 0.0006) and DG (p 0.03), so the SST half fails. The criterion defines no partial outcome. Values are about 1000 times the paper's (problem 7). |
| fig4d-swr-sg-power-pv | not_reproduced | Cell 39: PV is up in CA1 only, SST is up in CA1 (p 8e-4), and the CA1 genotype test has p 0.86. |
| fig4e-swr-sg-coherence-pv | not_reproduced | Cell 41: all tests have p > 0.13. |
| figs2cd-sg-predicts-sw-frequency | not_reproduced | Cell 43: no reading gives both correlations p < 0.05. The frequency correlation has R² ≤ 0.07 against 0.44. |
| ca3-swr-overlap | not_reproduced (narrowly) | Cell 45: 33.33% against a tolerance floor of 33.46%; pooled 32.66%. The choice of CA3 site was not varied (problem 10). |
| figs3-ca3-swr-pv | not_reproduced | Cell 47: at most 1 of 6 tests holds under either CA3 reading. |
| figs3c-ca3-swr-rate-sst | not_reproduced | Cell 47: no SST increase under either reading. |
| figs3-dentate-spikes | not_reproduced | Cell 49: neither rate decrease and neither PV length or amplitude effect is significant. The two "MUA unchanged" parts rest on misaligned spikes (problem 3). |
| fig5b, fig5d, fig5e, fig5f, fig5g, fig6b, figs4e, fig6e, fig6f, fig6g, fig6h, figs4h, figs5-theta-power-ca1, figs5-theta-coherence-frequency (14 claims) | blocked (metadata_insufficient) | All run data come from cohort 3, whose CNO contrast the deposit confounds with a 17 to 20 day gap (problem 1). On the deposited labels the notebook gets reproduced for fig6f and figs5-theta-coherence-frequency, partially_reproduced for fig6g and figs4h, and not_reproduced for the rest. |
| running-speed-unchanged | blocked (metadata_insufficient) | This is a cohort-3 contrast (problem 1). On the labels as deposited, p is 0.0425 with run periods only and about 1e-5 over whole sessions, so the notebook says not_reproduced. |
| tables4-genotype-baseline | partially_reproduced | Cell 83: 3 of 4 tests are Holm-significant in the stated direction (CA3 SG frequency p 0.0027 fails) and all 8 means are within tolerance. It uses vehicle sessions only, so it depends on those labels. |
| figs6-double-like-pv | blocked (metadata_insufficient) | The exceptions are run features (cohort 3). The rest part can be tested and is consistent: no PV vs P/S rest test is significant (cell 77). |
| figs6-double-unlike-sst | not_reproduced | The rest part can be tested and fails: none of the 3 rest SST vs P/S tests (SW amplitude p 0.91, CA1 SWR-SG p 0.57, SWR frequency p 0.013) is significant (cell 78). The run part is blocked. |
| figs6-empty-vector-control | blocked (metadata_insufficient) | All 8 empty-vector mice are cohort 3. The 11 significant "treatment" effects the notebook finds for them (cell 79) are themselves evidence of the confound. |
| tables6-sex-swr-size | not_reproduced | Cell 85: SWR size is 7.74 in females and 7.83 in males (p 0.64). |
| sex-stratified-effects | not_reproduced | Cell 87: the rest exception (SST SW amplitude) has no sex interaction (p 0.11; both sexes increase). The run exceptions are cohort 3, and Table S7 is unavailable. |

**B. Problems**

1. [affects a conclusion] Cohort 3's treatment labels are confounded with time. Cell 10 shows sessions 1 to 3 labelled vehicle and 4 to 6 labelled CNO for every mouse, where the paper describes daily alternation. I queried the archive API: all 28 cohort-3 home cage mice have sessions 1 to 3 on three consecutive days and 4 to 6 on three consecutive days 17 to 20 days later (for example Basil: 06-27/28/29 and 07-15/16/17). Track start times all fall on 2018-07-11 within minutes of each other, so they are placeholders. The notebook uses these labels for every run claim, the empty-vector control, and about 40% of the rest mice. It runs no cohort-2-only rest variant. In cell 39 (fig4d), CNO sessions are z-scored against a vehicle session about 2.5 weeks earlier, not the day before as the Methods say.
2. [affects a conclusion] Four cohort-2 mice (Beverly, Worf, Picard, Riker) have only CNO-labelled sessions, numbered 8 to 17 and recorded in February and March 2017 (cell 9). They stay in every LMM in cells 13 and 15, contributing CNO data with no vehicle baseline. There is no variant without them, and they drop out of the paired tests (14 mice, not 16).
3. [affects a conclusion] MUA spike times are not on the LFP clock. Cell 7 gives a median lag of -121 ms, and a correlation of 0.027 at lag 0 against 0.35 at the peak. Only fig3b got a realigned variant; CA3 SWR MUA and dentate-spike MUA use misaligned spikes. `process_session` reads the LFP `starting_time.attrs["rate"]` but never the `starting_time` value, which may be the cause.
4. [affects a conclusion] Position does not line up with the LFP. In cell 5, the lag at which CA1 theta amplitude best follows speed has a median of -1.7 s, and only 36 of 170 track sessions fall within 1 s. Some position tracks end up to 2160 s before the LFP does, and `rest_mask` and `run_mask` (`np.interp`) carry the last velocity forward over untracked LFP. No correction or variant was run.
5. [does not affect a conclusion] In cells 22 and 23, the main chain measure counts both members of a chain, but the criterion defines a SWR as in a chain only when the next SWR follows within 200 ms. The criterion's definition was run only as a "variant", and cell 23's text calls it "the code's indicator", contradicting cell 22. It is not significant either way.
6. [does not affect a conclusion, could for fig2ef] The claims file names a 5 SD variant for chains, size, frequency, SW amplitude, CSD and SWR-coincident SG. The notebook ran it only for rate and length (cells 21, 25). For fig2ef, SST source p = 0.0026 is close to the 0.00208 threshold.
7. [does not affect a conclusion] The LFP `conversion` attribute is never read, and the helper assumes µV. Rest SG power comes out about 1000 times the paper's values (cell 37). The tests themselves do not depend on units.
8. [does not affect a conclusion] The `lmm_genotype` docstring says the models differ by 6 identifiable parameters; I count 5. The p-values use df 9, as the paper does. I checked `lmm_treatment` against statsmodels MixedLM (ML, random slope) on synthetic data: same coefficient (0.62855) and same log-likelihood, F 6.71 against z² 6.68. The LRT agreed with an upper-bound fit, and `holm` and `modulation_index` gave the right answers on test cases.
9. [does not affect a conclusion] In `_rest`, the 16-site noise rule applies the trigger site's absolute 5 SD threshold to every site, not each site's own SD. The number of SWRs it drops is never printed.
10. [could affect ca3-swr-overlap] The `interneurons.py` docstring says the MUA site is the one labelled "mua", but the code picks the site with the most spikes in each session. These agree in only 274 of 510 CA1 sessions and 142 of 510 CA3 sessions. The labelled-site reading, for both the MUA site and the CA3 SWR site, was not run, and ca3-swr-overlap misses tolerance by 0.13 points.
11. [unverified] `sites()` takes the first label containing "pyr 1" as the SWR site. That would also match a "ca3-pyr 1" label, and cell 5 checks only that some match exists, not that it is in CA1.
12. [does not affect a conclusion] Smaller points:
    - In `_rest`, the last 1-min rate bin of each session is shorter than 60 s but is divided by 60.
    - SWR-locked windows start at the extended event start, not at threshold crossing.
    - Run instantaneous frequency uses one site per region.

**C. What I could not check, and the output that would settle it**

- The LFP `starting_time` value, the first position timestamp and the first unit spike time in a few files (problems 3 and 4).
- The LFP `conversion` attribute.
- Each session's electrode labels next to the sites chosen for SWRs, CA3 SWRs and MUA (problems 10 and 11).
- Rest-family results on cohort 2 only, with and without the four CNO-only mice. This would decide whether the rest outcomes stand apart from problems 1 and 2.
- Per-session treatment labels with dates for cohorts 1 and 2, to confirm they alternate.
- How many SWRs the 16-site rule removes (`swr_noise`).
- The 5 SD variants named in problem 6.
