The Racz et al. 2025 reproduction attempt is finished: from the raw EEG, 6 of the 16 claims are reproduced, 6 partially and 4 not. The entry ran in a clean environment, `check` gives 0 errors, and the handover is written. Nothing is committed.

## 1. Outcomes

Measured values use filter reading (a), a 4th order Butterworth design run forward and backward. Reading (b) is a 2nd order design run the same way. HC are controls and SZ are patients.

| Claim | Outcome | Main evidence |
|---|---|---|
| `table1-groups-matched` | Reproduced | No group difference; education p = 0.264 (n = 29 patients) |
| `table1-clinical-characteristics` | Reproduced | All six means are within 10%; CPZ 410.5 against 394.16 |
| `methods-rejected-components` | Partially reproduced | No group difference, but 18.8 components removed against 26.55 |
| `fig1-representative-slopes` | Not reproduced (assumed) | The high range is steeper at F5 too |
| `fig3-bimodality-hc` | Partially reproduced | 55 channels against 36 |
| `fig3-bimodality-sz` | Partially reproduced | 55 channels against 35 |
| `fig3-bimodality-topography` | Not reproduced (assumed) | Every channel is significant, so no region stands out |
| `mean-slopes-no-group-difference` | Reproduced | Smallest adjusted p = 0.377 |
| `broadband-no-group-difference` | Reproduced | Smallest adjusted p = 0.925 |
| `fig4-da-variability-reduced` | Partially reproduced (seed sensitive) | 0.1300 against 0.1008; p = 0.026, adjusted 0.087 |
| `fig4-vn-tendency` | Reproduced (seed sensitive) | 0.1368 against 0.1074; p = 0.029 |
| `fig4-sm-tendency` | Not reproduced | p = 0.096; above 0.05 in all ten seed runs |
| `fig4-val-fp-dmn-not-significant` | Partially reproduced | Pattern holds; the SZ mean in DMN is out of tolerance |
| `fig4-topography` | Partially reproduced (assumed, seed sensitive) | Parieto-occipital holds, left frontal does not |
| `figs1-low-range-variability-no-difference` | Reproduced | Smallest adjusted p = 0.563 |
| `fig5-da-variability-panss-positive` | Not reproduced | r = -0.245, p = 0.193, against r = -0.399 |

**The authors' own preprocessed EEG gives the paper's EEG statistics to the printed digits.** The exception is the number of removed components. The gaps above therefore come from preprocessing, meaning the filter and which ICA components are removed.

## 2. Findings, assumptions and questions

**Dataset**
- **Duplicate recordings (critical):** `sch_002` and `sch_021` hold byte-identical recordings, and so do `sch_108` and `sch_110`. The first pair are both in the paper's sample, so its 30 patients have 29 distinct recordings.
- **Suspect medication row (major):** the doses of `sch_027` are those of `sch_001` plus one, probably a spreadsheet fill error. This is not proven.
- **Minor:**
  - Education is missing for `sch_046` and the CPZ dose for `sch_050`.
  - Six coffee and cigarette entries are stored as dates.
  - AF7, AF8 and AFz are named in the Methods but are in no recording.
  - The record has no README, group labels, participant list or epoch list.

**Paper and code**
- The authors' preprocessed files did not go through the Butterworth filter the Methods describe.
- Those files show 27.59 components removed on average, where the paper prints 26.55.
- CPZ doses in the authors' table are shifted by one row for `sch_026` to `sch_031`. Correcting this does not remove the Figure 5 result in their data (r = -0.415).
- Their table fills the two missing values, which the paper does not mention.

**Assumptions**
- "Roughly equal" slopes (Figure 1) means not significant by the Figure 3 test.
- Scalp regions follow the electrode names.
- Filter reading (a) is adopted for `fig4-topography`; reading (b) would give "reproduced".

**Questions for the authors**
- Which filters produced the published results, and was there a high-pass?
- Does "4th order" mean the design, or both passes together?
- What was the ICA seed?
- Which channels form each region, and how was "most prominent" judged?
- When are two slopes "roughly equal"?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear or missing something

1. **Seeds:** the rule is one seed per claim, but one ICA serves most claims. I used the seed of `methods-rejected-components` for all, plus four more.
2. **Streaming:** the suggested 1 MB blocks triggered Zenodo's rate limit (error 429). I used one ranged request per recording.
3. **Checksums:** a zip that is only partly read cannot be checked against its MD5. I used the CRC for files read whole; the partly read recordings had no checksum, only the comparison with the authors' epochs.
4. **Count claims:** there is no rule for when the effect holds but the count is out of tolerance. I recorded these as partially reproduced.
5. **Authors' preprocessed data:** the protocol does not say how to weigh an exact match from their files against a failure from raw data. The outcome is the raw result, with theirs shown beside it.
6. **Duplicates:** counting each recording once conflicts with a criterion fixed at 30 patients. I kept the 30 and also show the result without either duplicate.
7. **Unproven errors:** no severity is defined for a likely but unproven data error. I used major and said it is unproven.
8. **Split readings:** there is no rule for when two readings give different outcomes and neither is clearly better supported. I adopted (a) as a stated assumption.
9. **Runtime:** "under ten minutes" is not compatible with five ICA seeds and two filter readings on 61 recordings.

## 4. Runtime and failures

- **Final run:** 42 minutes, against 45 declared. All its numbers match those in the conclusions.
- **Failed first run:** it was cut off at one hour. NumPy loaded before the one-thread setting took effect, so the four worker processes overloaded the CPUs. I fixed this at the top of the notebook.
- **ICA check:** I compared my ICA port with MNE's (median r = 0.997) before its last changes, a bias term and speed-ups, and did not repeat the comparison.
- **ICA step limit:** in the variant with the authors' filters, 33 of 61 ICA runs hit the step limit, so its component counts are less certain.

The entry is in `entries/racz-2025/`, the record is `attempts/racz-2025-01.yaml`, and the handover is in `executed/racz-2025/handover/`.
