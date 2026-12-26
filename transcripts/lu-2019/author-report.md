# Report: lu-2019 on OPENNEURO:ds005284, snapshot 1.0.0

All 17 claims are blocked. The paper compares silence, music and noise within 30 people. The dataset has one block of 16 laser pulses for each of 26 people and does not say which condition it is. The entry passes its checks and runs, and the handover package is built.

## 1. Outcomes

| Claims | Outcome | Reason |
|---|---|---|
| `fig2-unpleasantness-music-lower`, `fig2-unpleasantness-noise-silence` | blocked, `data_missing` | one block per person; no unpleasantness ratings |
| `fig2-intensity-no-effect` | blocked, `data_missing` | one block per person, condition not named |
| `skin-temperature-no-change` | blocked, `data_missing` | no temperatures in the files |
| `table1-music-relaxing-pleasant-liked`, `table1-attention-no-difference` | blocked, `data_missing` | no ratings of the sounds |
| `table2-n1-no-effect`, `fig3-n2-amplitude-no-effect`, `fig3-p2-amplitude-music-smaller`, `fig3-p2-amplitude-noise-trend`, `table2-n2-p2-latency-no-effect` | blocked, `data_missing` | one block per person, condition not named |
| `fig4-prestimulus-cluster`, `fig4-cluster-central`, `fig4-prestimulus-magnitude-music-lower`, `fig4-prestimulus-magnitude-noise-silence`, `tfd-baseline-corrected-no-cluster` | blocked, `data_missing` | one block per person, condition not named |
| `gender-no-influence` | blocked, `methods_underspecified` | the test is only in a supplement that was not supplied; the data are missing too |

## 2. The dataset, assumptions and questions

**Checks that passed**
- Every recording has 16 laser events, and they match the raw trigger channel.
- The average response at Cz has a negative peak at 201 ms and a positive one at 335 ms. The response is larger than a reference 6 s earlier in 22 of 26 recordings; the other four are not confirmed by this measure.
- No recording is deposited twice.
- Ages, education and laser energies fit the paper's participants.

**Major findings**
- Two of the three blocks are missing.
- The condition of the deposited block is not stated anywhere.
- Unpleasantness ratings, skin temperatures and ratings of the sounds are missing.
- Pain ratings exist for only 348 of 416 trials, and only in the derivatives. The CSV the deposited code reads them from is not in the snapshot.

**Minor findings**
- There are 26 participants, not 30.
- The README gives about 20 s between pulses (the events show 12.6 s), and describes ratings as both mouse clicks and oral. It is also not UTF-8.
- Iz is named LZ and placed at the origin, and the events sidecar does not match the events files.
- `sub-018` was recorded at 2048 Hz, the others at 1024 Hz.

**Findings about the paper**
- The gender test is not described in the main text.
- Some printed statistics disagree with each other, for example F(2,58) = 11.32 with p = 0.003.

**Assumptions:** none that affect an outcome, as nothing was tested.

**Question for the paper's authors:** which test, on which measures and at what threshold, supports the statement about gender?

**Questions to a reader:** none.

**Search for the missing blocks:** I found no public copy in the lab's readable OpenNeuro datasets (ds005280 to ds005293) or through DataCite. Several accession numbers in that range are private or deleted. This search is not in the notebook.

## 3. Points where the protocol was unclear

1. It does not say whether an attempt with every claim blocked needs an entry. I made one, because major findings must point to a notebook cell.
2. It has no rule for a dataset holding one unnamed condition of several. I used `data_missing` as the main reason and recorded the missing label as a separate finding.
3. The `gender-no-influence` claim is blocked for two reasons. I kept the one the claims file gives and put the other in the notes.
4. The time-base check asks for a contrast between conditions, and there is only one condition. I compared the laser events with the same events moved 6 s earlier.
5. It asks for the `id` of each file read in the notebook header. With over 180 files, I printed them at the end of the notebook.
6. "Say where you looked" is required only for outside inputs. I did the same for the paper's own missing blocks.
7. The severity table does not say how to rate 26 of 30 participants. I rated it minor.

## 4. Runtime and failures

The final notebook run took 41 s, streaming about 1.8 GB. The first version took 105 s, and reading the small files in parallel cut that. No entry run failed. One early listing script stopped on the README's encoding, which became a finding, and OpenNeuro's search returned nothing usable, so I queried accession numbers directly. Work finished at about 10:20 UTC. Nothing was committed or pushed.

The new files are `attempts/lu-2019-01.yaml` and `entries/lu-2019/`. The untracked `scripts` and dotfiles in `git status` are sandbox placeholders, so the commit should leave them out.
