# settell-2021 · recorder · run 52026934451

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo ======; cat docs/pilot-notes/knierim-2000-02.md | head -5; python tools/readme_row.py settell-2021; ls -la transcripts/settell-2021 summaries claims/settell-2021* attempts/settell-2021*; wc transcripts/settell-2021/*.md attempts/settell-2021-01.yaml claims/settell-2021.yaml
```

```
<persisted-output>
Output too large (80.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33eab3d0-a12e-47f6-9fe8-9964328d21f2/tool-results/b08o4l0t5.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,(str,int)) and str(v) in('SPARC:252','252') for v in x.values()): print(json.dumps(x,indent=1)[:5000])
        for k,v in x.items():
            if k in('SPARC:252',): print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(x,list):
        for v in x:w(v)
w(d)
E
cat attempts/settell-2021-01.yaml
```

**Agent calls Bash**

```bash
cat claims/settell-2021.yaml; for f in transcripts/settell-2021/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33eab3d0-a12e-47f6-9fe8-9964328d21f2/tool-results/bfzcimnrv.txt

Preview (first 2KB):
schema_version: 3
id: settell-2021-01
datasets:
- archive: sparc
  id: '252'
  version: '1'
  doi: 10.26275/i6uj-vhx8
  relation: primary
paper: doi:10.3389/fnins.2021.676680
date: '2026-12-26'
entry: settell-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

```
<persisted-output>
Output too large (70.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33eab3d0-a12e-47f6-9fe8-9964328d21f2/tool-results/b5qfrh5j4.txt

Preview (first 2KB):
# Claims for Settell, Skubal, Chen et al. (2021), Front Neurosci 15:676680, "In vivo
# Visualization of Pig Vagus Nerve 'Vagotopy' Using Ultrasound", on SPARC dataset 252.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record, open access full text as served by Europe PMC (PMC8660563),
# with Methods, Results, Discussion and legends (paper/10.3389-fnins.2021.676680.txt), and the
# supplement's caption list (Image_1.pdf). The supplied text has no body for Table 1, which the
# publisher prints as an image. That image and the images of Figures 1 to 7 were read at PubMed
# Central (fnins-15-676680-t001.jpg and g001 to g007.jpg). The twelve supplementary videos (3-D
# videos of cadaver subjects 1 to 3 and live subjects 1 to 3, test videos and tutorial videos of
# subjects 1 to 3) were not supplied and were not opened, because they show the recordings
# themselves. The tutorial videos hold the instructions given to the volunteers, so any rule
# stated only there is not in this file.
#
# Code: the paper links none. It names Vevolab (B-mode export), Fiji (conversion to v3draw) and
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33eab3d0-a12e-47f6-9fe8-9964328d21f2/tool-results/b08o4l0t5.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 1188 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33eab3d0-a12e-47f6-9fe8-9964328d21f2/tool-results/bfzcimnrv.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: settell-2021-01
3	datasets:
4	- archive: sparc
5	  id: '252'
6	  version: '1'
7	  doi: 10.26275/i6uj-vhx8
8	  relation: primary
9	paper: doi:10.3389/fnins.2021.676680
10	date: '2026-12-26'
11	entry: settell-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 647 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33eab3d0-a12e-47f6-9fe8-9964328d21f2/tool-results/b5qfrh5j4.txt",
 "allow_large": true
}
```

```
1	# Claims for Settell, Skubal, Chen et al. (2021), Front Neurosci 15:676680, "In vivo
2	# Visualization of Pig Vagus Nerve 'Vagotopy' Using Ultrasound", on SPARC dataset 252.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
5	#
6	# Text read: the version of record, open access full text as served by Europe PMC (PMC8660563),
7	# with Methods, Results, Discussion and legends (paper/10.3389-fnins.2021.676680.txt), and the
8	# supplement's caption list (Image_1.pdf). The supplied text has no body for Table 1, which the
9	# publisher prints as an image. That image and the images of Figures 1 to 7 were read at PubMed
10	# Central (fnins-15-676680-t001.jpg and g001 to g007.jpg). The twelve supplementary videos (3-D
11	# videos of cadaver subjects 1 to 3 and live subjects 1 to 3, test videos and tutorial videos of
12	# subjects 1 to 3) were not supplied and were not opened, because they show the recordings
13	# themselves. The tutorial videos hold the instructions given to the volunteers, so any rule
14	# stated only there is not in this file.
15	#
16	# Code: the paper links none. It names Vevolab (B-mode export), Fiji (conversion to v3draw) and
17	# vaa3D (3-D reconstruction), with no scripts or settings.
18	#
19	# Archive: only the title, description, tags and record counts of dataset 252 (version 1) were
20	# read. They describe ultrasound images of the pig vagus nerve from within the surgical pocket,
[... 836 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():
            if 'SPARC:252'==k: print(p,k,v)
            w(v,p+'/'+str(k))
        if 'SPARC:252' in [v for v in x.values() if isinstance(v,str)]: print(p,x)
    elif isinstance(x,list):
        for i,v in enumerate(x):w(v,p+f'[{i}]')
w(d)
E
grep -n -i -A25 'sparc[:"/ ]*.*\b252\b' targets/dandisets.json | head -60
cat summaries/README.md; for i in adams-2017 aimon-2019 alasfour-2024 allen-2026 alonso-2020; do cat summaries/$i-01.md; echo; done; git status --short | head
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.

The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of bra
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
t=d['targets']
print(type(t),len(t)); it=t if isinstance(t,list) else list(t.items())
print(json.dumps(it[0])[:800])
for x in it:
    s=json.dumps(x)
    if '676680' in s or 'i6uj' in s or ('sparc' in s.lower() and '"252"' in s): print(json.dumps(x,indent=1))
E
```

```
<class 'list'> 425
{"dandiset": "000003", "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "published_version": "0.261122.2143", "asset_count": 101, "size_gb": 1887.65, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Mus musculus - House mouse"], "approaches": ["behavioral approach", "electrophysiological approach"], "papers": [{"doi": "10.1016/j.neuron.2016.12.011", "title": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "relation": "IsDescribedBy", "resource_type": "JournalArticle", "preprint": false}], "catalystneuro": ["contributor Baker, Cody of CatalystNeuro"]}
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/settell-2021-01.md <<'E'
# settell-2021, Settell et al. 2021

Six claims reproduced on the dataset, five partially and 11 blocked, ten for
missing data and one, `fiducial-distances`, for insufficient metadata. Two
outcomes rest on an assumption: `table1-best-location`, that the best contact
location is the mid-point of the sensory mode, and `fig4a-sln-visible`, that
medial is the right side of the live images. The first verification round agreed
with 21 of the 22 outcomes and gave `fig1ij-3d-reconstruction` as partially
reproduced where the record had reproduced, as the sympathetic trunk was never
marked; the author marked it, could follow it only to plane 165 of 276, and took
the change. The second round agreed with all 22, and nothing was proposed after
it, so there was no third round. It pins version 1. The paper, Settell, Skubal,
Chen et al., "In vivo Visualization of Pig Vagus Nerve 'Vagotopy' Using
Ultrasound" (Front Neurosci 15:676680), scans the cervical vagus nerve of three
live and three cadaver pigs from within the surgical pocket, and reports that
the sensory and motor groupings of fascicles can be seen and traced from the
nodose ganglion to the site of the stimulating cuff, that paired histology
confirms them, that the laryngeal branches are visible, and that most of nine
volunteers could place a hypothetical contact on the sensory side. The claims
were written from the version of record, with Table 1 and the figures read as
images; the supplementary videos were not opened, and the paper links no code.
The image claims were judged by eye, as in the paper, by an AI agent that had
seen its figures. The dark region of the nodose ganglion and its match to the
pseudo-unipolar cells on the slide of Cadaver 1, the two groupings at the cuff
site in Cadavers 1 and 2, the superior laryngeal nerve in a live subject and the
undissected tissue of subject 3 reproduce. The two groupings are seen along the
nerve in three of six subjects (Cadavers 1 and 2 and Live 1), and tracing to the
cuff and agreement with histology hold in two of three cadavers, since no
grouping is seen in Cadaver 3 from plane 99 on. That fascicle resolution does
not depend on being live or post-mortem is partial, and a contrast measure that
is not the paper's points against it, with all three cadavers (0.121, 0.158 and
0.162) below all three live subjects (0.174, 0.176 and 0.305), though state goes
together with scanner and coupling fluid. The best locations come out at 6:18,
5:13 and 10:12 against 6:45, 5:00 and 10:15, all three within half an hour in 5
of 9 segmentations; under the other reading, the point farthest from the nearest
motor fascicle, subject 3 is an hour off. The seven claims on the volunteers'
placements, the comparison of one animal live and after death, the recurrent
laryngeal nerve and the fascicle counts of the two branches could not be tested.
Round 1 found that the patch tracer can follow an edge with high correlations
and left the nerve in Cadaver 3, that the contrast measure went against the
resolution claim, that the orientation of the live scans was not checked and
that no search for the recurrent laryngeal nerve was shown; in reply the tracing
was rested on marks by eye in closely spaced planes, the conflict was stated,
and the live volumes were shown from end to end. A control added for the
dark-profile detector found as many profiles per area in tissue without a nerve
as in the laryngeal branch of Live 3, so its counts are weak evidence. Round 2
found sentences the outputs did not support, among them a comparison of plane
spacings in different units and the dark region counted in Cadaver 2, which were
corrected, and suggested marking `fig4a-sln-visible` as assumed. The matches to
the printed figures were made while preparing and cannot be checked from the
notebook's outputs. The clean run took 294 s at first and 289 s at the end, and
one development run failed when a connection dropped while reading the 105 MB
video, after which reads retry.

The dataset lacks the volunteers' answers of Table 1, the scan of one animal
live and after death (Figure 3), the scan of the recurrent laryngeal nerve
(Figure 4B), the surgical photographs with the ruler and the nodose slides of
Cadavers 2 and 3; ten of the 22 claims cannot be tested for lack of the first
three (major). The spacing of the planes of the six ultrasound volumes is not
given in the files, the sheets, the readme, the paper or the linked protocol, so
no length along the nerve can be measured, and no file gives an in-plane scale
for the live volumes or the volume of Cadaver 2 (major). The laboratory numbers
of the three cadavers in `subjects.xlsx` contradict the files: the sheet gives
20210730, 20210804 and 20210810 for Cadavers 1, 2 and 3, while their slides are
dated 210804, 210810 and 210730 and the scanner's screen names Cadaver Pig 2, 3
and 1, so it cannot be told whether the sex and body mass in the sheet belong to
the subject or to the pig number (major). No file states which side of an
ultrasound volume is medial, and the laryngeal branch leaves to the left in
Cadavers 1 and 3 and to the right in all three live subjects, so the live
volumes appear to be mirrored with respect to the cadaver volumes (major). The
nodose and cuff slides of Cadaver 1 and the cuff slide of Cadaver 3 are mirror
images of the paper's panels, and that of Cadaver 2 is not, with nothing saying
so (major). The experiment dates in `subjects.xlsx` put the cadavers in 2019,
though their laboratory numbers and video files date from 2021, and put the live
subjects on the three days of the cadavers' laboratory numbers; and the video
and the volume of Cadaver 2 are different recordings, which the manifest does
not say (both minor). In the paper, the legend of Figure 1 points to Cadaver 1
for panels D to F, but the images match the video and slide of Cadaver 2, and
Figures 1F and 6B label two different bodies, about 5 mm apart, as the
sympathetic trunk in the same video frame. Questions are put to the paper's
authors: which rule gave the best contact location and how the clock face was
fitted, what the step between planes was and whether the distances to the wire
were taken on the photographs or along the scan, at which planes the two
groupings are visible in Cadaver 3, Live 2 and Live 3, which side of the live
volumes is medial, and which body is the sympathetic trunk.

The author's points on the protocol: it gives no guidance for an agent that
judges by eye after seeing the figures; it is unclear how marks placed by eye
fit the rule against embedded numbers, and they were kept in the helper module
with their origins; the figures are not under `paper/` though several criteria
depend on them, and they were read at PubMed Central; parameters taken from
printed figures cannot be derived in the notebook, and they were disclosed as
such; there is no rule for a two-part criterion when one half lacks data, and
`fig4-fewer-fascicles-in-branches` was blocked with the other half reported; two
criteria have no clause for a partial result, and partially reproduced was used
with the reason given; the reader's "matches under any reading" conflicts with
the author's "the outcome they all give", and `table1-best-location` was
recorded as reproduced with an assumption; it is not clear how to rate a
conflict in subject numbers that the files themselves reveal, which was rated
major; and the seed and session rules are written for DANDI-type data, and the
seed rule was treated as not applicable, as no random numbers are used.
E
cat > summaries/settell-2021-01.md <<'E'
The paper's main imaging finding, that ultrasound shows separate sensory and motor groupings in the pig vagus nerve, held up only in part in this data. The groupings could be traced from the nodose ganglion to the cuff site, and matched histology, in two of three cadavers; in the third, none could be made out by eye near the cuff, and the paper gives no rule for judging them. The nodose ganglion's dark sensory cell region and the superior laryngeal nerve were visible as described. Whether volunteers could place an electrode contact on the sensory side could not be tested, because their answers are not in the dataset. Scans of the recurrent laryngeal nerve and of one animal before and after death are also missing.
E
wc -w summaries/settell-2021-01.md; awk 'length>80' docs/pilot-notes/settell-2021-01.md
grep -nE '—|–|\*\*|\brather\b' docs/pilot-notes/settell-2021-01.md summaries/settell-2021-01.md
git status --short docs summaries attempts claims entries targets; cat docs/pilot-notes/settell-2021-01.md | wc
```

Result: not kept, because it reads the paper's text.

**Agent**

The notes are written. The summary is 125 words, over the 120 limit, so I'm trimming it and making one phrase about the volunteers in the notes more exact.

**Agent calls Bash**

```bash
cat > summaries/settell-2021-01.md <<'E'
The paper's main imaging finding, that ultrasound shows separate sensory and motor groupings in the pig vagus nerve, held up only in part in this data. The groupings could be traced from the nodose ganglion to the cuff site, and matched histology, in two of three cadavers; in the third, none could be made out by eye near the cuff, and the paper gives no rule for judging them. The nodose ganglion's dark sensory cell region and the superior laryngeal nerve were visible as described. Whether volunteers could place an electrode contact on the sensory side could not be tested, because their answers are not deposited. A scan of the recurrent laryngeal nerve is also missing.
E
python - <<'E'
p='docs/pilot-notes/settell-2021-01.md'
s=open(p).read()
a="""confirms them, that the laryngeal branches are visible, and that most of nine
volunteers could place a hypothetical contact on the sensory side. The claims
"""
b="""confirms them, that the laryngeal branches are visible, and that nine volunteers
placed a hypothetical contact correctly in most of their attempts. The claims
"""
assert a in s
open(p,'w').write(s.replace(a,b))
E
wc -w summaries/settell-2021-01.md; awk 'length>80' docs/pilot-notes/settell-2021-01.md; cat docs/pilot-notes/settell-2021-01.md; git status --short docs summaries attempts claims entries targets
```

```
116 summaries/settell-2021-01.md
# settell-2021, Settell et al. 2021

Six claims reproduced on the dataset, five partially and 11 blocked, ten for
missing data and one, `fiducial-distances`, for insufficient metadata. Two
outcomes rest on an assumption: `table1-best-location`, that the best contact
location is the mid-point of the sensory mode, and `fig4a-sln-visible`, that
medial is the right side of the live images. The first verification round agreed
with 21 of the 22 outcomes and gave `fig1ij-3d-reconstruction` as partially
reproduced where the record had reproduced, as the sympathetic trunk was never
marked; the author marked it, could follow it only to plane 165 of 276, and took
the change. The second round agreed with all 22, and nothing was proposed after
it, so there was no third round. It pins version 1. The paper, Settell, Skubal,
Chen et al., "In vivo Visualization of Pig Vagus Nerve 'Vagotopy' Using
Ultrasound" (Front Neurosci 15:676680), scans the cervical vagus nerve of three
live and three cadaver pigs from within the surgical pocket, and reports that
the sensory and motor groupings of fascicles can be seen and traced from the
nodose ganglion to the site of the stimulating cuff, that paired histology
confirms them, that the laryngeal branches are visible, and that nine volunteers
placed a hypothetical contact correctly in most of their attempts. The claims
[... 84 more lines not kept]
```

**Agent**

# settell-2021, Settell et al. 2021

Six claims reproduced on the dataset, five partially and 11 blocked, ten for missing data and one, `fiducial-distances`, for insufficient metadata. Two outcomes rest on an assumption: `table1-best-location`, that the best contact location is the mid-point of the sensory mode, and `fig4a-sln-visible`, that medial is the right side of the live images. The first verification round agreed with 21 of the 22 outcomes and gave `fig1ij-3d-reconstruction` as partially reproduced where the record had reproduced, as the sympathetic trunk was never marked; the author marked it, could follow it only to plane 165 of 276, and took the change. The second round agreed with all 22, and nothing was proposed after it, so there was no third round. It pins version 1. The paper, Settell, Skubal, Chen et al., "In vivo Visualization of Pig Vagus Nerve 'Vagotopy' Using Ultrasound" (Front Neurosci 15:676680), scans the cervical vagus nerve of three live and three cadaver pigs from within the surgical pocket, and reports that the sensory and motor groupings of fascicles can be seen and traced from the nodose ganglion to the site of the stimulating cuff, that paired histology confirms them, that the laryngeal branches are visible, and that nine volunteers placed a hypothetical contact correctly in most of their attempts. The claims were written from the version of record, with Table 1 and the figures read as images; the supplementary videos were not opened, and the paper links no code. The image claims were judged by eye, as in the paper, by an AI agent that had seen its figures. The dark region of the nodose ganglion and its match to the pseudo-unipolar cells on the slide of Cadaver 1, the two groupings at the cuff site in Cadavers 1 and 2, the superior laryngeal nerve in a live subject and the undissected tissue of subject 3 reproduce. The two groupings are seen along the nerve in three of six subjects (Cadavers 1 and 2 and Live 1), and tracing to the cuff and agreement with histology hold in two of three cadavers, since no grouping is seen in Cadaver 3 from plane 99 on. That fascicle resolution does not depend on being live or post-mortem is partial, and a contrast measure that is not the paper's points against it, with all three cadavers (0.121, 0.158 and 0.162) below all three live subjects (0.174, 0.176 and 0.305), though state goes together with scanner and coupling fluid. The best locations come out at 6:18, 5:13 and 10:12 against 6:45, 5:00 and 10:15, all three within half an hour in 5 of 9 segmentations; under the other reading, the point farthest from the nearest motor fascicle, subject 3 is an hour off. The seven claims on the volunteers' placements, the comparison of one animal live and after death, the recurrent laryngeal nerve and the fascicle counts of the two branches could not be tested. Round 1 found that the patch tracer can follow an edge with high correlations and left the nerve in Cadaver 3, that the contrast measure went against the resolution claim, that the orientation of the live scans was not checked and that no search for the recurrent laryngeal nerve was shown; in reply the tracing was rested on marks by eye in closely spaced planes, the conflict was stated, and the live volumes were shown from end to end. A control added for the dark-profile detector found as many profiles per area in tissue without a nerve as in the laryngeal branch of Live 3, so its counts are weak evidence. Round 2 found sentences the outputs did not support, among them a comparison of plane spacings in different units and the dark region counted in Cadaver 2, which were corrected, and suggested marking `fig4a-sln-visible` as assumed. The matches to the printed figures were made while preparing and cannot be checked from the notebook's outputs. The clean run took 294 s at first and 289 s at the end, and one development run failed when a connection dropped while reading the 105 MB video, after which reads retry.

The dataset lacks the volunteers' answers of Table 1, the scan of one animal live and after death (Figure 3), the scan of the recurrent laryngeal nerve (Figure 4B), the surgical photographs with the ruler and the nodose slides of Cadavers 2 and 3; ten of the 22 claims cannot be tested for lack of the first three (major). The spacing of the planes of the six ultrasound volumes is not given in the files, the sheets, the readme, the paper or the linked protocol, so no length along the nerve can be measured, and no file gives an in-plane scale for the live volumes or the volume of Cadaver 2 (major). The laboratory numbers of the three cadavers in `subjects.xlsx` contradict the files: the sheet gives 20210730, 20210804 and 20210810 for Cadavers 1, 2 and 3, while their slides are dated 210804, 210810 and 210730 and the scanner's screen names Cadaver Pig 2, 3 and 1, so it cannot be told whether the sex and body mass in the sheet belong to the subject or to the pig number (major). No file states which side of an ultrasound volume is medial, and the laryngeal branch leaves to the left in Cadavers 1 and 3 and to the right in all three live subjects, so the live volumes appear to be mirrored with respect to the cadaver volumes (major). The nodose and cuff slides of Cadaver 1 and the cuff slide of Cadaver 3 are mirror images of the paper's panels, and that of Cadaver 2 is not, with nothing saying so (major). The experiment dates in `subjects.xlsx` put the cadavers in 2019, though their laboratory numbers and video files date from 2021, and put the live subjects on the three days of the cadavers' laboratory numbers; and the video and the volume of Cadaver 2 are different recordings, which the manifest does not say (both minor). In the paper, the legend of Figure 1 points to Cadaver 1 for panels D to F, but the images match the video and slide of Cadaver 2, and Figures 1F and 6B label two different bodies, about 5 mm apart, as the sympathetic trunk in the same video frame. Questions are put to the paper's authors: which rule gave the best contact location and how the clock face was fitted, what the step between planes was and whether the distances to the wire were taken on the photographs or along the scan, at which planes the two groupings are visible in Cadaver 3, Live 2 and Live 3, which side of the live volumes is medial, and which body is the sympathetic trunk.

The author's points on the protocol: it gives no guidance for an agent that judges by eye after seeing the figures; it is unclear how marks placed by eye fit the rule against embedded numbers, and they were kept in the helper module with their origins; the figures are not under `paper/` though several criteria depend on them, and they were read at PubMed Central; parameters taken from printed figures cannot be derived in the notebook, and they were disclosed as such; there is no rule for a two-part criterion when one half lacks data, and `fig4-fewer-fascicles-in-branches` was blocked with the other half reported; two criteria have no clause for a partial result, and partially reproduced was used with the reason given; the reader's "matches under any reading" conflicts with the author's "the outcome they all give", and `table1-best-location` was recorded as reproduced with an assumption; it is not clear how to rate a conflict in subject numbers that the files themselves reveal, which was rated major; and the seed and session rules are written for DANDI-type data, and the seed rule was treated as not applicable, as no random numbers are used.

## Summary

The paper's main imaging finding, that ultrasound shows separate sensory and motor groupings in the pig vagus nerve, held up only in part in this data. The groupings could be traced from the nodose ganglion to the cuff site, and matched histology, in two of three cadavers; in the third, none could be made out by eye near the cuff, and the paper gives no rule for judging them. The nodose ganglion's dark sensory cell region and the superior laryngeal nerve were visible as described. Whether volunteers could place an electrode contact on the sensory side could not be tested, because their answers are not deposited. A scan of the recurrent laryngeal nerve is also missing.

(Not part of either file: I found no entry for SPARC:252 in `targets/dandisets.json`, so there was no `catalystneuro` field to read and the notes say nothing about a CatalystNeuro conversion.)

## End of run

11 turns, 1 minutes, $1.17 at API prices, result: success.
