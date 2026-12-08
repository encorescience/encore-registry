I've finished steps 1 to 5 and the handover. Of the 21 claims, 8 were tested and 13 are blocked because the data they need are not in the dandiset. The entry's checks pass with 0 errors, and the notebook runs from a clean environment in 235 s. Nothing is committed.

All 8 tested outcomes rest on one assumption. The files give no time for the ultrasound, so I take its onset from the spike trains themselves: the 5-s stimulus phase jumps near 30 min, which is where the Methods put the ultrasound. Onset at a flat 1800 s is run as a variant.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig4a-correlation-vs-sham | not reproduced: 50 to 125 Hz differ from sham, but 10 Hz differs too (corrected p = 1.4e-5), and the claim says it should not |
| fig4a-100hz-highest | partially reproduced: holds against all 5 groups present (p < 1e-7); there is no control group, so 5 of 6 |
| fig4a-50hz-lowest | partially reproduced: holds against all 4 groups present; no control group |
| fig4a-direction-by-srf | reproduced |
| fig4b-significant-change-ratio | reproduced (pooled pairs, readings S1 and S2) |
| fig4-mixed-changes | partially reproduced: holds in all 6 conditions present; no control group |
| fig4ce-correlation-duration | reproduced under some readings only (50 Hz cases: 0.478 of cases last to the end, the rest a median 10 min) |
| fig4fh-few-neurons-drive-changes | reproduced under one reading (S3) |
| Firing-response claims (8) and large-correlation-change-with-firing-change | blocked, data missing: no stimulus onsets |
| correlation-75hz-least | blocked, data missing: depends on fig3b-75hz-least |
| fig4a-control-only-100hz | blocked, data missing: no control sessions |
| Layer claims (fig5, 4) | blocked, data missing: no unit depths |

When each session is reduced to one mean value, no SRF differs from sham (uncorrected p 0.12 to 0.83). The pair-level significance depends on treating pairs as independent, as the paper does.

**2. The dataset, assumptions and questions**
- **Duplicates:** the 118 assets are only 59 distinct files. The rest are byte-identical copies under different session labels (rated major).
- **Shared sham (rated critical; the verifier reviews this):** each file holds an ultrasound session followed by the animal's sham session. The sham is the same recording in every file of that animal, sorted separately each time. In 25 of 27 animals the two files' activity matches after the junction (correlation 0.40 to 0.98) and not before it. Nothing in the files marks where the sham starts. I counted each sham once, from the animal's first file. The three animals with only one file contribute no sham.
- **Missing data (rated major):** the files hold spike times only. There are no stimulus or ultrasound times, no depths or electrodes table, and no control sessions.
- **Minor:** the session dates are one per animal on 30 consecutive days, so they look like placeholders. There are 16 sessions at 100 Hz and 13 at 50 Hz, where the Methods give 15 each.
- **Versions:** both published versions hold identical assets, so I pinned the newer one, 0.220927.0404.
- **Assumptions:**
  - The ultrasound onset above. The 5 min of ultrasound appear to be cut from the recordings, so the "after" window starts at the restart.
  - For fig4fh, I read the criterion's "in those sessions" as one 100 Hz and one 50 Hz session with a hub neuron. Read as every such session, the claim fails under all readings.
- **Questions for the paper's authors (recorded as findings):**
  - How is the "standard deviation of the baseline correlation" defined? It decides fig4fh.
  - The paper speaks of "thirty sessions analyzed", while the Methods describe 60 ultrasound sessions plus a sham per animal. Which is right?
- **Reader questions:** none.

**3. Where the protocol was unclear**
1. When a criterion includes a group the dataset lacks (control), the protocol doesn't say how to count it. I applied the criterion's own counts, so a result that holds everywhere it can be tested comes out as partially reproduced.
2. It doesn't say whether event times may be inferred from the neural data. I inferred only the ultrasound onset, as an assumption with a variant, and blocked the claims that need stimulus onsets.
3. `assumed` is defined for methods the paper leaves open. Here the open point is the data's timing. I set `assumed: true` anyway.
4. It doesn't cover criterion wording that is ambiguous without misreading the paper (fig4fh). I treated it as an assumption, not a reader question.
5. The clock check presumes trial tables, and this dataset has none. I showed that spiking locks to a 5.000 s period and said the check against event times could not be made.
6. The severity table lists "one recording deposited as two" as critical. I rated the byte-identical copies major, because their identical identifiers show the duplication, and kept critical for the shared sham, which nothing in the files reveals.

**4. Runtime and failures**
- The run took about 45 minutes, finishing at 23:27 UTC. There are no random draws, so no seeds were needed.
- One `sed` command to read a tool-output file was denied by the permission system. I read the file with the Read tool instead, and nothing was lost.
- The untracked dotfiles and `scripts/` in `git status` were there before this run, and I left them alone.

Files are in `entries/ramachandran-2022/`:
- reproduce_ramachandran_2022.ipynb
- tfus.py
- README.md

The attempt record is `attempts/ramachandran-2022-01.yaml`, and the handover is in `executed/ramachandran-2022/handover/`.
