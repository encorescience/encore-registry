# park-2022 · recorder · run 53247982151

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md | head -5; python tools/readme_row.py park-2022; ls transcripts/park-2022 summaries entries/park-2022; wc transcripts/park-2022/*.md attempts/park-2022-01.yaml claims/park-2022.yaml; grep -n -A25 -B5 ds004228 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/park-2022-01.yaml
```

**Agent calls Bash**

```bash
cat claims/park-2022.yaml
```

```
<persisted-output>
Output too large (53.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58f63ed8-b324-4384-b51d-4b4dbe4e3566/tool-results/bmgs1kpet.txt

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

```
<persisted-output>
Output too large (55.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58f63ed8-b324-4384-b51d-4b4dbe4e3566/tool-results/br29f1d1d.txt

Preview (first 2KB):
# Claims for Park et al. (2022), Developmental Cognitive Neuroscience, "Early stressful experiences are
# associated with reduced neural responses to naturalistic emotional and social content in children",
# whose data are in OpenNeuro ds004228.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC9493069, JATS flattened to text), in full, with
# Methods, Table 1 and all legends. It cites no supplement, and its JATS lists none. No PDF or figure
# image was supplied, so what only the images show (the component correlations of Figure 2, the event
# times of Figure 3, the maps of Figures 4 to 6) is not recorded here.
# Code: the paper links none, so no detail could be settled from code.
# The contents of the dataset's files were not looked at. The registry's index entry for the dataset
# (targets/openneuro.json) was displayed while looking up its title. It lists file names and sizes, the
# number of subjects (70) and the task name. No claim or criterion uses it.
#
# DATA THE PAPER USED. 70 typically developing children aged 4 to 11 (82 scanned, 12 excluded), pooled
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (104.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58f63ed8-b324-4384-b51d-4b4dbe4e3566/tool-results/bukihtp8r.txt

Preview (first 2KB):
schema_version: 3
id: park-2022-01
datasets:
- archive: openneuro
  id: ds004228
  version: 1.0.1
  doi: 10.18112/openneuro.ds004228.v1.0.1
  relation: primary
paper: doi:10.1016/j.dcn.2022.101152
date: 2027-01-01
entry: park-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/park-2022/author-report.md; for f in transcripts/park-2022/*-report.md; do [ $f = transcripts/park-2022/author-report.md ] || { echo "=== $f"; cat $f; }; done
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58f63ed8-b324-4384-b51d-4b4dbe4e3566/tool-results/b1u28cfbs.txt

Preview (first 2KB):
The attempt is finished: of 34 claims, 28 reproduced, 5 did not, and 1 is blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is written. Nothing was committed.

**The executed copy is out of step with the record.** The final run is the first with working random seeds, and it changed two outcomes:

| Claim | Before | Final run |
|---|---|---|
| `ses-no-other-effects` | reproduced | not reproduced |
| `vta-cerebellum-robust-to-outliers` | partially reproduced | reproduced |

- I corrected the record, the README and the notebook text. The code cells are unchanged.
- A rerun takes 49 min and would have passed the 17:32 stop. `executed/park-2022/` therefore still shows the old conclusions in its text, although its numbers are right.
- The handover strips conclusions and is not affected. The next CI run will have to execute the notebook again.

## 1. Outcomes

"A" marks an outcome that rests on an assumption.
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58f63ed8-b324-4384-b51d-4b4dbe4e3566/tool-results/b1u28cfbs.txt",
 "allow_large": true
}
```

```
1	The attempt is finished: of 34 claims, 28 reproduced, 5 did not, and 1 is blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is written. Nothing was committed.
2	
3	**The executed copy is out of step with the record.** The final run is the first with working random seeds, and it changed two outcomes:
4	
5	| Claim | Before | Final run |
6	|---|---|---|
7	| `ses-no-other-effects` | reproduced | not reproduced |
8	| `vta-cerebellum-robust-to-outliers` | partially reproduced | reproduced |
9	
10	- I corrected the record, the README and the notebook text. The code cells are unchanged.
11	- A rerun takes 49 min and would have passed the 17:32 stop. `executed/park-2022/` therefore still shows the old conclusions in its text, although its numbers are right.
12	- The handover strips conclusions and is not affected. The next CI run will have to execute the notebook again.
13	
14	## 1. Outcomes
15	
16	"A" marks an outcome that rests on an assumption.
17	
18	| Claim | Outcome |
19	|---|---|
20	| `sample-demographics` | reproduced |
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58f63ed8-b324-4384-b51d-4b4dbe4e3566/tool-results/bmgs1kpet.txt",
 "allow_large": true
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
[... 1410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/park-2022-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: park-2022-01
3	datasets:
4	- archive: openneuro
5	  id: ds004228
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds004228.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.dcn.2022.101152
10	date: 2027-01-01
11	entry: park-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1509 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/park-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Park et al. (2022), Developmental Cognitive Neuroscience, "Early stressful experiences are
2	# associated with reduced neural responses to naturalistic emotional and social content in children",
3	# whose data are in OpenNeuro ds004228.
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the article as served by PubMed Central (PMC9493069, JATS flattened to text), in full, with
8	# Methods, Table 1 and all legends. It cites no supplement, and its JATS lists none. No PDF or figure
9	# image was supplied, so what only the images show (the component correlations of Figure 2, the event
10	# times of Figure 3, the maps of Figures 4 to 6) is not recorded here.
11	# Code: the paper links none, so no detail could be settled from code.
12	# The contents of the dataset's files were not looked at. The registry's index entry for the dataset
13	# (targets/openneuro.json) was displayed while looking up its title. It lists file names and sizes, the
14	# number of subjects (70) and the task name. No claim or criterion uses it.
15	#
16	# DATA THE PAPER USED. 70 typically developing children aged 4 to 11 (82 scanned, 12 excluded), pooled
17	# from two studies, called "dataset" in the models. The 40 children of the ASD study's typically
18	# developing group saw the movie without audio. One T1w scan (1 mm) and one BOLD run (Siemens Prisma 3T,
19	# TR 2 s, 2 mm, 75 slices, multiband 3, 150 volumes, 5 dummy scans) during Pixar's 5-minute film "Piper".
20	# - Age, gender, race, ethnicity; parental education in years (n = 70) and family income (n = 63).
[... 952 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rn -A12 -B3 "ds004228" targets | cut -c1-600 | head -60; grep -c "assumed: true" attempts/park-2022-01.yaml; grep -c "seed_sensitive: true" attempts/park-2022-01.yaml; cat summaries/README.md; for f in aerts-2018 emmorey-2025 wang-2020 park-2019; do echo; echo "- $f"; cat summaries/$f-01.md; done; grep -ln "openneuro\|OpenNeuro" docs/pilot-notes/*.md | head -5; cat docs/pilot-notes/knierim-2000-02.md | head -3; git status --short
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
targets/openneuro.json-48223-   "catalystneuro": []
targets/openneuro.json-48224-  },
targets/openneuro.json-48225-  {
targets/openneuro.json:48226:   "id": "ds004228",
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
E
grep -n "Title\|title:" -m3 entries/park-2022/entry.yaml; grep -n "catalystneuro" -r tools docs/agents docs/protocol.md | head
```

```
<class 'dict'> ['schema_version', 'generated', 'source']
4:title: Early experiences and children's brain responses to a movie (Park et al. 2022)
14:  title: Reproducing Park et al. (2022) from OpenNeuro ds004228
17:  title: The whole-brain claims of Park et al. (2022) under two more seeds of the registrations
grep: tools/__pycache__/agent_run.cpython-313.pyc: binary file matches
tools/build_ebrains_targets.py:303:        "catalystneuro": [],
tools/build_sparc_targets.py:187:        "catalystneuro": [],
tools/agent_run.py:133:# The organizations whose copies of the registry are CatalystNeuro's own: encorescience, and catalystneuro, where the
tools/agent_run.py:135:CENTRAL_OWNERS = ("encorescience", "catalystneuro")
tools/build_figshare_targets.py:105:        "catalystneuro": [],
tools/build_site.py:76:CN_URL = "https://www.catalystneuro.com"
tools/build_site.py:231:CENTRAL_OWNERS = ("catalystneuro", "encorescience")
tools/build_site.py:515:            "catalystneuro": t.get("catalystneuro") or [],
tools/build_site.py:541:                "catalystneuro": [],
tools/build_site.py:1255:            "converted": "catalystneuro" if t["catalystneuro"] else "other",
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for v in d.values():
  if isinstance(v,list):
    for t in v:
      if isinstance(t,dict) and t.get('id')=='ds004228': print(t.get('catalystneuro'), t.get('papers') or t)
print('ds004228' in open('targets/dandisets.json').read())
E
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/park-2022-01.yaml'))
print([o['claim'] for o in d['outcomes'] if o.get('assumed')],[len(d['findings'])])
E
```

```
[] [{'doi': '10.1016/j.dcn.2022.101152', 'title': 'Early stressful experiences are associated with reduced neural responses to naturalistic emotional and social content in children', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '36137356', 'pmcid': 'PMC9493069'}]
False
['motion-summary', 'motion-age-ses', 'fig4a-positive-affect-average', 'fig4b-negative-affect-average', 'fig4c-interaction-average', 'no-age-gender-stress-effects', 'ses-no-other-effects', 'fig6b-negative-parenting-cerebellum', 'whole-brain-cluster-values', 'positive-parenting-no-effects', 'vta-cerebellum-robust-to-outliers', 'fig7a-amygdala-above-baseline-positive', 'fig7a-amygdala-below-baseline', 'fig7a-amygdala-positive-greater', 'amygdala-positive-stress-marginal', 'fig7b-amygdala-negative-parenting', 'amygdala-interaction-stress', 'amygdala-interaction-stress-not-robust'] [12]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/park-2022-01.md <<'E'
# park-2022, Park et al. 2022

Twenty-seven claims reproduced on the dataset, one partially and five not
reproduced, and one is blocked for missing data. Eighteen outcomes rest on an
assumption, mostly that the authors' own values deposited per child decide or
that the event regressor is read at the volume times and not filtered, and two
are marked seed sensitive. The first verification round agreed with 31 of the
34 outcomes and gave `fig3-event-regressors` as not reproduced and
`vta-cerebellum-robust-to-outliers` as partially reproduced where the record
had both reproduced, and `ses-no-other-effects` as reproduced where the record
had not reproduced; the author took all three. The second round agreed with all
34 and nothing was proposed after it, so there was no third round. It pins
version 1.0.1. The paper, "Early stressful experiences are associated with
reduced neural responses to naturalistic emotional and social content in
children" (Developmental Cognitive Neuroscience, 2022,
doi:10.1016/j.dcn.2022.101152), scans 70 children aged 4 to 11 while they watch
the film "Piper", and relates their responses to positive affect, negative
affect and parent-child interaction events to socioeconomic status (SES),
stressful life events and, in 30 of them, observed parenting. The claims were
written from the full text, without the figure images, and the paper links no
code. Every claim could be tested but `interrater-reliability`, which needs the
ratings of each coding pair. The whole-brain claims were tested from the raw
images with substitutes for FSL, FreeSurfer and Nipy and with FSL's MNI152
template in place of the OASIS-30 one, so their failures may come from the
substitutes and not from the paper. The sample, parenting and SES claims
reproduce, and so do the three group average maps, under a lenient rule by
which one significant voxel makes a region present. None of the three clusters
of Figures 5 and 6 is found: the largest |z| near the printed peaks is 3.30 for
SES in the medial orbitofrontal cortex (OFC), 2.60 for negative parenting in
the ventral tegmental area (VTA) and 3.53 in the left cerebellum, against 4.23,
5.32 and 4.25, and no seed of five gives a cluster. The authors' own values do
show the effects (t(64) = 4.76 for the OFC and t(25) = -7.74 for the VTA). With
the event regressor high-pass filtered, which the paper leaves open, the
cerebellar cluster appears almost as printed, 170 voxels with |z| 4.02 against
183 and 4.25, but under two of five seeds only. Without the three outlying
parents the cerebellum holds (p = 0.040) and the VTA does not (p = 0.20). The
absences are fragile: higher SES goes with more activity during negative affect
events in a cluster of 203 to 213 voxels, where about 157 are needed, once the
regressor is read 1 s later, and single seeds give clusters for age, stressful
life events and positive parenting at volume times. The 11 amygdala claims
reproduce on the authors' deposited values, which tests their final statistics
and not their imaging; computed from the raw images at volume times, the link
with negative parenting has p = 0.071 to 0.134 (p = 0.009 on the deposited
values), and no reading supports the link of stressful life events with
activity during interaction events. `fig3-event-regressors` fails by one
second. Round 1 found that effects had been judged with the regressor read 1 s
later and absences at the volume times, which favoured agreement with the paper
in three claims, and that the text described another execution; in reply the
volume times decide every whole-brain claim, and the processor setting was
fixed, as the same seed had given other maps on another processor. Round 2
found sentences the outputs did not support and three outcomes that lacked the
mark of an assumption, which were corrected, and that three seeds had been run
where five were asked for; the other two were added in `seeds_2.ipynb`. The
author asked a reader no questions. In the first session ANTsPy silently
ignored its seed argument, so the first two full runs were unseeded, Nipy's
realignment took 15 to 19 min per scan and was replaced, and so was a first
registration that was 20 mm off in sub-15. The notebook ran in 2930 s at first;
at the end the three notebooks took 41, 57 and 54 min and passed in two parts,
each from a clean environment, as all three in one command exceed the
session's limit of two hours.

All findings on the data are minor. Nine columns of
`phenotype/questionnaires.tsv` have no entry in `questionnaires.json`, and six
of them hold the authors' imaging results per child, with nothing saying what
they measure, from which region or in which unit; their names and the printed
statistics, which they give, identify them. Three further entries describe
columns under other names. The finding was rated major and lowered to minor
after round 2. The parenting ratings by coding pair and task are not in the
dataset, and neither are the group maps, so the whole-brain results can be
tested only by preprocessing the raw images. The runs of sub-39, sub-60 and
sub-61 show no correlation with the other children's time courses (at most
0.05, where the mean is 0.29), so that these children watched the movie in step
with the others could not be established; all three moved more than most. The
T1w images of the 40 children of dataset 2 come from another sequence (0.8 mm,
TR 2.4 s) than the one the paper describes for all children (1 mm, TR 2.53 s).
The BOLD sidecars of the same 40 children carry the protocol name
BOLD_resting1, though the runs follow the movie. In `questionnaires.json` both
levels of `hispanic` are labelled Hispanic/Latino, the levels of `dataset` do
not match the column, and nothing says which dataset saw the movie without
audio; by its size it is dataset 2. The seven parent-child interaction events
sum to 90 s where the paper gives 91 s, and the file does not show which event
is short. In the paper, the amygdala comparisons printed as t(68) = 3.73 and
4.01 are those of unpaired tests with 138 degrees of freedom, where paired
tests give t(69) = 3.64 and 3.36; the race tests printed as F(3, 26) match five
groups, which is F(4, 25); and the values extracted for the test without
outlying parents are called parameter estimates in the Results, while the
deposited columns name them as Z-statistics. None of these changes a
conclusion. The questions put to the paper's authors are when in each volume
the event regressor was read and whether it or the confounds were high-pass
filtered; whether the data were scaled, how the five aCompCor components were
taken from two tissues and at which threshold the amygdala mask was cut;
whether the 3.73 and 4.01 tests were unpaired; whether the extracted cluster
values were Z-statistics or parameter estimates; whether the map of SES during
negative affect events had a cluster near the threshold; and whether the group
maps could be deposited.

The author's points on the protocol: five seeds are too slow when the
preprocessing itself is random, and the group results were first given for one
seed; the run hash covers the README and the markdown, so a change of wording
costs a 49-minute rerun, which hashing only the code would avoid; it does not
say whether deposited author results or a recomputation decides, and the
deposited values were used for the amygdala and motion claims with the
recomputed ones beside them; claims of absence and claims of effect can rest on
different readings, as the claims file judges absence on the (a) readings; the
claims file calls sampling the regressor at the volume times a standard choice
that should not change an outcome, but it did, and it was run as a set of
readings; the rule against downloading files to disk does not cover temporary
files, which ANTs writes for its transforms; claim seeds can exceed what ANTs
accepts, and they were reduced to fit a signed 32-bit integer; and the examples
cover DANDI and the newest predates the current format of findings and plots,
so the protocol text was followed.
E
cat > summaries/park-2022-01.md <<'E'
The paper's main findings held up only in part in this data. Average brain responses to the movie's emotional and social events reproduced, as did the link between higher socioeconomic status and more positive parenting. The links of socioeconomic status with medial orbitofrontal activity, and of negative parenting with lower activity in the ventral tegmental area and left cerebellum, did not reach significance, possibly because substitutes replaced the paper's imaging software. Amygdala findings, including weaker responses to positive events with more negative parenting, reproduced from the authors' deposited values, but recomputing them from the images gave weaker support. Reliability of the parenting ratings could not be tested because the individual coders' ratings are missing.
E
wc -w summaries/park-2022-01.md
grep -niE "rather|—|–|\*\*" docs/pilot-notes/park-2022-01.md summaries/park-2022-01.md
awk 'length>80' docs/pilot-notes/park-2022-01.md; git status --short docs summaries entries attempts claims
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/park-2022-01.yaml'))
a=[o['claim'] for o in d['outcomes'] if 'amygdala' in o['claim']];print(len(a),a)
E
```

```
114 summaries/park-2022-01.md
?? docs/pilot-notes/park-2022-01.md
?? summaries/park-2022-01.md
11 ['fig7a-amygdala-above-baseline-positive', 'fig7a-amygdala-below-baseline', 'fig7a-amygdala-positive-greater', 'amygdala-positive-ses-null', 'amygdala-positive-stress-marginal', 'fig7b-amygdala-negative-parenting', 'amygdala-negative-events-null', 'amygdala-interaction-stress', 'amygdala-interaction-ses-parenting-null', 'amygdala-interaction-stress-not-robust', 'amygdala-negative-parenting-not-robust']
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/park-2022-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("5.32 and 4.25, and no seed of five gives a cluster.","5.32 and 4.25, and no seed of five gives a cluster at the volume times.")
r("Three further entries describe\ncolumns under other names.","Three entries describe\ncolumns under other names.")
r("None of these changes a\nconclusion. ","The first two leave\nthe conclusions as they are. ")
r("values), and no reading supports","values), and no recomputed reading supports")
import textwrap
h,*ps=s.strip().split("\n\n")
s=h+"\n\n"+"\n\n".join(textwrap.fill(" ".join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in ps)+"\n"
open(p,'w').write(s)
E
cat docs/pilot-notes/park-2022-01.md
```

```
# park-2022, Park et al. 2022

Twenty-seven claims reproduced on the dataset, one partially and five not
reproduced, and one is blocked for missing data. Eighteen outcomes rest on an
assumption, mostly that the authors' own values deposited per child decide or
that the event regressor is read at the volume times and not filtered, and two
are marked seed sensitive. The first verification round agreed with 31 of the
34 outcomes and gave `fig3-event-regressors` as not reproduced and
`vta-cerebellum-robust-to-outliers` as partially reproduced where the record
had both reproduced, and `ses-no-other-effects` as reproduced where the record
had not reproduced; the author took all three. The second round agreed with all
34 and nothing was proposed after it, so there was no third round. It pins
version 1.0.1. The paper, "Early stressful experiences are associated with
reduced neural responses to naturalistic emotional and social content in
children" (Developmental Cognitive Neuroscience, 2022,
doi:10.1016/j.dcn.2022.101152), scans 70 children aged 4 to 11 while they watch
the film "Piper", and relates their responses to positive affect, negative
affect and parent-child interaction events to socioeconomic status (SES),
stressful life events and, in 30 of them, observed parenting. The claims were
written from the full text, without the figure images, and the paper links no
[... 91 more lines not kept]
```

**Agent**

I wrote the notes in `docs/pilot-notes/park-2022-01.md` and the summary in `summaries/park-2022-01.md`; no other file was changed and nothing was committed. The dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

# park-2022, Park et al. 2022

Twenty-seven claims reproduced on the dataset, one partially and five not reproduced, and one is blocked for missing data. Eighteen outcomes rest on an assumption, mostly that the authors' own values deposited per child decide or that the event regressor is read at the volume times and not filtered, and two are marked seed sensitive. The first verification round agreed with 31 of the 34 outcomes and gave `fig3-event-regressors` as not reproduced and `vta-cerebellum-robust-to-outliers` as partially reproduced where the record had both reproduced, and `ses-no-other-effects` as reproduced where the record had not reproduced; the author took all three. The second round agreed with all 34 and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, "Early stressful experiences are associated with reduced neural responses to naturalistic emotional and social content in children" (Developmental Cognitive Neuroscience, 2022, doi:10.1016/j.dcn.2022.101152), scans 70 children aged 4 to 11 while they watch the film "Piper", and relates their responses to positive affect, negative affect and parent-child interaction events to socioeconomic status (SES), stressful life events and, in 30 of them, observed parenting. The claims were written from the full text, without the figure images, and the paper links no code. Every claim could be tested but `interrater-reliability`, which needs the ratings of each coding pair. The whole-brain claims were tested from the raw images with substitutes for FSL, FreeSurfer and Nipy and with FSL's MNI152 template in place of the OASIS-30 one, so their failures may come from the substitutes and not from the paper. The sample, parenting and SES claims reproduce, and so do the three group average maps, under a lenient rule by which one significant voxel makes a region present. None of the three clusters of Figures 5 and 6 is found: the largest |z| near the printed peaks is 3.30 for SES in the medial orbitofrontal cortex (OFC), 2.60 for negative parenting in the ventral tegmental area (VTA) and 3.53 in the left cerebellum, against 4.23, 5.32 and 4.25, and no seed of five gives a cluster at the volume times. The authors' own values do show the effects (t(64) = 4.76 for the OFC and t(25) = -7.74 for the VTA). With the event regressor high-pass filtered, which the paper leaves open, the cerebellar cluster appears almost as printed, 170 voxels with |z| 4.02 against 183 and 4.25, but under two of five seeds only. Without the three outlying parents the cerebellum holds (p = 0.040) and the VTA does not (p = 0.20). The absences are fragile: higher SES goes with more activity during negative affect events in a cluster of 203 to 213 voxels, where about 157 are needed, once the regressor is read 1 s later, and single seeds give clusters for age, stressful life events and positive parenting at volume times. The 11 amygdala claims reproduce on the authors' deposited values, which tests their final statistics and not their imaging; computed from the raw images at volume times, the link with negative parenting has p = 0.071 to 0.134 (p = 0.009 on the deposited values), and no recomputed reading supports the link of stressful life events with activity during interaction events. `fig3-event-regressors` fails by one second. Round 1 found that effects had been judged with the regressor read 1 s later and absences at the volume times, which favoured agreement with the paper in three claims, and that the text described another execution; in reply the volume times decide every whole-brain claim, and the processor setting was fixed, as the same seed had given other maps on another processor. Round 2 found sentences the outputs did not support and three outcomes that lacked the mark of an assumption, which were corrected, and that three seeds had been run where five were asked for; the other two were added in `seeds_2.ipynb`. The author asked a reader no questions. In the first session ANTsPy silently ignored its seed argument, so the first two full runs were unseeded, Nipy's realignment took 15 to 19 min per scan and was replaced, and so was a first registration that was 20 mm off in sub-15. The notebook ran in 2930 s at first; at the end the three notebooks took 41, 57 and 54 min and passed in two parts, each from a clean environment, as all three in one command exceed the session's limit of two hours.

All findings on the data are minor. Nine columns of `phenotype/questionnaires.tsv` have no entry in `questionnaires.json`, and six of them hold the authors' imaging results per child, with nothing saying what they measure, from which region or in which unit; their names and the printed statistics, which they give, identify them. Three entries describe columns under other names. The finding was rated major and lowered to minor after round 2. The parenting ratings by coding pair and task are not in the dataset, and neither are the group maps, so the whole-brain results can be tested only by preprocessing the raw images. The runs of sub-39, sub-60 and sub-61 show no correlation with the other children's time courses (at most 0.05, where the mean is 0.29), so that these children watched the movie in step with the others could not be established; all three moved more than most. The T1w images of the 40 children of dataset 2 come from another sequence (0.8 mm, TR 2.4 s) than the one the paper describes for all children (1 mm, TR 2.53 s). The BOLD sidecars of the same 40 children carry the protocol name BOLD_resting1, though the runs follow the movie. In `questionnaires.json` both levels of `hispanic` are labelled Hispanic/Latino, the levels of `dataset` do not match the column, and nothing says which dataset saw the movie without audio; by its size it is dataset 2. The seven parent-child interaction events sum to 90 s where the paper gives 91 s, and the file does not show which event is short. In the paper, the amygdala comparisons printed as t(68) = 3.73 and 4.01 are those of unpaired tests with 138 degrees of freedom, where paired tests give t(69) = 3.64 and 3.36; the race tests printed as F(3, 26) match five groups, which is F(4, 25); and the values extracted for the test without outlying parents are called parameter estimates in the Results, while the deposited columns name them as Z-statistics. The first two leave the conclusions as they are. The questions put to the paper's authors are when in each volume the event regressor was read and whether it or the confounds were high-pass filtered; whether the data were scaled, how the five aCompCor components were taken from two tissues and at which threshold the amygdala mask was cut; whether the 3.73 and 4.01 tests were unpaired; whether the extracted cluster values were Z-statistics or parameter estimates; whether the map of SES during negative affect events had a cluster near the threshold; and whether the group maps could be deposited.

The author's points on the protocol: five seeds are too slow when the preprocessing itself is random, and the group results were first given for one seed; the run hash covers the README and the markdown, so a change of wording costs a 49-minute rerun, which hashing only the code would avoid; it does not say whether deposited author results or a recomputation decides, and the deposited values were used for the amygdala and motion claims with the recomputed ones beside them; claims of absence and claims of effect can rest on different readings, as the claims file judges absence on the (a) readings; the claims file calls sampling the regressor at the volume times a standard choice that should not change an outcome, but it did, and it was run as a set of readings; the rule against downloading files to disk does not cover temporary files, which ANTs writes for its transforms; claim seeds can exceed what ANTs accepts, and they were reduced to fit a signed 32-bit integer; and the examples cover DANDI and the newest predates the current format of findings and plots, so the protocol text was followed.

**Summary (`summaries/park-2022-01.md`)**

The paper's main findings held up only in part in this data. Average brain responses to the movie's emotional and social events reproduced, as did the link between higher socioeconomic status and more positive parenting. The links of socioeconomic status with medial orbitofrontal activity, and of negative parenting with lower activity in the ventral tegmental area and left cerebellum, did not reach significance, possibly because substitutes replaced the paper's imaging software. Amygdala findings, including weaker responses to positive events with more negative parenting, reproduced from the authors' deposited values, but recomputing them from the images gave weaker support. Reliability of the parenting ratings could not be tested because the individual coders' ratings are missing.

## End of run

14 turns, 1 minutes, $1.39 at API prices, result: success.
