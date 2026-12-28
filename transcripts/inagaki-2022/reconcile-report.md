I wrote the `reconciliation` block into `attempts/inagaki-2022-02.yaml`, added two `on_prompt` findings (18 and 19), and added a new notebook, `entries/inagaki-2022/earlier_findings.ipynb`, which is listed in `entry.yaml`. The entry is locked and both notebooks ran: the main one in 1025 s, the new one in 237 s.

`python tools/entry.py check entries/inagaki-2022` passes for the new record but still ends with 2 errors, both in the earlier record `attempts/inagaki-2022-01.yaml` (see point 5). I left that record unchanged. Nothing is committed.

**1. Blind.** `blind: true`. The audit lines are protocol and README text, plus the author writing their own `-02` record. No author transcript mentions `inagaki-2022-01` or its results.

**2. Earlier findings**

| # | Earlier finding | Status | now |
|---|---|---|---|
| 1 | Duplicate file of session HI159_090418 | still_present | 1 |
| 2 | Early-lick trials have no trial type; stimulation licks have no direction | still_present | 6 |
| 3 | Electrode coordinate units and frame; no areas; 13 sessions without coordinates | still_present | 5 |
| 4 | Perturbation timing description is wrong | still_present | 8 |
| 5 | PhotostimulationType 9 undocumented | still_present | 7 |
| 6 | Missing recordings and data | still_present | 3 |
| 7 | Spikes with trial id 413 in HI208_070519 | still_present | 10 |
| 8 | Trial start and stop times are 0 | still_present | 9 |
| 9 | Question on Figures 1F and S1I | still_present | 12 |
| 10 | Question on the 2 spikes/s period, inclusion test and 129 sessions | still_present, checked in the new notebook | 18 (on_prompt) |
| 11 | Question on Figure 7E trials and Figure 7F windows | still_present, checked in the new notebook | 19 (on_prompt) |
| 12 | Question on assigning PPN/MRN units | still_present | 4 |

**3. New findings of `-02`:** 2, 11, 13, 14, 15, 16, 17. Number 16 (midbrain units without coordinates) was part of earlier finding 3, but `now` holds only one number, so by the rule it counts as new.

**4. Outcomes that differ (11)**

| Claim | Earlier → now | Cause | Supports |
|---|---|---|---|
| fig1-selective-neurons | partially → not | label (counts 1373/2111 earlier, 1404/2103 now; neither within tolerance) | (none) |
| fig2g-ptlower-cdresponse-not-dgo | not → reproduced | unclear, low confidence | (none) |
| figs2g-network-effect | not → reproduced | label (earlier read "falls" as a lower signed value; numbers nearly the same) | reproduced |
| fig5a-fast-go-responses | blocked → reproduced | reading (whether the coordinates may be read as Allen CCF) | (none) |
| figs5d-ppn-fast-fraction | blocked → not | reading (same choice) | (none) |
| fig6b-stimulation-triggers-licks | partially → reproduced | random (p sits near 0.001) | partially_reproduced |
| fig6e-no-lick-and-omitted | not → partially | label | partially_reproduced |
| figs6n-dgo-predicts-licks | partially → not | random, low confidence | (none) |
| figs8c-licks-reduced-after-perturbation | not → reproduced | claims_changed (criterion amended after `-02`'s question) | reproduced |
| fig7e-attenuation-predicts-no-lick | reproduced → not | error in this attempt | reproduced |
| fig7f-onset-not-correlated | not → reproduced | reading (D_go levels over trials, or changes per session) | (none) |

- **fig7e:** `ia.hier_boot` (`inagaki.py`, line 241) draws separate trial indices for each array, which breaks the pairing of each lick with its D_go value. That pulls p to 0.306. Drawing each trial's values together on the same sessions and splits gives p = 0.026 (reading a) and 0.031 (reading b).
- **fig2g:** in a separate check, pooling both trial types in `-02`'s code gives p = 0.125, against 0.029 earlier. So the trial-type reading does not explain the difference.

**5. What did not fit the protocol**
- **No earlier code.** `earlier-entry/` was empty, and the repository history is one squashed root commit, so `git show $c:entries/...` returns `-02`'s own entry. No branch or PR on the remote has the earlier entry either. All diagnoses come from the earlier record and `-02`'s code, which is why fig2g and figs6n stay low confidence.
- **Check fails on the earlier record.** The current claims file has `ccf-coordinates-link` and `with_labels`, which `-02`'s author added after `-01` was made. The protocol keeps the earlier record as it was, so these 2 errors remain.
- **Blocked earlier outcomes.** The task says "tested by both", but the schema allows `earlier: blocked`. I included fig5a and figs5d.
- **One `now` per finding.** Earlier finding 3 spans `-02` findings 4, 5 and 16, but `now` can point at only one, so 16 shows up as new.
- **Methods questions.** These ask about the paper, so they cannot be "fixed" on the same dataset version. The check could only confirm that the dandiset does not answer them.
