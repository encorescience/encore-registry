The attempt on McCallum et al. (2017) is finished. Of 30 claims, 7 are reproduced, 3 partially reproduced, 6 not reproduced and 14 blocked. The entry passes its checks and runs from a clean environment, and the handover package is built. I have not verified my own work, and nothing is committed.

**Main result.** The response to hypoxia is clear on all three days. The two spike groups are not distinct clusters, though: spike amplitudes form one continuous distribution, which fuzzy c-means (fcm) cuts in half. During hypoxia the total spike rate stays the same (13.31 and 13.15 per second), while the median spike height rises from 10.05 to 13.10 µV.

## 1. Outcomes

"Assumed" marks an outcome that rests on a choice the paper leaves open.

| Claim | Outcome | Leading reading |
|---|---|---|
| fig3c-two-groups | Not reproduced (assumed) | 0 of 3 days within the overlap limits |
| fig3d-group1-falls | Reproduced (assumed) | −6.00 spikes/s, p = 3.3e-05 |
| fig3d-group1-recovers | Reproduced (assumed) | +4.40, p = 9.7e-05 |
| fig3d-group1-returns-to-baseline | Not reproduced (assumed) | −0.93, p = 0.030; fragile, as 13 of 16 readings find no difference |
| fig3d-group2-rises | Reproduced | +5.65, p = 0.0005 |
| fig3d-group2-recovers | Reproduced | −3.99, p = 0.00049 |
| fig3d-group2-above-baseline | Partially reproduced (assumed) | +0.71, p = 0.063 |
| fig3-hypoxia-repeatable-days | Reproduced | 3 of 3 days, 11 of 11 events |
| table1-refractory-below-017 | Not reproduced (assumed) | 2 of 6 values below 0.17 |
| table2-group1-more-undetected | Reproduced (assumed) | 3 of 3 days |
| table2-few-censored-overlapping | Partially reproduced (assumed) | 8 of 12 within limits |
| fig4a-pc-stable | Reproduced (assumed) | 6 of 6 with components per day, 3 of 6 with common ones |
| fig4b-crosscorrelation-trend | Reproduced (assumed) | slope 19.1 Hz per s, p = 0.0066 |
| fig4cd-refractory-day10 | Not reproduced (assumed) | 96 violations in Group 1, 13 in Group 2 |
| methods-five-components | Not reproduced | 96.5 to 98.2% of variance, not above 99% |
| snr-above-10db | Partially reproduced | every group above 10 dB; no vagus data |
| 14 others (vagus, SNR and impedance series, bench, histology, sciatic) | Blocked, `data_missing` | |

## 2. The dataset, assumptions and questions

**Dataset (version 1, the only one).** It holds seven recordings from one rat. All 11 hypoxia events are there, and only recordings 1 and 2 lack 90 s of recovery, as the paper says. Problems found:
- **Major:** the paper's other experiments are missing. So are the spike times, thresholds, clustering code and blood oxygen values.
- **Minor:**
  - The nerve channel is named only in a code comment.
  - The trigger drops out or flickers in four recordings.
  - One start time in the manifest is two hours late, and the readme misdescribes the primary folder.
  - Every recording is deposited twice.

**Assumptions:**
- The spike threshold is 3.9 SD, the default of UltraMegaSort2000 (UMS2000), the sorting package the paper names.
- The quality measures rest on the fcm clusters, not on clusters separated by hand.
- The recovery rate is taken over the 5 s that end 90 s after the event.
- Principal components are computed for each day.

**Questions for the paper's authors:**
- Which threshold was used on each day, and which clusters are behind Tables 1 and 2 and Figure 4?
- Where exactly are the 5 s recovery interval and the 2 s window?
- Were the components computed per day or over all days?

I asked a reader nothing.

## 3. Points where the protocol or claims file was unclear

1. **Dependent claims.** The protocol does not say what happens to a claim whose `depends_on` claim is not reproduced (only when it is blocked). I tested them all.
2. **T2 threshold search.** The claims file gives no search range, and the match is not unique. I searched 2.5 to 8 SD, because most spikes are lost above that.
3. **Extra reading.** Table 2's censored fractions imply how many spikes the authors had. I show the matching threshold as a variant (T3) that decides nothing.
4. **Code in the dataset.** The claims file says the paper links no code, but the dataset holds the authors' filtering script. The protocol does not rank such code. I used it only for details the paper leaves open: the nerve channel, the filter and the trigger level.
5. **Leading readings.** The claims file judges "returns to baseline" on the leading readings alone, even though most other readings disagree. I followed it and called the result fragile.
6. **When to mark `assumed`.** This is unclear when all tested readings agree but an untestable one (hand sorting) remains. I marked those outcomes as assumed.
7. **Duplicate copies.** The severity table lists "one recording deposited as two" as critical. These copies share a name and checksum across `primary` and `source`, so I rated them minor.

## 4. Runtime and failures

The notebook takes about 2 minutes, and the work finished at 16:12 UTC. No outcome changed across the five seeds. The protocols.io page for the dataset showed only its abstract, so I could not check its steps for method details.

The record is `attempts/mccallum-2017-01.yaml`, and the entry is in `entries/mccallum-2017/`.
