## Report: wimmer-2023, attempt 01

Of the 34 claims, 7 behavioural claims were tested. All 27 others are blocked as `data_missing`, because the pinned OpenNeuro snapshot holds almost none of the data. The entry was locked and run with `tools/entry.py all` (0 errors, the notebook passes in 702 s), and the handover is built. Nothing was committed.

### 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| beh-reward-stay | reproduced | reward β 0.532 [0.421 0.643], z = 9.38 (paper 0.536, z = 9.434) |
| beh-no-model-free-interaction | reproduced | interaction 0.034, p = 0.31; TOST p = 0.027 (paper 0.027) |
| beh-rt-slower-different-start | reproduced | 0.0105 s, z = 2.80, p = 0.005 (paper 0.009) |
| beh-rl-model-comparison | reproduced, rests on an assumption | model-based BIC lowest; all NLL, AIC and BIC within tolerance; fractions 0.875, 0.792 and 0.792 under the three readings |
| beh-option-regression | partially reproduced, rests on an assumption | reward 0.521 (in tolerance); interaction p = 0.19; correlation with w is r = 0.463, p = 0.023, against the paper's 0.663 |
| beh-world-change-cost | reproduced | −0.0471, p = 0.020 (paper −0.0482, p = 0.019) |
| beh-model-based-stable | partially reproduced | different-start interaction absent (p = 0.67); same-start interaction p = 0.052 (paper 0.031) |
| beh-memory-high | blocked, data_missing | neither deposit has the memory probe answers |
| 26 MEG claims | blocked, data_missing | the MEG is not in the snapshot (see below) |

No random draws are used anywhere, so no claim is seed-sensitive.

### 2. The dataset, assumptions and questions

**OpenNeuro ds004398 1.0.0** is the only published snapshot. Its CHANGES file says "Initial release with no data". What I found:
- **Only one recording:** the localizer of sub-231, one of the 24 participants. There are no events files, no participants.tsv and no channels.tsv.
- **The recording is truncated (major):** the `.meg4` file holds 57.9% of the bytes its header describes. Only 239 of 414 channels are stored; the trigger channels, the eye-tracking channels and 63 of the 272 MEG sensors are missing.
- **Trigger codes undocumented (major):** the README gives them as "[Info to be added]", and the events sidecars describe most columns only as "temp".
- **Stray file (minor):** `tmpr6fzgs1v` is a shorter, byte-identical copy of the start of the same `.meg4`.
- **Sidecar errors (minor):** it gives 600 Hz where the header gives 1200 Hz, and the task name as "Memory".

**OSF szjxp** is the authors' own deposit for this paper. The paper's data statement and the dataset's description both link it. It holds the trial-level behaviour of all 24 participants and the authors' RL fits, and I used it under `inputs`. **The paper should be listed on OSF:szjxp.** Two things in it differ from the paper:
- Its `rt` column is centred within each participant, though the data dictionary says 0 to 2.5 s.
- Its RL fit files have fewer parameters than the supplement's models, and their summed likelihoods differ from Table S2.

**Assumptions** (both recorded with `assumed: true`):
- **RL fits:** inverse temperature bounded at 50, a fixed grid of 8 start points, and my reading of which values the decay parameters act on. Refitting the 8 fits that hit the bound with a bound of 1000 changes no criterion.
- **Option regression:** the sign of the per-participant model-based index. I used the interaction with start state *change*, which gives the positive correlation the paper reports; with the *same-start* coding r is −0.463.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings): the RL bound, start points and decay targets; and the coding and sign of the option-regression index.

**Questions to a reader:** none.

### 3. Where the protocol was unclear or did not fit

1. The authors' OSF deposit holds all the behaviour, but the registry lists only OpenNeuro for this paper. I followed step 1.4: I used OSF under `inputs` and kept `data: dataset`. It is unclear whether problems in such a deposit (the centred `rt`, the mismatched RL fits) count as findings about the data. Because findings about the data are shown on the OpenNeuro page, I put the `rt` issue in deviations and the RL-fit mismatch as an `other` finding about the paper.
2. The protocol has no rule for a published snapshot that is only a partial upload, with a fuller unpublished draft. I pinned the snapshot as instructed. I listed the draft's file names only (it adds sub-207) and read none of its data.
3. Mixed models: the paper used R's glmmTMB and nlme, and R is not installable in a locked pip environment. I wrote a Laplace-approximation logistic model in Python (the method glmmTMB uses) and used statsmodels for the linear model. Both are recorded as deviations.
4. RL fits with random start points would fall under the five-seed rule. I used a fixed grid of start points instead, so no generator is needed.
5. CTF files cannot be opened by MNE from a URL. I parsed the `.res4` header in memory, with MNE's reader patched to read bytes, and read single channels by byte-range requests.

### 4. Runtime and failures

- Run started 09:11 and ended about 10:12 UTC. The notebook takes about 11.7 minutes, about 6 of them for the RL fits.
- Early versions of the logistic mixed model did not converge. I fixed this by adding a damped inner Newton step and gradient-based convergence checks.
- The harness created an empty `entries/wimmer-2023/.claude/` directory, and the session had no permission to remove it. It is not ignored by git, so it will be committed with the entry unless removed first. It contains nothing.
- Untracked dotfiles (`.bashrc`, `.vscode` and similar) and a `scripts/` folder also show in `git status`; I did not create or touch them.
