# wang-2014 · recorder · run 52239520230

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py wang-2014; ls -la transcripts/wang-2014 summaries | head -60; wc attempts/wang-2014-01.yaml claims/wang-2014.yaml transcripts/wang-2014/*report.md; grep -n -B3 -A25 'hc-5' targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat attempts/wang-2014-01.yaml
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbec7e5b-bbcf-4524-879f-d4049504954f/tool-results/b928lu4re.txt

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
cat claims/wang-2014.yaml
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbec7e5b-bbcf-4524-879f-d4049504954f/tool-results/bfqv1exp3.txt

Preview (first 2KB):
schema_version: 3
id: wang-2014-01
datasets:
- archive: crcns
  id: hc-5
  version: unversioned
  doi: 10.6080/K0KS6PHF
  relation: primary
paper: doi:10.1038/nn.3904
date: '2026-11-09'
entry: wang-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat transcripts/wang-2014/author-report.md; for f in transcripts/wang-2014/*-report.md; do [ $f = transcripts/wang-2014/author-report.md ] || { echo "== $f"; cat $f; }; done
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbec7e5b-bbcf-4524-879f-d4049504954f/tool-results/bs0jnjcqc.txt

Preview (first 2KB):
I've finished steps 1 to 6 of the Author section. The entry passes `entry.py all` (0 errors, notebook runs in about 24 min, 2.1 GB peak memory), and `handover` has built the verifier's package in `executed/wang-2014/handover/`. Nothing is committed.

**The main result: CRCNS hc-5 holds none of the recordings this paper's findings rest on.** All 26 claims on recorded data are blocked as `data_missing`. Only the three model claims, which need no data, were tested.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| cells-per-recording; fig1d, fig1e, fig1e-restored, figs1; fig2b, fig2c, fig2d, fig2e, figs4a; fig2h, fig2i, fig2j, figs5; fig4a, fig4b (×2), figs11; fig5b, fig5c, figs14, figs15, figs16; fig6 (×3) | blocked, data_missing (26) |
| fig3c-model-theta-builds-fields | partially reproduced, assumed |
| fig3d-model-cues-keep-fields | reproduced, assumed |
| figs10-model-dc-no-fields | reproduced, assumed |

- **fig3c:** theta sequences appear in 5 of 5 seeds with theta and 0 of 5 without. Fields with theta last 3.01 theta cycles (2.96 to 3.12 over seeds), which sits right on the claims file's "more than three cycles" reading, hence partial.
- **fig3d:** reproduced only under the independent-noise reading. With noise shared by all units, fields without theta stay under three cycles.
- **figs10:** the bump outruns the theta field sequence at I=6 and I=10 but not at I=4. I adopted I=10, citing Supplementary Fig. 10c.
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbec7e5b-bbcf-4524-879f-d4049504954f/tool-results/b928lu4re.txt"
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
[... 568 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2014-01.yaml"
}
```

```
1	schema_version: 3
2	id: wang-2014-01
3	datasets:
4	- archive: crcns
5	  id: hc-5
6	  version: unversioned
7	  doi: 10.6080/K0KS6PHF
8	  relation: primary
9	paper: doi:10.1038/nn.3904
10	date: '2026-11-09'
11	entry: wang-2014
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-14
20	  runner:
[... 767 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/wang-2014.yaml"
}
```

```
1	# Claims for Wang, Romani, Lustig, Leonardo & Pastalkova (2015), Nature Neuroscience 18, 282-288,
2	# "Theta sequences are essential for internally generated hippocampal firing fields",
3	# doi:10.1038/nn.3904, on CRCNS data set hc-5.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-14.
6	#
7	# Text read: the version of record (paper/10.1038-nn.3904.txt, extracted from the publisher PDF),
8	# with its main text, figure legends, Online Methods, and the Supplementary Information PDF
9	# (Supplementary Modeling, Supplementary Table 1, legends of Supplementary Figures 1 to 17). The
10	# figures were not rendered (no PDF renderer in this run); the figure text the extraction keeps
11	# (axis labels, P values printed on panels) was read from the text file. Where a panel's printed P
12	# differs from the Results, the claim says so. The paper links no analysis or model code, so no
13	# code was read. The data set's description (paper/hc-5.data-description.txt) was read only to
14	# know what it holds: one rat (i01) recorded with silicon probes in left and right CA1 and right
15	# entorhinal cortex, in sessions of the left/right alternation task with wheel runs, home-cage
16	# wheel running and large 2D platform exploration; it names this paper among three that used
17	# these data. It does not mention injections. Whether its sessions are the paper's pre, muscimol
18	# and post sessions is the author's to find. No claim comes from it.
19	#
20	# Data the paper used (Online Methods; Results). Male Long-Evans rats, two 64-channel silicon
[... 746 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bbec7e5b-bbcf-4524-879f-d4049504954f/tool-results/bs0jnjcqc.txt"
}
```

```
1	I've finished steps 1 to 6 of the Author section. The entry passes `entry.py all` (0 errors, notebook runs in about 24 min, 2.1 GB peak memory), and `handover` has built the verifier's package in `executed/wang-2014/handover/`. Nothing is committed.
2	
3	**The main result: CRCNS hc-5 holds none of the recordings this paper's findings rest on.** All 26 claims on recorded data are blocked as `data_missing`. Only the three model claims, which need no data, were tested.
4	
5	## 1. Outcomes
6	
7	| Claim | Outcome |
8	|---|---|
9	| cells-per-recording; fig1d, fig1e, fig1e-restored, figs1; fig2b, fig2c, fig2d, fig2e, figs4a; fig2h, fig2i, fig2j, figs5; fig4a, fig4b (×2), figs11; fig5b, fig5c, figs14, figs15, figs16; fig6 (×3) | blocked, data_missing (26) |
10	| fig3c-model-theta-builds-fields | partially reproduced, assumed |
11	| fig3d-model-cues-keep-fields | reproduced, assumed |
12	| figs10-model-dc-no-fields | reproduced, assumed |
13	
14	- **fig3c:** theta sequences appear in 5 of 5 seeds with theta and 0 of 5 without. Fields with theta last 3.01 theta cycles (2.96 to 3.12 over seeds), which sits right on the claims file's "more than three cycles" reading, hence partial.
15	- **fig3d:** reproduced only under the independent-noise reading. With noise shared by all units, fields without theta stay under three cycles.
16	- **figs10:** the bump outruns the theta field sequence at I=6 and I=10 but not at I=4. I adopted I=10, citing Supplementary Fig. 10c.
17	
18	## 2. The dataset, assumptions and questions
19	
20	**What is in hc-5:**
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def walk(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v.lower() in('hc-5','crcns:hc-5') for v in o.values()): print(json.dumps(o,indent=1)[:3000])
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
print([ (k,len(v) if hasattr(v,'__len__') else v) for k,v in d.items()][:10] if isinstance(d,dict) else d[0])
E
grep -n 'hc-5' targets/dandisets.json | head
```

```
[('schema_version', 1), ('generated', 25), ('source', 32), ('counts', 5), ('targets', 425)]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in agarwal-2018-01 abramson-2023-01 aimon-2019-01 bezaire-2016-01; do echo "== $f"; cat summaries/$f.md; done; grep -ln "simulat" summaries/*.md | head; ls docs/pilot-notes/wang-2014* summaries/wang-2014*; git status --short | head
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== agarwal-2018-01
None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PDE2 and PDE4 inhibition near the membrane than in the cytosol. Of the paper's experiments the dataset holds only one supplementary set, 45 recordings with a low dose of isoproterenol. Its findings, including the smaller lipid raft responses after cholesterol depletion, could not be tested either, because the treated cells are not labelled. Two of the paper's example traces do match recordings in the dataset, so these are the authors' own data.
== abramson-2023-01
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== aimon-2019-01
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of th
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -il 'crcns' targets/*; grep -rn 'hc-5"\|hc-5$\|hc-5\b' targets | cut -c1-600 | head; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(json.dumps(d['targets'][0])[:1200]);print([t for t in d['targets'] if 'wang' in json.dumps(t).lower() and '3904' in json.dumps(t)])"; grep -l 'CRCNS' docs/pilot-notes/*.md | head -5; grep -n -i 'catalystneuro' docs/pilot-notes/asari-2009-01.md docs/pilot-notes/mizuseki*.md docs/agents/recorder.md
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
targets/contributors.yaml
targets/crcns.json
targets/reuse.yaml
targets/contributors.yaml:848:  crcns:hc-5:
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1370,1400p targets/crcns.json
cat > docs/pilot-notes/wang-2014-01.md <<'E'
# wang-2014, Wang et al. 2014

Two claims reproduced, one partially, none not reproduced and 26 blocked, all
for missing data. The three that were tested are simulations of the paper's
network model and use no recorded data, so they say nothing about the dataset,
and all three rest on assumptions: that the noise is independent in each unit
where the equation prints it without a unit index, that its standard deviation
of 5 is the stationary one, and for `figs10-model-dc-no-fields` that the high
DC input is I = 10. Both verification rounds agreed with all 29 outcomes and
nothing was proposed after the second, so there was no third round. CRCNS does
not version its datasets, and the version is recorded as `unversioned`. The
paper, Wang, Romani, Lustig, Leonardo and Pastalkova, "Theta sequences are
essential for internally generated hippocampal firing fields" (Nature
Neuroscience 18, 282-288), inactivates the medial septum of rats with muscimol
and reports that theta, memory performance and the firing fields and theta
sequences on a running wheel are lost, that fields in the familiar maze arms
keep their order while theta sequences there are severely reduced, that fields
form on a novel linear track but hardly on a large novel platform until it is
familiar, and that a recurrent network model with theta input gives the same
pattern. The claims were written from the version of record and the text of the
supplement, without the figure images; the paper links no code. Every claim on
recordings is blocked, as no session of the dataset is identified as a
muscimol, saline, pre or post session and there is no linear track. In the
model, theta sequences are present in 5 of 5 seeds with theta and 0 of 5
without. `fig3c-model-theta-builds-fields` is partial because fields with theta
last 3.01 cycles (2.96 to 3.12 over seeds, 2 of 5 above three), on the
threshold of three cycles that the claims file sets for the paper's "several";
without theta they last 1.33 cycles. With a cue input and no theta the
sequences go but fields last 8.34, 5.90 and 3.32 cycles at the three cue
speeds, above three in 5 of 5 seeds at each; with shared noise of s.d. 5 this
is borderline, above three in 10, 14 and 0 of 25 seeds. Without theta a raised
DC input gives a bump faster than the field sequence with theta at I = 6 and 10
(6.35 and 14.85 rad/s against 2.99) but in only 1 of 5 seeds at I = 4, and the
bump of Supplementary Figure 10b, read by eye at 85 to 90 rad/s, is not reached
even at I = 100 (57.6 rad/s), which stays unexplained. As a variant that
decides nothing, the paper's cell detection was run on the seven alternation
sessions: over 32 readings the means run from 14.3 to 51.6 episode cells and
from 3.9 to 51.4 place cells per recording, and one reading matches the paper's
rat 1 on both counts, which the record calls weak evidence. Round 1 found that
the claims file misreads the paper in saying that it gives no measure of model
fields, as Supplementary Figure 9g plots durations of about 0.9 to 1.0 s, that
only one reading of the noise amplitude had been run, and that the blocks should
rest on the metadata and not on the strength of theta; in reply other field
edges, noise amplitudes, cue speeds and cue strengths were added, and the author
found that theta cycles had been cut at the peak of the input, which split each
burst in two, and corrected it with no outcome changed. Round 2 found that the
match to the plotted duration (0.87 s with the edge at 5% of the peak) cannot
show that removing theta disrupts fields, since at that edge they last 3.50 s
without theta, and that some statements went beyond the outputs, among them that
the recordings are absent where they could only not be identified; these were
corrected. The author first asked a reader no questions, and after round 1 put
the model measures, the cue speeds of Figure 3d and the source panels of two
maze claims to a reader in `questions/wang-2014.yaml`. The author's run took
about 1 h 50 min, and the notebook ran in 18 and 24 min at first, with peak
memory 2.1 GB, and 13 min at the end. During development three processed files
were missed because of their names and a name search wrongly matched a linear
track, both fixed before the final run. The second revision ran on
claude-opus-5-6, while the record names claude-opus-5-5.

The dataset's descriptor names this paper among three that used some of its
data, but none of the recordings the findings rest on could be identified in
it. Its 13 sessions are of one rat (i01), recorded on 1 to 19 June 2008 in the
alternation maze, its home cage and an open platform, and no label, description,
note or file name mentions an injection. The wheel runs have a median of 19.7 s
over 150 runs, none shorter than 12.1 s, where the paper's rats ran 9 or 10 s
before the doors opened, and the acquisition system, where stated (three
platform sessions), is RC Electronics where the paper used Amplipex; the data
are consistent with the rat of Pastalkova et al. (2008) and Mizuseki et al.
(2009), the other papers the descriptor names. A statement of which sessions
this paper used, and of the injection status of each, would settle it. The MS
in the file names of 12 of the 13 sessions is not explained: the `.cat.evt`
files show that it marks a maze recording joined to the following sleep
recording, but read as medial septum it suggests septal injections. In
i01_maze13.002, i01_maze13.003 and i01_maze15.001 the spike theta-phase array
is shorter than the spike-time array (1,120,025 against 1,161,841 in the
first), so phases cannot be assigned to spikes, and in 8 of the other 10
sessions the stored spike phase equals the tracking table's phase for only 5 to
41% of spikes, so the two are different estimates, which the files do not say.
The processed files of i01_maze13.002 and i01_maze15.001 label the task
WheelHomeCage where the descriptor and their `.xml` describe open-field
exploration, and the `.xml` of i01_maze08.001 says home cage wheel running where
the session is an alternation session with 28 laps. The descriptor's field list
fits best the three MATLAB 7.3 files, and those only in part; the ten MATLAB 5
files use other names, which differ between sessions, as do the units of
position and speed, which are not stated. The descriptor gives 125 neural
channels where 12 of 13 sessions have 102, `Spike.res` is a 1-based index into
the tracking table, which is not stated, and the durations given for
i01_maze13.003, i01_maze09.002 and i01_maze08.004 disagree with the data in the
`.xml`, the descriptor or both. The `.meta` files of the platform sessions give
a start date of 22 April 2012, which appears to be that of a conversion, and
the descriptor lists i01_maze08.006.tar.gz where the bucket holds
i01_maze8.006.tar.gz. In that session a shared clock of LFP and behaviour could
not be established, while in the other 12 the correlation of theta with running
peaks within a second of zero lag. Five questions are put to the paper's
authors: whether the model's noise is independent in each unit, what has the
standard deviation 5 and in what units, how the duration of a model field is
measured, which cue speeds Figure 3d and which DC level Supplementary Figure 10b
use, and how long the simulations were and with what integration step.

The author's points on the protocol: the archive guide covers only zips, and a
tar.gz cannot be read at an offset, so each archive was streamed from its start,
at about 15 min per run for the full inventory; it does not say how a claim that
uses no data is counted against the dataset, and the three model claims were
tested with a note that they say nothing about it; a threshold fixed by the
claims file, three cycles, lands on a measured value of 3.01, and the partial
outcome is the author's judgement; it allows opening the PDF only for a figure
or table that the text garbles, and Figure 3 and Supplementary Figure 10 were
rendered to settle the noise reading and the DC level; and it has no rule for a
dataset whose subject is not one of the paper's, so `cells-per-recording` was
blocked in place of counting cells on rat i01.
E
cat > summaries/wang-2014-01.md <<'E'
None of the paper's findings from recordings could be tested in this data, because no session is identified as recorded with the medial septum inactivated by muscimol. That covers the loss of theta, memory performance, and wheel firing fields and theta sequences, the preserved field order in the maze, and the results on a novel track and platform. Only the network model, which uses no recordings, could be run. As reported, removing theta abolished its theta sequences, and strong cues kept firing fields without theta, assuming noise independent in each neuron. The claim that theta alone builds fields lasting several cycles held only partly, as they lasted about three cycles and the paper does not define a field's edge.
E
wc -w summaries/wang-2014-01.md; grep -nE '—|\brather\b|\*\*' docs/pilot-notes/wang-2014-01.md summaries/wang-2014-01.md; awk 'length>81' docs/pilot-notes/wang-2014-01.md; git status --short docs summaries
```

```
"title": "Early Hippocampal Sharp-Wave Ripple Deficits Predict Later Learning and Memory Impairments in an Alzheimer’s Disease Mouse Model",
     "relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "hc-5",
   "name": "Simultaneous extracellular recordings from left and right hippocampal areas CA1 and right entorhinal cortex from a rat performing a left / right alternation task and other behaviors.",
   "url": "http://crcns.org/data-sets/hc/hc-5",
   "doi": "10.6080/K0KS6PHF",
   "published_version": null,
   "asset_count": 15,
   "size_gb": 130.47,
   "data_standards": [
    "compressed archives"
   ],
   "species": [
[... 14 more lines not kept]
```

**Agent**

The dataset has no entry in `targets/dandisets.json`; its entry is in `targets/crcns.json`. I'm checking the `catalystneuro` field there and tightening three sentences.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='hc-5': print('catalystneuro:',o.get('catalystneuro'))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/crcns.json')))
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w').write(s)
sub('docs/pilot-notes/wang-2014-01.md',[
("keep their order while theta sequences there are severely reduced, that fields\nform on a novel linear track but hardly on a large novel platform until it is\nfamiliar, and","keep their order while theta sequences there are severely reduced, that under\ninactivation fields form on a novel linear track but hardly on a large platform\nuntil it is familiar, and"),
("the tracking table, which is not stated, and the durations given for\ni01_maze13.003, i01_maze09.002 and i01_maze08.004 disagree with the data in the\n`.xml`, the descriptor or both.","the tracking table, which is not stated, and the durations in the `.xml` of\ni01_maze13.003, i01_maze09.002 and i01_maze08.004 disagree with the data, for\nthe first in the descriptor too."),
])
sub('summaries/wang-2014-01.md',[
("The claim that theta alone builds fields lasting several cycles held only partly, as they lasted about three cycles and the paper does not define a field's edge.","That theta without cues builds fields lasting several cycles held only partly: they lasted about three, and the paper does not define a field's edge."),
])
E
wc -w summaries/wang-2014-01.md; cat docs/pilot-notes/wang-2014-01.md summaries/wang-2014-01.md; git status --short docs summaries attempts entries claims
```

```
catalystneuro: []
116 summaries/wang-2014-01.md
# wang-2014, Wang et al. 2014

Two claims reproduced, one partially, none not reproduced and 26 blocked, all
for missing data. The three that were tested are simulations of the paper's
network model and use no recorded data, so they say nothing about the dataset,
and all three rest on assumptions: that the noise is independent in each unit
where the equation prints it without a unit index, that its standard deviation
of 5 is the stationary one, and for `figs10-model-dc-no-fields` that the high
DC input is I = 10. Both verification rounds agreed with all 29 outcomes and
nothing was proposed after the second, so there was no third round. CRCNS does
not version its datasets, and the version is recorded as `unversioned`. The
paper, Wang, Romani, Lustig, Leonardo and Pastalkova, "Theta sequences are
essential for internally generated hippocampal firing fields" (Nature
Neuroscience 18, 282-288), inactivates the medial septum of rats with muscimol
and reports that theta, memory performance and the firing fields and theta
sequences on a running wheel are lost, that fields in the familiar maze arms
keep their order while theta sequences there are severely reduced, that under
inactivation fields form on a novel linear track but hardly on a large platform
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
f=docs/pilot-notes/wang-2014-01.md; fmt -w 80 $f > $TMPDIR/n.md && diff <(tr -s ' \n' '\n\n' <$f) <(tr -s ' \n' '\n\n' <$TMPDIR/n.md) && cp $TMPDIR/n.md $f; awk 'length>80' $f; head -3 $f; grep -c '^$' $f
```

```
# wang-2014, Wang et al. 2014

Two claims reproduced, one partially, none not reproduced and 26 blocked, all
3
```

**Agent**

I've written the notes in `docs/pilot-notes/wang-2014-01.md` and the summary in `summaries/wang-2014-01.md`; no other file was changed.

`targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/crcns.json`, where `catalystneuro` is empty, so the notes don't include the CatalystNeuro sentence.

# wang-2014, Wang et al. 2014

Two claims reproduced, one partially, none not reproduced and 26 blocked, all for missing data. The three that were tested are simulations of the paper's network model and use no recorded data, so they say nothing about the dataset, and all three rest on assumptions: that the noise is independent in each unit where the equation prints it without a unit index, that its standard deviation of 5 is the stationary one, and for `figs10-model-dc-no-fields` that the high DC input is I = 10. Both verification rounds agreed with all 29 outcomes and nothing was proposed after the second, so there was no third round. CRCNS does not version its datasets, and the version is recorded as `unversioned`. The paper, Wang, Romani, Lustig, Leonardo and Pastalkova, "Theta sequences are essential for internally generated hippocampal firing fields" (Nature Neuroscience 18, 282-288), inactivates the medial septum of rats with muscimol and reports that theta, memory performance and the firing fields and theta sequences on a running wheel are lost, that fields in the familiar maze arms keep their order while theta sequences there are severely reduced, that under inactivation fields form on a novel linear track but hardly on a large platform until it is familiar, and that a recurrent network model with theta input gives the same pattern. The claims were written from the version of record and the text of the supplement, without the figure images; the paper links no code. Every claim on recordings is blocked, as no session of the dataset is identified as a muscimol, saline, pre or post session and there is no linear track. In the model, theta sequences are present in 5 of 5 seeds with theta and 0 of 5 without. `fig3c-model-theta-builds-fields` is partial because fields with theta last 3.01 cycles (2.96 to 3.12 over seeds, 2 of 5 above three), on the threshold of three cycles that the claims file sets for the paper's "several"; without theta they last 1.33 cycles. With a cue input and no theta the sequences go but fields last 8.34, 5.90 and 3.32 cycles at the three cue speeds, above three in 5 of 5 seeds at each; with shared noise of s.d. 5 this is borderline, above three in 10, 14 and 0 of 25 seeds. Without theta a raised DC input gives a bump faster than the field sequence with theta at I = 6 and 10 (6.35 and 14.85 rad/s against 2.99) but in only 1 of 5 seeds at I = 4, and the bump of Supplementary Figure 10b, read by eye at 85 to 90 rad/s, is not reached even at I = 100 (57.6 rad/s), which stays unexplained. As a variant that decides nothing, the paper's cell detection was run on the seven alternation sessions: over 32 readings the means run from 14.3 to 51.6 episode cells and from 3.9 to 51.4 place cells per recording, and one reading matches the paper's rat 1 on both counts, which the record calls weak evidence. Round 1 found that the claims file misreads the paper in saying that it gives no measure of model fields, as Supplementary Figure 9g plots durations of about 0.9 to 1.0 s, that only one reading of the noise amplitude had been run, and that the blocks should rest on the metadata and not on the strength of theta; in reply other field edges, noise amplitudes, cue speeds and cue strengths were added, and the author found that theta cycles had been cut at the peak of the input, which split each burst in two, and corrected it with no outcome changed. Round 2 found that the match to the plotted duration (0.87 s with the edge at 5% of the peak) cannot show that removing theta disrupts fields, since at that edge they last 3.50 s without theta, and that some statements went beyond the outputs, among them that the recordings are absent where they could only not be identified; these were corrected. The author first asked a reader no questions, and after round 1 put the model measures, the cue speeds of Figure 3d and the source panels of two maze claims to a reader in `questions/wang-2014.yaml`. The author's run took about 1 h 50 min, and the notebook ran in 18 and 24 min at first, with peak memory 2.1 GB, and 13 min at the end. During development three processed files were missed because of their names and a name search wrongly matched a linear track, both fixed before the final run. The second revision ran on claude-opus-5-6, while the record names claude-opus-5-5.

The dataset's descriptor names this paper among three that used some of its data, but none of the recordings the findings rest on could be identified in it. Its 13 sessions are of one rat (i01), recorded on 1 to 19 June 2008 in the alternation maze, its home cage and an open platform, and no label, description, note or file name mentions an injection. The wheel runs have a median of 19.7 s over 150 runs, none shorter than 12.1 s, where the paper's rats ran 9 or 10 s before the doors opened, and the acquisition system, where stated (three platform sessions), is RC Electronics where the paper used Amplipex; the data are consistent with the rat of Pastalkova et al. (2008) and Mizuseki et al. (2009), the other papers the descriptor names. A statement of which sessions this paper used, and of the injection status of each, would settle it. The MS in the file names of 12 of the 13 sessions is not explained: the `.cat.evt` files show that it marks a maze recording joined to the following sleep recording, but read as medial septum it suggests septal injections. In i01_maze13.002, i01_maze13.003 and i01_maze15.001 the spike theta-phase array is shorter than the spike-time array (1,120,025 against 1,161,841 in the first), so phases cannot be assigned to spikes, and in 8 of the other 10 sessions the stored spike phase equals the tracking table's phase for only 5 to 41% of spikes, so the two are different estimates, which the files do not say. The processed files of i01_maze13.002 and i01_maze15.001 label the task WheelHomeCage where the descriptor and their `.xml` describe open-field exploration, and the `.xml` of i01_maze08.001 says home cage wheel running where the session is an alternation session with 28 laps. The descriptor's field list fits best the three MATLAB 7.3 files, and those only in part; the ten MATLAB 5 files use other names, which differ between sessions, as do the units of position and speed, which are not stated. The descriptor gives 125 neural channels where 12 of 13 sessions have 102, `Spike.res` is a 1-based index into the tracking table, which is not stated, and the durations in the `.xml` of i01_maze13.003, i01_maze09.002 and i01_maze08.004 disagree with the data, for the first in the descriptor too. The `.meta` files of the platform sessions give a start date of 22 April 2012, which appears to be that of a conversion, and the descriptor lists i01_maze08.006.tar.gz where the bucket holds i01_maze8.006.tar.gz. In that session a shared clock of LFP and behaviour could not be established, while in the other 12 the correlation of theta with running peaks within a second of zero lag. Five questions are put to the paper's authors: whether the model's noise is independent in each unit, what has the standard deviation 5 and in what units, how the duration of a model field is measured, which cue speeds Figure 3d and which DC level Supplementary Figure 10b use, and how long the simulations were and with what integration step.

The author's points on the protocol: the archive guide covers only zips, and a tar.gz cannot be read at an offset, so each archive was streamed from its start, at about 15 min per run for the full inventory; it does not say how a claim that uses no data is counted against the dataset, and the three model claims were tested with a note that they say nothing about it; a threshold fixed by the claims file, three cycles, lands on a measured value of 3.01, and the partial outcome is the author's judgement; it allows opening the PDF only for a figure or table that the text garbles, and Figure 3 and Supplementary Figure 10 were rendered to settle the noise reading and the DC level; and it has no rule for a dataset whose subject is not one of the paper's, so `cells-per-recording` was blocked in place of counting cells on rat i01.

Summary:

None of the paper's findings from recordings could be tested in this data, because no session is identified as recorded with the medial septum inactivated by muscimol. That covers the loss of theta, memory performance, and wheel firing fields and theta sequences, the preserved field order in the maze, and the results on a novel track and platform. Only the network model, which uses no recordings, could be run. As reported, removing theta abolished its theta sequences, and strong cues kept firing fields without theta, assuming noise independent in each neuron. That theta without cues builds fields lasting several cycles held only partly: they lasted about three, and the paper does not define a field's edge.

## End of run

15 turns, 2 minutes, $1.10 at API prices, result: success.
