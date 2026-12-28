I finished steps 1 to 6 for connolly-2024: the entry is written, locked, checked (0 errors) and run, and the handover package is built. All 20 claims are blocked as `data_missing`, because the version the paper cites holds raw traces from only one of the paper's four animals.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `epc-sessions-blocks` | blocked, `data_missing` (partial count below) |
| `gin-sessions-blocks`, `suppfig1-ring-admes-artifact-fluctuation` | blocked: no GIN recordings |
| `table1-gin-seizure-metrics`, four `fig3d-gin-*`, `tables2-gin-other-phase-effects-absent`, `tables4-gin-settings-do-not-differ` | blocked: no GIN recordings, no seizure marks |
| `table2-epc-seizure-metrics`, two `fig4d-epc-*`, `tables2-epc-other-phase-effects-absent`, `tables4-epc-settings-do-not-differ` | blocked: no seizure marks, one of two animals |
| `post-stimulation-decrease-both-cohorts`, `no-therapeutic-effect` | blocked: rest on the claims above |
| `pcn-volume`, `seizure-behaviour`, `fig3c-fig4c-electrode-placement` | blocked: no volumes, behaviour or histology |

**Partial count for `epc-sessions-blocks`:**
- I found the stimulation blocks from their artifacts. The one animal, taken to be EPC 2, has 26 blocks on 8 of 18 recording days.
- 23 blocks have a pulse interval of one of the paper's settings: 6 Full ADMES, 4 Ring ADMES and 13 at 31 Hz.
- Each setting has at least 3 blocks if the groups among the 31 Hz blocks are Wide Ring and Dual Ring.
- Adding the other EPC animal from the unpublished draft gives 57 blocks on 18 days, or 45 with the paper's intervals. The paper reports 48 blocks in 16 sessions. This variant decides nothing.

## 2. The dataset

**Findings** (version 0.240701.1903, the one the paper cites and the only one published):
- **Missing animals:** the GIN cohort is in neither the published version nor the draft. The second EPC animal is only in the draft.
- **Missing labels:** no file holds seizure marks, stimulation times, settings or injections, and there is no contact map.
- **Unclear selection:** nothing says which recordings the paper used. Some hold stimulation the paper does not describe, such as pulses 7 ms apart and trains that never pause.
- **Duplicates in the draft (rated critical):** 78 recordings are deposited under two subject names. I matched start time, length and one stored chunk per file, not whole files.
- **Minor:** trains start every 10.5 s, not every 10 s, and the metadata does not name the paper.

**Assumptions:** `chan33` to `chan56` are the hippocampal contacts, and "Dory" is the paper's EPC 2.

**Questions for the paper's authors:**
- What were the GEE's cluster and working correlation?
- How were seizures that cross a period boundary, and periods with no seizure, handled?
- Which days and blocks were analysed?
- What was the stimulation with pulses 7 ms apart?

**Questions for a reader:** none.

## 3. Where the protocol was unclear

1. **Missing animal against a count criterion.** Read literally, one animal instead of two gives "not reproduced". I blocked the claim, since the gap is in the deposit, and recorded the partial count.
2. **Data only in a draft.** The protocol does not say whether `data_missing` applies when an unpublished draft has the data. I pinned the published version and used the draft only as a variant.
3. **Findings about a draft.** `versions` and `fixed_in` expect version names. I wrote `draft`; its modification time is printed in the notebook.
4. **Severity of a draft-only problem.** The rules do not cover this. I rated the duplicates critical by the listed example and said the published version is unaffected.
5. **Partial results on a blocked claim.** There is no field for them, so they are in the notes.
6. **Hand-annotated events.** The protocol does not say whether to build a detector when the marks are missing. The claims file says the marks are needed, so I ran none.

## 4. Runtime and failures

The final notebook run took 311 s, streaming the 29 GB version plus the draft's extra animal. The work ran from 01:21 to 01:54 UTC. Two exploratory scripts failed on files that split the recording into several series, and the helper now handles those. Nothing failed in the final run.

I did not commit anything. The changes under `tools/` were there before I started.
