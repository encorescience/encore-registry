The round 2 revision of `hubscher-2026-01` is done, and no outcome changed. The verifier agreed with all 29, and I found nothing that calls for a `proposed` change. The record still has 15 reproduced, 10 partially reproduced, 2 not reproduced and 2 blocked.

The entry ran from a clean environment (notebook 90 s) and its check gives 0 errors. Nothing is committed or pushed.

## More outcomes marked `assumed` (5 before, 14 now)
A new notebook table gives each claim's outcome under every artefact limit, baseline length and ARM (anorectal manometry) period length tried. An outcome is now marked `assumed` if a choice the paper leaves open would change it.
- **Asked for or suggested by the verifier:** `no-level-difference-except-cmg-hr` and `arm-no-sbp-hr-correlation`.
- **Added by the same rule, not reviewed by the verifier:**
  - `fig2b-arm-sbp-mean`
  - `fig3d-sbp-hr-correlation`
  - `no-sex-difference`
  - `no-ais-difference`
  - `fig4b-cmg-hr-by-level`
  - `symptoms-cmg-percent`
  - `questionnaire-bowel-more-symptoms`

`fig4b-cmg-hr-by-level` stands out: four of the 11 other settings would make it reproduced.

## Corrected
- **Unsupported or incomplete statements:** I corrected every one the verifier listed, in the notebook, record and README. For `no-symptoms-above-60`, one participant is enough to change the outcome on B3, while B1 and B2 need three.
- **Omitted evidence:** the notes on `cmg-pressure-most-common-trigger` now include the 30 s variant that favours the claim.
- **Baseline finding:** it now names the other claims that depend on the baseline.

## Added
- **Questionnaires:** every form is now shown.
  - The verifier's worry about missed "Chills" circles changes no count.
  - A121's bowel form was wrongly scored as circled, so that count is 16 by eye, not 17. No outcome uses it.
  - Two bladder forms have handwritten signs the scoring cannot see. Counting them gives 18 for `questionnaire-only-stop-reasons`, which is within tolerance, but the claim stays blocked because 13 of those 18 have no typed stop reason.
- **Question for a reader:** `questions/hubscher-2026.yaml` asks whether the arm cuff reading should be a baseline. As the main baseline it would make `fig3abc-cmg-arm-comparable` and `upper-cervical-less-hr-reduction` reproduced.
- **Critical finding (A243):** the verifier agreed with the rating, and this is recorded.

## One point where I differ from the report
It gives A128's "Chills" score as 0.00, but the printed table has 0.46, so that circle was detected. The response in the record says so.

## Not done
- **B2 before the catheters:** the data cannot show this, so it stays an assumption.
- **B254 and B208:** the data cannot settle whether their notes beside "Normal" count as symptoms. Counting either would make the bowel claim reproduced, so this is now a question for the paper's authors.
