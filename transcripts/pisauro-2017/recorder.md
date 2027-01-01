# pisauro-2017 · recorder · run 53088070423

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; echo; python tools/readme_row.py pisauro-2017; ls -la transcripts/pisauro-2017 summaries | head -60; wc attempts/pisauro-2017-01.yaml claims/pisauro-2017.yaml
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/bqgxefmcu.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/pisauro-2017.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds002734' in v for v in o.values()): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds002734' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (57.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/blmmt82ep.txt

Preview (first 2KB):
# Claims for Pisauro, Fouragnan, Retzler & Philiastides (2017), "Neural correlates of evidence
# accumulation during value-based decisions revealed via simultaneous EEG-fMRI",
# Nat. Commun. 8, 15808.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC5472767, JATS flattened to
# text), main text, Methods and legends; the Supplementary Information PDF (Supplementary Figures
# 1 to 5, Supplementary Tables 1 and 2, Supplementary Methods); and the published Peer Review
# File, used only where it settles a method the paper leaves unclear, and cited there. The
# flattened text drops the equations and the main figures. Equation 1 was read from the
# supplement (Supplementary Fig. 1a and Supplementary Table 2), and equation 2 and Figures 1 to 3
# from the images of the open-access article (PMC and nature.com).
#
# Code: none is linked. The paper says that data and code are available from the corresponding
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/pisauro-2017-01.yaml
```

```
<persisted-output>
Output too large (105.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/b8r4kubmr.txt

Preview (first 2KB):
schema_version: 3
id: pisauro-2017-01
datasets:
- archive: openneuro
  id: ds002734
  version: 1.0.2
  doi: 10.18112/openneuro.ds002734.v1.0.2
  relation: primary
paper: doi:10.1038/ncomms15808
date: 2026-12-31
entry: pisauro-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/pisauro-2017 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (41.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/beititqr2.txt

Preview (first 2KB):
=== author-report.md
The Pisauro 2017 attempt is written, run and handed over. The behaviour, model fit and EEG results largely reproduce, but the main fMRI result does not: activity in the posterior-medial frontal cortex (pMFC) does not follow the EEG accumulation signal. Nothing is committed, and I did not verify my own work.

Of the 34 claims, 14 are reproduced, 6 partially reproduced, 10 not reproduced and 4 blocked. The clean-environment run passes and `check` gives 0 errors.

## 1. Outcomes

(A) means the outcome rests on a stated assumption. (S) means it changes with the random seed.

| Claim | Outcome | Key numbers (paper's in brackets) |
|---|---|---|
| fig1b-accuracy-increases-with-vd | reproduced | t = 15.66 (15.7) |
| fig1b-rt-decreases-with-vd | reproduced | t = -4.29 (-3.95) |
| suppfig2d-mean-rt-value-task | reproduced | 771.9 ms (772) |
| methods-lost-trials-rare | not reproduced | 2.42% (under 1%) |
| suppfig1-model-fits-behaviour | reproduced | r = 0.92 and 0.95 (0.96 and 0.91) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/bqgxefmcu.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 553 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/beititqr2.txt"
}
```

```
1	=== author-report.md
2	The Pisauro 2017 attempt is written, run and handed over. The behaviour, model fit and EEG results largely reproduce, but the main fMRI result does not: activity in the posterior-medial frontal cortex (pMFC) does not follow the EEG accumulation signal. Nothing is committed, and I did not verify my own work.
3	
4	Of the 34 claims, 14 are reproduced, 6 partially reproduced, 10 not reproduced and 4 blocked. The clean-environment run passes and `check` gives 0 errors.
5	
6	## 1. Outcomes
7	
8	(A) means the outcome rests on a stated assumption. (S) means it changes with the random seed.
9	
10	| Claim | Outcome | Key numbers (paper's in brackets) |
11	|---|---|---|
12	| fig1b-accuracy-increases-with-vd | reproduced | t = 15.66 (15.7) |
13	| fig1b-rt-decreases-with-vd | reproduced | t = -4.29 (-3.95) |
14	| suppfig2d-mean-rt-value-task | reproduced | 771.9 ms (772) |
15	| methods-lost-trials-rare | not reproduced | 2.42% (under 1%) |
16	| suppfig1-model-fits-behaviour | reproduced | r = 0.92 and 0.95 (0.96 and 0.91) |
17	| supptable2-model-parameters | partially | 3 of 4 means in tolerance |
18	| suppmethods-leaky-model-lowest-bic | partially | leaky model lowest, two BICs out of tolerance |
19	| fig1c-centroparietal-cluster | reproduced (A) | 9 electrodes, or 10 under the other alignment |
20	| fig1c-cluster-correlation | reproduced (A) | r = 0.65 (0.68) |
[... 438 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/b8r4kubmr.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: pisauro-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds002734
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds002734.v1.0.2
8	  relation: primary
9	paper: doi:10.1038/ncomms15808
10	date: 2026-12-31
11	entry: pisauro-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1578 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d3cfe725-23a4-4019-af89-563386743493/tool-results/blmmt82ep.txt",
 "allow_large": true
}
```

```
1	# Claims for Pisauro, Fouragnan, Retzler & Philiastides (2017), "Neural correlates of evidence
2	# accumulation during value-based decisions revealed via simultaneous EEG-fMRI",
3	# Nat. Commun. 8, 15808.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by PubMed Central (PMC5472767, JATS flattened to
9	# text), main text, Methods and legends; the Supplementary Information PDF (Supplementary Figures
10	# 1 to 5, Supplementary Tables 1 and 2, Supplementary Methods); and the published Peer Review
11	# File, used only where it settles a method the paper leaves unclear, and cited there. The
12	# flattened text drops the equations and the main figures. Equation 1 was read from the
13	# supplement (Supplementary Fig. 1a and Supplementary Table 2), and equation 2 and Figures 1 to 3
14	# from the images of the open-access article (PMC and nature.com).
15	#
16	# Code: none is linked. The paper says that data and code are available from the corresponding
17	# author upon request. No code was read, so no choice below is settled by code.
18	#
19	# Not seen: the dataset's data and files. Its archive title is "Evidence Accumulation in
20	# Value-Based decisions", which names the main (value-based) task.
[... 893 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn -A25 'ds002734' targets/*.json | head -60; grep -c . targets/dandisets.json; grep -c catalystneuro targets/*.json; cat summaries/README.md; for f in abramson-2023 adams-2017 aerts-2018 aimon-2019; do cat summaries/$f-01.md; echo; done; ls docs/pilot-notes | grep pisauro; ls entries/pisauro-2017; git status --short; grep -c 'assumed: true' attempts/pisauro-2017-01.yaml
```

```
targets/openneuro.json:37558:   "id": "ds002734",
targets/openneuro.json-37559-   "name": "Evidence Accumulation in Value-Based decisions",
targets/openneuro.json:37560:   "url": "https://openneuro.org/datasets/ds002734/versions/1.0.2",
targets/openneuro.json:37561:   "doi": "10.18112/openneuro.ds002734.v1.0.2",
targets/openneuro.json-37562-   "published_version": "1.0.2",
targets/openneuro.json-37563-   "git_commit": "bae8df2718431118412053b94f35994a5a5a28f9",
targets/openneuro.json-37564-   "versions": 3,
targets/openneuro.json-37565-   "latest": true,
targets/openneuro.json-37566-   "published": "2020-04-29",
targets/openneuro.json-37567-   "license": "CC0",
targets/openneuro.json-37568-   "bids_version": "1.0.1",
targets/openneuro.json-37569-   "modalities": [
targets/openneuro.json-37570-    "mri"
targets/openneuro.json-37571-   ],
targets/openneuro.json-37572-   "subjects": 22,
targets/openneuro.json-37573-   "sessions": [],
targets/openneuro.json-37574-   "tasks": [
targets/openneuro.json-37575-    "main"
targets/openneuro.json-37576-   ],
targets/openneuro.json-37577-   "asset_count": 180,
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml,collections
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='ds002734': print({k:v for k,v in o.items() if k!='validation'})
        else: [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
w(d)
a=yaml.safe_load(open('attempts/pisauro-2017-01.yaml'))
o=a['outcomes']
print(collections.Counter(x['outcome'] for x in o))
print(sum(x.get('assumed') is True for x in o),[x['claim'] for x in o if x.get('seed_sensitive')],[x['claim'] for x in o if not x.get('assumed')])
print([(v['date'],sum(r['agrees'] for r in v['results']),len(v['results'])) for v in a['verifications']])
print([(f.get('severity'),f['kind']) for f in a['findings']])
E
ls questions | grep pisauro
```

```
{'id': 'ds002734', 'name': 'Evidence Accumulation in Value-Based decisions', 'url': 'https://openneuro.org/datasets/ds002734/versions/1.0.2', 'doi': '10.18112/openneuro.ds002734.v1.0.2', 'published_version': '1.0.2', 'git_commit': 'bae8df2718431118412053b94f35994a5a5a28f9', 'versions': 3, 'latest': True, 'published': '2020-04-29', 'license': 'CC0', 'bids_version': '1.0.1', 'modalities': ['mri'], 'subjects': 22, 'sessions': [], 'tasks': ['main'], 'asset_count': 180, 'size_gb': 22.5078, 'snapshot_size_gb': 4.0677, 'data_standards': ['BIDS', 'MATLAB', 'NIfTI'], 'events': 44, 'derivatives': [], 'layout': {'CHANGES': {'files': 1, 'size': 183}, 'EEG_data_sub02_run_01.mat': {'files': 1, 'size': 431297728}, 'EEG_data_sub02_run_02.mat': {'files': 1, 'size': 428268051}, 'EEG_data_sub03_run_01.mat': {'files': 1, 'size': 415695480}, 'EEG_data_sub03_run_02.mat': {'files': 1, 'size': 435658508}, 'EEG_data_sub04_run_01.mat': {'files': 1, 'size': 416747658}, 'EEG_data_sub04_run_02.mat': {'files': 1, 'size': 431337521}, 'EEG_data_sub05_run_01.mat': {'files': 1, 'size': 417122471}, 'EEG_data_sub05_run_02.mat': {'files': 1, 'size': 422262301}, 'EEG_data_sub06_run_01.mat': {'files': 1, 'size': 422289112}, 'EEG_data_sub06_run_02.mat': {'files': 1, 'size': 419782633}, 'EEG_data_sub07_run_01.mat': {'files': 1, 'size': 425615387}, 'EEG_data_sub07_run_02.mat': {'files': 1, 'size': 421096997}, 'EEG_data_sub08_run_01.mat': {'files': 1, 'size': 417541894}, 'EEG_data_sub08_run_02.mat': {'files': 1, 'size': 419141098}, 'EEG_data_sub10_run_01.mat': {'files': 1, 'size': 416833334}, 'EEG_data_sub10_run_02.mat': {'files': 1, 'size': 417858512}, 'EEG_data_sub11_run_01.mat': {'files': 1, 'size': 417110930}, 'EEG_data_sub11_run_02.mat': {'files': 1, 'size': 417141830}, 'EEG_data_sub12_run_01.mat': {'files': 1, 'size': 417343534}, 'EEG_data_sub12_run_02.mat': {'files': 1, 'size': 417282748}, 'EEG_data_sub13_run_01.mat': {'files': 1, 'size': 417964416}, 'EEG_data_sub13_run_02.mat': {'files': 1, 'size': 4
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import textwrap,re
P=["""Fourteen claims reproduced on the dataset, seven partially and nine not
reproduced, and four blocked for missing data. Twenty-three outcomes rest on an
assumption, among them the names of the EEG electrodes, the participant left out
and the reading of the model fit, and three are marked seed sensitive. The first
verification round agreed with 30 of the 34 outcomes; it gave
`fig2ab-rt-modulation-larger-than-vd` and `fig2ab-common-boundary` as partially
reproduced where the record had reproduced, `suppfig3a-slopes-weakly-predict-rt`
as reproduced where it had partially, and `suppfig3b-no-serial-autocorrelation`
as partially reproduced where it had not reproduced, and the author kept all four
with the disagreement recorded. The second round agreed with all 34, and nothing
was proposed after it, so there was no third round. It pins version 1.0.2. The
paper, Pisauro, Fouragnan, Retzler and Philiastides, "Neural correlates of
evidence accumulation during value-based decisions revealed via simultaneous
EEG-fMRI" (Nature Communications 8:15808), has 21 participants choose between
snack items during simultaneous EEG and fMRI, and reports that centroparietal EEG
follows the accumulation profile of a leaky sequential sampling model, that
activity in the posterior-medial frontal cortex (pMFC) follows that EEG signal
over and above stimulus, value difference and reaction time (RT), and that the
pMFC is negatively coupled with the ventromedial prefrontal cortex (vmPFC) and
the striatum. The claims were written from the version of record, the supplement
and the Peer Review File; the paper links no code. The claims on the value task
could be tested, and the two on the reward task and the two on the control EEG
experiment could not. Accuracy rises and RT falls with value difference (t(20) =
15.66 and -4.29, against 15.7 and -3.95), and the model fits both (r = 0.916 and
0.951). The leaky model has the lowest BIC in every run, but the boundary and
core models lie further from it than printed, and the mean parameters are partial
only when slow simulated trials are dropped. The EEG follows the model in one
centroparietal cluster (mean r = 0.653, against 0.68), whose nine electrodes hold
only with the model's decision placed at the response; the main reading gives
ten. Accumulation is slower in slow and in difficult trials, but the larger
effect of RT depends on the slope window adopted, and the common boundary for
easy and hard trials fails under three of the other four seeds. Steeper slopes go
with higher accuracy (r = 0.489 and 0.557 in the two windows, against 0.53), not
with the electrodes of the other alignment. Lost trials are 2.42%, against under
1%, because 171 late responses count as lost. No cluster of the EEG regressor
survives within 8 mm of the printed pMFC peak, where the largest Z is 2.08 against
3.71; a medial frontal cluster of 210 voxels (Z = 3.18) in the regions the paper's
Discussion names has its nearest voxel 10.4 mm away. The pMFC claims that depend
on this one fail too, and where they needed a region they were tested on an 8 mm
sphere at the printed peak. The coupling gives a negative cluster in vmPFC, one of
seven that survive, and none in the striatum. The stimulus map matches 15 of 16
peaks; the RT map matches 19 or 20 of 25 in 2 mm voxels, weak evidence as 13.8
would match by chance, and the value difference map at most 5 of 13. Round 1 found
that the electrode names had been read from the data but were called the usual
order of the cap, that the box used for the striatum was too generous, and that
noisy trials had been left in the EEG regressor of the fMRI models; leaving them
out raised the largest Z near the pMFC peak from 1.20 to 2.08 and changed
`supptable1-other-eeg-clusters` from not reproduced to partially reproduced, as
the verifier had it. Round 2 found that the record did not mention the medial
frontal cluster, that it claimed variants without late responses which had not
been run for nine fMRI claims, and that it wrongly said the main reading decides
every claim; these were corrected and the variants run. The author asked a reader
no questions. FSL could not be installed, so its run and group models were
rewritten and ANTs replaced FNIRT, which the author names, with the missing field
maps and the unknown scaling of the EEG regressor, as the most likely ways the
pMFC failure could be the attempt's own. The fMRI analyses use one seed for the
model fit and at most two for the registration. An early full run failed in three
cells on an empty seed region in the coupling analysis, which was fixed. The
notebook ran in 44 minutes on 4 CPUs at first and 40 minutes at the end; a run in
between took 62 minutes, over the 60-minute limit, and the model fit was made
faster.""",
"""The BOLD file of sub-05 run 1 holds sub-04 run 1 (critical): the voxel time
series correlate at a median of 0.998 over 72,579 voxels and follow the events of
sub-04, but no value is bitwise equal, so checksums do not reveal it, and the
first run of sub-05 is missing. Both BOLD runs of sub-14 are out of step with
their events (critical): visual and motor voxels follow the stimuli when about 30
s are taken off the EEG clock, not the 25 s the files imply, and with the events
as given they show almost no response. The dataset holds the value task only
(major); the reward task, the control EEG experiment, the B0 maps, a participants
table and the raw recordings are missing, which blocks four claims and rules out
the paper's B0 unwarping. The 64 EEG channels have no names, positions or montage
file (major); names for 62 were put together from the usual first 20 sites and the
correlations between channels, and are not established. The dataset has 22
participants where the paper analyses 21, and neither says which one was left out
(major); sub-14 was left out here, and sub-13 fits the order of Supplementary
Table 2 as well. The BOLD file of sub-20 run 2 stops after 231 of 307 volumes, and
42 trials come after its end (major). In 39 of 44 BOLD files the sform code is set
but the matrix is the identity, so software that reads the sform first gets a
wrong geometry, while the qform worked (major); the voxels are 2.55 x 2.55 x 3 mm,
where the paper gives 3 x 3 x 3 mm. The event files keep 172 responses given after
the 1.25 s limit with nothing to mark them (minor). In the paper, P = 0.95 does
not fit r = -0.06 for short RT trials, and Supplementary Table 1 lists a pMFC
cluster for the stimulus, three clusters for the EEG regressor and no vmPFC
cluster for value difference, against the text. The questions put to the paper's
authors are which participant was left out; how slow simulated trials were
treated; where the model's decision was placed and how error trials entered its
profile; which window gave the slopes of Figure 2; how trials were combined for
the correlations of slope and RT; whether late responses counted as lost; how the
EEG regressor was built and scaled, whether value difference and RT were demeaned
and to which voxel size the 76-voxel threshold refers; whether noisy trials were
left out of that regressor; and what the coupling model held, whether its seed was
deconvolved and which atlas named its clusters.""",
"""The author's points on the protocol: five seeds do not fit the time limits
when each fMRI repeat takes about 20 minutes, so one seed and two variants were
run; the seed rule does not mention random steps inside libraries, and the ANTs
registration silently ignored the seed until this was fixed; it covers claims that
depend on a blocked claim but not on one that was not reproduced, and these were
tested with a substitute region as an assumption; it has no guidance for a dataset
with more participants than the paper; it is unclear whether "under one reading"
or "adopt a reading" applies when the open choice lies upstream; it does not say
how to mark seed sensitivity when a value sits on the edge of the tolerance, and
it was marked sensitive; a criterion with a bound and no partial outcome turns a
narrow miss into not reproduced; the coupling criterion does not say how to count
one cluster that covers two named regions, and it was counted once; the rule
against writing files to disk conflicts with the temporary transform files of
ANTs; it is unclear whether templates shipped inside packages count as `inputs`,
and the MNI template was not listed; the ids of over 150 files do not fit in the
notebook's header, so the first code cell prints them; and it does not say whether
a final re-run may continue past the stop time, which this one did with no
analysis after it."""]
t="# pisauro-2017, Pisauro et al. 2017\n\n"+"\n\n".join(textwrap.fill(" ".join(p.split()),79,break_long_words=False,break_on_hyphens=False) for p in P)+"\n"
open('docs/pilot-notes/pisauro-2017-01.md','w').write(t)
s="""The paper's behavioral and EEG findings largely held up in this data, but its main fMRI finding did not. Choices became more accurate and faster as the value difference grew, and centroparietal EEG rose before the response as a leaky accumulation model predicts. Posterior-medial frontal activity did not follow this EEG signal at the reported location (peak Z 2.08 against 3.71), possibly because the paper does not say how the EEG regressor was scaled. The negative coupling of this region appeared with ventromedial prefrontal cortex but not with the striatum, most likely because no frontal cluster was found to serve as its seed. Whether the findings extend to a reward-based task could not be tested, as those recordings are not in the dataset."""
open('summaries/pisauro-2017-01.md','w').write(s+"\n")
print(len(s.split()),len(s))
for x in (t,s): print(re.findall(r'—|–|\brather\b|\*\*',x))
E
python $TMPDIR/w.py; wc -w docs/pilot-notes/pisauro-2017-01.md; git status --short docs summaries; cat docs/pilot-notes/pisauro-2017-01.md
```

```
123 750
[]
[]
1511 docs/pilot-notes/pisauro-2017-01.md
?? docs/pilot-notes/pisauro-2017-01.md
?? summaries/pisauro-2017-01.md
# pisauro-2017, Pisauro et al. 2017

Fourteen claims reproduced on the dataset, seven partially and nine not
reproduced, and four blocked for missing data. Twenty-three outcomes rest on an
assumption, among them the names of the EEG electrodes, the participant left
out and the reading of the model fit, and three are marked seed sensitive. The
first verification round agreed with 30 of the 34 outcomes; it gave
`fig2ab-rt-modulation-larger-than-vd` and `fig2ab-common-boundary` as partially
reproduced where the record had reproduced,
`suppfig3a-slopes-weakly-predict-rt` as reproduced where it had partially, and
`suppfig3b-no-serial-autocorrelation` as partially reproduced where it had not
reproduced, and the author kept all four with the disagreement recorded. The
second round agreed with all 34, and nothing was proposed after it, so there
was no third round. It pins version 1.0.2. The paper, Pisauro, Fouragnan,
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""with higher accuracy (r = 0.489 and 0.557 in the two windows, against 0.53), not
with the electrodes of the other alignment.""","""with higher accuracy (r = 0.489 and 0.557 in the two windows, against 0.53), but
with the electrodes of the other alignment the intervals include zero.""")
r("""The pMFC claims that depend
on this one fail too,""","""The other pMFC claims on the
value task fail too,""")
r("it was marked sensitive;","it was marked sensitive until the first revision removed the mark;")
r("""Choices became more accurate and faster as the value difference grew, and centroparietal EEG rose before the response as a leaky accumulation model predicts.""","""Choices became more accurate and faster as the value difference grew, and centroparietal EEG followed the build-up predicted by a leaky accumulation model.""")
r("""(peak Z 2.08 against 3.71), possibly because the paper does not say how the EEG regressor was scaled.""","""(largest Z 2.08 against 3.71), possibly because the paper does not say how the EEG regressor was scaled.""")
r("""The negative coupling of this region appeared with ventromedial prefrontal cortex but not with the striatum, most likely because no frontal cluster was found to serve as its seed.""","""Its negative coupling appeared with ventromedial prefrontal cortex but not the striatum, likely because no cluster was found there to serve as the seed.""")
r("""Whether the findings extend to a reward-based task could not be tested, as those recordings are not in the dataset.""","""Whether the findings extend to a reward-based task could not be tested, as those recordings are not deposited.""")
open(p,'w').write(s)
E
python $TMPDIR/w.py; cat summaries/pisauro-2017-01.md; cat docs/pilot-notes/pisauro-2017-01.md | sed -n '36,62p;/^The author.s points/,$p'; git status --short docs summaries entries attempts claims
```

```
115 719
[]
[]
The paper's behavioral and EEG findings largely held up in this data, but its main fMRI finding did not. Choices became more accurate and faster as the value difference grew, and centroparietal EEG followed the build-up predicted by a leaky accumulation model. Posterior-medial frontal activity did not follow this EEG signal at the reported location (largest Z 2.08 against 3.71), possibly because the paper does not say how the EEG regressor was scaled. Its negative coupling appeared with ventromedial prefrontal cortex but not the striatum, likely because no cluster was found there to serve as the seed. Whether the findings extend to a reward-based task could not be tested, as those recordings are not deposited.
Steeper slopes go with higher accuracy (r = 0.489 and 0.557 in the two windows,
against 0.53), but with the electrodes of the other alignment the intervals
include zero. Lost trials are 2.42%, against under 1%, because 171 late
responses count as lost. No cluster of the EEG regressor survives within 8 mm
of the printed pMFC peak, where the largest Z is 2.08 against 3.71; a medial
frontal cluster of 210 voxels (Z = 3.18) in the regions the paper's Discussion
names has its nearest voxel 10.4 mm away. The other pMFC claims on the value
task fail too, and where they needed a region they were tested on an 8 mm
sphere at the printed peak. The coupling gives a negative cluster in vmPFC, one
of seven that survive, and none in the striatum. The stimulus map matches 15 of
16 peaks; the RT map matches 19 or 20 of 25 in 2 mm voxels, weak evidence as
13.8 would match by chance, and the value difference map at most 5 of 13. Round
1 found that the electrode names had been read from the data but were called
the usual order of the cap, that the box used for the striatum was too
generous, and that noisy trials had been left in the EEG regressor of the fMRI
models; leaving them out raised the largest Z near the pMFC peak from 1.20 to
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/likely because no cluster was found there to serve as the seed/likely because no frontal cluster was found at that location to serve as the seed/' summaries/pisauro-2017-01.md && wc -w summaries/pisauro-2017-01.md && cat summaries/pisauro-2017-01.md
```

```
118 summaries/pisauro-2017-01.md
The paper's behavioral and EEG findings largely held up in this data, but its main fMRI finding did not. Choices became more accurate and faster as the value difference grew, and centroparietal EEG followed the build-up predicted by a leaky accumulation model. Posterior-medial frontal activity did not follow this EEG signal at the reported location (largest Z 2.08 against 3.71), possibly because the paper does not say how the EEG regressor was scaled. Its negative coupling appeared with ventromedial prefrontal cortex but not the striatum, likely because no frontal cluster was found at that location to serve as the seed. Whether the findings extend to a reward-based task could not be tested, as those recordings are not deposited.
```

**Agent**

# pisauro-2017, Pisauro et al. 2017

Fourteen claims reproduced on the dataset, seven partially and nine not reproduced, and four blocked for missing data. Twenty-three outcomes rest on an assumption, among them the names of the EEG electrodes, the participant left out and the reading of the model fit, and three are marked seed sensitive. The first verification round agreed with 30 of the 34 outcomes; it gave `fig2ab-rt-modulation-larger-than-vd` and `fig2ab-common-boundary` as partially reproduced where the record had reproduced, `suppfig3a-slopes-weakly-predict-rt` as reproduced where it had partially, and `suppfig3b-no-serial-autocorrelation` as partially reproduced where it had not reproduced, and the author kept all four with the disagreement recorded. The second round agreed with all 34, and nothing was proposed after it, so there was no third round. It pins version 1.0.2. The paper, Pisauro, Fouragnan, Retzler and Philiastides, "Neural correlates of evidence accumulation during value-based decisions revealed via simultaneous EEG-fMRI" (Nature Communications 8:15808), has 21 participants choose between snack items during simultaneous EEG and fMRI, and reports that centroparietal EEG follows the accumulation profile of a leaky sequential sampling model, that activity in the posterior-medial frontal cortex (pMFC) follows that EEG signal over and above stimulus, value difference and reaction time (RT), and that the pMFC is negatively coupled with the ventromedial prefrontal cortex (vmPFC) and the striatum. The claims were written from the version of record, the supplement and the Peer Review File; the paper links no code. The claims on the value task could be tested, and the two on the reward task and the two on the control EEG experiment could not. Accuracy rises and RT falls with value difference (t(20) = 15.66 and -4.29, against 15.7 and -3.95), and the model fits both (r = 0.916 and 0.951). The leaky model has the lowest BIC in every run, but the boundary and core models lie further from it than printed, and the mean parameters are partial only when slow simulated trials are dropped. The EEG follows the model in one centroparietal cluster (mean r = 0.653, against 0.68), whose nine electrodes hold only with the model's decision placed at the response; the main reading gives ten. Accumulation is slower in slow and in difficult trials, but the larger effect of RT depends on the slope window adopted, and the common boundary for easy and hard trials fails under three of the other four seeds. Steeper slopes go with higher accuracy (r = 0.489 and 0.557 in the two windows, against 0.53), but with the electrodes of the other alignment the intervals include zero. Lost trials are 2.42%, against under 1%, because 171 late responses count as lost. No cluster of the EEG regressor survives within 8 mm of the printed pMFC peak, where the largest Z is 2.08 against 3.71; a medial frontal cluster of 210 voxels (Z = 3.18) in the regions the paper's Discussion names has its nearest voxel 10.4 mm away. The other pMFC claims on the value task fail too, and where they needed a region they were tested on an 8 mm sphere at the printed peak. The coupling gives a negative cluster in vmPFC, one of seven that survive, and none in the striatum. The stimulus map matches 15 of 16 peaks; the RT map matches 19 or 20 of 25 in 2 mm voxels, weak evidence as 13.8 would match by chance, and the value difference map at most 5 of 13. Round 1 found that the electrode names had been read from the data but were called the usual order of the cap, that the box used for the striatum was too generous, and that noisy trials had been left in the EEG regressor of the fMRI models; leaving them out raised the largest Z near the pMFC peak from 1.20 to 2.08 and changed `supptable1-other-eeg-clusters` from not reproduced to partially reproduced, as the verifier had it. Round 2 found that the record did not mention the medial frontal cluster, that it claimed variants without late responses which had not been run for nine fMRI claims, and that it wrongly said the main reading decides every claim; these were corrected and the variants run. The author asked a reader no questions. FSL could not be installed, so its run and group models were rewritten and ANTs replaced FNIRT, which the author names, with the missing field maps and the unknown scaling of the EEG regressor, as the most likely ways the pMFC failure could be the attempt's own. The fMRI analyses use one seed for the model fit and at most two for the registration. An early full run failed in three cells on an empty seed region in the coupling analysis, which was fixed. The notebook ran in 44 minutes on 4 CPUs at first and 40 minutes at the end; a run in between took 62 minutes, over the 60-minute limit, and the model fit was made faster.

The BOLD file of sub-05 run 1 holds sub-04 run 1 (critical): the voxel time series correlate at a median of 0.998 over 72,579 voxels and follow the events of sub-04, but no value is bitwise equal, so checksums do not reveal it, and the first run of sub-05 is missing. Both BOLD runs of sub-14 are out of step with their events (critical): visual and motor voxels follow the stimuli when about 30 s are taken off the EEG clock, not the 25 s the files imply, and with the events as given they show almost no response. The dataset holds the value task only (major); the reward task, the control EEG experiment, the B0 maps, a participants table and the raw recordings are missing, which blocks four claims and rules out the paper's B0 unwarping. The 64 EEG channels have no names, positions or montage file (major); names for 62 were put together from the usual first 20 sites and the correlations between channels, and are not established. The dataset has 22 participants where the paper analyses 21, and neither says which one was left out (major); sub-14 was left out here, and sub-13 fits the order of Supplementary Table 2 as well. The BOLD file of sub-20 run 2 stops after 231 of 307 volumes, and 42 trials come after its end (major). In 39 of 44 BOLD files the sform code is set but the matrix is the identity, so software that reads the sform first gets a wrong geometry, while the qform worked (major); the voxels are 2.55 x 2.55 x 3 mm, where the paper gives 3 x 3 x 3 mm. The event files keep 172 responses given after the 1.25 s limit with nothing to mark them (minor). In the paper, P = 0.95 does not fit r = -0.06 for short RT trials, and Supplementary Table 1 lists a pMFC cluster for the stimulus, three clusters for the EEG regressor and no vmPFC cluster for value difference, against the text. The questions put to the paper's authors are which participant was left out; how slow simulated trials were treated; where the model's decision was placed and how error trials entered its profile; which window gave the slopes of Figure 2; how trials were combined for the correlations of slope and RT; whether late responses counted as lost; how the EEG regressor was built and scaled, whether value difference and RT were demeaned and to which voxel size the 76-voxel threshold refers; whether noisy trials were left out of that regressor; and what the coupling model held, whether its seed was deconvolved and which atlas named its clusters.

The author's points on the protocol: five seeds do not fit the time limits when each fMRI repeat takes about 20 minutes, so one seed and two variants were run; the seed rule does not mention random steps inside libraries, and the ANTs registration silently ignored the seed until this was fixed; it covers claims that depend on a blocked claim but not on one that was not reproduced, and these were tested with a substitute region as an assumption; it has no guidance for a dataset with more participants than the paper; it is unclear whether "under one reading" or "adopt a reading" applies when the open choice lies upstream; it does not say how to mark seed sensitivity when a value sits on the edge of the tolerance, and it was marked sensitive until the first revision removed the mark; a criterion with a bound and no partial outcome turns a narrow miss into not reproduced; the coupling criterion does not say how to count one cluster that covers two named regions, and it was counted once; the rule against writing files to disk conflicts with the temporary transform files of ANTs; it is unclear whether templates shipped inside packages count as `inputs`, and the MNI template was not listed; the ids of over 150 files do not fit in the notebook's header, so the first code cell prints them; and it does not say whether a final re-run may continue past the stop time, which this one did with no analysis after it.

---

The paper's behavioral and EEG findings largely held up in this data, but its main fMRI finding did not. Choices became more accurate and faster as the value difference grew, and centroparietal EEG followed the build-up predicted by a leaky accumulation model. Posterior-medial frontal activity did not follow this EEG signal at the reported location (largest Z 2.08 against 3.71), possibly because the paper does not say how the EEG regressor was scaled. Its negative coupling appeared with ventromedial prefrontal cortex but not the striatum, likely because no frontal cluster was found at that location to serve as the seed. Whether the findings extend to a reward-based task could not be tested, as those recordings are not deposited.

## End of run

14 turns, 2 minutes, $1.46 at API prices, result: success.
