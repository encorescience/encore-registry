The reconciliation block is written in `attempts/scala-2021-03.yaml`. `python tools/entry.py all entries/scala-2021` ran all three notebooks without errors and the check passes. Nothing is committed.

The blind attempt has a mistake that matters beyond one claim. It read the 10x v2 reference with the cluster names stored in its pickle file, and those are in the wrong order. Its fig4c outcome, its findings 11 and 12, and possibly other claims that use the reference rest on wrong labels.

**1. Blind.** Yes, `blind: true`. The audit printed four lines. Three are the protocol's own link to the pilot notes, and the fourth is the author writing its own record, which contains the run URL. Nothing else in the author transcripts refers to an earlier attempt or its entry.

**2. Earlier findings (scala-2021-02)**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Three pairs of files hold identical recordings | still_present (added on prompt, critical) | 15 |
| 2 | Three files don't match the paper's features | still_present (added on prompt, minor) | 16 |
| 3 | The two thickness fields are swapped and in 4x units; no µm depths | still_present | 1 |
| 4 | Voltages labelled volts hold mV; currents labelled amperes hold pA | still_present | 4 |
| 5 | No sweep start times; no repeated series | still_present | 3 |
| 6 | The five excluded cells are not marked; old "PT" name | still_present | 2 (and 8) |
| 7 | Hold time and cDNA yield are missing | still_present | 2 |
| 8 | Steps depart from the Methods' -200 to 1,380 pA | still_present | 5 |
| 9 | Voltages near ±1,025 mV in 20190625_sample_13 | still_present (added on prompt, minor) | 17 |
| 10 | Scnn1a mouse and 27 vs 26 wild-type mice | still_present | 9 |
| 11 | Wrong AP threshold in the Ext. Data Fig. 4 legend | still_present | 10 |

The new notebook `entries/scala-2021/earlier_findings.ipynb` checks findings 1, 2 and 9 on 0.211014.0809:
- **Finding 1:** all three pairs are still identical.
- **Finding 2:** the three files differ from the paper's table in 25, 22 and 25 of 28 features, against 0 for a control file.
- **Finding 9:** 42 of the 74 sweeps reach ±1,025 mV.

I added the notebook to `entry.yaml`.

**3. New findings of scala-2021-03:** 6, 7, 11, 12, 13 and 14. Findings 11 and 12 are artifacts of the naming mistake described under fig4c below.

**4. Outcomes that differ**
- **stimulus-protocol** (earlier partially_reproduced, now blocked). Cause is `label`. Both have the same numbers: 89.0% of cells conform on the steps, and there is no interval timing. The earlier attempt judged on the steps alone. This one blocked the claim because the criterion's 80% share needs the intervals. The evidence supports blocked (medium confidence).
- **fig4c-distance-correlation** (earlier reproduced, now not_reproduced). Cause is `error`, in this attempt.
  - The pickle `10X_cells_v2_AIBS.pickle` stores its cluster names in the wrong order for cluster ids 20 to 23, 39 and 40, and 69 to 87. The paper's code and the earlier attempt rename the clusters from `cluster.annotation.csv`; this attempt did not.
  - I checked marker genes. Cluster 39 (677 cells) expresses Sst and Pvalb, and clusters 73 to 76 express Tshz2, the NP marker. Both match the renamed labels.
  - With the stored names, Sst Pvalb Calb2 has no reference cells, giving 187 pairs and r = 0.510. With the right names, the earlier attempt got 200 pairs and r = 0.597.
  - The evidence supports reproduced (high confidence).
- **fig5d-sst-pvalb-calb2-firing** (earlier reproduced, now blocked). Cause is `random`.
  - Both attempts have the same cells and reading (a), and the same exact p of reading (b), 0.0497.
  - The criterion decides on 100,000 random subsets. Under the earlier seed 55 the bound was 0.0499, under this attempt's seed 0.0512.
  - I left out `supports`: the criterion's estimate and the exact p point different ways.

**5. What did not fit the protocol**
- `docs/pilot-notes.md` has sections only for pilot-12, 13 and 14 after pilot-10. The `protocol` note takes what changed in pilot-18 to pilot-20 from the text of `protocol.md`. The pilot notes never say when the seed rule came in, though it decided fig5d.
- The prompt said the earlier attempt's files were already in `earlier-entry/`, but the folder was empty. I filled it from `git show` and emptied it again afterwards.
- The naming mistake reaches beyond fig4c, and the reconcile step cannot change the blind attempt's findings or notes. Findings 11 and 12 are wrong as stated: with the right names the reference has 677 Sst Pvalb Calb2 cells, and the code's last five clusters are the L6b types. Other claims that use reference names may be affected too: ed2-smartseq-similarity cites finding 11, and ed7-within-families, fig4d-it-depth, fig4b-sst-rebound and ed6-sst-transcriptomic-distance may also be affected. They need a later attempt or a correction.
- The three findings added on prompt were never seen by a verifier. That includes finding 15, the duplicated recordings, rated critical; the site only shows a critical rating that a verifier agreed with.
