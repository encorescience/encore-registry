I finished steps 1 to 6 of the Author section. The entry is at `entries/malfatti-2026/`, the record at `attempts/malfatti-2026-02.yaml`, and the handover package in `executed/malfatti-2026/handover/`. The notebook ran clean under `entry.py all` and `check` reports 0 errors. I did not verify my own work, and I did not commit.

### 1. Outcome per claim (34 claims)

| Claim | Outcome |
|---|---|
| fig1fh-no-genotype-effect-learning | reproduced (genotype p 0.20 to 0.99 over all readings) |
| fig1fh-session-effect | reproduced |
| prehension-overlap | partially reproduced (failed prehensions overlap more than successful ones in every session, but at most 1 of 10 values is within tolerance) |
| fig4b-clz-improves-success | reproduced (Cre+ CLZ against saline p = 0.002; controls p = 0.59) |
| fig4d-theta-genotype | not reproduced |
| fig4e-high-theta-accuracy | not reproduced |
| fig4fh-gamma-session13 | partially reproduced, `assumed: true` |
| supfig7-lfp-nonprehension | not reproduced |
| 21 calcium imaging and assembly claims | blocked, too_large |
| supfig1-cfos-validation, fig5b, fig5d, fig5gh, fig5i | blocked, data_missing |

For the 21 imaging claims, the dandiset holds only raw miniscope video: 342 AVI files, 89.4 GB, with no cell traces. Streaming alone takes about 21 minutes. CNMF-E on 28 recordings would take hours, and CaImAn is distributed through conda, so it cannot go in the locked pip environment.

### 2. What was found about the dataset

**Critical findings:**
- **Duplicate files.** In all 13 mice of the learning group, the Session6 file is an exact copy of Session5.
- **Different clocks.** Tracking and LFP are on different clocks for the four control mice dated 2021-12-31 (sub-69107, -69109, -69110, -69204). The prehension-locked LFP peaks 7 to 9 s before the tracking's onsets, or nowhere. Two other files are also offset. The LFP claims were run on the files' clock and, as a variant of my own, on a realigned clock; the outcomes are the same.

**Major findings:**
- The miniscope files hold no cell traces.
- The caspase group, the histology and sessions 1 to 7 of the LFP group are not in the dandiset.

**Minor findings:**
- sub-67314 session 1 has only 20 s of tracking.
- LFP values labelled volts are microvolts.
- Each LFP file holds one unidentified channel.
- sub-67584's LFP is about 20 times larger than the others.
- One file (sub-66415 Session6) gives the genotype as "unknown".
- Session dates are placeholders.
- All subjects are labelled female; the paper says the miniscope mice were male.
- The miniscope group has one control mouse more than the paper analysed, and which one was left out is not said.
- The session 5 split time is not in the files.

**Assumptions:**
- fig4fh rests on two choices. First, an ANOVA on ranks stands in for the paper's ANOVA-type statistics, picked by Shapiro's test as the paper's rule says. Second, it uses the files' clock. With a plain ANOVA, or on the realigned clock, most readings give not reproduced.
- Learning-group session 5 is split at 300 s, as the Methods say.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- What spectrogram window and "cumulative mean" normalisation were used?
- What were the per-mouse session 5 split times?

There is also a `code_mismatch` finding: the code detects prehensions from the left paw and first finger, while the Methods say the paw and three fingers. The code's onset threshold also finds no onsets when more than about 14% of frames are within prehension blocks.

**Questions asked of a reader:** none.

### 3. Where the protocol was unclear or missing something
1. **Broken clock.** The protocol says to name a session whose clock can't be established, but not what to do when a clock is shown to be offset. I tested on the files' clock, added a realigned variant, and rated the finding critical.
2. **Test choice by Shapiro.** There is no guidance on which data Shapiro's test is applied to. I applied it to the pooled values entering each test.
3. **Missing statistic.** ANOVA-type statistics (nparLD) are not available in Python; I used a mixed ANOVA on ranks as the stand-in and showed both.
4. **Finding cells.** Findings shown by the shared `sanity` cells use that tag as their `output`.
5. **Methods versus code.** There is no rule for when a Methods detail and the code's default differ but no claim depends on it (the onset threshold quirk). I recorded it as `code_mismatch`.

### 4. Runtime and failures
- The notebook takes about 12 minutes; most of that is streaming the tracking of 224 files and the LFP of 33.
- The whole session took about 1.5 hours.
- Early runs had issues, all fixed:
  - a genotype mis-assignment caused by the "unknown" file;
  - a weak clock check, replaced by the prehension-locked LFP scan;
  - a syntax error in the notebook generator.
- I did not come across any earlier attempt's results.
