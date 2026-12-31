The attempt on Gregory et al. (2021) is finished: of 30 claims, 24 are reproduced, 4 partially reproduced, 2 not reproduced and none blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is built. I have not verified my own work, committed or pushed.

## 1. Outcomes

P values for the EEG claims come from the cluster permutation tests; printed values are in brackets.

| Claim | Outcome | Main result |
|---|---|---|
| `fig2a-location-*` (5 claims) | Reproduced | The authors' collated table gives the printed ANOVA values. |
| `fig2b-status-*` (3) | Reproduced | Validity F = 5.96, p = 0.018. |
| `supp-location-rt-no-effects`, `supp-status-rt-no-effects` | Partial | No effects, but means are 0.15 to 0.21 s above the printed ones. Medians match within 0.003 s. |
| `fig2c-exp2-better-valid`, `supp-exp2-no-cue-type-or-interaction` | Reproduced | F = 33.33, 2.612 and 2.666, as printed. |
| `table1-avatars-humanlike` | Reproduced | All six means match. |
| `fig3-encoding-theta-up-alpha-down` | Partial | Alpha falls, but anterior theta averages -0.03 and -0.06 dB. |
| `fig4a-cue-shift-theta-lower-social` | Reproduced | P = 0.021 (0.023) |
| `cue-shift-alpha-no-difference` | Reproduced | Smallest P = 0.083, or 0.073 with the other averaging |
| `eye-contact-no-difference` | Reproduced | Smallest P = 0.111, or 0.081 with the other averaging |
| `fig4b-encoding-theta-social-lower-valid` | Reproduced | P = 0.012 (0.012) |
| `fig4b-encoding-theta-nonsocial-higher-valid` | Reproduced, assumed | P = 0.043 (0.044) |
| `encoding-theta-topography` | Reproduced, assumed | The non-social cluster is posterior only; the social one is wider. |
| `encoding-theta-interaction-all-electrodes` | Reproduced | P = 0.119 (> 0.10) |
| `encoding-theta-interaction-occipital` | Reproduced | P = 0.030, 0.023 and 0.006 under three readings (0.046) |
| `fig4c-encoding-alpha-social-lower-valid`, `fig4c-encoding-alpha-nonsocial-lower-valid` | Reproduced | P = 0.0004 for each |
| `encoding-alpha-no-interaction` | Reproduced | Smallest P = 0.141 (> 0.20) |
| `probe-no-validity-effect` | Reproduced | Smallest P = 0.114 |
| `supp-edan-absent` | Partial | No laterality effect, but a large cue type effect (F = 62.6 and 65.2) |
| `supp-adan-cue-type`, `supp-adan-laterality-reversed` | Not reproduced | Both effects are significant in the opposite direction. |
| `supp-adan-no-interaction` | Reproduced | p = 0.458 and 0.492 |

The two ADAN failures may come from the timing definition, not the data. With time zero at 2.5 s instead of the cue shift at 3 s, both effects have the printed direction. The match is not exact, because the ADAN interaction then becomes significant.

## 2. Dataset, assumption and questions

**Problems in the dataset**
- **Filter leak (major):** in the cleaned epochs, valid and invalid trials differ before the items appear. In the eight raw recordings I checked, the authors' two-pass filter creates this difference.
- **Trial codes:** the first stick trial has the wrong condition code in 7 participants, and the wrong validity in 3 of them.
- **Missing data:** `sub-02`, `sub-07` and `sub-36` lack the end of one block. `sub-08` and `sub-47` have no EEG.
- **File format:** all 47 raw headers name data files that are not in the dataset, and there are no events files.
- **Neighbours file:** PO5 and PO6 have no neighbours, so no cluster can include them, yet Figure 4 lists both. Adding links changes no outcome, but P for the authors' 19-electrode variant goes from 0.047 to 0.056.
- **Rounding:** most accuracies in the collated table are rounded to two decimals, without a note.

**Problems in the paper**
- Removing trials with artefacts affected only 3 participants.
- The script and the text disagree on alpha and on the occipital electrodes.
- Two printed statistics do not fit their P values: t = 1.102 with P = 0.315, and F = 0.142 with P = 0.798.

**Assumption:** the P of one tail is held against 0.05. The paper calls P = 0.044 significant, which needs this. Two outcomes rest on it.

**Questions for the paper's authors**
1. What event was time zero in the ERP analysis?
2. Are the printed cluster P values those of one tail, held against 0.05?
3. Were reaction times summarised by medians?

I asked no questions of a reader.

## 3. Protocol points

1. The task says to start from `*_events.tsv`, but the dataset has none. I used the `.vmrk` markers, `trialinfo` and the behaviour tables.
2. The reaction time criterion decides on means, though the data point to medians. I applied it as written, which gives "partial".
3. The Methods use alpha 0.05 and the script 0.025. I followed the Methods and marked the outcome as assumed where it matters.
4. The claims file, following the supplement, says the ERP data are on OSF. They are not in the project's file list, so I used the cleaned epochs and recorded a finding.
5. The protocol does not say how to pin OSF inputs. I recorded file id, version and SHA-256.
6. There is no category for a failure that an undocumented setting may explain. I kept "not reproduced" and gave the 2.5 s variant in the notes.
7. The Figure 3 criterion uses the mean over 3.5 to 4 s, which hides a short theta rise near 3.75 s. I applied it and described the rise.
8. There is no seed rule for claims with several tests. I added 0 to 3 to the claim's seed, one per test.
9. There is no rule for an authors' file that conflicts with the paper's figure, as with PO5 and PO6. I kept the file for the main result and showed added links as a variant.

## 4. Runtime and failures

- **Runtime:** the final notebook run took 281 s. Work ran from 06:06 to about 07:03 UTC.
- **Failures:** all three full runs passed. A few commands failed on relative paths or missing arguments and were rerun, with no effect on results.
- **After the first run:** I corrected several numbers in the notebook's conclusions to match its output, then reran it.

The attempt record is `attempts/gregory-2021-01.yaml`, the entry is in `entries/gregory-2021/`, and the handover is in `executed/gregory-2021/handover/` (git-ignored).
