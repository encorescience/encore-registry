I tested 9 of the 31 claims. 22 are blocked because their data are unreadable or not in either dataset. The entry passes its checks, the notebook ran cleanly from a fresh environment, and the handover package is in `executed/modi-2019/handover/`.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2d-ca2-sta-reduced | partially reproduced: KO is less negative than control (p 0.017 to 0.064 depending on reading), but the control mean is outside tolerance |
| fig2e-ca3-sta-no-difference | reproduced |
| fig3b-ca2-gamma-power-reduced | not reproduced |
| fig3b-ca2-theta-power-no-difference | reproduced |
| fig3d-ca3-power-reduced | partially reproduced: only high gamma is lower in every reading |
| figs3-high-gamma-occurrence-increased | not reproduced |
| figs3-theta-low-gamma-occurrence-unchanged | not reproduced: low gamma is 5 to 8% higher in KO, p < 0.05 |
| fig4a-ca2-power-before-spikes-reduced | partially reproduced (2 of 3 bands) |
| fig4b-ca3-power-before-spikes-reduced | partially reproduced: all 3 bands lower under some readings, means outside tolerance |
| Figure 1 (5 claims) | blocked, `data_unreadable` |
| Figure 5 (4 claims) | blocked, `data_missing` |
| Open field, slices, histology, western blot (13 claims) | blocked, `data_missing` |

No outcome is marked `assumed` or `seed_sensitive`: every reading gives the same outcome for each claim. The relative power, occurrence and pre-spike values come out on a different scale from the paper's under every reading. Those outcomes therefore say more about the method than about the data.

## 2. The datasets, assumptions and questions

**Behaviour dataset (9WBS-PK4 v1).** It holds only 54 ANY-maze `.szv` videos in a proprietary format that no open tool reads. There are no scores or tracks. The data descriptor says the videos were scored by hand (head within 1 cm of the cup), while the paper says ANY-maze tracking was used. Genotype is given only by folder name, and 7 of the 9 control animals are named `nl3ko...`.

**Recordings dataset (BY0J-9P9 v1).** It holds 56 field recordings, 10 kHz, one sweep each, with no duplicates.
- The CA2 counts (17 control, 14 KO) and CA3 KO count (11) match the paper; CA3 control has 14 files where the paper has 15. So the paper counted files, not animals.
- Four files are stored in pA, on a scale that cannot be matched to the others (major finding). They distort the STA means in mV; I show results with and without them.
- Three files have a depth note that fits the other region.
- The dates 19212 and 19213 appear in both genotype folders, so a date does not identify one animal, contrary to the descriptor.
- The juxtacellular recordings of Figure 5 are not in the dataset.

**Choices I made.** No version is cited in the paper and each dataset has only one published version, so I pinned v1 for both. For the Figure 4 spike detection I took the defaults from wave_clus's own code (commit 3cbc9e7): positive threshold, ellip(4, 0.1, 40) filter, 1.5 ms dead time. I also ran negative and both-sign thresholds as readings.

**Questions for the paper's authors** (recorded as three `methods_unavailable` findings):
- how relative power was normalised;
- what counts as a "cycle" for band occurrence;
- the wave_clus threshold sign and whether spikes were sorted (our spike counts differ from the paper's);
- how the files stored in pA were handled.

I asked a reader no questions.

## 3. Where the protocol was unclear or did not fit

1. **Seed sensitivity for expensive random steps.** Five seeds of CEEMDAN on every whole file would not fit the run. I ran the four extra seeds, plus 100 realizations and EEMD, on the first 10 s of every file and reported the ranges.
2. **The criterion names a setting that cannot be run.** It asks for 100 CEEMDAN realizations on the raw 10 kHz signal, which would take about 60 CPU hours. I used 20 realizations on 5 s segments at 1 kHz, recorded it as a deviation, and checked 100 realizations on the 10 s subset.
3. **No rule for files whose units make absolute measures incomparable.** For the four pA files I tested the claim on the data as stored, and showed a variant without them.
4. **"Measured" when no reading matches.** I recorded the first reading the criterion lists, even where it is dominated by a pA file, and explained it in the notes.
5. **The `.abf` reader needs a file path.** pyabf opens files by path only. I loaded the bytes into an anonymous in-memory file (memfd), not onto disk, and said so in the helper.
6. **Proprietary video with no scores.** The protocol gives no block reason that fits a proprietary format next to missing scores. I used `data_unreadable`.
7. **Clock check not applicable.** Each recording is a single trace with no events, so there is no second clock to align. I stated this in the notebook.
8. **Data not deposited anywhere.** For the open field, slice, histology and western blot data I added a finding about the paper (`other`).

## 4. Runtime and failures

The work took about 3 h 15 min (19:46 to 22:58 UTC); the notebook takes about 40 minutes. One run failed because the data proxy once reported a file as missing. I added retries to the reader (up to four attempts, then the error is raised), and the next fresh run passed. Untracked dotfiles and directories at the repository root (`.bashrc`, `.idea`, `scripts` and others) were not created by me, and I left them as they were.

Files are in `entries/modi-2019/`:
- `reproduce_modi_2019.ipynb`
- `nlg3.py`
- `README.md`
- `entry.yaml`

The attempt record is `attempts/modi-2019-01.yaml`.
