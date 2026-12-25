The attempt is finished: one claim tested, 22 blocked. Notebook, helper and attempt record are written, `tools/entry.py all` passed (0 errors, clean run in 62 s), and the handover is built in `executed/obermayer-2018/handover/`. Nothing was committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| fig8-human-putative-mc | Partially reproduced, resting on assumptions |
| fig7-human-lateral-inhibition | Blocked, data missing (100 Hz only; 100 Hz values shown for context) |
| fig9-human-ach-lateral-inhibition | Blocked, data missing |
| fig10e-human-mc-depolarized | Blocked, data missing |
| fig10e-human-mc-firing | Blocked, data missing |
| 18 mouse claims (supfig1 to fig6c) | Blocked, data missing |

For fig8: 5 of 36 cells with a step recording have a sag, a rebound AP and accommodation (2 or 8 under stricter or looser thresholds). Two of those 5 turn out to be excitatory, so they are pyramidal cells. None of the 5 receives a detected facilitating input. No complete pyramidal cell to interneuron to pyramidal cell loop through such a cell was found.

**(2) The dataset, assumptions and questions**
- **What it holds:** only human recordings: 5 patients, 13 clusters. Each cluster has a step file and a 100 Hz connectivity file. There are no 50 to 150 Hz trains, no ACh, DHbE or atropine conditions (no labels, and no file longer than 12.5 min), and no mouse data. A DataCite search found no other public deposit.
- **Findings recorded:**
  - No labels saying which channel is a pyramidal cell or a Martinotti cell, and 16 of 56 channels hold no cell (major).
  - The human frequency series and drug conditions are missing (major).
  - H116_cell1_0001 is a connectivity recording, not a step recording (minor).
  - In H115_cell2 the same channel holds a cell in one file and none in the other (minor).
  - Pulses are 2.5 or 3 nA in five files, against 2 nA in the Methods (minor).
- **Checks that passed:** patient and cluster counts, the stimulus timing, the rotation of the driven cell, and a shared clock.
- **Assumptions (fig8):**
  - Thresholds for sag, rebound and accommodation, shown under three settings.
  - A cell with these features and no excitatory output counts as a candidate interneuron.
  - The same channel in the two files of a cluster is the same cell.
- **Question for the paper's authors** (recorded as a `methods_unavailable` finding): what criteria identified human putative Martinotti cells and disynaptic IPSPs, and which recordings are the cells of Fig. 8 and 10?
- **Questions to a reader:** none.

**(3) Where the protocol or archive docs fell short**
1. The EBRAINS public-dataset endpoint returned 504 and then 500 ("Error accessing KG") on several attempts. docs/archives/ebrains.md has no fallback, so the helper tries that endpoint first and falls back to the dataset's public bucket on the same proxy. The bucket's ETags match the target list; the final run was served by the public endpoint.
2. pyabf only opens file paths, which clashes with "stream into memory, not to disk". I loaded the bytes with fsspec into an in-memory file (`memfd_create`) and opened that.
3. The protocol gives no guidance for claims that need cell types the dataset doesn't label. I took identification from the paper's named features as a stated assumption.
4. The clock-check examples (decoding around trial starts) don't fit intracellular stimulation. I used the latency of the driven cells' APs to the command pulses instead.
5. There is no outcome for a claim whose criterion can only be tested in part (fig7 at 100 Hz only). I blocked it and gave the 100 Hz numbers as context in the notes.
6. "Develop on a subset" didn't apply: the whole dataset (0.66 GB) loads in under a minute.

**(4) Runtime and failures**
The session took about 35 minutes; the notebook runs in about 1 minute. Apart from the endpoint errors above, nothing failed.

Files are in `entries/obermayer-2018/`:
- `reproduce_obermayer_2018.ipynb`
- `lateral.py`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`
- `README.md`

The attempt record is `attempts/obermayer-2018-01.yaml`.
