The attempt is done. 33 claims: 16 reproduced, 4 partially reproduced, 4 not reproduced, 9 blocked. The record is `attempts/calvigioni-2023-02.yaml` and the entry is `entries/calvigioni-2023/`. `tools/entry.py check` reports 0 errors, the final `all` run passes (14.4 min), and the handover was built. Nothing was committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| code-outputs-link | not reproduced |
| ed7a-unit-counts | reproduced (4,159 units; per group 1,149 / 1,415 / 984 / 611) |
| fig4e-opto-modulation-genotypes | reproduced, assumed, seed-sensitive |
| ed7bd-latency-similar | reproduced, assumed |
| fig4g-glm-units | not reproduced (2,195 units, against 1,945) |
| fig4g-tuned-unit-counts | partially reproduced, assumed |
| fig4g-opto-tuning-score | not reproduced (Esr1 is not above Ctl, corrected p = 0.65) |
| ed8h-waveform-classes | reproduced |
| ed8o-conditioned-units | reproduced (reading a) |
| ed8r-comodulated-units | reproduced |
| ed9a-pca-divergent-block2 | reproduced |
| fig4h-opto-clusters | partially reproduced |
| ed9bg-state-clusters | reproduced |
| fig4i-activity-modes | partially reproduced (part i holds, part ii fails) |
| fig4jl-pl-esr1 | reproduced |
| fig4k-decoding-pl | reproduced |
| ed9no-decoding-other-regions | not reproduced |
| fig2d-markers (data in BioStudies S-BSST1069) | partially reproduced, assumed (4 of 5 marker assignments hold) |
| fig4f-pupil-persistent, fig4f-pupil-ctl-unchanged, ed7g-eye-closing-airpuff | blocked, data_missing |
| ed1j-optotagged-tonic | blocked, data_missing |
| 11 patch-clamp, anatomy and behaviour claims | blocked, data_missing |

## 2. Dataset, assumptions and questions

**What the data show:**
- **Two mislabelled mice (rated critical).** Files 216300 and 216301 say Vglut2-cre. The paper's code table says C57BL/6J, and their response to light looks like the controls'.
- **Pupil and eye traces (major).** Only 1 of 25 files has them, an Npy mouse, so the three pupil and eye claims cannot be tested.
- **Sex (major).** 10 of 25 subjects are labelled female; the Figure 4 legend says all mice were male.
- **Light power (major).** The `opto_power` column is 0 everywhere. The light power series holds values below 1 mW, where the paper gives 6 mW in block 2 and 0.3 to 10 mW in blocks 5 to 8.
- **Minor:**
  - Session 147463 delivers light together with the block-4 air puffs.
  - Blocks 9 to 12 and some irregular blocks are not described anywhere.
  - The `quality` column holds ISI violation counts, not rates, and there is no curation label.
- **About the paper:**
  - Four mice have no units in the four mPFC subregions, so the units come from 21 mice (7 Esr1, not 10).
  - The code's published GLM outputs cannot be matched to the dataset's units.
- **Versions.** The 25 processed files are the same assets in 0.261121.1750 and in 0.230417.1502, the version the paper cites. The newer version only adds raw AP-band files.

**Assumptions, each also recorded as a question for the paper's authors:**
1. The light regressor uses the block-2 light trains only. This gives counts closest to the paper's.
2. The air-puff latency baseline is the 500 ms just before the air puff, not the second before the trial starts.
3. The BioStudies type numbers 1 to 6 follow the order in which the paper lists the six types.
4. Also asked: which rule gives 1,945 GLM-fitted units, since neither rule in the code does.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. A tuning GLM is shared by eight claims, but the protocol wants one seed per claim. I drew the shared shifts from the seed of fig4g-opto-tuning-score, and ran every dependent verdict under all five seeds.
2. For data elsewhere in an archive without versions (BioStudies), the protocol does not say how to pin it. I recorded the accession, release date and file sizes under `inputs`.
3. fig2d-markers has no criterion. I defined one from the Methods (log2 ratio of mean TPM, 20% filter), marked it as a choice and set `assumed`.
4. There is no clear kind or `about` for a finding on the paper's other deposit (BioStudies). I recorded it as `other`, about the paper.
5. Fixing one rounded number in a conclusion forces a full 15-minute re-run, because any edit makes the next run real. I re-ran twice for text fixes.

## 4. Runtime and failures

- **Time.** From 22:52 to about 00:45 UTC, under two hours. The notebook takes 14.4 min, most of it the GLM shifts and the decoding under five seeds.
- **Fixed during development:**
  - Overlapping regressors in session 147463 broke my closed-form GLM; I switched to a Newton fit from summary counts and checked it against statsmodels.
  - sklearn's default randomized PCA made the clustering non-deterministic; it now uses the full solver.
  - Thread oversubscription slowed the decoding; it now runs with one thread per worker.
- **Earlier attempts.** I saw no earlier attempt's results.
