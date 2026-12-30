The reconciliation is written, but **the full entry run did not pass here**. `earlier_findings.ipynb` ran clean (46 s) and `entry.py check` gives 0 errors. The blind attempt's main notebook failed twice, 90 s in, when downloading the atlas registration file.

Zenodo answers that download with a 403 for "unusual traffic from your network", and still did 15 minutes later. It only lets through a client that identifies itself differently. I did not disguise the request or change the blind attempt's helper. The main notebook, its helpers and the lock file are unchanged since the author's last run, which that author reported as passing in 39 minutes. It needs a run from another network, and CI may hit the same block.

## 1. Blindness
The author was blind (`blind: true`). The lines the audit flagged are protocol links, the author's own run address and clones of outside code. One author run knew the file name `summaries/brezovec-2022-01.md`, but it says it did not read the file, and I found no sign that it did.

## 2. Earlier findings

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | No atlas, labels or mean brain | still present | 5 |
| 2 | Atlas space differs from the preprint's | fixed | none |
| 3 | No acquisition time per plane | still present | 1 |
| 4 | No supervoxel labels, depth maps or corrected tdTomato | still present | 16 (on prompt) |
| 5 | Voxel size and left side not given | still present | 4 (left side in 2) |
| 6 | FicTrac times are nominal, not stated | still present | 17 (on prompt) |
| 7 | FicTrac units wrong | still present | 3 |
| 8 | `np.sqrt` given two arguments | still present | 13 |
| 9 | Wrong figure citations | partly fixed | 18 (on prompt) |
| 10 | Deposit and code links | partly fixed | 19 (on prompt) |

Both attempts used the same dataset version, so nothing in the files changed. What is fixed or partly fixed comes from the published paper replacing the preprint.

## 3. New findings
2, 6, 7, 8, 9, 10, 11, 12, 14 and 15. Finding 2 also covers the left-side half of earlier finding 5.

## 4. Outcomes that changed
None can be compared, so `outcomes` is empty. The earlier attempt's 20 claims came from the preprint and this attempt's 54 from the published paper, and they share no claim id.

## 5. What did not fit in the protocol
- **Rewritten claims:** when claims are rewritten under new ids, related claims cannot be compared. For example, the share of the brain correlated with walking was 31.1% (partially reproduced) and is now 37.3% (reproduced), with no place to record why.
- **"Fixed":** this status has no way to say that the paper changed and the files did not.
- **One pointer per finding:** `now` takes a single number, but earlier findings 4 and 5 are each split across two.
- **Pilot notes:** `docs/pilot-notes.md` has no headings for pilot-11 or pilot-15 to pilot-20. I took what I could on pilot-15 and pilot-17 to pilot-20 from `docs/protocol.md` and `tools/entry.py`, and said so in the record.
- **Hiding earlier results:** `tools/blind.sh` does not hide `summaries/<attempt>.md`, which describes the earlier attempt's results.
- **Repeated finding:** findings 10 and 11 ask nearly the same question. I left both, since the blind attempt's findings may not be changed.
