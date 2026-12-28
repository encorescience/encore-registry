# Reproduction attempt: settell-2021 (Settell et al. 2021, SPARC:252 version 1)

Steps 1 to 6 are done. The final check has 0 errors, the clean run passed, and the handover is written to `executed/settell-2021/handover`. Of 22 claims, 7 are reproduced (one under an assumption), 4 partially reproduced and 11 blocked. I did not verify my own work, and I did not commit or push.

## 1. Outcome per claim

| Claim | Outcome | Basis |
|---|---|---|
| fig1-bimodal-paired-histology | reproduced | by eye |
| fig1ij-3d-reconstruction | reproduced | by eye |
| fig2-nodose-hypoechoic | reproduced | by eye |
| fig2cd-nodose-histology | reproduced | by eye |
| fig4a-sln-visible | reproduced | by eye |
| fig7-undissected-tissue | reproduced | by eye |
| table1-best-location | reproduced, assumed | 6:18, 5:13, 10:12 against 6:45, 5:00, 10:15 |
| bimodal-along-cervical-vagus | partially reproduced | 3 of 6 subjects (Cadavers 1 and 2, Live 1) |
| trace-afferents-to-cuff | partially reproduced | 2 of 3 cadavers; Live 1 only to about plane 300 of 593 |
| resolution-independent-of-state | partially reproduced | by eye |
| fig567-bimodal-confirmed-histology | partially reproduced | 2 of 3 cadavers |
| fig3-live-cadaver-fascicles | blocked, data_missing | live and post-mortem pair not shared |
| fig4b-rln-visible | blocked, data_missing | recurrent laryngeal nerve scan not shared |
| fig4-fewer-fascicles-in-branches | blocked, data_missing | same scan; the superior laryngeal half holds (3 to 7 profiles against 18 to 34) |
| table1-average-subjects-1-2 | blocked, data_missing | volunteers' answers not shared |
| table1-average-subject-3 | blocked, data_missing | same |
| fig56-five-of-six-traced | blocked, data_missing | same |
| fig56-average-in-sensory-region | blocked, data_missing | same |
| fig56-clustered-one-outlier | blocked, data_missing | same |
| fig7-four-of-six-correct | blocked, data_missing | same |
| fig7-average-in-sensory-region | blocked, data_missing | same |
| fiducial-distances | blocked, metadata_insufficient | no plane spacing and no photographs |

**Fragile result:** table1-best-location depends on the assumption and on the segmentation.
- **Reading used:** the point nearest the mid-point of the sensory mode. All three subjects fall within tolerance in 5 of 9 segmentations.
- **Other reading:** the point farthest from the nearest motor fascicle gives 6:51, 5:28 and 9:15. It fails for subject 3, and in none of the 9 segmentations do all three pass.

## 2. The dataset, assumptions and questions

**Dataset**
- The subject numbers in `subjects.xlsx` contradict the slide dates and the scanner screen text (major).
- There is no plane spacing or pixel size, and no scale for the live scans (major).
- Three of the four slides are mirrored relative to the figures, and this is not documented (major).
- Missing (major):
  - the volunteers' answers
  - the live and post-mortem pair
  - the recurrent laryngeal nerve scan
  - the photographs
  - the nodose slides of Cadavers 2 and 3
- Experiment dates appear to be exchanged between live and cadaver subjects (minor).
- The Cadaver 2 video and volume are different recordings (minor).

**Paper**
- The Figure 1 legend names Cadaver Subject 1, but the images match Subject 2.
- Three methods are not described: the best-location rule and clock-face fit, how distances were measured, and the planes, observer and rule used for bimodality.

**Assumptions**
- The best location is the mid-point of the sensory mode, as above.
- The clock face, the line dividing the modes and the slide orientation were read from the printed figures.
- I matched the printed panels to slides and planes during preparation, not in the notebook. The entry says so.

**Questions for the authors**
1. What rule and clock-face fit gave the best locations?
2. What is the plane spacing, and how were distances measured?
3. Which planes were judged for bimodality, by whom and by what rule?
4. Which subject numbering is correct, and which subject is in Figure 1?
5. Can the missing files be shared?

**Questions to a reader:** none.

## 3. Protocol points

1. **By-eye claims:** there is no guidance for an agent judge who has already seen the figures. I judged by eye, showed the images and stated this.
2. **By-eye marks:** it is unclear how they fit the "No embedded numbers" rule. I kept them in `vagotopy.py` with their origins.
3. **Figures:** they are not under `paper/`, though several criteria depend on them. I read them at PubMed Central.
4. **Parameters from printed figures:** these cannot be derived in the notebook. I disclosed them as figure-derived.
5. **Two-part criteria:** there is no rule for when one half lacks data (fig4-fewer-fascicles-in-branches). I blocked the claim and reported the other half.
6. **Criteria without a "partial" clause:** trace-afferents-to-cuff and resolution-independent-of-state have none. I used partially reproduced and gave the reason.
7. **Several readings:** the reader's "matches under any reading" conflicts with the author's "the outcome they all give". I recorded table1-best-location as reproduced with an assumption.
8. **Severity:** it is not clear how to rate the subject-number conflict, which the files themselves reveal. I rated it major.
9. **Seed and session rules:** they are written for DANDI-type data. No random numbers are used, so I treated the seed rule as not applicable.

## 4. Runtime and failures

- The final clean run took 294 s, and the notebook itself reports 4.8 min.
- One development run failed when an S3 connection dropped while reading the 105 MB video. Reads now retry with back-off.
- The automatic tracer lags in Live 1, so by-eye marks are used there, as the entry states.
- The segmentation counts include some small pieces that are not fascicles, listed as a deviation.
- `git status` shows sandbox placeholders at the repository root (such as `.bashrc`, `.mcp.json` and `scripts`). They are not part of the entry. The workflow should stage only `attempts/settell-2021-01.yaml` and `entries/settell-2021/`, plus the handover if it is meant to be kept.
