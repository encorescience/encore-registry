I finished the attempt on zhu-2023 (DANDI:000572, version 0.230826.0140, the version the paper cites and the only published one). Of the 42 claims, 12 were tested and 30 are blocked because the data are not in the dataset. The entry is at `entries/zhu-2023`, the record is `attempts/zhu-2023-02.yaml`, and the check, the clean run and the handover all passed. I did not look for the earlier attempts and did not come across any of their results.

### 1. Outcome per claim

| Claim | Outcome |
|---|---|
| methods-recording-yield | reproduced; rests on an assumption (each of the probe's two shanks counts as a penetration, giving 528) |
| methods-expert-performance | reproduced (76.9% ± 7.7% against 78.55% ± 6.83%) |
| fig2e-selective-counts | partially reproduced (order holds; 27/101/271 against 42/134/402) |
| ed4c-preference-counts | not reproduced (157 right / 168 left against 248 / 289) |
| fig2e-selectivity-dynamics | partially reproduced (parts 1 and 2 hold under reading T b; part 3 needs unit regions) |
| fig2e-response-collapse | partially reproduced (lobule part untestable) |
| ed4fg-ramping | reproduced |
| methods-purkinje-count | partially reproduced (250 cells; no split by region possible) |
| ed9b-few-cs-selective | not reproduced (13 of 250 = 5.2%, against a 5% bound) |
| fig7c-six-cs-types | not reproduced (best k = 2, one outlier cell; six is never best) |
| fig7c-cs-correct-error-same | reproduced; seed-sensitive (2 of 5 seeds give one significant test) |
| fig5c-cerebellar-selectivity-abolished | partially reproduced; rests on an assumption; seed-sensitive (effect meets the criterion, 53 cells against 88) |
| The other 30 claims (anatomy, MouseLight, unit regions, video, optogenetic map, ALM recordings) | blocked, data_missing |

### 2. Dataset, assumptions and questions

**What the dataset holds.** 264 task files from 36 L7-cre mice (1,451 cells, of which 250 are identified Purkinje cells) and 25 passive files from one Sim1 mouse (the paper used two). It has no CCF positions for units, no anatomy, no video, no ALM recordings and no behaviour-only mapping sessions. The spike and trial clocks agree: selective cells jump from 89 to 264 at the go cue, and stay near the false-positive level with shuffled labels.

**Findings recorded:**
- **Critical:** two Sim1 recordings are deposited twice under different file names (29 cells counted twice).
- **Critical:** in one file, units 1 and 2 are the same Purkinje cell (99.6% of spikes shared).
- **Major:** the PhotostimulationType description in all 289 files describes ALM photoinhibition, which none of these experiments is.
- **Major:** the 1,466 units without complex spikes are labelled `PCSimpleSpikes`, although the paper says their cell type could not be inferred.
- **Major:** the laser power trace is labelled mW but peaks near 0.14 in 51 files and near 1.7 in 97.
- **Major:** no unit positions; the ALM, mapping, video and anatomy data are missing.
- **Minor:** cell, session and penetration counts differ from the paper; 2,173 trials marked GoodTrials have no outcome; one mouse's files have a 1.2 s delay where the paper gives 1.3 s.

**Assumptions:**
- A penetration is one probe shank (the paper's 542 is exactly 2 × 271 sessions).
- For Fig. 5, the photostimulation recordings stand in for the conjunction regions. Two readings were run: all photostimulation sites, or only the simplex, Crus and lobule VII sites.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How are penetrations counted?
- How were the 88 Fig. 5 neurons selected and assigned to regions, and how was each trial's photostimulation epoch recorded?
- Which units and trials give the Fig. 2e counts, and what normalisation was used for the CS z-scores of Fig. 7c?

**Questions asked of a reader:** none.

### 3. Where the protocol was unclear

1. **Criterion only partly testable.** There is no rule for a criterion with a part the data cannot test (lobules, intermingling). I used `partially_reproduced` when the testable parts held and said so in a deviation.
2. **Missing positions: which block reason.** `data_missing` and `metadata_insufficient` both seemed to fit for unit positions that are absent while the spikes are present. I used `data_missing`.
3. **`measured` for partly testable values.** For a claim with four expected values of which only one is testable (methods-purkinje-count), I recorded a single number.
4. **Severity of a wrong description.** The PhotostimulationType text is wrong, but the laser trace shows the truth, so it is unclear whether it is critical. I rated it major.
5. **Development cache.** To develop on the subset quickly I saved the streamed spikes and trials (not the NWB files) in a temporary directory. Nothing in the entry reads it; the notebook streams everything. You may want to confirm this fits "do not download".
6. **Clean-run stamp.** Removing `__pycache__` after the run did not invalidate the stamp. I confirmed `run` reuses the executed copy.

### 4. Runtime and failures

The notebook takes about 21 min, 13 of them streaming the 289 files, with 1.9 GB peak memory. Nothing failed in the final runs. The session lasted from 22:34 to about 00:52 UTC, well before the 02:49 cut-off.
