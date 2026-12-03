I did steps 1 to 5 of the Author section and built the handover (step 6). `tools/entry.py all` passed with 0 errors, and the notebook runs in 146 s. Nothing was committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| table1-sample | Reproduced. Ages and sex come only from the dataset's own summary file. |
| time-sleep-staging, time-leg-movements, time-respiratory, time-arousals, time-altogether, time-task-ranking, time-gain-ranking | Blocked, data_missing |
| kappa-sleep-staging | Reproduced |
| kappa-leg-movements | Reproduced |
| kappa-leg-movements-wake-sleep | Reproduced |
| kappa-respiratory | Reproduced |
| kappa-apneas-hypopneas | Reproduced, resting on an assumption |
| kappa-arousals | Reproduced |
| kappa-task-ranking | Reproduced |
| icc-trend | Partially reproduced |
| icc-sleep-indices | Partially reproduced |
| icc-leg-movement-indices | Reproduced |
| icc-respiratory-indices | Partially reproduced, resting on an assumption |
| icc-arousal-index | Reproduced |
| table4-index-distributions | Partially reproduced (16 of 20 medians) |

Every kappa in Table 3 matches the paper to within about 0.003, effect sizes included. The ICCs and p-values for SE, SOL, LMI, PLMI, AHI, AI, HI and ArI match to within a few thousandths.

## 2. Dataset, assumptions and questions

**What I found about the dataset:**
- **No scoring times.** The paper says each scoring's active time was logged, but no file holds them. This blocks all seven time claims (major).
- **No oxygen desaturation events,** so ODI cannot be computed (major).
- **Arousal task hypnograms differ between settings.** The 60 semi-automatic scorings carry a pre-filled hypnogram that differs from the manual and auto files in 6 to 15% of epochs. The paper says the same clinical hypnogram was used in both settings and could not be changed. I rated this major; its effect on the ArI ICC is below 0.002.
- **Minor:**
  - Three scorings edited the pre-filled hypnogram they were not allowed to change.
  - Many annotations are linked to channels that are not in the PSG files, and 27 leg movements are linked to non-leg channels.
  - The .txt annotation files round onsets to 0.1 s after 10000 s; the .edf files keep milliseconds.
  - Age and sex are only given as group summaries, not per recording.
- **Checks that passed:** file counts, lights markers, sampling rates and the distinctness of the 20 PSGs all match the description. The scored events line up with the leg EMG, nasal pressure and EEG at shift 0 in all 120 scorings checked. For sleep staging, the shared clock is consistent with the signals but not shown for SN4.

**Assumptions (each recorded with `assumed: true`):**
- **kappa-apneas-hypopneas:** "Central hypopnea" events count as hypopneas, which is the AASM convention. Without them, Cohen's D falls outside tolerance.
- **icc-respiratory-indices:** events count only when they start during sleep (reading b). Under reading (a), the AI test gives p = 0.083, not significant.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- **WASO definition.** The paper's values match total wake in time in bed (TIB minus TST), which includes sleep onset latency.
- **Central hypopneas.** Counting them gives the paper's kappa rows; leaving them out gives its AHI and HI values exactly.
- **Which events count** for the event indices: all of time in bed, or sleep only.
- **Cohen's D and undefined kappa.** The mean paired difference over its SD, with kappa set to 1 when neither scorer marked an event, reproduces Table 3 exactly.

**Question to a reader** (in `questions/alvarez-estevez-2022.yaml`): should the WASO readings in the claims file include TIB minus TST? Under the file's two readings, the WASO ICC is 0.914 against the paper's 0.99. As TIB minus TST it gives the paper's medians and ICCs, with p = 0.050 (0.0498 to 0.0512 depending on edge epochs) against the paper's 0.0481.

## 3. Where the protocol was unclear

1. **Partial outcomes outside the criterion's partial clause.** For icc-sleep-indices and icc-trend the criterion's partial clause does not cover what I found. I used the protocol's general definition ("holds only in part") and recorded that as a deviation.
2. **Claims with an untestable part.** ODI could not be tested within icc-respiratory-indices and table4. There is no blocked status for part of a claim, so I recorded partially_reproduced and said in the notes that every testable part holds.
3. **`measured` cannot hold a missing value.** The schema allows no nulls, so I left `measured` out for the two claims involving ODI and put the numbers in the notes.
4. **A reading the claims file does not list.** I found that the paper's WASO matches a reading the claims file does not list. Step 1.6 lets me run more readings, but choosing one because it matches the expected number would be circular. I judged the claims as written, showed the variant, and asked a reader.
5. **Paper predates the dataset.** The paper (2022) cites no PhysioNet version; it deposited its scorings as its own supplement S5 on PLOS. I pinned 1.0.0, the only version, and did not read S5, since it is not in an archive the registry reads.
6. **Severity of an unsettled finding.** The arousal hypnogram mismatch cannot be settled from the files (which hypnogram is the clinical one, or which the scorers saw). I rated it major, the cap the protocol sets for such cases.

## 4. Runtime and failures

The work took about 40 minutes (02:37 to about 03:15 UTC). The notebook runs in 146 s and reads all 500 scoring files and the 20 PSGs, about 2.7 GB streamed, with SHA-256 checked. One PSG transfer was cut short during development, so the helper now retries up to three times before raising an error. Nothing else failed.
