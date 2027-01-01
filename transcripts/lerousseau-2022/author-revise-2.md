# lerousseau-2022 · author-revise-2 · run 53125817569

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/lerousseau-2022/verifier-2-report.md; ls entries/lerousseau-2022 transcripts/lerousseau-2022 paper questions; git status --short | head
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Fri Jan  1 10:44:15 UTC 2027
# Verifier report, round 2: Pesnot Lerousseau et al. 2022, ds003922 v1.0.1

Cell indices count from 0 in the current notebook. Counts from the files: 36 claims and 36 outcomes (8 reproduced, 13 partially reproduced, 11 not reproduced, 4 blocked).

## 1. Outcomes and assumptions

**I agree with all 36 outcomes.** This includes the three source claims blocked by `not_runnable`, where I had written "other". The record now says the data exist and the limit is one of tools and time. The protocol text is not among my materials, so I rely on the author's account of what that reason covers.

Every `assumed: true` outcome states its assumptions, and they are reasonable. These rest most heavily on them:

| Claim(s) | What decides the outcome |
|---|---|
| `corr-better-predictor-than-lag` | Refitted time constants. Under Table 1's constants the difference is not significant (stated). |
| `suppfig2-rt-faster-causality` | Raw, not log, reaction times (stated). |
| `fig3c-activity-not-predict-order-report` | Base p = 0.051, but 0.006 without the four doubtful participants (stated). |
| `suppfig7-stable-across-halves` | Fitting each half alone. The other reading gives partial (stated). |
| `suppfig4-late-cluster` | No baseline. With a baseline it would be partial. The notes say the right side "alone meets the criterion" but do not say "partial". |
| `fig4b-causality-mcda`, `-mcdv`, `fig4b-order-mcda`, `-mcdv` | TRF base settings decide partial against full (stated). |
| `fig4b-causality-mcdcorr`, `fig4b-order-mcdcorr`, `fig4b-order-mcdlag` | TRF base settings decide not reproduced against partial. **This is not stated** (see 3, point A). |
[... 521 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lerousseau-2022/author-revise-1-report.md; cat entries/lerousseau-2022/README.md entries/lerousseau-2022/entry.yaml; wc entries/lerousseau-2022/*; ls attempts* records* 2>/dev/null | head; grep -rl "lerousseau-2022-01" --include=*.yaml --include=*.json . | head; cat questions/README.md; df -h . ; nproc; free -g
```

```
The round 1 revision of `lerousseau-2022-01` is finished and no outcome changed. The full run passes in 55 minutes, `entry.py check` gives 0 errors, and I checked the text against the new outputs. Nothing is committed.

**Outcomes**
- The verifier's outcome matches mine on all 36 claims.
- The one disagreement is the reason for blocking three source localization claims. The verifier says `other`. I kept `not_runnable`, which the protocol gives to software that cannot be installed in the locked environment. This is recorded in the round.

**Corrected**
- **Unscaled signals (problem 1):** the verifier was right that this variant was an artefact. The corrected fit matches the base, and the MCD_CORR clusters of 91 and 92 sensors are gone and no longer cited.
- **Epoch rejection:** it now uses the window about the first event. 20 epochs are rejected instead of 18, and all MEG numbers were updated.
- **Wording:**
  - The temporal response function settings are now stated as assumptions. For MCD_A and MCD_V in the two tasks they decide between partial and full reproduction.
  - A posterior place for MCD_V is no longer implied.
  - The text now says that the larger absolute field in causality blocks fails on the right side.
- **Loading the recordings:** my first full run hung while loading the data and timed out. The likely cause is a deadlock in how worker processes were started. I changed that, and the two participants I compared gave identical data.

**Added**
- **Finger analysis:** the early finger clusters disappear when sequences are balanced, so they probably come from the stimuli. A late finger cluster remains at 1248 to 1284 ms, so the claim stays not reproduced. I added a question for the authors as the last finding.
- **Other checks the verifier asked for:**
  - wider search bounds for the time constants
  - sequences 2 and 6 exchanged throughout
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/lerousseau-2022-01.yaml; cat attempts/lerousseau-2022-01.yaml | head -c 60000
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4dff118-b126-40f0-a231-3bb982808a7e/tool-results/by18kz2n6.txt

Preview (first 2KB):
 1334 14321 91198 attempts/lerousseau-2022-01.yaml
schema_version: 3
id: lerousseau-2022-01
datasets:
- archive: openneuro
  id: ds003922
  version: 1.0.1
  doi: 10.18112/openneuro.ds003922.v1.0.1
  relation: primary
paper: doi:10.1038/s41467-022-29687-6
date: '2027-01-01'
entry: lerousseau-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/lerousseau-2022 2>/dev/null; cat transcripts/lerousseau-2022/author-revise-1.md | wc; python - <<'E'
import json
nb=json.load(open('entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}")
    if i<=60: print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (58.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4dff118-b126-40f0-a231-3bb982808a7e/tool-results/bbyps0a0s.txt

Preview (first 2KB):
total 1436
drwxr-xr-x 3 runner runner    4096 Jan  1 10:11 .
drwxr-xr-x 3 runner runner    4096 Jan  1 10:44 ..
-rw-r--r-- 1 runner runner     325 Jan  1 10:11 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 09:28 .venv
-rw-r--r-- 1 runner runner 1449181 Jan  1 10:11 reproduce_lerousseau_2022.ipynb
-rw-r--r-- 1 runner runner     179 Jan  1 10:11 result.json
   3024   29438  211513

#### 0 markdown  cell-000
# Pesnot Lerousseau et al. (2022) from OpenNeuro ds003922

Tests the claims of Pesnot Lerousseau, Parise, Ernst and van Wassenhove (2022), "Multisensory correlation computations in the human brain identified by a time-resolved encoding model", Nature Communications, [doi:10.1038/s41467-022-29687-6](https://doi.org/10.1038/s41467-022-29687-6).

Dataset: OpenNeuro ds003922, snapshot 1.0.1, [doi:10.18112/openneuro.ds003922.v1.0.1](https://doi.org/10.18112/openneuro.ds003922.v1.0.1). It is the latest snapshot and the one whose README gives the paper. Snapshot 1.0.0 differs only in the source data tables, README, CHANGES and dataset description. Every file is read by its version in this snapshot and kept in memory; the next cell prints the identifiers of the tables used, and the identifiers of two recordings are printed with the duplicate found below.

[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p attempts/lerousseau-2022-01.yaml | head -c 29000
```

```
schema_version: 3
id: lerousseau-2022-01
datasets:
- archive: openneuro
  id: ds003922
  version: 1.0.1
  doi: 10.18112/openneuro.ds003922.v1.0.1
  relation: primary
paper: doi:10.1038/s41467-022-29687-6
date: '2027-01-01'
entry: lerousseau-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/lerousseau-2022-01.yaml | head -c 29500
```

```
ources
  outcome: blocked
  blocked_by: not_runnable
  notes: The source localization needs FreeSurfer surfaces and a three-layer head model of each participant's
    MRI. The data for it are in the archive, an MRI with fiducials of all 13 participants and 8 empty
    room recordings, but no surfaces. The block is one of tools and time. FreeSurfer cannot be installed
    from the Python package index, where the locked environment of an entry comes from, and takes hours
    per participant. A template brain in place of each participant's own was not tried, because it departs
    from the Methods and could not decide the claim. Nothing was computed.
- claim: suppfig4-late-cluster
  outcome: not_reproduced
  notebook: reproduce_lerousseau_2022.ipynb
  output: claim:suppfig4-late-cluster
  measured:
  - 1652
  - 1600
  notes: A late cluster is significant on each side, left 1652 to 1752 ms (p = 0.027) and right 1600
    to 1712 ms (p = 0.017), under five seeds. Neither lasts to the end of the epoch, and only the right
    one starts within tolerance, so no side meets the criterion. The effect is there but is shorter.
    With a baseline the right one runs from 1600 to 1800 ms (p = 0.0019) and alone meets the criterion.
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 attempts/lerousseau-2022-01.yaml | head -c 29900; echo; echo =====; tail -c 2900 attempts/lerousseau-2022-01.yaml
```

```
<persisted-output>
Output too large (32KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4dff118-b126-40f0-a231-3bb982808a7e/tool-results/b94tcoesi.txt

Preview (first 2KB):
nificant cluster in temporal order blocks (smallest p = 0.16; 0.15 to 0.16
    over seeds). Mean rho over all sensors is -0.032 and the best sensor has 0.055, against the printed
    0.17. Some readings give significant clusters of 3 to 11 sensors with rho of 0.04 to 0.08, and no
    reading gives one on both sides with a rho within tolerance. With unscaled signals the result is
    the same as in the base (-0.032). Open for the paper's authors, the lags, penalty, scaling, unit
    of test and sensors of the fits.
  deviations:
  - Epoch time zero is assumed to be the first sound or flash of each sequence, because the paper plots
    from stimulus onset and does not say whether the trigger or the first event is meant; the trigger
    is run as a variant.
  - No baseline correction is assumed, as the Methods name none; -200 to 0 ms is run as a variant.
  - The paper's preprocessing is rebuilt with MNE, signal space separation with an automatic search
    for noisy sensors, no alignment of head positions, and ICA components picked automatically (99%
    of the variance, at most two for the heartbeat and two for blinks), since the paper gives neither
    the sensors nor the components it removed. The channel named EOG063 is used as the heartbeat and
    EOG062 as the eye channel, which is what they hold. In four participants the blink removal is doubtful
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; python - <<'E'
import json,os
nb=json.load(open('executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))
out=[]
for i,c in enumerate(nb['cells']):
    out.append(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}")
    out.append(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        out.append('>>> '+t)
open(os.environ['TMPDIR']+'/w/nb.txt','w').write('\n'.join(out))
E
wc $TMPDIR/w/nb.txt; echo $TMPDIR; head -c 29000 $TMPDIR/w/nb.txt; cat executed/lerousseau-2022/.clean-run.json executed/lerousseau-2022/result.json
```

```
2556  39957 255444 /tmp/claude-1001/w/nb.txt
/tmp/claude-1001

#### 0 markdown  cell-000
# Pesnot Lerousseau et al. (2022) from OpenNeuro ds003922

Tests the claims of Pesnot Lerousseau, Parise, Ernst and van Wassenhove (2022), "Multisensory correlation computations in the human brain identified by a time-resolved encoding model", Nature Communications, [doi:10.1038/s41467-022-29687-6](https://doi.org/10.1038/s41467-022-29687-6).

Dataset: OpenNeuro ds003922, snapshot 1.0.1, [doi:10.18112/openneuro.ds003922.v1.0.1](https://doi.org/10.18112/openneuro.ds003922.v1.0.1). It is the latest snapshot and the one whose README gives the paper. Snapshot 1.0.0 differs only in the source data tables, README, CHANGES and dataset description. Every file is read by its version in this snapshot and kept in memory; the next cell prints the identifiers of the tables used, and the identifiers of two recordings are printed with the duplicate found below.

The claims file was written from the version of record as served by PubMed Central (PMC9072402), the Supplementary Information, the Peer Review File and the Reporting Summary. No code was available.

Thirteen people saw and heard the same six sequences of five sounds and five flashes and judged whether the two streams had a common cause (causality judgment, CJ) or which came first (temporal order judgment, TOJ). The Multisensory Correlation Detector (MCD) turns each sequence into a correlation signal (MCD_CORR) and a lag signal (MCD_LAG).

| Claim | Status |
|---|---|
| `judgments-weakly-correlated` | tested |
| `fig2b-mcdcorr-predicts-causality` | tested |
| `fig2c-mcdlag-predicts-order` | tested |
| `corr-better-predictor-than-lag` | tested |
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59000 attempts/lerousseau-2022-01.yaml | grep -n "^- claim: fig4c-unit-sources" ; awk '/^- claim: fig4c-unit-sources/{p=1} p' attempts/lerousseau-2022-01.yaml | head -c 29500
```

```
22:- claim: fig4c-unit-sources
- claim: fig4c-unit-sources
  outcome: blocked
  blocked_by: not_runnable
  notes: The source localization needs FreeSurfer surfaces and a three-layer head model of each participant's
    MRI. The data for it are in the archive, an MRI with fiducials of all 13 participants and 8 empty
    room recordings, but no surfaces. The block is one of tools and time. FreeSurfer cannot be installed
    from the Python package index, where the locked environment of an entry comes from, and takes hours
    per participant. A template brain in place of each participant's own was not tried, because it departs
    from the Methods and could not decide the claim. Nothing was computed.
- claim: fig4c-mcdlag-no-source
  outcome: blocked
  blocked_by: methods_underspecified
  notes: The paper names no test or threshold for the absence of a source, and its code, which could
    give one, is not in the dataset. The source maps the criterion asks to show need the FreeSurfer
    step that could not be run. Question for the authors, by what test was the MCD_LAG fit found to
    have no consistent source?
- claim: suppfig7-stable-across-halves
  outcome: not_reproduced
  notebook: reproduce_lerousseau_2022.ipynb
[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 57500 $TMPDIR/w/nb.txt | tail -c +28500
```

```
17   0.49      0.9    1.3   0.92  MEG2541  MEG1421  MEG1741   0.09   0.28   0.19
Lb160367   0.13   0.04   0.68     0.98    0.6   0.98  MEG1711  MEG0521  MEG2541   0.09    0.1   0.53
Mb160304   0.35   0.22    0.5     1.14   1.14   1.16  MEG2541  MEG0311  MEG2541   0.21   0.14   0.48
Mk150295   0.42   0.01   0.68     1.02    0.6   1.02  MEG1311  MEG1521  MEG2541   0.07   0.09   0.53
Mp110340   0.15   0.04   0.66     0.84   0.78   0.84  MEG2541  MEG1421  MEG1531   0.09   0.11   0.49
Mp150285    0.3   0.04   0.77     1.06    1.0   1.06  MEG0721  MEG1411  MEG2541   0.07   0.34   0.39
Rt160359   0.12   0.25   0.77     0.68   0.68   0.68  MEG1741  MEG0521  MEG0521   0.11   0.36   0.63
Sl160372   0.21    0.3   0.35      0.6    0.6   1.08  MEG0111  MEG0141  MEG2541    0.1    0.1   0.46
most regular channel at a heartbeat's period, participants: {'EOG063': 11} ; median regularity: {'ECG064': 0.23, 'EOG062': 0.07, 'EOG063': 0.68}


#### 12 code ['finding-missing-blocks'] cell-011
runs = al[al.task < 2].groupby(["sub", "task"]).run.nunique().unstack()
bl = beh.groupby(["sub", "task"]).blockNumber.nunique().unstack()
tr = pd.concat({"MEG blocks": runs, "behavior blocks": bl, "MEG trials": al[al.task < 2].groupby(["sub", "task"]).size().unstack(),
                "behavior trials": beh.groupby(["sub", "task"]).size().unstack()}, axis=1)
print(tr.loc[(runs != 3).any(axis=1) | (bl != 3).any(axis=1)], "\ncolumns 0: causality, 1: temporal order; all other participants have 3 blocks of each")
print("AV trials: MEG", (al.task < 2).sum(), ", behavior", len(beh), ", paper", 13 * 900, "; all MEG trials", len(al), ", paper 19500")
>>>              MEG blocks    behavior blocks    MEG trials      behavior trials     
task                  0  1               0  1          0    1               0    1
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 86500 $TMPDIR/w/nb.txt | tail -c +57400
```

```
r.pvalue:.3g}; linear model p = {l['p'][1]:.3g}; higher for causality in {(d > 0).sum()} of 13")
>>> T1 Table 1                         mixed model, 1 - SSE/SST   difference 0.193 +- 0.191, paired p = 0.333; linear model p = 0.326; higher for causality in 9 of 13
T1 Table 1                         mixed model, squared r     difference -0.063 +- 0.068, paired p = 0.371; linear model p = 0.418; higher for causality in 6 of 13
T1 Table 1                         own fit, 1 - SSE/SST       difference -0.063 +- 0.068, paired p = 0.373; linear model p = 0.432; higher for causality in 6 of 13
T1 Table 1                         own fit, squared r         difference -0.062 +- 0.068, paired p = 0.374; linear model p = 0.433; higher for causality in 6 of 13
T2 refitted                        mixed model, 1 - SSE/SST   difference 0.426 +- 0.183, paired p = 0.0382; linear model p = 0.0259; higher for causality in 12 of 13
T2 refitted                        mixed model, squared r     difference 0.169 +- 0.036, paired p = 0.00048; linear model p = 0.000162; higher for causality in 12 of 13
T2 refitted                        own fit, 1 - SSE/SST       difference 0.194 +- 0.033, paired p = 8.17e-05; linear model p = 5.94e-06; higher for causality in 13 of 13
T2 refitted                        own fit, squared r         difference 0.194 +- 0.033, paired p = 8.18e-05; linear model p = 5.97e-06; higher for causality in 13 of 13
T1, sequences 2 and 6 exchanged    mixed model, 1 - SSE/SST   difference 0.408 +- 0.176, paired p = 0.0393; linear model p = 0.0389; higher for causality in 12 of 13
T1, sequences 2 and 6 exchanged    mixed model, squared r     difference 0.151 +- 0.026, paired p = 8.33e-05; linear model p = 0.00141; higher for causality in 13 of 13
T1, sequences 2 and 6 exchanged    own fit, 1 - SSE/SST       difference 0.153 +- 0.029, paired p = 0.000186; linear model p = 0.00245; higher for causality in 13 of 13
T1, sequences 2 and 6 exchanged    own fit, squared r         dif
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 115500 $TMPDIR/w/nb.txt | tail -c +86400
```

```
uster): 9 clusters with p < 0.05, 6 with p <= 0.01
    - p = 0.0001, 1184 to 1344 ms, peak 1192, sensors 39 (left 33, right 6), mean position x -7.6, y 4.2 cm
    + p = 0.0001, 732 to 876 ms, peak 772, sensors 22 (left 22, right 0), mean position x -8.5, y -0.4 cm
    - p = 0.0001, 708 to 832 ms, peak 744, sensors 16 (left 1, right 15), mean position x 5.3, y -1.5 cm
    + p = 0.0002, 1148 to 1228 ms, peak 1164, sensors 23 (left 0, right 21), mean position x 4.8, y -5.6 cm
    + p = 0.0003, 1236 to 1312 ms, peak 1272, sensors 28 (left 1, right 26), mean position x 5.6, y -5.4 cm
    - p = 0.0026, 1600 to 1712 ms, peak 1692, sensors 16 (left 0, right 16), mean position x 5.0, y -5.3 cm
    - p = 0.0188, 1088 to 1184 ms, peak 1112, sensors 11 (left 0, right 11), mean position x 6.5, y 10.5 cm
    + p = 0.0289, 608 to 688 ms, peak 636, sensors 10 (left 0, right 10), mean position x 9.4, y 6.8 cm
    + p = 0.0354, 1652 to 1752 ms, peak 1732, sensors 11 (left 11, right 0), mean position x -7.1, y -1.0 cm
    left: 732 to 876 ms (paper 200 to 1250), p = 0.0001, covers 700 ms: False, onset within tolerance: False, offset: False
    right: 708 to 832 ms (paper 375 to 1200), p = 0.0001, covers 700 ms: False, onset within tolerance: False, offset: False
p of the left cluster near 700 ms over the five seeds: P1 [0.0007, 0.001, 0.0009, 0.0007, 0.0008] P2 [0.0001, 0.0004, 0.0004, 0.0004, 0.0004]
p of the right cluster near 700 ms over the five seeds: P1 [0.0009, 0.0012, 0.001, 0.0009, 0.0014] P2 [0.0001, 0.0004, 0.0004, 0.0004, 0.0004]

>>> 
zero at the event, baseline True, P1: 6 clusters with p < 0.05, 5 with p <= 0.01
    + p = 0.0003, 352 to 744 ms, peak 636, sensors 20 (left 0, right 20), mean position x 8.4, y 8.3 cm
    - p = 0.0006, 708 to 896 ms, peak 744, sensors 20 (left 0, right 20), mean position x 6.0, y -2.4 cm
    - p = 0.0011, 1184 to 1340 ms, peak 1292, sensors 36 (left 33, right 3), mean position x -8.2, y 2.7 cm
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 144500 $TMPDIR/w/nb.txt | tail -c +115400
```

**Agent calls Bash**

```bash
head -c 173500 $TMPDIR/w/nb.txt | tail -c +144400
```

```
1 Hz high-pass)
sensors  measure taus    model  CORR CJ  se CORR CJ  p CORR CJ  CORR TOJ  p CORR TOJ  CORR CJ-TOJ  p CORR CJ-TOJ  p CORR both  LAG CJ  p LAG CJ  LAG TOJ  p LAG TOJ  p LAG both
   both rms_time   T1    mixed    1.055       1.973      0.595     0.055       0.970        1.000          0.701        0.669   1.153     0.561   -2.851      0.047       0.512
   both rms_time   T1 ordinary    1.055       2.925      0.719     0.055       0.983        1.000          0.796        0.774   1.153     0.694   -2.851      0.259       0.660
   both rms_time   T2    mixed    0.431       1.977      0.828     0.197       0.893        0.234          0.928        0.808   1.052     0.596   -2.854      0.047       0.487
   both rms_time   T2 ordinary    0.431       2.927      0.883     0.197       0.938        0.234          0.952        0.871   1.052     0.720   -2.854      0.259       0.641
   both  rms_all   T1    mixed    0.766       2.408      0.751    -0.886       0.630        1.652          0.611        0.970  -0.440     0.856   -4.239      0.019       0.147
   both  rms_all   T1 ordinary    0.766       3.379      0.821    -0.886       0.746        1.652          0.704        0.978  -0.440     0.897   -4.239      0.119       0.280
   both  rms_all   T2    mixed    0.992       2.406      0.681    -0.421       0.819        1.413          0.664        0.860  -0.462     0.849   -4.197      0.020       0.149
   both  rms_all   T2 ordinary    0.992       3.378      0.770    -0.421       0.878        1.413          0.745        0.895  -0.462     0.892   -4.197      0.123       0.282
   both   signed   T1    mixed    2.950       3.710      0.430     1.873       0.598        1.077          0.833        0.343   0.470     0.900   -1.660      0.640       0.815
   both   signed   T1 ordinary    2.950       5.429      0.588     1.873       0.709        1.077          0.884        0.513   0.470     0.931   -1.660      0.740       0.872
   both   signed   T2    mixed    3.549       3.
[... 234 more lines not kept]
```

```
[(GL.cluster == "late") & (GL.band == "1-40")]
print("BASE:"); show(l1.iloc[:1]); print("all readings, 1-40 Hz:"); show(l1); print("variant without the 1 Hz high-pass:"); show(GL[(GL.cluster == "late") & (GL.band == "low")])
>>> BASE:
 removed sensors  measure  slope   sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ    TOJ  se_TOJ  p_TOJ
    True    both rms_time  False 93.1619 0.1221   0.0021          0.002             0.0 0.1116 0.0354 0.0016 0.0991  0.0385 0.0101
all readings, 1-40 Hz:
 removed sensors  measure  slope    sd_fT   inter  p_inter  p_LR_no_inter  p_LR_task_only      CJ  se_CJ   p_CJ     TOJ  se_TOJ  p_TOJ
    True    both rms_time  False  93.1619  0.1221   0.0021         0.0020          0.0000  0.1116 0.0354 0.0016  0.0991  0.0385 0.0101
    True    both rms_time   True  93.1619  0.1272   0.0014            NaN             NaN  0.1055 0.0627 0.0922  0.1370  0.0671 0.0410
    True    both  rms_all  False 107.1061  0.1189   0.0027         0.0027          0.0000  0.0996 0.0342 0.0036  0.0918  0.0371 0.0133
    True    both  rms_all   True 107.1061  0.1206   0.0026            NaN             NaN  0.0800 0.0640 0.2114  0.1149  0.0580 0.0477
    True    both   signed  False 101.5097 -0.0106   0.7853         0.7853          0.0019 -0.0884 0.0271 0.0011 -0.0576  0.0288 0.0456
    True    both   signed   True 101.5097 -0.0130   0.7397            NaN             NaN -0.1062 0.0428 0.0130 -0.0548  0.0326 0.0932
    True    left rms_time  False 102.3118  0.1135   0.0041         0.0041          0.0000  0.0932 0.0335 0.0054  0.0909  0.0370 0.0142
    True    left  rms_all  False 117.6090  0.1134   0.0042         0.0042          0.0001  0.0895 0.0331 0.0068  0.0800  0.0361 0.0266
    True    left   signed  False 127.9952  0.0243   0.5341         0.5341          0.0116 -0.0571 0.0269 0.0338 -0.0595  0.0289 0.0394
    True   right rms_time  False  99.1589  0.1131   0.0042         0.0042          0.0001  0.0967 0.0342 0.0047  0.0760  0.0364 0.
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 202500 $TMPDIR/w/nb.txt | tail -c +173400
```

```
o in it 0.428, all sensors 0.415, best sensor 0.729

>>>    T2 time constants: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.403, all sensors 0.391, best sensor 0.706
   no 1 Hz high-pass: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.357, all sensors 0.345, best sensor 0.630

>>>    sequence left out in everyone: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.416, all sensors 0.405, best sensor 0.702
   2 and 6 exchanged: largest positive cluster p = 0.0005, 96 sensors (left 43, right 51), centre x 0.4, y -0.1 cm (all sensors -0.0); rho in it 0.281, all sensors 0.264, best sensor 0.483

>>>    2 and 6 exchanged, fitted so: largest positive cluster p = 0.0005, 96 sensors (left 43, right 51), centre x 0.4, y -0.1 cm (all sensors -0.0); rho in it 0.278, all sensors 0.262, best sensor 0.482
   R2, penalty 1e-06: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.428, all sensors 0.415, best sensor 0.729

>>>    R2, penalty 0.0001: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.428, all sensors 0.415, best sensor 0.729
   R2, penalty 0.01: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.419, all sensors 0.406, best sensor 0.712
   R2, penalty 1: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.345, all sensors 0.334, best sensor 0.576

>>>    R2, penalty 100: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm (all sensors -0.0); rho in it 0.188, all sensors 0.182, best sensor 0.319
   R2, penalty 1
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 231000 $TMPDIR/w/nb.txt | tail -c +202400
```

```
s', 'sequence left out in everyone', '2 and 6 exchanged, fitted so']


#### 93 markdown  cell-092
**Result: partially reproduced.** MCD_A predicts the temporal order blocks in a cluster of 98 sensors on both sides (p = 0.0001), positive in 13 of 13 participants. Rho is 0.186 in the cluster, 0.179 over all sensors and 0.380 at the best sensor, above the printed 0.13. With refitted time constants it is 0.142, and some other settings changed alone bring it within tolerance too. The base settings of the fit are assumed, and this choice decides between partial and full reproduction.

#### 94 markdown  cell-093
## MCD_V in temporal order blocks

> In temporal order judgment blocks the MCD_V unit predicts MEG activity in a bilateral posterior cluster (rho = 0.16). (`fig4b-order-mcdv`)

#### 95 code ['claim:fig4b-order-mcdv'] cell-094
claim_trf(1, 1, "fig4b-order-mcdv", (0.16,))
>>> BASE, MCD_V in TOJ blocks: largest positive cluster p = 0.0001, 100 sensors (left 47, right 51), centre x 0.0, y -0.3 cm (all sensors -0.0); rho in it 0.391, all sensors 0.383, best sensor 0.684; positive clusters with p < 0.05: 1
   smallest p over the five seeds: [0.0001, 0.0001, 0.0001, 0.0001, 0.0001]
   paper 0.16: within 10% for cluster False, all sensors False, best sensor False
   per participant, in the cluster: [0.3  0.35 0.33 0.34 0.43 0.35 0.52 0.35 0.54 0.46 0.4  0.45 0.26] positive in 13
   centre of the positive scores, weighted by score: x -0.4, y 1.0 cm; mean position of all 102 sensors: x -0.0, y -0.0 cm; mean rho behind it 0.315, in front 0.455
   R6, over 13 participants: largest positive cluster p = 0.0005, 90 sensors (left 42, right 46), centre x 0.0, y -0.3 cm (all sensors -0.0); rho in it 0.413, all sensors 0.383, best sensor 0.684
   R1 lags -100 to 400: largest positive cluster p = 0.0005, 100 sensors (left 47, right 51), centre x 0.0, y -0.3 cm (all sensors -0.0); rho in it 0.474, all sensors 0.465, best sensor 0.863
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +230900 $TMPDIR/w/nb.txt
```

```
cant True; largest positive cluster p = 0.0422, 4 sensors (left 0, right 4), centre x 7.1, y 10.7 cm (all sensors -0.0); rho in it 0.067, all sensors -0.129, best sensor 0.077; smallest p over seeds [0.0422]

>>> fit 0 to 1000, scored 500 to 1000 ms, CJ, MCD_A: significant True; largest positive cluster p = 0.0001, 97 sensors (left 46, right 50), centre x 0.0, y 0.0 cm (all sensors -0.0); rho in it 0.170, all sensors 0.163, best sensor 0.302; smallest p over seeds [0.0001]

>>> fit 0 to 1000, scored 500 to 1000 ms, CJ, MCD_V: significant True; largest positive cluster p = 0.0001, 98 sensors (left 46, right 50), centre x 0.0, y -0.3 cm (all sensors -0.0); rho in it 0.346, all sensors 0.335, best sensor 0.570; smallest p over seeds [0.0001]

>>> fit 0 to 1000, scored 500 to 1000 ms, CJ, MCD_CORR: significant False; no positive cluster; all sensors -0.029, best sensor 0.056; smallest p over seeds [1.0, 1.0, 1.0, 1.0, 1.0]

>>> fit 0 to 1000, scored 500 to 1000 ms, CJ, MCD_LAG: significant True; largest positive cluster p = 0.0007, 11 sensors (left 1, right 10), centre x 7.1, y 7.7 cm (all sensors -0.0); rho in it 0.093, all sensors -0.003, best sensor 0.134; smallest p over seeds [0.0007]

>>> fit 0 to 1000, scored 500 to 1000 ms, TOJ, MCD_A: significant True; largest positive cluster p = 0.0001, 93 sensors (left 46, right 46), centre x -0.2, y 0.1 cm (all sensors -0.0); rho in it 0.176, all sensors 0.163, best sensor 0.315; smallest p over seeds [0.0001]

>>> fit 0 to 1000, scored 500 to 1000 ms, TOJ, MCD_V: significant True; largest positive cluster p = 0.0001, 101 sensors (left 48, right 51), centre x -0.0, y -0.2 cm (all sensors -0.0); rho in it 0.352, all sensors 0.349, best sensor 0.568; smallest p over seeds [0.0001]

>>> fit 0 to 1000, scored 500 to 1000 ms, TOJ, MCD_CORR: significant True; largest positive cluster p = 0.0370, 5 sensors (left 0, right 5), centre x 10.4, y -1.0 cm (all sensors -0.0); rho in it 0.072, all sensors -0.041, best sensor 0.092; smalle
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lerousseau-2022/meg_stats.py
```

```
"""Evoked responses, unisensory removal, cluster permutation tests and temporal response functions.

Each function follows the claims file's shared methods, which cite the paper; the argument names carry
the readings (zero of the epoch, baseline, permutation scheme, TRF readings R1 to R8).
"""
import mne
import numpy as np
from numba import get_num_threads, njit, prange
from scipy import stats
from threadpoolctl import threadpool_limits

from mcd import CODE_SEQ, FIRST

SF, PRE, NT = 250, 50, 501              # epoch -200 to 1800 ms at 250 Hz
TIMES = (np.arange(NT) - PRE) * 4       # ms
TASKS = ("CJ", "TOJ", "A", "V")         # tens digit of the event code: 1, 2, 4, 5
TENS = {1: 0, 2: 1, 4: 2, 5: 3}
THR = 2.6                               # Methods, MEG spatio-temporal clusters
# Peak-to-peak limits (Methods, MEG data processing): 2e-11 T; 9e-9 read as T/m and as T/cm.
LIM_MAG, LIM_GRAD = 2e-11, {"T/m": 9e-9, "T/cm": 9e-7}
[... 559 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lerousseau-2022/meg_io.py | head -c 20500; grep -n "def \|^[A-Z_]* *=" entries/lerousseau-2022/mcd.py; sed -n '/def fit_tau/,/^def /p' entries/lerousseau-2022/mcd.py
```

```
"""Stream and preprocess the MEG of OPENNEURO:ds003922, snapshot 1.0.1, without writing files to disk.

Every recording is read from the address the snapshot gives (an S3 object version), in pieces, and is
reduced as it arrives. Steps and where they come from ("Methods" is the paper's):

* Maxwell filter (SSS), then ICA for blinks and heartbeat, then 1 to 40 Hz, then 250 Hz
  (Methods, MEG data preprocessing). Here the data are brought to 250 Hz first, with an
  anti-alias filter that is flat to 45 Hz, and the other steps follow. All but the ICA fit are
  linear, so the order changes the result only within the filters' ripple.
* SSS with MNE's maxwell_filter in place of MaxFilter, with the dataset's own fine calibration
  and cross-talk files. Noisy sensors are found with MNE's find_bad_channels_maxwell, because
  the files mark none. Origin 0, 0, 40 mm in head coordinates is MaxFilter's default. Head
  positions are not aligned between blocks, as the paper mentions no alignment.
* ICA. The number and choice of components are not in the paper. A standard automatic choice is
  used: components for 99% of the variance, fitted outside stretches that exceed the paper's
  peak-to-peak limits, and the components that correlate with the heartbeat and with blinks (MNE's
  default thresholds), at most two of each. The labels of the auxiliary channels do not match what
  they hold: the channel named EOG063 carries the heartbeat and EOG062 follows the frontal sensors,
  while ECG064 is the clearest heartbeat in nobody. The channels are used for what they hold
  (ROLE). Blinks are also sought with the frontal magnetometers MEG0121 and MEG1411, in everyone.
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/lerousseau-2022.yaml'))
for k in c['claims']:
    if k['id'].startswith(('fig4b','suppfig4','suppfig7','fig2b','fig2c','table1','suppfig6')): print('##',k['id'],'\n',k.get('expected'),'\n',k.get('criterion'),'\n')
E
ls questions/lerousseau-2022.yaml
```

```
Exit code 2
## fig2b-mcdcorr-predicts-causality 
 [{'quantity': 'beta of z-scored MCD_CORR on the log odds of "same cause"', 'value': 1.8, 'tolerance': 0.18}, {'quantity': 'R2 of the MCD_CORR fit to causality judgments', 'value': 0.92, 'tolerance': 0.092}] 
 Mixed-effect logistic regression of the single-trial CJ responses on z-scored MCD_CORR with a random intercept per participant (Methods, model fitting; shared method MCD, readings T1 and T2). The Methods also speak of random slopes per participant; a random slope is a variant. The tolerance on beta is 10%, wider than the printed 0.05, because that standard error leaves out the uncertainty of the time constants, which are fitted by a stochastic search. R2 is not defined. Readings (a) per participant, R2 between the observed and predicted proportions of the 6 sequences, averaged over participants, best supported because the paper compares R2 across participants and the difference it reports (0.108) is that of the two printed R2, and (b) R2 over all 78 proportions. Reproduced when beta is positive with p < 0.001 and both values are within tolerance under one combination of readings. Partially reproduced when beta is positive with p < 0.001 but a value is outside tolerance under all. The bound 1e-15 is reported, not required. 

## fig2c-mcdlag-predicts-order 
 [{'quantity': 'beta of z-scored MCD_LAG on the log odds of "visual first"', 'value': 1.02, 'tolerance': 0.102}, {'quantity': 'R2 of the MCD_LAG fit to temporal order judgments', 'value': 0.81, 'tolerance': 0.081}] 
 As fig2b-mcdcorr-predicts-causality, with the TOJ responses ("visual first") and z-scored MCD_LAG, the same readings, the same reason for the 10% tolerance and the same rule for reproduced and partially reproduced. 

## table1-time-constants 
 [{'quantity': 'mean fitted tau_V', 'value': 126, 'tolerance': 12.6, 'unit': 'ms'}, {'quantity': 'mean fitted tau_A', 'value': 69, 'tolerance': 6.9, 'unit': 'ms'}, {'quantity': 'mean fitted tau_AV', 'value': 7
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "temporal response function\|TRF\|cross-valid\|permutation" paper/*.txt | cut -c1-900 | head -40; python - <<'E'
import json
nb=json.load(open('executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    e=c['metadata'].get('execution',{})
    if 'iopub.execute_input' in e and 'shell.execute_reply' in e:
        from datetime import datetime as d
        f=lambda s:d.fromisoformat(s.replace('Z','+00:00'))
        t=(f(e['shell.execute_reply'])-f(e['iopub.execute_input'])).total_seconds()
        if t>10: print(i,c['metadata'].get('tags'),round(t))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; grep -n "^#" claims/lerousseau-2022.yaml | cut -c1-400 | sed -n '1,400p' | grep -n -i -A60 "shared method\|TRF" | head -190; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/lerousseau-2022.yaml'))
print([k for k in c if k!='claims'])
E
```

```
Fri Jan  1 10:45:38 UTC 2027
46:46:# SHARED METHOD "MCD" (Methods, Multisensory correlation detector model, equations 1 to 7).
47-47:# f(t) = t exp(-t/tau). A = fA*SA, V = fV*SV (convolution). S1 = (A*fAV) x V, S2 = (V*fAV) x A.
48-48:# MCD_CORR(t) = S1 x S2, MCD_LAG(t) = S2 - S1 (positive when vision leads). Time average over 3 s
49-49:# from the first impulse, z-scored across the 6 stimuli (Methods, model fitting), separately per
50-50:# participant (Figure 2 legend, values differ between participants because of the fit).
51-51:# Time constants, Table 1, participants 1 to 13 (ms):
52-52:#   tau_V  130 137 120 152 142 141 122 123 114 109 103 119 122
53-53:#   tau_A   84  80  58 110  92  73  50  53  52  52  54  64  74
54-54:#   tau_AV 519 490 562 1147 882 1087 748 372 764 779 799 779 770
55-55:# Open. (T1) Table 1's values, taking its ID order as the order of the dataset's participants, a
56-56:# match the paper does not state; (T2) values refitted on the dataset's behavior (claim
57-57:# table1-time-constants). Both are run. The amplitude and filter scale of the inputs drop out of
58-58:# the z-scored averages.
59-59:#
60:60:# SHARED METHOD "PREPROCESSING" (Methods, MEG data preprocessing; MEG data processing). Maxwell
61-61:# filtering (SSS, MaxFilter); ICA removal of eye blink and cardiac components; band-pass 1 to 40 Hz;
62-62:# down-sampling to 250 Hz; MNE-Python. Epochs -200 to 1800 ms around the first event of the
63-63:# sequence. Peak-to-peak rejection at 2e-11 T (magnetometers) and 9e-9 (gradiometers, printed as
64-64:# T cm^-2). Sensors mapped to 102 virtual magnetometers with EvokedArray.as_type. Epochs averaged
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > probe.py <<'E'
import sys; sys.path.insert(0,'entries/lerousseau-2022')
import meg_io as M
f=M.list_files(); o=M.list_files("1.0.0")
ch=[k for k in f if k not in o or o[k]["id"]!=f[k]["id"]]; print("changed/new",len(ch),ch[:30]); print("gone",[k for k in o if k not in f])
print("GB", sum(v["size"] for k,v in f.items() if "task-mcd" in k and k.endswith("_meg.fif"))/1e9)
r=M.get_bytes(f["README"]).decode(); print(r)
for t in ("sourcedata/behavioral_data.txt",):
    if t in o: a=M.read_table(o[t],","); print(a.head(), a.groupby("stimTigger").stimulus.first() if "stimTigger" in a else a.columns)
print(M.read_table(f["sub-Al150424/ses-01/meg/sub-Al150424_ses-01_task-mcd_run-04_channels.tsv"]).query("type in ('EOG','ECG')"))
E
executed/lerousseau-2022/.venv/bin/python probe.py
```

```
changed/new 8 ['CHANGES', 'README', 'dataset_description.json', 'sourcedata/behavioral_data.txt', 'sourcedata/fig2b-c.csv', 'sourcedata/fig3b.csv', 'sourcedata/fig3c.csv', 'sourcedata/fig4.csv']
gone []
GB 77.596004612
### DESCRIPTION
Magnetoencephalography (MEG) dataset recorded during the presentation of audiovisual sequences with a causality judgment task and temporal order judgment task. This MEG dataset was prepared in the Brain Imaging Data Structure (MEG-BIDS, Niso et al. 2018) format using MNE-BIDS (Appelhoff et al. 2019).

### PUBLISHED IN
Pesnot Lerousseau, J., Parise, C., Ernst, MO., van Wassenhove, V. (2022). Multisensory correlation computations in the human brain identified by a time-resolved encoding model. *Nature Communications*. http://doi.org/10.1038/s41467-022-29687-6

### PARTICIPANTS
The dataset contains 13 participants (Ab140232, Jl150443, Mm150194, Al150424, Mp110340, Rt160359, Cb140229, Cc160310, Lb160367, Mb160304, Mk150295, Sl160372, Mp150285). 

### EXPERIMENT
The experiment consisted of 10 consecutive recording blocks of 8 minutes each, whose order was counterbalanced across participants. Three blocks tested participants on a Causality judgement, and three blocks tested participants with a Temporal order judgement. Importantly, the same audiovisual sequences were used in both tasks in order to maintain a constant flow of feedforward multisensory inputs while manipulating the endogenous task requirements. Each block was composed of 25 repetitions of the 6 possible audiovisual sequences. A total of 75 presentations of each stimulus sequence were thus tested in each task. Four additional recording blocks consisted of participants passively hearing (auditory localizer, 2 blocks) or viewing (visual localizer, 2 blocks) one constitutive modality of the audiovisual sequence. Each localizer block was composed of 25 repetitions of the 6 possible stimuli (auditory or visual part of each stimuli), yielding a total of 50 presentations of each audito
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/code.py <<'E'
import json
P='entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb'
raw=open(P).read(); nb=json.loads(raw); C={c['id']:c for c in nb['cells']}
def sub(i,a,b,n=1):
    s=''.join(C[i]['source']); assert s.count(a)==n,(i,a[:60],s.count(a)); C[i]['source']=s.replace(a,b).splitlines(True)
def app(i,t): C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+'\n'+t.strip('\n')).splitlines(True)
# loading
app('cell-002','''
print(f"recordings streamed: {len(RUNS := [f for s in SUBS for f in M.mcd_runs(files, s, (DUP,))])}, {sum(files[f]['size'] for f in RUNS) / 1e9:.1f} GB; largest memory of a loading process {max(D[s]['peak_gb'] for s in SUBS):.1f} GB, two run at a time")
''')
# duplicate run
C['cell-008']['source']='''a = "sub-Mp150285/ses-01/meg/sub-Mp150285_ses-01_task-mcd_run-03_meg.fif"
b = a.replace("run-03", "run-05")
ev = {f: M.read_table(files[f.replace("_meg.fif", "_events.tsv")]) for f in M.mcd_runs(files, "sub-Mp150285")}
for f in (a, b): print(f.split("/")[-1], files[f]["size"], files[f]["id"], "events", len(ev[f]), ", first", ev[f]["sample"].head(3).tolist(), ev[f].trial_type.head(3).tolist())
old = M.list_files("1.0.0")
print("same checksum:", files[a]["id"] == files[b]["id"], "; in version 1.0.0 too:", old[a]["id"] == old[b]["id"] == files[a]["id"], "; all columns of the two events files equal:", ev[a].equals(ev[b]))
print("trials per MEG run of the participant:", {f.split("run-")[1][:2]: e.trial_type.str.split("/").str[0].value_counts().to_dict() for f, e in ev.items()})
print("TOJ blocks in the behavior file:", {int(q): len(d) for q, d in beh[(beh["sub"] == "sub-Mp150285") & (beh.task == 1)].groupby("blockNumber")})'''.splitlines(True)
# names
C['cell-009']['source']='''import re
evf = sorted(f for f in files if "task-mcd" in f and f.endswith("_events.tsv"))
with M.ThreadPoolExecutor(16) as ex: ev = pd.concat(ex.map(lambda f: M.read_table(files[f]), evf))
print(len(evf), "events files, trials per name (rows) and last digit of the code:\\n", pd.crosstab(ev.trial_type.str.split("/").str[1], ev.value % 10))
rd = {int(c): n for n, c in re.findall(r"'\\w+/(\\w\\w)':(\\d\\d)", M.get_bytes(files["README"]).decode())}
print("README, name per last digit, over its", len(rd), "codes:", {q: sorted({n for c, n in rd.items() if c % 10 == q}) for q in range(1, 7)})
print("behavioral_data.txt, trials per name and last digit:\\n", pd.crosstab(beh.stimulus, beh.stimTigger % 10))
old = M.list_files("1.0.0")
print("version 1.0.0: behavioral_data.txt there:", "sourcedata/behavioral_data.txt" in old, "; events files the same:", all(old[f]["id"] == files[f]["id"] for f in evf))'''.splitlines(True)
# channels
sub('cell-010','lb = []\n','''lb = []
ty = M.read_table(files["sub-Al150424/ses-01/meg/sub-Al150424_ses-01_task-mcd_run-04_channels.tsv"])
print("types given in channels.tsv:", ty[ty.type.isin(["EOG", "ECG"])].set_index("name").type.to_dict())
''')
sub('cell-010','    mags = [','''    assert {c["ch_name"]: int(c["kind"]) for c in M.LAST["chs"] if c["ch_name"][:3] in ("EOG", "ECG")} == {"EOG062": 202, "EOG063": 202, "ECG064": 402}   # FIFF: 202 EOG, 402 ECG
    mags = [''') if False else None
sub('cell-010','sensor=raw.ch_names[mags[r.argmax()]], r=round(r.max(), 2)))','sensor=raw.ch_names[mags[r.argmax()]], r=round(r.max(), 2), front=bool(np.mean([raw.info["chs"][q]["loc"][1] < raw.info["chs"][mags[r.argmax()]]["loc"][1] for q in mags]) > 2 / 3)))')
app('cell-010','''
print("participants whose best sensor lies in the front third of the helmet:", lb.groupby("channel").front.sum().to_dict(), "; correlation with the best sensor, range:", {c: (d.r.min(), d.r.max()) for c, d in lb.groupby("channel")})
print("the most regular channel has a regularity under 0.3 in:", b.max(axis=1)[b.max(axis=1) < .3].to_dict())
old = M.list_files("1.0.0"); print("recordings and channels.tsv the same in version 1.0.0:", all(old[f]["id"] == files[f]["id"] for f in files if "task-mcd" in f and f.endswith(("_meg.fif", "_channels.tsv"))))
''')
# time constants
app('cell-022','''
# The wide search does not always converge. So the best fit found anywhere is taken per participant: all seeds, both sets of bounds
for nm, src in (("narrower bounds", ("logit",)), ("wider bounds, any search", ("logit", "wide"))):
    top = [min((res[l, a][i] for l in src for a in range(5)), key=lambda r: r[1]) for i in range(13)]; t, f_ = np.array([r[0] for r in top]), np.array([r[1] for r in top])
    print(f"best fit of each participant, {nm}: mean tau_V, tau_A, tau_AV {t.mean(0).round(1)}, median {np.median(t, 0).round(1)}; tau_V > tau_A in {(t[:, 0] > t[:, 1]).sum()}; tau_AV longest in {(t[:, 2] > t[:, :2].max(1)).sum()}; total -log likelihood {f_.sum():.1f}")
print(pd.DataFrame(t.round(1), [s[4:] for s in SUBS], ["V", "A", "AV"]).T.to_string())
print("wide searches that end more than 1 unit above this best fit, of 13, per seed:", {a: {s[4:]: round(float(res["wide", a][i][1] - f_[i]), 1) for i, s in enumerate(SUBS) if res["wide", a][i][1] - f_[i] > 1} for a in range(5)})
''')
# activity
sub('cell-047','[["sub", "run", "task", "seq", "row"]]','[["sub", "run", "trial", "task", "seq", "row"]]')
sub('cell-058','''for nm, out in CLEAN.items():
    d = AC[(AC.band == "1-40") & AC.rem & (AC.row >= 0) & ~AC["sub"].isin(out)]; x, o = K.z(d["first|both|rms_time"].values.astype(float)), np.ones(len(d))
    f = K.glmm(d.y.values, np.c_[o, x, d.task, x * d.task], d["sub"].values); h = [K.glmm(d.y.values[q], np.c_[o, x][q], d["sub"].values[q]) for q in (d.task.values == 0, d.task.values == 1)]
    print(f"BASE without {nm}: interaction {-f['beta'][3]:.3f}, p = {f['p'][3]:.3f}; CJ {h[0]['beta'][1]:.3f} +- {h[0]['se'][1]:.3f}, p = {h[0]['p'][1]:.3f}; TOJ {h[1]['beta'][1]:.3f} +- {h[1]['se'][1]:.3f}, p = {h[1]['p'][1]:.3f}")
''','''def slopes(act, d):
    """The base model (random intercepts) on activity act of the trials d."""
    x, o, t, y, g = K.z(np.asarray(act, float)), np.ones(len(d)), d.task.values, d.y.values, d["sub"].values
    f = K.glmm(y, np.c_[o, x, t, x * t], g); h = [K.glmm(y[t == q], np.c_[o, x][t == q], g[t == q]) for q in (0, 1)]
    return f"interaction {-f['beta'][3]:.3f}, p = {f['p'][3]:.4f}; " + "; ".join(f"{G.TASKS[q]} {r['beta'][1]:.3f} +- {r['se'][1]:.3f}, p = {r['p'][1]:.4f}" for q, r in enumerate(h))
AB = AC[(AC.band == "1-40") & AC.rem & (AC.row >= 0)]
for nm, out in CLEAN.items(): d = AB[~AB["sub"].isin(out)]; print(f"BASE without {nm}:", slopes(d["first|both|rms_time"], d))
# How much a few epochs matter: epochs of extreme activity, and the rejection window counted from the trigger
dT = [(m.assign(keep=(m.ptp_mag_trigger <= G.LIM_MAG) & (m.ptp_grad_trigger <= G.LIM_GRAD["T/m"])), x) for m, x in data]
eT = G.evoked(dT); D2 = diff(eT, True); cT = G.clusters(G.tmap(D2), nb, G.flip_null(D2, nb, S3[0]), pos, pmax=1.01)
WT = {w: [G.pick_cluster(cT, s, *r) for s in SIDES["both"]] for w, r in (("first", (540, 1025)), ("late", (1475, 1800)))}
AT = []
for i in range(13):
    x, j = G.clean_trials(dT, eT, i); d = dT[i][0].iloc[j][["sub", "run", "trial", "task", "seq", "row"]].copy()
    for w in WT: d[w], d[w + ", clusters of the base"] = G.activity(x, WT[w]), G.activity(x, [CS[w, "1-40"][s] for s in SIDES["both"]])
    AT.append(d)
AT = pd.concat(AT, ignore_index=True); AT = AT[AT.row >= 0]; AT["y"] = beh.y.values[AT.row]
q = al[al.keep != pd.concat([m.keep for m, _ in dT], ignore_index=True)]
print("epochs judged differently by the two windows:\\n", q[["sub", "run", "trial", "code", "keep", "ptp_mag", "ptp_mag_trigger"]].to_string(index=False))
def few(w):
    a = AB[f"{w}|both|rms_time"].astype(float); z_ = (a - a.mean()) / a.std()
    print(f"activity of the {w} clusters, fT: median {a.median():.0f}, 99% {a.quantile(.99):.0f}, largest {a.max():.0f} ({z_.max():.1f} SD); trials over 5 SD: {(z_ > 5).sum()}, by task {AB[z_ > 5].task.value_counts().to_dict()}")
    print("   BASE:", slopes(a, AB)); print("   without the trials over 5 SD:", slopes(a[z_ <= 5], AB[z_ <= 5])); print("   logarithm of the activity:", slopes(np.log(a), AB))
    print("   rejection window counted from the trigger,", [f"{c['ms'][0]} to {c['ms'][1]} ms" for c in WT[w]], ":", slopes(AT[w], AT)); print("   the same trials, clusters of the base:", slopes(AT[w + ", clusters of the base"], AT))
    k_ = AB.merge(q[["sub", "run", "trial"]], how="left", indicator=True)._merge.values == "left_only"; print(f"   base trials less those judged differently ({(~k_).sum()} left out):", slopes(a[k_], AB[k_]))
few("first")
''')
app('cell-065','few("late")')
# matching rule
sub('cell-071','def claim_trf(t, u, claim, targets=()):','''def claim_trf(t, u, claim, targets=(), place="both sides"):
    """place: what the criterion asks of the cluster, 'both sides', 'both sides, posterior' (mean position behind the helmet's centre) or 'frontal, either side'."""''')
sub('cell-071','''    hit = []
    def match(nm, d): hit.extend([nm] * bool("p" in d and d["p"] < .05 and d["left"] and d["right"] and any(abs(d[q] - x) <= x / 10 for x in targets for q in ("cluster", "all", "best"))))
''','''    sig, full, off = [], [], []
    def match(nm, d):
        if "p" not in d or d["p"] >= .05: return
        in_place = d["y"] > d["helmet"] if place.startswith("frontal") else d["left"] and d["right"] and (d["y"] < d["helmet"] or "posterior" not in place)
        rho = [q for q in ("cluster", "all", "best") if any(abs(d[q] - x) <= x / 10 for x in targets)]
        sig.append(f"{nm} ({d['n']})"); (full if in_place else off).extend([f"{nm} (rho: {', '.join(rho)})"] * bool(rho))
    match("BASE", d)
''')
sub('cell-071','''    if targets: print("   settings that, changed alone, give a significant cluster on both sides and a rho within 10% of the paper's:", hit or "none")''','''    if targets:
        print("   significant positive cluster, which the criterion calls at least partially reproduced, in (number of sensors):", sig or "none")
        print(f"   whole criterion met ({place}, and a rho within 10% of the paper's), in:", full or "none"); print("   rho within 10% but not the place, in:", off or "none")''')
for i,a,b in (('cell-076','(0.11,))','(0.11,), "both sides, posterior")'),('cell-082','(0.18,))','(0.18,), "both sides, posterior")'),('cell-094','(0.16,))','(0.16,), "both sides, posterior")'),('cell-097','(0.12,))','(0.12,), "frontal, either side")')): sub(i,a,b)
sub('cell-111','print(f"{(time.time() - T0) / 60:.1f} min in all")','import resource\nprint(f"{(time.time() - T0) / 60:.1f} min in all; largest memory of the notebook\'s own process {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")')
ind=1 if raw.startswith('{\n "') else 2
open(P,'w').write(json.dumps(nb,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
E
python $TMPDIR/w/code.py && git diff --stat && python - <<'E'
import json,ast
nb=json.load(open('entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
grep -n "def run\|nbclient\|timeout\|fresh" tools/entry.py | head -20; date -u
```

```
.../reproduce_lerousseau_2022.ipynb                | 105 +++++++++++++++------
 1 file changed, 77 insertions(+), 28 deletions(-)
25:`run` builds a fresh virtual environment from the lock file and executes each
33:so, without executing anything; --fresh executes all the same.
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
742:    parser.add_argument("--fresh", action="store_true",
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
Fri Jan  1 10:46:40 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/few.py <<'E'
import json,sys,time
sys.path.insert(0,'entries/lerousseau-2022')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb')); C={c['id']:''.join(c['source']) for c in nb['cells']}
g={'__name__':'__main__'}
for i in ('cell-001','cell-008','cell-009','cell-010','cell-022'):
    t=time.time(); print('=====',i); exec(compile(C[i],i,'exec'),g); print('..',round(time.time()-t),'s',flush=True)
E
executed/lerousseau-2022/.venv/bin/python $TMPDIR/w/few.py 2>&1 | tail -150; date -u
```

```
===== cell-001
README 111a08b0d8034b98a866feaed59721ef7731ddbe
sourcedata/behavioral_data.txt MD5E-s1687935--f9f60b0d85699ec9bd671cfd497818cc.txt
sourcedata/fig3b.csv MD5E-s8613--5d35b010309b60beb21cb9d584a94c43.csv
sourcedata/fig4.csv MD5E-s8818--8e16ab6b1f7a92cdea89f99ddd1be44a.csv
participants.tsv 9ad8e46a3bb9897760e425d8b7e479c522292f49
680 files; 11319 trials of behavior
.. 2 s
===== cell-008
sub-Mp150285_ses-01_task-mcd_run-03_meg.fif 668520162 MD5E-s668520162--c79da80ce7642df4d187e29af94b49a3.fif events 150 , first [2726, 5646, 8856] ['Temporal/DD', 'Temporal/VV', 'Temporal/DC']
sub-Mp150285_ses-01_task-mcd_run-05_meg.fif 668520162 MD5E-s668520162--c79da80ce7642df4d187e29af94b49a3.fif events 150 , first [2726, 5646, 8856] ['Temporal/DD', 'Temporal/VV', 'Temporal/DC']
same checksum: True ; in version 1.0.0 too: True ; all columns of the two events files equal: True
trials per MEG run of the participant: {'02': {'Causality': 150}, '03': {'Temporal': 150}, '04': {'Visual': 150}, '05': {'Temporal': 150}, '06': {'Auditory': 149}, '07': {'Causality': 150}, '08': {'Temporal': 150}, '09': {'Visual': 150}, '10': {'Causality': 150}, '11': {'Temporal': 150}, '12': {'Auditory': 150}}
TOJ blocks in the behavior file: {1: 146, 2: 144, 3: 148}
.. 1 s
===== cell-009
130 events files, trials per name (rows) and last digit of the code:
 value          1     2     3     4     5     6
trial_type                                    
AA             0     0     0  3242     0     0
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > cells.py <<'E'
import json,sys,os
R=''
sys.path.insert(0,R+'entries/lerousseau-2022')
import matplotlib; matplotlib.use('Agg')
C={c['id']:''.join(c['source']) for c in json.load(open(R+'entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))['cells']}
E
cat > t1.py <<'E'
from cells import *
exec(C['cell-001'])
_o=K.fit_tau
K.fit_tau=lambda *a,**k: _o(*a,repeats=1,particles=6,iters=3,**k)
exec(compile(C['cell-022'],'c22','exec'))
E
cat > t2.py <<'E'
from cells import *
exec(C['cell-001'])
import functools,time
rng=np.random.default_rng(0); nb,names=G.adjacency()
import mne
pos=rng.normal(size=(102,3))*.06
info=mne.io.read_info  # unused
lay=mne.channels.read_layout('Vectorview-mag'); pos=np.c_[lay.pos[:,0]-.5,lay.pos[:,1]-.5,lay.pos[:,0]*0]*.2; pos-=pos.mean(0)
L=np.flatnonzero((pos[:,0]<-.03)&(abs(pos[:,1])<.05)); Rr=np.flatnonzero((pos[:,0]>.03)&(abs(pos[:,1])<.05))
data=[]
for i,s in enumerate(SUBS):
    m=pd.DataFrame([dict(sub=s,run=t,trial=0,code=10*[1,2,4,5][t]+c) for t in range(4) for c in range(1,7) for _ in range(16 if t<2 else 6)]); m['trial']=np.arange(len(m))
    for a in ('ptp_mag','ptp_mag_trigger'): m[a]=1e-12
    for a in ('ptp_grad','ptp_grad_trigger'): m[a]=1e-11
    m.loc[3,'ptp_mag_trigger']=1e-10; m=G.annotate(m)
    x=rng.normal(size=(len(m),102,531)).astype(np.float32)*10
    for j,(t,q) in enumerate(zip(m.task,m.seq)):
        if t==0:
            k=G.start(q,'event')+50
            for a,b in ((184,219),(405,449)): x[j][np.ix_(L,range(k+a,k+b))]+=6; x[j][np.ix_(Rr,range(k+a,k+b))]-=6
    b=beh[beh['sub']==s]; m['row']=-1
    for t in (0,1): w=np.flatnonzero(m.task==t); m.loc[w,'row']=b[b.task==t].index[:len(w)]
    data.append((m,x.astype(np.float16)))
al=pd.concat([d[0].assign(si=i) for i,d in enumerate(data)],ignore_index=True)
lows=[(x[...,:500].reshape(len(x),102,125,4).mean(-1)) for _,x in data]
for m,_ in data: m['keep_low']=True
fn=G.flip_null; G.flip_null=lambda D,nb,seed,n=100,**k: fn(D,nb,seed,100,batch=100)
G.shuffle_null=lambda *a,**k:(np.zeros(50),np.zeros(50))
TAU2=TAU2X=K.TABLE1
def ftrf(Y,M,units=(0,1,2,3),lam='nested',**k):
    r=lambda *s: rng.normal(.1,.2,s); n=Y.shape[0]*Y.shape[1]
    return (r(6,n,102,len(units)) if lam=='grid' else r(n,102,len(units)), np.full(n,1.), dict(sd=np.ones(4),kept=1,total=1))
G.trf=ftrf; G.trf_svd=lambda *a: (rng.normal(size=(78,102,4)),[1])
which=sys.argv[1]
t=time.time()
ids=['cell-038','cell-040','cell-047','cell-058','cell-065'] if which=='a' else ['cell-071','cell-082','cell-097','cell-085']
if which=='b': exec(C['cell-038']); U=G.remove_uni(E)
for i in ids:
    print('=====',i); exec(compile(C[i],i,'exec')); print('..',round(time.time()-t),flush=True)
E
PY=executed/lerousseau-2022/.venv/bin/python
timeout 170 $PY t1.py > o1.txt 2>&1 & timeout 170 $PY t2.py a > o2.txt 2>&1 & timeout 170 $PY t2.py b > o3.txt 2>&1 & wait
tail -32 o1.txt | cut -c1-260; echo; echo "#### a"; grep -n "=====\|^\.\." o2.txt; tail -42 o2.txt | cut -c1-330; echo "#### b"; grep -n "=====\|^\.\." o3.txt; tail -32 o3.txt | cut -c1-330; date -u
```

```
Mp110340  402.39  462.39  449.75  449.75  402.39
Rt160359  342.02  342.02  339.88  342.02  451.38
Cb140229  322.07  322.07  499.74  322.07  335.12
Cc160310  393.74  397.86  397.86  397.86  384.75
Lb160367  482.69  482.69  499.21  507.20  553.90
Mb160304  385.78  385.78  399.83  385.78  385.78
Mk150295  518.35  518.35  518.35  528.69  518.35
Sl160372  283.13  229.75  253.66  229.75  283.13
Mp150285  483.50  506.85  506.85  506.85  501.02
wide bounds, seed 0 mean tau_V, tau_A, tau_AV [  40.5   54.8 6529.3] median [ 16.8  11.8 737.8] ; tau_V > tau_A in 8 ; tau_AV longest in 11 ; at a bound 9 ; total -log likelihood 5334.9 against 5291.8
wide bounds, seed 1 mean tau_V, tau_A, tau_AV [ 111.3  116.1 9461.5] median [  23.2   55.  1419.9] ; tau_V > tau_A in 8 ; tau_AV longest in 12 ; at a bound 9 ; total -log likelihood 5374.9 against 5329.0
wide bounds, seed 2 mean tau_V, tau_A, tau_AV [   35.9    56.7 10963.1] median [1.66000e+01 4.33000e+01 1.97903e+04] ; tau_V > tau_A in 7 ; tau_AV longest in 11 ; at a bound 10 ; total -log likelihood 5586.1 against 5294.7
wide bounds, seed 3 mean tau_V, tau_A, tau_AV [  35.6   41.  8023. ] median [ 13.    4.8 948.5] ; tau_V > tau_A in 10 ; tau_AV longest in 11 ; at a bound 9 ; total -log likelihood 5333.6 against 5319.0
wide bounds, seed 4 mean tau_V, tau_A, tau_AV [ 131.9   73.6 6298. ] median [ 48.8  79.3 320.9] ; tau_V > tau_A in 7 ; tau_AV longest in 9 ; at a bound 7 ; total -log likelihood 5502.5 against 5310.1
    Ab140232  Jl150443  Mm150194  Al150424  Mp110340  Rt160359  Cb140229  Cc160310  Lb160367  Mb160304  Mk150295  Sl160372  Mp150285
V        2.0       2.0      16.8      49.1     127.7      10.8      13.0      82.8      16.0      23.2      48.8      13.9     120.9
A       11.8     148.2       4.8      84.0      98.8       4.3       2.0     207.2       2.0       3.1      61.1       2.0      83.2
AV      45.4     108.0   20000.0   20000.0     423.5   20000.0    1419.4      61.3     737.8     320.9   19999.9    1235.9     528
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > r1.py <<'E'
from cells import *
exec(C['cell-001'])
exec(compile(C['cell-022'],'c22','exec'))
E
cat > r2.py <<'E'
from cells import *
if __name__=='__main__':
    exec(C['cell-001'])
    import types
    G.shuffle_null=lambda *a,**k:(np.zeros(50),np.zeros(50))   # its p-values are in the executed copy already
    TAU2=TAU2X=K.TABLE1
    for i in ('cell-002','cell-004','cell-038','cell-040','cell-047','cell-058','cell-065'):
        t=time.time(); print('=====',i,flush=True); exec(compile(C[i],i,'exec')); print('..',round(time.time()-t),'s',flush=True)
E
PY=executed/lerousseau-2022/.venv/bin/python
(nice -n 10 $PY r1.py > o1.txt 2>&1; date -u >> o1.txt) & (/usr/bin/env PYTHONUNBUFFERED=1 $PY r2.py > o2.txt 2>&1; date -u >> o2.txt) & wait
tail -9 o1.txt; echo; grep -n "=====\|^\.\.\|streamed\|Error" o2.txt; grep -n -A14 "epochs judged differently by\|activity of the" o2.txt; grep -n "BASE without" o2.txt; tail -3 o2.txt
```

**Agent calls Bash**

```bash
python - <<'E'
# settings per TRF claim, from the executed copy
import json,re
nb=json.load(open('executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))
T={'fig4b-audio-localizer-mcda':(.15,),'fig4b-visual-localizer-mcdv':(.11,),'fig4b-causality-mcda':(.14,.16),'fig4b-causality-mcdv':(.18,),'fig4b-causality-mcdcorr':(.18,),'fig4b-order-mcda':(.13,),'fig4b-order-mcdv':(.16,),'fig4b-order-mcdlag':(.12,),'fig4b-order-mcdcorr':(.17,)}
for c in nb['cells']:
    for t in c['metadata'].get('tags',[]):
        k=t[6:]
        if k in T:
            s=''.join(''.join(o.get('text',[])) for o in c['outputs'])
            sig,full,off=[],[],[]
            for l in s.splitlines():
                m=re.match(r"\s*(.*?): largest positive cluster p = ([\d.]+), (\d+) sensors \(left (\d+), right (\d+)\), centre x (\S+), y (\S+) cm.*rho in it (\S+), all sensors (\S+), best sensor ([\d.-]+)",l)
                if not m or float(m[2])>=.05: continue
                y=float(m[7]); L,R=int(m[4]),int(m[5])
                place= y>0 if 'lag' in k else (L>0 and R>0 and (y<0 or 'mcdv' not in k))
                h=[n for n,v in zip(('cluster','all','best'),(m[8],m[9],m[10])) if any(abs(float(v)-x)<=x/10+1e-9 for x in T[k])]
                sig.append(f"{m[1]}({m[3]})"); 
                if h:(full if place else off).append((m[1],h))
            print('##',k,len(sig),'sig:',sig if len(sig)<16 else '', '\n full',full,'\n off',off)
E
```

```
AV     449.0     485.0    3000.0      50.0      50.0    3000.0    3000.0     140.0     433.0     424.0     815.0      50.0     820.0
best fit of each participant, narrower bounds: mean tau_V, tau_A, tau_AV [104.6  74.4 980.4], median [120.9  83.2 397.9]; tau_V > tau_A in 13; tau_AV longest in 13; total -log likelihood 5202.3
best fit of each participant, wider bounds, any search: mean tau_V, tau_A, tau_AV [ 103.7   73.3 3474.2], median [120.9  83.2 397.9]; tau_V > tau_A in 13; tau_AV longest in 13; total -log likelihood 5192.6
    Ab140232  Jl150443  Mm150194  Al150424  Mp110340  Rt160359  Cb140229  Cc160310  Lb160367  Mb160304  Mk150295  Sl160372  Mp150285
V      136.9     136.4      16.8     123.7     127.7      75.4      13.0     139.5     117.9     102.6     107.2     130.8     120.9
A      103.6      86.8       4.8     101.0      98.8      55.6       2.0      92.1      79.1      73.6      76.1      96.1      83.2
AV     361.7     397.9   20000.0     467.2     423.5   20000.0    1419.6     300.5     310.3     252.2     368.6     334.3     528.6
wide searches that end more than 1 unit above this best fit, of 13, per seed: {0: {'Lb160367': 6.4, 'Mb160304': 1.2}, 1: {'Al150424': 2.0, 'Lb160367': 6.4, 'Mb160304': 1.2}, 2: {'Jl150443': 12.3, 'Al150424': 2.0, 'Cc160310': 9.0, 'Mb160304': 1.2}, 3: {'Cc160310': 9.0, 'Lb160367': 6.4}, 4: {'Al150424': 2.0, 'Mb160304': 1.2}}
Fri Jan  1 11:01:26 UTC 2027

7:===== cell-002
22:recordings streamed: 129, 76.9 GB; largest memory of a loading process 4.4 GB, two run at a time
23:.. 1462 s
24:===== cell-004
72:.. 0 s
73:===== cell-038
77:.. 6 s
78:===== cell-040
283:.. 61 s
284:===== cell-047
[... 42 more lines not kept]
```

```
## fig4b-audio-localizer-mcda 20 sig:  
 full [('2 and 6 exchanged, fitted so', ['cluster', 'all'])] 
 off []
## fig4b-visual-localizer-mcdv 20 sig:  
 full [] 
 off []
## fig4b-causality-mcda 21 sig:  
 full [('R1 lags -100 to 400', ['all']), ('R3 unisensory-free', ['cluster', 'all']), ('R4 single trials', ['best']), ('R5 0 to 1800 ms', ['cluster', 'all']), ('T2 time constants', ['cluster', 'all']), ('sequence left out in everyone', ['cluster', 'all']), ('2 and 6 exchanged, fitted so', ['cluster', 'all']), ('R2, penalty 10000', ['all'])] 
 off []
## fig4b-causality-mcdv 21 sig:  
 full [('R2, penalty 100', ['cluster', 'all'])] 
 off []
## fig4b-causality-mcdcorr 7 sig: ['R3 unisensory-free(5)', 'T2 time constants(6)', 'no 1 Hz high-pass(7)', '2 and 6 exchanged, fitted so(12)', 'R2, penalty 1(8)', 'R2, penalty 100(9)', 'R2, penalty 10000(9)'] 
 full [] 
 off []
## fig4b-order-mcda 21 sig:  
 full [('R4 single trials', ['best']), ('T2 time constants', ['cluster', 'all']), ('sequence left out in everyone', ['all']), ('2 and 6 exchanged, fitted so', ['cluster', 'all'])] 
 off []
## fig4b-order-mcdv 21 sig:  
 full [('R2, penalty 100', ['all']), ('R2, penalty 10000', ['cluster'])] 
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def hash\|def digest\|def stamp\|def reusable\|README\|rglob\|iterdir" tools/entry.py | head -20; f=$(grep -l "^  findings:" attempts/*.yaml | head -3); echo $f; for x in $f; do grep -n -B3 -A22 "^  findings:" $x | head -50; done; python - <<'E'
import yaml
s=open('attempts/lerousseau-2022-01.yaml').read(); d=yaml.safe_load(s)
for w in (98,99,100,101,102,105):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,o==s,sum(a!=b for a,b in zip(o.splitlines(),s.splitlines())))
E
grep -n -i "first event\|onset of the seq" paper/*.txt | cut -c1-300 | head; grep -n "around the first event" -o paper/*.txt; python - <<'E'
import re
t=open([__import__('glob').glob('paper/*.txt')][0][0]).read()
for m in re.finditer(r'1800 ms',t): print(t[max(0,m.start()-250):m.end()+120].replace('\n',' ')); print('--')
E
sed -n 1,15p entries/lerousseau-2022/requirements.in; ls attempts/schema* schema* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
import json,yaml,re
P='entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb'; A='attempts/lerousseau-2022-01.yaml'
raw=open(P).read(); nb=json.loads(raw); cells={c['id']:c for c in nb['cells']}
d=yaml.safe_load(open(A)); O={o['claim']:o for o in d['outcomes']}
def cell(i,a,b,n=1):
    s=''.join(cells[i]['source']); assert s.count(a)==n,(i,a[:70],s.count(a)); cells[i]['source']=s.replace(a,b).splitlines(True)
def note(k,a,b):
    assert O[k]['notes'].count(a)==1,(k,a[:70]); O[k]['notes']=O[k]['notes'].replace(a,b)
def both(k,i,*ab):
    for a,b in ab: cell(i,a,b); note(k,a,b)
both('fig2b-mcdcorr-predicts-causality','cell-026',("MCD_CORR predicts causality judgments with p far below 0.001 under every allowed reading.","MCD_CORR predicts causality judgments with p below 1e-200 under both sets of time constants with a random intercept. With random slopes, a variant, p is 1e-50 with Table 1's constants and 0.002 with refitted ones."))
both('fig2c-mcdlag-predicts-order','cell-027',("Only R2 as 1 - SSE/SST of the mixed model, averaged over participants, is lower (0.486 and 0.501).","R2 as 1 - SSE/SST of the mixed model is lower. Averaged over participants it is 0.486 and 0.501, and over all 78 proportions it is 0.728 with Table 1's constants, just under the lower limit of 0.729."))
t="In that last case the result depends on how R2 is defined, and a fit per participant gives 0.158 (p = 0.0003)."
assert t in O['corr-better-predictor-than-lag']['notes']; cell('cell-030',"with the constants refitted to the exchanged responses.","with the constants refitted to the exchanged responses. "+t)
both('table1-time-constants','cell-023',("The means of the visual and audiovisual constants depend on the bounds. With much wider ones they are 77 to 92, 61 to 80 and 3489 to 5015 ms over the seeds at nearly the same likelihood, and the visual constant is the longer one in 10 to 13 of 13. The judgments therefore do not fix these constants well.",
"The mean of the audiovisual constant depends on the bounds. With much wider bounds single searches often fail to converge, by up to 12 units of log likelihood in a participant, so the best fit over all searches is taken for each. Its means are 103.7, 73.3 and 3474 ms, against 104.6, 74.4 and 980 ms for the best fits inside the narrower bounds, and the visual constant is the longer one in 13 of 13 in both. Two participants reach the upper limit of 20,000 ms, so the judgments do not fix the audiovisual constant in everyone."))
both('fig3a-task-cluster','cell-042',("is not significant (p = 0.27, 9 participants), while the right one stays (p = 0.0017).","is not significant (p = 0.27, 9 participants), while the right one stays (p = 0.0017). Without the 1 Hz high-pass of the Methods the left cluster is marginal (728 to 872 ms, p = 0.047) and the right one is not significant (p = 0.063)."))
both('suppfig6-no-finger-effect','cell-050',("long after the first task cluster.","long after the first task cluster. It overlaps a later task cluster of the same analysis (1264 to 1312 ms, p = 0.037)."))
both('fig3b-cluster-tracks-mcdcorr-causality','cell-053',("With sequences 2 and 6 exchanged the slope is 1.88 (p = 0.041).","With sequences 2 and 6 exchanged the slope is 1.88 (p = 0.041) under Table 1's constants and 1.06 (p = 0.26) under constants fitted to the exchange."))
both('fig3c-activity-predicts-causal-report','cell-059',('An earlier version of this analysis, not run here, whose ICA left blinks in the data, gave no significant interaction with the base measure, so the result depends on the cleaning.','A few epochs of extreme activity do not make the result. Without the 19 trials over 5 SD p is 0.003 for the interaction and 0.0009 in causality blocks, and on the logarithm of the activity 0.010 and 0.0007.'))
both('fig3c-activity-not-predict-order-report','cell-060',("Without the 1 Hz high-pass p is 0.79.","It also depends on how extreme epochs are treated. Without the 19 trials over 5 SD p is 0.041, and on the logarithm of the activity 0.019. Without the 1 Hz high-pass p is 0.79. The outcome rests on the criterion's test as written, with all participants and the activity as it is."))
both('suppfig4-late-cluster','cell-063',("and alone meets the criterion.","and alone meets the criterion, which would make the outcome partial."),("both sides meet it (left 1480 to 1784 ms, p = 0.012; right 1448 to 1784 ms, p = 0.0037).","both sides meet it (left 1480 to 1784 ms, p = 0.012; right 1448 to 1784 ms, p = 0.0037), which would be a full reproduction."))
both('suppfig4-late-cluster-no-behavior-link','cell-066',("where the paper reports all p > 0.9.","where the paper reports all p > 0.9. The p-value in causality blocks is sensitive to a few epochs. Counting the rejection window from the trigger judges 4 epochs differently, one of them a causality trial, and moves it to 0.047, with 0.009 in temporal order blocks. Without the 32 trials over 5 SD the two are 0.0002 and 0.011. The outcome is the same in each case."))
for k,i,y in (('fig4b-visual-localizer-mcdv','cell-077','0.2'),('fig4b-causality-mcdv','cell-083','0.2'),('fig4b-order-mcdv','cell-095','0.3')):
    both(k,i,("A posterior place is not shown. The cluster covers",f"The cluster just meets the criterion's rule for posterior, with a mean position {y} cm behind the helmet's centre, but the map is not convincing. The cluster covers"))
both('fig4b-causality-mcdcorr','cell-086',("Small clusters of 5 to 12 sensors are significant in some readings, with rho of 0.05 to 0.10, and no reading gives a cluster on both sides with a rho within tolerance.",
"The base settings of the fit are assumed, and this choice decides between not reproduced and partially reproduced. Seven settings changed alone give a significant cluster, of 5 to 12 sensors with rho of 0.05 to 0.10 (unisensory-free responses, refitted time constants, no 1 Hz high-pass, penalties of 1, 100 and 10,000, and sequences 2 and 6 exchanged with constants fitted so). None gives a cluster on both sides with a rho within tolerance."))
both('fig4b-order-mcdcorr','cell-101',("Some readings give significant clusters of 3 to 11 sensors with rho of 0.04 to 0.08, and no reading gives one on both sides with a rho within tolerance.",
"The base settings of the fit are assumed, and this choice decides between not reproduced and partially reproduced. Nine settings changed alone give a significant cluster, of 3 to 11 sensors with rho of 0.04 to 0.08 (the test over participants, lags of -100 to 400 ms, unisensory-free responses, refitted time constants, no 1 Hz high-pass, penalties of 1, 100 and 10,000, and sequences 2 and 6 exchanged with constants fitted so). None gives one on both sides with a rho within tolerance."))
both('fig4b-order-mcdlag','cell-098',("Several other readings give small significant clusters with rho of 0.04 to 0.11, left or right.",
"The base settings of the fit are assumed, and this choice decides the outcome. Ten settings changed alone give a significant cluster, of 5 to 34 sensors with rho of 0.04 to 0.11 (lags of 0 to 1000 ms, responses from 0 to 1800 ms, zero at the trigger, refitted time constants, no 1 Hz high-pass, penalties of 1, 100 and 10,000, and both exchanges of sequences 2 and 6). Nine of them would make the outcome partial. With zero at the trigger the whole criterion is met, by 9 right frontal sensors (p = 0.003) with rho 0.109 at the best sensor and 0.075 in the cluster. A penalty of 10,000 gives rho 0.109 in a cluster of 9 right sensors (p = 0.0015), but behind the helmet's centre. The Methods place time zero at the first event, which is the base."))
# method cells
cell('cell-070',"- Evoked responses from 0 to 1000 ms, and the cluster test over the 78 folds of participant and sequence.\n- The time constants of Table 1.\n",
"""- Evoked responses from 0 to 1000 ms, because the paper calls 0 to 500 and 500 to 1000 ms the two halves of the response (Results, on Supplementary Figure 7).
- The cluster test runs over the 78 folds of participant and sequence, because the cluster threshold of 2.6 is given for 77 degrees of freedom (Methods, MEG spatio-temporal clusters).
- The time constants of Table 1, because the Methods take the model's parameters from the behavior and leave them untouched, and these are the published ones.
""")
cell('cell-070',"because some settings bring rho within tolerance and the base does not.","because some settings bring rho within tolerance and the base does not. For MCD_CORR in the two tasks it decides between not and partially reproduced, and for MCD_LAG in temporal order blocks among all three outcomes. Each section lists the settings that change the outcome.")
cell('cell-005',"by the flashes the photodiode recorded.","by the flashes the photodiode recorded. This covers the blocks with flashes. The codes of the auditory blocks are read by their last digit, as the others. The section on the temporal response functions supports this, because the sound times predict those blocks better so than with sequences 2 and 6 exchanged.")
# summary
cell('cell-114'," The choice matters. An earlier version, not run here, trusted the types of the EOG and ECG channels and left blinks in the data; its task clusters were longer and its links between activity and responses differed."," The eye channel is less certain than the heartbeat channel.")
cell('cell-114',"activity predicts the temporal order response.","activity predicts the temporal order response. That response is also predicted when epochs of extreme activity are left out.")
cell('cell-114',"They decide whether the rho of MCD_A and MCD_V in the two tasks is within tolerance, and whether small clusters of MCD_CORR and MCD_LAG are significant.","They decide between partial and full reproduction for MCD_A and MCD_V in the two tasks, between not and partially reproduced for MCD_CORR, and among all three for MCD_LAG in temporal order blocks.")
cell('cell-114',"The means of the fitted time constants depend on the assumed search bounds.","The mean of the fitted audiovisual time constant depends on the assumed search bounds.")
# findings
F=d['findings']; old=[f['statement'] for f in F[:3]]
F[0]['statement']="In the 11 participants with EOG and ECG channels the names and types do not match what the channels hold. EOG063, typed EOG, carries the heartbeat (the most regular of the three at a heartbeat's period in 11 of 11, though weakly in Al150424, and most correlated with MEG2541 in 7 of 11). ECG064, typed ECG, is the clearest heartbeat in nobody. EOG062, typed EOG, correlates only weakly with any magnetometer (0.09 to 0.36), and its best sensor lies in the front third of the helmet in 8 of 11, which fits an eye channel but does not prove it. A routine that trusts the types looks for the heartbeat in ECG064 and takes EOG063 for an eye channel."
F[0]['severity']='major'
F[1]['statement']="Two of the six stimuli have exchanged names in the two places that name them. Codes ending in 2 are DC and codes ending in 5 are AV in all 130 events files and in the README, and the reverse in all trials of sourcedata/behavioral_data.txt. The numeric codes agree trial by trial. Joining MEG and behavior by stimulus name mixes up two stimuli. The behavior file is new in version 1.0.1."
F[2]['statement']="sub-Mp150285 run-05 is a byte-identical copy of run-03, and their events files are the same in all 150 trials. The participant has three temporal order blocks in the behavior file and, counting the copy, four in the MEG. Using all runs counts 150 trials twice."
F[0]['versions']=['1.0.0','1.0.1']; F[1]['versions']=['1.0.1']
for a,f in zip(old,F): cell('cell-114',a,f['statement'])
def order(f): return {k:f[k] for k in ('kind','statement','about','severity','versions','notebook','output') if k in f}
d['findings']=[order(f) if i<2 else f for i,f in enumerate(F)]
for f in F:
    if 'small clusters of MCD_CORR and MCD_LAG are significant' in f['statement']:
        f['statement']=f['statement'].replace('None of the settings tried gives','With time zero at the trigger MCD_LAG meets the criterion in temporal order blocks. None of the settings tried gives')
# deviations
R=[("The channel named EOG063 is used as the heartbeat and EOG062 as the eye channel, which is what they hold.","The channel named EOG063 is used as the heartbeat, which is what it holds, and EOG062 as the eye channel, which is less certain."),
("Epoch time zero is assumed to be the first sound or flash of each sequence, because the paper plots from stimulus onset and does not say whether the trigger or the first event is meant; the trigger is run as a variant.",'Epoch time zero is taken as the first sound or flash of each sequence, as the Methods epoch "around the onset of the first event in each sequence" (MEG data processing and evoked activity). The trigger is run as a variant.'),
("R2 is not defined in the paper; eight readings are shown.","R2 is not defined in the paper; six readings are shown for each set of time constants, four averaged over participants and two over all 78 proportions."),
("per participant is assumed; eight readings are shown.","per participant is assumed; six readings are shown for each set of time constants.")]
cnt=[0]*4
for o in d['outcomes']:
    for j,x in enumerate(o.get('deviations',[])):
        for n,(a,b) in enumerate(R):
            if a in x: x=x.replace(a,b); cnt[n]+=1
        o['deviations'][j]=x
print('deviations changed',cnt); assert all(cnt)
# round 1 responses that overstated
V=d['verifications'][0]; fix=0
for r in V['results']:
    if 'with a reason for each' in r['response']: r['response']=r['response'].replace('with a reason for each','with a reason for some of them (the rest were given after round 2)'); fix+=1
    if r['claim']=='suppfig6-no-finger-effect': r['response']=r['response'].replace('The notes say that the early clusters come from the sequences and that the finger is not shown','The notes say that the early clusters cannot be taken as an effect of the finger, and that it is not shown'); assert 'cannot be taken' in r['response']
print('round 1 responses fixed',fix)
# round 2
G="I agree with all 36 outcomes."
B="Its criterion gives partially reproduced for any significant positive cluster with the wrong rho or place, and other readings do this. The base outcome stands. The notes should say that the settings decide between \"not\" and \"partially\"."
TR="TRF base settings decide partial against full (stated)."
SRC='Agrees, including the three source claims blocked by not_runnable, "where I had written \'other\'. The record now says the data exist and the limit is one of tools and time." The verifier relies on the author\'s account of what that reason covers.'
PV="Two sentences sit badly together. They say the settings decide between partial and full, and also that a posterior place is not shown, which full reproduction needs. By the criterion's own rule the base clusters just qualify, at y = -0.2 and -0.3 cm. The text should say the formal rule is met but the topography is not convincing."
PVR="The result now says that the cluster just meets the formal rule and that the map is not convincing. The list of settings that meet the whole criterion now applies the rule for posterior."
X={
'fig2b-mcdcorr-predicts-causality':(G+' "with p far below 0.001 under every allowed reading" is contradicted. Cell 26 prints p = 0.002 for refitted constants with random slopes, a variant the criterion names. "eight readings are shown" is wrong too, as six R2 values are printed per set of time constants.',"Both corrected. The p-values are given per model, and the deviation says six readings per set."),
'fig2c-mcdlag-predicts-order':(G+' Not supported is that only R2 as 1 - SSE/SST averaged over participants is lower. Under Table 1, R2 over all 78 is 0.728, just below the lower limit of 0.729.',"The sentence now gives this value, and the deviation says six readings per set."),
'corr-better-predictor-than-lag':("What decides the outcome is the refitted time constants. Under Table 1's constants the difference is not significant (stated).","No change."),
'table1-time-constants':(G+" Wider bounds cannot have a worse optimum, so the worse totals are failed searches. Seed 2 alone supplies the \"10 of 13\", the 77 ms and the 80 ms. Dependence on the bounds is shown. The size of the range is partly non-convergence.","Added the best fit of each participant over all searches, and the searches that fall short of it. The means are then 103.7, 73.3 and 3474 ms, with the visual constant longer in 13 of 13. The text now says that only the audiovisual mean depends on the bounds and no longer cites the ranges of failed searches."),
'suppfig2-rt-faster-causality':("What decides the outcome is raw, not log, reaction times (stated).","No change."),
'fig3a-task-cluster':(G+" The result omits that without the 1 Hz high-pass the left cluster is marginal (p = 0.047) and the right is not significant (p = 0.063).","Added to the result and the notes."),
'suppfig6-no-finger-effect':(G+" The finger confound is resolved, and the outcome holds under both readings. Not mentioned is that in the participant by sequence analysis the finger cluster (1248 to 1284 ms) overlaps a task cluster at 1264 to 1312 ms. The round 1 response overstates that the early clusters come from the sequences. The notes say only that they \"cannot be taken as an effect of the finger\", which is the right wording.","The overlap is now stated, and the round 1 response is corrected to the wording of the notes."),
'fig3b-cluster-tracks-mcdcorr-causality':(G+" The slope of 1.88 (p = 0.041) with sequences 2 and 6 exchanged holds for Table 1's constants. With constants fitted to the exchange it is 1.06, p = 0.26.","Both values are now given."),
'fig3c-activity-predicts-causal-report':(G+" The sentence on an earlier version, not run here, is labelled as not run, but the conclusion drawn from it cannot be checked.","The sentence is removed here and from the summary. Added variants without epochs of extreme activity and on its logarithm, which agree with the outcome."),
'fig3c-activity-not-predict-order-report':("What decides the outcome is the base p = 0.051, but 0.006 without the four doubtful participants (stated).","Outcome unchanged, because the criterion judges absence on the paper's test alone. The new check on extreme epochs shows one more dependence, now stated. Without the 19 trials over 5 SD p is 0.041, and on the logarithm of the activity 0.019."),
'suppfig4-late-cluster':("What decides the outcome is no baseline. With a baseline it would be partial. The notes say the right side \"alone meets the criterion\" but do not say \"partial\".","The notes now say that it would be partial, and that without the high-pass it would be full."),
'suppfig4-late-cluster-no-behavior-link':(G+" The claim is sensitive to a few epochs. The CJ p-value moved from 0.047 to 0.0016 with the new rejection window, which judges only 4 epochs differently. The outcome holds through TOJ either way, but the response says only \"the numbers are those of the new run\".","Added the analysis with the window counted from the trigger (0.047 and 0.009), the four epochs, and variants without epochs of extreme activity and on its logarithm. The notes now state the sensitivity."),
'fig4b-causality-mcda':(TR,"No change of the result. The notebook now lists the settings that meet the whole criterion, and gives the reasons that were missing for three base settings."),
'fig4b-order-mcda':(TR,"As for fig4b-causality-mcda."),
'fig4b-visual-localizer-mcdv':(G+" The topography is resolved, except for the wording on the posterior place.",PVR),
'fig4b-causality-mcdv':(TR+" "+PV,PVR),'fig4b-order-mcdv':(TR+" "+PV,PVR),
'fig4b-causality-mcdcorr':("TRF base settings decide not reproduced against partial. This is not stated. "+B,"Now stated, with the seven settings that give a significant cluster, which the notebook lists. The notebook's explanation of the base settings says it too."),
'fig4b-order-mcdcorr':("TRF base settings decide not reproduced against partial. This is not stated. "+B,"Now stated, with the nine settings that give a significant cluster, which the notebook lists."),
'fig4b-order-mcdlag':("TRF base settings decide not reproduced against partial. This is not stated. "+B+" Cell 98 also uses the wrong matching rule, as it asks for sensors on both sides but the claim is one-sided and frontal. The printed \"none\" hides that penalty 10,000 gives rho = 0.109, within tolerance, in 9 right sensors. That cluster lies behind the centre, so it would be partial. Some of the clusters called small are not small (34, 28 and 23 sensors).","The rule is corrected to a frontal cluster on either side. It also shows what the report does not mention, that with zero at the trigger the whole criterion is met (9 right frontal sensors, rho 0.109 at the best sensor). The notes state this and the size of every cluster. The outcome is kept, because the Methods place time zero at the first event, so the trigger is a variant."),
'suppfig7-stable-across-halves':("What decides the outcome is fitting each half alone. The other reading gives partial (stated).","No change."),
'fig3d-cluster-sources':(SRC,"No change."),'suppfig4-late-cluster-sources':(SRC,"No change."),'fig4c-unit-sources':(SRC,"No change."),
}
res=[dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=X.get(o['claim'],(G,''))[0],response=X.get(o['claim'],('','No change.'))[1]) for o in d['outcomes']]
assert set(X)<=set(O)
d['verifications']=d['verifications'][:1]+[dict(date='2027-01-01',kind='agent',by=V['by'],
 reviewed="Round 2, the full executed notebook with its conclusions, the record and the README; report in transcripts/lerousseau-2022/verifier-2-report.md. Cell numbers count from 0 in the version reviewed. The verifier found no misreading of the paper in the claims file that changes an outcome.",
 results=res,findings=[
 dict(finding=1,agrees=False,severity='major',reason="Partly shown. EOG063 is the most regular channel in 11 of 11 and ECG064 in nobody. That EOG062 follows frontal sensors is weakly shown, and that trusting the types \"leaves the blinks in\" is not shown, as no such run is printed. EOG062 is an eye channel by the finding's own account, so a routine that searches both EOG channels would still use it. The cell does not print the type of each channel. The heartbeat is visible in the trace of EOG063, so a user can notice it. It does change a main preprocessing step. No versions are given.",
  response="Severity changed to major. The claim about blinks is removed and the evidence for EOG062 is stated as weak. The cell now prints the types, where the best sensors lie, and that version 1.0.0 has the same files. Versions are given."),
 dict(finding=2,agrees=True,reason="Shown, and critical is right. A join by name fails silently and mixes two of six stimuli. The numeric codes in both files give a way out, but nothing warns the user. The cell prints one events file and CJ codes only, and its label says \"events.tsv and README\" though the README is not read there. No versions are given.",
  response="Rating kept. The cell now reads all 130 events files and the README. The behavior file is not in version 1.0.0, so the finding is given for 1.0.1."),
 dict(finding=3,agrees=True,reason="Shown, and critical is right. Run-03 and run-05 have the same size and MD5, and the behavior file has three TOJ blocks. Only the first three events are compared, so \"the same events\" is not fully shown, and the 150 trials and the four MEG blocks are not printed there. The checksums match in both 1.0.0 and 1.0.1, as stated. No fixed_in is given, which is correct.",
  response="Rating kept. The cell now compares the two events files in full and prints the trials of every run.")])]
open(A,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=98))
# drop a line that showed nothing, and say what the epochs are
cell('cell-058','''    k_ = AB.merge(q[["sub", "run", "trial"]], how="left", indicator=True)._merge.values == "left_only"; print(f"   base trials less those judged differently ({(~k_).sum()} left out):", slopes(a[k_], AB[k_]))\n''','')
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# README, entry, helper
def f(p,*ab):
    s=open(p).read()
    for a,b in ab: assert s.count(a)==1,(p,a[:50],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
f('entries/lerousseau-2022/README.md',("""The photodiode links every trigger code to a sequence of the paper's
Supplementary Table 1. The""","""The photodiode links the trigger codes of all blocks with flashes to the
sequences of the paper's Supplementary Table 1. The codes of the auditory blocks are read by their
last digit, which the responses to the sounds support. The"""),("used as such. The removal","used as such, while the eye channel EOG062 is less certain. The removal"),
("It takes about 52 minutes, 20 of them streaming\n  and cleaning about 80 GB of MEG, and needs about 11 GB of memory.","It takes about 45 minutes, 17 of them streaming\n  and cleaning 77 GB of MEG, and prints the memory it used. Two loading processes take up to 4.4 GB each."))
f('entries/lerousseau-2022/entry.yaml',("runtime_minutes: 52","runtime_minutes: 45"))
f('entries/lerousseau-2022/meg_io.py',("the channel named EOG063 carries the heartbeat and EOG062 follows the frontal sensors,\n  while ECG064 is the clearest heartbeat in nobody. The channels are used for what they hold\n  (ROLE).","the channel named EOG063 carries the heartbeat and ECG064 is the clearest heartbeat in\n  nobody. EOG062 is taken as the eye channel, for which the evidence is weaker (ROLE)."))
E
cp attempts/lerousseau-2022-01.yaml entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb $TMPDIR/w/ ; python $TMPDIR/w/text.py && python tools/entry.py check entries/lerousseau-2022; git status --short | grep -v '^??'; grep -n "—\|\brather\b" attempts/lerousseau-2022-01.yaml entries/lerousseau-2022/*.{md,py,ipynb}; date -u
```

```
deviations changed [26, 25, 1, 1]
round 1 responses fixed 6
0 error(s)
 M attempts/lerousseau-2022-01.yaml
 M entries/lerousseau-2022/README.md
 M entries/lerousseau-2022/entry.yaml
 M entries/lerousseau-2022/meg_io.py
 M entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb
Fri Jan  1 11:17:24 UTC 2027
```

**Agent calls Bash**

```bash
cp -r executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb $TMPDIR/w/old_exec.ipynb; python tools/entry.py all entries/lerousseau-2022 > $TMPDIR/w/all.txt 2>&1; echo exit $?; tail -15 $TMPDIR/w/all.txt; cat executed/lerousseau-2022/result.json; date -u
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml,re
nb=json.load(open('entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb')); d=yaml.safe_load(open('attempts/lerousseau-2022-01.yaml'))
md='\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown')
for o in d['outcomes']:
    bad=[s for s in re.split(r'(?<=[.)]) (?=[A-Z])',o['notes']) if s not in md and not s.startswith(('Open for','Question for'))]
    if bad: print(o['claim'],bad)
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']))
old=yaml.safe_load(__import__('subprocess').check_output(['git','show','HEAD:attempts/lerousseau-2022-01.yaml']))
print('outcomes unchanged:',[(a['claim'],a['outcome'],a.get('measured')) for a in old['outcomes']]==[(a['claim'],a['outcome'],a.get('measured')) for a in d['outcomes']])
print([ (f['kind'],f.get('severity'),f.get('versions')) for f in d['findings']][:4], len(d['findings'])==len(old['findings']))
E
```

```
exit 0
Installed kernelspec registry-lerousseau-2022 in executed/lerousseau-2022/.venv/share/jupyter/kernels/registry-lerousseau-2022
0 error(s)
pass  reproduce_lerousseau_2022.ipynb  (3267 s)
{
 "entry": "lerousseau-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_lerousseau_2022.ipynb",
   "ok": true,
   "seconds": 3267,
   "error": null
  }
 ]
}
Fri Jan  1 12:12:19 UTC 2027
```

```
Counter({'partially_reproduced': 13, 'not_reproduced': 11, 'reproduced': 8, 'blocked': 4})
outcomes unchanged: True
[('metadata_error', 'major', ['1.0.0', '1.0.1']), ('metadata_error', 'critical', ['1.0.1']), ('other', 'critical', ['1.0.0', '1.0.1']), ('data_missing', 'major', None)] True
```

**Agent**

The full run passes in 54 minutes. Now I'm comparing its outputs with the previous copy and with the new text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cmp.py <<'E'
import json,os,re,difflib
W=os.environ['TMPDIR']+'/w/'
def outs(p): return {c['id']:'\n'.join(l for o in c.get('outputs',[]) for l in ''.join(o.get('text',[])).splitlines() if l.strip()) for c in json.load(open(p))['cells'] if c['cell_type']=='code'}
a,b=outs(W+'old_exec.ipynb'),outs('executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb')
print('errors:',sum(o.get('output_type')=='error' for c in json.load(open('executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))['cells'] for o in c.get('outputs',[])))
for k in b:
    for l in difflib.unified_diff(a.get(k,'').splitlines(),b[k].splitlines(),lineterm='',n=0):
        if l[:2] not in ('--','++','@@'): print(k,l[:900])
E
python $TMPDIR/w/cmp.py
```

```
errors: 0
cell-002 -sub-Jl150443 (1346, 102, 531) peak 4.4 GB
cell-002 +sub-Jl150443 (1346, 102, 531) peak 4.3 GB
cell-002 -sub-Cc160310 (1499, 102, 531) peak 4.4 GB
cell-002 +sub-Cc160310 (1499, 102, 531) peak 4.3 GB
cell-002 -sub-Mk150295 (1476, 102, 531) peak 4.1 GB
cell-002 +sub-Mk150295 (1476, 102, 531) peak 4.2 GB
cell-002 -sub-Mp150285 (1498, 102, 531) peak 4.2 GB
cell-002 -16.5 min
cell-002 +sub-Mp150285 (1498, 102, 531) peak 4.1 GB
cell-002 +21.4 min
cell-002 +recordings streamed: 129, 76.9 GB; largest memory of a loading process 4.4 GB, two run at a time
cell-008 -sub-Mp150285_ses-01_task-mcd_run-03_meg.fif 668520162 MD5E-s668520162--c79da80ce7642df4d187e29af94b49a3.fif first events [2726, 5646, 8856] ['Temporal/DD', 'Temporal/VV', 'Temporal/DC']
cell-008 -sub-Mp150285_ses-01_task-mcd_run-05_meg.fif 668520162 MD5E-s668520162--c79da80ce7642df4d187e29af94b49a3.fif first events [2726, 5646, 8856] ['Temporal/DD', 'Temporal/VV', 'Temporal/DC']
cell-008 -same checksum: True ; in version 1.0.0 too: True
cell-008 -TOJ blocks in the behavior file: [np.int64(1), np.int64(2), np.int64(3)]
cell-008 +sub-Mp150285_ses-01_task-mcd_run-03_meg.fif 668520162 MD5E-s668520162--c79da80ce7642df4d187e29af94b49a3.fif events 150 , first [2726, 5646, 8856] ['Temporal/DD', 'Temporal/VV', 'Temporal/DC']
cell-008 +sub-Mp150285_ses-01_task-mcd_run-05_meg.fif 668520162 MD5E-s668520162--c79da80ce7642df4d187e29af94b49a3.fif events 150 , first [2726, 5646, 8856] ['Temporal/DD', 'Temporal/VV', 'Temporal/DC']
cell-008 +same checksum: True ; in version 1.0.0 too: True ; all columns of the two events files equal: True
cell-008 +trials per MEG run of the participant: {'02': {'Causality': 150}, '03': {'Temporal': 150}, '04': {'Visual': 150}, '05': {'Temporal': 150}, '06': {'Auditory': 149}, '07': {'Causality': 150}, '08': {'Temporal': 150}, '09': {'Visual': 150}, '10': {'Causality': 150}, '11': {'Temporal': 150}, '12': {'Auditory': 150}}
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 596,632p tools/entry.py; grep -n "runtime_minutes" tools/*.py | head
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
def f(p,a,b):
    s=open(p).read(); assert s.count(a)==1,p; open(p,'w').write(s.replace(a,b))
f('entries/lerousseau-2022/README.md',"It takes about 45 minutes, 17 of them streaming\n  and cleaning 77 GB of MEG, and prints the memory it used. Two loading processes take up to 4.4 GB each.",
"The last two runs took 43 and 54 minutes,\n  17 and 21 of them streaming and cleaning 77 GB of MEG. Its own process used up to 9.9 GB of\n  memory, and each of the two loading processes up to 4.4 GB.")
f('entries/lerousseau-2022/entry.yaml',"runtime_minutes: 45","runtime_minutes: 54")
import json
a,b=(json.load(open(p))['cells'] for p in ('entries/lerousseau-2022/reproduce_lerousseau_2022.ipynb','executed/lerousseau-2022/reproduce_lerousseau_2022.ipynb'))
j=lambda c:''.join(c['source'])
print('executed copy has the same cells:',[j(c) for c in a]==[j(c) for c in b],'; outputs in entry notebook:',sum(len(c.get('outputs',[])) for c in a))
E
ls -la --time-sort=yes entries/lerousseau-2022 2>/dev/null || ls -lat entries/lerousseau-2022
(python tools/entry.py check entries/lerousseau-2022) & (python - <<'E'
import json,yaml,jsonschema
d=yaml.safe_load(open('attempts/lerousseau-2022-01.yaml')); s=json.load(open('schemas/attempt.schema.json'))
d2=json.loads(json.dumps(d,default=str)); print('schema errors',[e.message[:200] for e in jsonschema.Draft202012Validator(s).iter_errors(d2)])
v=d['verifications'][1]; print(len(v['results']),[ (f['finding'],f['agrees'],f.get('severity')) for f in v['findings']])
E
) & wait; ls tools tests 2>/dev/null | head -40; tail -12 entries/lerousseau-2022/README.md; git status --short | grep -v '^??'; date -u
```

```
executed copy has the same cells: True ; outputs in entry notebook: 0
total 352
-rw-r--r--   1 runner runner   1061 Jan  1 12:12 entry.yaml
-rw-r--r--   1 runner runner   8917 Jan  1 12:12 README.md
drwxr-xr-x   2 runner runner   4096 Jan  1 11:17 __pycache__
-rw-r--r--   1 runner runner  20121 Jan  1 11:17 meg_io.py
-rw-r--r--   1 runner runner 131744 Jan  1 11:17 reproduce_lerousseau_2022.ipynb
drwxr-xr-x   3 runner runner   4096 Jan  1 10:45 .
-rw-r--r--   1 runner runner  12347 Jan  1 10:30 mcd.py
-rw-r--r--   1 runner runner    101 Jan  1 10:30 requirements.in
-rw-r--r--   1 runner runner  92774 Jan  1 10:30 requirements.lock.txt
-rw-r--r--   1 runner runner  26608 Jan  1 10:30 meg_stats.py
drwxr-xr-x 771 runner runner  32768 Jan  1 10:30 ..
schema errors []
36 [(1, False, 'major'), (2, True, None), (3, True, None)]
0 error(s)
tests:
conftest.py
test_build_site.py
test_build_targets.py
[... 54 more lines not kept]
```

**Agent**

The round 2 revision of `lerousseau-2022-01` is finished, and no outcome changed or is proposed to change. The verifier agreed with all 36 outcomes: 8 reproduced, 13 partially reproduced, 11 not reproduced and 4 blocked.

The full run passes in 54 minutes, close to the 60-minute limit. The check gives 0 errors, and I compared the changed text with the new outputs. Nothing is committed.

**Corrected**
- **Channel label finding:** lowered from `critical` to `major`, as the verifier rated it. The claim that blinks are left in is gone, and the evidence for the eye channel is now described as weak. The other two critical findings stay `critical`.
- **Time constants:** the earlier "10 of 13" came from searches that had not converged. With the best fit for each participant, the visual constant is longer in 13 of 13, and only the audiovisual mean depends on the search bounds.
- **Model fits to the MEG:** the notes now say that the assumed settings also decide the outcome for MCD_CORR in both tasks and for MCD_LAG in temporal order blocks.
- **Wording:** all the sentences the verifier listed are fixed, including two overstated round 1 responses. The uncheckable remark about an earlier version is removed.

**Added**
- **Critical findings:** the code now compares the duplicated run in full, and reads all 130 events files and the README for the exchanged names. Dataset versions are given for the three findings the verifier reviewed.
- **Late cluster and response:** there is now a check of how far a few epochs matter. The outcome holds in every variant.

**New weaknesses, both stated in the notes**
- **`fig4b-order-mcdlag`:** the verifier's point about the matching rule was right. With the corrected rule, setting time zero at the trigger meets the whole criterion. I kept "not reproduced" because the Methods place time zero at the first event.
- **`fig3c-activity-not-predict-order-report`:** the base p is 0.051, but it falls to 0.041 without 19 extreme trials. I kept "reproduced" because the criterion uses the test as written.

**Not done**
- **Final re-run:** after the full run I corrected only the runtime and memory figures in `README.md` and `entry.yaml`. The executed notebook still matches the entry's code, but the run stamp is out of date, so the next `run` will execute everything again.
- **Reader questions:** none filed, because the verifier found no misreading of the paper that changes an outcome.
- **Source localization:** still not run, for the reasons already in the record.

## End of run

38 turns, 89 minutes, $4.04 at API prices, result: success.
