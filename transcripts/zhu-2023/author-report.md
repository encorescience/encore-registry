I did steps 1 to 5 of the Author section and ran the handover. 12 of the 42 claims were tested and 30 are blocked. The entry passes `check` and a clean run in 11.5 minutes, and the attempt record is `attempts/zhu-2023-01.yaml`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| methods-recording-yield | reproduced, resting on an assumption: penetrations counted per shank, 528 against 542 (the files give 264) |
| methods-expert-performance | reproduced (76.9% ± 7.7%) |
| fig2e-selective-counts | reproduced, resting on the tenure assumption (40, 127, 388 against 42, 134, 402) |
| ed4c-preference-counts | not reproduced (209 right and 225 left, against 248 and 289) |
| fig2e-selectivity-dynamics | partially reproduced; part 3 can't be tested, and the result depends on the seed |
| fig2e-response-collapse | partially reproduced; the lobule part can't be tested |
| ed4fg-ramping | reproduced (83.5% ramp, 60% of them up) |
| fig5c-cerebellar-selectivity-abolished | not reproduced (68 neurons against 88; ratio 0.54; paired P = 0.056) |
| methods-purkinje-count | partially reproduced (250 against 244); region counts can't be tested |
| ed9b-few-cs-selective | not reproduced (6.0% of cells, above the 5% bound) |
| fig7c-six-cs-types | not reproduced (best k is 2 under every reading; one outlier cell) |
| fig7c-cs-correct-error-same | reproduced (differences only in the response epoch, which the criterion allows) |
| 22 claims (anatomy, MouseLight, video, behavioural mapping, ALM) | blocked: data missing |
| 8 claims that group units by region | blocked: metadata insufficient |

## 2. The dataset, assumptions and questions

**Version.** I pinned 0.230826.0140, the only published version; the draft is identical.

**What it holds.** 264 behaviour sessions from 36 mice, 1,451 units and 250 Purkinje cells, plus one of the two Sim1-cre mice. It has no anatomy, ALM recordings, behaviour-only mapping sessions, video or lick times.

**Findings recorded about the data:**
- No unit has a CCF position or a lobule. This is major and blocks every claim that groups units by region.
- The trials over which each unit was recorded appear only through the per-spike trial ids. Over all trials of a session, the selective counts drop to 25, 96 and 265. Major.
- The `PhotostimulationType` description is copied from an ALM photoinhibition experiment. The trial table doesn't say which epoch was stimulated. In 150 sessions, some or all photostimulation trials show no light in the laser trace (4,279 of 11,470 trials). Major.
- The laser power has two scales: the 2019 sessions read about 0.076 mW and the 2020 to 2021 sessions about 0.78 mW, a factor of 10.2. Major.
- Minor:
  - the waveform series point to electrode rows past the end of the electrodes table;
  - several columns are described only by their names;
  - unexplained epoch lengths in 14.8% of trials;
  - `experiment_description` disagrees with the trial tables in 50 sessions;
  - mouse BAYLORNL58Z's genotype lists 0 copies of Pcp2-cre.

**Assumptions, each run under every reading:**
- Unit tenure: a unit's trials run from its first to its last trial id.
- Penetrations are counted per shank.
- Fig. 5 sessions: all sessions with delay photostimulation, with the lobule VII site the Methods name as a second reading.
- Two readings of the z-score spread for CS clustering.

**Questions for the paper's authors,** recorded as `methods_unavailable` findings:
- Which trials was each unit analysed over?
- Which recordings and trials make up Fig. 5c?
- How were the CS PSTHs z-scored and resampled for clustering?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. There is no rule for an outcome when one required part of a criterion can't be run. When the testable parts held, I used `partially_reproduced` and said the rest was untested. For ed4c I judged on the counts.
2. Step 1.6 covers method details taken from the paper, not readings of the data that the paper never addresses (tenure, penetrations per shank). I recorded each as an assumption, showed both readings, and set `assumed: true`.
3. Under per-claim seeds, claims that reuse another claim's selection (the 15 + 15 trial split) redraw it. So a unit's preference can differ between claims. I accepted this as the rule requires.
4. A finding cell should load only what it needs, but some findings (tenure, laser power, counts) need the whole dataset. Those cells reuse the loaded sessions.
5. The clock check asks for decoding with shifted labels. I compared counts of selective units with labels shifted by one trial: 24.9% with true labels, 3.1% shifted, against a nominal 1%. I report it as consistent with a shared clock, not proven.
6. It is unclear whether a power scale that is off by a factor of 10 in some sessions is major ("scale differs between files") or minor ("wrong conversion factor"). I chose major.

## 4. Runtime and failures

The work took about 1 h 40 min, from 04:56 to about 06:35 UTC. Each full notebook run takes about 11.5 minutes with 1.1 GB peak memory. Loading threads in parallel gave no speed-up because h5py serialises them, so the helper uses separate processes.

I couldn't remove an empty `entries/zhu-2023/.claude/.cc-writes` folder: the command needed approval, which this session can't grant. Git ignores empty folders, so it won't be committed. The untracked dotfiles and `scripts` in the repository root are device files the sandbox created before the run started; I left them alone.
