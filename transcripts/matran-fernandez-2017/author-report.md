I finished steps 1 to 5 and ran the handover. Most claims are not reproduced, but the main cause is in the dataset, not the analysis: every file loses most of its image annotations, so the tests ran on about a third of the paper's trials. `entry.py all` passed on its last run: the main notebook took 1471 s and the localisation notebook 1037 s. The handover is in `executed/matran-fernandez-2017/handover/`. I did not commit anything.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| lateral-target-counts | blocked (data_missing) |
| table1-plane-counts | blocked (data_missing) |
| fig4-n2pc-peak-amplitude | not reproduced |
| fig4-n2pc-latency-shortens | reproduced (200 to 400 ms window) |
| fig5-epoch-counts-by-distance | blocked (data_missing) |
| fig5-no-refractory-effect | blocked (data_missing, depends on the counts claim; the test is shown) |
| table2-participant-auc, table2-median-auc, table2-inner-outer-agree, table2-top-quartile | not reproduced |
| table2-no-rate-difference | reproduced |
| table3-accepted-groups, table4-cbci-auc, table4-selection-smaller-groups | not reproduced |
| decision-fusion-beats-signal-fusion, table5-gain-over-average, table6-gain-over-best, other-rates-similar | not reproduced |
| fig6-gain-tracks-similarity | reproduced under reading (b); seed_sensitive |
| fig7-model-similar-gain | reproduced under reading (b); assumed |
| table7-snn-localisation, snn-best-participant, table8, table9, table10 | not reproduced |
| fig9-best-group | partially reproduced (scheme b) |

**2. The dataset, assumptions and questions**

What was found about the dataset:
- **Annotations cut off (major):** the annotation signal has room for one annotation per one-second data record. Every file therefore has exactly as many annotations as records, and they stop after 3 to 6 of the 12 bursts. That leaves 25 to 49 lateral targets per participant and rate, against the paper's 144.
- **No way to recover the onsets:** the trigger (Status) channel holds one constant value in every file.
- **Missing data (major):** there are no plane counts, and only 8 of the 64 channels. The frontal channels the paper uses for blink correction are among those missing.
- **Description wrong (minor):** the project page says only lateral targets are included, but the annotations also hold 900 central targets and 18,745 non-targets.
- **Bad channels (minor):** participant id 09 has a broken P7 (SD 658 to 3855 µV) and a near-flat P8; participant id 11 has a near-flat P8.
- **Other minor issues:** the file ids are not mapped to the paper's participant numbers, and participant id 14's EDF start date is in 2014 while the paper recruited in February and March 2013.

Checks that passed: the checksums, the burst sequences (identical in every file), the files present per participant and rate (they match the paper's gaps), and the clock check (consistent with the annotations sharing the EEG's clock).

Assumptions I made:
- Participant ids taken in order as the paper's participants 1 to 11.
- The claims file's C grid (1e-3 to 1e3), with unscaled features.
- One outer split shared by all participants and groups.
- The reference members' AUCs computed on each group's own test trials.
- Neural network training details: 3-fold inner selection, lbfgs solver, standardised inputs.
- For fig7, reading (b), the members' outer-test AUCs.

Questions for the paper's authors are in a `methods_unavailable` finding (seven of them: the C grid, what Table 2's SD is taken over, network training, and others). A `paper_inconsistency` finding covers the "5 vs 6 Hz" p-value and the 78.8% in Table 1. I asked a reader nothing.

**3. Where the protocol was unclear**
1. Background processes are killed when a command ends; the protocol's "foreground" rule does not say so. My first parallel run died silently and cost 17 minutes. I reran in the foreground, with `&` and `wait` inside one command.
2. A claim blocked because it depends on a blocked claim (fig5-no-refractory) still has a runnable test. The protocol doesn't say whether to show it. I showed it in the notebook and gave the numbers in the notes.
3. Running five seeds is not feasible for an expensive fit: SC-cBCI is about 50 minutes per seed. I ran it under the claim's seed only and recorded that as a deviation. I did the same for localisation scheme (b).
4. `measured` does not allow null, but table cells with no accepted group have no value. I left `measured` out for those three claims and said so in the notes.
5. Editing the README or `entry.yaml` changes the entry's hash, so the entry has to be run again. The protocol doesn't mention this; I reran the entry after writing the README.
6. Some criteria are met only under a reading where the measure is mechanically tied to what it is tested against (fig6 reading (b)). The protocol gives no rule for this. I applied the criterion as written and stated the problem in the notes.

**4. Runtime and failures**

The run used about 4 hours of the 5. PhysioNet returned one transient 502 error during a full run. I added a retry (up to four tries, and a file that still fails is an error) and reran.

Both notebooks are longer than the 10-minute target: 25 and 17 minutes, under the 60-minute limit.

One known flaw is fixed: an early version of a finding cell printed a hardcoded 0. It now computes the counts.

Nothing else failed.
