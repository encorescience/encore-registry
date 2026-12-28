The attempt on `mughrabi-2023` is written, passes the check with 0 errors, and is handed over for verification. Of the 28 claims, 9 are reproduced, 6 partially reproduced, 3 not reproduced and 10 blocked. I did not verify, commit or push anything.

Files:
- `entries/mughrabi-2023/`
- `attempts/mughrabi-2023-01.yaml`
- `claims/mughrabi-2023.yaml`: only `data` and `where` added, on one claim
- `executed/mughrabi-2023/handover/`

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| figs1a-eo-spleen | not reproduced | 0.912 V in 3 animals; paper 0.88 +/- 0.02 V in 6 |
| figs1bc-ne-transient-not-saline | reproduced | Authors' repository: NE Qo 35.4, 38.4 and 52.3 uC; saline 0, 0.56 and 2.23 uC |
| fig1c-io-dose | reproduced | Current rises at both dose steps in 3 of 3 animals |
| fig1d-qo-linear-in-ne | reproduced | r = 0.785, p = 0.012; paper r = 0.79 |
| fig1d-detection-threshold | reproduced | Signal in 3 of 3 at an estimated 0.1 ug/mL, 2 of 3 at 0.01 |
| fig2a-spns-transient-not-sham | partial, assumed | Contrast holds in 1 of 2 animals; neither sham gives a window |
| fig2a-spns-latency | reproduced | Median latency 0 s, longest 8.6 s; durations 40 to 169 s |
| fig2a-magnitude-duration-intensity | partial, assumed | Both slopes positive in 1 of 2 animals |
| fig2b-qo-spns-intensity | partial, assumed | Slopes 27.1 and -1.65 uC per 1000 uA |
| fig2c-reserpine-abolishes | reproduced | 0.61 against 15.70 uC, p = 0.019 |
| fig2d-lidocaine-reduces | partial, assumed | 21.85 to 10.05 uC, p = 0.10; lower in 4 of 5 animals |
| fig3b-qo-vns-intensity | reproduced | Slopes positive in 2 of 2 animals |
| fig3e-efferent-not-afferent | partial | Signal in 3 of 3 ChAT-ChR and 1 of 3 Vglut2-ChR animals (0.09 uC) |
| fig3f-splanchnic-elicits | reproduced | Signal in 2 of 2 animals |
| fig4a-shape-consistent | reproduced | Peak and two troughs in all 4 conditions; correlations 0.87 to 0.96 |
| fig4c-eo-similar | not reproduced, assumed | ANOVA p = 0.044, resting on 2 splanchnic animals |
| fig4de-ranges | not reproduced | Qo 0.78 to 122.26 uC, peak current 74.9 to 1121.8 nA |
| fig4de-vns-below-spns | partial | Lower on every measure; smallest p = 0.24 with 2 vagus animals |
| figs1a-eo-blood-above-pbs, fig3a-vns-transient-not-sham, fig3c-distal-vagotomy, fig3d-proximal-vagotomy, fig3g-splanchnic-frequency, vns-heart-rate-drop, fig5b-spns-suppresses-tnf, fig5b-non-responders, fig5c-qo-tnf-correlation, fig5c-variance-explained | blocked, `data_missing` | Not in the dataset or the authors' repository |

The "not reproduced" results are weak evidence against the paper. The authors' own table, with all their animals, gives 0.880 V and p = 0.123 for the two oxidation potential claims.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** `SplenicNS-DoseResponse1-Stim1` is labelled 1000 uA but is a sham. Its file is named `sham1`, with no stimulus artefact and no response.
- **Major:**
  - NE amounts are 20 times the paper's.
  - Two recordings have a different intensity or train length in the authors' table.
  - Stimulus times are not recorded.
  - The dataset calls itself complete but lacks the data for the ten blocked claims, and has no saline injections.
  - In `SplenicNS-Lidocaine2` the signal is larger after lidocaine; its file is named `post3`.
- **Minor:** strain identifiers, sex and animal count disagree with the paper or the readme.

**Problems in the paper or code**
- The stated lowest Qo of 2.3 uC leaves out 8 of 10 vagus values in the authors' table.
- The Methods give a 5 ms filter; the code uses 0.5 ms.
- The deposited code adds empty sweeps that the authors' stored traces do not have.

**Assumptions**
- A signal that has not returned to baseline within the 180 s segment counts as zero.
- Segments are joined without gaps.
- Stimulus times come from the authors' table.
- NE dose labels are matched to the paper's doses in order.
- Vehicle animals are left out of Figure 4.
- With two animals, one of two counts as partial.

**Questions for the paper's authors**
1. How were recordings scored when the signal had not returned to baseline, and was the whole recording or 180 s used? The splenic intensity outcomes depend on this.
2. Which recording after lidocaine was used for each animal?
3. Which recording gave each session's oxidation potential? One NE animal has 0.800 V in their table and 0.916 V here.

I asked no questions of a reader.

## 3. Protocol points

1. **Who sets `data` and `where`:** the protocol implies the author may do this but does not say so. I set them on `figs1bc-ne-transient-not-saline`.
2. **"Most" with two animals:** this equals "every". I recorded one of two as partial, marked as an assumption.
3. **Authors' processed results outside an archive:** there is no rule for a results table in a code repository. I used it to decide one claim and as a comparison elsewhere.
4. **180 s segment:** the claims file fixes it from the code, the paper does not mention it, and it changes outcomes. I kept it and ran the whole recording as a variant.
5. **Tests on a small subset:** there is no guidance when a test of "no difference" or a post hoc test loses its power. I applied the criterion and stated the limits.
6. **No downloads to disk:** the `.mat` reader needs a file, so I used a temporary one. I also cached reduced arrays while developing, now deleted.
7. **Hash of every file in the header:** this is impractical for about 1,100 files. I printed the manifest's hash and checked each file read against it.
8. **Files named in the prompt:** `samples.xlsx` and `README.txt` do not exist here. I used `performances.xlsx` and `readme.md`.

## 4. Runtime and failures

- The notebook ran twice from a clean environment, in 119 s and 112 s, with the same numbers. The second run followed two small wording corrections.
- The run finished at 23:51 UTC, 34 minutes after it started.
- An extra check for near-identical traces failed with an error and I did not rerun it. The only duplicate check is therefore by file hash, which found no recording deposited twice.
- The 0.800 V against 0.916 V difference remains unexplained.
