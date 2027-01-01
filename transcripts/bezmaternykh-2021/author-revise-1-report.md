The round-1 revision of `bezmaternykh-2021-01` is finished. Two outcomes changed, and the attempt now stands at 5 reproduced, 5 partially reproduced, 37 not reproduced and 0 blocked, with 24 marked `assumed`. The full run passed with 0 errors (3043 s). I edited some record notes after that run, and the entry check still gives 0 errors.

## Outcomes
- **Changed to not reproduced:** `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations` were partially reproduced. These were the only two outcomes the verifier disagreed with. The one supporting correlation in each involves IC12, which was not recovered (r = 0.01 with its template). The NFB one also rests on only 3 patients.
- **New rule behind this:** a significant result now counts as support only if both matched components correlate at 0.1 or more with the paper's template or described region. I added this rule after seeing results, and the entry says so.
- **Same outcome, now `assumed`:** `s2-cbt-no-change-correlations`, because exact p-values would make it reproduced in the main reading.
- **Kept, with the dependence stated:**
  - `s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13` would be reproduced with direct normalisation.
  - `s2-dmn-ecn-unrelated-to-outcome` would be reproduced with exact p-values in the main reading.
  - `no-result-survives-correction` would be reproduced under the paper's own correction bounds.

## Added or corrected
- **Checks on the data:** registration quality before and after, with figures, and a variant without sub-45.
- **Component matching:** full component-by-template tables, and maps of every component on both normalisation routes.
- **Sensitivity of outcomes:** lags without detrending, exact p-values, and a section on what the outcomes rest on. A stricter "fair matches only" rule would turn TR 1-3, CBT 1-3 and the ZSRDS claim into not reproduced.
- **Text:** the notebook conclusions, summary and README match the new numbers.
- **Record:** round 1 is under `verifications`. Findings keep their order, with a small addition to finding 11 and two new ones at the end: 19 (p-values in small groups) and 20 (a request for the group maps).

## Not done
- **Side-by-side run with GIFT and the FNC toolbox:** both need MATLAB, and the FNC toolbox is no longer available for download. Differences from the original software remain untested.
- **"Same MD5" wording:** I kept it, because the OpenNeuro file id contains the MD5. The notebook now prints one as evidence.
- **Small numeric drift from the first run (4th decimal, component order):** I think this comes from multithreaded linear algebra, but did not test that. The notebook now uses one thread, and two later runs gave identical claim results.
- **Questions file:** I did not create one, because the verifier found no misreading that changes an outcome.
- **Verifier handover package:** I did not rebuild it.

The claims file is untouched, and nothing is committed or pushed.
