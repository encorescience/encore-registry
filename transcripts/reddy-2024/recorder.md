# reddy-2024 · recorder · run 53326263097

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done; python tools/readme_row.py reddy-2024; ls -la transcripts/reddy-2024 attempts/reddy-2024* entries/reddy-2024
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfea47e-09ef-494a-81fc-e3b4b86edcaf/tool-results/b25qnfa8m.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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
cat attempts/reddy-2024-01.yaml; grep -n -B3 -A25 'ds005009' targets/dandisets.json
```

```
<persisted-output>
Output too large (128KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfea47e-09ef-494a-81fc-e3b4b86edcaf/tool-results/b0hisoyzy.txt

Preview (first 2KB):
schema_version: 3
id: reddy-2024-01
datasets:
- archive: openneuro
  id: ds005009
  version: 1.0.0
  doi: 10.18112/openneuro.ds005009.v1.0.0
  relation: primary
paper: doi:10.1093/cercor/bhae273
date: '2027-01-02'
entry: reddy-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/reddy-2024.yaml
```

```
<persisted-output>
Output too large (47.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfea47e-09ef-494a-81fc-e3b4b86edcaf/tool-results/b4m0l5sw7.txt

Preview (first 2KB):
# Claims for Reddy, Clements, Brooks & Bright (2024), Cerebral Cortex, "Simultaneous cortical,
# subcortical, and brainstem mapping of sensory activation", doi:10.1093/cercor/bhae273, with data
# in OPENNEURO:ds005009.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC11212354, JATS XML flattened to text), in
# paper/10.1093-cercor-bhae273.txt (main text, Methods, figure legends), and the supplement as a PDF
# (Supplementary Table 1, Figures 1 to 5, the tSNR methods), read in full. The main figures were not
# supplied. Figures 2 and 3 were read as images from the same PMC deposit, through Europe PMC.
# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results. The
# second reader saw Figures 2 to 4 at 800 pixels wide (PMC), and Figure 4 agrees with those claims.
#
# Code read.
# - BrightLab-ANVIL/Reddy_SensoryWholeBrain at b4f5aac35459b076f20a72baab2b8d0aebf1c84a (2024-04-15):
#   the subject-level model (x.GLM_REML_ICA.sh), 3dMEMA (x.GLM_Group_WholeBrain.sh) and randomise
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/reddy-2024 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfea47e-09ef-494a-81fc-e3b4b86edcaf/tool-results/bx79b0bfs.txt

Preview (first 2KB):
=== author-report.md
The reproduction of `reddy-2024` is finished and handed over: of 30 claims, 20 are reproduced, 7 partially, 2 not, and 1 is blocked. The final check gives 0 errors, and I committed nothing.

**The executed copy is slightly behind the source.** After the last run I corrected eight "Result" texts in the notebook. Code and outputs are unchanged, and the handover leaves those texts out. The entry's hash has changed, though, so the workflow will run the notebook again (about 47 minutes). I had no time for another run before 07:15.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| s1-contralateral | reproduced |
| s1-somatotopy | reproduced |
| s2-activation | reproduced |
| s2-somatotopy | reproduced |
| right-hand-fissure-cluster | reproduced |
| m1-contralateral | reproduced |
| m1-somatotopy | partially: the right-hand peak reading is unstable |
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfea47e-09ef-494a-81fc-e3b4b86edcaf/tool-results/b25qnfa8m.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 531 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfea47e-09ef-494a-81fc-e3b4b86edcaf/tool-results/bx79b0bfs.txt"
}
```

```
1	=== author-report.md
2	The reproduction of `reddy-2024` is finished and handed over: of 30 claims, 20 are reproduced, 7 partially, 2 not, and 1 is blocked. The final check gives 0 errors, and I committed nothing.
3	
4	**The executed copy is slightly behind the source.** After the last run I corrected eight "Result" texts in the notebook. Code and outputs are unchanged, and the handover leaves those texts out. The entry's hash has changed, though, so the workflow will run the notebook again (about 47 minutes). I had no time for another run before 07:15.
5	
6	## 1. Outcomes
7	
8	| Claim | Outcome |
9	|---|---|
10	| s1-contralateral | reproduced |
11	| s1-somatotopy | reproduced |
12	| s2-activation | reproduced |
13	| s2-somatotopy | reproduced |
14	| right-hand-fissure-cluster | reproduced |
15	| m1-contralateral | reproduced |
16	| m1-somatotopy | partially: the right-hand peak reading is unstable |
17	| thalamus-hands | reproduced |
18	| thalamus-foot-subthreshold | partially: the foot cluster passes the threshold here |
19	| thalamus-hand-medial-to-foot | reproduced |
20	| cerebellum-hands | reproduced |
[... 429 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dbfea47e-09ef-494a-81fc-e3b4b86edcaf/tool-results/b4m0l5sw7.txt"
}
```

```
1	# Claims for Reddy, Clements, Brooks & Bright (2024), Cerebral Cortex, "Simultaneous cortical,
2	# subcortical, and brainstem mapping of sensory activation", doi:10.1093/cercor/bhae273, with data
3	# in OPENNEURO:ds005009.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-21.
6	#
7	# Text read: the article as served by PubMed Central (PMC11212354, JATS XML flattened to text), in
8	# paper/10.1093-cercor-bhae273.txt (main text, Methods, figure legends), and the supplement as a PDF
9	# (Supplementary Table 1, Figures 1 to 5, the tSNR methods), read in full. The main figures were not
10	# supplied. Figures 2 and 3 were read as images from the same PMC deposit, through Europe PMC.
11	# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results. The
12	# second reader saw Figures 2 to 4 at 800 pixels wide (PMC), and Figure 4 agrees with those claims.
13	#
14	# Code read.
15	# - BrightLab-ANVIL/Reddy_SensoryWholeBrain at b4f5aac35459b076f20a72baab2b8d0aebf1c84a (2024-04-15):
16	#   the subject-level model (x.GLM_REML_ICA.sh), 3dMEMA (x.GLM_Group_WholeBrain.sh) and randomise
17	#   (x.GLM_Group_Brainstem.sh). It has no script for clustering, the paired tests, tSNR, the
18	#   regressor or the medulla mask, and no component labels.
19	# - BrightLab-ANVIL/PreProc_BRAIN at 4cbe1dc3b704b6532ba6435cc17a8406333581f0 (2025-10-08): a shared
20	#   preprocessing library. It holds no script for the tedana call or the percent signal change. Its
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && wc attempts/reddy-2024-01.yaml && python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any('ds005009' in str(v) for v in o.values() if not isinstance(v,(dict,list))) : print(p,json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds005009' in k: print(p,k,json.dumps(v,indent=1)[:3000])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+f'/{i}')
w(d)
E
```

```
1655  20617 131051 attempts/reddy-2024-01.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/reddy-2024-01.yaml",
 "limit": 420
}
```

```
1	schema_version: 3
2	id: reddy-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005009
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds005009.v1.0.0
8	  relation: primary
9	paper: doi:10.1093/cercor/bhae273
10	date: '2027-01-02'
11	entry: reddy-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E' > $TMPDIR/o.txt
import yaml
d=yaml.safe_load(open('attempts/reddy-2024-01.yaml'))
for o in d['outcomes'][7:]:
    print('##',{k:v for k,v in o.items() if k not in('notes','deviations','notebook','output')}); print(o.get('notes'))
    for x in o.get('deviations',[]):
        if not x.startswith(('The analysis starts','AFNI','O3, assumed. Each','The T1 is','M3.','The linear','3dMEMA','O4, assumed. The','O7.')): print(' -',x)
E
python - <<'E' > $TMPDIR/r.txt
import yaml
d=yaml.safe_load(open('attempts/reddy-2024-01.yaml'))
print({k:len(str(v)) for k,v in d.items()})
for k,v in d.items():
    if k not in('outcomes','inputs','provenance'): print(yaml.safe_dump({k:v},width=200,sort_keys=False,allow_unicode=True))
E
wc $TMPDIR/*.txt; head -c 29000 $TMPDIR/o.txt
```

```
75  3155 18146 /tmp/claude-1001/o.txt
  434  5276 34196 /tmp/claude-1001/r.txt
  509  8431 52342 total
## {'claim': 'thalamus-hands', 'outcome': 'reproduced', 'assumed': True}
Right hand: 368 significant voxels in the left pulvinar against 161 in the left VPL. Left hand: 254 in the right pulvinar against 206 in the right VPL. Both peaks lie in the pulvinar. All twelve cluster settings and both registration variants agree. The criterion compares counts, and the pulvinar is almost six times larger than the VPL. By share the VPL is the more active: 40% against 16% for the right hand and 54% against 12% for the left. So the activity reaches the pulvinar, but that it matches the pulvinar more closely than the VPL is only weakly supported.
 - The thalamic atlas is the copy distributed with Lead-DBS, as the files of the authors' own deposit are restricted.
## {'claim': 'thalamus-foot-subthreshold', 'outcome': 'partially_reproduced', 'assumed': True}
The second part holds: at p < 0.005 without clustering, 33% of the left VPL is active, none of the right VPL, and 0.8% of the brain. The first part does not: 80 voxels of the left thalamus belong to a cluster of 154 voxels that passes the threshold in the six functional-space settings. The effect is stronger than the paper reports. With ACF smoothness in MNI space the smallest size is 166 voxels or more under the first seed, this cluster does not pass, and the claim is reproduced. With neighbours by faces that holds under three of the five seeds.
 - The thalamic atlas is the copy distributed with Lead-DBS, as the files of the authors' own deposit are restricted.
## {'claim': 'thalamus-hand-medial-to-foot', 'outcome': 'reproduced', 'assumed': True}
In the left thalamus the hand activity is at x = -14.5 mm (center) and -14 (peak), the foot activity at -16.7 and -23. The centers differ by about 2 mm, about one acquired voxel, and the peaks by 9 mm. All twelve cluster settings and both registration variants agree. This agrees with 
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -n -A14 'ds005009' targets/*.json | head -60; ls questions/reddy* 2>&1; head -12 docs/pilot-notes/knierim-2000-02.md; cat entries/reddy-2024/README.md
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/openneuro.json:53342:   "id": "ds005009",
targets/openneuro.json-53343-   "name": "Simultaneous cortical, subcortical, and brainstem mapping of sensory activation",
targets/openneuro.json:53344:   "url": "https://openneuro.org/datasets/ds005009/versions/1.0.0",
targets/openneuro.json:53345:   "doi": "10.18112/openneuro.ds005009.v1.0.0",
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '53340,53400p' targets/openneuro.json; grep -c catalystneuro targets/*.json; head -c 17000 $TMPDIR/r.txt
```

```
},
  {
   "id": "ds005009",
   "name": "Simultaneous cortical, subcortical, and brainstem mapping of sensory activation",
   "url": "https://openneuro.org/datasets/ds005009/versions/1.0.0",
   "doi": "10.18112/openneuro.ds005009.v1.0.0",
   "published_version": "1.0.0",
   "git_commit": "d7803653c05b7a93a230d0ce78e09be5800acb63",
   "versions": 1,
   "latest": true,
   "published": "2024-04-15",
   "license": "CC0",
   "bids_version": "1.9.0-dev",
   "modalities": [
    "mri"
   ],
   "subjects": 15,
   "sessions": [],
   "tasks": [
    "left hand",
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +17001 $TMPDIR/r.txt
```

```
, 1286 (cell 15).
    response: Outcome unchanged. The conclusion, the notes and the round-1 response now give the numbers of the final run (1585, 2956, 1286).
  - claim: s1-somatotopy
    agrees: true
    outcome: reproduced
    reason: Agrees as stated.
    response: No change.
  - claim: s2-activation
    agrees: false
    reason: '"Correct only under the adopted neighbour rule." 4 of the 6 functional-space readings give reproduced. The deciding cluster has 49 voxels, and the thresholds for FWHM with faces are 51, 47,
      48, 46 and 49 by seed, so even "faces" is not stable. "Faces is the first the claims file lists" is a weak basis. "The outcome should be called unsettled, leaning towards reproduced." "Groups of at
      most 32 voxels" is wrong, as the largest has 49.'
    response: The verifier did not count this claim among those it agrees with, and its word, unsettled, is not one of the outcomes the record can hold, so none is given for it here. The outcome stays partially
      reproduced, as no outcome changes in this round, and the conclusion, the summary and the README now call it unsettled, leaning towards reproduced. The size of 49 voxels and the seeds under which it
      passes are given. The basis for faces is replaced. The help text of 3dClusterize says that faces is the default in many AFNI programs and its examples use it, but AFNI's graphical interface starts
      with faces or edges. This gives faces some support and does not settle it, so no change is proposed. Close views of S2 are added.
  - claim: s2-somatotopy
    agrees: true
    outcome: reproduced
    reason: Agrees as stated. The foot cluster has 135 voxels, not 138 (cell 24).
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml
def f(o):
    if isinstance(o,list):
        for v in o: yield from f(v)
    elif isinstance(o,dict):
        if o.get('id')=='ds005009': yield o
        for v in o.values(): yield from f(v)
for o in f(json.load(open('targets/openneuro.json'))): print({k:v for k,v in o.items() if k!='layout'})
print(list(f(json.load(open('targets/dandisets.json')))))
d=yaml.safe_load(open('attempts/reddy-2024-01.yaml'))
print([o['claim'] for o in d['outcomes'] if not o.get('assumed')],[o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')])
E
cat > docs/pilot-notes/reddy-2024-01.md <<'E'
# reddy-2024, Reddy et al. 2024

Eighteen claims reproduced on the dataset, nine partially and two not
reproduced, and one blocked for missing data. Twenty-seven outcomes rest on an
assumption, most of them on how the two runs of a stimulus are brought into one
space and on the cluster settings, which the paper does not give. The first
verification round agreed with 29 of the 30 outcomes and gave
`whole-brain-medulla-hands` as reproduced where the record had partially
reproduced; the author kept it, on new grounds. The second round agreed with 29
and called `s2-activation` unsettled, leaning towards reproduced, where the
record has partially reproduced; the author kept the outcome and took the
wording. Nothing was proposed after it, so there was no third round. It pins
version 1.0.0. The paper, Reddy, Clements, Brooks and Bright, "Simultaneous
cortical, subcortical, and brainstem mapping of sensory activation" (Cerebral
Cortex, doi:10.1093/cercor/bhae273), records multi-echo fMRI in 15 adults while
the right hand, the left hand or the right foot is brushed, 10 per stimulus, and
reports activity in the contralateral S1, M1, S2, thalamus and putamen, in the
ipsilateral cerebellum, and in the ipsilateral medulla at the cuneate and
gracile nuclei. The claims were written from the full text, the supplement and
the authors' code, with Figure 4 seen only at low resolution. Every claim could
be tested but `brainstem-nuclei`, as the dataset has no borders of the nuclei,
the atlas of Adil et al. (2021) is served only to registered users and Paxinos
et al. (2012) is a printed book. AFNI and FSL could not be installed, so their
methods were rewritten in Python and not compared with the programs' own output.
Contralateral S1 and M1 are active for all three stimuli under every setting,
with the foot center 7.5 mm from the midline in S1 and the hand center 45 mm,
and so are the cerebellar lobules the paper names on the side of the stimulus.
The outcomes of eight claims change when the smoothness of the residuals is
measured in MNI space and not in functional space, as the smallest significant
cluster goes from 51 to 57 voxels to 139 to 200. `s2-activation` is partial
because a right-hand cluster of 49 voxels in right S2 falls short of 56, and it
passes when voxels may touch by edges or corners. `right-hand-fissure-cluster`
is met through the precentral gyrus alone, so activity in the foot part of S1 is
not shown. `thalamus-foot-subthreshold` is partial because the foot cluster (154
voxels) passes the threshold the paper says it missed, and `insula-foot-only`
because the right hand is active there too. In the medulla the hands are 90% and
91% on the side of the stimulus, but only 39% of the 49 foot voxels are on the
right; 30 lie left of the midline toward the front, which cannot be the right
gracile nucleus, and 19 on the right at the back, where it is expected.
`cerebellum-right-hand-contralateral` is not reproduced, with no group above 16
voxels before clustering, though 26% of the region by the maximum-probability
labels was not tested. `whole-brain-no-foot-brainstem` is not reproduced because
289 significant voxels lie in the brainstem region, all but one from a cluster
centered in the cerebellum; 22 of them carry no cerebellar label in the
maximum-probability map, and 273 carry none at 50%. tSNR rises from 61 to 89 to
114 in the brain and from 33 to 53 to 71 in the brainstem, and the degrees of
freedom (213, median 181) fit the deposited component labels being the paper's
own. Round 1 found that the field map unwarping the paper uses in registration
had been left out without saying so; adding it changed `s2-activation` and
`brainstem-clusters-distinct` from reproduced to partially reproduced, and both
are still reproduced without it. Round 2 found that the conclusions had been
written from another execution than the one in the notebook, with several wrong
statements; they were rewritten from the final run, and as the likely cause was
that numerical libraries choose their instructions by the processor, the
instruction set is now fixed. The author asked a reader no questions. An endless
loop in the model fitting hung one command for an hour, and `antspyx` ignored
its seed, so the first runs were not repeatable; both were fixed. The notebook
ran in 47 minutes at first and 57 at the end, with one registration seed to stay
within the time limit.

The distortion correction of the deposited combined series appears to be applied
in the wrong direction (major): the series match images corrected in fugue's
default direction in 60 of 60 scans, while in 30 of 30 sessions the T1 image
supports the other direction and fits better with no correction than with the
deposited one. The 99th percentile of the shift in the brain is about 3 voxels
(5 mm), unwarping during registration removes only part of it, and in the
medulla it changes which voxels are significant. The combined series of the two
runs of a stimulus are stored in different spaces, which nothing in the dataset
says (major): in sub-01 to sub-10 their mean images correlate at 0.06 to 0.71,
and at 0.85 to 0.93 once registered, and the transforms are not deposited. The
other findings on the data are minor. The README does not describe the
derivatives, such as the 10 volumes removed from the combined series and not
from the raw event times, or the columns of the component tables, and the motion
parameters and T2* maps are not deposited. In three of 60 scans (sub-08 right
foot run 1, sub-10 right hand run 2, sub-15 right foot run 2) the response does
not follow the stored block times, and a shift of -8, -10 or +14 s fits better,
which may be a wrong clock or a weak response. In the paper's code, the group
scripts build file names from `sub_ID`, which they never set, so they do not run
as published, and the preprocessing library runs fugue without a direction, so
its default applies, which is not that of the scans' metadata. In the paper, the
Results put foot activity in the thalamus medial to hand activity, while the
Discussion and Figure 3 show the opposite, which the maps made here agree with.
The questions put to the paper's authors are which cluster settings were used
and on what the smoothness was measured, how the two runs were brought into one
space, which threshold the cerebellar lobules had, how the borders of the
medullary nuclei were placed and whether the labels can be shared, which regions
are the "relevant regions" for the echo time, whether foot activity in the
thalamus is medial or lateral to hand activity, and on which side of the midline
the foot cluster of Figure 4 lies.

The author's points on the protocol: the five-seed rule does not fit a 47-minute
pipeline, and five seeds were run for the cluster simulation only; there is no
rule for outcomes that change between full runs, as `seed_sensitive` covers only
the five seeds; any edit to the notebook's text changes the hash and calls for a
full rerun; it does not say whose seed to use when one simulation serves many
claims, and that of `s1-contralateral` was taken; AFNI and FSL cannot be
installed from a Python lock file, and rewriting their methods was recorded as a
deviation; the claims file does not say in which space smoothness is measured,
and the functional-space readings were taken as deciding; a wrong correction in
derived data falls between critical and major, and major was chosen; no
`blocked_by` value fits a missing outside atlas exactly, and `data_missing` was
used; and the criterion for foot activity in the brainstem says both that any
voxel decides and that cerebellar clusters are reported apart, and any voxel was
let decide with those clusters reported separately.
E
cat > summaries/reddy-2024-01.md <<'E'
Most of the cortical and subcortical map held up in this data: brushing either hand or the right foot activated the opposite S1, M1 and putamen, and the expected cerebellar lobules on the same side. In the medulla, hand activity lay mostly on the stimulated side as reported, but most foot activity lay left of the midline, not on the right. Whether it falls in the cuneate and gracile nuclei could not be tested, as no atlas of them could be obtained. The reported absence of foot activity in the brainstem at whole-brain level did not reproduce, because a cluster centered in the cerebellum reached into it. Several outcomes, including S2 activity on both sides for the right hand, depend on cluster settings the paper does not give.
E
wc -w summaries/reddy-2024-01.md docs/pilot-notes/reddy-2024-01.md; awk 'length>80' docs/pilot-notes/reddy-2024-01.md; grep -nE '—|rather|\*\*' docs/pilot-notes/reddy-2024-01.md summaries/reddy-2024-01.md; git status --short
```

```
{'id': 'ds005009', 'name': 'Simultaneous cortical, subcortical, and brainstem mapping of sensory activation', 'url': 'https://openneuro.org/datasets/ds005009/versions/1.0.0', 'doi': '10.18112/openneuro.ds005009.v1.0.0', 'published_version': '1.0.0', 'git_commit': 'd7803653c05b7a93a230d0ce78e09be5800acb63', 'versions': 1, 'latest': True, 'published': '2024-04-15', 'license': 'CC0', 'bids_version': '1.9.0-dev', 'modalities': ['mri'], 'subjects': 15, 'sessions': [], 'tasks': ['left hand', 'right hand', 'right foot'], 'asset_count': 1119, 'size_gb': 37.3499, 'snapshot_size_gb': 31.1446, 'data_standards': ['BIDS', 'NIfTI'], 'validation': {'errors': 0, 'warnings': 8033, 'codes': ['GZIP_HEADER_FILENAME', 'GZIP_HEADER_MTIME', 'JSON_KEY_RECOMMENDED', 'SIDECAR_KEY_RECOMMENDED', 'UNKNOWN_BIDS_VERSION']}, 'events': 3, 'derivatives': ['ica_components', 'manual_ica', 'medulla_mask', 'optimally_combined'], 'files': [{'path': 'CHANGES', 'size': 36, 'id': '24758be87635e43b20aa564f419f9b5e3a0651ca', 'git_sha1': '24758be87635e43b20aa564f419f9b5e3a0651ca'}, {'path': 'dataset_description.json', 'size': 833, 'id': 'afdf4d6c00d82636e321006e7d881b568c1f55aa', 'git_sha1': 'afdf4d6c00d82636e321006e7d881b568c1f55aa'}, {'path': 'README.md', 'size': 341, 'id': 'bd3430893ce4b6f1be7dee089b21975ccc2404f0', 'git_sha1': 'bd3430893ce4b6f1be7dee089b21975ccc2404f0'}, {'path': 'participants.json', 'size': 247, 'id': '7346eb4dd0eb746e68744fa5fde6ceaf442c85eb', 'git_sha1': '7346eb4dd0eb746e68744fa5fde6ceaf442c85eb'}, {'path': 'participants.tsv', 'size': 217, 'id': '5cb6b380ca04b96b9832b62d672c96f0df42c593', 'git_sha1': '5cb6b380ca04b96b9832b62d672c96f0df42c593'}, {'path': 'task-lefthand_events.tsv', 'size': 191, 'id': '05aefb93ba7bc40730a16a2ce431b17d1df88fb4', 'git_sha1': '05aefb93ba7bc40730a16a2ce431b17d1df88fb4'}, {'path': 'task-rightfoot_events.tsv', 'size': 191, 'id': '05aefb93ba7bc40730a16a2ce431b17d1df88fb4', 'git_sha1': '05aefb93ba7bc40730a16a2ce431b17d1df88fb4'}, {'path': 'task-righthand_events.t
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re,textwrap
p='docs/pilot-notes/reddy-2024-01.md'
head,*paras=open(p).read().strip().split('\n\n')
paras=[' '.join(x.split('\n')) for x in paras]
def r(a,b):
    global paras
    assert sum(x.count(a) for x in paras)==1,a
    paras=[x.replace(a,b) for x in paras]
r("as the smallest significant cluster goes from 51 to 57 voxels to 139 to 200.","where the smallest significant cluster is 139 to 200 voxels (ACF) or 75 to 85 (FWHM), against 56 in the adopted setting.")
r("because a right-hand cluster of 49 voxels in right S2 falls short of 56,","because a right-hand cluster of 49 voxels, 29 of them in right S2, falls short of 56,")
r("with Figure 4 seen only at low resolution","with Figure 4 seen only as a thumbnail")
r("though 26% of the region by the maximum-probability labels was not tested","though only 74% of the region by the maximum-probability labels was tested")
open(p,'w').write('\n\n'.join([head]+[textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in paras])+'\n')
open('summaries/reddy-2024-01.md','w').write("Most of the cortical and subcortical map held up in this data: brushing either hand or the right foot activated the opposite S1, M1 and putamen, and the expected cerebellar lobules on the same side. In the medulla, hand activity lay mostly on the stimulated side as reported, but most foot activity did not. Whether it falls in the cuneate and gracile nuclei could not be tested, as no atlas of them could be obtained. The reported absence of foot activity in the brainstem at whole-brain level did not reproduce, because a cluster centered in the cerebellum reached into it. Several outcomes, including two-sided S2 activity for the right hand, depend on cluster settings the paper does not give.\n")
E
python $TMPDIR/fix.py; wc -w summaries/reddy-2024-01.md; grep -niE '—|rather|\*\*' docs/pilot-notes/reddy-2024-01.md summaries/reddy-2024-01.md; git status --short docs summaries attempts claims entries; cat docs/pilot-notes/reddy-2024-01.md summaries/reddy-2024-01.md
```

```
119 summaries/reddy-2024-01.md
?? docs/pilot-notes/reddy-2024-01.md
?? summaries/reddy-2024-01.md
# reddy-2024, Reddy et al. 2024

Eighteen claims reproduced on the dataset, nine partially and two not
reproduced, and one blocked for missing data. Twenty-seven outcomes rest on an
assumption, most of them on how the two runs of a stimulus are brought into one
space and on the cluster settings, which the paper does not give. The first
verification round agreed with 29 of the 30 outcomes and gave
`whole-brain-medulla-hands` as reproduced where the record had partially
reproduced; the author kept it, on new grounds. The second round agreed with 29
and called `s2-activation` unsettled, leaning towards reproduced, where the
record has partially reproduced; the author kept the outcome and took the
wording. Nothing was proposed after it, so there was no third round. It pins
version 1.0.0. The paper, Reddy, Clements, Brooks and Bright, "Simultaneous
cortical, subcortical, and brainstem mapping of sensory activation" (Cerebral
Cortex, doi:10.1093/cercor/bhae273), records multi-echo fMRI in 15 adults while
the right hand, the left hand or the right foot is brushed, 10 per stimulus,
and reports activity in the contralateral S1, M1, S2, thalamus and putamen, in
[... 91 more lines not kept]
```

**Agent**

I wrote `docs/pilot-notes/reddy-2024-01.md` and `summaries/reddy-2024-01.md` (119 words). I changed no other file and committed nothing.

- **Dataset entry:** `ds005009` is not in `targets/dandisets.json`. I used its entry in `targets/openneuro.json`, where `catalystneuro` is empty, so the notes do not open with the conversion sentence.
- **Outcome counts:** the notes give the final counts from `tools/readme_row.py`, which are 18 reproduced, 9 partial, 2 not reproduced and 1 blocked. The author's first report had 20, 7, 2 and 1, before the round 1 revision.

## Notes

# reddy-2024, Reddy et al. 2024

Eighteen claims reproduced on the dataset, nine partially and two not reproduced, and one blocked for missing data. Twenty-seven outcomes rest on an assumption, most of them on how the two runs of a stimulus are brought into one space and on the cluster settings, which the paper does not give. The first verification round agreed with 29 of the 30 outcomes and gave `whole-brain-medulla-hands` as reproduced where the record had partially reproduced; the author kept it, on new grounds. The second round agreed with 29 and called `s2-activation` unsettled, leaning towards reproduced, where the record has partially reproduced; the author kept the outcome and took the wording. Nothing was proposed after it, so there was no third round. It pins version 1.0.0. The paper, Reddy, Clements, Brooks and Bright, "Simultaneous cortical, subcortical, and brainstem mapping of sensory activation" (Cerebral Cortex, doi:10.1093/cercor/bhae273), records multi-echo fMRI in 15 adults while the right hand, the left hand or the right foot is brushed, 10 per stimulus, and reports activity in the contralateral S1, M1, S2, thalamus and putamen, in the ipsilateral cerebellum, and in the ipsilateral medulla at the cuneate and gracile nuclei. The claims were written from the full text, the supplement and the authors' code, with Figure 4 seen only as a thumbnail. Every claim could be tested but `brainstem-nuclei`, as the dataset has no borders of the nuclei, the atlas of Adil et al. (2021) is served only to registered users and Paxinos et al. (2012) is a printed book. AFNI and FSL could not be installed, so their methods were rewritten in Python and not compared with the programs' own output. Contralateral S1 and M1 are active for all three stimuli under every setting, with the foot center 7.5 mm from the midline in S1 and the hand center 45 mm, and so are the cerebellar lobules the paper names on the side of the stimulus. The outcomes of eight claims change when the smoothness of the residuals is measured in MNI space and not in functional space, where the smallest significant cluster is 139 to 200 voxels (ACF) or 75 to 85 (FWHM), against 56 in the adopted setting. `s2-activation` is partial because a right-hand cluster of 49 voxels, 29 of them in right S2, falls short of 56, and it passes when voxels may touch by edges or corners. `right-hand-fissure-cluster` is met through the precentral gyrus alone, so activity in the foot part of S1 is not shown. `thalamus-foot-subthreshold` is partial because the foot cluster (154 voxels) passes the threshold the paper says it missed, and `insula-foot-only` because the right hand is active there too. In the medulla the hands are 90% and 91% on the side of the stimulus, but only 39% of the 49 foot voxels are on the right; 30 lie left of the midline toward the front, which cannot be the right gracile nucleus, and 19 on the right at the back, where it is expected. `cerebellum-right-hand-contralateral` is not reproduced, with no group above 16 voxels before clustering, though only 74% of the region by the maximum-probability labels was tested. `whole-brain-no-foot-brainstem` is not reproduced because 289 significant voxels lie in the brainstem region, all but one from a cluster centered in the cerebellum; 22 of them carry no cerebellar label in the maximum-probability map, and 273 carry none at 50%. tSNR rises from 61 to 89 to 114 in the brain and from 33 to 53 to 71 in the brainstem, and the degrees of freedom (213, median 181) fit the deposited component labels being the paper's own. Round 1 found that the field map unwarping the paper uses in registration had been left out without saying so; adding it changed `s2-activation` and `brainstem-clusters-distinct` from reproduced to partially reproduced, and both are still reproduced without it. Round 2 found that the conclusions had been written from another execution than the one in the notebook, with several wrong statements; they were rewritten from the final run, and as the likely cause was that numerical libraries choose their instructions by the processor, the instruction set is now fixed. The author asked a reader no questions. An endless loop in the model fitting hung one command for an hour, and `antspyx` ignored its seed, so the first runs were not repeatable; both were fixed. The notebook ran in 47 minutes at first and 57 at the end, with one registration seed to stay within the time limit.

The distortion correction of the deposited combined series appears to be applied in the wrong direction (major): the series match images corrected in fugue's default direction in 60 of 60 scans, while in 30 of 30 sessions the T1 image supports the other direction and fits better with no correction than with the deposited one. The 99th percentile of the shift in the brain is about 3 voxels (5 mm), unwarping during registration removes only part of it, and in the medulla it changes which voxels are significant. The combined series of the two runs of a stimulus are stored in different spaces, which nothing in the dataset says (major): in sub-01 to sub-10 their mean images correlate at 0.06 to 0.71, and at 0.85 to 0.93 once registered, and the transforms are not deposited. The other findings on the data are minor. The README does not describe the derivatives, such as the 10 volumes removed from the combined series and not from the raw event times, or the columns of the component tables, and the motion parameters and T2* maps are not deposited. In three of 60 scans (sub-08 right foot run 1, sub-10 right hand run 2, sub-15 right foot run 2) the response does not follow the stored block times, and a shift of -8, -10 or +14 s fits better, which may be a wrong clock or a weak response. In the paper's code, the group scripts build file names from `sub_ID`, which they never set, so they do not run as published, and the preprocessing library runs fugue without a direction, so its default applies, which is not that of the scans' metadata. In the paper, the Results put foot activity in the thalamus medial to hand activity, while the Discussion and Figure 3 show the opposite, which the maps made here agree with. The questions put to the paper's authors are which cluster settings were used and on what the smoothness was measured, how the two runs were brought into one space, which threshold the cerebellar lobules had, how the borders of the medullary nuclei were placed and whether the labels can be shared, which regions are the "relevant regions" for the echo time, whether foot activity in the thalamus is medial or lateral to hand activity, and on which side of the midline the foot cluster of Figure 4 lies.

The author's points on the protocol: the five-seed rule does not fit a 47-minute pipeline, and five seeds were run for the cluster simulation only; there is no rule for outcomes that change between full runs, as `seed_sensitive` covers only the five seeds; any edit to the notebook's text changes the hash and calls for a full rerun; it does not say whose seed to use when one simulation serves many claims, and that of `s1-contralateral` was taken; AFNI and FSL cannot be installed from a Python lock file, and rewriting their methods was recorded as a deviation; the claims file does not say in which space smoothness is measured, and the functional-space readings were taken as deciding; a wrong correction in derived data falls between critical and major, and major was chosen; no `blocked_by` value fits a missing outside atlas exactly, and `data_missing` was used; and the criterion for foot activity in the brainstem says both that any voxel decides and that cerebellar clusters are reported apart, and any voxel was let decide with those clusters reported separately.

## Summary

Most of the cortical and subcortical map held up in this data: brushing either hand or the right foot activated the opposite S1, M1 and putamen, and the expected cerebellar lobules on the same side. In the medulla, hand activity lay mostly on the stimulated side as reported, but most foot activity did not. Whether it falls in the cuneate and gracile nuclei could not be tested, as no atlas of them could be obtained. The reported absence of foot activity in the brainstem at whole-brain level did not reproduce, because a cluster centered in the cerebellum reached into it. Several outcomes, including two-sided S2 activity for the right hand, depend on cluster settings the paper does not give.

## End of run

16 turns, 2 minutes, $1.25 at API prices, result: success.
