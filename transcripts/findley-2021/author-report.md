Steps 1 to 6 of the Author section are done for findley-2021. The entry is locked, its checks pass (0 errors), and it ran from a clean environment twice (846 s the last time). The handover package is in `executed/findley-2021/handover/`. I did not verify my own work, and nothing was committed.

## 1. Outcomes (41 claims)

| Claim | Outcome |
|---|---|
| fig2b-first-session-above-chance | Partially reproduced: 19 of 20 mice above chance, mean 74.4%, SD 9.2%. The count cannot reach 24 ± 2.4 because the first sessions of 5 mice are not in the dataset. |
| fig2b-exceed-80-within-four | Blocked, data_missing: 16 of 20 mice. The first sessions of 6 of the paper's 26 mice are missing, so the count could be anywhere from 16 to 22. |
| fig2s1-80-20-learning | Partially reproduced: first-session mean 62.7%, within tolerance; 13 or 14 mice exceed 70%, against 17 ± 1.7. |
| fig2c-omission-chance | Not reproduced: 52.8% correct on 0:0 trials, one-sided p = 0.0011. With the paper code's contamination rule, p = 0.9988 (the paper gives 0.9989). |
| fig2d-performance-drops-with-ratio | Reproduced: 75.9 > 70.5 > 54.8%, every pair p ≤ 0.018, 18 mice. |
| fig2e-constant-gradient-equal | Reproduced: no difference. The per-mouse test gives p = 0.465, the paper's exact value. |
| fig3bc-shorter-sniffs-in-trials | Partially reproduced: holds in 10 of 11 mice. Marked `assumed` because it rests on my choice of peak threshold. |
| fig2c-omission-slower-tortuous, fig2d-duration-tortuosity-80-60, fig2d-100-0-longer, fig3a, fig3-sampling | Blocked, data_missing (no tracking). The parts that need only trial times or sniffing all agree with the paper. |
| fig2s2a-vanillin, fig2f-naris-occlusion | Blocked, metadata_insufficient: the odorant and stitch condition of each session are not in the files. |
| 4 Figure 1 claims, fig3f, 22 claims on Figures 5 to 10 | Blocked, data_missing. |

## 2. What I found about the dataset

- **Pinned version:** 0.220125.2004, the only published version; the draft has the same 1121 assets and size.
- **What it holds:** a trial table per session file, and a sniff signal in 122 files. There is no tracking, nose-poke stream, calibration or odor-map data, although the description says it holds movement tracking. The Dryad deposit the paper cites answers that the dataset "cannot be viewed", so those data are not public anywhere I could find.
- **Copied trial tables (critical):** one 160-trial table is in 124 files across 14 mice. Its sniff signal aligns with it only in mouse 2054's interleaved session 3, so the other 123 files are copies; they include the first 100:0 session of mice 2058 to 2062. Two more tables are each duplicated once.
- **Copied sniff signals (critical):** the 122 sniff files hold only 27 distinct recordings, one of them in 33 files. In each group, the sniffing is locked to the trial starts of one file only (z 8.6 to 45.2); every other file gives z between -2.7 and 2.4. One recording holds almost no sniffing.
- **Minor and major metadata problems:**
  - The sniff `rate` attribute is 0.00125, the sample period of an 800 Hz signal.
  - The trial columns have no code key; I took the codes, including the thresholding ones, from the paper's code.
  - 240 files have a placeholder start time of 2021-01-01.
  - Every trial table starts with a row that is all NaN.
- **Assumption:** a sniff peak must have a prominence of at least 0.1 times the session's interquartile range. Without any threshold the detector finds about 83 Hz of noise; 0.3 gives the same outcome.
- **Questions for the paper's authors:** what peak criterion the sniff detection used, and over which pool the 5th and 95th percentiles of sniff duration were taken.
- **Question to a reader** (`questions/findley-2021.yaml`): should fig2c-omission-chance apply the code's contamination rule, which reproduces the paper's p value?

## 3. Where the protocol was unclear

1. **Claims with one testable measure out of two** (duration testable, tortuosity not): the protocol does not say what to do. I blocked them as data_missing and gave the testable part in the notes and the notebook.
2. **Expected counts that cannot be reached because sessions are missing,** while the other expected values match: no rule covers this. I used partially_reproduced when another expected value was testable and matched. When the count was the only expected value, I blocked the claim as data_missing and reported the possible range.
3. **Copied recordings:** "count each recording once" does not say which copy to keep. I kept the file whose trial table the sniff signal aligns with.
4. **A trial-table code mapping from the paper's own code** (the thresholding codes): it is unclear whether that is a `with_labels` input that needs a link claim. I treated it as a method detail from the paper's code, listed it under `inputs`, and added no link claim.
5. **Randomness in a data check:** the seed rule covers only claims. I seeded the alignment check from `crc32("findley-2021/sniff-alignment")`.
6. **Run start time:** `date -u` read 23:25 a few minutes into the run, and the deadlines were taken from the prompt. No step depended on the exact times.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 14 minutes (846 s), with a peak memory of 1.3 GB. The whole session took about 1.5 hours of the 5 allowed.
- **Failures:** nothing failed.
- **Untracked files I did not create:** `git status` shows dotfiles (`.bashrc`, `.gitconfig`, `.vscode` and others) and a `scripts/` folder. I left them alone.
- **Dataset listing:** the dandiset may be the only DANDI deposit for this paper, as no other was found; I am not proposing one to add.
