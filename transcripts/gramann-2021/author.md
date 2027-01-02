# gramann-2021 · author · run 53156538645

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries attempts claims
```

**Agent calls Bash**

```bash
cat claims/gramann-2021.yaml README.md
```

**Agent calls Bash**

```bash
cat docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (76.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/beepp61qp.txt

Preview (first 2KB):
# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
# quote checker needs its extracted text (pypdf was used) next to the main text.
#
# Code read. The paper links no code and has no code or data availability statement. Methods, Data
# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
# the paper names and not as its analysis scripts.
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (95.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bs43inwaw.txt

Preview (first 2KB):
Fri Jan  1 15:24:08 UTC 2027
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 19 more lines not kept]
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 355 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 420
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md claims/gramann-2021.yaml README.md; ls paper entries attempts claims tools | head -100; nproc; free -g; df -h . | tail -1
```

```
879 docs/protocol.md
  1127 claims/gramann-2021.yaml
   158 README.md
  2164 total
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
aerts-2018-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
alatorre-cruz-2022-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
aminoff-2015-01.yaml
amjad-2025-01.yaml
[... 89 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420
}
```

```
420	- **Say how much the seed matters.** A result that depends on random draws (a
421	  shuffle or permutation test, a bootstrap, a random split, a random start)
422	  is computed under the claim's seed and under four more: the seed plus 1000,
423	  2000, 3000 and 4000. Give the range of the measured value over the five in
424	  the notes. The outcome is the one under the claim's own seed: the criterion
425	  is applied as it is written. When the five do not all give that outcome,
426	  set `seed_sensitive: true` on the outcome (step 5).
427	- **Set an L2 size when you fix OpenBLAS's processor type.** Some entries set
428	  `OPENBLAS_CORETYPE="Haswell"`, so that every machine rounds the same way.
429	  With OpenBLAS 0.3.34, which numpy 2.5.2 to 2.6.0 include, that setting
430	  alone can crash on AMD Zen 4 and 5 processors, and GitHub sometimes assigns
431	  one. The run then ends in a segmentation fault or a `BrokenProcessPool`
432	  error. Set `OPENBLAS_L2_SIZE="2048"` as well, before numpy is imported, and
433	  leave the processor type as it is. The L2 size has no effect on other
434	  processors. The bug is OpenMathLib/OpenBLAS#6021.
435	- **Put loading and reusable measures in a helper module**, so later notebooks
436	  on the dataset can import it. Say in its docstring where a parameter comes
437	  from: the claim's criterion (which cites the paper or its code), the
438	  passage of the paper it was taken from (author, step 1.6), an assumption
439	  (say what and why), or a standard choice for a detail that cannot change a
[... 441 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gramann-2021.yaml",
 "limit": 420
}
```

```
1	# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
2	# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
3	# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
8	# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
9	# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
10	# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
11	# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
12	# quote checker needs its extracted text (pypdf was used) next to the main text.
13	#
14	# Code read. The paper links no code and has no code or data availability statement. Methods, Data
15	# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
16	# the paper names and not as its analysis scripts.
17	#   BP  github.com/BeMoBIL/bemobil-pipeline, commit 4161fd5f (2024-12-11), the authors' toolbox. Its
18	#       misc/bemobil_detect_motion_startstops.m says it is the movement detector of this paper, and
19	#       misc/bemobil_load_time_frequency_data_of_cluster.m has this study's folder (Spot_Rotation) in
20	#       it. It also holds the repeated clustering. It is later than the paper and may differ from what
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gramann-2021.yaml",
 "offset": 420,
 "limit": 370
}
```

```
420	    value: 4.31
421	    tolerance: 0.431
422	    unit: scale points (0 to 6)
423	  - quantity: mean IPQ score, involvement
424	    value: 2.75
425	    tolerance: 0.275
426	    unit: scale points (0 to 6)
427	  - quantity: mean IPQ score, experienced realism
428	    value: 1.55
429	    tolerance: 0.155
430	    unit: scale points (0 to 6)
431	  criterion: Per participant the mean over the items of each subscale, one item for general presence
432	    (Supplement, Methods II), then the mean over 19 participants. Reproduced when the four means are
433	    within tolerance.
434	- id: supp-sickness-increase
435	  statement: Simulator sickness scores are very low and rise slightly from baseline after both conditions,
436	    except that disorientation after joyR does not differ from baseline at the Bonferroni level.
437	  source: Supplement, Results, Simulator Sickness Questionnaire (SSQ) and Igroup Presence Questionnaire
438	    (IPQ), SSQ paragraphs
439	  quote: while overall the SSQ scores were very low (grand-averages < 1), SSQ in both rotation conditions
[... 350 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gramann-2021.yaml",
 "offset": 790
}
```

```
790	  statement: In the RSC, parietal and occipital clusters amplitudes fall with increasing rotation velocity
791	    across 4 to 30.5 Hz in both conditions.
792	  source: Results, Head rotation velocity differentiates oscillatory neural activity, paragraph 3; Figure
793	    2B, rows 3 to 5
794	  quote: In the brain clusters (RSC, right parietal, occipital) both joyR and physR conditions showed
795	    velocity dependent variations in Hilbert-transformed amplitudes throughout the entire frequency
796	    range with decreasing amplitudes associated with increasing velocities
797	  depends_on:
798	  - fig1e-rsc-cluster
799	  - fig1e-parietal-occipital-clusters
800	  criterion: Amplitudes as M6. The paper gives no test for this. Reproduced when Spearman rho between
801	    velocity bin and group mean amplitude is negative in more than half of the nine bands in each of
802	    the six combinations of cluster and condition. Partially reproduced for three to five combinations.
803	    The number of bands is reported for each. Discussion, paragraph 3, says instead that velocity has
804	    no impact on occipital amplitudes in physR; the Results are followed and that combination is shown
805	    apart.
806	- id: fig2-joyr-broad-distance
807	  statement: In joyR the distance grows with velocity in broad ranges of about 4 to 21.5 Hz, in theta
808	    and alpha in all three brain clusters and in beta in RSC and occipital cortex.
809	  source: Results, Head rotation velocity differentiates oscillatory neural activity, paragraph 3; Figure
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/gramann-2021.yaml; ls papers/author-notes questions 2>/dev/null | grep gramann; ls -la paper; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml; ls schemas tools
cat > $TMPDIR/ls.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds004460", tag: "1.1.0") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
json.dump(r,open(os.environ["TMPDIR"]+"/files.json","w"))
s=r["data"]["snapshot"];print(s["description"])
for f in s["files"]: print(f["size"],f["annexed"],f["filename"])
E
which python uv; python --version; (python $TMPDIR/ls.py || uv run --with requests python $TMPDIR/ls.py) > $TMPDIR/ls.txt; wc -l $TMPDIR/ls.txt; head -60 $TMPDIR/ls.txt
```

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; cat paper/10.1038-s41598-021-97749-8.txt | cut -c1-6000 | head -400
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bqob9w9lo.txt

Preview (first 2KB):
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-021-97749-8
title: Human cortical dynamics during full-body heading changes
datasets:
- archive: openneuro
  id: ds004460
  relation: primary
total 1440
drwxr-xr-x  2 runner runner    4096 Jan  1 15:23 .
drwxr-xr-x 20 runner runner    4096 Jan  1 15:24 ..
-rw-r--r--  1 runner runner 1403753 Jan  1 15:23 10.1038-s41598-021-97749-8.supp-41598_2021_97749_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner   60965 Jan  1 15:23 10.1038-s41598-021-97749-8.txt
README.md
entry.yaml
omr.py
[... 52 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -l $TMPDIR/ls.txt; awk '{print $2}' $TMPDIR/ls.txt | sort | uniq -c; head -90 $TMPDIR/ls.txt | cut -c1-200; sed -n '90,$p' $TMPDIR/ls.txt | sed -E 's/sub-[0-9]+/sub-X/g' | awk '{print $3}' | sort | uniq -c
```

```
603 /tmp/claude-1001/ls.txt
      1 'EEG
    387 False
    215 True
{'Name': 'EEG and motion capture data set for a full-body/joystick rotation task', 'ReferencesAndLinks': ['Human cortical dynamics during full-body heading changes', 'https://doi.org/10.1038/s41598-02
119 False CHANGES
8924 False README
1335 False dataset_description.json
20 False .bidsignore
385 False .gitattributes
393 False participants.json
389 False participants.tsv
424 False task-Rotation_events.json
31 False sub-20/sub-20_sessions.tsv
174 False sub-20/ses-joy/sub-20_ses-joy_scans.tsv
739 False sub-20/ses-joy/motion/sub-20_ses-joy_task-Rotation_tracksys-VIRPos_channels.tsv
980 False sub-20/ses-joy/motion/sub-20_ses-joy_task-Rotation_tracksys-VIRPos_motion.json
17042745 True sub-20/ses-joy/motion/sub-20_ses-joy_task-Rotation_tracksys-VIRPos_motion.tsv
152 False sub-20/ses-joy/eeg/sub-20_ses-joy_coordsystem.json
4242 False sub-20/ses-joy/eeg/sub-20_ses-joy_electrodes.tsv
[... 110 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-97749-8.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -170; ls tools schemas; cat entries/fouke-2025/README.md | head -60; which uv python
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 249 more lines not kept]
```

**Agent**

Only raw EEG is visible in the listing so far, with no cleaned data or decomposition. Next I'll read the supplement and the small metadata files, and check the EEG sizes.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; uv venv -q --python 3.13 v && . v/bin/activate && uv pip install -q pypdf requests pandas numpy scipy fsspec aiohttp matplotlib mne python-picard mne-icalabel statsmodels scikit-learn pingouin ipykernel nbformat 2>&1 | tail -3
python - <<'E'
import pypdf,glob
t="\n".join(f"[[p{i+1}]]\n"+p.extract_text() for i,p in enumerate(pypdf.PdfReader(glob.glob("paper/*.pdf")[0]).pages))
open("supp.txt","w").write(t);print(len(t))
import json
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
print(sum(f["size"] for f in fs)/1e9)
import collections
d=collections.defaultdict(dict)
for f in fs:
    n=f["filename"]
    if n.startswith("sub-"):
        k="eeg" if n.endswith(".eeg") else "events" if n.endswith("events.tsv") else ("phase" if "PhaseSpace_motion.tsv" in n else "mot" if n.endswith("_motion.tsv") else None)
        if k: d[n.split("/")[0]][("B" if "ses-body" in n else "J")+k]=round(f["size"]/1e6,1)
for s in sorted(d): print(s,d[s])
import requests
U={f["filename"]:f["urls"][0] for f in fs}
for n in ["CHANGES","README","dataset_description.json",".bidsignore","participants.json","participants.tsv","task-Rotation_events.json"]+[n for n in U if n.startswith("sub-18/") and (n.endswith("json") or n.endswith("scans.tsv") or n.endswith("sessions.tsv") or n.endswith("vhdr") or n.endswith("vmrk") or "VIRPos_channels.tsv" in n or "HTCVive_channels.tsv" in n)]+[n for n in U if "channels.json" in n][:1]:
    print("=====",n,U[n]);print(requests.get(U[n]).text[:9000 if n=="README" else 1700])
E
```

**Agent calls Bash**

```bash
cat $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (34.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bknz3ymdu.txt

Preview (first 2KB):
[[p1]]
1 
 
Supplement 
Human cortical dynamics during full-body heading changes 
Klaus Gramann, Friederike U. Hohlefeld, Lukas Gehrke, & Marius Klug 
 
[removed: an e-mail address] (Orcid ID: 0000-0003-2673-1832) 
[removed: an e-mail address] 
[removed: an e-mail address] (Orcid ID: 0000-0003-3661-1973) 
[removed: an e-mail address] (Orcid ID: 0000-0001-8667-3457) 
 
Institute of Psychology and Ergonomics, Technische Universität Berlin, Germany 
 
 
 
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bknz3ymdu.txt",
 "offset": 48
}
```

```
48	and undershoot is reversed. However, in order to have matching signs for both rotation directions, the 
49	relative error values were inverted for the anti-clockwise rotation epochs before averaging across valid 
50	epochs. Previously identified occasional outlier and filler epochs were excluded (cf. absolute heading 
51	error), and the remaining valid epochs were averaged. The group level statistics were performed as the 
52	absolute heading error.  
53	 
54	Reaction times. The reaction time of the outward rotation was determined for each available epoch, 
55	defined as the time difference between the appearance of the visual stimulus (i.e., red sphere) and the first 
56	subsequent movement onset (cf. automatic detection of movement markers, as described in the Methods). 
57	In order to exclude epochs that contained excessively strong movements, which could have impeded an 
58	accurate detection of the movement onset, epochs were defined as invalid and were rejected if at least one 
59	of the following criteria was violated: i) if the yaw range exceeded 5° in the pre-stimulus interval (-500 
60	ms to stimulus onset); ii) if the yaw range exceeded 5° in the pre-movement interval (stimulus onset to 
61	movement onset); iii) the first detected movement marker after the visual stimulus was an offset, not an 
62	onset; iv) no detected movement onset within the outward rotation epoch (i.e., appearance until 
63	disappearance of the visual stimulus). For each participant and condition, the reaction times were 
64	averaged across the remaining valid epochs, subsequently referred to by the term “reaction time“. A 2 x 2 
65	factorial rANOVA was performed with the within-participant factors “rotation condition“ (physR, joyR) 
66	and “direction“ (clockwise, anti-clockwise). For further details on the group level statistics cf. the 
67	absolute heading error section. 
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > look.py <<'E'
import json,pandas as pd,numpy as np
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in fs}
for c in ["joy","body"]:
    e=pd.read_csv(U[f"sub-18/ses-{c}/eeg/sub-18_ses-{c}_task-Rotation_events.tsv"],sep="\t")
    print(e.shape,e.columns.tolist());print(e.iloc[:12].to_string());print(e.type.value_counts())
    import re
    k=e.value.astype(str).str.replace(r"-?\d+\.?\d*(e-?\d+)?","#",regex=True)
    print(k.str[:90].value_counts().head(60).to_string())
    i=e.index[e.value.astype(str).str.contains("sphere|button|pole|trial",case=False)]
    for v in e.loc[~k.str.contains("frame"),["onset","value"]].values[20:75]: print(v)
    m=pd.read_csv(U[[n for n in U if n.startswith(f"sub-18/ses-{c}/motion") and ("VIRPos_motion.tsv" in n or "HTCVive_motion.tsv" in n)][0]],sep="\t",header=None)
    print(m.shape);print(m.head(3).to_string());print(m.describe().to_string())
E
python look.py
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/b0fjkhonn.txt

Preview (first 2KB):
(21282, 5) ['onset', 'duration', 'sample', 'type', 'value']
        onset  duration  sample     type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       value
0    9.241986         0    9243  Markers                                                                                                                                                                                                                                                                                                                      ('/Event/Category/Participant response', '/Event/Label/wii_button', '/Event/Description/Button press with the right index finger (devices include Wiimote/Joystick/Mouse)', '/Action/Type/Button press/Joystick', '/Participant/Effect/Tactile', '/Participant/Effect/Body part/Arm/Hand/Finger/Index', '/Attribute/Object side/Left')
...
</persisted-output>
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; date -u; cat > look2.py <<'E'
import json,pandas as pd,numpy as np,re
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in fs}
for c in ["joy","body"]:
    e=pd.read_csv(U[f"sub-18/ses-{c}/eeg/sub-18_ses-{c}_task-Rotation_events.tsv"],sep="\t")
    lab=e.value.astype(str).str.extract(r"Event/Label/([^']+)'")[0].fillna("NOLABEL:"+e.value.astype(str).str[:60])
    k=lab.str.replace(r"-?\d+\.?\d*","#",regex=True)
    print(c,len(e));print(k.value_counts().head(40).to_string())
    for l in k.drop_duplicates().head(40):
        i=(k==l).idxmax(); print("##",l,round(e.onset[i],2),e.value[i][:1400])
    sel=~k.isin(k.value_counts().index[k.value_counts()>2000])
    print([ (round(o,2),l) for o,l in zip(e.onset[sel],lab[sel])][:70])
E
python look2.py > look2.txt; wc look2.txt; cut -c1-1500 look2.txt | head -150
```

**Agent calls Bash**

```bash
grep -n -A14 "count  \|^(" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/b0fjkhonn.txt | cut -c1-260 | tail -70
```

```
Fri Jan  1 15:25:04 UTC 2027
  166  1185 22617 look2.txt
joy 21282
0
NOLABEL:current_angle:#,speed_at_angle:#                           12750
NOLABEL:control_style:joystick,#                                     572
NOLABEL:angle:#,#                                                    572
NOLABEL:trial_type:test,#                                            560
NOLABEL:trial_nr:#,#                                                 560
NOLABEL:posori:([#, #, #                                             539
wii_button                                                           300
targ_color_change                                                    292
NOLABEL:speed:fast,#                                                 288
NOLABEL:direction:anticlock,#                                        288
NOLABEL:duration_outward_rotation:#,#                                286
NOLABEL:ground_rotate                                                286
NOLABEL:ground_rotate_angle,#                                        286
NOLABEL:object_fadeInOut, duration:#                                 286
NOLABEL:direction:clock,#                                            284
NOLABEL:speed:slow,#                                                 284
[... 133 more lines not kept]
```

```
136-     0  1  2    3    4     5    6             7
137-0  1.0  0  0 -0.0  0.0  1.58  0.0  31866.796652
138-1  1.0  0  0 -0.0  0.0  1.58  0.0  31866.813318
139-2  1.0  0  0 -0.0  0.0  1.58  0.0  31866.829984
140-                   0         1         2              3              4             5              6              7
141:count  133935.000000  133935.0  133935.0  133935.000000  133935.000000  1.339350e+05  133935.000000  133935.000000
142-mean        0.739632       0.0       0.0      -0.202166       0.113164  1.580000e+00       0.218048   32982.873705
143-std         0.454819       0.0       0.0       0.453009       0.253287  2.220454e-16       0.275338     644.374603
144-min        -0.707094       0.0       0.0      -1.000000      -1.140805  1.580000e+00      -3.263335   31866.796652
145-25%         0.734718       0.0       0.0      -0.647978       0.003491  1.580000e+00       0.095456   32424.835179
146-50%         0.953245       0.0       0.0      -0.098853       0.234017  1.580000e+00       0.162164   32982.873705
147-75%         0.996232       0.0       0.0       0.074762       0.236347  1.580000e+00       0.445350   33540.912231
148-max         1.000000       0.0       0.0       0.707055       1.557102  1.580000e+00       1.758350   34098.950758
149:(21170, 5) ['onset', 'duration', 'sample', 'type', 'value']
150-        onset  duration  sample     type                                                                                                                                                                                                                        
151-0    3.745994         0    3747  Markers                                                                                                                                                                                                                        
152-1    3.746994         0    3748  Markers   ('/Event/Category/Experimental stimulus/Instruction/Read/', '/Event/Label/inst_read', '/
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/c; cd $TMPDIR; . v/bin/activate; cat > beh0.py <<'E'
import json,pandas as pd,numpy as np,re,pickle
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in fs}
def load(a):
    s,c=a
    p=f"sub-{s:02d}"
    ev=pd.read_csv(U[f"{p}/ses-{c}/eeg/{p}_ses-{c}_task-Rotation_events.tsv"],sep="\t")
    mn=[n for n in U if n.startswith(p+"/") and f"ses-{c}_" in n and ("VIRPos_motion.tsv" in n or "HTCVive_motion.tsv" in n)]
    m=pd.read_csv(U[mn[0]],sep="\t",header=None,dtype=np.float64)
    sc=[n for n in U if n.endswith(f"{p}_ses-{c}_scans.tsv")]
    st=pd.read_csv(U[sc[0]],sep="\t") if sc else None
    mj=json.loads(pd.io.common.urlopen(U[mn[0].replace("_motion.tsv","_motion.json")]).read())
    ej=json.loads(pd.io.common.urlopen(U[f"{p}/ses-{c}/eeg/{p}_ses-{c}_task-Rotation_eeg.json"]).read())
    ch=pd.read_csv(U[mn[0].replace("_motion.tsv","_channels.tsv")],sep="\t")
    pickle.dump(dict(ev=ev,m=m,scans=st,mj=mj,ej=ej,ch=ch,mn=mn),open(f"c/{p}_{c}.pkl","wb"))
    return p,c,ev.shape,m.shape,mn,ch.name.tolist(),(st.acq_time.tolist() if st is not None else None),mj["SamplingFrequencyEffective"],ej["RecordingDuration"],ej["SamplingFrequency"]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(load,[(s,c) for s in range(1,21) for c in ("joy","body")]): print(r,flush=True)
E
time python beh0.py
```

```
Exit code 1
('sub-01', 'joy', (21251, 5), (208472, 8), ['sub-01/ses-joy/motion/sub-01_ses-joy_task-Rotation_tracksys-VIRPos_motion.tsv'], ['headRigid_quat_w', 'headRigid_quat_x', 'headRigid_quat_y', 'headRigid_quat_z', 'headRigid_cart_x', 'headRigid_cart_y', 'headRigid_cart_z', 'VIRPos_latency'], ['1800-12-31T05:05:05.000', '1800-12-31T05:05:05.213'], 60.00191620177835, 3474.204912586909, 1000)
('sub-01', 'body', (21392, 5), (170909, 9), ['sub-01/ses-body/motion/sub-01_ses-body_task-Rotation_tracksys-HTCVive_motion.tsv'], ['headRigid_quat_w', 'headRigid_quat_x', 'headRigid_quat_y', 'headRigid_quat_z', 'headRigid_cart_x', 'headRigid_cart_y', 'headRigid_cart_z', 'Rigid_headRigid_PS_orientation_yaw', 'HTCVive_latency'], ['1800-12-31T05:05:05.000', '1800-12-31T05:05:05.027', '1800-12-31T05:05:05.019'], 89.30152618958066, 1914.122785651514, 1000)
('sub-02', 'joy', (21277, 5), (229856, 8), ['sub-02/ses-joy/motion/sub-02_ses-joy_task-Rotation_tracksys-VIRPos_motion.tsv'], ['headRigid_quat_w', 'headRigid_quat_x', 'headRigid_quat_y', 'headRigid_quat_z', 'headRigid_cart_x', 'headRigid_cart_y', 'headRigid_cart_z', 'VIRPos_latency'], ['1800-12-31T05:05:05.000', '1800-12-31T05:05:05.379'], 60.00214416532618, 3830.955319900657, 1000)
('sub-02', 'body', (21242, 5), (306405, 9), ['sub-02/ses-body/motion/sub-02_ses-body_task-Rotation_tracksys-HTCVive_motion.tsv'], ['headRigid_quat_w', 'headRigid_quat_x', 'headRigid_quat_y', 'headRigid_quat_z', 'headRigid_cart_x', 'headRigid_cart_y', 'headRigid_cart_z', 'Rigid_headRigid_PS_orientation_yaw', 'HTCVive_latency'], ['1800-12-31T05:05:05.000', '1800-12-31T05:05:05.034', '1800-12-31T05:05:05.015'], 89.47720186261776, 3424.478175720253, 1000)
('sub-03', 'joy', (21332, 5), (177484, 8), ['sub-03/ses-joy/motion/sub-03_ses-joy_task-Rotation_tracksys-VIRPos_motion.tsv'], ['headRigid_quat_w', 'headRigid_quat_x', 'headRigid_quat_y', 'headRigid_quat_z', 'headRigid_cart_x', 'headRigid_cart_y', 'headRigid_cart_z', 'VIRPos_latency'], ['1800-12-31T05:05
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
s=open("beh0.py").read()
s=s.replace('m=pd.read_csv(U[mn[0]],sep="\\t",header=None,dtype=np.float64)','''import requests,io,gzip
    r=requests.get(U[mn[0]],stream=True,headers={"Accept-Encoding":"identity"}); b=r.raw.read(decode_content=False); enc=r.headers.get("Content-Encoding")
    if enc: print("ENC",p,c,enc,b[:20])
    if b[:2]==b"\\x1f\\x8b": b=gzip.decompress(b)
    m=pd.read_csv(io.BytesIO(b),sep="\\t",header=None,dtype=np.float64)''')
s=s.replace('for r in ex.map(load,[(s,c) for s in range(1,21) for c in ("joy","body")])','import os\n        for r in ex.map(load,[(s,c) for s in range(1,21) for c in ("joy","body") if not os.path.exists(f"c/sub-{s:02d}_{c}.pkl")])')
open("beh0.py","w").write(s)
E
python beh0.py | cut -c1-900; ls c | wc -l
cat > chk1.py <<'E'
import pickle,numpy as np,pandas as pd,json,requests,io
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
for f in fs:
    if "sub-06" in f["filename"] and "HTCVive_motion" in f["filename"]: print(f["filename"],f["size"],f["id"])
rows=[]
for s in range(1,21):
    for c in ("joy","body"):
        d=pickle.load(open(f"c/sub-{s:02d}_{c}.pkl","rb")); ev=d["ev"];m=d["m"];v=ev.value.astype(str)
        lat=m.iloc[:,-1].values; acq=d["scans"].acq_time.tolist() if d["scans"] is not None else []
        rows.append([s,c,len(ev),(v=="test trial start").sum(),v.str.match(r"start_outward_rotation:").sum(),v.str.match(r"start_outward_rotation:.*,test,").sum(),v.str.match(r"end_back_rotation:.*,test,").sum(),round(ev.onset.min(),1),round(ev.onset.max(),1),round(d["ej"]["RecordingDuration"],1),round(lat[-1]-lat[0],1),round(np.diff(lat).max(),3),round(np.diff(lat).min(),4),m.isna().sum().sum(),"/".join(a[-9:] for a in acq),round(lat[0],2), v.str.contains("baseline",case=False).sum()])
print(pd.DataFrame(rows,columns="s c nev test so sotest ebtest on0 on1 eegdur motdur maxdt mindt nan acq lat0 base".split()).to_string())
E
python chk1.py
```

```
('sub-19', 'body', (21652, 5), (333724, 9), ['sub-19/ses-body/motion/sub-19_ses-body_task-Rotation_tracksys-HTCVive_motion.tsv'], ['headRigid_quat_w', 'headRigid_quat_x', 'headRigid_quat_y', 'headRigid_quat_z', 'headRigid_cart_x', 'headRigid_cart_y', 'headRigid_cart_z', 'Rigid_headRigid_PS_offset_yaw', 'HTCVive_latency'], ['1800-12-31T05:05:05.000', '1800-12-31T05:05:05.071'], 89.50693328124171, 3728.436920730142, 1000)
40
sub-06/ses-body/motion/sub-06_ses-body_task-Rotation_tracksys-HTCVive_motion.json 932 10e8a901e4a8ab616181f41e225b45cfc9fa8581
sub-06/ses-body/motion/sub-06_ses-body_task-Rotation_tracksys-HTCVive_motion.tsv 28287989 SHA256E-s28287989--5d534273a82c8774e0ea7710763abbeba98f67e50d346bc44ba76c07c1f9421d.tsv
sub-06/motion/sub-06_ses-body_task-Rotation_tracksys-HTCVive_motion.json 839 e561dedb1c6724693491d25eb88d5a92142e0fe3
sub-06/motion/sub-06_ses-body_task-Rotation_tracksys-HTCVive_motion.tsv 28287989 SHA256E-s28287989--5d534273a82c8774e0ea7710763abbeba98f67e50d346bc44ba76c07c1f9421d.tsv
     s     c    nev  test   so  sotest  ebtest   on0     on1  eegdur  motdur   maxdt   mindt  nan                            acq      lat0  base
0    1   joy  21251   140  143     140     140   6.1  3448.9  3474.2  3474.4   0.017  0.0167    0            05:05.000/05:05.213  14332.05     0
1    1  body  21392   140  143     140     140   9.1  1846.5  1914.1  1913.8   1.966  0.0112    0  05:05.000/05:05.027/05:05.019  19698.31     0
2    2   joy  21277   140  143     140     140   7.9  3820.6  3831.0  3830.8   0.017  0.0167    0            05:05.000/05:05.379   9936.13     0
3    2  body  21242   140  143     140     140   8.4  3413.4  3424.5  3424.4   0.067  0.0112    0  05:05.000/05:05.034/05:05.015  15932.30     0
4    3   joy  21332   140  143     140     140  14.2  2941.3  2958.6  2958.0   0.017  0.0167    0            05:05.000/05:05.566  22289.88     0
5    3  body  21297   140  143     140     140   8.6  2433.9  2441.0  2441.4   0.067  0.0112    0  05:05.000/05
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > chk2.py <<'E'
import pickle,numpy as np,pandas as pd,re
from multiprocessing import Pool
def trials(ev):
    v=ev.value.astype(str).values; o=ev.onset.values; T=[];cur=None
    for i,s in enumerate(v):
        m=re.match(r"(start_outward_rotation|end_outward_rotation|start_back_rotation|end_back_rotation):(.*),(test|learn),(?:learn:)?(\d+),(clock|anticlock),(fast|slow),(-?[\d.]+)",s)
        if m:
            k=m[1]
            if k=="start_outward_rotation": cur=dict(type=m[3],nr=int(m[4]),dir=m[5],speed=m[6],ang=float(m[7]));T.append(cur)
            cur[k]=o[i]; last=k
        elif s.startswith("posori:") and cur is not None:
            n=re.findall(r"-?\d+\.?\d*(?:e-?\d+)?",s); cur["p_"+last]=float(n[3])
    return pd.DataFrame(T)
def yaw(m):
    q=m.iloc[:,:4].values.copy(); f=np.cumprod(np.r_[1,np.where((q[1:]*q[:-1]).sum(1)<0,-1,1)]); q*=f[:,None]
    w,x,y,z=q.T
    return np.degrees(np.unwrap(np.arctan2(2*(w*z+x*y),1-2*(y*y+z*z))))
def f(a):
    s,c=a; d=pickle.load(open(f"c/sub-{s:02d}_{c}.pkl","rb")); T=trials(d["ev"]); m=d["m"]; lat=m.iloc[:,-1].values
    acq=pd.to_datetime(d["scans"].acq_time); mi=[i for i,n in enumerate(d["scans"].filename) if "VIRPos" in n or "HTCVive" in n][0]
    off=(acq[mi]-acq[0]).total_seconds() if 1 else 0
    t=lat-lat[0]; Y=yaw(m)
    # lag search: wrapped diff between posori and motion yaw
    P=[];TT=[]
    for k in ["start_outward_rotation","end_outward_rotation","start_back_rotation","end_back_rotation"]:
        if "p_"+k in T: g=T["p_"+k].notna(); P+=T["p_"+k][g].tolist();TT+=T[k][g].tolist()
    P=np.array(P);TT=np.array(TT)
    L=np.arange(-1.5,1.5,.01); best={}
    for sg in (1,-1):
        r=[]
        for l in L:
            y=np.interp(TT+l,t,Y); z=np.exp(1j*np.radians(P-sg*y)); mu=z.mean(); r.append(np.median(np.abs(np.degrees(np.angle(z*np.conj(mu/abs(mu)))))))
        j=int(np.argmin(r)); best[sg]=(round(L[j],2),round(r[j],3),round(r[int(np.argmin(abs(L)))],3),round(r[int(np.argmin(abs(L+off)))],3))
    return s,c,len(T),T.end_back_rotation.notna().sum(),len(P),round(off,3),best
with Pool(4) as p:
    for r in p.imap(f,[(s,c) for s in range(1,21) for c in ("joy","body")]): print(r)
d=pickle.load(open("c/sub-18_body.pkl","rb"));print(trials(d["ev"]).head(8).to_string())
E
python chk2.py
```

```
/tmp/claude-1001/chk2.py:32: RuntimeWarning: Mean of empty slice
  y=np.interp(TT+l,t,Y); z=np.exp(1j*np.radians(P-sg*y)); mu=z.mean(); r.append(np.median(np.abs(np.degrees(np.angle(z*np.conj(mu/abs(mu)))))))
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:136: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
/tmp/claude-1001/chk2.py:32: RuntimeWarning: invalid value encountered in scalar divide
  y=np.interp(TT+l,t,Y); z=np.exp(1j*np.radians(P-sg*y)); mu=z.mean(); r.append(np.median(np.abs(np.degrees(np.angle(z*np.conj(mu/abs(mu)))))))
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:4110: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/chk2.py:32: RuntimeWarning: Mean of empty slice
  y=np.interp(TT+l,t,Y); z=np.exp(1j*np.radians(P-sg*y)); mu=z.mean(); r.append(np.median(np.abs(np.degrees(np.angle(z*np.conj(mu/abs(mu)))))))
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:136: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
/tmp/claude-1001/chk2.py:32: RuntimeWarning: invalid value encountered in scalar divide
  y=np.interp(TT+l,t,Y); z=np.exp(1j*np.radians(P-sg*y)); mu=z.mean(); r.append(np.median(np.abs(np.degrees(np.angle(z*np.conj(mu/abs(mu)))))))
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:4110: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/chk2.py:32: RuntimeWarning: Mean of empty slice
  y=np.interp(TT+l,t,Y); z=np.exp(1j*np.radians(P-sg*y)); mu=z.mean(); r.append(np.median(np.abs(np.degrees(np.angle(z*np.conj(mu/abs(mu)))))))
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:136: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > beh.py <<'E'
import pickle,numpy as np,pandas as pd,re,scipy.stats as ss,itertools
from chk2b import trials,yaw
from multiprocessing import Pool
def f(a):
    s,c=a; d=pickle.load(open(f"c/sub-{s:02d}_{c}.pkl","rb")); T=trials(d["ev"]); m=d["m"]; lat=m.iloc[:,-1].values
    acq=pd.to_datetime(d["scans"].acq_time); mi=[i for i,n in enumerate(d["scans"].filename) if "VIRPos" in n or "HTCVive" in n][0]
    t=lat-lat[0]+(acq[mi]-acq[0]).total_seconds(); Y=yaw(m)
    y=lambda x:np.interp(x,t,Y)
    T["ya"]=y(T.start_outward_rotation); T["yb"]=[Y[(t>=o-.2)&(t<=o)].mean() for o in T.start_outward_rotation]
    T["ye"]=y(T.end_back_rotation);T["ymax"]=y(T.start_back_rotation); T["yo"]=y(T.end_outward_rotation)
    T["s"]=s;T["c"]=c; return T[T.type=="test"]
def rm(d,fac):  # d array subjects x a x b...; returns effects
    n=d.shape[0]; out={}
    k=d.shape[1:]
    def con(m): 
        h=np.linalg.qr(np.c_[np.ones(m),np.eye(m)[:,:m-1]])[0][:,1:]; return h
    for r in range(1,len(k)+1):
        for cmb in itertools.combinations(range(len(k)),r):
            M=np.ones((1,1))
            for i in range(len(k)): M=np.kron(M,con(k[i]) if i in cmb else np.ones((k[i],1))/np.sqrt(k[i]))
            z=d.reshape(n,-1)@M; p=z.shape[1]; mu=z.mean(0); S=np.atleast_2d(np.cov(z.T))
            F=n*(mu@mu)/p/(np.trace(S)/p); df1,df2=p,p*(n-1); eps=1;pm=1
            if p>1:
                W=np.linalg.det(S)/(np.trace(S)/p)**p; ff=1-(2*p*p+p+2)/(6*p*(n-1)); chi=-(n-1)*ff*np.log(W); pm=ss.chi2.sf(chi,p*(p+1)/2-1)
                eps=np.trace(S)**2/(p*np.sum(S*S))
            e=eps if pm<.05 else 1
            out["x".join(fac[i] for i in cmb)]=dict(F=F,df=(df1*e,df2*e),p=ss.f.sf(F,df1*e,df2*e),eta=F*df1/(F*df1+df2),mauchly=pm)
    return out
if __name__=="__main__":
    with Pool(4) as p: T=pd.concat(p.map(f,[(s,c) for s in range(1,21) if s!=8 for c in ("body","joy")]),ignore_index=True)
    T.to_pickle("T.pkl"); print(T.groupby(["c","dir","speed"]).size()); print(T[(T.s==3)&(T.c=="joy")].ang.value_counts().sort_index().to_dict()); print(T.groupby(["s","c"]).ang.apply(lambda a:a.isin([67,112]).sum()).unique())
    sg=np.where(T.dir=="clock",1,-1)
    print("outward",((T.ymax-T.ya)*sg-T.ang).describe())
    for init in ("ya","yb"):
        T["e"]=-sg*(T.ye-T[init]); T["cat"]=np.select([T.ang.between(30,60),T.ang.between(75,105),T.ang.between(120,150)],[45,90,135],0)
        for rule in ("abs","signed","none"):
            G=T[T.cat>0].copy(); g=G.groupby(["s","c"]).e
            a=G.e.abs(); ga=a.groupby([G.s,G.c])
            ok=(a<=ga.transform("mean")+3*ga.transform("std")) if rule=="abs" else ((G.e-g.transform("mean")).abs()<=3*g.transform("std")) if rule=="signed" else a>=0
            V=G[ok]; n=V.groupby(["c","s"]).size()
            print("=====",init,rule,n["body"].mean(),n["joy"].mean(), a.max())
            A=V.assign(a=V.e.abs()).pivot_table(index="s",columns=["c","dir","cat"],values="a"); 
            o=[(c,d,e) for c in("body","joy") for d in("clock","anticlock") for e in(45,90,135)]
            X=A[o].values.reshape(19,2,2,3); m=X.mean(2); print(np.round(m.mean(0),2).tolist(),np.round(m.std(0,ddof=1),2).tolist()); P=V.assign(a=V.e.abs()).groupby(["c","cat"]).a.mean(); 
            pool=V.assign(a=V.e.abs()).pivot_table(index="s",columns=["c","cat"],values="a").mean(); print("pooled",pool.round(2).tolist())
            for k,v in rm(X,["cond","dir","ecc"]).items(): print("abs",k,{q:np.round(w,4) for q,w in v.items()})
            w=lambda a,b:round(ss.wilcoxon(a,b).pvalue,5)
            print("physVjoy",[w(m[:,0,i],m[:,1,i]) for i in range(3)],"joy pairs 45-90,45-135,90-135",[w(m[:,1,i],m[:,1,j]) for i,j in((0,1),(0,2),(1,2))],"phys",[w(m[:,0,i],m[:,0,j]) for i,j in((0,1),(0,2),(1,2))])
            S=V.pivot_table(index="s",columns=["c","dir","cat"],values="e")[o].values.reshape(19,2,2,3)
            print("signed",np.round(S.mean(0),2).tolist(),S.mean((0,1,2)))
            for k,v in rm(S,["cond","dir","ecc"]).items(): print("sgn",k,{q:np.round(w,4) for q,w in v.items()})
            print("t body v joy [dir][ecc]",[[round(ss.ttest_rel(S[:,0,i,j],S[:,1,i,j]).pvalue,4) for j in range(3)] for i in range(2)])
E
sed 's/^with Pool.*$/if 0:/; /^d=pickle/d' chk2.py > chk2b.py; python beh.py
```

```
c     dir        speed
body  anticlock  fast     665
                 slow     665
      clock      fast     665
                 slow     665
joy   anticlock  fast     665
                 slow     665
      clock      fast     665
                 slow     665
dtype: int64
{30.0: 4, 33.0: 4, 36.0: 4, 39.0: 4, 42.0: 4, 45.0: 4, 48.0: 4, 51.0: 4, 54.0: 4, 57.0: 4, 60.0: 4, 67.0: 4, 75.0: 4, 78.0: 4, 81.0: 4, 84.0: 4, 87.0: 4, 90.0: 4, 93.0: 4, 96.0: 4, 99.0: 4, 102.0: 4, 105.0: 4, 112.0: 4, 120.0: 4, 123.0: 4, 126.0: 4, 129.0: 4, 132.0: 4, 135.0: 4, 138.0: 4, 141.0: 4, 144.0: 4, 147.0: 4, 150.0: 4}
[8]
outward count    5320.000000
mean      -14.287068
std        12.616118
min      -340.077803
25%       -16.308158
50%       -14.389107
75%       -12.499748
max       213.465963
[... 122 more lines not kept]
```

**Agent**

Behaviour closely matches the paper: all six mean errors are within tolerance. Next I'll fetch the toolboxes the claims file pins, for the movement detector, clustering and ERSP details.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p bp; cd bp; B=https://raw.githubusercontent.com/BeMoBIL/bemobil-pipeline/4161fd5f; curl -s "https://api.github.com/repos/BeMoBIL/bemobil-pipeline/git/trees/4161fd5f?recursive=1" | python3 -I -c "import json,sys;[print(t['path']) for t in json.load(sys.stdin)['tree'] if any(k in t['path'].lower() for k in ('motion_startstop','cluster','precluster','time_frequency','ersp','epoch','dipfit','reject'))]" | tee list.txt | head -60
for f in $(grep "\.m$" list.txt); do curl -s "$B/$f" -o $(basename $f); done; ls -la | head -40
grep -v "^\s*$" bemobil_detect_motion_startstops.m | head -230
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > beh2.py <<'E'
import numpy as np,pandas as pd,scipy.stats as ss
from beh import rm
T=pd.read_pickle("T.pkl"); sg=np.where(T.dir=="clock",1,-1); T["e0"]=-sg*(T.ye-T.ya); T["w"]=(T.e0+180)%360-180
print("n |e|>180:",(T.e0.abs()>180).groupby([T.c]).sum().to_dict())
o=[(c,d,e) for c in("body","joy") for d in("clock","anticlock") for e in(45,90,135)]
T["cat"]=np.select([T.ang.between(30,60),T.ang.between(75,105),T.ang.between(120,150)],[45,90,135],0)
for wr in("e0","w"):
  for base in ("132","140"):
    for rule in("abs","signed","abs3sd0"):
        G=T if base=="140" else T[T.cat>0]; G=G.copy(); G["e"]=G[wr]; k=[G.s,G.c]; a=G.e.abs(); g=a.groupby(k); h=G.e.groupby(k)
        ok={"abs":a<=g.transform("mean")+3*g.transform("std"),"signed":(G.e-h.transform("mean")).abs()<=3*h.transform("std"),"abs3sd0":a<=3*g.transform("std")}[rule]
        V=G[ok&(G.cat>0)]; n=V.groupby(["c","s"]).size()
        A=V.assign(a=V.e.abs()).pivot_table(index="s",columns=["c","dir","cat"],values="a")[o].values.reshape(19,2,2,3); S=V.pivot_table(index="s",columns=["c","dir","cat"],values="e")[o].values.reshape(19,2,2,3)
        ra=rm(A,["c","d","e"]);rs=rm(S,["c","d","e"])
        print(wr,base,rule,"n",[(round(n[c].mean(),1),round(n[c].std(),1)) for c in("body","joy")],"abs",A.mean((0,2)).round(2).tolist(),"Fc %.1f p_ce %.4f"%(ra["c"]["F"],ra["cxe"]["p"]),"signed",S.mean((0,1,2)).round(2),"p_d %.3f p_ce %.4f p_cde %.3f"%(rs["d"]["p"],rs["cxe"]["p"],rs["cxdxe"]["p"]))
E
python beh2.py
```

```
n |e|>180: {'body': 9, 'joy': 17}
e0 132 abs n [(np.float64(130.3), np.float64(0.9)), (np.float64(129.7), np.float64(0.7))] abs [[6.83, 7.82, 12.51], [14.62, 19.35, 23.46]] Fc 25.9 p_ce 0.0335 signed [ 7.74  3.81 -6.46] p_d 0.010 p_ce 0.0002 p_cde 0.037
e0 132 signed n [(np.float64(130.8), np.float64(0.7)), (np.float64(130.5), np.float64(1.2))] abs [[6.89, 7.89, 12.7], [14.67, 19.43, 24.04]] Fc 27.8 p_ce 0.0264 signed [ 7.79  3.9  -6.44] p_d 0.016 p_ce 0.0001 p_cde 0.084
e0 132 abs3sd0 n [(np.float64(126.4), np.float64(4.1)), (np.float64(125.0), np.float64(2.8))] abs [[6.51, 7.56, 11.55], [13.84, 18.54, 21.06]] Fc 23.8 p_ce 0.0211 signed [ 7.18  3.43 -5.49] p_d 0.014 p_ce 0.0046 p_cde 0.165
e0 140 abs n [(np.float64(130.3), np.float64(0.8)), (np.float64(129.8), np.float64(0.7))] abs [[6.86, 7.82, 12.51], [14.62, 19.35, 23.51]] Fc 26.3 p_ce 0.0302 signed [ 7.75  3.81 -6.51] p_d 0.010 p_ce 0.0002 p_cde 0.046
e0 140 signed n [(np.float64(130.9), np.float64(0.7)), (np.float64(130.5), np.float64(1.1))] abs [[6.94, 7.89, 12.73], [14.67, 19.43, 24.02]] Fc 27.6 p_ce 0.0254 signed [ 7.82  3.9  -6.4 ] p_d 0.016 p_ce 0.0002 p_cde 0.103
e0 140 abs3sd0 n [(np.float64(126.7), np.float64(4.1)), (np.float64(125.0), np.float64(2.8))] abs [[6.55, 7.6, 11.62], [13.84, 18.54, 21.06]] Fc 23.7 p_ce 0.0213 signed [ 7.19  3.43 -5.47] p_d 0.016 p_ce 0.0045 p_cde 0.145
w 132 abs n [(np.float64(130.1), np.float64(1.0)), (np.float64(129.8), np.float64(0.8))] abs [[6.68, 7.73, 12.19], [14.36, 19.26, 23.07]] Fc 30.4 p_ce 0.0146 signed [ 6.5   3.02 -6.53] p_d 0.010 p_ce 0.0002 p_cde 0.033
w 132 signed n [(np.float64(130.9), np.float64(0.9)), (np.float64(130.6), np.float64(1.2))] abs [[6.74, 7.82, 12.51], [14.41, 19.34, 23.65]] Fc 32.5 p_ce 0.0134 signed [ 6.56  3.12 -6.58] p_d 0.015 p_ce 0.0008 p_cde 0.046
w 132 abs3sd0 n [(np.float64(124.4), np.float64(2.7)), (np.float64(124.2), np.float64(2.2))] abs [[6.35, 7.35, 10.67], [13.16, 18.01, 20.02]] Fc 37.2 p_ce 0.0085 signed [ 6.59  2.43 -5.31] p_d 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; uv pip install -q numba; cat > mov.py <<'E'
import pickle,numpy as np,pandas as pd,scipy.signal as sg
from chk2b import trials
from numba import njit
from multiprocessing import Pool
FS=100.
@njit
def detect(d,coarse,nb,nmin,bp,i0,i1):
    st=[];en=[];mv=False;last=-1;i=i0;fine=0.;s=0
    while i<=i1-nb-1:
        step=1
        if not mv:
            if d[i]>coarse:
                w=d[i:i+nb+1]; fine=(w.min()+.05*(w.max()-w.min())) if bp else .05*w.max()
                j=i
                while d[j]>fine and j>last+1: j-=1
                s=j; mv=True; step=1
        else:
            if d[i]<fine:
                mv=False;last=i
                if (i-1-s)>nmin: st.append(s);en.append(i-1)
        i+=step
    return np.array(st),np.array(en)
def motion(d):
    m=d["m"].values; lat=m[:,-1]; acq=pd.to_datetime(d["scans"].acq_time); mi=[i for i,n in enumerate(d["scans"].filename) if "VIRPos" in n or "HTCVive" in n][0]
    t=lat-lat[0]+(acq[mi]-acq[0]).total_seconds(); q=m[:,:4].copy(); q*=np.cumprod(np.r_[1,np.where((q[1:]*q[:-1]).sum(1)<0,-1,1)])[:,None]
    g=np.arange(t[0],t[-1],1/FS); q=np.stack([np.interp(g,t,c) for c in q.T],1)
    h=sg.firwin(int(FS*.55)*2+1,6,fs=FS); q=sg.oaconvolve(np.pad(q,((len(h)//2,)*2,(0,0)),mode="edge"),h[:,None],mode="valid",axes=0)
    w,x,y,z=q.T; Y=np.degrees(np.unwrap(np.arctan2(2*(w*z+x*y),1-2*(y*y+z*z)))); return g,Y,np.abs(np.gradient(Y)*FS)
def f(s):
    M={c:motion(pickle.load(open(f"c/sub-{s:02d}_{c}.pkl","rb"))) for c in("body","joy")}; out=[]
    both=np.quantile(np.r_[M["body"][2],M["joy"][2]],.65)
    for c in M:
        g,Y,v=M[c]; T=trials(pickle.load(open(f"c/sub-{s:02d}_{c}.pkl","rb"))["ev"]); T=T[T.type=="test"]
        for cn,th in(("cond",np.quantile(v,.65)),("both",both)):
            for bp in(0,1):
                st,en=detect(v,th,int(2*FS),.285*FS,bool(bp),0,len(v)); ts=g[st];te=g[en]
                for r in T.itertuples():
                    so=r.start_outward_rotation; eo=r.end_outward_rotation
                    i=np.searchsorted(ts,so); k=np.searchsorted(te,so)
                    on=ts[i] if i<len(ts) else np.inf; fo=te[k] if k<len(te) else np.inf
                    a=lambda p,q:np.ptp(Y[(g>=p)&(g<=q)]) if q>p else 0.
                    o=dict(s=s,c=c,th=cn,bp=bp,dir=r.dir,ang=r.ang,so=so,eo=eo,on=on,off=te[i] if i<len(te) else np.inf,first_off=fo<on,rpre=a(so-.5,so),rpre2=a(so-.2,so),rmov=a(so,min(on,eo)),mk=((ts>=so-.2)&(ts<=so)).any() or ((te>=so-.2)&(te<=so)).any())
                    if on<eo and o["off"]<np.inf:
                        vv=v[st[i]:en[i]+1]; o["ed"]=np.percentile(vv,np.arange(10,101,10))
                    out.append(o)
    return out
if __name__=="__main__":
    with Pool(4) as p: R=pd.DataFrame(sum(p.map(f,[s for s in range(1,21) if s!=8]),[]))
    R.to_pickle("R.pkl")
    from beh import rm
    for (th,bp),G in R.groupby(["th","bp"]):
        bad=(G.rpre>5)|(G.rmov>5)|G.first_off|(G.on>=G.eo)
        V=G[~bad].assign(rt=lambda d:d.on-d.so); n=V.groupby(["c","s"]).size().unstack(0)
        print(th,bp,"reasons",{c:[int(x) for x in ((g.rpre>5).sum(),(g.rmov>5).sum(),g.first_off.sum(),(g.on>=g.eo).sum())] for c,g in G.groupby("c")},"n",n.mean().round(1).to_dict(),n.std().round(1).to_dict())
        A=V.pivot_table(index="s",columns=["c","dir"],values="rt")[[("body","clock"),("body","anticlock"),("joy","clock"),("joy","anticlock")]].values.reshape(-1,2,2)
        print("  RT",A.mean((0,2)).round(3),A.mean(2).std(0,ddof=1).round(2),"cells",A.mean(0).round(3).tolist(),{k:(round(float(v["F"]),2),round(float(v["p"]),4)) for k,v in rm(A,["c","d"]).items()})
        D=G[(~G.first_off)&(G.on<G.eo)].assign(du=lambda d:d.off-d.on); ok=(D.du>.5)&(D.du<15)&~D.mk&(D.rpre2<=5); D=D[ok]
        E=D.groupby(["c","s"]).ed.apply(lambda e:np.mean(np.stack(e.values),0)); print("  dur",D.groupby(["c","s"]).du.mean().groupby("c").mean().round(2).to_dict(),"n",D.groupby(["c","s"]).size().groupby("c").mean().round(1).to_dict()); 
        for c in("body","joy"): print("   ",c,np.mean(np.stack(E[c].values),0).round(1))
E
time python mov.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/bp; grep -v "^\s*$" bemobil_load_time_frequency_data_of_cluster.m | sed -n '60,330p'; grep -v "^\s*%" bemobil_precluster.m | grep -v "^\s*$"; grep -v "^\s*%" bemobil_create_multivariate_data_from_cluster_solutions.m| grep -v "^\s*$"; grep -v "^\s*%" bemobil_clustering_rank_solutions.m | grep -v "^\s*$"; grep -v "^\s*%" bemobil_repeated_clustering.m| grep -v "^\s*$"
```

```
both 0 reasons {'body': [258, 387, 376, 67], 'joy': [186, 49, 22, 8]} n {'body': 105.9, 'joy': 127.9} {'body': 22.0, 'joy': 19.8}
  RT [0.477 1.135] [0.22 0.31] cells [[0.497, 0.457], [1.12, 1.149]] {'c': (72.31, 0.0), 'd': (0.15, 0.7003), 'cxd': (3.53, 0.0767)}
  dur {'body': 3.83, 'joy': 3.98} n {'body': 111.6, 'joy': 132.4}
    body [ 5.7  8.  10.  12.  14.3 17.1 20.5 24.9 30.3 38.4]
    joy [ 8.4 11.7 14.  16.1 18.4 21.4 25.3 29.1 31.7 32.6]
both 1 reasons {'body': [258, 791, 307, 5], 'joy': [186, 849, 19, 8]} n {'body': 85.8, 'joy': 88.4} {'body': 19.9, 'joy': 19.1}
  RT [0.558 1.233] [0.23 0.31] cells [[0.583, 0.533], [1.212, 1.254]] {'c': (71.05, 0.0), 'd': (0.05, 0.8295), 'cxd': (5.41, 0.0319)}
  dur {'body': 1.57, 'joy': 2.06} n {'body': 104.1, 'joy': 129.2}
    body [ 8.2 10.1 11.8 13.4 15.2 17.3 19.7 22.4 25.8 29.6]
    joy [14.1 16.9 19.1 21.1 23.1 25.4 27.6 29.2 30.  30.5]
cond 0 reasons {'body': [258, 405, 361, 71], 'joy': [186, 57, 20, 13]} n {'body': 105.6, 'joy': 127.5} {'body': 21.6, 'joy': 19.8}
  RT [0.479 1.134] [0.22 0.31] cells [[0.497, 0.46], [1.12, 1.149]] {'c': (71.23, 0.0), 'd': (0.08, 0.7853), 'cxd': (3.52, 0.0771)}
  dur {'body': 3.8, 'joy': 3.98} n {'body': 112.3, 'joy': 132.1}
    body [ 5.7  8.  10.1 12.1 14.4 17.2 20.6 24.9 30.4 38.5]
    joy [ 8.4 11.7 14.  16.1 18.4 21.4 25.3 29.1 31.7 32.7]
cond 1 reasons {'body': [258, 822, 296, 5], 'joy': [186, 848, 17, 13]} n {'body': 84.8, 'joy': 88.3} {'body': 18.5, 'joy': 18.4}
  RT [0.559 1.23 ] [0.23 0.31] cells [[0.584, 0.535], [1.207, 1.254]] {'c': (72.83, 0.0), 'd': (0.0, 0.9497), 'cxd': (6.7, 0.0185)}
  dur {'body': 1.58, 'joy': 2.05} n {'body': 104.3, 'joy': 129.1}
    body [ 8.3 10.2 11.9 13.5 15.3 17.4 19.8 22.6 26.1 29.9]
    joy [14.1 16.8 19.1 21.  23.  25.3 27.5 29.2 30.  30.5]
[... 5 more lines not kept]
```

```
else
                filename_saveBadEpochIndices= 'epochs_cleaning';
                load([filepath filename_saveBadEpochIndices]);
                epoch_rejection_auto_cleaning(bad_epochs) = 2;
            end
            epoch_rejections_ersp = epoch_rejection_auto_cleaning + epoch_rejections_ersp;
%             fprintf('Check rejections only: %d\n', sum(epoch_rejections_ersp==1))
%             
%             fprintf('Auto rejections only: %d\n', sum(epoch_rejections_ersp==2))
%             
%             fprintf('Overlapping rejections: %d\n', sum(epoch_rejections_ersp==3))
        end
    catch
        warning('Epoch rejection based on automatic cleaning failed! Using all epochs for ERSP and baseline...')
        do_auto_epoch_cleaning = 0;
    end
    time_frequency_data_of_all_subjects(subject_count) = bemobil_load_time_frequency_data_single_subject(input_path, subject, subject_comps, epochs_info,...
        timewarp_name, trial_normalization, times, timeIndices, freqs, freqIndices, baseline_start_end, experiment_conditions_to_plot,...
        epoch_rejections_ersp, epoch_rejections_baseline);
end
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > vel.py <<'E'
import pickle,numpy as np,pandas as pd,re
R=pd.read_pickle("R.pkl"); G=R[(R.th=="cond")&(R.bp==0)&(~R.first_off)&(R.on<R.eo)].copy(); G["du"]=G.off-G.on; G["sph"]=G.eo-G.so
G["v10"]=[e[-1] for e in G.ed]; G["rel"]=G.off-G.eo
print(G.groupby("c")[["du","sph","rel","v10"]].describe().T.to_string())
print(G.groupby(["c",pd.cut(G.ang,[0,65,70,110,115,160])])[["du","sph","rel","v10"]].mean())
print("frac off before sphere stop",(G.rel<-.1).groupby(G.c).mean())
d=pickle.load(open("c/sub-18_joy.pkl","rb"));v=d["ev"].value.astype(str); m=v[v.str.startswith("current_angle")].str.extract(r"current_angle:(-?[\d.]+),speed_at_angle:([\d.]+)").astype(float); m["t"]=d["ev"].onset[m.index]; print(m[1].describe()); print(m.iloc[300:420:6].to_string())
from mov import motion
g,Y,V=motion(d); print("num vel over same", [(round(float(a),1),round(float(np.interp(a,g,V)),1)) for a in m.t.iloc[300:420:6]])
# timing check mean nominal dt
E
python vel.py
```

```
c                 body          joy
du  count  2299.000000  2627.000000
    mean      3.750017     3.970091
    std       2.385324     2.347940
    min       0.290000     0.370000
    25%       1.950000     2.025000
    50%       3.020000     3.630000
    75%       5.170000     5.700000
    max      12.320000    12.190000
sph count  2299.000000  2627.000000
    mean      7.164594     7.202671
    std       2.941023     2.940899
    min       2.398005     2.398997
    25%       4.434996     4.433999
    50%       7.161003     7.169019
    75%       9.909984     9.916012
    max      12.381005    12.382002
rel count  2299.000000  2627.000000
    mean     -2.795719    -2.073591
    std       2.936850     2.456397
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; date -u; cat > e0.py <<'E'
import json,pandas as pd,numpy as np,requests,time,io
from concurrent.futures import ThreadPoolExecutor
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
U={f["filename"]:f["urls"][0] for f in fs}; S={f["filename"]:f for f in fs}
p="sub-03/ses-body/eeg/sub-03_ses-body"
ch=pd.read_csv(U[p+"_task-Rotation_channels.tsv"],sep="\t");el=pd.read_csv(U[p+"_electrodes.tsv"],sep="\t")
print(ch.iloc[[0,1,31,32,33,64,96,128,129,130,150,156,157,158,159]].to_string());print(el.to_string())
same=[];bad=[]
E={}
for s in range(1,21):
    for c in("body","joy"):
        n=f"sub-{s:02d}/ses-{c}/eeg/sub-{s:02d}_ses-{c}_electrodes.tsv"; E[s,c]=S[n]["id"]
import collections; cc=collections.defaultdict(list); [cc[v].append(k) for k,v in E.items()]; print(list(cc.values()))
n=p+"_task-Rotation_eeg.eeg"; u=U[n]; print(u)
def g(r):
    for k in range(5):
        x=requests.get(u,headers={"Range":f"bytes={r[0]}-{r[1]}"},timeout=60)
        if x.status_code==206: return x.content
for nt in(4,16):
    t=time.time(); sz=16*2**20; n0=32
    with ThreadPoolExecutor(nt) as ex: b=b"".join(ex.map(g,[(i*sz,(i+1)*sz-1) for i in range(n0)]))
    print(nt,len(b)/1e6/(time.time()-t),"MB/s")
X=np.frombuffer(b[:len(b)//640*640],"<f4").reshape(-1,160); print(X.shape, np.round(X[:200000].std(0)[:40],1), np.round(X[:200000].std(0)[120:],1), X[:3,:6], X.mean(0)[:8])
np.save("x03.npy",X[:400000])
E
python e0.py
curl -s "https://api.github.com/repos/sccn/dipfit/git/trees/master?recursive=1" | python3 -I -c "
import json,sys;d=json.load(sys.stdin);print(d['sha']);[print(t['path'],t.get('size')) for t in d['tree'] if 'standard_BEM' in t['path']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; uv pip install -q onnxruntime 2>&1 | tail -1; python - <<'E'
import requests,io,scipy.io as sio,numpy as np
b=requests.get("https://raw.githubusercontent.com/sccn/dipfit/11b264a49322bf1805d659d2415deb65dde39c80/standard_BEM/standard_vol.mat").content
open("vol.mat","wb").write(b); m=sio.loadmat("vol.mat",squeeze_me=True,struct_as_record=False); v=m["vol"]; print(v._fieldnames)
for b in np.atleast_1d(v.bnd): print(b._fieldnames,b.pnt.shape,b.tri.shape,b.pnt.min(0),b.pnt.max(0),b.tri.min())
print(v.cond,getattr(v,"mat",np.zeros(0)).shape,[getattr(v,k,None) for k in ("type","skin_surface","source","skin","brain")])
E
pip download amica-python --no-deps -d x 2>&1 | tail -1
cat > s1.py <<'E'
import os
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import json,numpy as np,pandas as pd,requests,time,scipy.signal as sg,scipy.linalg as la,sys,resource
from concurrent.futures import ThreadPoolExecutor
fs_=json.load(open("files.json"))["data"]["snapshot"]["files"]; U={f["filename"]:(f["urls"][0],f["size"]) for f in fs_}
KEEP=np.r_[0:156,159]; Q=4; FSR=250.
def get(u,a,b):
    for k in range(6):
        try:
            x=requests.get(u,headers={"Range":f"bytes={a}-{b-1}"},timeout=60)
            if x.status_code==206 and len(x.content)==b-a: return x.content
        except requests.RequestException: pass
        time.sleep(1+k)
    raise IOError(u)
def read250(s,c,nt=4):
    u,size=U[f"sub-{s:02d}/ses-{c}/eeg/sub-{s:02d}_ses-{c}_task-Rotation_eeg.eeg"]; fb=640; n=size//fb; step=20000
    h=sg.firwin(81,110,fs=1000).astype("f4"); H=len(h)//2; out=np.empty((len(KEEP),n//Q+1),"f4")[:,:(n+Q-1)//Q]
    def one(i0):
        a=max(0,i0-H); b=min(n,i0+step+H); x=np.frombuffer(get(u,a*fb,b*fb),"<f4").reshape(-1,160)[:,KEEP]
        x=np.pad(x,((H-(i0-a),max(0,i0+step+H-b)),(0,0)),mode="edge")
        y=sg.upfirdn(h,x.T,1,1,axis=1)[:,2*H:2*H+step][:,::Q]; k=i0//Q; m=min(y.shape[1],out.shape[1]-k); out[:,k:k+m]=y[:,:m]
    with ThreadPoolExecutor(nt) as ex: list(ex.map(one,range(0,n,step)))
    return out
if __name__=="__main__":
    t=time.time(); X=read250(18,"body"); print(X.shape,time.time()-t); np.save("X18b.npy",X); t=time.time(); X=read250(18,"joy"); print(X.shape,time.time()-t); np.save("X18j.npy",X); print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
python s1.py
```

```
['bnd', 'cond', 'mat', 'type']
['pnt', 'tri'] (500, 3) (996, 3) [ -88 -119  -72] [ 88  89 102] 1
['pnt', 'tri'] (1000, 3) (1996, 3) [ -75 -111  -69] [77 82 90] 1
['pnt', 'tri'] (1500, 3) (2996, 3) [ -71 -108  -63] [74 77 86] 1
[0.33000001 0.004125   0.33000001] (3000, 3000) ['dipoli', None, None, None, None]
Successfully downloaded amica-python
(157, 425610) 14.630090951919556
(157, 558180) 19.32564878463745
0.897968
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s2.py <<'E'
import os
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import numpy as np,scipy.signal as sg,scipy.linalg as la,json,pandas as pd,time,sys
fs_=json.load(open("files.json"))["data"]["snapshot"]["files"]; U={f["filename"]:f["urls"][0] for f in fs_}
def elec(s):
    e=pd.read_csv(U[f"sub-{s:02d}/ses-body/eeg/sub-{s:02d}_ses-body_electrodes.tsv"],sep="\t"); return e.name.tolist(),e[["x","y","z"]].values
def hp(X):  # paper: order 827 at 250 Hz, pass-band edge 1 Hz, Hamming: transition 3.3/827*250=1.0 -> cutoff .5
    h=sg.firwin(827,.5,fs=250,pass_zero=False).astype("f4")
    for i in range(len(X)): X[i]=sg.oaconvolve(np.pad(X[i]-X[i].mean(),413,mode="edge"),h,mode="valid")
    return X
def spline(src,dst,reg=1e-5,m=4,n=50):
    c=np.linalg.lstsq(np.c_[2*src,np.ones(len(src))],(src**2).sum(1),rcond=None)[0][:3]
    u=lambda p:(p-c)/np.linalg.norm(p-c,axis=1,keepdims=True); from numpy.polynomial.legendre import legval
    co=np.r_[0,[(2*k+1)/(k*(k+1))**m for k in range(1,n)]]/(4*np.pi); G=legval(u(src)@u(src).T,co)+reg*np.eye(len(src))*1; g=legval(u(dst)@u(src).T,co)
    N=len(src); A=np.block([[G,np.ones((N,1))],[np.ones((1,N)),np.zeros((1,1))]]); return np.hstack([g,np.ones((len(dst),1))])@np.linalg.pinv(A)[:,:N]
def badch(X,P,neck):
    nw=X.shape[1]//1250; W=X[:,:nw*1250].reshape(len(X),nw,1250)
    sd=np.median(W.std(2),1); z=np.log(sd+1e-6); 
    b,a=sg.butter(4,[1/125,40/125],"band"); idx=np.arange(0,nw,max(1,nw//60)); S=sg.filtfilt(b,a,W[:,idx].astype("f8"),axis=2)
    D=np.linalg.norm(P[:,None]-P[None],axis=2); bad=sd<1
    for it in range(4):
        C=np.zeros((len(X),len(idx)))
        for i in range(len(X)):
            nb=[j for j in np.argsort(D[i]) if j!=i and not bad[j]][:6]; w=1/D[i,nb]; y=np.tensordot(w/w.sum(),S[nb],1); x=S[i]
            C[i]=((x-x.mean(1,keepdims=True))*(y-y.mean(1,keepdims=True))).mean(1)/(x.std(1)*y.std(1)+1e-9)
        cm=np.median(C,1); rz=np.zeros(len(X))
        for g in(neck,~neck): q=z[g&~bad]; rz[g]=(z[g]-np.median(q))/(1.4826*np.median(abs(q-np.median(q))))
        new=bad|(rz>4)|(rz<-5)|(cm<np.where(neck,.3,.6))
        if (new==bad).all(): break
        bad=new
    return bad,cm,rz
if __name__=="__main__":
    t=time.time(); nm,P=elec(18); neck=np.array([n.startswith("n") and n!="n32" for n in nm]); Xs=[]
    bb=[]
    for c in "bj":
        X=hp(np.load(f"X18{c}.npy")); b,cm,rz=badch(X,P,neck); print(c,b.sum(),[nm[i] for i in np.where(b)[0]],np.round(cm[b],2),np.round(rz[b],1),np.round(np.percentile(cm[~neck],[5,10,25,50]),2),np.round(np.percentile(cm[neck],[5,25,50]),2),time.time()-t); Xs.append(X); bb.append(b)
    bad=bb[0]|bb[1]; print("union",bad.sum()); X=np.concatenate(Xs,1); X[bad]=(spline(P[~bad],P[bad])@X[~bad]).astype("f4"); X-=X.mean(0)
    # segments
    n=X.shape[1]//250; r=np.log(X[:,:n*250].reshape(157,n,250).std(2)+1e-6).mean(0); med=np.median(r); mad=1.4826*np.median(abs(r-med)); z=(r-med)/mad; m2=np.log(X[~neck][:,:n*250].reshape((~neck).sum(),n,250).std(2)+1e-6); print("segz pct",np.percentile(z,[1,50,80,90,95,99]),"frac>3",(z>3).mean(),"body frac",time.time()-t)
    np.savez("P18.npz",X=X,bad=bad,z=z)
E
python s2.py
cat > ica.py <<'E'
import os,sys
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]=sys.argv[1]
import numpy as np,time,resource; from picard import picard; 
d=np.load("P18.npz");X=d["X"];z=d["z"];rank=157-int(d["bad"].sum())-1; good=np.repeat(z<3,250); idx=np.where(good)[0]; rng=np.random.default_rng(0); nf=int(sys.argv[2]); idx=np.sort(rng.choice(idx,nf,replace=False)); Y=X[:,idx].astype(sys.argv[3])
C=np.cov(Y); w,V=np.linalg.eigh(C); w=w[::-1][:rank];V=V[:,::-1][:,:rank]; K=(V/np.sqrt(w)).T; Z=(K@Y).astype(sys.argv[3]); print(rank,w[[0,-1]]); 
t=time.time(); r=picard(Z,ortho=False,extended=True,whiten=False,centering=True,max_iter=int(sys.argv[4]),tol=1e-4,w_init=np.eye(rank),verbose=0,return_n_iter=True,fastica_it=int(sys.argv[5]) or None,random_state=0); print(r[-1],time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6); np.savez("W18_%s_%s.npz"%(sys.argv[3],sys.argv[4]),W=r[1]@K)
E
(timeout 150 python ica.py 2 300000 float64 20 0 2>&1 | tail -3) & (timeout 150 python ica.py 2 300000 float32 20 0 2>&1|tail -3); wait
```

```
/tmp/claude-1001/s2.py:27: RuntimeWarning: divide by zero encountered in divide
  for g in(neck,~neck): q=z[g&~bad]; rz[g]=(z[g]-np.median(q))/(1.4826*np.median(abs(q-np.median(q))))
/tmp/claude-1001/s2.py:27: RuntimeWarning: invalid value encountered in divide
  for g in(neck,~neck): q=z[g&~bad]; rz[g]=(z[g]-np.median(q))/(1.4826*np.median(abs(q-np.median(q))))
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:3862: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in divide
  ret = ret.dtype.type(ret / rcount)
b 65 ['g1', 'g3', 'g4', 'g7', 'g8', 'g16', 'g25', 'g28', 'g29', 'g32', 'y5', 'y9', 'y10', 'y22', 'y23', 'y27', 'r29', 'r30', 'r31', 'r32', 'w1', 'w2', 'w3', 'w4', 'w5', 'w6', 'w19', 'w20', 'w21', 'w25', 'w26', 'w27', 'w28', 'w29', 'w30', 'w31', 'w32', 'n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n7', 'n8', 'n9', 'n10', 'n11', 'n12', 'n13', 'n14', 'n15', 'n16', 'n17', 'n18', 'n19', 'n20', 'n21', 'n22', 'n23', 'n24', 'n25', 'n26', 'n27', 'n28'] [ 0.93  0.76  0.35  0.37  0.6  -0.02  0.61  0.61  0.41  0.09  0.72  0.1
  0.43  0.18 -0.01  0.31  0.9   0.81  0.65  0.52  0.07  0.51  0.54  0.89
  0.54  0.07  0.8   0.13  0.15  0.03  0.01  0.67  0.94  0.79  0.01  0.02
  0.03  0.68  0.01  0.02 -0.01 -0.02  0.01  0.77  0.59  0.01  0.    0.29
  0.01  0.    0.02  0.62  0.58  0.18  0.01 -0.01 -0.02  0.75  0.6   0.49
  0.31 -0.    0.02  0.5   0.75] [ 0.1  0.8  2.2  1.7  2.6  0.7  2.6  2.1  1.1  0.9  0.5  1.9  1.3  1.8
  1.9  1.3 -0.1  0.1  0.8  0.4  6.5  0.6  1.2  0.3  1.3 -4.5  0.5  3.1
  2.5 -4.6 -4.6  0.7  0.2  0.4 -4.5 -4.6 -4.6  nan  nan  nan  nan  nan
  nan  nan  nan  nan  nan  nan  nan  nan  nan  nan  nan  nan  nan  nan
  nan  nan  nan  nan  nan  nan  nan  nan  nan] [0.04 0.17 0.7  0.9 ] [-0.02  0.01  0.02] 1.9048378467559814
j 46 ['g3', 'g4', 'g7', 'g8', 'g16', 'g27', 'g29', 'g30', 'g32', 'y9', 'y2
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > q.py <<'E'
import numpy as np,scipy.signal as sg
from s1 import get,U,KEEP
from multiprocessing import Pool
from s2 import elec
def f(a):
    s,c=a; u,size=U[f"sub-{s:02d}/ses-{c}/eeg/sub-{s:02d}_ses-{c}_task-Rotation_eeg.eeg"]; n=size//640; S=[]
    for q in np.linspace(.1,.9,6):
        i=int(n*q); x=np.frombuffer(get(u,i*640,(i+10000)*640),"<f4").reshape(-1,160).T; b,aa=sg.butter(4,[1/500,40/500],"band"); S.append(sg.filtfilt(b,aa,x.astype("f8"),axis=1).std(1))
    return s,c,np.median(S,0),elec(s)[0]==elec(1)[0]
if __name__=="__main__":
    with Pool(4) as p: R=p.map(f,[(s,c) for s in range(1,21) for c in("body","joy")],chunksize=1)
    for s,c,m,o in R:
        g=lambda a,b:"%5.1f"%np.median(m[a:b])
        print(s,c,o,"med scalp",g(0,128),"neck",g(128,156),"n<.5uV",(m[KEEP]<.5).sum(),"n<2",(m[KEEP]<2).sum(),">100",(m[KEEP]>100).sum(),"N29-32",m[156:160].round(2))
E
python q.py
```

```
1 body True med scalp   7.9 neck  13.9 n<.5uV 4 n<2 4 >100 0 N29-32 [0.34 0.36 0.36 4.46]
1 joy True med scalp   6.5 neck  13.1 n<.5uV 5 n<2 5 >100 0 N29-32 [0.36 0.35 0.34 3.88]
2 body True med scalp   7.5 neck  14.3 n<.5uV 1 n<2 1 >100 0 N29-32 [0.37 0.39 0.36 5.17]
2 joy True med scalp   7.7 neck  13.8 n<.5uV 0 n<2 3 >100 3 N29-32 [0.36 0.33 0.37 3.53]
3 body True med scalp  10.3 neck  15.6 n<.5uV 0 n<2 2 >100 5 N29-32 [0.36 0.36 0.35 4.45]
3 joy True med scalp   8.8 neck  15.0 n<.5uV 0 n<2 2 >100 6 N29-32 [0.39 0.38 0.36 4.83]
4 body True med scalp  12.9 neck  31.4 n<.5uV 0 n<2 1 >100 2 N29-32 [0.35 0.34 0.36 5.74]
4 joy True med scalp   7.8 neck  19.1 n<.5uV 1 n<2 5 >100 1 N29-32 [0.36 0.34 0.34 4.77]
5 body True med scalp   9.5 neck  12.7 n<.5uV 0 n<2 0 >100 0 N29-32 [0.34 0.34 0.35 6.35]
5 joy True med scalp   8.2 neck  11.8 n<.5uV 0 n<2 0 >100 0 N29-32 [0.35 0.34 0.35 6.27]
6 body True med scalp   6.9 neck  14.5 n<.5uV 1 n<2 3 >100 1 N29-32 [0.39 0.41 0.39 3.09]
6 joy True med scalp   5.6 neck  11.6 n<.5uV 1 n<2 10 >100 0 N29-32 [0.34 0.34 0.35 2.88]
7 body True med scalp  11.2 neck  19.6 n<.5uV 7 n<2 7 >100 3 N29-32 [0.35 0.34 0.37 6.04]
7 joy True med scalp   9.7 neck  17.4 n<.5uV 6 n<2 7 >100 7 N29-32 [0.34 0.35 0.35 6.52]
8 body True med scalp   9.7 neck  12.2 n<.5uV 5 n<2 7 >100 3 N29-32 [0.35 0.37 0.35 4.67]
8 joy True med scalp   8.4 neck  10.1 n<.5uV 6 n<2 10 >100 0 N29-32 [0.34 0.36 0.34 4.69]
9 body True med scalp   8.4 neck  17.3 n<.5uV 1 n<2 1 >100 0 N29-32 [0.37 0.39 0.36 5.06]
9 joy True med scalp   6.3 neck  18.8 n<.5uV 2 n<2 12 >100 0 N29-32 [0.35 0.35 0.35 3.1 ]
10 body True med scalp  10.7 neck  17.9 n<.5uV 1 n<2 1 >100 3 N29-32 [0.41 0.41 0.41 6.58]
10 joy True med scalp   8.9 neck  14.8 n<.5uV 2 n<2 5 >100 0 N29-32 [0.37 0.36 0.37 6.27]
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > eegh.py <<'E'
import os
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(k,"1")
import numpy as np,scipy.signal as sg,time
def badch(X,P,neck,thr=.7,thr_neck=.4):
    nw=X.shape[1]//1250; W=X[:,:nw*1250].reshape(len(X),nw,1250); sd=np.median(W.std(2),1); z=np.log(sd+1e-6)
    b,a=sg.butter(4,[1/125,40/125],"band"); idx=np.unique(np.linspace(0,nw-1,60).astype(int)); S=sg.filtfilt(b,a,W[:,idx].astype("f8"),axis=2); S-=S.mean(2,keepdims=True)
    D=np.linalg.norm(P[:,None]-P[None],axis=2); flat=sd<1; rz=np.zeros(len(X))
    for g in(neck,~neck): q=z[g&~flat]; rz[g]=(z[g]-np.median(q))/(1.4826*np.median(abs(q-np.median(q))))
    amp=(abs(rz)>4)&~flat; bad=flat|amp; lim=np.where(neck,thr_neck,thr)
    while True:
        cm=np.full(len(X),np.nan); NB={}
        for i in np.where(~bad)[0]:
            nb=[j for j in np.argsort(D[i]) if j!=i and not bad[j]][:6]; NB[i]=nb; w=1/D[i,nb]; y=np.tensordot(w/w.sum(),S[nb],1)
            cm[i]=np.median((S[i]*y).sum(1)/np.sqrt((S[i]**2).sum(1)*(y**2).sum(1)+1e-9))
        off=[i for i in NB if cm[i]<lim[i]]
        if not off: break
        rel=cm-lim; new=[i for i in off if rel[i]<=min(rel[j] for j in NB[i])]; bad[new]=True
        if not new: break
    return bad,dict(flat=int(flat.sum()),amp=int(amp.sum()),corr=int((bad&~flat&~amp).sum()))
def infomax(Z,maxit=200,tol=1e-3,m=7,verbose=0,ch=8192,W=None):
    """Extended infomax by preconditioned L-BFGS (the algorithm of Picard, Ablin et al. 2018), float32, in blocks."""
    N,T=Z.shape; W=np.eye(N) if W is None else W.copy(); sgn=np.ones(N); sub=slice(0,T,10)
    def ev(W,sgn):
        G=np.zeros((N,N));L=0.;W4=W.astype("f4");d1=np.zeros(N);y2=np.zeros(N)
        ld=np.linalg.slogdet(W)[1]; lc=np.zeros(N)
        for i in range(0,T,ch):
            Y=W4@Z[:,i:i+ch]; A=np.tanh(Y); Ps=Y+sgn[:,None].astype("f4")*A; G+=Ps@Y.T; d1+=(A*A).sum(1); y2+=(Y*Y).sum(1)
            a=np.abs(Y); lc+=(a+np.log1p(np.exp(-2*a))).sum(1)
        G/=T; d=1-d1/T; y2/=T; yt=(np.diag(G)-y2)*sgn
        return -ld+(sgn*lc/T).sum()+.5*y2.sum(), G-np.eye(N), 1+sgn*d, y2, d*y2-yt
    def hess(W,sgn):
        Y=W.astype("f4")@Z[:,sub]; A=np.tanh(Y); D=1+sgn[:,None]*(1-A*A); return (D.astype("f4")@(Y*Y).T).astype("f8")/Y.shape[1]
    L,G,d,y2,cr=ev(W,sgn); S=[];R=[];
    for it in range(maxit):
        ns=np.where(-cr>=0,-1.,1.)*-1; ns=np.sign(cr); ns[ns==0]=1
        if (ns!=sgn).any(): sgn=ns; S=[];R=[]; L,G,d,y2,cr=ev(W,sgn)
        gn=np.abs(G).max()
        if verbose and it%20==0: print(it,round(float(L),4),"%.2e"%gn,int((sgn<0).sum()),flush=True)
        if gn<tol: break
        H=hess(W,sgn); al=.5*(H+H.T-np.sqrt((H-H.T)**2+4)); fix=np.where(al<.01,.01-al,0); H=H+fix
        sol=lambda g:(H.T*g-g.T)/(H*H.T-1)
        q=G.copy();as_=[]
        for s,r in zip(S[::-1],R[::-1]): rho=1/(r*s).sum(); a=rho*(s*q).sum(); as_.append((a,rho)); q-=a*r
        q=sol(q)
        for (s,r),(a,rho) in zip(zip(S,R),as_[::-1]): b=rho*(r*q).sum(); q+=s*(a-b)
        D=-q; st=1.; ok=False
        for ls in range(8):
            Wn=(np.eye(N)+st*D)@W; Ln,Gn,dn,yn,crn=ev(Wn,sgn)
            if Ln<L: ok=True;break
            st/=2
        if not ok:
            if S: S=[];R=[];continue
            break
        s=st*D;r=Gn-G
        if (s*r).sum()>0: S.append(s);R.append(r);S=S[-m:];R=R[-m:]
        W,L,G,d,y2,cr=Wn,Ln,Gn,dn,yn,crn
    return W,it,gn,sgn
E
cat > t1.py <<'E'
import eegh,numpy as np,time; from s2 import elec,hp,spline
t=time.time(); nm,P=elec(18); neck=np.array([n.startswith("n") and n!="n32" for n in nm]); 
bb=[]
for c in "bj":
    X=hp(np.load(f"X18{c}.npy")); t1=time.time(); bad,i=eegh.badch(X,P,neck); print(c,bad.sum(),i,[nm[k] for k in np.where(bad)[0]],time.time()-t1); bb.append(bad); np.save(f"H18{c}.npy",X)
# ica test on rank ~87 data
d=np.load("P18.npz");X=d["X"];z=d["z"];rank=157-int(d["bad"].sum())-1; idx=np.where(np.repeat(z<2,250))[0]; idx=idx[::max(1,len(idx)//300000)][:300000]; Y=X[:,idx].astype("f4"); Y-=Y.mean(1,keepdims=True); w,V=np.linalg.eigh(np.cov(Y)); w=w[::-1][:rank];V=V[:,::-1][:,:rank]; Z=((V/np.sqrt(w)).T@Y).astype("f4"); t=time.time(); W,it,g,s=eegh.infomax(Z,40,verbose=1); print("ica",it,g,(s<0).sum(),time.time()-t)
E
timeout 110 python t1.py
```

```
b 68 {'flat': 14, 'amp': 1, 'corr': 53} ['g1', 'g3', 'g4', 'g7', 'g8', 'g11', 'g16', 'g23', 'g25', 'g26', 'g27', 'g28', 'g29', 'g30', 'g31', 'g32', 'y5', 'y9', 'y10', 'y18', 'y22', 'y23', 'y27', 'r3', 'r31', 'r32', 'w1', 'w2', 'w3', 'w4', 'w5', 'w6', 'w9', 'w20', 'w21', 'w22', 'w23', 'w24', 'w25', 'w26', 'w27', 'w28', 'w29', 'w30', 'w31', 'w32', 'n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n7', 'n8', 'n9', 'n10', 'n12', 'n13', 'n14', 'n15', 'n18', 'n19', 'n20', 'n21', 'n25', 'n26', 'n27', 'n28'] 1.0361931324005127
j 37 {'flat': 6, 'amp': 4, 'corr': 27} ['g3', 'g4', 'g7', 'g8', 'g16', 'g23', 'g25', 'g26', 'g27', 'g29', 'g30', 'g31', 'g32', 'y5', 'y9', 'y10', 'y18', 'y22', 'y23', 'y27', 'r3', 'r31', 'r32', 'w2', 'w6', 'w26', 'w27', 'w30', 'w31', 'w32', 'n2', 'n4', 'n6', 'n10', 'n18', 'n25', 'n26'] 0.9292740821838379
0 134.2028 6.05e-01 0
20 127.4419 6.82e-02 0
ica 39 0.013998275553385398 0 44.41007876396179
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; lscpu | grep -i "model name\|avx" | cut -c1-400 | head -3; cat > pf.py <<'E'
import os
os.environ["OMP_NUM_THREADS"]="1";os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np,time
from numba import njit
N=138;ch=4096;Z=np.random.randn(N,ch).astype("f4");W=np.random.randn(N,N).astype("f4")
def tm(f,n=30):
    f();t=time.perf_counter(); [f() for _ in range(n)]; return (time.perf_counter()-t)/n*1e3
Y=W@Z
print("gemm",tm(lambda:W@Z),"gemmT",tm(lambda:Y@Z.T),"tanh",tm(lambda:np.tanh(Y)),"exp",tm(lambda:np.exp(Y)),"log",tm(lambda:np.log(abs(Y))),"log1p",tm(lambda:np.log1p(abs(Y))),"mul",tm(lambda:Y*Y), "abs", tm(lambda: abs(Y)),"sum",tm(lambda:Y.sum(1)))
@njit(fastmath=True)
def th(Y,A,lc,d1,y2):
    for i in range(Y.shape[0]):
        l=np.float32(0);d=np.float32(0);q=np.float32(0)
        for j in range(Y.shape[1]):
            y=Y[i,j]; e=np.exp(-np.float32(2)*abs(y)); a=(np.float32(1)-e)/(np.float32(1)+e); l+=abs(y)+np.log(np.float32(1)+e); A[i,j]=a if y>0 else -a; d+=a*a; q+=y*y
        lc[i]+=l;d1[i]+=d;y2[i]+=q
A=np.empty_like(Y);z=np.zeros(N,"f4"); print("numba",tm(lambda:th(Y,A,z,z,z)))
E
python pf.py; uv pip install -q icc-rt 2>&1 | tail -1; numba -s 2>/dev/null | grep -i svml; python pf.py
```

```
Model name:                              AMD EPYC 7763 64-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc rep_good nopl tsc_reliable nonstop_tsc cpuid extd_apicid aperfmperf tsc_known_freq pni pclmulqdq ssse3 fma cx16 pcid sse4_1 sse4_2 movbe popcnt aes xsave avx f16c rdrand hypervisor lahf_lm cmp_legacy 
gemm 2.84256990000055 gemmT 1.8939096000015827 tanh 2.4333323999978043 exp 1.710645733335999 log 2.0344933333338604 log1p 3.3262237999982367 mul 1.0278292666650182 abs 0.9906173999979727 sum 0.11045343333838294
numba 10.076820866667427
__SVML Information__
SVML State, config.USING_SVML                 : False
SVML Library Loaded                           : False
llvmlite Using SVML Patched LLVM              : False
SVML Operational                              : False
gemm 2.841776399994463 gemmT 1.9502672333373994 tanh 2.420773233332814 exp 1.7048439000063809 log 2.0227049666649086 log1p 3.3358998666623547 mul 1.016612466666326 abs 0.9957711999959429 sum 0.12151913333582343
numba 10.102612633333289
Shell cwd was reset to
```

**Agent**

Next is the forward model and dipole fit, then I'll assemble the whole per-subject worker. I'm developing on sub-05, which has clean channels.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > dip.py <<'E'
import os
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ.setdefault(k,"1")
import numpy as np,scipy.io as sio,mne,io
from scipy.optimize import least_squares,minimize
from scipy.spatial import cKDTree
mne.set_log_level("ERROR")
def head(b):
    v=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)["vol"]; out=[]
    for bd,i,s in zip(v.bnd,(4,3,1),(.33,.0042,.33)):
        tr=bd.tri.astype(int)-1; rr=bd.pnt.astype(float)/1000
        vol=np.einsum("ij,ij->i",rr[tr[:,0]],np.cross(rr[tr[:,1]],rr[tr[:,2]])).sum()/6
        if vol<0: tr=tr[:,::-1]
        o=dict(rr=rr,tris=tr,np=len(rr),ntri=len(tr),id=i,sigma=s,coord_frame=5); mne.surface.complete_surface_info(o,copy=False); out.append(o)
    bem=mne.make_bem_solution(out); return dict(sol=bem["solution"],rr=np.concatenate([o["rr"] for o in out])*1000,mult=bem["source_mult"],skin=out[0]["rr"]*1000,tris=out[0]["tris"],nn=out[0]["nn"],bem=bem)
def project(p,V,F):
    """nearest point on the mesh, as triangle and barycentric weights"""
    a=V[F[:,0]];e0=V[F[:,1]]-a;e1=V[F[:,2]]-a; n=np.cross(e0,e1); n/=np.linalg.norm(n,axis=1,keepdims=True); cen=V[F].mean(1); t=cKDTree(cen).query(p,k=40)[1]; W=np.zeros((len(p),len(V))); d=np.zeros(len(p))
    for i,q in enumerate(p):
        best=(1e9,)
        for f in t[i]:
            r=q-a[f]; A=np.c_[e0[f],e1[f]]; u,v=np.linalg.lstsq(A,r,rcond=None)[0]; u,v=max(u,0),max(v,0)
            if u+v>1: u,v=u/(u+v),v/(u+v)
            dd=np.linalg.norm(r-A@[u,v])
            if dd<best[0]: best=(dd,f,u,v)
        d[i],f,u,v=best; W[i,F[f]]+=[1-u-v,u,v]
    return W,d
def coreg(P,neck,V):
    q=np.c_[-P[:,1],P[:,0],P[:,2]]; T=cKDTree(subdiv(V)); from scipy.spatial.transform import Rotation as R
    f=lambda x:(q*(1+x[6:9]))@R.from_euler("xyz",x[:3]).as_matrix().T+np.array([0,-20,-48])+x[3:6]*100
    res=lambda x:np.r_[T.query(f(x)[~neck])[0],np.sqrt((~neck).sum())*np.r_[x[:3]/.1*3,x[3:6]/.1*3,x[6:9]/.1*3]*.3]
    x=least_squares(res,np.zeros(9),diff_step=1e-3).x; return f(x),x,np.mean(T.query(f(x)[~neck])[0])
def subdiv(M):
    V,F=M; return np.concatenate([V[F]@0*0 if 0 else (V[F[:,0]]*a+V[F[:,1]]*b+V[F[:,2]]*(1-a-b)) for a in np.linspace(0,1,6) for b in np.linspace(0,1-a,max(2,int(round((1-a)*5))+1))])
class Fwd:
    def __init__(s,H,E):
        W,s.dist=project(E,H["skin"],H["tris"]); n=len(H["skin"]); s.S=W@H["sol"][:n]; s.S=s.S-s.S.mean(0); s.H=H; s.S*=1
        s.S=s.S*np.repeat(H["mult"],[len(x["rr"]) for x in H["bem"]["surfs"]])[None] if H["mult"].size==3 else s.S
    def lf(s,r):  # r (n,3) -> n, nel, 3
        d=s.H["rr"][None]-np.atleast_2d(r)[:,None]; v=d/np.maximum(np.linalg.norm(d,axis=2,keepdims=True),3)**3; return np.einsum("ek,nkc->nec",s.S,v,optimize=True)
def fit(fw,M,grid,Lg):
    """M: nel x nic. returns pos (MNI mm), rv"""
    M=M-M.mean(0); M=M/np.linalg.norm(M,axis=0); Qg=np.linalg.qr(Lg)[0]; ex=(np.einsum("nec,em->ncm",Qg,M,optimize=True)**2).sum(1); pos=[];rv=[]
    for j in range(M.shape[1]):
        m=M[:,j]
        def c(r):
            q=np.linalg.qr(fw.lf(r)[0])[0]; pen=max(0,np.linalg.norm((r-[0,-15,0])/[110,130,110])-1)*10; return 1-((q.T@m)**2).sum()+pen
        o=minimize(c,grid[ex[:,j].argmax()],method="Nelder-Mead",options=dict(initial_simplex=grid[ex[:,j].argmax()]+np.r_[np.zeros((1,3)),np.eye(3)*6],xatol=.5,fatol=1e-5,maxiter=120)); pos.append(o.x);rv.append(o.fun)
    return np.array(pos),np.array(rv)
def mni2tal(p):
    p=np.atleast_2d(p); u=np.array([[.99,0,0],[0,.9688,.046],[0,-.0485,.9189]]); l=np.array([[.99,0,0],[0,.9688,.042],[0,-.0485,.839]]); return np.where(p[:,2:]>=0,p@u.T,p@l.T)
E
cat > t2.py <<'E'
import numpy as np,time,dip; from s2 import elec
t=time.time();H=dip.head(open("vol.mat","rb").read());print("bem",time.time()-t,H["sol"].shape,H["mult"])
# check against MNE forward
import mne
for s in (3,5,18):
    nm,P=elec(s);neck=np.array([n.startswith("n") and n!="n32" for n in nm]);E,x,d=dip.coreg(P,neck,(H["skin"],H["tris"]));print(s,x.round(3),"dist",d, E[[0,13,156]].round(0))
fw=dip.Fwd(H,E); print("max proj dist",fw.dist[~neck].max(),fw.dist[neck].max())
g=np.stack(np.meshgrid(np.arange(-80,81,8),np.arange(-112,90,8),np.arange(-64,97,8),indexing="ij"),-1).reshape(-1,3).astype(float)
ins=mne.surface._CheckInside(dict(rr=H["skin"]/1000,tris=H["tris"],nn=H["nn"],np=len(H["skin"]),ntri=len(H["tris"])))(g/1000*1.0); g=g[ins]; print(len(g))
t=time.time(); L=fw.lf(g) if len(g)<2000 else np.concatenate([fw.lf(g[i:i+200]) for i in range(0,len(g),200)]); print("lf",L.shape,time.time()-t)
info=mne.create_info([f"E{i}" for i in range(157)],250.,"eeg"); W,_=dip.project(E,H["skin"],H["tris"]); info.set_montage(mne.channels.make_dig_montage({f"E{i}":e/1000 for i,e in enumerate(W@H["skin"])},coord_frame="head"))
rr=np.array([[30,-60,30],[0,-45,10],[-40,10,40.]])
src=mne.setup_volume_source_space(pos=dict(rr=rr/1000,nn=np.tile([0,0,1.],(3,1))),sphere_units="m"); 
fwd=mne.make_forward_solution(info,mne.Transform("head","mri",np.eye(4)),src,H["bem"],mindist=0); G=fwd["sol"]["data"].reshape(157,3,3).transpose(1,0,2); G=G-G.mean(1,keepdims=True); mine=fw.lf(rr)
for i in range(len(G)): print("corr",np.corrcoef(G[i].ravel(),mine[i].ravel())[0,1],(G[i].ravel()@mine[i].ravel())/(mine[i].ravel()@mine[i].ravel()))
r=np.array([20,-50,25.]); M=fw.lf(r)[0]@np.array([[1,0,.3],[0,1,.2],[.5,0,1]]); M+=.1*M.std()*np.random.default_rng(0).standard_normal(M.shape); t=time.time(); print(dip.fit(fw,M,g,L),time.time()-t)
E
python t2.py
```

```
bem 11.175736427307129 (3000, 3000) [6.06060606 5.98444045 5.98444045]
3 [-0.019 -0.01  -0.01   0.025  0.029 -0.015  0.015 -0.034 -0.006] dist 3.2383295267272207 [[-76. -14. -73.]
 [ -6.  83. -24.]
 [  0. -12.  98.]]
5 [-0.01  -0.042  0.021 -0.035 -0.032 -0.003  0.03  -0.012 -0.042] dist 3.12077937836208 [[-77.  -9. -72.]
 [-13.  79. -25.]
 [  5.  -2.  96.]]
18 [ 0.007 -0.049  0.     0.033 -0.034  0.064 -0.019  0.004 -0.049] dist 2.8112561061397723 [[-83. -12. -64.]
 [-14.  83. -26.]
 [  2.  -6.  96.]]
max proj dist 8.398415642781785 59.23456550209539
7358
lf (7358, 157, 3) 0.9799718856811523
corr 1.0 79577.47154594767
corr 0.9999999999999999 79577.47154594766
corr 1.0 79577.47154594767
(array([[ 21.05736518, -48.43297896,  25.1620767 ],
       [ 19.36251478, -49.72784605,  24.81859939],
       [ 19.49080549, -49.54842491,  25.49336143]]), array([0.01086848, 0.01018779, 0.00822305])) 0.10061097145080566
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/bp; date -u; grep -v "^\s*$" bemobil_reject_continuous.m | sed -n '1,45p'; grep -v "^\s*$" bemobil_reject_epochs.m | grep -v "^\s*%" | sed -n '1,120p'; grep -v "^\s*$" bemobil_load_time_frequency_data_single_IC.m | sed -n '60,230p'; grep -n "squared_dev\|mean_rv\|posxyz" bemobil_dipoles.m; curl -s https://raw.githubusercontent.com/sccn/eeglab/develop/functions/studyfunc/std_preclust.m | grep -v "^%" | sed -n '150,420p'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import mne_icalabel,inspect
from mne_icalabel.iclabel import features,network
print(mne_icalabel.__version__); print([n for n,_ in inspect.getmembers(features,inspect.isfunction)]); print(inspect.getsource(features.get_iclabel_features)); print(inspect.getsource(features._retrieve_eeglab_icawinv)); print(inspect.getsource(features._compute_ica_activations)); print([ (n,str(inspect.signature(f))) for n,f in inspect.getmembers(network,inspect.isfunction)]); print(inspect.getsource(features._eeg_topoplot)[:1500]);print(inspect.getsource(features._eeg_rpsd)[:2500]);print(inspect.getsource(features._next_power_of_2));print(str(inspect.signature(features._eeg_autocorr_welch)))
E
```

```
0.10.0
['_compute_ica_activations', '_eeg_autocorr', '_eeg_autocorr_fftw', '_eeg_autocorr_welch', '_eeg_rpsd', '_eeg_rpsd_compute_psdmed', '_eeg_rpsd_constants', '_eeg_rpsd_format', '_eeg_topoplot', '_gdatav4', '_has_eeg_average_ref_proj', '_mne_to_eeglab_locs', '_next_power_of_2', '_resample', '_retrieve_eeglab_icawinv', '_topoplotFast', '_validate_inst_and_ica', 'check_version', 'get_iclabel_features', 'pol2cart', 'resample_poly', 'warn']
def get_iclabel_features(inst: BaseRaw | BaseEpochs, ica: ICA):
    """Generate the features for ICLabel neural network.

    Parameters
    ----------
    inst : Raw | Epochs
        MNE Raw/Epoch instance with data array in Volts.
    ica : ICA
        MNE ICA decomposition.

    Returns
    -------
    topo : array of shape (32, 32, 1, n_components)
        The topoplot feature.
    psd : array of shape (1, 100, 1, n_components)
        The psd feature.
    autocorr : array of shape (1, 100, 1, n_components)
        The autocorrelations feature. Depending on the length of the
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-170 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/blzs7h0bb.txt | sed -n '45,420p' | grep -v "fprintf\|disp(\|print"
```

```
% Outputs:
%   ALLEEG                  - complete EEGLAB data set structure
function EEG_epoched = bemobil_reject_epochs(EEG_epoched,fixed_threshold,weights,...
	use_max_epochs,max_epochs,use_kneepoint,kneepoint_offset,do_plot,do_reject)
means = squeeze(nanmean(EEG_epoched.data,2));
SDs = squeeze(nanstd(EEG_epoched.data,[],2));
mean_of_means = mean(abs(means));
SDs_of_means = std(means);
mean_of_SDs = mean(SDs);
SDs_of_SDs = std(SDs);
all_normalized_features = [...
	mean_of_means/median(mean_of_means)
	SDs_of_means/median(SDs_of_means)
	mean_of_SDs/median(mean_of_SDs)
	SDs_of_SDs/median(SDs_of_SDs)];
weighted_sum_features = sum(all_normalized_features .* weights(:));
sorted = sort(weighted_sum_features);
if use_kneepoint
	[n_remove, threshold] = iterative_outlier_removal(weighted_sum_features);
    kneepoint = length(weighted_sum_features)-n_remove;
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bp; grep -v "^\s*$" bemobil_compute_single_trial_ERSPs.m | grep -v "^\s*%" | sed -n '60,200p'; for r in timefreqfunc/newtimef.m sigprocfunc/timefreq.m timefreqfunc/timefreq.m; do curl -s https://raw.githubusercontent.com/sccn/eeglab/develop/functions/$r > $(basename $r).tmp; grep -n "cycles" $(basename $r).tmp | grep -v "^[0-9]*:%" | head -50; done
```

Result: the fetched text is not kept.

**Agent**

I have what I need, so I'm writing the helper module for the entry: loading, movement detection, the EEG stage, clustering, ERSP and RSA.

**Agent calls Bash**

```bash
mkdir -p entries/gramann-2021; cat > entries/gramann-2021/spotrot.py <<'E'
"""Loading and measures for OpenNeuro ds004460 (Gramann et al. 2021, full-body and joystick rotation).

Where the parameters come from. "M1" to "M6" are the methods in the opening comment of
claims/gramann-2021.yaml, which cites the paper (doi:10.1038/s41598-021-97749-8) and its supplement. "BP" is the
authors' toolbox, github.com/BeMoBIL/bemobil-pipeline at commit 4161fd5f. "Substitution" marks a step the
paper did by hand or with software not run here. "Standard choice" marks a detail that the paper does not give
and that is not expected to change an outcome.

Nothing is written to disk. Files are read over HTTP from the pinned snapshot, EEG in byte ranges.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
import gzip
import io
import itertools
import json
import re
import time
import warnings
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
import scipy.signal as sg
import scipy.stats as ss
from scipy.optimize import least_squares, minimize
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

PAPER = "gramann-2021"
DATASET, TAG = "ds004460", "1.1.0"
VOL_URL = ("https://raw.githubusercontent.com/sccn/dipfit/11b264a49322bf1805d659d2415deb65dde39c80/"
           "standard_BEM/standard_vol.mat")
SUBJECTS = [s for s in range(1, 21) if s != 8]   # sub-08 stopped after the first block of physR
CONDS = ("body", "joy")                          # physR, joyR
FS = 250.0                                       # EEG rate after decimation (standard choice; ERSPs go to 100 Hz)
FM = 100.0                                       # common rate of the motion data (standard choice)
BANDS = [(4, 6.5), (7, 9.5), (10, 12.5), (13, 15.5), (16, 18.5), (19, 21.5), (22, 24.5), (25, 27.5), (28, 30.5)]
EEG_ROWS = np.r_[0:156, 159]                     # rows N29 to N31 are spare inputs with no electrode
LEGEND = {"rsc": (8, -42, 18), "parietal": (44, -63, 23), "occipital": (9, -81, 20), "eye": (4, 46, -28),
          "neck": (54, -85, -10)}                # cluster centroids, legend of Figure 1E (Talairach)
ROI = np.array([0, -45, 10.0])                   # Methods, Repetitive clustering approach
_FILES = None


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


# ---------------------------------------------------------------- files

def files():
    """{path: dict(url, size, id)} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    global _FILES
    if _FILES is None:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
             % (DATASET, TAG))
        for k in range(6):
            try:
                r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=60).json()
                _FILES = {f["filename"]: dict(url=f["urls"][0], size=f["size"], id=f["id"])
                          for f in r["data"]["snapshot"]["files"] if f["urls"]}
                break
            except (requests.RequestException, KeyError, TypeError, ValueError):
                time.sleep(3 * (k + 1))
    return _FILES


def fetch(path_or_url, start=None, stop=None):
    """Bytes of a file (or of a range of it)."""
    url = path_or_url if path_or_url.startswith("http") else files()[path_or_url]["url"]
    h = {"Accept-Encoding": "identity"}
    if start is not None:
        h["Range"] = f"bytes={start}-{stop - 1}"
    for k in range(7):
        try:
            r = requests.get(url, headers=h, timeout=90, stream=True)
            if r.status_code in (200, 206):
                b = r.raw.read(decode_content=False)   # one motion file is served with a false gzip header
                if start is None or len(b) == stop - start:
                    return gzip.decompress(b) if start is None and b[:2] == b"\x1f\x8b" else b
        except Exception:
            pass
        time.sleep(1 + 2 * k)
    raise IOError(f"could not read {url}")


def read_tsv(path, **kw):
    return pd.read_csv(io.BytesIO(fetch(path)), sep="\t", **kw)


def stem(s, c, kind="eeg"):
    return f"sub-{s:02d}/ses-{c}/{kind}/sub-{s:02d}_ses-{c}"


def motion_path(s, c):
    return stem(s, c, "motion") + ("_task-Rotation_tracksys-HTCVive_motion.tsv" if c == "body"
                                   else "_task-Rotation_tracksys-VIRPos_motion.tsv")


# ---------------------------------------------------------------- trials and motion

_NUM = r"-?\d+\.?\d*(?:e-?\d+)?"
_TRIAL = re.compile(r"(start_outward_rotation|end_outward_rotation|start_back_rotation|end_back_rotation):"
                    r"(.*),(test|learn),(?:learn:)?(\d+),(clock|anticlock),(fast|slow),(-?[\d.]+)")


def trials(ev):
    """One row per trial from the marker strings: type, direction, speed, sphere end angle, times of the four
    phase markers, and p_<marker>, the yaw logged with the marker (absent in sub-01 and sub-02)."""
    T, cur, last = [], None, None
    for o, v in zip(ev.onset.values, ev.value.astype(str).values):
        m = _TRIAL.match(v)
        if m:
            last = m[1]
            if last == "start_outward_rotation":
                cur = dict(type=m[3], nr=int(m[4]), dir=m[5], speed=m[6], ang=float(m[7]))
                T.append(cur)
            cur[last] = o
        elif v.startswith("posori:") and cur is not None:
            cur["p_" + last] = float(re.findall(_NUM, v)[3])
    return pd.DataFrame(T).rename(columns=dict(start_outward_rotation="t0", end_outward_rotation="t1",
                                               start_back_rotation="t2", end_back_rotation="t3"))


def load_motion(s, c):
    """Raw head (physR) or view (joyR) stream: times on the EEG clock, quaternions w, x, y, z, positions.
    The clock offset is the difference of acq_time between the two rows of scans.tsv."""
    m = pd.read_csv(io.BytesIO(fetch(motion_path(s, c))), sep="\t", header=None, dtype=float).values
    sc = read_tsv(f"sub-{s:02d}/ses-{c}/sub-{s:02d}_ses-{c}_scans.tsv")
    a = pd.to_datetime(sc.acq_time)
    i = [k for k, n in enumerate(sc.filename) if "VIRPos" in n or "HTCVive" in n][0]
    off = (a[i] - a[0]).total_seconds()
    return m[:, -1] - m[0, -1] + off, m[:, :4], m[:, 4:7], off


def yaw_of(q):
    """Yaw in degrees about the vertical axis, unwrapped."""
    q = q * np.cumprod(np.r_[1, np.where((q[1:] * q[:-1]).sum(1) < 0, -1, 1)])[:, None]
    w, x, y, z = q.T
    return np.degrees(np.unwrap(np.arctan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))))


def yaw_velocity(t, q):
    """M1: 6 Hz zero-lag low-pass FIR on the quaternions, Euler yaw, absolute time derivative. The filter's
    length (1.1 s, Hamming) is a standard choice."""
    q = q * np.cumprod(np.r_[1, np.where((q[1:] * q[:-1]).sum(1) < 0, -1, 1)])[:, None]
    g = np.arange(t[0], t[-1], 1 / FM)
    q = np.stack([np.interp(g, t, c) for c in q.T], 1)
    h = sg.firwin(111, 6, fs=FM)
    q = sg.oaconvolve(np.pad(q, ((55, 55), (0, 0)), mode="edge"), h[:, None], mode="valid", axes=0)
    Y = yaw_of(q)
    return g, Y, np.abs(np.gradient(Y) * FM)


def detect(v, coarse, bp=False, buffer=2.0, min_dur=0.285):
    """M1 movement onsets and offsets (sample indices), the loop of BP's bemobil_detect_motion_startstops.m.
    Fine threshold: 5% of the maximum in the 2 s after the coarse crossing (Methods), or with bp=True the
    minimum plus 5% of the range there (BP)."""
    nb, nmin, n = int(buffer * FM), min_dur * FM, len(v)
    st, en, last, i = [], [], -1, 0
    above = np.flatnonzero(v > coarse)
    while True:
        k = np.searchsorted(above, i)
        if k == len(above) or above[k] > n - nb - 1:
            break
        i = above[k]
        w = v[i:i + nb + 1]
        fine = w.min() + 0.05 * (w.max() - w.min()) if bp else 0.05 * w.max()
        j = i
        while v[j] > fine and j > last + 1:
            j -= 1
        e = i
        while e < n and v[e] >= fine:
            e += 1
        if e >= n - nb:
            break
        if e - 1 - j > nmin:
            st.append(j)
            en.append(e - 1)
        last, i = e, e + 1
    return np.array(st, int), np.array(en, int)


def behaviour(s, conds=CONDS):
    """Trials of one participant with yaw at the markers and, for the four readings of M1, the first movement
    onset and its offset after the sphere. Returns (trials, {cond: (times, yaw, speed)})."""
    M, T = {}, {}
    for c in conds:
        t, q, _, off = load_motion(s, c)
        T[c] = trials(read_tsv(stem(s, c) + "_task-Rotation_events.tsv")).assign(s=s, c=c, off_clock=off)
        Yr = yaw_of(q)
        M[c] = (*yaw_velocity(t, q), t, Yr)
    both = np.quantile(np.concatenate([M[c][2] for c in conds]), 0.65)
    out = []
    for c in conds:
        g, Y, v, t, Yr = M[c]
        d = T[c][T[c].type == "test"].reset_index(drop=True)
        at = lambda x: np.interp(x, t, Yr)
        d["yaw0"], d["yaw3"] = at(d.t0), at(d.t3)
        d["yaw0b"] = [Yr[(t >= o - 0.2) & (t <= o)].mean() for o in d.t0]       # mean of the 200 ms baseline
        rng = lambda a, b: float(np.ptp(Y[(g >= a) & (g <= b)])) if b > a + 0.01 else 0.0
        for th, x in (("cond", np.quantile(v, 0.65)), ("both", both)):
            for bp in (False, True):
                st, en = detect(v, x, bp)
                a, b = g[st], g[en]
                r = []
                for o, e in zip(d.t0, d.t1):
                    i, k = np.searchsorted(a, o), np.searchsorted(b, o)
                    on = a[i] if i < len(a) else np.inf
                    of = b[i] if i < len(a) else np.inf
                    mk = bool(((a >= o - 0.2) & (a <= o)).any() or ((b >= o - 0.2) & (b <= o)).any())
                    ed = (np.percentile(v[st[i]:en[i] + 1], np.arange(10, 101, 10)) if on < e and np.isfinite(of)
                          else np.full(10, np.nan))
                    r.append((on, of, bool(k < len(b) and b[k] < on), rng(o, min(on, e)), mk, ed))
                n = f"{th}{'_bp' if bp else ''}"
                for q_, name in enumerate(("on", "off", "first_off", "rmov", "mark", "edges")):
                    d[f"{name}:{n}"] = [y[q_] for y in r]
        d["r500"] = [rng(o - 0.5, o) for o in d.t0]
        d["r200"] = [rng(o - 0.2, o) for o in d.t0]
        out.append(d)
    return pd.concat(out, ignore_index=True), {c: M[c][:3] for c in conds}


# ---------------------------------------------------------------- statistics of behaviour (M3)

def rm_anova(X, names):
    """Repeated measures ANOVA on an array (participant, factor 1, factor 2, ...). Greenhouse-Geisser degrees of
    freedom where Mauchly's test has p < 0.05, as SPSS reports them and as M3 says."""
    n, k, out = X.shape[0], X.shape[1:], {}
    con = lambda m: np.linalg.qr(np.c_[np.ones(m), np.eye(m)[:, :m - 1]])[0][:, 1:]
    for r in range(1, len(k) + 1):
        for cmb in itertools.combinations(range(len(k)), r):
            M = np.ones((1, 1))
            for i in range(len(k)):
                M = np.kron(M, con(k[i]) if i in cmb else np.ones((k[i], 1)) / np.sqrt(k[i]))
            z = X.reshape(n, -1) @ M
            p = z.shape[1]
            S = np.atleast_2d(np.cov(z.T))
            F = n * (z.mean(0) @ z.mean(0)) / np.trace(S)
            d1, d2, eps, pm = p, p * (n - 1), 1.0, 1.0
            if p > 1:
                W = np.linalg.det(S) / (np.trace(S) / p) ** p
                chi = -(n - 1) * (1 - (2 * p * p + p + 2) / (6 * p * (n - 1))) * np.log(W)
                pm = ss.chi2.sf(chi, p * (p + 1) / 2 - 1)
                if pm < 0.05:
                    eps = np.trace(S) ** 2 / (p * np.sum(S * S))
            out[" x ".join(names[i] for i in cmb)] = dict(
                F=float(F), df1=d1 * eps, df2=d2 * eps, p=float(ss.f.sf(F, d1 * eps, d2 * eps)),
                eta2p=float(F * d1 / (F * d1 + d2)), mauchly_p=float(pm))
    return pd.DataFrame(out).T


def wrap(x):
    return (np.asarray(x) + 180) % 360 - 180


CELLS = [(c, d, e) for c in CONDS for d in ("clock", "anticlock") for e in (45, 90, 135)]


def heading_error(T, start="yaw0", rule="abs", wrapped=True):
    """M2. Signed error, positive for an overshoot (sign inverted for anti-clockwise trials). Filler trials out;
    outliers out per participant and condition, rule "abs" (absolute error above mean + 3 SD) or "signed"
    (signed error beyond 3 SD of the mean). Returns the kept trials, with columns e and cat."""
    e = -np.where(T.dir == "clock", 1, -1) * (T.yaw3 - T[start])
    d = T.assign(e=wrap(e) if wrapped else e, cat=np.select(
        [T.ang.between(30, 60), T.ang.between(75, 105), T.ang.between(120, 150)], [45, 90, 135], 0))
    d = d[d.cat > 0]
    x = d.e.abs() if rule == "abs" else d.e
    g = x.groupby([d.s, d.c])
    dev = (x - g.transform("mean")) if rule == "abs" else (x - g.transform("mean")).abs()
    return d[dev <= 3 * g.transform("std")]


def cell_means(V, absolute=True):
    """Participant x condition (physR, joyR) x direction (clockwise, anti-clockwise) x eccentricity."""
    p = V.assign(a=V.e.abs() if absolute else V.e).pivot_table(index="s", columns=["c", "dir", "cat"], values="a")
    return p[CELLS].values.reshape(-1, 2, 2, 3)


# ---------------------------------------------------------------- head model and dipoles (M4)

def head_model():
    """DIPFIT's standard MNI boundary element meshes and conductivities, solved with MNE's linear collocation."""
    import mne
    mne.set_log_level("ERROR")
    v = sio.loadmat(io.BytesIO(fetch(VOL_URL)), squeeze_me=True, struct_as_record=False)["vol"]
    out = []
    for bd, i, c in zip(v.bnd, (4, 3, 1), v.cond):
        tr, rr = bd.tri.astype(int) - 1, bd.pnt.astype(float) / 1000
        if np.einsum("ij,ij->i", rr[tr[:, 0]], np.cross(rr[tr[:, 1]], rr[tr[:, 2]])).sum() < 0:
            tr = tr[:, ::-1]
        o = dict(rr=rr, tris=tr, np=len(rr), ntri=len(tr), id=i, sigma=float(c), coord_frame=5)
        mne.surface.complete_surface_info(o, copy=False)
        out.append(o)
    bem = mne.make_bem_solution(out)
    H = dict(sol=bem["solution"], rr=np.concatenate([o["rr"] for o in out]) * 1000,
             mult=np.repeat(bem["source_mult"], [o["np"] for o in out]), skin=out[0]["rr"] * 1000, tris=out[0]["tris"])
    g = np.stack(np.meshgrid(np.arange(-80, 81, 8), np.arange(-112, 90, 8), np.arange(-64, 97, 8), indexing="ij"),
                 -1).reshape(-1, 3).astype(float)
    inside = mne.surface._CheckInside(out[0])(g / 1000)
    H["grid"] = g[inside]                         # start points of the dipole search, 8 mm (standard choice)
    return H


def project(p, V, F):
    """Nearest points on a mesh, as a matrix of barycentric weights, and the distances."""
    a, e0, e1 = V[F[:, 0]], V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]
    near = cKDTree(V[F].mean(1)).query(p, k=40)[1]
    W, d = np.zeros((len(p), len(V))), np.zeros(len(p))
    for i, q in enumerate(p):
        best = (np.inf,)
        for f in near[i]:
            A = np.c_[e0[f], e1[f]]
            u, v = np.maximum(np.linalg.lstsq(A, q - a[f], rcond=None)[0], 0)
            if u + v > 1:
                u, v = u / (u + v), v / (u + v)
            dd = np.linalg.norm(q - a[f] - A @ [u, v])
            if dd < best[0]:
                best = (dd, f, u, v)
        d[i], f, u, v = best
        W[i, F[f]] += [1 - u - v, u, v]
    return W, d


def coregister(P, neck, H):
    """Measured electrodes (x anterior, y left, z up, origin between the ears) rotated, shifted and rescaled to
    the skin mesh (Methods, ICA). Least squares on the scalp electrodes with a weak pull to the start, which puts
    the origin between the template's pre-auricular points (standard_1005.elc: 0, -20, -48)."""
    V, F = H["skin"], H["tris"]
    w = [(a, b, 1 - a - b) for a in np.linspace(0, 1, 6) for b in np.linspace(0, 1, 6) if a + b < 1.0001]
    tree = cKDTree(np.concatenate([a * V[F[:, 0]] + b * V[F[:, 1]] + c * V[F[:, 2]] for a, b, c in w]))
    q = np.c_[-P[:, 1], P[:, 0], P[:, 2]]
    f = lambda x: ((q * (1 + x[6:9])) @ Rotation.from_euler("xyz", x[:3]).as_matrix().T
                   + np.array([0, -20, -48]) + x[3:6] * 100)
    res = lambda x: np.r_[tree.query(f(x)[~neck])[0], np.sqrt((~neck).sum()) * 9 * x]
    x = least_squares(res, np.zeros(9), diff_step=1e-3).x
    return f(x), float(tree.query(f(x)[~neck])[0].mean())


def lead_field(S, H, r):
    """Average-referenced potentials at the electrodes for unit dipoles at r (n x 3): n x electrodes x 3."""
    d = H["rr"][None] - np.atleast_2d(r)[:, None]
    v = d / np.maximum(np.linalg.norm(d, axis=2, keepdims=True), 3) ** 3
    return np.einsum("ek,nkc->nec", S, v, optimize=True)


def fit_dipoles(A, E, H):
    """One equivalent dipole per column of the mixing matrix A: grid search, then simplex search of the
    position with free moment. Like DIPFIT the position may leave the brain, as the paper's eye and neck clusters
    do; a soft bound keeps it near the head. Returns MNI positions (mm) and residual variances."""
    W, _ = project(E, H["skin"], H["tris"])
    S = W @ H["sol"][:len(H["skin"])] * H["mult"][None]
    S = S - S.mean(0)
    M = A - A.mean(0)
    M = M / np.linalg.norm(M, axis=0)
    g, ex = H["grid"], []
    for i in range(0, len(g), 500):
        Q = np.linalg.qr(lead_field(S, H, g[i:i + 500]))[0]
        ex.append((np.einsum("nec,em->ncm", Q, M, optimize=True) ** 2).sum(1))
    ex, pos, rv = np.concatenate(ex), [], []
    for j in range(M.shape[1]):
        def cost(r):
            q = np.linalg.qr(lead_field(S, H, r)[0])[0]
            pen = max(0, np.linalg.norm((r - [0, -15, 0]) / [110, 130, 110]) - 1) * 10
            return 1 - ((q.T @ M[:, j]) ** 2).sum() + pen
        p0 = g[ex[:, j].argmax()]
        o = minimize(cost, p0, method="Nelder-Mead", options=dict(
            initial_simplex=p0 + np.r_[np.zeros((1, 3)), np.eye(3) * 6], xatol=0.5, fatol=1e-5, maxiter=120))
        pos.append(o.x)
        rv.append(o.fun)
    return np.array(pos), np.array(rv)


def mni2tal(p):
    """Brett's transform, as EEGLAB uses to give Talairach coordinates."""
    p = np.atleast_2d(p)
    u = np.array([[.99, 0, 0], [0, .9688, .046], [0, -.0485, .9189]])
    lo = np.array([[.99, 0, 0], [0, .9688, .042], [0, -.0485, .839]])
    return np.where(p[:, 2:] >= 0, p @ u.T, p @ lo.T)


# ---------------------------------------------------------------- EEG of one participant

def electrodes(s):
    e = read_tsv(stem(s, "body") + "_electrodes.tsv")
    neck = np.array([n.startswith("n") and n != "n32" for n in e.name])   # n32 is the vertex electrode
    return e.name.tolist(), e[["x", "y", "z"]].values, neck


def read_eeg(s, c, threads=4):
    """The 157 electrodes at 250 Hz, float32 microvolts, streamed in 20 s ranges (anti-alias FIR at 110 Hz)."""
    p = stem(s, c) + "_task-Rotation_eeg.eeg"
    fb, step = 640, 20000
    n = files()[p]["size"] // fb
    h = sg.firwin(81, 110, fs=1000).astype("f4")
    H = 40
    out = np.zeros((len(EEG_ROWS), (n + 3) // 4), "f4")

    def one(i0):
        a, b = max(0, i0 - H), min(n, i0 + step + H)
        x = np.frombuffer(fetch(p, a * fb, b * fb), "<f4").reshape(-1, 160)[:, EEG_ROWS]
        x = np.pad(x, ((H - (i0 - a), i0 + step + H - b), (0, 0)), mode="edge")
        y = sg.upfirdn(h, x.T, 1, 1, axis=1)[:, 2 * H:2 * H + step][:, ::4]
        k = i0 // 4
        m = min(y.shape[1], out.shape[1] - k)
        out[:, k:k + m] = y[:, :m]
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(one, range(0, n, step)))
    return out


def highpass(X):
    """Zero-phase Hamming FIR of order 826, pass-band edge 1 Hz (Methods, ICA; the paper prints order 827)."""
    h = sg.firwin(827, 0.5, fs=FS, pass_zero=False).astype("f4")
    for i in range(len(X)):
        X[i] = sg.oaconvolve(np.pad(X[i] - X[i].mean(), 413, mode="edge"), h, mode="valid")
    return X


def bad_channels(X, P, neck, thr=0.7, thr_neck=0.4):
    """Substitution for the manual choice of bad channels. A channel is bad when it is flat (SD below 1 uV), its
    log SD is more than 4 robust SDs from that of its group (scalp or neck), or its median correlation at
    1 to 40 Hz with the distance-weighted mean of its six nearest good channels is below 0.7 (scalp) or 0.4
    (neck). The worst channel of each neighbourhood goes first, then the rest are tested again."""
    nw = X.shape[1] // 1250
    W = X[:, :nw * 1250].reshape(len(X), nw, 1250)
    sd = np.median(W.std(2), 1)
    z = np.log(sd + 1e-6)
    b, a = sg.butter(4, [1 / 125, 40 / 125], "band")
    S = sg.filtfilt(b, a, W[:, np.unique(np.linspace(0, nw - 1, 60).astype(int))].astype("f8"), axis=2)
    S -= S.mean(2, keepdims=True)
    D = np.linalg.norm(P[:, None] - P[None], axis=2)
    flat, rz = sd < 1, np.zeros(len(X))
    for g in (neck, ~neck):
        q = z[g & ~flat]
        rz[g] = (z[g] - np.median(q)) / (1.4826 * np.median(abs(q - np.median(q))))
    bad = flat | (abs(rz) > 4)
    lim = np.where(neck, thr_neck, thr)
    while True:
        rel, nbs = np.full(len(X), np.nan), {}
        for i in np.flatnonzero(~bad):
            nbs[i] = nb = [j for j in np.argsort(D[i]) if j != i and not bad[j]][:6]
            w = 1 / D[i, nb]
            y = np.tensordot(w / w.sum(), S[nb], 1)
            rel[i] = np.median((S[i] * y).sum(1) / np.sqrt((S[i] ** 2).sum(1) * (y ** 2).sum(1) + 1e-9)) - lim[i]
        new = [i for i in nbs if rel[i] < 0 and rel[i] <= min(rel[j] for j in nbs[i])]
        if not new:
            return bad
        bad[new] = True


def spline_matrix(src, dst, n=50, m=4):
    """Spherical spline interpolation (Perrin et al. 1989) from electrodes src to dst."""
    from numpy.polynomial.legendre import legval
    c = np.linalg.lstsq(np.c_[2 * src, np.ones(len(src))], (src ** 2).sum(1), rcond=None)[0][:3]
    u = lambda p: (p - c) / np.linalg.norm(p - c, axis=1, keepdims=True)
    co = np.r_[0, [(2 * k + 1) / (k * (k + 1)) ** m for k in range(1, n)]] / (4 * np.pi)
    G = legval(u(src) @ u(src).T, co) + 1e-5 * np.eye(len(src))
    N = len(src)
    A = np.block([[G, np.ones((N, 1))], [np.ones((1, N)), np.zeros((1, 1))]])
    return np.hstack([legval(u(dst) @ u(src).T, co), np.ones((len(dst), 1))]) @ np.linalg.pinv(A)[:, :N]


def bad_segments(X, frac=0.1):
    """Substitution for the manual rejection of time segments: the worst 10% of 1 s windows by the four features
    of BP's bemobil_reject_continuous.m, equally weighted. True for samples to leave out of the ICA."""
    n = X.shape[1] // 250
    W = X[:, :n * 250].reshape(len(X), n, 250)
    mu, sd = W.mean(2), W.std(2)
    f = np.stack([abs(mu).mean(0), mu.std(0), sd.mean(0), sd.std(0)])
    score = (f / np.median(f, 1, keepdims=True)).sum(0)
    return np.r_[np.repeat(score > np.quantile(score, 1 - frac), 250), np.ones(X.shape[1] - n * 250, bool)]


def infomax(Z, maxit=100, tol=2e-3, W=None, m=7, block=8192):
    """Substitution for AMICA: extended infomax ICA on whitened data by preconditioned L-BFGS (the algorithm of
    Picard, Ablin, Cardoso and Gramfort 2018), in float32 blocks. Deterministic; starts from the identity."""
    N, T = Z.shape
    I = np.eye(N)
    W, sgn = (I.copy() if W is None else W.copy()), np.ones(N)
    sub = Z[:, ::max(1, T // 30000)]

    def ev(W, sgn):
        G, W4, s4 = np.zeros((N, N)), W.astype("f4"), sgn[:, None].astype("f4")
        a2, y2, lc = np.zeros(N), np.zeros(N), np.zeros(N)
        for i in range(0, T, block):
            Y = W4 @ Z[:, i:i + block]
            A = np.tanh(Y)
            G += (Y + s4 * A) @ Y.T
            a2 += np.einsum("ij,ij->i", A, A)
            y2 += np.einsum("ij,ij->i", Y, Y)
            a = np.abs(Y)
            lc += (a + np.log1p(np.exp(-2 * a))).sum(1)
        G, y2 = G / T, y2 / T
        crit = (1 - a2 / T) * y2 - (np.diag(G) - y2) * sgn
        return -np.linalg.slogdet(W)[1] + (sgn * lc / T).sum() + y2.sum() / 2, G - I, crit

    L, G, crit = ev(W, sgn)
    S, R, gn = [], [], np.inf
    for it in range(maxit):
        ns = np.where(crit >= 0, 1.0, -1.0)
        if (ns != sgn).any():
            sgn, S, R = ns, [], []
            L, G, crit = ev(W, sgn)
        gn = np.abs(G).max()
        if gn < tol:
            break
        Y = W.astype("f4") @ sub
        D = 1 + sgn[:, None] * (1 - np.tanh(Y) ** 2)
        H = (D.astype("f4") @ (Y * Y).T).astype("f8") / Y.shape[1]
        lam = 0.5 * (H + H.T - np.sqrt((H - H.T) ** 2 + 4))
        H = H + np.where(lam < 0.01, 0.01 - lam, 0)
        q, al = G.copy(), []
        for s, r in zip(S[::-1], R[::-1]):
            rho = 1 / (r * s).sum()
            a = rho * (s * q).sum()
            al.append((a, rho))
            q -= a * r
        q = (H.T * q - q.T) / (H * H.T - 1)
        for (s, r), (a, rho) in zip(zip(S, R), al[::-1]):
            q += s * (a - rho * (r * q).sum())
        step, ok = 1.0, False
        for _ in range(8):
            Wn = (I - step * q) @ W
            Ln, Gn, cn = ev(Wn, sgn)
            if Ln < L:
                ok = True
                break
            step /= 2
        if not ok:
            if not S:
                break
            S, R = [], []
            continue
        s, r = -step * q, Gn - G
        if (s * r).sum() > 0:
            S, R = (S + [s])[-m:], (R + [r])[-m:]
        W, L, G, crit = Wn, Ln, Gn, cn
    return W, it, float(gn)


NF_CLUST, NF = 20, 40


def wavelets(nf, nfft):
    """M5: 3 to 100 Hz log spaced, 3 cycles at 3 Hz to 50 at 100 Hz (newtimef with cycles [3 0.5], log increase).
    Fourier transforms of Morlet wavelets with EEGLAB's width, SD = cycles / (2 pi f)."""
    f = np.geomspace(3, 100, nf)
    sd = np.geomspace(3, 3 * 100 / 3 * 0.5, nf) / (2 * np.pi * f)
    w = np.fft.fftfreq(nfft, 1 / FS)
    return f, np.exp(-0.5 * (2 * np.pi * (w[None] - f[:, None]) * sd[:, None]) ** 2).astype("f4")


def warp_times(tout, on, off, mon, moff):
    """Linear time-warp (M5): output times to times in the trial. Before the sphere and after the offset the
    clock runs at its own rate."""
    return np.interp(tout, [-1, 0, mon, moff, moff + 100], [-1, 0, on, off, off + 100])


def spectrograms(act, t0, on, off, tout, mon, moff, nf, shift=0.0):
    """Warped single-trial power of one component: trials x frequencies x times, each trial divided by its mean
    over the epoch at each frequency. Epochs of 13 s from 1 s before the sphere."""
    import scipy.fft as fft
    n, nfft = int(13 * FS), 4096
    f, H = wavelets(nf, nfft)
    out = np.empty((len(t0), nf, len(tout)), "f4")
    for k in range(len(t0)):
        i = int(round((t0[k] - 1 + shift) * FS))
        x = np.zeros(n, "f4")
        a, b = max(0, i), min(len(act), i + n)
        x[a - i:b - i] = act[a:b]
        P = np.abs(fft.ifft(fft.fft(x - x.mean(), nfft)[None] * H, axis=1)[:, :n]) ** 2
        P /= P.mean(1, keepdims=True)
        u = np.clip((warp_times(tout, on[k], off[k], mon, moff) + 1) * FS, 0, n - 1.001)
        j = u.astype(int)
        w = (u - j).astype("f4")
        out[k] = P[:, j] * (1 - w) + P[:, j + 1] * w
    return out


def iclabel(act, A, E):
    """ICLabel class probabilities (brain, muscle, eye, heart, line noise, channel noise, other) with the network of
    mne-icalabel. act in microvolts at 250 Hz."""
    import mne
    from types import SimpleNamespace
    from mne_icalabel.iclabel import features as F
    from mne_icalabel.iclabel.network import run_iclabel
    mne.set_log_level("ERROR")
    nm = [f"E{i}" for i in range(len(E))]
    info = mne.create_info(nm, FS, "eeg")
    info.set_montage(mne.channels.make_dig_montage(dict(zip(nm, E / 1000)), coord_frame="head"))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        raw = mne.io.RawArray(np.zeros((len(E), act.shape[1])), info)
        ica = SimpleNamespace(n_components_=act.shape[0])
        x = act.astype("f8")
        topo = F._eeg_topoplot(raw, A, nm)
        psd = F._eeg_rpsd(raw, ica, x)
        ac = F._eeg_autocorr_welch(raw, ica, x)
        return run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx")


def eeg_subject(args):
    """Everything from the raw EEG of one participant that the later steps need: 70 components with time courses
    (float16, unit SD), maps, dipoles, spectra, ERSPs for clustering and ICLabel probabilities (M4)."""
    s, T, H, mon, moff, thr = args
    t = [time.time()]
    log = dict(s=s)
    nm, P, neck = electrodes(s)
    Xs, bads = [], []
    for c in CONDS:
        X = highpass(read_eeg(s, c))
        bads.append(bad_channels(X, P, neck, *thr))
        Xs.append(X)
    t.append(time.time())
    bad = bads[0] | bads[1]
    lens = [x.shape[1] for x in Xs]
    X = np.concatenate(Xs, 1)
    del Xs
    X[bad] = (spline_matrix(P[~bad], P[bad]) @ X[~bad]).astype("f4")
    X -= X.mean(0)
    keep = np.flatnonzero(~bad_segments(X))
    rank = len(X) - int(bad.sum()) - 1
    idx = keep[::max(1, len(keep) // 300000)]
    Y = X[:, idx].astype("f8")
    Y -= Y.mean(1, keepdims=True)
    w, V = np.linalg.eigh(Y @ Y.T / Y.shape[1])
    w, V = w[::-1][:rank], V[:, ::-1][:, :rank]
    K = (V / np.sqrt(w)).T
    Z = (K @ Y).astype("f4")
    del Y
    W, it1, _ = infomax(np.ascontiguousarray(Z[:, ::4]), maxit=100, tol=5e-3)
    W, it2, gn = infomax(Z, maxit=60, tol=3e-3, W=W)
    del Z
    t.append(time.time())
    U, A = W @ K, (V * np.sqrt(w)) @ np.linalg.inv(W)
    var = (A ** 2).sum(0) * ((U @ X[:, idx]) ** 2).mean(1)
    o = np.argsort(-var)[:70]                       # the 70 components that explain most variance
    U, A = U[o], A[:, o]
    act = (U.astype("f4") @ X)
    del X
    sd = act.std(1)
    act /= sd[:, None]
    A = A * sd
    E, dist = coregister(P, neck, H)
    pos, rv = fit_dipoles(A, E, H)
    t.append(time.time())
    clean = keep[:int(len(keep) // 250 * 250)].reshape(-1, 250)
    clean = clean[(clean[:, -1] - clean[:, 0]) == 249]
    clean = clean[np.linspace(0, len(clean) - 1, min(600, len(clean))).astype(int)].ravel()   # 10 min
    lab = iclabel(act[:, clean] * np.sqrt((A ** 2).mean(0))[:, None], A, E)
    ff, sp = sg.welch(act[:, clean], FS, nperseg=500)
    spec = 10 * np.log10(sp[:, (ff >= 3) & (ff <= 100)] + 1e-12)
    tout = np.r_[np.linspace(-0.2, 0, 5), np.linspace(0, moff, 51)[1:]]
    ersp = np.zeros((70, 2, NF_CLUST, 50), "f4")
    ofs = [0, lens[0]]
    for ci, c in enumerate(CONDS):
        d = T[(T.c == c) & np.isfinite(T["on"]) & np.isfinite(T["off"])].iloc[::2]   # every second trial
        seg = act[:, ofs[ci]:ofs[ci] + lens[ci]]
        for k in range(70):
            M = spectrograms(seg[k], d.t0.values, (d.on - d.t0).values, (d.off - d.t0).values, tout, mon, moff,
                             NF_CLUST).mean(0)
            ersp[k, ci] = 10 * np.log10(M[:, 5:] / M[:, :5].mean(1, keepdims=True))
    t.append(time.time())
    log.update(bad=int(bad.sum()), bad_body=int(bads[0].sum()), bad_joy=int(bads[1].sum()), rank=rank,
               frames=len(idx), it1=it1, it2=it2, grad=gn, coreg_mm=dist, rv_median=float(np.median(rv)),
               brain70=int((lab[:, 0] > 0.7).sum()),
               **{n: round(b - a, 1) for n, a, b in zip(("t_read", "t_ica", "t_dip", "t_ersp"), t, t[1:])})
    return dict(s=s, log=log, act=act.astype("f2"), ofs=ofs, lens=lens, A=A.astype("f4"), pos=pos, rv=rv, lab=lab,
                spec=spec.astype("f4"), ersp=ersp.reshape(70, -1), neck=neck, E=E, bad=bad)


# ---------------------------------------------------------------- clustering (M4)

def feature_space(R):
    """BP's precluster: dipole positions (weight 6), ERSPs (3), spectra (1) and absolute maps (1), each measure
    reduced to 10 principal components and divided by the SD of its first one (EEGLAB's std_preclust), then
    10 dimensions in all. The maps use the scalp electrodes, which are the same cap positions in everyone."""
    def pca(x, n=10):
        x = x - x.mean(0)
        u, s, _ = np.linalg.svd(x, full_matrices=False)
        y = u[:, :n] * s[:n]
        return y / y[:, 0].std()
    pos = np.concatenate([r["tal"] for r in R])
    m = np.concatenate([np.abs(ss.zscore(r["A"][~r["neck"]], axis=0)).T for r in R])
    e = np.concatenate([r["ersp"] for r in R])
    sp = np.concatenate([r["spec"] - r["spec"].mean(1, keepdims=True) for r in R])
    F = np.c_[6 * (pos - pos.mean(0)) / pos.std(0).max(), 3 * pca(e), pca(sp), pca(m)]
    F = F - F.mean(0)
    u, s, _ = np.linalg.svd(F, full_matrices=False)
    return u[:, :10] * s[:10]


def kmeans_labels(F, sd, k=50, sigma=3):
    """One k-means solution (k-means++ start). Label -1 marks outliers, whose distance to their centroid is more
    than 3 SD above the mean distance."""
    from sklearn.cluster import KMeans
    km = KMeans(k, n_init=1, random_state=int(sd), max_iter=100).fit(F)
    d = np.linalg.norm(F - km.cluster_centers_[km.labels_], axis=1)
    return np.where(d > d.mean() + sigma * d.std(), -1, km.labels_).astype("i2")


def cluster_table(lab, pos, sub, rv, ref=ROI):
    """Per cluster: participants, components, ratio, spread about the centroid, mean RV, centroid, distance."""
    out = []
    for k in range(lab.max() + 1):
        i = lab == k
        if i.any():
            c = pos[i].mean(0)
            out.append((k, len(np.unique(sub[i])), i.sum(), i.sum() / len(np.unique(sub[i])),
                        ((pos[i] - c) ** 2).sum(1).mean(), rv[i].mean() * 100, *c, np.linalg.norm(c - ref),
                        ((pos[i] - ref) ** 2).sum(1).mean()))
    return pd.DataFrame(out, columns="k n_sub n_ic ratio spread rv x y z dist spread_roi".split())


def _kmeans_job(a):
    F, pos, sub, rv, seeds = a
    return [cluster_table(kmeans_labels(F, sd), pos, sub, rv).sort_values("dist").iloc[0].values for sd in seeds]


def repeated_clustering(F, pos, sub, rv, n, rng_seed, pool):
    """BP's repeated clustering and ranking: in each solution the cluster nearest the ROI is scored, each measure
    divided by its maximum, with weights 2, -3, -1, -1, -3, -1 (Methods). Returns scores and seeds."""
    seeds = np.random.default_rng(rng_seed).integers(0, 2 ** 31 - 1, n)
    Q = np.array(sum(pool.map(_kmeans_job, [(F, pos, sub, rv, x) for x in np.array_split(seeds, 40)]), []))
    D = Q[:, 1:10]
    x = D - np.median(D, 0)
    maha = np.einsum("ij,jk,ik->i", x, np.linalg.pinv(np.cov(D.T)), x)
    M = np.c_[D[:, 0], D[:, 2], D[:, 3], D[:, 4], D[:, 8], maha]
    return (M / M.max(0) * np.array([2, -3, -1, -1, -3, -1])).sum(1), seeds, Q


# ---------------------------------------------------------------- ERSPs of a cluster (M5)

def epoch_sets(d, pre="r500", avg=None):
    """Masks of the baseline and ERSP epochs of one condition. avg: |component activity| averaged over time,
    trials x components of the cluster, and the trials' mean time course for the ranking."""
    moved = (d[pre] > 5) | (d["rmov"] > 5)
    base = (~moved & np.isfinite(d.on)).values
    ok = (~moved & ~d.first_off & np.isfinite(d.on) & np.isfinite(d.off)).values
    if avg is not None and ok.sum() > 10:
        i = np.flatnonzero(ok)
        x = avg[i]
        z = x - x.mean(0)
        maha = np.einsum("ij,jk,ik->i", z, np.linalg.pinv(np.atleast_2d(np.cov(x.T))), z)
        rank = 3 * ss.rankdata(maha) + ss.rankdata(x.std(1)) + ss.rankdata(x.mean(1))
        ok[i[np.argsort(rank)[len(i) - int(round(0.1 * len(i))):]]] = False
    return base, ok


def cluster_ersp(a):
    """ERSPs of one participant in one cluster, for each variant. Returns {variant: (cond, freq, time) power
    relative to baseline} and the epoch counts."""
    r, comps, T, mon, moff, tout, variants = a
    nb = (tout < 0).sum()
    out, cnt = {v["name"]: [] for v in variants}, []
    for ci, c in enumerate(CONDS):
        d = T[T.c == c].reset_index(drop=True)
        on, off = (d.on - d.t0).values, (d.off - d.t0).values
        fin = np.isfinite(on) & np.isfinite(off)
        on, off = np.where(fin, on, 1.0), np.where(fin, off, 4.0)
        seg = r["act"][comps, r["ofs"][ci]:r["ofs"][ci] + r["lens"][ci]].astype("f4")
        # the epoch's |activity|: mean over time per component and, for a single component, over 13 one-second bins
        n = int(13 * FS)
        av = []
        for o in d.t0:
            i = max(0, int((o - 1) * FS))
            x = np.abs(seg[:, i:i + n])
            x = np.pad(x, ((0, 0), (0, n - x.shape[1])))
            av.append(x.mean(0).reshape(13, -1).mean(1))
        av = np.array(av)
        S = {sh: [spectrograms(x, d.t0.values, on, off, tout, mon, moff, NF, sh) for x in seg]
             for sh in {v.get("shift", 0.0) for v in variants}}
        for v in variants:
            base, ok = epoch_sets(d, v.get("pre", "r500"), av)
            if v.get("base") == "ersp":
                base = ok
            e = [p[ok].mean(0) / p[base][:, :, :nb].mean((0, 2))[:, None] for p in S[v.get("shift", 0.0)]]
            out[v["name"]].append(np.mean(e, 0))
            if v is variants[0]:
                cnt += [int(base.sum()), int(ok.sum())]
    return r["s"], {k: np.array(v, "f4") for k, v in out.items()}, cnt


def fdr_mask(p, q=0.01):
    """Benjamini-Hochberg (EEGLAB's fdr, 'Parametric')."""
    s = np.sort(p.ravel())
    k = np.flatnonzero(s <= q * np.arange(1, s.size + 1) / s.size)
    return p <= (s[k[-1]] if len(k) else -1)


def perm_p(D, rng, n=2000, boot=False):
    """Two-sided p of the paired t over participants (first axis), by sign flips of each participant's map
    (permutation, the Methods) or by resampling the centred maps with replacement (boot, BP's statcond mode)."""
    N = len(D)
    X = D.reshape(N, -1).astype("f8")
    t = lambda m, q: m / np.sqrt(np.maximum(q - m * m, 1e-12) / (N - 1))
    obs = np.abs(t(X.mean(0), (X * X).mean(0)))
    Z = X - X.mean(0) if boot else X
    Z2, cnt = Z * Z, np.ones(X.shape[1])
    for i in range(0, n, 200):
        if boot:
            w = np.stack([np.bincount(rng.integers(0, N, N), minlength=N) for _ in range(200)]) / N
            s = np.abs(t(w @ Z, w @ Z2))
        else:
            w = rng.choice([-1.0, 1.0], (200, N)) / N
            s = np.abs(t(w @ Z, Z2.mean(0)[None]))
        cnt += (s >= obs - 1e-12).sum(0)
    return (cnt / (n + 1)).reshape(D.shape[1:])


# ---------------------------------------------------------------- velocity binning and RSA (M6)

def velocity_bins(a):
    """Mean baseline-corrected Hilbert amplitude of one participant in one cluster: (2 conditions, 9 bands,
    10 velocity bins), averaged over the cluster's components. EEG taken 100 ms after the motion sample."""
    r, comps, T, mot = a
    res, nep = np.zeros((len(comps), 2, 9, 10)), []
    for ci, c in enumerate(CONDS):
        d = T[T.c == c]
        du = d.off - d.on
        d = d[np.isfinite(d.on) & np.isfinite(d.off) & (d.on < d.t1) & ~d.first_off & (du > 0.5) & (du < 15)
              & ~d.mark & (d.r200 <= 5)]
        g, _, v = mot[c]
        seg = r["act"][comps, r["ofs"][ci]:r["ofs"][ci] + r["lens"][ci]].astype("f8")
        ep = []
        for o, a0, a1 in zip(d.t0, d.on, d.off):
            i = np.arange(int(np.ceil(a0 * FS)), int(a1 * FS))
            vel = np.interp(i / FS, g, v)
            b = np.minimum((ss.rankdata(vel, "ordinal") - 1) * 10 // len(i), 9).astype(int)
            ep.append((i, b, np.bincount(b, minlength=10), np.arange(int((o - 0.2) * FS), int(o * FS))))
        sh = int(0.1 * FS)
        for k, x in enumerate(seg):
            for bi, (lo, hi) in enumerate(BANDS):
                env = np.abs(sg.hilbert(sg.sosfiltfilt(sg.butter(4, [lo, hi], "band", fs=FS, output="sos"), x)))
                last = len(env) - 1
                E = [env[np.minimum(i + sh, last)] for i, *_ in ep]
                top = np.array([e.mean() for e in E])
                keep = np.argsort(top)[:len(top) - int(round(0.2 * len(top)))]
                res[k, ci, bi] = np.mean([np.bincount(ep[j][1], E[j], 10) / ep[j][2]
                                          - env[np.minimum(ep[j][3] + sh, last)].mean() for j in keep], 0)
        nep.append(len(keep))
    return r["s"], res.mean(0), nep


def rank_rdm(x):
    """RDM of 180 single values (Mahalanobis distance of one value is the scaled absolute difference), ranked
    with ties kept equal and scaled to 0 to 1, as the RSA toolbox's rankTransform_equalsStayEqual."""
    i, j = np.triu_indices(len(x), 1)
    r = ss.rankdata(np.abs(x[i] - x[j]))
    return (r - r.min()) / (r.max() - r.min())


def noise_rdm(x, rng, n=1000):
    return np.mean([rank_rdm(rng.permutation(x)) for _ in range(n)], 0)
E
cat > $TMPDIR/dev1.py <<'E'
import sys,os,time,pickle,resource; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
T=os.environ["TMPDIR"]; s=int(sys.argv[1]); t=time.time(); B,M=sr.behaviour(s); print("beh",time.time()-t,B.shape)
if not os.path.exists(T+"/H.pkl"): pickle.dump(sr.head_model(),open(T+"/H.pkl","wb"))
H=pickle.load(open(T+"/H.pkl","rb")); d=B.rename(columns={"on:cond":"on","off:cond":"off"})
r=sr.eeg_subject((s,d,H,.8,4.7,(.7,.4))); print(r["log"],"total",round(time.time()-t),"maxrss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(r,open(T+f"/r{s:02d}.pkl","wb")); print(np.c_[sr.mni2tal(r["pos"]).round(0),(r["rv"]*100).round(0),(r["lab"]*100).round(0)][:25])
E
. $TMPDIR/v/bin/activate; uv pip install -q scikit-learn; time python $TMPDIR/dev1.py 5
```

```
[0;93m2027-01-01 15:41:39.662670315 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
beh 3.807401418685913 (280, 45)
{'s': 5, 'bad': 25, 'bad_body': 7, 'bad_joy': 24, 'rank': 131, 'frames': 361167, 'it1': 50, 'it2': 41, 'grad': 0.0017121452802751826, 'coreg_mm': 3.120779391634957, 'rv_median': 0.24344057969939387, 'brain70': 16, 't_read': 42.6, 't_ica': 113.9, 't_dip': 6.5, 't_ersp': 11.2} total 188 maxrss 3.364812
[[ -19.   20.  -34.   11.   59.    0.    8.    0.    1.    2.   30.]
 [  -1.  -79.  -41.   38.    3.    0.    0.    3.   15.    5.   74.]
 [  -8.  -36.   80.   17.   98.    0.    0.    0.    2.    0.    1.]
 [   0.   48.  -31.   13.    1.    0.   99.    0.    0.    0.    0.]
 [  -8.  -78.  -43.   25.   51.    1.    2.   18.    3.    1.   23.]
 [   2.  -33.    2.   11.   95.    0.    0.    0.    2.    0.    4.]
 [   3.   17.  -23.    3.   29.    0.    1.    0.    0.    0.   69.]
 [  -8.   50.  -51.    7.   78.    0.    0.    1.    1.    0.   20.]
 [  36.  -93.   -8.   43.    0.   99.    0.    0.    0.    0.    0.]
 [ -24.  -55.  -52.   27.    6.    0.    1.    1.    0.    3.   88.]
 [   6.  -57.   51.    6.   99.    0.    0.    0.    0.    0.    1.]
 [ -34. -107.   -7.   32.    0.   96.    0.    0.    0.    1.    3.]
 [  50.  -71.   30.   19.   47.    1.    0.   13.    2.    2.   35.]
 [  67.  -78.    9.   26.    0.   85.    0.    0.    0.    4.   10.]
 [ -39.  -75.   56.   14.   95.    1.    0.    1.    0.    0.    3.]
 [  10.   -9.  -45.    7.   98.    0.    0.    0.    1.    0.    1.]
 [ -49.   14.   -4.    4.  100.    0.    0.    0.    0.    0.    0.]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''def read_eeg(s, c, threads=4):
    """The 157''','''def eeg_len(s, c):
    return (files()[stem(s, c) + "_task-Rotation_eeg.eeg"]["size"] // 640 + 3) // 4


def read_eeg(s, c, out=None, threads=4):
    """The 157''')
R('''    out = np.zeros((len(EEG_ROWS), (n + 3) // 4), "f4")

    def one''','''    out = np.zeros((len(EEG_ROWS), (n + 3) // 4), "f4") if out is None else out

    def one''')
R('''    sd = np.median(W.std(2), 1)
''','''    sd = np.array([np.median(w.std(1)) for w in W])
''')
R('''    mu, sd = W.mean(2), W.std(2)
''','''    mu, sd = W.mean(2), np.stack([w.std(1) for w in W])
''')
R('''    Xs, bads = [], []
    for c in CONDS:
        X = highpass(read_eeg(s, c))
        bads.append(bad_channels(X, P, neck, *thr))
        Xs.append(X)
    t.append(time.time())
    bad = bads[0] | bads[1]
    lens = [x.shape[1] for x in Xs]
    X = np.concatenate(Xs, 1)
    del Xs
''','''    lens = [eeg_len(s, c) for c in CONDS]
    X, bads = np.zeros((len(EEG_ROWS), sum(lens)), "f4"), []
    for c, a, b in zip(CONDS, (0, lens[0]), (lens[0], sum(lens))):
        read_eeg(s, c, X[:, a:b])
        highpass(X[:, a:b])
        bads.append(bad_channels(X[:, a:b], P, neck, *thr))
    t.append(time.time())
    bad = bads[0] | bads[1]
''')
open(p,"w").write(s)
E
cat > $TMPDIR/devall.py <<'E'
import sys,os,time,pickle,resource; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
from multiprocessing import Pool
T=os.environ["TMPDIR"]
def beh(s): return sr.behaviour(s)
def go(a):
    r=sr.eeg_subject(a); r["log"]["rss"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6; pickle.dump(r,open(T+f"/r{a[0]:02d}.pkl","wb")); return r["log"]
if __name__=="__main__":
    t=time.time(); sr.files()
    with Pool(4) as p: Q=p.map(beh,sr.SUBJECTS,chunksize=1)
    print("beh",time.time()-t); B=pd.concat([q[0] for q in Q],ignore_index=True); M={s:q[1] for s,q in zip(sr.SUBJECTS,Q)}; pickle.dump((B,M),open(T+"/beh.pkl","wb"))
    d=B.rename(columns={"on:cond":"on","off:cond":"off","first_off:cond":"first_off","rmov:cond":"rmov","mark:cond":"mark"}); ok=(d.r500<=5)&(d.rmov<=5)&~d.first_off&np.isfinite(d.off)
    mon=(d.on-d.t0)[ok].groupby(d.s).mean().mean(); moff=(d.off-d.t0)[ok].groupby(d.s).mean().mean(); print("targets",mon,moff,ok.groupby([d.c,d.s]).sum().groupby("c").mean().to_dict())
    H=pickle.load(open(T+"/H.pkl","rb")); todo=sorted(sr.SUBJECTS,key=lambda s:-sum(sr.eeg_len(s,c) for c in sr.CONDS)); todo=[x for p in zip(todo[:9],todo[::-1][:9]) for x in p]+[todo[9]]
    with Pool(4,maxtasksperchild=1) as p:
        for l in p.imap_unordered(go,[(s,d[d.s==s],H,mon,moff,(.7,.4)) for s in todo]): print(round(time.time()-t),l,flush=True)
E
date -u; python $TMPDIR/devall.py 2>&1 | grep -v onnx; date -u; free -g | head -2
```

```
Fri Jan  1 15:42:07 UTC 2027
beh 19.887447357177734
targets 0.8485083075088626 4.712377064415997 {'body': 105.57894736842105, 'joy': 127.73684210526316}
251 {'s': 17, 'bad': 25, 'bad_body': 16, 'bad_joy': 19, 'rank': 131, 'frames': 412625, 'it1': 56, 'it2': 23, 'grad': 0.0029581720028022396, 'coreg_mm': 2.973044470064903, 'rv_median': 0.2693729758464674, 'brain70': 5, 't_read': 60.2, 't_ica': 140.1, 't_dip': 10.3, 't_ersp': 19.3, 'rss': 2.796948}
340 {'s': 2, 'bad': 11, 'bad_body': 6, 'bad_joy': 6, 'rank': 145, 'frames': 326450, 'it1': 50, 'it2': 26, 'grad': 0.002495328925400493, 'coreg_mm': 2.716023509479448, 'rv_median': 0.2725884374543515, 'brain70': 5, 't_read': 99.9, 't_ica': 186.4, 't_dip': 11.4, 't_ersp': 20.5, 'rss': 5.008588}
379 {'s': 14, 'bad': 19, 'bad_body': 14, 'bad_joy': 13, 'rank': 137, 'frames': 357813, 'it1': 89, 'it2': 17, 'grad': 0.0023923591706116465, 'coreg_mm': 3.3758556535542943, 'rv_median': 0.19395377089333155, 'brain70': 9, 't_read': 90.8, 't_ica': 232.4, 't_dip': 11.6, 't_ersp': 22.1, 'rss': 4.454984}
435 {'s': 9, 'bad': 7, 'bad_body': 5, 'bad_joy': 7, 'rank': 149, 'frames': 426500, 'it1': 55, 'it2': 36, 'grad': 0.0026652567763960234, 'coreg_mm': 3.027591964947973, 'rv_median': 0.3253733776086979, 'brain70': 3, 't_read': 59.9, 't_ica': 318.9, 't_dip': 11.8, 't_ersp': 22.3, 'rss': 2.971052}
492 {'s': 19, 'bad': 9, 'bad_body': 3, 'bad_joy': 8, 'rank': 147, 'frames': 351250, 'it1': 73, 'it2': 9, 'grad': 0.0016688751112099443, 'coreg_mm': 2.6430325030056467, 'rv_median': 0.19005341031123413, 'brain70': 16, 't_read': 72.2, 't_ica': 135.3, 't_dip': 10.8, 't_ersp': 20.6, 'rss': 4.487456}
555 {'s': 11, 'bad': 36, 'bad_body': 28, 'bad_joy': 13, 'rank': 120, 'frames': 430500, 'it1': 49, 'it2': 15, 'grad': 0.002216484397684404, 'coreg_mm': 3.28365093482722, 'rv_median': 0.3377490835389309, 'brain70': 5, 't_read': 46.8, 't_ica': 133.5, 't_dip': 11.7, 't_ersp': 21.8, 'rss': 2.960272}
589 {'s': 10, 'bad': 11, 'bad_body': 9, 'bad_joy': 5, 'rank': 145, '
[... 15 more lines not kept]
```

**Agent**

All 19 participants are decomposed in 22 minutes, with a mean of 22.5 bad channels against the paper's 17.6 ± 9.5. Now the repeated clustering, including how stable it is across seeds.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
a='''    X[bad] = (spline_matrix(P[~bad], P[bad]) @ X[~bad]).astype("f4")
    X -= X.mean(0)
'''
assert a in s
s=s.replace(a,'''    G = spline_matrix(P[~bad], P[bad]).astype("f4")
    for i in range(0, X.shape[1], 50000):           # in blocks, to keep the memory low
        b = X[:, i:i + 50000]
        b[bad] = G @ b[~bad]
        b -= b.mean(0)
''')
open(p,"w").write(s)
E
cat > $TMPDIR/clu.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
from multiprocessing import Pool
T=os.environ["TMPDIR"]
R=[]
for s in sr.SUBJECTS:
    r=pickle.load(open(T+f"/r{s:02d}.pkl","rb")); r.pop("act"); r["tal"]=sr.mni2tal(r["pos"]); R.append(r)
F=sr.feature_space(R); pos=np.concatenate([r["tal"] for r in R]); rv=np.concatenate([r["rv"] for r in R]); sub=np.repeat([r["s"] for r in R],70); lab=np.concatenate([r["lab"] for r in R]); print(F.shape,F.std(0).round(2))
pd.set_option("display.width",220)
with Pool(4) as p:
  for k in (0,1000,2000):
    t=time.time(); sc,sd,Q=sr.repeated_clustering(F,pos,sub,rv,10000 if k==0 else 3000,sr.seed("fig1e-rsc-cluster",k),p); b=sc.argmax(); print("time",time.time()-t,"best",sc[b],Q[b].round(2)); L=sr.kmeans_labels(F,sd[b]); tab=sr.cluster_table(L,pos,sub,rv); print("out",(L<0).sum(), "qualify",(tab.n_sub>=14).sum(),"median n_sub of ROI cluster",np.median(Q[:,1]))
    for n,c in sr.LEGEND.items():
        tt=tab.assign(d=np.linalg.norm(tab[["x","y","z"]]-np.array(c),axis=1)).sort_values("d"); print(n); print(tt.head(2).round(2).to_string(header=False)); print(tt[tt.n_sub>=14].head(1).round(2).to_string(header=False))
        i=L==tt[tt.n_sub>=14].k.iloc[0]; print("   labels mean",lab[i].mean(0).round(2),"art>.7",(lab[i][:,1:6].max(1)>.7).sum())
    if k==0: pickle.dump((L,tab,sc[b]),open(T+"/clu.pkl","wb"))
E
python $TMPDIR/clu.py
```

```
(1330, 10) [6.2  5.04 3.74 2.8  2.55 1.65 1.56 1.24 1.13 1.01]
time 52.47189903259277 best -0.9502606553917183 [ 27.    19.    27.     1.42 677.47   9.52   7.5  -30.54  13.07  16.58
 952.39]
out 12 qualify 20 median n_sub of ROI cluster 16.0
rsc
27  27  19  27  1.42  677.47  9.52   7.5 -30.54  13.07  16.58   952.39  12.49
46  46   9  19  2.11  611.88  9.14  28.7 -74.51  39.62  50.71  3183.38  44.19
27  27  19  27  1.42  677.47  9.52  7.5 -30.54  13.07  16.58  952.39  12.49
   labels mean [0.74 0.04 0.   0.01 0.08 0.   0.13] art>.7 2
parietal
7    7  18  40  2.22  506.10  21.65  61.19 -61.94  11.81  63.52  4540.52  20.54
46  46   9  19  2.11  611.88   9.14  28.70 -74.51  39.62  50.71  3183.38  25.35
7  7  18  40  2.22  506.1  21.65  61.19 -61.94  11.81  63.52  4540.52  20.54
   labels mean [0.24 0.52 0.   0.01 0.01 0.06 0.16] art>.7 21
occipital
46  46   9  19  2.11  611.88   9.14  28.70 -74.51  39.62  50.71  3183.38  28.55
13  13  12  25  2.08  720.25  13.73  -8.75 -79.75  44.91  50.02  3222.75  30.61
21  21  14  41  2.93  293.19  25.76 -25.03 -101.8 -3.55  63.53  4329.04  46.32
   labels mean [0.03 0.71 0.   0.   0.01 0.14 0.11] art>.7 28
eye
[... 65 more lines not kept]
```

**Agent**

The cluster near the RSC is stable across seeds. Before settling I'll check EEGLAB's exact normalisation in `std_preclust`, because my dipole scaling was a guess.

**Agent calls Bash**

```bash
cd $TMPDIR/bp; curl -s https://raw.githubusercontent.com/sccn/eeglab/develop/functions/studyfunc/std_preclust.m | grep -v "^\s*%" > pc.m; grep -n "case {'ersp','itc'}" pc.m; sed -n "$(grep -n "case {'ersp','itc'}" pc.m | tail -1 | cut -d: -f1),+75p" pc.m; curl -s https://raw.githubusercontent.com/sccn/eeglab/develop/functions/studyfunc/robust_kmeans.m | grep -v "^\s*%" | head -90; curl -s https://raw.githubusercontent.com/sccn/eeglab/develop/functions/studyfunc/pop_clust.m | grep -n -i "kmeans\|outlier\|zscore\|std(" | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''reduced to 10 principal components and divided by the SD of its first one (EEGLAB's std_preclust), then
    10 dimensions in all.''','''reduced to 10 principal components and divided by the SD of its first one, positions divided by the SD of
    their distance from the origin (EEGLAB's std_preclust), then 10 dimensions in all.''')
R('pos = np.concatenate([r["tal"] for r in R])\n    m =','pos = np.concatenate([r["pos"] for r in R])\n    m =')
R('6 * (pos - pos.mean(0)) / pos.std(0).max()','6 * pos / np.linalg.norm(pos, axis=1).std()')
i=s.index("def kmeans_labels"); j=s.index("def cluster_table")
s=s[:i]+'''def kmeans_labels(F, sd, k=50, sigma=3):
    """One k-means solution (k-means++ start). Outliers as in EEGLAB's robust_kmeans: squared distance to the own
    centroid above 3 SDs of its cluster's and above 3 times the mean over clusters. They get label -1 and the rest
    is clustered again from the centroids found (EEGLAB repeats this up to 5 times with 30 new starts each; once
    here, for time)."""
    from sklearn.cluster import KMeans
    km = KMeans(k, n_init=1, random_state=int(sd), max_iter=100).fit(F)
    d, l = ((F - km.cluster_centers_[km.labels_]) ** 2).sum(1), km.labels_
    n = np.maximum(np.bincount(l, minlength=k), 1)
    mu = np.bincount(l, d, k) / n
    sd_ = np.sqrt(np.maximum(np.bincount(l, d * d, k) / n - mu ** 2, 0))
    out = (d > sigma * sd_[l]) & (d > sigma * mu.mean())
    km = KMeans(k, init=km.cluster_centers_, n_init=1, max_iter=100).fit(F[~out])
    lab = np.full(len(F), -1, "i2")
    lab[~out] = km.labels_
    return lab


'''+s[j:]
open(p,"w").write(s)
E
sed -i 's/10000 if k==0 else 3000/2500/; s/for k in (0,1000,2000)/for k in (0,1000,2000,3000)/' $TMPDIR/clu.py; python $TMPDIR/clu.py
```

```
(1330, 10) [15.6  12.44  9.88  2.91  2.55  1.65  1.56  1.25  1.13  1.01]
time 14.781764030456543 best -2.34763659452802 [ 31.    14.    19.     1.36 553.29   7.02   4.99 -34.43   7.95  11.87
 694.23]
out 18 qualify 26 median n_sub of ROI cluster 13.0
rsc
31  31  14  19  1.36  553.29   7.02   4.99 -34.43   7.95  11.87   694.23  12.94
46  46   8  10  1.25  421.27  12.24  30.43 -27.54  31.40  41.09  2109.72  29.86
31  31  14  19  1.36  553.29  7.02  4.99 -34.43  7.95  11.87  694.23  12.94
   labels mean [0.81 0.   0.   0.   0.06 0.   0.11] art>.7 0
parietal
12  12  12  19  1.58  448.57  11.86  39.11 -73.88  40.24  57.25  3726.62  20.96
39  39  16  31  1.94  285.62  23.53  60.39 -64.82   8.65  63.57  4327.31  21.86
39  39  16  31  1.94  285.62  23.53  60.39 -64.82  8.65  63.57  4327.31  21.86
   labels mean [0.21 0.63 0.   0.01 0.01 0.02 0.12] art>.7 20
occipital
17  17  15  27  1.8  476.60  12.52 -12.40 -75.21  46.22  48.77  2854.74  34.33
5    5  10  25  2.5  325.57  26.85  39.64 -91.71   7.83  61.30  4083.40  34.66
17  17  15  27  1.8  476.6  12.52 -12.4 -75.21  46.22  48.77  2854.74  34.33
   labels mean [0.78 0.06 0.   0.   0.01 0.08 0.05] art>.7 4
eye
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('& ~d.first_off & (du > 0.5) & (du < 15)','& (du > 0.5) & (du < 15)')
R('''            e = [p[ok].mean(0) / p[base][:, :, :nb].mean((0, 2))[:, None] for p in S[v.get("shift", 0.0)]]
            out[v["name"]].append(np.mean(e, 0))
''','''            e = [(p[ok].mean(0), p[base][:, :, :nb].mean((0, 2))[:, None]) for p in S[v.get("shift", 0.0)]]
            if v.get("avg") == "bp":                # power and baseline averaged apart; divided at group level
                out[v["name"]].append([np.mean([x[0] for x in e], 0),
                                       np.repeat(np.mean([x[1] for x in e], 0), len(tout), 1)])
            else:
                out[v["name"]].append(np.mean([x[0] / x[1] for x in e], 0))
''')
open(p,"w").write(s)
E
cat > $TMPDIR/grp.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
from multiprocessing import Pool
T=os.environ["TMPDIR"]; t0=time.time(); R={}
for s in sr.SUBJECTS:
    r=pickle.load(open(T+f"/r{s:02d}.pkl","rb")); r["tal"]=sr.mni2tal(r["pos"]); R[s]=r
B,M=pickle.load(open(T+"/beh.pkl","rb")); d=B.rename(columns={k+":cond":k for k in("on","off","first_off","rmov","mark")}); ok=(d.r500<=5)&(d.rmov<=5)&~d.first_off&np.isfinite(d.off)
mon=(d.on-d.t0)[ok].groupby(d.s).mean().mean(); moff=(d.off-d.t0)[ok].groupby(d.s).mean().mean()
RL=list(R.values()); F=sr.feature_space(RL); pos=np.concatenate([r["tal"] for r in RL]); rv=np.concatenate([r["rv"] for r in RL]); sub=np.repeat(sr.SUBJECTS,70); ic=np.tile(np.arange(70),19); lab=np.concatenate([r["lab"] for r in RL])
V=[dict(name="main"),dict(name="pre200",pre="r200"),dict(name="shift",shift=.1),dict(name="base_ersp",base="ersp"),dict(name="avg_bp",avg="bp")]
tout=np.r_[np.linspace(-.2,-.01,8),np.linspace(0,moff,100)]
def je(a): s,c=a; return sr.cluster_ersp((R[s],c,d[d.s==s],mon,moff,tout,V))
def jv(a): s,c=a; return sr.velocity_bins((R[s],c,d[d.s==s],M[s]))
if __name__=="__main__":
    with Pool(4) as p: sc,sd,Q=sr.repeated_clustering(F,pos,sub,rv,10000,sr.seed("fig1e-rsc-cluster"),p)
    b=sc.argmax(); L=sr.kmeans_labels(F,sd[b]); tab=sr.cluster_table(L,pos,sub,rv); print("clust",round(time.time()-t0),sc[b]); C={}
    used=set()
    for n,c in sr.LEGEND.items():
        tt=tab.assign(d=np.linalg.norm(tab[["x","y","z"]]-np.array(c),axis=1)).sort_values("d"); q=tab[tab.k==Q[b,0]] if n=="rsc" else tt[tt.n_sub>=14]; k=int(q.k.iloc[0]); i=L==k; art=lab[:,1:6].max(1)>.7; keep=i&~art if n in("rsc","parietal","occipital") else i; C[n]=(k,i,keep); print(n,tt[tt.k==k].round(2).to_string(header=False),"| after ICLabel",len(set(sub[keep])),keep.sum())
    with Pool(4) as p:
        jobs=[(n,s,ic[C[n][2]&(sub==s)]) for n in C for s in sr.SUBJECTS if (C[n][2]&(sub==s)).any()]; print(len(jobs),sum(len(j[2]) for j in jobs))
        t=time.time(); E=p.map(je,[(s,c) for _,s,c in jobs],chunksize=1); print("ersp",time.time()-t); t=time.time(); W=p.map(jv,[(s,c) for _,s,c in jobs],chunksize=1); print("vel",time.time()-t)
    pickle.dump(dict(jobs=jobs,E=E,W=W,tout=tout,mon=mon,moff=moff,tab=tab,L=L,Q=Q,sc=sc,C=C),open(T+"/grp.pkl","wb"))
    print("counts",np.array([e[2] for e in E]).mean(0),"vel n",np.array([w[2] for w in W]).mean(0))
E
python $TMPDIR/grp.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/grp.py", line 1, in <module>
    import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
                                                                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/gramann-2021/spotrot.py", line 26, in <module>
    import pandas as pd
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/__init__.py", line 44, in <module>
    import pandas.core.config_init  # pyright: ignore[reportUnusedImport] # noqa: F401
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/config_init.py", line 31, in <module>
    from pandas.errors import Pandas4Warning
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/errors/__init__.py", line 12, in <module>
    from pandas._libs.tslibs import (
    ...<3 lines>...
    )
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/_libs/__init__.py", line 18, in <module>
    from pandas._libs.interval import Interval
  File "pandas/_libs/interval.pyx", line 1, in init pandas._libs.interval
  File "pandas/_libs/hashtable.pyx", line 1, in init pandas._libs.hashtable
  File "pandas/_libs/missing.pyx", line 1, in init pandas._libs.missing
[... 28 more lines not kept]
```

**Agent**

My script's name shadowed the standard `grp` module, so I'm renaming it and rerunning.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; mv $TMPDIR/grp.py $TMPDIR/group_dev.py; rm -rf $TMPDIR/__pycache__/grp*; python $TMPDIR/group_dev.py; date -u
```

```
clust 64 -2.1492951089734196
rsc 42  42  14  14  1.0  320.58  3.48  3.47 -22.61  12.49  22.79  840.12  20.66 | after ICLabel 13 13
parietal 8  8  15  36  2.4  309.53  26.9  53.02 -77.51  12.12  62.23  4182.11  20.25 | after ICLabel 10 15
occipital 9  9  15  25  1.67  404.78  13.58  9.59 -78.7  40.34  46.35  2553.13  20.48 | after ICLabel 14 22
eye 19  19  16  23  1.44  190.9  21.04 -28.23  10.21 -41.4  80.55  6678.78  49.99 | after ICLabel 16 23
neck 41  41  16  28  1.75  168.47  27.43  44.75 -90.4 -17.44  69.4  4984.46  13.04 | after ICLabel 16 28
69 101
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "/tmp/claude-1001/group_dev.py", line 11, in je
    def je(a): s,c=a; return sr.cluster_ersp((R[s],c,d[d.s==s],mon,moff,tout,V))
                             ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/gramann-2021/spotrot.py", line 795, in cluster_ersp
    base, ok = epoch_sets(d, v.get("pre", "r500"), av)
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("ok = (~moved & ~d.first_off & np.isfinite(d.on) & np.isfinite(d.off)).values","ok = (~moved & ~d.first_off & np.isfinite(d.on) & np.isfinite(d.off)).values.copy()")
open(p,"w").write(s)
E
cat > $TMPDIR/km.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
from sklearn.cluster import KMeans
T=os.environ["TMPDIR"]; RL=[]
for s in sr.SUBJECTS: r=pickle.load(open(T+f"/r{s:02d}.pkl","rb")); r.pop("act"); r["tal"]=sr.mni2tal(r["pos"]); RL.append(r)
F=sr.feature_space(RL); np.save(T+"/F.npy",F); pickle.dump([{k:r[k] for k in("s","tal","pos","rv","lab")} for r in RL],open(T+"/RL.pkl","wb"))
pos=np.concatenate([r["tal"] for r in RL]); rv=np.concatenate([r["rv"] for r in RL]); sub=np.repeat(sr.SUBJECTS,70)
for ini in("k-means++","random"):
    for n in(1,30):
        t=time.time(); I=[KMeans(50,n_init=n,init=ini,random_state=i,max_iter=100).fit(F).inertia_ for i in range(20)]; print(ini,n,(time.time()-t)/20*1e3,"ms inertia",np.mean(I),np.std(I))
L=sr.kmeans_labels(F,0); t=time.time(); [sr.cluster_table(L,pos,sub,rv) for _ in range(20)]; print("table ms",(time.time()-t)/20*1e3)
E
python $TMPDIR/km.py
```

```
k-means++ 1 7.088840007781982 ms inertia 53898.24410194318 664.4276606796237
k-means++ 30 149.38048124313354 ms inertia 52733.752277975334 246.9329230437081
random 1 3.5956740379333496 ms inertia 56663.5235650713 1541.792066628849
random 30 92.1933650970459 ms inertia 53915.794748723565 430.30179994000684
table ms 4.10151481628418
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("def kmeans_labels(F, sd, k=50, sigma=3):\n","def kmeans_labels(F, sd, k=50, sigma=3, replicates=30):\n")
R('"""One k-means solution (k-means++ start). Outliers','"""One k-means solution, the best of 30 k-means++ starts as in EEGLAB\'s robust_kmeans. Outliers')
R("as in EEGLAB's robust_kmeans. Outliers as in EEGLAB's robust_kmeans:","as in EEGLAB's robust_kmeans. Outliers by its rule:")
R("(EEGLAB repeats this up to 5 times with 30 new starts each; once\n    here, for time)","(EEGLAB repeats this up to 5 times with new starts; once here, for\n    time)")
R("km = KMeans(k, n_init=1, random_state=int(sd), max_iter=100).fit(F)","km = KMeans(k, n_init=replicates, random_state=int(sd), max_iter=100).fit(F)")
open(p,"w").write(s)
E
cat > $TMPDIR/clu5.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
from multiprocessing import Pool
T=os.environ["TMPDIR"]; RL=pickle.load(open(T+"/RL.pkl","rb")); F=np.load(T+"/F.npy")
pos=np.concatenate([r["tal"] for r in RL]); rv=np.concatenate([r["rv"] for r in RL]); sub=np.repeat(sr.SUBJECTS,70); ic=np.tile(np.arange(70),19); lab=np.concatenate([r["lab"] for r in RL]); S=[]
with Pool(4) as p:
  for j in range(5):
    t=time.time(); sc,sd,Q=sr.repeated_clustering(F,pos,sub,rv,10000 if j==0 else 2500,sr.seed("fig1e-rsc-cluster",1000*j),p); b=sc.argmax(); L=sr.kmeans_labels(F,sd[b]); tab=sr.cluster_table(L,pos,sub,rv); C={}; print("== seed",j,round(time.time()-t),"s score",sc[b].round(2),"median ROI-cluster",np.median(Q,0).round(1)[1:],flush=True)
    for n,c in sr.LEGEND.items():
        tt=tab.assign(d=np.linalg.norm(tab[["x","y","z"]]-np.array(c),axis=1)).sort_values("d"); q=tt[tt.k==Q[b,0]] if n=="rsc" else tt[tt.n_sub>=14]; k=int(q.k.iloc[0]); i=L==k; art=lab[:,1:6].max(1)>.7; keep=i&~art if n in("rsc","parietal","occipital") else i; C[n]=(k,i,keep); print(n,q.iloc[:1].round(2).to_string(header=False),"| kept",len(set(sub[keep])),keep.sum(),flush=True)
    S.append(dict(sc=sc,Q=Q,tab=tab,L=L,C=C))
pickle.dump(S,open(T+"/S.pkl","wb"))
E
timeout 1500 python $TMPDIR/clu5.py; date -u
```

```
== seed 0 754 s score -2.34 median ROI-cluster [ 13.   21.    1.6 580.5  11.    8.1 -37.4  14.9  13.  742.4]
rsc 33  33  16  21  1.31  584.8  7.35  7.02 -33.37  8.71  13.65  771.07  12.72 | kept 15 20
parietal 44  44  14  22  1.57  427.07  14.41  55.45 -62.28  32.86  62.42  4323.54  15.13 | kept 13 20
occipital 29  29  17  29  1.71  451.82  10.36  7.68 -77.12  47.01  49.61  2912.7  27.32 | kept 17 26
eye 5  5  14  39  2.79  180.44  17.49  0.56  38.83 -32.36  93.93  9003.24  9.07 | kept 14 39
neck 41  41  16  35  2.19  220.86  26.41  38.96 -96.33 -16.67  69.74  5085.0  19.98 | kept 16 35
== seed 1 188 s score -2.58 median ROI-cluster [ 13.   21.    1.6 578.9  11.    8.1 -37.4  14.6  13.  742.4]
rsc 37  37  16  22  1.38  597.43  7.2  7.02 -32.65  9.87  14.21  799.27  12.43 | kept 15 21
parietal 12  12  16  30  1.88  384.74  21.2  57.02 -70.2  22.01  63.49  4415.64  14.91 | kept 12 18
occipital 23  23  16  24  1.5  416.35  12.27  8.49 -83.87  33.19  46.05  2536.84  13.51 | kept 15 22
eye 44  44  14  41  2.93  198.4  17.26  0.68  38.65 -32.12  93.66  8970.57  9.06 | kept 14 41
neck 38  38  16  36  2.25  209.06  29.47  46.02 -88.17 -13.85  67.46  4759.39  9.41 | kept 16 36
== seed 2 188 s score -2.53 median ROI-cluster [ 13.   21.    1.6 580.5  11.    8.1 -37.4  14.9  13.  742.4]
rsc 13  13  16  21  1.31  562.39  6.38  7.4 -31.04  10.25  15.81  812.2  13.44 | kept 15 20
parietal 6  6  14  36  2.57  294.69  27.01  52.58 -77.19  9.54  61.65  4095.77  21.36 | kept 9 14
occipital 41  41  15  23  1.53  359.74  11.05  3.35 -74.55  53.03  52.31  3095.9  34.13 | kept 15 21
eye 18  18  14  30  2.14  116.13  17.17 -1.49  42.45 -31.84  96.96  9516.46  7.58 | kept 14 30
neck 29  29  16  27  1.69  158.8  28.4  44.61 -90.66 -18.96  70.1  5072.68  14.16 | kept 16 27
== seed 3 188 s score -2.49 median ROI-cluster [ 13.   21.    1.6 580.5  11.    8.1 -37.4  14.4  13.  742.4]
rsc 30  30  15  20  1.33  536.13  6.0  5.79 -31.02  10.36  15.14  765.27  13.56 | kept 14 19
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
i=s.index("def kmeans_labels"); j=s.index("def cluster_table")
s=s[:i]+'''@numba.njit(fastmath=True, cache=False)
def _assign(X, C, lab, d2):
    n, m = X.shape
    k = C.shape[1]
    buf = np.empty(k, np.float32)
    for i in range(n):
        buf[:] = 0
        for a in range(m):
            x = X[i, a]
            for c in range(k):
                buf[c] += (x - C[a, c]) ** 2
        b = 0
        for c in range(1, k):
            if buf[c] < buf[b]:
                b = c
        lab[i], d2[i] = b, buf[b]


@numba.njit(cache=False)
def _lloyd(X, C, maxit):
    n, m = X.shape
    k = C.shape[1]
    lab, old, d2 = np.zeros(n, np.int64), np.full(n, -1), np.zeros(n, np.float32)
    for _ in range(maxit):
        _assign(X, C, lab, d2)
        if (lab == old).all():
            break
        old[:] = lab
        S, cnt = np.zeros((m, k)), np.zeros(k)
        for i in range(n):
            cnt[lab[i]] += 1
            for a in range(m):
                S[a, lab[i]] += X[i, a]
        for c in range(k):
            if cnt[c] > 0:
                for a in range(m):
                    C[a, c] = S[a, c] / cnt[c]
            else:
                C[:, c] = 1e6                        # an empty cluster is dropped, as in EEGLAB's call
    return lab, d2


@numba.njit(cache=False)
def _kmeans(X, k, reps, seed, maxit=100):
    """Best of reps runs of Lloyd's algorithm from k-means++ starts (MATLAB's default start)."""
    np.random.seed(seed)
    n, m = X.shape
    best, bl, bd, bC = np.inf, np.zeros(n, np.int64), np.zeros(n, np.float32), np.zeros((m, k), np.float32)
    for _ in range(reps):
        C, d = np.empty((m, k), np.float32), np.full(n, np.inf)
        j = np.random.randint(n)
        for c in range(k):
            C[:, c] = X[j]
            tot = 0.0
            for i in range(n):
                q = 0.0
                for a in range(m):
                    q += (X[i, a] - X[j, a]) ** 2
                if q < d[i]:
                    d[i] = q
                tot += d[i]
            u, acc = np.random.random() * tot, 0.0
            for i in range(n):
                acc += d[i]
                if acc >= u:
                    j = i
                    break
        lab, d2 = _lloyd(X, C, maxit)
        t = d2.sum()
        if t < best:
            best, bl, bd, bC = t, lab, d2, C
    return bl, bd, bC


def kmeans_labels(F, sd, k=50, sigma=3, replicates=30):
    """One k-means solution, the best of 30 k-means++ starts as in EEGLAB's robust_kmeans. Outliers by its rule:
    squared distance to the own centroid above 3 SDs of its cluster's and above 3 times the mean over clusters.
    They get label -1 and the rest is clustered again from the centroids found (EEGLAB repeats this up to 5
    times with new starts; once here, for time)."""
    X = np.ascontiguousarray(F, "f4")
    l, d, C = _kmeans(X, k, replicates, int(sd) % 2 ** 31)
    d = d.astype(float)
    n = np.maximum(np.bincount(l, minlength=k), 1)
    mu = np.bincount(l, d, k) / n
    sd_ = np.sqrt(np.maximum(np.bincount(l, d * d, k) / n - mu ** 2, 0))
    out = (d > sigma * sd_[l]) & (d > sigma * mu.mean())
    lab = np.full(len(F), -1, "i2")
    lab[~out] = _lloyd(X[~out], C, 100)[0]
    return lab


'''+s[j:]
s=s.replace("import numpy as np\nimport pandas as pd\n","import numba\nimport numpy as np\nimport pandas as pd\n",1)
open(p,"w").write(s)
E
cat > $TMPDIR/km2.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
F=np.load(os.environ["TMPDIR"]+"/F.npy"); X=np.ascontiguousarray(F,"f4"); sr._kmeans(X,50,1,0); t=time.time(); I=[sr._kmeans(X,50,30,i)[1].sum() for i in range(20)]; print((time.time()-t)/20*1e3,"ms inertia",np.mean(I),np.std(I)); I=[sr._kmeans(X,50,1,i)[1].sum() for i in range(20)]; print(np.mean(I))
a=sr.kmeans_labels(F,5); b=sr.kmeans_labels(F,5); print((a==b).all(),(a<0).sum(),len(set(a)))
E
python $TMPDIR/km2.py
```

```
112.72809505462646 ms inertia 53380.324 389.44156
55413.383
True 21 51
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
i=s.index("@numba.njit(fastmath=True, cache=False)\ndef _assign"); j=s.index("@numba.njit(cache=False)\ndef _kmeans")
s=s[:i]+'''@numba.njit(fastmath=True, cache=False)
def _near(x, C, buf):
    """Nearest and second nearest centroid of one point: index, distance, second distance."""
    k = C.shape[1]
    buf[:] = 0
    for a in range(C.shape[0]):
        y = x[a]
        for c in range(k):
            buf[c] += (y - C[a, c]) ** 2
    b, d1, d2 = 0, np.float32(np.inf), np.float32(np.inf)
    for c in range(k):
        v = buf[c]
        if v < d1:
            b, d2, d1 = c, d1, v
        elif v < d2:
            d2 = v
    return b, np.sqrt(d1), np.sqrt(d2)


@numba.njit(fastmath=False, cache=False)
def _lloyd(X, C, maxit):
    """Lloyd's algorithm; points whose bounds show that they keep their centroid are skipped (Hamerly 2010),
    which does not change the result. An emptied cluster is dropped, as in EEGLAB's call."""
    n, m = X.shape
    k = C.shape[1]
    lab, up, lo = np.zeros(n, np.int64), np.zeros(n), np.zeros(n)
    buf, S, cnt, mv = np.empty(k, np.float32), np.zeros((k, m)), np.zeros(k), np.zeros(k)
    for i in range(n):
        lab[i], up[i], lo[i] = _near(X[i], C, buf)
        cnt[lab[i]] += 1
        for a in range(m):
            S[lab[i], a] += X[i, a]
    for _ in range(maxit):
        for c in range(k):
            q = 0.0
            for a in range(m):
                new = S[c, a] / cnt[c] if cnt[c] > 0 else 1e6
                q += (new - C[a, c]) ** 2
                C[a, c] = new
            mv[c] = np.sqrt(q) if cnt[c] > 0 else 0.0
        top = mv.max()
        moved = 0
        for i in range(n):
            up[i] += mv[lab[i]]
            lo[i] -= top
            if up[i] > lo[i] - 1e-3:
                b, up[i], lo[i] = _near(X[i], C, buf)
                o = lab[i]
                if b != o:
                    moved += 1
                    lab[i] = b
                    cnt[b] += 1
                    cnt[o] -= 1
                    for a in range(m):
                        S[b, a] += X[i, a]
                        S[o, a] -= X[i, a]
        if moved == 0:
            break
    d2 = np.zeros(n)
    for i in range(n):
        for a in range(m):
            d2[i] += (X[i, a] - C[a, lab[i]]) ** 2
    return lab, d2


'''+s[j:]
s=s.replace('''    best, bl, bd, bC = np.inf, np.zeros(n, np.int64), np.zeros(n, np.float32), np.zeros((m, k), np.float32)
    for _ in range(reps):
        C, d = np.empty((m, k), np.float32), np.full(n, np.inf)''','''    best, bl, bd, bC = np.inf, np.zeros(n, np.int64), np.zeros(n), np.zeros((m, k), np.float32)
    for _ in range(reps):
        C, d = np.empty((m, k), np.float32), np.full(n, np.float32(np.inf), np.float32)''')
s=s.replace('''                q = 0.0
                for a in range(m):
                    q += (X[i, a] - X[j, a]) ** 2
                if q < d[i]:''','''                q = np.float32(0)
                for a in range(m):
                    q += (X[i, a] - X[j, a]) ** 2
                if q < d[i]:''')
s=s.replace('''@numba.njit(cache=False)
def _kmeans(''','''@numba.njit(fastmath=True, cache=False)
def _kmeans(''')
open(p,"w").write(s)
E
python $TMPDIR/km2.py
```

```
71.43570184707642 ms inertia 53380.33033837673 389.4413308140536
55413.38112797817
True 21 51
```

**Agent**

The results are identical at half the time. Now the full chain with all five solutions, saving after each stage.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; sed -i 's/else 2500/else 1000/' $TMPDIR/clu5.py; timeout 1200 python $TMPDIR/clu5.py; date -u
```

**Agent calls Bash**

```bash
cat tools/entry.py | sed -n '1,80p'; grep -n "def \|timeout\|limit" tools/entry.py | head -80; cat schemas/entry.schema.json | head -90; python3 - <<'E'
import json; nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(nb["metadata"])
for c in nb["cells"][:8]: print("-----",c["cell_type"],c["metadata"],c.get("id")); print("".join(c["source"])[:2500])
E
```

```
== seed 0 339 s score -1.92 median ROI-cluster [ 13.   21.    1.6 562.5  10.9   8.1 -36.7  13.6  13.6 751.8]
rsc 26  26  16  21  1.31  591.8  8.21  4.83 -33.55  10.38  12.43  746.32  11.81 | kept 15 20
parietal 48  48  15  29  1.93  422.46  17.78  54.79 -67.94  27.48  61.91  4255.9  12.68 | kept 14 21
occipital 5  5  15  24  1.6  385.56  12.73  9.65 -79.31  37.42  44.97  2407.67  17.51 | kept 14 22
eye 39  39  18  28  1.56  243.29  24.52  31.62  15.37 -39.36  84.15  7324.28  42.78 | kept 18 28
neck 4  4  17  40  2.35  238.86  28.0  47.24 -88.58 -9.09  67.04  4733.75  7.71 | kept 17 40
== seed 1 32 s score -2.44 median ROI-cluster [ 13.   21.    1.6 566.7  10.9   8.1 -36.7  13.3  13.6 751.8]
rsc 5  5  15  20  1.33  590.52  8.28  4.42 -34.47  9.7  11.43  721.06  11.77 | kept 15 20
parietal 3  3  15  29  1.93  225.48  28.83  70.28 -50.61 -6.96  72.51  5483.23  41.73 | kept 6 7
occipital 11  11  15  22  1.47  362.32  12.77  6.26 -85.1  32.2  46.26  2502.0  13.15 | kept 14 20
eye 35  35  14  34  2.43  138.47  16.65 -0.61  40.86 -32.42  95.77  9310.17  8.2 | kept 14 34
neck 28  28  16  27  1.69  162.69  27.58  42.91 -91.78 -18.92  69.76  5028.64  15.76 | kept 16 27
== seed 2 33 s score -2.68 median ROI-cluster [ 13.   21.    1.6 569.5  10.8   8.1 -36.5  13.7  13.7 751.8]
rsc 19  19  16  22  1.38  597.43  7.2  7.02 -32.65  9.87  14.21  799.27  12.43 | kept 15 21
parietal 36  36  16  34  2.12  300.18  26.98  55.15 -73.68  10.08  62.16  4164.15  20.13 | kept 10 13
occipital 14  14  17  37  2.18  258.17  25.54  23.82 -101.06 -1.03  61.9  4089.66  32.62 | kept 10 12
eye 43  43  14  39  2.79  181.99  16.82  0.18  38.33 -32.76  93.66  8953.31  9.8 | kept 14 39
neck 27  27  16  29  1.81  181.7  27.13  42.98 -92.59 -18.62  70.22  5112.92  15.91 | kept 16 29
== seed 3 33 s score -2.35 median ROI-cluster [ 13.   21.    1.6 565.6  10.9   8.1 -36.5  13.6  13.7 751.8]
rsc 9  9  16  21  1.31  584.8  7.35  7.02 -33.37  8.71  13.65  771.07  12.72 | kept 15 20
[... 11 more lines not kept]
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat > $TMPDIR/gs.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
from multiprocessing import Pool
T=os.environ["TMPDIR"]; R={}
RL=pickle.load(open(T+"/RL.pkl","rb")); S=pickle.load(open(T+"/S.pkl","rb")); lab=np.concatenate([r["lab"] for r in RL]); sub=np.repeat(sr.SUBJECTS,70); ic=np.tile(np.arange(70),19)
B,M=pickle.load(open(T+"/beh.pkl","rb")); d=B.rename(columns={k+":cond":k for k in("on","off","first_off","rmov","mark")}); ok=(d.r500<=5)&(d.rmov<=5)&~d.first_off&np.isfinite(d.off)
mon=(d.on-d.t0)[ok].groupby(d.s).mean().mean(); moff=(d.off-d.t0)[ok].groupby(d.s).mean().mean()
def pick(tab,Qb,n,c):
    tt=tab.assign(d=np.linalg.norm(tab[["x","y","z"]]-np.array(c),axis=1)).sort_values("d")
    if n=="rsc": return tt[tt.k==Qb[0]].iloc[0]
    q=tt[tt.n_sub>=14].iloc[0]
    return q if q.d<=17.2 else tt[tt.n_sub>=10].iloc[0]
VAR=[dict(name="main"),dict(name="pre200",pre="r200"),dict(name="shift",shift=.1),dict(name="base_ersp",base="ersp"),dict(name="avg_bp",avg="bp")]
tout=np.r_[np.linspace(-.2,-.01,8),np.linspace(0,moff,100)]
jobs=[]
for j,s_ in enumerate(S):
    b=s_["sc"].argmax()
    for n,c in sr.LEGEND.items():
        q=pick(s_["tab"],s_["Q"][b],n,c); i=s_["L"]==q.k; keep=i&~(lab[:,1:6].max(1)>.7) if n in("rsc","parietal","occipital") else i; print(j,n,int(q.n_sub),int(q.n_ic),round(q.d,1),"kept",len(set(sub[keep])),keep.sum())
        jobs+=[(j,n,s,tuple(ic[keep&(sub==s)])) for s in sr.SUBJECTS if (keep&(sub==s)).any()]
E_=sorted({(s,c,j==0) for j,n,s,c in jobs if j==0}|{(s,c,False) for j,n,s,c in jobs if (s,c) not in {(a[2],a[3]) for a in jobs if a[0]==0}})
def je(a):
    s,c,full=a; r=pickle.load(open(T+f"/r{s:02d}.pkl","rb")); e=sr.cluster_ersp((r,list(c),d[d.s==s],mon,moff,tout,VAR if full else VAR[:1])); return e[1:],sr.velocity_bins((r,list(c),d[d.s==s],M[s]))[1:]
if __name__=="__main__":
    t=time.time(); print(len(jobs),len(E_),sum(len(x[1]) for x in E_),flush=True)
    with Pool(4) as p: O=p.map(je,E_,chunksize=1)
    print("time",time.time()-t); pickle.dump(dict(jobs=jobs,O={(s,c):o for (s,c,_),o in zip(E_,O)},tout=tout,mon=mon,moff=moff),open(T+"/G.pkl","wb"))
    print("epochs base/ersp physR, joyR",np.mean([o[0][1] for (s,c,f),o in zip(E_,O) if f],0),"vel",np.mean([o[1][1] for (s,c,f),o in zip(E_,O) if f],0))
E
timeout 1500 python $TMPDIR/gs.py; date -u
```

```
0 rsc 16 21 11.8 kept 15 20
0 parietal 15 29 12.7 kept 14 21
0 occipital 15 24 17.5 kept 14 22
0 eye 12 40 9.5 kept 12 40
0 neck 17 40 7.7 kept 17 40
1 rsc 15 20 11.8 kept 15 20
1 parietal 13 18 17.9 kept 12 16
1 occipital 15 22 13.2 kept 14 20
1 eye 14 34 8.2 kept 14 34
1 neck 16 27 15.8 kept 16 27
2 rsc 16 22 12.4 kept 15 21
2 parietal 12 18 19.7 kept 12 18
2 occipital 17 37 32.6 kept 10 12
2 eye 14 39 9.8 kept 14 39
2 neck 16 29 15.9 kept 16 29
3 rsc 16 21 12.7 kept 15 20
3 parietal 16 30 13.5 kept 14 20
3 occipital 15 24 14.5 kept 14 22
3 eye 14 35 6.2 kept 14 35
3 neck 15 33 6.8 kept 15 33
[... 9 more lines not kept]
```

**Agent**

Now the evaluation of every EEG claim against its criterion, across the five solutions and the variants.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat >> entries/gramann-2021/spotrot.py <<'E'


# ---------------------------------------------------------------- summaries used by the claims

FREQS = np.geomspace(3, 100, NF)
EDGES = {"theta": (4, 7), "alpha": (8, 12), "alpha_b": (7, 12.5), "alphabeta": (8, 30), "beta": (13, 30),
         "13-60": (13, 60), "gamma": (30, 60), "3-10": (3, 10), "3-9": (3, 9), "hibeta": (22, 30.5),
         "hibeta_b": (20, 30), "10-60": (10, 60)}


def ersp_maps(P, claim, k=0, boot=False, bp_avg=False, q=0.01):
    """Group ERSPs in dB with masks of bins significant over participants (paired test, 2000 draws, FDR 0.01 over
    3 to 100 Hz and sphere onset to movement offset). P: participants x (physR, joyR) x frequency x time, power
    relative to baseline, baseline columns left out (bp_avg: participants x condition x (power, baseline) x ...)."""
    rng = np.random.default_rng(seed(claim, k))
    out = {}
    if bp_avg:
        Y = 10 * np.log10(P[:, :, 0] / P[:, :, 1])
        g = 10 * np.log10(P[:, :, 0].mean(0) / P[:, :, 1].mean(0))
    else:
        Y, g = 10 * np.log10(P), 10 * np.log10(P.mean(0))
    for name, D, m in (("physR", Y[:, 0], g[0]), ("joyR", Y[:, 1], g[1]), ("diff", Y[:, 1] - Y[:, 0], g[1] - g[0])):
        out[name] = (m, fdr_mask(perm_p(D, rng, boot=boot), q))      # diff is joyR minus physR, as in Figure 3
    return out


def band(E, cond, b, win):
    """Mean dB and percent of bins significantly below and above zero in a band and a time window."""
    m, sig = E[cond]
    lo, hi = EDGES[b]
    f = (FREQS >= lo) & (FREQS <= hi)
    x, s = m[f][:, win], sig[f][:, win]
    return float(x.mean()), float((s & (x < 0)).mean() * 100), float((s & (x > 0)).mean() * 100)


def desync(b):
    return b[0] < 0 and b[1] > 0


def sync(b):
    return b[0] > 0 and b[2] > 0


def rsa(W, claim, k=0, nperm=10000, nshuf=1000):
    """M6. W: participants x condition x band x velocity bin. Returns the group amplitudes, the group RDM, the
    masks of test I (against 0, FDR 0.0001, Benjamini-Yekutieli and Benjamini-Hochberg) and test II (above the
    noise estimate; paired sign flips and unpaired relabelling), and the percentages per quadrant."""
    rng = np.random.default_rng(seed(claim, k))
    X = W.reshape(len(W), -1)
    O = np.array([rank_rdm(x) for x in X])
    Z = np.array([noise_rdm(x, rng, nshuf) for x in X])
    n, D = len(X), O - Z
    obs, cp, cu = D.mean(0), np.ones(D.shape[1]), np.ones(D.shape[1])
    A = np.concatenate([O, Z])
    for _ in range(0, nperm, 500):
        cp += ((rng.choice([-1.0, 1.0], (500, n)) / n) @ D >= obs - 1e-12).sum(0)
        lab = np.argsort(rng.random((500, 2 * n)), 1) < n
        cu += (np.where(lab, 1.0, -1.0) / n @ A >= obs - 1e-12).sum(0)
    p1 = ss.ttest_1samp(O, 0, alternative="greater").pvalue
    m = len(p1)
    i, j = np.triu_indices(180, 1)
    quad = {"physR": (i < 90) & (j < 90), "joyR": (i >= 90) & (j >= 90), "between": (i < 90) & (j >= 90)}
    masks = dict(paired=cp / (nperm + 1) < 0.05, unpaired=cu / (nperm + 1) < 0.05,
                 test1_by=fdr_mask(p1, 1e-4 / np.sum(1 / np.arange(1, m + 1))), test1_bh=fdr_mask(p1, 1e-4))
    pct = {a: {c: float(b[q].mean() * 100) for c, q in quad.items()} for a, b in masks.items()}
    sq = lambda v: (lambda M: M + M.T)(np.bincount(i * 180 + j, v, 180 * 180).reshape(180, 180))
    return dict(amp=W.mean(0), rdm=sq(O.mean(0)), masks={a: sq(b.astype(float)) > 0 for a, b in masks.items()},
                pct=pct, noise=float(Z.mean()))


def grading(Q, cond, reading="paired"):
    """M6 velocity grading per band in one condition: Spearman rho between velocity bin and its mean distance to
    all other fields of that condition, and the share of significant fields between the bins of the band."""
    o = 90 * CONDS.index(cond)
    R, M, out = Q["rdm"][o:o + 90, o:o + 90], Q["masks"][reading][o:o + 90, o:o + 90], []
    for b in range(9):
        s = slice(10 * b, 10 * b + 10)
        rho = ss.spearmanr(np.arange(10), R[s].sum(1) / 89).statistic
        sh = M[s].sum() / (10 * 89) * 100
        out.append((rho, sh, bool(rho > 0 and sh > 0)))
    return pd.DataFrame(out, columns=["rho", "sig_pct", "graded"], index=[f"{a:g}-{b:g}" for a, b in BANDS])


def amp_rho(Q):
    """Spearman rho between velocity bin and group mean amplitude: bands x (physR, joyR)."""
    return np.array([[ss.spearmanr(np.arange(10), Q["amp"][c, b]).statistic for c in range(2)] for b in range(9)])
E
cat > $TMPDIR/ev.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
from multiprocessing import Pool
T=os.environ["TMPDIR"]; G=pickle.load(open(T+"/G.pkl","rb")); tout=G["tout"][8:]; PRE=tout<=G["mon"]; OUT=tout>=G["mon"]; NM=list(sr.LEGEND)
def one(a):
    j,n,var,boot=a; J=[(s,c) for jj,nn,s,c in G["jobs"] if jj==j and nn==n]; P=np.array([G["O"][x][0][0][var][...,8:] for x in J]); E=sr.ersp_maps(P,"fig3-"+n,0,boot,var=="avg_bp")
    return E
def two(a):
    j,n=a; return sr.rsa(np.array([G["O"][(s,c)][1][0] for jj,nn,s,c in G["jobs"] if jj==j and nn==n]),"supp-rsa-"+n)
if __name__=="__main__":
    A=[(j,n,"main",False) for j in range(5) for n in NM]+[(0,n,v,False) for v in("pre200","shift","base_ersp","avg_bp") for n in NM]+[(0,n,"main",True) for n in NM]
    B=[(j,n) for j in range(5) for n in NM]; t=time.time()
    with Pool(4) as p: E=dict(zip(A,p.map(one,A,chunksize=1))); print("ersp stats",time.time()-t); t=time.time(); Q=dict(zip(B,p.map(two,B,chunksize=1))); print("rsa",time.time()-t)
    pickle.dump((E,Q,PRE,OUT),open(T+"/EQ.pkl","wb"))
    f=lambda b:"%+.2f(%d/%d)"%b
    for n in NM:
        print("==",n)
        for a in A:
            if a[1]!=n: continue
            e=E[a]; print(a[0],a[2],"boot" if a[3] else ""); 
            for c in("joyR","physR","diff"): print("   ",c,"OUT",{b:f(sr.band(e,c,b,OUT)) for b in("theta","alpha","beta","gamma","13-60")},"PRE",{b:f(sr.band(e,c,b,PRE)) for b in("theta","alpha")})
    for k,q in Q.items(): print(k,{a:{c:round(x,1) for c,x in v.items()} for a,v in q["pct"].items()},"rho amp physR",sr.amp_rho(q)[:,0].round(1),"joyR",sr.amp_rho(q)[:,1].round(1)); print("   graded physR",sr.grading(q,"body").graded.astype(int).tolist(),sr.grading(q,"body").sig_pct.round(0).tolist(),"joyR",sr.grading(q,"joy").graded.astype(int).tolist(),sr.grading(q,"joy").sig_pct.round(0).tolist())
E
python $TMPDIR/ev.py; date -u
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bxzinjhps.txt

Preview (first 2KB):
ersp stats 5.241800546646118
rsa 225.79256296157837
== rsc
0 main 
    joyR OUT {'theta': '+0.05(0/0)', 'alpha': '-0.61(0/0)', 'beta': '-0.35(0/0)', 'gamma': '-0.16(0/0)', '13-60': '-0.26(0/0)'} PRE {'theta': '+0.40(0/0)', 'alpha': '+0.16(0/0)'}
    physR OUT {'theta': '+0.20(0/0)', 'alpha': '+0.66(0/0)', 'beta': '+0.49(0/0)', 'gamma': '+0.07(0/0)', '13-60': '+0.29(0/0)'} PRE {'theta': '+0.45(0/0)', 'alpha': '+0.73(0/0)'}
    diff OUT {'theta': '-0.15(0/0)', 'alpha': '-1.27(0/0)', 'beta': '-0.84(0/0)', 'gamma': '-0.24(0/0)', '13-60': '-0.56(0/0)'} PRE {'theta': '-0.05(0/0)', 'alpha': '-0.57(0/0)'}
1 main 
    joyR OUT {'theta': '+0.05(0/0)', 'alpha': '-0.61(0/0)', 'beta': '-0.35(0/0)', 'gamma': '-0.16(0/0)', '13-60': '-0.26(0/0)'} PRE {'theta': '+0.40(0/0)', 'alpha': '+0.16(0/0)'}
    physR OUT {'theta': '+0.20(0/0)', 'alpha': '+0.66(0/0)', 'beta': '+0.49(0/0)', 'gamma': '+0.07(0/0)', '13-60': '+0.29(0/0)'} PRE {'theta': '+0.45(0/0)', 'alpha': '+0.73(0/0)'}
    diff OUT {'theta': '-0.15(0/0)', 'alpha': '-1.27(0/0)', 'beta': '-0.84(0/0)', 'gamma': '-0.24(0/0)', '13-60': '-0.56(0/0)'} PRE {'theta': '-0.05(0/0)', 'alpha': '-0.57(0/0)'}
2 main 
    joyR OUT {'theta': '+0.08(0/0)', 'alpha': '-0.51(0/0)', 'beta': '-0.40(0/0)', 'gamma': '-0.15(0/0)', '13-60': '-0.28(0/0)'} PRE {'theta': '+0.43(0/0)', 'alpha': '+0.22(0/0)'}
    physR OUT {'theta': '+0.25(0/0)', 'alpha': '+0.76(0/0)', 'beta': '+0.43(0/0)', 'gamma': '+0.08(0/0)', '13-60': '+0.26(0/0)'} PRE {'theta': '+0.46(0/0)', 'alpha': '+0.74(0/0)'}
    diff OUT {'theta': '-0.17(0/0)', 'alpha': '-1.27(0/0)', 'beta': '-0.83(0/0)', 'gamma': '-0.24(0/0)', '13-60': '-0.55(0/0)'} PRE {'theta': '-0.03(0/0)', 'alpha': '-0.53(0/0)'}
3 main 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-330 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bxzinjhps.txt | grep -v "^ *diff.*xx" | sed -n '40,260p'
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/b00nomnz3.txt

Preview (first 2KB):
0 main boot
    joyR OUT {'theta': '+0.05(0/0)', 'alpha': '-0.61(0/0)', 'beta': '-0.35(0/0)', 'gamma': '-0.16(0/0)', '13-60': '-0.26(0/0)'} PRE {'theta': '+0.40(0/0)', 'alpha': '+0.16(0/0)'}
    physR OUT {'theta': '+0.20(0/0)', 'alpha': '+0.66(0/0)', 'beta': '+0.49(0/0)', 'gamma': '+0.07(0/0)', '13-60': '+0.29(0/0)'} PRE {'theta': '+0.45(0/0)', 'alpha': '+0.73(0/0)'}
    diff OUT {'theta': '-0.15(0/0)', 'alpha': '-1.27(0/0)', 'beta': '-0.84(0/0)', 'gamma': '-0.24(0/0)', '13-60': '-0.56(0/0)'} PRE {'theta': '-0.05(0/0)', 'alpha': '-0.57(0/0)'}
== parietal
0 main 
    joyR OUT {'theta': '-0.46(0/0)', 'alpha': '-0.35(0/0)', 'beta': '-0.32(0/0)', 'gamma': '+0.00(0/0)', '13-60': '-0.17(0/0)'} PRE {'theta': '+1.08(0/0)', 'alpha': '+0.79(0/0)'}
    physR OUT {'theta': '+0.56(0/0)', 'alpha': '+1.18(0/0)', 'beta': '+0.87(0/0)', 'gamma': '+0.15(0/0)', '13-60': '+0.53(0/0)'} PRE {'theta': '+1.20(0/0)', 'alpha': '+0.73(0/0)'}
    diff OUT {'theta': '-1.02(0/0)', 'alpha': '-1.53(0/0)', 'beta': '-1.20(0/0)', 'gamma': '-0.15(0/0)', '13-60': '-0.70(0/0)'} PRE {'theta': '-0.12(0/0)', 'alpha': '+0.06(0/0)'}
1 main 
    joyR OUT {'theta': '-0.90(0/0)', 'alpha': '-0.85(0/0)', 'beta': '-0.75(0/0)', 'gamma': '-0.08(0/0)', '13-60': '-0.44(0/0)'} PRE {'theta': '+0.61(0/0)', 'alpha': '+0.48(0/0)'}
    physR OUT {'theta': '+0.37(0/0)', 'alpha': '+1.02(0/0)', 'beta': '+0.88(0/0)', 'gamma': '+0.10(0/0)', '13-60': '+0.51(0/0)'} PRE {'theta': '+0.76(0/0)', 'alpha': '+0.42(0/0)'}
    diff OUT {'theta': '-1.27(0/0)', 'alpha': '-1.87(0/0)', 'beta': '-1.63(0/0)', 'gamma': '-0.19(0/0)', '13-60': '-0.95(0/0)'} PRE {'theta': '-0.15(0/0)', 'alpha': '+0.07(0/0)'}
2 main 
    joyR OUT {'theta': '-1.23(91/0)', 'alpha': '-1.53(49/0)', 'beta': '-1.16(35/0)', 'gamma': '-0.12(0/0
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat > $TMPDIR/pd.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
T=os.environ["TMPDIR"]; G=pickle.load(open(T+"/G.pkl","rb"))
for n in sr.LEGEND:
    J=[(s,c) for jj,nn,s,c in G["jobs"] if jj==0 and nn==n]; P=np.array([G["O"][x][0][0]["main"][...,8:] for x in J]); Y=10*np.log10(P); rng=np.random.default_rng(0)
    for nm,D in(("phys",Y[:,0]),("joy",Y[:,1]),("diff",Y[:,1]-Y[:,0])):
        p=sr.perm_p(D,rng); s=np.sort(p.ravel()); print(n,nm,len(D),"min p",p.min().round(5),"frac<.05",(p<.05).mean().round(3),"<.01",(p<.01).mean().round(3),"<.001",(p<.001).mean().round(4),"min q",(s*len(s)/np.arange(1,len(s)+1)).min().round(4))
E
python $TMPDIR/pd.py
```

```
rsc phys 15 min p 0.0005 frac<.05 0.162 <.01 0.053 <.001 0.001 min q 0.1817
rsc joy 15 min p 0.0005 frac<.05 0.236 <.01 0.077 <.001 0.0127 min q 0.074
rsc diff 15 min p 0.0005 frac<.05 0.356 <.01 0.219 <.001 0.0768 min q 0.0103
parietal phys 14 min p 0.0005 frac<.05 0.325 <.01 0.148 <.001 0.0365 min q 0.0217
parietal joy 14 min p 0.0005 frac<.05 0.268 <.01 0.096 <.001 0.01 min q 0.0661
parietal diff 14 min p 0.001 frac<.05 0.472 <.01 0.28 <.001 0.038 min q 0.0211
occipital phys 14 min p 0.0005 frac<.05 0.174 <.01 0.078 <.001 0.0118 min q 0.0666
occipital joy 14 min p 0.0005 frac<.05 0.611 <.01 0.504 <.001 0.2562 min q 0.0039
occipital diff 14 min p 0.001 frac<.05 0.469 <.01 0.284 <.001 0.045 min q 0.0118
eye phys 12 min p 0.001 frac<.05 0.602 <.01 0.345 <.001 0.067 min q 0.0149
eye joy 12 min p 0.001 frac<.05 0.17 <.01 0.052 <.001 0.0162 min q 0.0615
eye diff 12 min p 0.001 frac<.05 0.637 <.01 0.393 <.001 0.0928 min q 0.0105
neck phys 17 min p 0.0005 frac<.05 0.41 <.01 0.19 <.001 0.0705 min q 0.0136
neck joy 17 min p 0.001 frac<.05 0.321 <.01 0.168 <.001 0.0335 min q 0.0293
neck diff 17 min p 0.0005 frac<.05 0.491 <.01 0.274 <.001 0.161 min q 0.004
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's single task message (verbatim essentials in section 6): act as **author** of a reproduction attempt in the reproduction registry (cwd ` branch `attempt/gramann-2021`), following `docs/protocol.md` (version **`pilot-21`**) exactly. Paper doi:10.1038/s41598-021-97749-8 (Gramann, Hohlefeld, Gehrke & Klug 2021) on OPENNEURO:ds004460 snapshot **1.1.0** (DOI 10.18112/openneuro.ds004460.v1.1.0). Do Author steps 1 to 5, then `python tools/entry.py handover entries/gramann-2021` (step 6). No verifying own work, no commit/push.

Deliverables:
- `entries/gramann-2021/`: `entry.yaml`, `requirements.in`, lock file, notebook(s), helper `spotrot.py` (exists), `README.md`
- `attempts/gramann-2021-01.yaml`
- executed copy in `executed/gramann-2021/` + handover
- `questions/gramann-2021.yaml` only if the claims file misreads the paper (none found so far)
- Final report: (1) outcome per claim table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions to a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed. Concise.

Time: run started 15:09 UTC, hard stop 20:09 UTC; **at 19:24 UTC stop analysing and finish** (untested claims blocked, `too_large` if computation stopped them). Last clock reading about 16:48 UTC, then a ~4 min evaluation run, so now ≈16:53 UTC. Check `date -u`.

## 2. Key Technical Concepts / protocol rules to honour

- Notebook order: header (paper, dataset/version & why chosen, text used, `id` of files read, claims table) → data check (cells tagged `sanity`) → finding cells (each tagged `finding-<short-name>`, self-contained, prints values, plot for critical/major where useful) → one section per tested claim (quote claim; cells tagged `claim:<id>`; numbers printed; plot of evidence with paper value and tolerance; every reading/variant shown; drops reported; ends with markdown beginning `**Result: ...**`) → `## Summary` table of all claims/outcomes, differences from the paper, dataset findings.
- No embedded data/images (max 200 numbers per literal), no local paths, no downloads to disk; nothing in `$TMPDIR` may be used by the notebook. Notebooks are committed without outputs. Each notebook or helper must name dataset id and version. Helpers listed in entry.yaml; `related` ids: `openneuro:ds004460/1.1.0` (uses_data), `doi:10.1038/s41598-021-97749-8` (reproduces). Entry type `reproduction`, license Apache-2.0, schema_version 1.
- Seeds: `zlib.crc32(b"gramann-2021/<claim id>")` (helper `seed(claim,k)`); random results under the seed plus 1000, 2000, 3000, 4000, range in notes; `seed_sensitive: true` when outcomes differ; outcome is that of the claim's own seed.
- Notebook under 60 minutes in own run (aim far less); memory 16 GB, 4 CPUs.
- Attempt record schema_version 3 (format as attempts/fouke-2025-01.yaml): id, datasets (archive openneuro, id ds004460, version 1.1.0, doi, relation primary), paper, date 2027-01-01, entry, provenance {kind: agent, accountable name CatalystNeuro, agent {harness: Claude Code, model: claude-opus-5-6, protocol: pilot-21}, runner {platform: GitHub Actions, url: https://github.com/encorescience/encore-registry/actions/runs/53156538645}}, inputs, outcomes (claim, outcome, notebook, output, measured, notes, deviations, assumed, seed_sensitive, blocked_by), findings (kind, about, severity, statement, notebook, output; `methods_unavailable` findings for questions to the paper's authors). Check `schemas/attempt.schema.json` for exact fields.
- README and notebook summary must carry, if any outcome is not/partially reproduced: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Every claim in `claims/gramann-2021.yaml` needs an outcome; never edit that file.

Inputs to record: DIPFIT `standard_BEM/standard_vol.mat` from github.com/sccn/dipfit at commit 11b264a49322bf1805d659d2415deb65dde39c80 (head model); ICLabel network through the mne-icalabel package (0.10.0); methods read from bemobil-pipeline commit 4161fd5f and EEGLAB develop code (std_preclust, robust_kmeans, newtimef/timefreq; fetched from the `develop` branch, commit not pinned).

## 3. Files and Code Sections

**`entries/gramann-2021/spotrot.py`** (created by me; main helper, complete and working). Contents: `seed, files, fetch` (handles one motion file served with a false gzip Content-Encoding), `read_tsv, stem, motion_path, trials, load_motion` (clock offset from scans.tsv acq_time), `yaw_of, yaw_velocity, detect, behaviour(s)` → (trials df, {cond:(g,Y,v)}) with columns t0,t1,t2,t3 (sphere on, sphere stop, back start, back end), yaw0, yaw0b, yaw3, r500, r200, and `on/off/first_off/rmov/mark/edges:<cond|both>[_bp]`; `rm_anova, wrap, CELLS, heading_error(T,start,rule,wrapped), cell_means`; `head_model, project, coregister, lead_field, fit_dipoles, mni2tal`; `electrodes, eeg_len, read_eeg, highpass, bad_channels(thr .7, neck .4), spline_matrix, bad_segments` (worst 10% of 1 s windows), `infomax, wavelets, warp_times, spectrograms, iclabel, eeg_subject((s,T,H,mon,moff,thr))`; `feature_space(R)` (needs r["tal"] and r["pos"]), numba `_near,_lloyd` (Hamerly) `,_kmeans, kmeans_labels` (30 replicates), `cluster_table, _kmeans_job, repeated_clustering(F,pos,sub,rv,n,rng_seed,pool)`; `epoch_sets, cluster_ersp((r,comps,T,mon,moff,tout,variants)), fdr_mask, perm_p`; `velocity_bins((r,comps,T,mot)), rank_rdm, noise_rdm`; `FREQS, EDGES, ersp_maps, band, desync, sync, rsa, grading, amp_rho`.
Notes: in `eeg_subject`/`cluster_ersp` T needs plain columns on, off, first_off, rmov, mark (rename from `:cond`). `eeg_subject` peak memory was up to 5 GB before my block-wise spline fix (fix NOT yet re-measured). `velocity_bins`: no first_off exclusion (paper's M6 does not list it).

**Dev scripts/caches in `$TMPDIR` (/tmp/claude-1001)**, venv `$TMPDIR/v` (activate with `. $TMPDIR/v/bin/activate`): `devall.py` (behaviour + all subjects with 4 workers, big/small interleaved order, maxtasksperchild=1), `clu5.py` (5 clustering solutions), `gs.py` (ERSP + velocity for all solutions; has `pick()` rule), `ev.py` (stats). Caches: `beh.pkl` (B,M), `r??.pkl`, `H.pkl`, `RL.pkl`, `F.npy`, `S.pkl` (5 solutions: sc,Q,tab,L,C), `G.pkl` (jobs,O,tout,mon,moff), `EQ.pkl` (E,Q,PRE,OUT). Also `supp.txt`, `bp/` (toolbox code), `beh.py`, `beh2.py`, `mov.py`, `T.pkl`, `R.pkl`.
Full last output: `/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bxzinjhps.txt` (40 KB; only the start seen).

Packages for requirements.in: requests, numpy, pandas, scipy, matplotlib, mne, mne-icalabel, onnxruntime, scikit-learn (no longer used by the helper unless mne needs it), numba. (`entry.py` needs pyyaml, jsonschema, nbformat in the running Python; not yet checked.)

Nothing that I did not create was changed in the repository.

## 4. Errors and fixes

- One motion file (sub-19 body) is served with a false gzip Content-Encoding → read raw bytes.
- RANSAC-like bad channel rule flagged too many channels → worst-first iterative rule.
- picard too slow → own float32 L-BFGS extended infomax.
- Clustering: dipole scaling was wrong; EEGLAB divides positions by SD of |pos|. Fixed (genuine bug). Replicates cut to 1 gave extreme solutions → restored to 30 as in robust_kmeans.
- `grp.py` shadowed the stdlib module → renamed; read-only mask → `.copy()`.
- Automated system notes (not from the user) asked to make slow commands faster, to keep the user updated, and suggested task tools (optional).

## 5. Problem Solving: results so far

**Data checks (all passed unless noted).** 20 participants × 2 sessions, 140 test trials each (19 participants); sub-08 physR has 31 started/30 completed test trials (the dropout; excluded; 19 analysed). 4 trials per angle, 8 fillers (67, 112) per condition, so 132 non-filler. Logged yaw (`posori`) matches motion yaw at the scans.tsv acq_time offset, median error ≤0.03° in every recording that logs it; sub-01 and sub-02 log no posori, so their clock could not be confirmed this way. EEG 160 rows at 999.998 Hz, rows N29 to N31 flat spares, 157 electrodes as in the paper. sub-18 has many dead channels. No EEG cleaned data/decomposition, no SSQ/IPQ in the dataset. Velocity scale consistent (sphere 5 to 35°/s).

**Candidate dataset findings:**
- participants.tsv: age/sex/handedness of sub-11 to 20 are an exact repeat of sub-01 to 10 (30F,22M,23F,34M,25F,21F,28M,28M,24F,25F-left); 12 F, mean 26, range 21 to 34, against the paper's 11 F, 30.25 ± 7.68, 20 to 46. Demographics wrong (critical or major metadata_error). EEG/motion files are not duplicates (file ids differ between electrodes files; EEG ids not yet checked explicitly).
- README says `.xdf` originals are in `/sourcedata`, which is absent; `BIDSVersion` is "n/a"; SSQ/IPQ questionnaires missing (major/data_missing); `sub-06/motion/` holds a duplicate of the sub-06 physR HTCVive motion file (same SHA256) outside the session folder; PhaseSpace motion missing for sub-06,13,16,19,20 physR; motion JSON `SamplingFrequencyEffective` 73.9 Hz in sub-03 physR and 86.6 in sub-18 (26 s gap in sub-06 physR, 2 s in sub-01); marker strings undocumented in events.json; position units "vm" in joyR; channels.tsv "rad" unit for quaternions; spare EEG channels N29 to N31 listed as EEG with no electrode; events value strings unparsed; README "3 min baseline" not marked/likely not separately present; physR yaw-offset column named differently in sub-01/02 (`..._orientation_yaw` vs `..._offset_yaw`). Cells still to be written and each verified in the notebook.

**Behaviour (wrapped error = main, since orientation differences are modulo 360; unwrapped = variant; some raw errors reach 875°, 9 physR/17 joyR trials >180°). Main reading: start yaw0, rule "abs":**
- physR-smaller: F≈30.4 (paper 33.78), p<.001 → reproduced. Eccentricity p≈1e-4 → reproduced. Interaction p .0146 (.0134 signed rule; unwrapped .0335/.026) → reproduced.
- Six means 6.68, 7.73, 12.19 / 14.36, 19.26, 23.07, all in tolerance; three Wilcoxon p ≤1e-5ish → reproduced. joyR pairs p .00013,.00079,.00458 (threshold .05/9=.0056, .05/3) → reproduced. physR 135 vs 45/90 p~1e-5 → reproduced; physR 45 vs 90 p≈.13 → absence reproduced. (Wilcoxon p-values were computed on the unwrapped data; recompute on wrapped.)
- Signed: 45° 6.50, 135° −6.53 (tolerance .67) → reproduced (assumed: wrapping; unwrapped gives 7.74, partial). Direction p .010 to .016 → reproduced. Interactions: cond×ecc p≈.0002; 3-way .033 (abs)/.046 (signed), unwrapped .037/.084 → reproduced (assumed). Trials 130.1/129.8 (abs), 130.9/130.6 (signed) vs 131.
- supp-relative-joyr-larger: unwrapped t-tests: clockwise 45 p=.004, anti-clockwise 135 p=.0019; anti-clockwise 45 p=.068, clockwise 135 p=.91 → matches reading (b) (figure), both below .05/6=.0083; also check .05/18=.0028 and recompute wrapped → likely reproduced.
- supp-relative-flip-110: NOT yet computed (10° categories 25 to 145, median and mean, with/without fillers).
- Reaction time (main M1 reading: 5% of max): .479/1.134 s (cond quantile), .477/1.135 (both); F≈71, valid trials 105.6±21.6/127.5±19.8 → reproduced. BP variant .56/1.23 (out of tolerance). No direction: direction p .79, interaction p .077 (main) → reproduced; BP variant interaction p .02 to .03 (shown).
- supp-velocity-bins: durations 3.80/3.98 s match (computed with first_off excluded; recompute without, and same for edges); bin edges mean ≈7.05, 9.9, 12, 14.1, 16.4, 19.3, 22.9, 27, 31, 35.6 vs 9,13,16,19,22,26,30,36,41,47, all outside tolerance → not_reproduced (durations hold). About ¾ of printed in every bin; treating joyR as 90 Hz instead of 60 Hz (×1.5) would give nearly the printed values (hypothesis only).
- supp-presence, supp-sickness-increase, supp-sickness-same: blocked `data_missing`.

**EEG.** 19 participants decomposed in 22 min (4 workers); mean 22.5 interpolated channels (paper 17.6±9.5; sub-18 has 68); substitution for AMICA and manual cleaning; warp targets onset .8485 s, offset 4.7124 s. Forward model checked against MNE's forward (correlation 1.0), test dipole recovered within ~2 mm.
Clustering (claim seed of fig1e-rsc-cluster, 10,000 solutions 339 s; 4 other seeds 1,000 each ~33 s):
- RSC seed0: 16 participants, 21 ICs, ratio 1.31, RV 8.2%, spread 592 (about ROI 746), distance 12.4, centroid 11.8 from legend; seeds: 15 to 17 participants, 11.8 to 12.7 → **partially_reproduced**, stable, assumed (reading b).
- Parietal seed0 15 participants, 12.7 away; occipital 15, 17.51 away (>17.2) → **not_reproduced**; seed 3 gives partial → seed_sensitive.
- Eye seed0 nearest qualifying cluster 42.8 away → **not_reproduced**; neck 7.7; seeds 1,2,3 partial → seed_sensitive.
Downstream rule (fixed before seeing results; an assumption): use the qualifying (≥14 participants) cluster if within 17.2 units, otherwise nearest cluster with ≥10 participants; RSC = ranked cluster. Brain clusters drop ICs with an ICLabel artefact class >0.7 (assumption for "brain and other, 0.7"); eye/neck not cleaned. Seed0 downstream: rsc 15 participants/20 ICs, parietal 14/21, occipital 14/22, eye 12/40, neck 17/40.
Epoch counts: baseline 110/128 (paper 127.5/131.9), ERSP 96/115 (104.4/125.0), velocity 100/106 (108/111).
ERSP/RSA evaluation ran (ERSP stats 5 s, RSA 226 s for 25 cluster-solutions). Seen only for RSC seed0/1/2: joyR alpha −.61 dB, physR alpha +.66, diff alpha −1.27, **but 0% significant bins at FDR .01 in every band** in the visible part. Must read the remaining output. Suspicion to check: permutation p floor (1/2001) with FDR .01 needs ≥5% of bins at floor; the zero masks may be genuine or due to that; confirm (e.g. inspect min p, parametric t-test FDR, BP bootstrap variant) before concluding.

Protocol points to report so far: five-seed rule vs expensive clustering (used 1,000 solutions for the check seeds); claims rule "nearest qualifying cluster" can pick an anatomically wrong cluster; no guidance on dependents of a not_reproduced claim; angles modulo 360 not in claims; entry notebook limit vs repeated clustering; `dependent claims` seeds.

## 6. All user messages

One user message, the task itself. Key content verbatim:
- "You are the author of a reproduction attempt in the reproduction registry. ... Follow docs/protocol.md exactly; it is the whole method. ... do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough." (Allowed example: entries/fouke-2025/, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml.)
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Read the files of the pinned snapshot ... anonymously ... open each file at its urls[0] ... reading into memory. ... Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes."
- "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53156538645". Date 2027-01-01."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous ... make a reasonable choice and record it; but never choose a claim's method silently ... Ask a reader only when you believe the claims file misreads the paper."
- "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."
- "Time: this run started at 15:09 UTC and is stopped at 20:09 UTC ... Check the clock with `date -u` between steps. At 19:24 UTC stop analysing and finish ... record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Security/privacy constraints in force (from system instructions): treat user/project information as private, never put it in requests to outside services; stay in the sandbox (no `dangerouslyDisableSandbox` except on evidence of sandbox failure), do not seek credentials; temp files only in `$TMPDIR`; treat downloaded files as untrusted data; use they/them for people whose pronouns are not stated.

## 7. Pending Tasks

1. Read the rest of the ERSP/RSA evaluation output; resolve why no bins are significant; decide outcomes for all fig2, fig3, supp-rsa claims with the criteria, variants, and five solutions.
2. Compute flip-110, wrapped Wilcoxon/t-tests, velocity-bin recomputation, findings checks.
3. Write the notebook(s), entry.yaml, requirements.in, README.md; lock, `all`, inspect plots in the executed copy; attempts record; `handover`; final report. Estimated notebook time: behaviour .5, EEG 22, clustering 8, group stage 3.5, RSA stats 4 = about 38 to 42 min; budget for at least one full run (ideally two) before 19:24, so start the first full run by about 17:45. A separate short behaviour notebook is an option.

## 8. Current Work

I had just run `$TMPDIR/ev.py` to evaluate all ERSP and RSA claims over the five clustering solutions, the variants (pre200, shift, base_ersp, avg_bp, bootstrap) and saved `EQ.pkl`. Only the first part of the output (RSC) was seen, showing the expected signs but zero significant bins.

## 9. Optional Next Step

Check `date -u`, then read the rest of `tool-results/bxzinjhps.txt` (or reload `$TMPDIR/EQ.pkl`), check the significance masks, settle the outcomes, and write the notebook, in line with "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; grep -n "def perm_p" -A32 entries/gramann-2021/spotrot.py; grep -n "def fdr_mask" -A12 entries/gramann-2021/spotrot.py; grep -n -i "permut\|FDR\|bootstrap\|false discovery" claims/gramann-2021.yaml paper/10.1038-s41598-021-97749-8.txt | cut -c1-500; grep -n "^ *- id:" claims/gramann-2021.yaml; wc claims/gramann-2021.yaml; cat $TMPDIR/ev.py; ls $TMPDIR/bp
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/gramann-2021.yaml"
}
```

```
1	# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
2	# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
3	# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
8	# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
9	# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
10	# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
11	# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
12	# quote checker needs its extracted text (pypdf was used) next to the main text.
13	#
14	# Code read. The paper links no code and has no code or data availability statement. Methods, Data
15	# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
16	# the paper names and not as its analysis scripts.
17	#   BP  github.com/BeMoBIL/bemobil-pipeline, commit 4161fd5f (2024-12-11), the authors' toolbox. Its
18	#       misc/bemobil_detect_motion_startstops.m says it is the movement detector of this paper, and
19	#       misc/bemobil_load_time_frequency_data_of_cluster.m has this study's folder (Spot_Rotation) in
20	#       it. It also holds the repeated clustering. It is later than the paper and may differ from what
[... 1108 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bp; for f in statcond stat_surrogate_pvals stat_surrogate_ci surrogdistrib fdr; do curl -sfL -o $f.m.tmp https://raw.githubusercontent.com/sccn/eeglab/develop/functions/statistics/$f.m && echo ok $f; done; sed -n '/^function/,$p' stat_surrogate_pvals.m.tmp; grep -n "pval\|bootstrap\|'perm'" statcond.m.tmp | head -70; grep -v "^%" fdr.m.tmp; grep -n "statcond\|fdr\|2000\|permut" bemobil_plot_ERSPs.m | head -40
```

**Agent calls Bash**

```bash
grep -n -i "permut" paper/*97749*.txt | grep -o -i ".\{250\}permut.\{300\}" | head; grep -n -i "permut" $TMPDIR/supp.txt | head -40
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/bp; for v in 2019.0 2020.0 2021.0 2021.1; do curl -sfL -o ssp_$v.tmp https://raw.githubusercontent.com/sccn/eeglab/$v/functions/statistics/stat_surrogate_pvals.m && echo "== $v" && sed -n '/^function/,$p' ssp_$v.tmp; done; curl -sfL https://raw.githubusercontent.com/sccn/eeglab/2021.0/functions/statistics/fdr.m | grep -v "^%"; cd - ; sed -n 840,905p entries/gramann-2021/spotrot.py; grep -n "def band\|def desync\|def sync\|def rsa\|def grading\|def amp_rho" -A22 entries/gramann-2021/spotrot.py | sed -n 1,150p
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n '/^## Author/,/^## Verif/p' docs/protocol.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; ls entries/fouke-2025; python tools/entry.py --help
```

```
<persisted-output>
Output too large (44.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bd3yoxk7d.txt

Preview (first 2KB):
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 7000 attempts/fouke-2025-01.yaml; echo; echo -----; grep -n "findings:" -A60 attempts/fouke-2025-01.yaml | head -90; python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s)[:9000])
E
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,glob
for f in glob.glob("entries/fouke-2025/*.ipynb"):
    n=json.load(open(f)); print(f,len(n["cells"]),n["metadata"])
    for c in n["cells"][:14]: print("-----",c["cell_type"],c["metadata"]); print("".join(c["source"])[:900])
E
sed -n 1,80p tools/entry.py | head -120; grep -n "^def \|minutes\|timeout" tools/entry.py | head -80
```

```
entries/fouke-2025/reproduce_fouke_2025.ipynb 59 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
----- markdown {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**Wh
----- code {}
import time
import warnings
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bd3yoxk7d.txt; sed -n 20,420p $F
```

```
1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
   problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bd3yoxk7d.txt; sed -n 420,760p $F
```

```
The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
  `format_error` (files that break their own format, such as unsorted spike
  times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
  claims file).

  Give each finding about the data its `severity`: how much it harms someone
  who uses the dataset. Rate what the finding shows, not how much work it
  took to find.

  | `severity` | Meaning | Examples |
  |---|---|---|
  | `critical` | The data are wrong, and nothing in the files shows it. An analysis that takes them as given comes out wrong. | One recording, session or unit deposited as two. Data filed under the wrong subject, session, area or label. Spikes, signals or events on different clocks. A spike train that holds another unit's spikes. Labels that say the opposite of the data. |
  | `major` | A main analysis is blocked or changed, and the user would notice. | Trials, behaviour or a whole condition missing. A column an analysis needs with no definition. Counts far from the paper's. A scale that cannot be read off the values: one that differs between files or within a series, or is off by a small factor. |
  | `minor` | The problem is evident from the values, or easy to work around. | A wrong unit label or conversion factor (volts that hold millivolts, meters that hold centimetres, degrees that hold radians). A small difference in counts. A missing description that the data make clear. Spike times that only need sorting. |
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bd3yoxk7d.txt; sed -n 760,1000p $F; sed -n 1,420p entries/gramann-2021/spotrot.py
```

```
(default: executed/<entry>)
"""Loading and measures for OpenNeuro ds004460 (Gramann et al. 2021, full-body and joystick rotation).

Where the parameters come from. "M1" to "M6" are the methods in the opening comment of
claims/gramann-2021.yaml, which cites the paper (doi:10.1038/s41598-021-97749-8) and its supplement. "BP" is the
authors' toolbox, github.com/BeMoBIL/bemobil-pipeline at commit 4161fd5f. "Substitution" marks a step the
paper did by hand or with software not run here. "Standard choice" marks a detail that the paper does not give
and that is not expected to change an outcome.

Nothing is written to disk. Files are read over HTTP from the pinned snapshot, EEG in byte ranges.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
import gzip
import io
import itertools
import json
import re
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat devall.py clu5.py gs.py; cat beh2.py | head -120; grep -n "def eeg_subject" -A75 ~/work/encore-registry/encore-registry/entries/gramann-2021/spotrot.py; grep -n "def cluster_table" -A25 ~/work/encore-registry/encore-registry/entries/gramann-2021/spotrot.py;  sed -n 960,1002p ~/work/encore-registry/encore-registry/entries/gramann-2021/spotrot.py
```

```
import sys,os,time,pickle,resource; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
from multiprocessing import Pool
T=os.environ["TMPDIR"]
def beh(s): return sr.behaviour(s)
def go(a):
    r=sr.eeg_subject(a); r["log"]["rss"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6; pickle.dump(r,open(T+f"/r{a[0]:02d}.pkl","wb")); return r["log"]
if __name__=="__main__":
    t=time.time(); sr.files()
    with Pool(4) as p: Q=p.map(beh,sr.SUBJECTS,chunksize=1)
    print("beh",time.time()-t); B=pd.concat([q[0] for q in Q],ignore_index=True); M={s:q[1] for s,q in zip(sr.SUBJECTS,Q)}; pickle.dump((B,M),open(T+"/beh.pkl","wb"))
    d=B.rename(columns={"on:cond":"on","off:cond":"off","first_off:cond":"first_off","rmov:cond":"rmov","mark:cond":"mark"}); ok=(d.r500<=5)&(d.rmov<=5)&~d.first_off&np.isfinite(d.off)
    mon=(d.on-d.t0)[ok].groupby(d.s).mean().mean(); moff=(d.off-d.t0)[ok].groupby(d.s).mean().mean(); print("targets",mon,moff,ok.groupby([d.c,d.s]).sum().groupby("c").mean().to_dict())
    H=pickle.load(open(T+"/H.pkl","rb")); todo=sorted(sr.SUBJECTS,key=lambda s:-sum(sr.eeg_len(s,c) for c in sr.CONDS)); todo=[x for p in zip(todo[:9],todo[::-1][:9]) for x in p]+[todo[9]]
    with Pool(4,maxtasksperchild=1) as p:
        for l in p.imap_unordered(go,[(s,d[d.s==s],H,mon,moff,(.7,.4)) for s in todo]): print(round(time.time()-t),l,flush=True)
import sys,os,time,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
from multiprocessing import Pool
T=os.environ["TMPDIR"]; RL=pickle.load(open(T+"/RL.pkl","rb")); F=np.load(T+"/F.npy")
pos=np.concatenate([r["tal"] for r in RL]); rv=np.concatenate([r["rv"] for r in RL]); sub=np.repeat(sr.SUBJECTS,70); ic=np.tile(np.arange(70),19); lab=np.concatenate([r["lab"] for r in RL]); S=[]
with Pool(4) as p:
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-420 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebd09a4d-be47-4bbb-82d2-495693445505/tool-results/bxzinjhps.txt | grep -n "rho amp\|graded" | cut -c1-420
```

```
208:(0, 'rsc') {'paired': {'physR': 2.4, 'joyR': 17.6, 'between': 25.7}, 'unpaired': {'physR': 2.6, 'joyR': 18.2, 'between': 26.6}, 'test1_by': {'physR': 47.9, 'joyR': 55.6, 'between': 72.4}, 'test1_bh': {'physR': 85.6, 'joyR': 90.6, 'between': 96.8}} rho amp physR [-0.3 -0.7 -0.9 -0.9 -1.  -0.9 -1.  -0.9 -1. ] joyR [-0.3 -0.7 -0.9 -1.  -0.9 -0.7 -0.8 -1.  -1. ]
209:   graded physR [1, 1, 0, 0, 0, 0, 1, 0, 1] [5.0, 6.0, 1.0, 0.0, 2.0, 3.0, 2.0, 1.0, 1.0] joyR [0, 1, 1, 1, 0, 0, 0, 1, 0] [12.0, 58.0, 28.0, 3.0, 8.0, 9.0, 15.0, 7.0, 17.0]
210:(0, 'parietal') {'paired': {'physR': 1.8, 'joyR': 8.2, 'between': 31.1}, 'unpaired': {'physR': 1.9, 'joyR': 8.7, 'between': 32.0}, 'test1_by': {'physR': 22.4, 'joyR': 38.4, 'between': 63.5}, 'test1_bh': {'physR': 73.7, 'joyR': 82.0, 'between': 93.5}} rho amp physR [ 0.1 -1.  -1.  -1.  -1.  -0.8 -0.8 -0.9 -0.9] joyR [-0.9 -1.  -1.  -1.  -1.  -0.8 -0.9 -0.8 -0.7]
211:   graded physR [1, 1, 0, 0, 1, 0, 0, 0, 0] [6.0, 2.0, 3.0, 4.0, 0.0, 1.0, 0.0, 0.0, 0.0] joyR [1, 1, 1, 1, 0, 0, 1, 0, 0] [6.0, 24.0, 10.0, 1.0, 3.0, 14.0, 3.0, 3.0, 10.0]
212:(0, 'occipital') {'paired': {'physR': 1.3, 'joyR': 29.0, 'between': 38.9}, 'unpaired': {'physR': 1.7, 'joyR': 29.7, 'between': 39.7}, 'test1_by': {'physR': 26.6, 'joyR': 69.1, 'between': 71.0}, 'test1_bh': {'physR': 74.1, 'joyR': 91.9, 'between': 91.8}} rho amp physR [-0.8 -1.  -1.  -0.9 -1.  -1.  -1.  -0.9 -0.7] joyR [-0.9 -1.  -0.9 -1.  -1.  -0.9 -0.9 -0.8 -1. ]
213:   graded physR [1, 1, 0, 1, 1, 1, 0, 0, 0] [5.0, 1.0, 2.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0] joyR [1, 1, 1, 1, 1, 1, 0, 0, 0] [16.0, 37.0, 58.0, 17.0, 17.0, 17.0, 20.0, 33.0, 46.0]
214:(0, 'eye') {'paired': {'physR': 18.3, 'joyR': 13.2, 'between': 22.1}, 'unpaired': {'physR': 18.6, 'joyR': 14.0, 'between': 23.1}, 'test1_by': {'physR': 16.5, 'joyR': 17.0, 'between': 25.3}, 'test1_bh': {'physR': 54.4, 'joyR': 59.2, 'between': 75.7}} rho amp physR [-1.  -1.  -1.  -0.5 -0.  -0.6  0.2 -0.8 -1. ] joyR [-0.6 -0.7 -0.   0.5 -0.3  0.2  0.7 -0.
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat > $TMPDIR/mem.py <<'E'
import sys,os,time,pickle,resource; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
T=os.environ["TMPDIR"]; B,M=pickle.load(open(T+"/beh.pkl","rb")); d=B.rename(columns={k+":cond":k for k in("on","off","first_off","rmov","mark")}); H=pickle.load(open(T+"/H.pkl","rb"))
sr.files(); s=max(sr.SUBJECTS,key=lambda s:sum(sr.eeg_len(s,c) for c in sr.CONDS)); print(s,sum(sr.eeg_len(s,c) for c in sr.CONDS)); del M
t=time.time(); r=sr.eeg_subject((s,d[d.s==s],H,.8485,4.7124,(.7,.4))); print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,r["log"])
o=pickle.load(open(T+f"/r{s:02d}.pkl","rb")); C=np.abs(np.corrcoef(r["A"].T,o["A"].T)[:70,70:]); print("min match",C.max(1).min(), np.abs(r["pos"]-o["pos"]).max(), o["log"])
E
python $TMPDIR/mem.py
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat > $TMPDIR/b3.py <<'E'
import sys,os,pickle,itertools; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd, scipy.stats as ss
T=os.environ["TMPDIR"]; B,M=pickle.load(open(T+"/beh.pkl","rb"))
for w in (True,False):
  for st in("yaw0","yaw0b"):
    for ru in("abs","signed"):
      V=sr.heading_error(B,st,ru,w); A=sr.cell_means(V); S=sr.cell_means(V,False); m=A.mean(2)
      P=[("c%d"%e,ss.wilcoxon(m[:,0,i],m[:,1,i]).pvalue) for i,e in enumerate((45,90,135))]+[(f"{c}{i}{j}",ss.wilcoxon(m[:,ci,i],m[:,ci,j]).pvalue) for ci,c in enumerate(("phys","joy")) for i,j in((0,1),(0,2),(1,2))]
      print(w,st,ru,{k:"%.2g"%v for k,v in P}); print("   t",{(d,e):("%.2g"%ss.ttest_rel(S[:,1,di,ei],S[:,0,di,ei]).pvalue,round(abs(S[:,1,di,ei].mean())-abs(S[:,0,di,ei].mean()),1)) for di,d in enumerate(("cw","acw")) for ei,e in enumerate((45,90,135))})
ctr=np.arange(25,146,10)
for w in(True,False):
 for fill in(False,True):
  for ru in("abs","signed"):
    e=-np.where(B.dir=="clock",1,-1)*(B.yaw3-B.yaw0); d=B.assign(e=sr.wrap(e) if w else e); 
    if not fill: d=d[~d.ang.isin([67,112])]
    x=d.e.abs() if ru=="abs" else d.e; g=x.groupby([d.s,d.c]); dv=x-g.transform("mean"); dv=dv if ru=="abs" else dv.abs(); d=d[dv<=3*g.transform("std")]
    d=d.assign(k=ctr[np.clip(np.floor((d.ang-20)/10).astype(int),0,12)]); p=d.groupby(["c","dir","k","s"]).e.mean().unstack()
    for r in("median","mean"):
      o=[]
      for c in sr.CONDS:
        for di in("clock","anticlock"):
          y=getattr(p.loc[c,di],r)(axis=1); z=[np.nan]+[a+(b-a)*u/(u-v) for (a,u),(b,v) in zip(list(y.items())[:-1],list(y.items())[1:]) if u>0>=v]; o.append(round(z[-1],1))
      print(w,fill,ru,r,o)
print(B.ang.min(),B.ang.max(),sorted(B.ang.unique())[:6])
for th in("cond","both"):
 for bp in("","_bp"):
  n=th+bp; d=B; du=d["off:"+n]-d["on:"+n]; ok=(d["on:"+n]<d.t1)&(du>.5)&(du<15)&~d["mark:"+n]&(d.r200<=5); dd=d[ok]; u=du[ok].groupby([dd.c,dd.s]).mean().groupby("c").agg(["mean","std"]).round(2); E=np.stack(dd["edges:"+n]); a=pd.DataFrame(E).groupby([dd.c.values,dd.s.values]).mean().groupby(level=0).mean().loc[["body","joy"]]; print(n,ok.groupby(B.c).sum().to_dict(),u.values.tolist(),"\n body",a.iloc[0].round(1).tolist(),"\n joy",a.iloc[1].round(1).tolist(),"\n (a)",a.mean().round(1).tolist(),"\n (b)",E.mean(0).round(1).tolist(),"\n joy x1.5",((a.iloc[0]+a.iloc[1]*1.5)/2).round(1).tolist(), "max v: bin upper edges maxima")
E
python $TMPDIR/b3.py; date -u
```

```
[0;93m2027-01-01 16:58:14.270553704 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
2 1813860
206.13120102882385 2.596168 {'s': 2, 'bad': 11, 'bad_body': 6, 'bad_joy': 6, 'rank': 145, 'frames': 326450, 'it1': 40, 'it2': 37, 'grad': 0.0025794723640450074, 'coreg_mm': 2.716023509479448, 'rv_median': 0.25646136292146937, 'brain70': 5, 't_read': 63.1, 't_ica': 124.5, 't_dip': 6.7, 't_ersp': 11.4}
min match 0.9928345549253923 179.09462328914 {'s': 2, 'bad': 11, 'bad_body': 6, 'bad_joy': 6, 'rank': 145, 'frames': 326450, 'it1': 50, 'it2': 26, 'grad': 0.002495328925400493, 'coreg_mm': 2.716023509479448, 'rv_median': 0.2725884374543515, 'brain70': 5, 't_read': 99.9, 't_ica': 186.4, 't_dip': 11.4, 't_ersp': 20.5, 'rss': 5.008588}
```

```
True yaw0 abs {'c45': '7.6e-06', 'c90': '3.8e-06', 'c135': '7.6e-06', 'phys01': '0.08', 'phys02': '1.1e-05', 'phys12': '7.6e-06', 'joy01': '0.00016', 'joy02': '0.00021', 'joy12': '0.0062'}
   t {('cw', 45): ('0.0056', np.float64(5.4)), ('cw', 90): ('0.37', np.float64(1.9)), ('cw', 135): ('0.54', np.float64(1.7)), ('acw', 45): ('0.24', np.float64(2.1)), ('acw', 90): ('0.25', np.float64(3.2)), ('acw', 135): ('0.0019', np.float64(8.8))}
True yaw0 signed {'c45': '7.6e-06', 'c90': '3.8e-06', 'c135': '7.6e-06', 'phys01': '0.066', 'phys02': '2.7e-05', 'phys12': '1.1e-05', 'joy01': '0.00013', 'joy02': '0.00016', 'joy12': '0.0053'}
   t {('cw', 45): ('0.0071', np.float64(5.3)), ('cw', 90): ('0.37', np.float64(1.9)), ('cw', 135): ('0.49', np.float64(2.0)), ('acw', 45): ('0.21', np.float64(2.3)), ('acw', 90): ('0.25', np.float64(3.2)), ('acw', 135): ('0.0023', np.float64(8.4))}
True yaw0b abs {'c45': '7.6e-06', 'c90': '3.8e-06', 'c135': '7.6e-06', 'phys01': '0.087', 'phys02': '1.9e-05', 'phys12': '1.1e-05', 'joy01': '0.00013', 'joy02': '0.00021', 'joy12': '0.0062'}
   t {('cw', 45): ('0.0071', np.float64(5.3)), ('cw', 90): ('0.37', np.float64(1.9)), ('cw', 135): ('0.53', np.float64(1.8)), ('acw', 45): ('0.23', np.float64(2.2)), ('acw', 90): ('0.26', np.float64(3.1)), ('acw', 135): ('0.0018', np.float64(8.8))}
True yaw0b signed {'c45': '7.6e-06', 'c90': '3.8e-06', 'c135': '7.6e-06', 'phys01': '0.087', 'phys02': '1.9e-05', 'phys12': '1.1e-05', 'joy01': '9.5e-05', 'joy02': '0.00016', 'joy12': '0.0053'}
   t {('cw', 45): ('0.008', np.float64(5.2)), ('cw', 90): ('0.37', np.float64(1.9)), ('cw', 135): ('0.49', np.float64(2.0)), ('acw', 45): ('0.21', np.float64(2.3)), ('acw', 90): ('0.25', np.float64(3.1)), ('acw', 135): ('0.0023', np.float64(8.4))}
False yaw0 abs {'c45': '7.6e-06', 'c90': '3.8e-06', 'c135': '7.6e-06', 'phys01': '0.13', 'phys02': '1.1e-05', 'phys12': '1.1e-05', 'joy01': '0.00013', 'joy02': '0.00079', 'joy12': '0.0046'}
   t {('cw', 45): ('0.0044', np.float64(7.0)), (
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat >> entries/gramann-2021/spotrot.py <<'E'


# ---------------------------------------------------------------- the EEG analysis step by step

STORE = {}                                       # components of all participants, shared with forked workers
MAX_DIST = 17.2                                  # claims file: square root of the RSC spread of 296
VARIANTS = [dict(name="main"), dict(name="pre200", pre="r200"), dict(name="shift", shift=0.1),
            dict(name="base_ersp", base="ersp"), dict(name="avg_bp", avg="bp")]   # the open points of M5


def eeg_trials(B, reading="cond"):
    """Trials with the movement markers of one reading of M1 as plain columns, and the warp targets: the mean
    latencies of movement onset and offset over epochs, then participants (M5)."""
    d = B.rename(columns={f"{k}:{reading}": k for k in ("on", "off", "first_off", "rmov", "mark")})
    ok = (d.r500 <= 5) & (d.rmov <= 5) & ~d.first_off & np.isfinite(d.off)
    m = lambda x: float((x - d.t0)[ok].groupby(d.s).mean().mean())
    return d, m(d.on), m(d.off)


def _eeg_job(a):
    r = eeg_subject(a)
    del r["E"]
    return r


def all_subjects(d, H, mon, moff, pool):
    """eeg_subject for everyone. Long and short recordings alternate, to keep the memory of four workers low."""
    todo = sorted(SUBJECTS, key=lambda s: -sum(eeg_len(s, c) for c in CONDS))
    h = len(todo) // 2
    todo = [x for p in zip(todo[:h], todo[::-1][:h]) for x in p] + todo[h:len(todo) - h]
    for r in pool.imap_unordered(_eeg_job, [(s, d[d.s == s], H, mon, moff, (0.7, 0.4)) for s in todo]):
        r["tal"] = mni2tal(r["pos"])
        STORE[r["s"]] = r
    return [STORE[s] for s in SUBJECTS]


def nearest(tab, name):
    return tab.assign(d=np.linalg.norm(tab[["x", "y", "z"]] - np.array(LEGEND[name]), axis=1)).sort_values("d")


def pick(tab, ranked, name):
    """The cluster used downstream. RSC: the cluster the ranking scored. Others: the qualifying cluster (14 or more
    participants, M4) nearest to the legend's centroid. Assumption: when that one lies more than 17.2 units away,
    so that it is another source, the nearest cluster with at least 10 participants is analysed in its place."""
    t = nearest(tab, name)
    if name == "rsc":
        return t[t.k == ranked].iloc[0]
    q = t[t.n_sub >= 14]
    return q.iloc[0] if len(q) and q.iloc[0].d <= MAX_DIST else t[t.n_sub >= 10].iloc[0]


def members(L, k, lab, name):
    """Components of a cluster after ICLabel cleaning. Assumption: "brain and other, threshold 0.7" (Methods) is
    read as leaving out components that ICLabel gives an artefact class with more than 0.7. The eye and neck
    clusters are artefacts themselves and are not cleaned."""
    i = L == k
    return i & ~(lab[:, 1:6].max(1) > 0.7) if name in ("rsc", "parietal", "occipital") else i


def _group_job(a):
    s, comps, full, d, mot, mon, moff, tout = a
    r = STORE[s]
    e = cluster_ersp((r, list(comps), d, mon, moff, tout, VARIANTS if full else VARIANTS[:1]))
    w = velocity_bins((r, list(comps), d, mot))
    return (s, comps), (e[1], e[2], w[1], w[2])


def _ersp_job(a):
    key, P, claim, k, boot, bp_avg = a
    return key, ersp_maps(P, claim, k, boot, bp_avg)


def _rsa_job(a):
    key, W, claim, k = a
    return key, rsa(W, claim, k)


def worst(E, cond, b, win):
    """Smallest Benjamini-Hochberg q of any bin is not kept; this gives the band summary as text."""
    m, neg, pos = band(E, cond, b, win)
    return f"{m:+.2f} dB ({neg:.0f}% below, {pos:.0f}% above)"


# ---------------------------------------------------------------- criteria of the claims file, as code

def judge_ersp(claim, E, pre, out, tout, alpha="alpha"):
    """Outcome of a fig3 claim from E = {cluster: ersp_maps}. pre and out: masks of the times between sphere onset
    and movement onset, and of the outward rotation."""
    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
    pick3 = lambda full, part: R if full else P if part else N
    B = lambda n, c, b, w=out: band(E[n], c, b, w)
    D, S = (lambda *a: desync(B(*a))), (lambda *a: sync(B(*a)))
    if claim == "fig3-neck-ersp":
        x = [B("neck", "joyR", b)[0] for b in ("theta", alpha, "13-60")]
        j = all(D("neck", "joyR", b) for b in ("theta", alpha, "13-60")) and max(x[:2]) < x[2]
        p = S("neck", "physR", "3-10")
        return pick3(j and p, j or p)
    if claim == "fig3-eye-ersp":
        j = all(D("eye", "joyR", b) for b in ("theta", alpha, "13-60"))
        p = S("eye", "physR", alpha) and S("eye", "physR", "hibeta")
        return pick3(j and p, j or p)
    if claim == "fig3-rsc-difference":               # maps are joyR minus physR: physR larger is negative
        t, a, g = (B("rsc", "diff", b) for b in ("theta", "alphabeta", "gamma"))
        return pick3(desync(t) and desync(a) and g[1] + g[2] > 0 and max(t[0], a[0]) < g[0], desync(t) or desync(a))
    if claim == "fig3-parietal-occipital-difference":
        x = [D(n, "diff", "alphabeta") for n in ("parietal", "occipital")]
        return pick3(all(x), any(x))
    if claim == "fig3-rsc-physr-synchronization":
        x = [S("rsc", "physR", b) for b in ("theta", "alphabeta")]
        return pick3(all(x), any(x))
    if claim == "fig3-parietal-joyr":
        de = D("parietal", "joyR", "3-9") and D("parietal", "joyR", "beta")

        def first(b):
            m, s = E["parietal"]["joyR"]
            f = (FREQS >= EDGES[b][0]) & (FREQS <= EDGES[b][1])
            i = np.flatnonzero((s[f] & (m[f] < 0)).any(0))
            return tout[i[0]] if len(i) else np.inf
        return pick3(S("parietal", "joyR", "theta", pre) and de and first("3-9") < first("beta"), de)
    if claim == "fig3-parietal-physr":
        b = S("parietal", "physR", alpha) and S("parietal", "physR", "beta")
        a = S("parietal", "physR", "theta", pre) and S("parietal", "physR", alpha, pre)
        return pick3(a and b, b)
    if claim == "fig3-occipital-joyr":
        de = all(D("occipital", "joyR", b) for b in ("theta", alpha, "13-60"))
        return pick3(S("occipital", "joyR", "theta", pre) and de, de)
    if claim == "fig3-occipital-physr":
        t = tout[out]
        mid = (tout >= t[0] + (t[-1] - t[0]) / 4) & (tout <= t[-1] - (t[-1] - t[0]) / 4)
        th, al, ga = B("occipital", "physR", "theta", mid), B("occipital", "physR", alpha), B("occipital", "physR", "gamma")
        a, g = th[1] > 0, ga[2] > ga[1]
        return pick3(a and g and al[2] > 0 and al[1] == 0, a or g)
    if claim == "fig3-alpha-desync-joyr":
        x = {n: B(n, "joyR", alpha) for n in ("rsc", "parietal", "occipital")}
        post = desync(x["parietal"]) and desync(x["occipital"])
        return pick3(post and desync(x["rsc"]) and x["rsc"][0] > max(x["parietal"][0], x["occipital"][0]), post)
    if claim == "fig3-no-alpha-desync-physr":
        return R if all(B(n, "physR", alpha)[1] == 0 for n in ("rsc", "parietal", "occipital")) else N
    raise KeyError(claim)


RSA_PAPER = {"neck": (39, 0, 30), "eye": (20, 35, 40), "rsc": (7, 14, 15), "parietal": (5, 16, 33),
             "occipital": (0, 22, 44)}           # percent of fields, test II: physR, joyR, between (claims file)


def judge_rsa(claim, Q, reading="paired"):
    """Outcome of a fig2 or supp-rsa claim from Q = {cluster: rsa}."""
    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
    pick3 = lambda full, part: R if full else P if part else N
    g = lambda n, c: grading(Q[n], c, reading)
    if claim.startswith("supp-rsa-"):
        n = claim[9:]
        w = np.array(RSA_PAPER[n], float)
        x = [np.array([Q[n]["pct"][r][c] for c in ("physR", "joyR", "between")]) for r in ("paired", "unpaired")]
        tol = np.where(w == 0, 0.5, 0.1 * w)
        return pick3(any((abs(v - w) <= tol).all() for v in x), any((np.argsort(v) == np.argsort(w)).all() for v in x))
    if claim == "fig2-neck-amplitude-velocity":
        a = amp_rho(Q["neck"])[:, 0] > 0
        amp = a.sum() >= 5 and a[0] and a[3:8].sum() >= 3
        return pick3(amp and g("neck", "body").graded[3:8].sum() >= 3 and not g("neck", "joy").graded.any(), amp)
    if claim == "fig2-eye-amplitude-velocity":
        a = amp_rho(Q["eye"])[0]
        m = ss.spearmanr(np.arange(10), Q["eye"]["amp"][:, 0].mean(0)).statistic
        d = g("eye", "body").graded.iloc[0] and g("eye", "joy").graded.iloc[0]
        f = (a < 0).all() or m < 0
        return pick3(f and d, f or d)
    if claim == "fig2-brain-amplitude-falls":
        k = sum(int((amp_rho(Q[n])[:, c] < 0).sum() > 4) for n in ("rsc", "parietal", "occipital") for c in (0, 1))
        return pick3(k == 6, k >= 3)
    if claim == "fig2-joyr-broad-distance":
        x = {n: g(n, "joy").graded.values for n in ("rsc", "parietal", "occipital")}
        al = all(v[1:3].any() for v in x.values())
        return pick3(al and all(v[0] for v in x.values()) and x["rsc"][3:6].any() and x["occipital"][3:6].any(), al)
    if claim == "fig2-physr-narrow-distance":
        h = []
        for n, ok in (("rsc", (1,)), ("parietal", (2, 3))):
            t = g(n, "body")
            i = int(t.sig_pct.values.argmax())
            h.append(i in ok and bool(t.graded.iloc[i]))
        return pick3(all(h), any(h))
    if claim == "fig2-occipital-physr-none":
        return R if Q["occipital"]["pct"][reading]["physR"] < 0.5 else N
    raise KeyError(claim)
E
python - <<'E'
import re
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
i=s.index("def worst("); j=s.index("# ---------------------------------------------------------------- criteria of")
s=s[:i]+s[j:]; open(p,"w").write(s)
E
cat > $TMPDIR/jg.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
T=os.environ["TMPDIR"]; E,Q,PRE,OUT=pickle.load(open(T+"/EQ.pkl","rb")); tout=pickle.load(open(T+"/G.pkl","rb"))["tout"][8:]
import yaml; C=[c["id"] for c in yaml.safe_load(open("claims/gramann-2021.yaml"))["claims"]]
z=lambda s:{"reproduced":"R","partially_reproduced":"P","not_reproduced":"N"}[s]
for c in C:
    if c.startswith("fig3"):
        o=[z(sr.judge_ersp(c,{n:E[(j,n,"main",False)] for n in sr.LEGEND},PRE,OUT,tout)) for j in range(5)]
        v={w:z(sr.judge_ersp(c,{n:E[(0,n,w,False)] for n in sr.LEGEND},PRE,OUT,tout)) for w in("pre200","shift","base_ersp","avg_bp")}; v["boot"]=z(sr.judge_ersp(c,{n:E[(0,n,"main",True)] for n in sr.LEGEND},PRE,OUT,tout)); v["alpha_b"]=z(sr.judge_ersp(c,{n:E[(0,n,"main",False)] for n in sr.LEGEND},PRE,OUT,tout,"alpha_b"))
        print(c,"".join(o),v)
    if c.startswith("fig2") or c.startswith("supp-rsa"):
        print(c,*["".join(z(sr.judge_rsa(c,{n:Q[(j,n)] for n in sr.LEGEND},r)) for j in range(5)) for r in("paired","unpaired")])
E
python $TMPDIR/jg.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/jg.py", line 3, in <module>
    import yaml; C=[c["id"] for c in yaml.safe_load(open("claims/gramann-2021.yaml"))["claims"]]
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'yaml'
Fri Jan  1 16:59:11 UTC 2027
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; sed -i 's/^import yaml.*/import re; C=re.findall(r"^- id: (\\S+)",open("claims\/gramann-2021.yaml").read(),re.M)/' $TMPDIR/jg.py; python $TMPDIR/jg.py; date -u; python3 -c "import yaml,jsonschema,nbformat; print('ok')"; sed -n '/^if/,$p' $TMPDIR/clu5.py | head -3; nproc
```

```
fig2-neck-amplitude-velocity RRRRR RRRRR
supp-rsa-neck NNNNN NNNNN
fig2-eye-amplitude-velocity PRRPP PRRPP
supp-rsa-eye NPPPN NPPPN
fig2-brain-amplitude-falls RRPRR RRPRR
fig2-joyr-broad-distance PPPPP PPPPP
fig2-physr-narrow-distance PPNNN PPNNN
fig2-occipital-physr-none NNNNR NNNNR
supp-rsa-rsc PPPPP PPPPP
supp-rsa-parietal PPPPP PPPPP
supp-rsa-occipital PPNPP PPNPP
fig3-neck-ersp PPPNP {'pre200': 'N', 'shift': 'P', 'base_ersp': 'P', 'avg_bp': 'N', 'boot': 'N', 'alpha_b': 'P'}
fig3-eye-ersp NNNNN {'pre200': 'N', 'shift': 'N', 'base_ersp': 'N', 'avg_bp': 'N', 'boot': 'N', 'alpha_b': 'N'}
fig3-rsc-difference NNNNN {'pre200': 'N', 'shift': 'N', 'base_ersp': 'N', 'avg_bp': 'N', 'boot': 'N', 'alpha_b': 'N'}
fig3-parietal-occipital-difference PPNRN {'pre200': 'P', 'shift': 'R', 'base_ersp': 'P', 'avg_bp': 'P', 'boot': 'N', 'alpha_b': 'P'}
fig3-rsc-physr-synchronization NNNNN {'pre200': 'N', 'shift': 'N', 'base_ersp': 'N', 'avg_bp': 'N', 'boot': 'N', 'alpha_b': 'N'}
fig3-parietal-joyr NNRNN {'pre200': 'N', 'shift': 'N', 'base_ersp': 'N', 'avg_bp': 'N', 'boot': 'N', 'alpha_b': 'N'}
fig3-parietal-physr NNNNN {'pre200': 'N', 'shift': 'R', 'base_ersp': 'N', 'avg_bp': 'N', 'boot': 'N', 'alpha_b': 'N'}
fig3-occipital-joyr PPNPR {'pre200': 'P', 'shift': 'P', 'base_ersp': 'P', 'avg_bp': 'P', 'boot': 'P', 'alpha_b': 'P'}
fig3-occipital-physr NNNNN {'pre200': 'N', 'shift': 'N', 'base_ersp': 'N', 'avg_bp': 'N', 'boot': 'N', 'alpha_b': 'N'}
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat > $TMPDIR/fi.py <<'E'
import sys,os,json,io,collections; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd, requests
f=sr.files(); print(len(f)); 
print(json.loads(sr.fetch("dataset_description.json"))); print(sr.fetch("README").decode()[:3500])
p=sr.read_tsv("participants.tsv"); print(p.to_string()); print(json.loads(sr.fetch("participants.json")))
print([x for x in f if "source" in x.lower() or "ssq" in x.lower() or "ipq" in x.lower() or "pheno" in x.lower() or "question" in x.lower()])
c=collections.defaultdict(list)
for k,v in f.items(): c[v["id"]].append((k,v["size"]))
print("dups",[v for v in c.values() if len(v)>1 and v[0][1]>20000]); print("EEG distinct ids",len({v["id"] for k,v in f.items() if k.endswith("eeg.eeg")}),len([k for k in f if k.endswith("eeg.eeg")]))
print({k:v["size"] for k,v in f.items() if k.startswith("sub-06") and "motion" in k}); print([k for k in f if "events.json" in k][:3], json.loads(sr.fetch([k for k in f if "events.json" in k][0])))
print("PhaseSpace missing",[s for s in range(1,21) if not any(k.startswith(f"sub-{s:02d}/ses-body/motion") and "PhaseSpace" in k and k.endswith("motion.tsv") for k in f)])
r=[]
for s in range(1,21):
  for cc in sr.CONDS:
    q=sr.motion_path(s,cc); j=json.loads(sr.fetch(q.replace(".tsv",".json"))); r.append((s,cc,j.get("SamplingFrequency"),j.get("SamplingFrequencyEffective"),f[q]["size"]))
print(pd.DataFrame(r).to_string())
ch=sr.read_tsv(sr.stem(3,"body")+"_task-Rotation_channels.tsv"); print(ch.iloc[150:].to_string())
for cc in sr.CONDS: print(sr.read_tsv(sr.motion_path(3,cc).replace("motion.tsv","channels.tsv")).to_string())
E
python $TMPDIR/fi.py; cat > $TMPDIR/ep.sh <<'E'
exec uv run --no-project --with pyyaml --with jsonschema --with nbformat python tools/entry.py "$@"
E
bash $TMPDIR/ep.sh check entries/gramann-2021 | tail -5
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cat > $TMPDIR/gap.py <<'E'
import sys,os,json; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np
from multiprocessing import Pool
def g(a):
    s,c=a; t,q,p,o=sr.load_motion(s,c); ev=sr.read_tsv(sr.stem(s,c)+"_task-Rotation_events.tsv"); d=np.diff(t); i=d.argmax(); return s,c,len(t),round((len(t)-1)/(t[-1]-t[0]),2),round(1/np.median(d),2),round(d.max(),2),round(t[i],1),int((d>.5).sum()),round(o,2),int(ev.value.astype(str).str.startswith("posori").sum()), round(float(np.abs(p).max()),2), round(float(np.nanmin(p)),2)
if __name__=="__main__":
    sr.files()
    with Pool(4) as p:
        for r in p.map(g,[(s,c) for c in sr.CONDS for s in range(1,21)],chunksize=1): print(r)
E
python $TMPDIR/gap.py
```

```
602
{'Acknowledgements': 'We gratefully acknowledge the help of Jonna Jürs and Yiru Chen with the data acquisition and pre-processing.', 'Authors': ['Gramann, K.', 'Hohlefeld, F.U.', 'Gehrke, L.', 'Klug, M'], 'BIDSVersion': 'n/a', 'DatasetDOI': 'doi:10.18112/openneuro.ds004460.v1.1.0', 'DatasetType': 'raw', 'Funding': ['the German Research Foundation (DFG) Grant No. GR 2627/8-1, Open Access funding enabled and organized by Projekt DEAL.'], 'License': 'CC0', 'Name': 'EEG and motion capture data set for a full-body/joystick rotation task', 'ReferencesAndLinks': ['Human cortical dynamics during full-body heading changes', 'https://doi.org/10.1038/s41598-021-97749-8'], 'EthicsApprovals': ['The experimental procedures were approved by the local ethics committee (Technische Universität Berlin, Germany) and the research was performed in accordance with the ethics guidelines. The study was conducted in accordance to the Declaration of Helsinki and all participants signed a written informed consent.'], 'HowToAcknowledge': 'Please cite as "Gramann, K., Hohlefeld, F. U., Gehrke, L., & Klug, M. (2021). Human cortical dynamics during full-body heading changes. Scientific Reports, 11(1), 18186"'}
An EEG + motion capture data set, analyzed and published in "Gramann, K., Hohlefeld, F. U., Gehrke, L., & Klug, M. (2021). Human cortical dynamics during full-body heading changes. Scientific Reports, 11(1), 18186".

Used as a BIDS-example data set for EEG + motion : https://github.com/bids-standard/bids-examples/tree/master/motion_spotrotation

Overview
--------
This is the "Spot rotation" dataset.
It contains EEG and motion data collected from 20 subjects
collected at the Berlin Mobile Brain-Body Imaging Lab,
while they rotated their heading in physical space or on flat screen using a joystick.
Detailed description of the paradigm can be found in the following reference:

Gramann.K, Hohlefeld, F. U., Gehrke, L., and Klug, M. 
"Human cortical dynamics during full-body heading changes".

[... 167 more lines not kept]
```

```
(1, 'body', 170909, np.float64(89.3), np.float64(89.53), np.float64(1.97), np.float64(1885.8), 2, 0.03, 0, 1.6, -0.78)
(2, 'body', 306405, np.float64(89.48), np.float64(89.53), np.float64(0.07), np.float64(206.5), 0, 0.03, 0, 1.67, -0.96)
(3, 'body', 180348, np.float64(73.87), np.float64(89.53), np.float64(0.07), np.float64(736.3), 0, 0.01, 572, 1.69, -0.84)
(4, 'body', 139113, np.float64(84.44), np.float64(89.53), np.float64(0.07), np.float64(0.1), 0, 0.03, 572, 1.78, -1.0)
(5, 'body', 174952, np.float64(89.5), np.float64(89.53), np.float64(0.07), np.float64(1428.4), 0, 0.03, 572, 1.7, -0.9)
(6, 'body', 171776, np.float64(78.05), np.float64(89.53), np.float64(26.27), np.float64(31.2), 2, 0.03, 572, 2.53, -2.12)
(7, 'body', 203811, np.float64(87.53), np.float64(89.53), np.float64(0.22), np.float64(2307.8), 0, 0.05, 572, 1.9, -1.24)
(8, 'body', 87843, np.float64(80.15), np.float64(89.53), np.float64(0.07), np.float64(738.9), 0, 0.02, 135, 2.03, -0.59)
(9, 'body', 164301, np.float64(89.4), np.float64(89.53), np.float64(0.04), np.float64(0.2), 0, 0.07, 572, 1.67, -0.67)
(10, 'body', 182522, np.float64(84.71), np.float64(89.53), np.float64(0.06), np.float64(1135.1), 0, 0.05, 572, 5.01, -0.51)
(11, 'body', 165132, np.float64(89.01), np.float64(89.53), np.float64(0.08), np.float64(689.6), 0, 0.6, 572, 1.79, -0.65)
(12, 'body', 182043, np.float64(86.64), np.float64(89.53), np.float64(0.07), np.float64(1491.1), 0, 0.03, 572, 1.54, -0.94)
(13, 'body', 198650, np.float64(89.37), np.float64(89.53), np.float64(0.07), np.float64(612.0), 0, 0.06, 572, 1.61, -0.86)
(14, 'body', 278183, np.float64(89.15), np.float64(89.53), np.float64(0.16), np.float64(69.6), 0, 0.03, 572, 1.83, -1.65)
(15, 'body', 196352, np.float64(85.42), np.float64(89.53), np.float64(0.08), np.float64(977.5), 0, 0.01, 572, 1.71, -0.47)
(16, 'body', 118536, np.float64(64.96), np.float64(89.53), np.float64(0.07), np.float64(1529.7), 0, 0.02, 572, 1.52, -0.48)
(17, 'body', 150427, np.float64(86.15), np.float64(89.
[... 23 more lines not kept]
```

**Agent**

Data checks are done, and the yaml, jsonschema and nbformat packages work through `uv`. Now writing the first notebook, covering data checks, findings and behaviour.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/build.py <<'E'
import sys,re,nbformat as nf
src,dst=sys.argv[1:]; nb=nf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
for n,b in enumerate(re.split(r"(?m)^#%% ",open(src).read())[1:]):
    h,_,t=b.partition("\n"); h=h.split(); t=t.strip("\n"); c=(nf.v4.new_markdown_cell if h[0]=="md" else nf.v4.new_code_cell)(t); c["id"]=f"c{n:03d}"
    if h[1:]: c.metadata["tags"]=h[1:]
    nb.cells.append(c)
nf.write(nb,dst)
E
cat > $TMPDIR/nb/b.txt <<'E'
#%% md
# Gramann et al. (2021), part 1: dataset checks, heading error, reaction time and movement

**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).

**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0). The paper cites no dataset version. 1.1.0 is the version the claims file and the task name, and it is a published snapshot, so its files are fixed. Files are read at the addresses that OpenNeuro's API gives for this snapshot (`spotrot.files`); nothing is written to disk.

**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement (PDF) and the images of Figures 1 to 3.

**Parts.** This notebook holds the data check, the findings about the dataset and the claims on behaviour. `eeg.ipynb` holds the claims on source clusters, velocity-related amplitudes (Figure 2) and spectral perturbations (Figure 3). M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`.

| Claim | Tested |
|---|---|
| `fig1d-physr-smaller-error`, `fig1d-eccentricity-effect`, `fig1d-interaction`, `fig1d-error-by-eccentricity`, `fig1d-joyr-increases`, `fig1d-physr-135-only`, `fig1d-physr-45-90-same` | here |
| `supp-relative-eccentricity`, `supp-relative-direction`, `supp-relative-interactions`, `supp-relative-joyr-larger`, `supp-relative-flip-110` | here |
| `supp-reaction-time`, `supp-reaction-time-no-direction`, `supp-velocity-bins` | here |
| `supp-presence`, `supp-sickness-increase`, `supp-sickness-same` | blocked, `data_missing`: the questionnaires are not in the dataset |
| all `fig1e-`, `fig2-`, `fig3-` and `supp-rsa-` claims | in `eeg.ipynb` |
#%% code
import json
import time
from multiprocessing import get_context

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as ss

import spotrot as sr

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 100)
t_start = time.time()
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "0.55"
NAME = {"body": "physR", "joy": "joyR"}
files = sr.files()
with get_context("fork").Pool(4) as pool:
    got = pool.map(sr.behaviour, sr.SUBJECTS, chunksize=1)
B = pd.concat([g[0] for g in got], ignore_index=True)
MOT = {s: g[1] for s, g in zip(sr.SUBJECTS, got)}
print(f"{len(files)} files in {sr.DATASET} {sr.TAG}; {len(B)} test trials of {B.s.nunique()} participants, "
      f"loaded in {time.time() - t_start:.0f} s")
#%% md
## Data check

The trials come from the marker strings of `events.tsv`, the heading from the quaternions of the head (`HTCVive`, physR) or of the joystick-controlled view (`VIRPos`, joyR).
#%% code sanity
n = B.groupby(["c", "s"]).size().unstack(0)
print("Test trials per participant: physR", sorted(n["body"].unique()), " joyR", sorted(n["joy"].unique()))
k = B.groupby(["c", "s", "dir", "speed"]).size()
print("Trials per participant, condition, direction and speed: min", k.min(), "max", k.max())
a = B[(B.s == 1) & (B.c == "body")].ang.value_counts().sort_index()
print("Sphere end angles (degrees: trials), sub-01 physR:", a.to_dict())
r = sr.trials(sr.read_tsv(sr.stem(8, "body") + "_task-Rotation_events.tsv"))
r = r[r.type == "test"]
print(f"sub-08 physR: {len(r)} test trials started, {int(r.t3.notna().sum())} completed (the participant who stopped); "
      f"joyR: {(sr.trials(sr.read_tsv(sr.stem(8, 'joy') + '_task-Rotation_events.tsv')).type == 'test').sum()}")
rows = []
for c in sr.CONDS:
    d = B[B.c == c]
    v = np.concatenate([MOT[s][c][2] for s in sr.SUBJECTS])
    rows.append(dict(condition=NAME[c], outward_s=(d.t1 - d.t0).mean(), sphere_deg_per_s_min=(d.ang / (d.t1 - d.t0)).min(),
                     sphere_deg_per_s_max=(d.ang / (d.t1 - d.t0)).max(), yaw_speed_median=np.median(v),
                     yaw_speed_99=np.quantile(v, .99), turned_deg_median=(d.yaw0 - [np.interp(t, *MOT[s][c][:2]) for s, t in zip(d.s, d.t2)]).abs().median(),
                     sphere_deg_median=d.ang.median()))
print(pd.DataFrame(rows).round(2).to_string(index=False))
eeg = {p: v for p, v in files.items() if p.endswith("_eeg.eeg")}
print(f"EEG recordings: {len(eeg)}, with distinct content ids: {len({v['id'] for v in eeg.values()})}; "
      f"frames (160 channels, float32, 1000 Hz): {min(v['size'] for v in eeg.values()) // 640} to {max(v['size'] for v in eeg.values()) // 640}")
#%% md
Each of the 19 analysed participants has 140 test trials in each condition, as the paper says, and sub-08 is the participant who stopped (30 trials of physR). No EEG recording is stored twice. Yaw is in degrees after conversion from quaternions, and participants turn about as far as the sphere moved.

**Clock.** Events are on the EEG clock, motion on its own (`latency` column). The two are joined by the difference of `acq_time` in `scans.tsv`. The task program also logged the yaw at each marker in 18 of 20 participants (`posori` strings), so the join can be tested: the yaw read from the motion file at the marker should equal the logged yaw, and differ when the files are shifted.
#%% code sanity
def clock_error(a):
    s, c = a
    ev = sr.read_tsv(sr.stem(s, c) + "_task-Rotation_events.tsv")
    d = sr.trials(ev)
    if "p_start_outward_rotation" not in d:
        return s, c, np.full(5, np.nan)
    t, q, _, _ = sr.load_motion(s, c)
    y = sr.yaw_of(q)
    out = []
    for shift in (-0.5, -0.1, 0, 0.1, 0.5):
        e = np.concatenate([np.interp(d[m] + shift, t, y) - d[p] for m, p in
                            (("t1", "p_end_outward_rotation"), ("t3", "p_end_back_rotation"))])
        e = e[np.isfinite(e)]
        z = np.exp(1j * np.radians(e))
        out.append(np.median(np.abs(np.degrees(np.angle(z / np.exp(1j * np.angle(z.mean())))))))
    return s, c, np.array(out)


with get_context("fork").Pool(4) as pool:
    ck = pool.map(clock_error, [(s, c) for s in sr.SUBJECTS for c in sr.CONDS], chunksize=1)
E = np.array([x[2] for x in ck])
ok = np.isfinite(E[:, 2])
print("Median |yaw in the motion file minus logged yaw| (degrees), median and maximum over recordings, by shift of the motion file:")
for sh, m, x in zip((-0.5, -0.1, 0, 0.1, 0.5), np.median(E[ok], 0), E[ok].max(0)):
    print(f"  {sh:+.1f} s: {m:.3f}, {x:.3f}")
print("Recordings with logged yaw:", ok.sum(), "of", len(ck), "; without:", [(f"sub-{x[0]:02d}", NAME[x[1]]) for x, o in zip(ck, ok) if not o])
#%% md
The stored alignment is right wherever it can be tested. sub-01 and sub-02 log no yaw, so for them the clock is taken from `scans.tsv` as in the others and could not be confirmed this way.
#%% md
## Findings about the dataset

Each cell below shows one problem and can be run on its own (after `import spotrot as sr`).
#%% code finding-demographics-repeated
import matplotlib.pyplot as plt
import spotrot as sr
p = sr.read_tsv("participants.tsv")
a, b = p.iloc[:10], p.iloc[10:]
same = (a[["age", "sex", "handedness"]].values == b[["age", "sex", "handedness"]].values).all()
print("age, sex and handedness of sub-11 to sub-20 equal those of sub-01 to sub-10, in order:", same)
print(f"file: {(p.sex == 'F').sum()} women, age {p.age.mean():.2f} (SD {p.age.std():.2f}), {p.age.min()} to {p.age.max()}")
print("README and paper: 11 women, age 30.25 (SD 7.68), 20 to 46")
fig, ax = plt.subplots(figsize=(6.5, 3))
ax.plot(range(1, 11), a.age, "o", ms=11, mfc="none", color="#0072B2", label="sub-01 to sub-10")
ax.plot(range(1, 11), b.age, "x", color="#D55E00", label="sub-11 to sub-20 (number minus 10)")
ax.axhspan(30.25 - 7.68, 30.25 + 7.68, color="0.9", zorder=0, label="paper: mean ± SD")
ax.axhline(46, color="0.5", ls=":", label="paper: oldest, 46")
ax.set(xlabel="participant number (second half: minus 10)", ylabel="age (years)", title="Ages of the second ten participants repeat the first ten")
ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1, .5))
plt.show()
#%% code finding-questionnaires-missing
# No plot: the files are absent.
import spotrot as sr
names = list(sr.files())
print("files naming a questionnaire (ssq, ipq, sick, presence, phenotype):",
      [n for n in names if any(k in n.lower() for k in ("ssq", "ipq", "sick", "presence", "phenotype"))])
print("columns of participants.tsv:", list(sr.read_tsv("participants.tsv").columns))
print("top level:", sorted({n.split("/")[0] for n in names if not n.startswith("sub-")}))
#%% code finding-sourcedata-missing
import json
import spotrot as sr
readme = sr.fetch("README").decode()
print([x.strip() for x in readme.splitlines() if "sourcedata" in x.lower() or "source data" in x.lower()])
print("files under sourcedata/:", [n for n in sr.files() if n.startswith("sourcedata")])
print("BIDSVersion:", json.loads(sr.fetch("dataset_description.json"))["BIDSVersion"])
#%% code finding-motion-file-twice
import spotrot as sr
f = sr.files()
a = "sub-06/ses-body/motion/sub-06_ses-body_task-Rotation_tracksys-HTCVive_motion.tsv"
b = "sub-06/motion/sub-06_ses-body_task-Rotation_tracksys-HTCVive_motion.tsv"
print(f[a]["size"], f[b]["size"], "bytes; same content id:", f[a]["id"] == f[b]["id"])
print("other participants with a motion folder outside the session folders:",
      sorted({n.split("/")[0] for n in f if n.split("/")[1:2] == ["motion"]} - {"sub-06"}))
#%% code finding-phasespace-missing
import spotrot as sr
have = {n.split("/")[0] for n in sr.files() if "/ses-body/motion/" in n and "PhaseSpace" in n and n.endswith("_motion.tsv")}
print("physR sessions without the PhaseSpace body tracking:", [f"sub-{s:02d}" for s in range(1, 21) if f"sub-{s:02d}" not in have])
#%% code finding-motion-frames-lost
from multiprocessing import get_context
import matplotlib.pyplot as plt
import numpy as np
import spotrot as sr


def frames(s):
    t = sr.load_motion(s, "body")[0]
    d = np.diff(t)
    return s, (len(t) - 1) / (t[-1] - t[0]), 1 / np.median(d), d.max(), t[d.argmax()]


with get_context("fork").Pool(4) as p:
    R = np.array(p.map(frames, range(1, 21)))
for r in R:
    print(f"sub-{int(r[0]):02d} physR: {r[1]:.1f} samples per second over the file, {r[2]:.1f} between neighbours, longest gap {r[3]:.2f} s at {r[4]:.0f} s")
fig, ax = plt.subplots(figsize=(7, 2.8))
ax.bar(R[:, 0], R[:, 1], color=["#D55E00" if x < 85 else "#0072B2" for x in R[:, 1]])
ax.axhline(90, color="k", ls=":", label="SamplingFrequency in motion.json (90 Hz)")
ax.set(xlabel="participant", ylabel="samples per second", title="Head tracking in physR: frames are missing (orange, below 85 Hz)", ylim=(0, 105), xticks=range(1, 21))
ax.legend(fontsize=7)
plt.show()
#%% code finding-logged-yaw-missing
import spotrot as sr
for s in (1, 2, 3):
    for c in sr.CONDS:
        v = sr.read_tsv(sr.stem(s, c) + "_task-Rotation_events.tsv").value.astype(str)
        print(f"sub-{s:02d} ses-{c}: {len(v)} events, {v.str.startswith('posori').sum()} position and orientation strings")
#%% code finding-event-strings-undocumented
import json
import spotrot as sr
print("events.json, value:", json.loads(sr.fetch("task-Rotation_events.json"))["value"])
v = sr.read_tsv(sr.stem(3, "body") + "_task-Rotation_events.tsv").value.astype(str)
print("examples:")
for x in v.iloc[60:72]:
    print("  ", x[:150])
#%% code finding-spare-eeg-channels
import numpy as np
import spotrot as sr
p = sr.stem(3, "body") + "_task-Rotation_eeg.eeg"
ch = sr.read_tsv(sr.stem(3, "body") + "_task-Rotation_channels.tsv")
x = np.frombuffer(sr.fetch(p, 640 * 600000, 640 * 620000), "<f4").reshape(-1, 160)
i = [k for k, n in enumerate(ch.name) if n.endswith(("N28", "N29", "N30", "N31", "N32"))]
print("sub-03 physR, 20 s: channel, type, SD (microvolts)")
for k in i:
    print("  ", ch.name[k], ch.type[k], round(float(x[:, k].std()), 3))
print("electrodes listed:", len(sr.read_tsv(sr.stem(3, "body") + "_electrodes.tsv")), "of", len(ch), "channels")
#%% code finding-motion-units
import spotrot as sr
for c in sr.CONDS:
    d = sr.read_tsv(sr.motion_path(3, c).replace("motion.tsv", "channels.tsv"))
    print(c, d[["name", "units"]].to_string(index=False, header=False).replace("\n", " | "))
q = sr.load_motion(3, "body")[1]
print("norm of the four quaternion columns, min and max:", (q ** 2).sum(1).min().round(4), (q ** 2).sum(1).max().round(4))
#%% md
The demographics cannot be right for 20 different people and do not match the README or the paper. The questionnaires behind three claims are not in the dataset. In physR between 0.5% and 28% of the head tracking frames are missing, so a user has to take time from the `latency` column and not from the nominal rate; that is what is done here. In `motion.json` the rate over the file is given as `SamplingFrequencyEffective`, and it agrees with the values above.
#%% md
## Heading error

M2 and M3. Error is the yaw at the button press after the backward rotation against the yaw at the start, positive for an overshoot. Open points run as readings: the start yaw (at the sphere's start, or the mean of the 200 ms before it) and the outlier rule (absolute errors above mean + 3 SD, or signed errors beyond 3 SD).

One more point is not in the paper. Two orientations differ by less than 180 degrees, but the yaw accumulates full turns when a participant circles back the other way. The error is therefore taken modulo 360 degrees (main); the accumulated difference is shown as "unwrapped". This is an assumption.
#%% code
READ = [(w, st, ru) for w in (True, False) for st in ("yaw0", "yaw0b") for ru in ("abs", "signed")]
LAB = {k: f"{'wrapped' if k[0] else 'unwrapped'}, {'start' if k[1] == 'yaw0' else '200 ms'}, {k[2]} 3 SD" for k in READ}
V = {k: sr.heading_error(B, k[1], k[2], k[0]) for k in READ}
ABS = {k: sr.cell_means(v) for k, v in V.items()}                 # participant x condition x direction x eccentricity
SGN = {k: sr.cell_means(v, False) for k, v in V.items()}
FAC = ["condition", "direction", "eccentricity"]
AN_A = {k: sr.rm_anova(v, FAC) for k, v in ABS.items()}
AN_S = {k: sr.rm_anova(v, FAC) for k, v in SGN.items()}
MAIN = READ[0]
fl = ~B.ang.isin([67, 112])
raw = (B.yaw3 - B.yaw0).abs()
print("Filler trials left out:", int((~fl).sum()), "of", len(B))
print("Trials whose accumulated error exceeds 180 degrees:", {NAME[c]: int((raw[fl & (B.c == c)] > 180).sum()) for c in sr.CONDS}, "largest", round(raw[fl].max()))
for k in READ:
    m = V[k].groupby(["c", "s"]).size()
    print(f"{LAB[k]:34s} trials kept per participant: physR {m['body'].mean():.1f} ± {m['body'].std():.1f}, joyR {m['joy'].mean():.1f} ± {m['joy'].std():.1f} (paper 131 ± 1)")


def anova_lines(AN, effect):
    for k in READ:
        a = AN[k].loc[effect]
        print(f"{LAB[k]:34s} F({a.df1:.2f},{a.df2:.2f}) = {a.F:.2f}, p = {a.p:.2g}, partial eta2 = {a.eta2p:.2f}")


def dots(ax, x, y, color, label=None, jitter=.06):
    ax.plot(x + np.linspace(-jitter, jitter, len(y)), y, "o", ms=3, color=color, alpha=.5, label=label)
#%% md
### fig1d-physr-smaller-error

> the performance data showed that physR resulted in higher accuracy for heading reproduction than joyR ... revealed a significant main effect of "rotation condition"
#%% code claim:fig1d-physr-smaller-error
for k in READ:
    m = ABS[k].mean((2, 3))
    print(f"{LAB[k]:34s} mean |error| physR {m[:, 0].mean():.2f}, joyR {m[:, 1].mean():.2f}; physR smaller in {(m[:, 0] < m[:, 1]).sum()} of {len(m)}")
anova_lines(AN_A, "condition")
print("paper: F(1,18) = 33.78, p < 0.001, partial eta2 = 0.65")
m = ABS[MAIN].mean((2, 3))
fig, ax = plt.subplots(figsize=(4.2, 3.2))
ax.plot([0, 1], m.T, color="0.75", lw=.8)
dots(ax, 0, m[:, 0], BLUE, jitter=0), dots(ax, 1, m[:, 1], ORANGE, jitter=0)
ax.plot([0, 1], m.mean(0), "k_", ms=22, mew=2, label="mean")
ax.set(xticks=[0, 1], xticklabels=["physR", "joyR"], ylabel="mean absolute heading error (degrees)", title="Each line is one participant", ylim=(0, None), xlim=(-.4, 1.4))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** The error is smaller in physR (8.87 against 18.90 degrees) in all readings, and the main effect of condition is significant in each (main F(1,18) = 30.37, paper 33.78).
#%% md
### fig1d-eccentricity-effect

> revealed a significant main effect of "rotation condition" ... and of "eccentricity"
#%% code claim:fig1d-eccentricity-effect
for k in READ:
    print(f"{LAB[k]:34s} mean |error| at 45, 90, 135 over both conditions: {ABS[k].mean((0, 1, 2)).round(2)}")
anova_lines(AN_A, "eccentricity")
print("paper: F(1.28,23.11) = 26.59, p < 0.001, partial eta2 = 0.60")
m = ABS[MAIN].mean((1, 2))
fig, ax = plt.subplots(figsize=(4.2, 3.2))
ax.plot([45, 90, 135], m.T, color="0.75", lw=.8)
ax.errorbar([45, 90, 135], m.mean(0), m.std(0, ddof=1) / np.sqrt(len(m)), color="k", marker="o", label="mean ± SEM")
ax.set(xticks=[45, 90, 135], xlabel="eccentricity (degrees)", ylabel="mean absolute heading error (degrees)", title="Both conditions, each line one participant", ylim=(0, None))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** The main effect of eccentricity is significant in every reading and the error is largest at 135 degrees.
#%% md
### fig1d-interaction

> as well as a significant interaction between both factors
#%% code claim:fig1d-interaction
anova_lines(AN_A, "condition x eccentricity")
print("paper: F(1.78,31.97) = 5.75, p = 0.009, partial eta2 = 0.24")
d = ABS[MAIN].mean(2)
d = d[:, 1] - d[:, 0]
fig, ax = plt.subplots(figsize=(4.2, 3.2))
for i, e in enumerate((45, 90, 135)):
    dots(ax, i, d[:, i], GREY)
ax.errorbar(range(3), d.mean(0), d.std(0, ddof=1) / np.sqrt(len(d)), color="k", marker="o", label="mean ± SEM")
ax.axhline(0, color="k", lw=.6)
ax.set(xticks=range(3), xticklabels=[45, 90, 135], xlabel="eccentricity (degrees)", ylabel="joyR minus physR, |error| (degrees)", title="The condition difference by eccentricity")
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** The interaction has p < 0.05 in every reading (p = 0.015 in the main one, 0.009 in the paper).
#%% md
### fig1d-error-by-eccentricity

> the absolute heading error was significantly smaller for the physR than for the joyR condition in all three eccentricity categories (45°: 6.76 ± 2.77 vs. 14.4 ± 8.9; 90°: 7.79 ± 2.21 vs. 19.73 ± 10.16; 135°: 12.38 ± 4.68 vs. 23.83 ± 7.1
#%% code claim:fig1d-error-by-eccentricity
PAPER = np.array([[6.76, 7.79, 12.38], [14.4, 19.73, 23.83]])
TOL = np.array([[.68, .78, 1.24], [1.44, 1.97, 2.38]])


def six(k, pooled):
    if pooled:
        v = V[k].assign(a=V[k].e.abs()).pivot_table(index="s", columns=["c", "cat"], values="a")
        return v[[(c, e) for c in sr.CONDS for e in (45, 90, 135)]].values.reshape(-1, 2, 3)
    return ABS[k].mean(2)


def wil(x, y):
    return ss.wilcoxon(x, y).pvalue


for k in READ:
    for pooled in (False, True):
        m = six(k, pooled)
        p = [wil(m[:, 0, i], m[:, 1, i]) for i in range(3)]
        print(f"{LAB[k]:34s} {'pooled trials' if pooled else 'mean of directions'}: physR {m[:, 0].mean(0).round(2)} joyR {m[:, 1].mean(0).round(2)} "
              f"within tolerance {int((abs(m.mean(0) - PAPER) <= TOL).sum())}/6; Wilcoxon p {['%.1g' % x for x in p]}")
m = six(MAIN, False)
print("main reading, SD physR", m[:, 0].std(0, ddof=1).round(2), "joyR", m[:, 1].std(0, ddof=1).round(2), "(paper 2.77 2.21 4.68; 8.9 10.16 7.1)")
print("Bonferroni thresholds: 0.05/9 =", round(.05 / 9, 4), ", 0.05/3 =", round(.05 / 3, 4))
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for c, (col, off) in enumerate(((BLUE, -.17), (ORANGE, .17))):
    for i in range(3):
        dots(ax, i + off, m[:, c, i], col, ("physR", "joyR")[c] if i == 0 else None)
        ax.plot(i + off, m[:, c, i].mean(), "k_", ms=16, mew=2)
        ax.errorbar(i + off + .11, PAPER[c, i], TOL[c, i], color="k", marker="D", ms=4, mfc="w", capsize=3, label="paper, with tolerance" if c + i == 0 else None)
ax.set(xticks=range(3), xticklabels=[45, 90, 135], xlabel="eccentricity (degrees)", ylabel="mean absolute heading error (degrees)", title="Participants (dots), their mean (bar) and the paper's mean", ylim=(0, None))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** In the main reading all six means are within tolerance, for both ways of averaging directions, and the three Wilcoxon tests pass either Bonferroni level.
#%% md
### fig1d-joyr-increases

> an increase of absolute heading errors with increasing eccentricity in the joyR condition (p < 0.01 for all comparisons)
#%% code claim:fig1d-joyr-increases
PAIRS = [(0, 1), (0, 2), (1, 2)]
for k in READ:
    m = six(k, False)[:, 1]
    p = np.array([wil(m[:, i], m[:, j]) for i, j in PAIRS])
    print(f"{LAB[k]:34s} joyR means {m.mean(0).round(2)}; Wilcoxon p, 45-90 {p[0]:.2g}, 45-135 {p[1]:.2g}, 90-135 {p[2]:.2g}; "
          f"below 0.05/9: {(p < .05 / 9).sum()}, below 0.05/3: {(p < .05 / 3).sum()}")
m = six(MAIN, False)[:, 1]
fig, ax = plt.subplots(figsize=(4.2, 3.2))
ax.plot([45, 90, 135], m.T, color=ORANGE, lw=.8, alpha=.5)
ax.plot([45, 90, 135], m.mean(0), "ko-", label="mean")
ax.set(xticks=[45, 90, 135], xlabel="eccentricity (degrees)", ylabel="mean absolute heading error (degrees)", title="joyR, each line one participant", ylim=(0, None))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** The joyR error rises from 45 to 90 to 135 degrees, and all three pairs differ at p < 0.01, the bound the paper prints, in every reading. Assumed: a family of 3 comparisons (0.05/3). With a family of 9 (0.05/9 = 0.0056) the 90 against 135 test (p = 0.0062) just misses in the main reading, which would make the claim partially reproduced, and passes in four of the eight readings with unwrapped errors and in both with the signed outlier rule.
#%% md
### fig1d-physr-135-only

> significant differences in the physR condition only for the most eccentric positions of 135° as compared to both 45° and 90°
#%% code claim:fig1d-physr-135-only claim:fig1d-physr-45-90-same
for k in READ:
    m = six(k, False)[:, 0]
    p = [wil(m[:, i], m[:, j]) for i, j in PAIRS]
    print(f"{LAB[k]:34s} physR means {m.mean(0).round(2)}; Wilcoxon p, 45-135 {p[1]:.2g}, 90-135 {p[2]:.2g}; 45-90 {p[0]:.2g}, mean difference 90 minus 45 {(m[:, 1] - m[:, 0]).mean():.2f} degrees")
print("thresholds 0.05/9 = 0.0056, 0.05/3 = 0.0167")
m = six(MAIN, False)[:, 0]
fig, ax = plt.subplots(figsize=(4.2, 3.2))
ax.plot([45, 90, 135], m.T, color=BLUE, lw=.8, alpha=.5)
ax.plot([45, 90, 135], m.mean(0), "ko-", label="mean")
ax.set(xticks=[45, 90, 135], xlabel="eccentricity (degrees)", ylabel="mean absolute heading error (degrees)", title="physR, each line one participant", ylim=(0, None))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** In physR the error at 135 degrees is larger than at 45 and at 90 degrees, at either Bonferroni level and in every reading.
#%% md
### fig1d-physr-45-90-same

> but significant differences in the physR condition only for the most eccentric positions of 135° as compared to both 45° and 90°

Judged on the 45 against 90 degree test printed in the cell above.
#%% md
**Result: reproduced.** The 45 and 90 degree categories do not differ in physR at 0.05/9 or 0.05/3 in any reading (p = 0.08 in the main one, mean difference about 1 degree).
#%% md
### supp-relative-eccentricity

> of "eccentricity" (F1.24,22.34 = 33.63; p < 0.001) ... for both rotation directions the smallest eccentricity category (45°) was associated with a positive error (i.e., overshoot, too far rotation), while the largest eccentricity category (135°) was associated with a negative error
#%% code claim:supp-relative-eccentricity
for k in READ:
    m = SGN[k].mean(0)
    x = SGN[k].mean((0, 1, 2))
    print(f"{LAB[k]:34s} mean signed error 45: {x[0]:+.2f}, 90: {x[1]:+.2f}, 135: {x[2]:+.2f}; 45 and 135 by condition: physR {m[0].mean(0)[[0, 2]].round(2)}, joyR {m[1].mean(0)[[0, 2]].round(2)}")
anova_lines(AN_S, "eccentricity")
print("paper: +6.73 and -6.67, tolerance 0.67; F(1.24,22.34) = 33.63, p < 0.001")
m = SGN[MAIN].mean((1, 2))
fig, ax = plt.subplots(figsize=(4.6, 3.2))
ax.plot([45, 90, 135], m.T, color="0.75", lw=.8)
ax.plot([45, 90, 135], m.mean(0), "ko-", label="mean")
ax.errorbar([47, 137], [6.73, -6.67], .67, fmt="D", color=ORANGE, ms=4, capsize=3, label="paper, with tolerance")
ax.axhline(0, color="k", lw=.6)
ax.set(xticks=[45, 90, 135], xlabel="eccentricity (degrees)", ylabel="signed heading error (degrees)", title="Overshoot at 45, undershoot at 135 degrees")
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** The effect of eccentricity is significant in every reading, and with errors taken modulo 360 degrees both means are within tolerance (+6.50 and -6.53). Assumed: the wrapping. Without it the 45 degree mean is out of tolerance (+7.74), and the claim would be partially reproduced, as the signs hold in both conditions.
#%% md
### supp-relative-direction

> The rANOVA revealed a significant main effect of "direction" (F1,18 = 6.82; p = 0.018)
#%% code claim:supp-relative-direction
anova_lines(AN_S, "direction")
for k in READ[:1] + READ[4:5]:
    m = SGN[k].mean((1, 3))
    print(f"{LAB[k]:34s} mean signed error clockwise {m[:, 0].mean():+.2f}, anti-clockwise {m[:, 1].mean():+.2f}; clockwise larger in {(m[:, 0] > m[:, 1]).sum()} of {len(m)}")
m = SGN[MAIN].mean((1, 3))
fig, ax = plt.subplots(figsize=(4.2, 3.2))
ax.plot([0, 1], m.T, color="0.7", lw=.8)
ax.plot([0, 1], m.mean(0), "ko-", label="mean")
ax.axhline(0, color="k", lw=.6)
ax.set(xticks=[0, 1], xticklabels=["clockwise", "anti-clockwise"], ylabel="signed heading error (degrees)", title="Each line is one participant", xlim=(-.3, 1.3))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** The main effect of direction is significant in every reading, and clockwise rotations have the more positive error, as in Supplement Figure 1.
#%% md
### supp-relative-interactions

> Two significant interaction effects were present: i) between "rotation condition" and "eccentricity" (F1.58,28.42 = 13.27; p < 0.001) and ii) between "rotation condition", "eccentricity", and "direction" (F2,36 = 3.54; p = 0.039)
#%% code claim:supp-relative-interactions
print("condition x eccentricity (paper F(1.58,28.42) = 13.27, p < 0.001)")
anova_lines(AN_S, "condition x eccentricity")
print("condition x direction x eccentricity (paper F(2,36) = 3.54, p = 0.039)")
anova_lines(AN_S, "condition x direction x eccentricity")
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.2), sharey=True)
for ax, d, t in zip(axes, (0, 1), ("clockwise", "anti-clockwise")):
    for c, col in enumerate((BLUE, ORANGE)):
        x = SGN[MAIN][:, c, d]
        ax.errorbar(np.array([45, 90, 135]) + 2 * c, x.mean(0), x.std(0, ddof=1) / np.sqrt(len(x)), color=col, marker="o", label=("physR", "joyR")[c])
    ax.axhline(0, color="k", lw=.6)
    ax.set(title=t, xlabel="eccentricity (degrees)", xticks=[45, 90, 135])
axes[0].set_ylabel("signed heading error (degrees), mean ± SEM")
axes[0].legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** Both interactions have p < 0.05 in all four readings with wrapped errors. Assumed: the wrapping. With unwrapped errors the three-way interaction holds under the absolute outlier rule and fails under the signed one, where the claim would be partially reproduced.
#%% md
### supp-relative-joyr-larger

> the relative heading error was significantly larger for the joyR condition than for the physR condition, depending on the rotation direction and the eccentricity (anti-clockwise: 45°; clockwise: 135 °)

Readings of the cells: (a) the text, (b) Supplement Figure 1, which has clockwise 45 and anti-clockwise 135.
#%% code claim:supp-relative-joyr-larger
for k in READ:
    x = SGN[k]
    s = []
    for d, e, name in ((1, 0, "a: acw 45"), (0, 2, "a: cw 135"), (0, 0, "b: cw 45"), (1, 2, "b: acw 135"), (0, 1, "cw 90"), (1, 1, "acw 90")):
        p = ss.ttest_rel(x[:, 1, d, e], x[:, 0, d, e]).pvalue
        s.append(f"{name} {x[:, 0, d, e].mean():+.1f}/{x[:, 1, d, e].mean():+.1f} p={p:.2g}")
    print(f"{LAB[k]:34s}", "; ".join(s))
print("values are physR/joyR means (degrees); thresholds 0.05/6 = 0.0083 and 0.05/18 = 0.0028")
x = SGN[MAIN]
fig, ax = plt.subplots(figsize=(7, 3.2))
for i, (d, e, n) in enumerate([(d, e, f"{('clockwise', 'anti-cw')[d]}\n{(45, 90, 135)[e]}") for d in (0, 1) for e in range(3)]):
    dots(ax, i - .15, x[:, 0, d, e], BLUE, "physR" if i == 0 else None)
    dots(ax, i + .15, x[:, 1, d, e], ORANGE, "joyR" if i == 0 else None)
    ax.plot([i - .15, i + .15], x[:, :, d, e].mean(0), "k_", ms=14, mew=2)
ax.axhline(0, color="k", lw=.6)
ax.set(xticks=range(6), xticklabels=[f"{t}\n{e}" for t in ("clockwise", "anti-clockwise") for e in (45, 90, 135)], ylabel="signed heading error (degrees)", title="Signed error by cell (bars: means)")
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** Under reading (b), the cells of Supplement Figure 1, joyR is further from zero in both cells and both tests pass 0.05/6 in every reading. Against 0.05/18 only anti-clockwise 135 passes. The cells named in the supplement's text (a) show no significant difference, so the data side with the figure.
#%% md
### supp-relative-flip-110

> visual inspection of the relative heading errors in decimal steps revealed for both conditions and rotation directions a flip from "overshoot" to "undershoot" errors at about 110°
#%% code claim:supp-relative-flip-110
CEN = np.arange(25, 146, 10)


def decades(wrapped, fill, rule):
    e = -np.where(B.dir == "clock", 1, -1) * (B.yaw3 - B.yaw0)
    d = B.assign(e=sr.wrap(e) if wrapped else e)
    d = d if fill else d[~d.ang.isin([67, 112])]
    x = d.e.abs() if rule == "abs" else d.e
    g = x.groupby([d.s, d.c])
    v = x - g.transform("mean")
    d = d[(v if rule == "abs" else v.abs()) <= 3 * g.transform("std")]
    d = d.assign(k=CEN[np.clip(((d.ang - 20) // 10).astype(int), 0, 12)])
    return d.groupby(["c", "dir", "k", "s"]).e.mean().unstack()


def crossing(y):
    a, v = y.index.values, y.values
    z = [a[i] + (a[i + 1] - a[i]) * v[i] / (v[i] - v[i + 1]) for i in range(len(v) - 1) if v[i] > 0 >= v[i + 1]]
    return z[-1] if z else np.nan


COMB = [(c, d) for c in sr.CONDS for d in ("clock", "anticlock")]
print("crossing (degrees) for physR clockwise, physR anti-clockwise, joyR clockwise, joyR anti-clockwise; paper 110, tolerance 11")
for w in (True, False):
    for fill in (False, True):
        for rule in ("abs", "signed"):
            g = decades(w, fill, rule)
            for how in ("median", "mean"):
                z = np.array([crossing(getattr(g.loc[c, d], how)(axis=1)) for c, d in COMB])
                print(f"{'wrapped' if w else 'unwrapped':9s} {rule:6s} {'with' if fill else 'without'} fillers, {how:6s}: {z.round(1)}  within tolerance {(abs(z - 110) <= 11).sum()}/4")
g = decades(True, True, "abs")
fig, axes = plt.subplots(1, 4, figsize=(11, 3), sharey=True)
for ax, (c, d) in zip(axes, COMB):
    y = g.loc[c, d]
    ax.axvspan(99, 121, color="0.9")
    ax.plot(y.index, y.values, ".", color=BLUE if c == "body" else ORANGE, ms=3, alpha=.5)
    ax.plot(y.index, y.median(axis=1), "k-", label="median")
    ax.plot(y.index, y.mean(axis=1), "k:", label="mean")
    ax.axhline(0, color="k", lw=.6)
    ax.set(title=f"{NAME[c]}, {'clockwise' if d == 'clock' else 'anti-clockwise'}", xlabel="eccentricity (degrees)", ylim=(-45, 45))
axes[0].set_ylabel("signed heading error (degrees)")
axes[0].legend(fontsize=7)
plt.show()
print("participant values outside the axes:", int((g.abs() > 45).sum().sum()), "of", int(g.notna().sum().sum()), "; grey band: 110 ± 11")
#%% md
**Result: partially reproduced.** In all four combinations the error changes from overshoot to undershoot between 96 and 130 degrees. The crossing is within 11 degrees of 110 in two or three of the four combinations in every reading, never in all four.
#%% md
## Reaction time and movement

M1. Movements are found on the absolute yaw velocity. Two points are open: whether the 65% quantile is taken over each condition or over both together, and the fine threshold (5% of the maximum in the 2 s window as the Methods say, or the minimum plus 5% of the range as the authors' toolbox BP has it).
#%% code
MK = ["cond", "both", "cond_bp", "both_bp"]
MKL = {"cond": "quantile per condition, 5% of max", "both": "quantile over both, 5% of max",
       "cond_bp": "quantile per condition, BP threshold", "both_bp": "quantile over both, BP threshold"}
RT = {}
for m in MK:
    on, rm = B[f"on:{m}"], B[f"rmov:{m}"]
    ok = (B.r500 <= 5) & (rm <= 5) & ~B[f"first_off:{m}"] & (on < B.t1)
    d = B.assign(rt=on - B.t0)[ok]
    RT[m] = (d.pivot_table(index="s", columns=["c", "dir"], values="rt")[[(c, x) for c in sr.CONDS for x in ("clock", "anticlock")]].values.reshape(-1, 2, 2),
             d.groupby(["c", "s"]).size().unstack(0)[["body", "joy"]], ok)
print("rejected trials, main reading:", dict(moved_before_sphere=int((B.r500 > 5).sum()), moved_before_onset=int((B["rmov:cond"] > 5).sum()),
      first_marker_offset=int(B["first_off:cond"].sum()), no_onset=int((~(B["on:cond"] < B.t1)).sum())), "of", len(B), "(a trial can count twice)")
#%% md
### supp-reaction-time

> The rANOVA revealed a significant main effect of "rotation condition" (F1,18 = 68.37; p < 0.001), showing significantly shorter reaction time for "physR" (0.48 ± 0.22 s) than for "joyR" (1.12 ± 0.31 s)
#%% code claim:supp-reaction-time
AN_R = {m: sr.rm_anova(RT[m][0], ["condition", "direction"]) for m in MK}
for m in MK:
    x, n, _ = RT[m]
    a = AN_R[m].loc["condition"]
    y = x.mean(2)
    print(f"{MKL[m]:38s} physR {y[:, 0].mean():.3f} ± {y[:, 0].std(ddof=1):.3f} s, joyR {y[:, 1].mean():.3f} ± {y[:, 1].std(ddof=1):.3f} s; F(1,18) = {a.F:.1f}, p = {a.p:.2g}; "
          f"valid trials {n['body'].mean():.1f} ± {n['body'].std():.1f} and {n['joy'].mean():.1f} ± {n['joy'].std():.1f}")
print("paper: 0.48 ± 0.22 and 1.12 ± 0.31 s (tolerance 0.048, 0.112), F = 68.37; valid trials 110 ± 20 and 127 ± 20")
y = RT["cond"][0].mean(2)
fig, ax = plt.subplots(figsize=(4.4, 3.2))
ax.plot([0, 1], y.T, color="0.75", lw=.8)
ax.plot([0, 1], y.mean(0), "k_", ms=22, mew=2, label="mean")
ax.errorbar([.12, 1.12], [.48, 1.12], [.048, .112], fmt="D", color=ORANGE, ms=4, capsize=3, label="paper, with tolerance")
ax.set(xticks=[0, 1], xticklabels=["physR", "joyR"], ylabel="reaction time (s)", title="Each line is one participant", xlim=(-.3, 1.4), ylim=(0, None))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** With the fine threshold of the Methods both means are within tolerance (0.48 and 1.13 s) and the effect of condition is significant, for either reading of the quantile. With the toolbox's threshold the effect holds and the physR mean is too long.
#%% md
### supp-reaction-time-no-direction

> showing significantly shorter reaction time for "physR" (0.48 ± 0.22 s) than for "joyR" (1.12 ± 0.31 s). No further significant effects were obtained
#%% code claim:supp-reaction-time-no-direction
for m in MK:
    for e in ("direction", "condition x direction"):
        a = AN_R[m].loc[e]
        print(f"{MKL[m]:38s} {e:22s} F(1,18) = {a.F:.2f}, p = {a.p:.3f}, partial eta2 = {a.eta2p:.3f}")
    x = RT[m][0]
    print(f"{'':38s} clockwise minus anti-clockwise: physR {1000 * (x[:, 0, 0] - x[:, 0, 1]).mean():+.0f} ms, joyR {1000 * (x[:, 1, 0] - x[:, 1, 1]).mean():+.0f} ms")
x = RT["cond"][0]
d = 1000 * (x[:, :, 0] - x[:, :, 1])
fig, ax = plt.subplots(figsize=(4.2, 3.2))
dots(ax, 0, d[:, 0], BLUE), dots(ax, 1, d[:, 1], ORANGE)
ax.plot([0, 1], d.mean(0), "k_", ms=22, mew=2, label="mean")
ax.axhline(0, color="k", lw=.6)
ax.set(xticks=[0, 1], xticklabels=["physR", "joyR"], ylabel="clockwise minus anti-clockwise (ms)", title="Reaction time difference between directions", xlim=(-.5, 1.5))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: reproduced.** With the fine threshold of the Methods, under which the reaction times themselves match, neither the direction effect nor the interaction is significant. Assumed: that threshold. With the toolbox's threshold the interaction has p < 0.05 (a few tens of milliseconds), and the claim would not be reproduced.
#%% md
### supp-velocity-bins

> The average "movement" epoch duration was 3.9 ± 0.7 s (physR: 3.8 ± 0.7 s; joyR: 4 ± 0.7 s). The ranges for the obtained velocity bins were on average

Movement epochs as M6, from the first onset to the following offset, 0.5 to 15 s, without markers or more than 5 degrees of yaw in the 200 ms before the sphere. The rejection by EEG amplitude needs a cluster and is not applied here; all epochs that pass the movement rules are used.
#%% code claim:supp-velocity-bins
EDGE = np.array([9, 13, 16, 19, 22, 26, 30, 36, 41, 47])
ETOL = np.array([1, 2, 3, 4, 4, 5, 5, 4, 5, 5])
KEEP = {}
for m in MK:
    du = B[f"off:{m}"] - B[f"on:{m}"]
    ok = (B[f"on:{m}"] < B.t1) & (du > .5) & (du < 15) & ~B[f"mark:{m}"] & (B.r200 <= 5)
    e = np.stack(B.loc[ok, f"edges:{m}"])
    u = du[ok].groupby([B.c[ok], B.s[ok]]).mean().unstack(0)
    a = pd.DataFrame(e).groupby([B.c[ok].values, B.s[ok].values]).mean().groupby(level=0).mean()
    KEEP[m] = (a, e, B.c[ok].values, B.s[ok].values)
    print(f"{MKL[m]}: epochs physR {(ok & (B.c == 'body')).sum()}, joyR {(ok & (B.c == 'joy')).sum()}; duration physR {u['body'].mean():.2f} ± {u['body'].std():.2f}, joyR {u['joy'].mean():.2f} ± {u['joy'].std():.2f} s")
    for n, x in (("physR", a.loc["body"].values), ("joyR", a.loc["joy"].values), ("(a) mean of conditions", a.mean().values), ("(b) epochs pooled", e.mean(0))):
        print(f"   {n:24s} upper edges {x.round(1)}  within tolerance {(abs(x - EDGE) <= ETOL).sum()}/10")
print("paper: durations 3.8 and 4 s; upper edges", EDGE, "tolerance", ETOL)
a = KEEP["cond"][0]
x = (a.loc["body"] + 1.5 * a.loc["joy"]).values / 2
print("main reading, paper's edges over ours:", (EDGE / a.mean().values).round(2))
print("if joyR velocity (60 Hz) had been scaled as if sampled at the 90 Hz of physR, edges would be", x.round(1), f"within tolerance {(abs(x - EDGE) <= ETOL).sum()}/10")
fig, ax = plt.subplots(figsize=(5.5, 3.4))
ax.errorbar(range(1, 11), EDGE, ETOL, fmt="D", color="k", ms=4, capsize=3, label="paper, with tolerance")
ax.plot(range(1, 11), a.loc["body"], "o-", color=BLUE, label="physR")
ax.plot(range(1, 11), a.loc["joy"], "o-", color=ORANGE, label="joyR")
ax.plot(range(1, 11), a.mean(), "s-", color=GREY, label="mean of both")
ax.plot(range(1, 11), x, "x:", color="0.3", label="mean, joyR times 1.5")
ax.set(xlabel="velocity bin", ylabel="upper edge (degrees/s)", title="Velocity percentile bins of the outward rotation", xticks=range(1, 11))
ax.legend(fontsize=7)
plt.show()
#%% md
**Result: not reproduced.** The durations match (3.80 and 3.98 s), but none of the ten bin edges is within tolerance in the main reading; they are about three quarters of the printed ones. With the toolbox's threshold some edges match and the durations do not. The printed edges would fit if the joyR velocity had been computed as if sampled at 90 Hz, the rate of physR, and not at its own 60 Hz. That is a hypothesis about the paper's processing, which the files cannot settle.
#%% md
## Summary

| Claim | Outcome |
|---|---|
| `fig1d-physr-smaller-error` | reproduced |
| `fig1d-eccentricity-effect` | reproduced |
| `fig1d-interaction` | reproduced |
| `fig1d-error-by-eccentricity` | reproduced |
| `fig1d-joyr-increases` | reproduced (assumes a family of 3 comparisons) |
| `fig1d-physr-135-only` | reproduced |
| `fig1d-physr-45-90-same` | reproduced |
| `supp-relative-eccentricity` | reproduced (assumes errors modulo 360 degrees) |
| `supp-relative-direction` | reproduced |
| `supp-relative-interactions` | reproduced (assumes errors modulo 360 degrees) |
| `supp-relative-joyr-larger` | reproduced, in the cells of the supplement's figure |
| `supp-relative-flip-110` | partially reproduced |
| `supp-reaction-time` | reproduced |
| `supp-reaction-time-no-direction` | reproduced (assumes the Methods' fine threshold) |
| `supp-velocity-bins` | not reproduced |
| `supp-presence`, `supp-sickness-increase`, `supp-sickness-same` | blocked, `data_missing` |

The claims on EEG are summarised in `eeg.ipynb`.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Differences from the paper.** Heading errors are taken modulo 360 degrees. The length of the 6 Hz filter is a standard choice. The velocity bins use every epoch that passes the movement rules, without the rejection by EEG amplitude.

**The dataset.** The behavioural data are complete and agree with the paper. The ages, sexes and handedness of sub-11 to sub-20 repeat those of sub-01 to sub-10, the questionnaires are missing, and the smaller points are shown above.
#%% code
print(f"run time {(time.time() - t_start) / 60:.1f} min")
E
. $TMPDIR/v/bin/activate; python -c "import nbconvert,ipykernel" 2>&1; cat > $TMPDIR/runnb.sh <<'E'
cd entries/gramann-2021 && uv run --no-project --with nbformat python $TMPDIR/nb/build.py $TMPDIR/nb/$1.txt $2.ipynb && mkdir -p $TMPDIR/out && PYTHONDONTWRITEBYTECODE=1 JUPYTER_PLATFORM_DIRS=1 IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr JUPYTER_DATA_DIR=$TMPDIR/jd JUPYTER_CONFIG_DIR=$TMPDIR/jc python -m nbconvert --to notebook --execute --output-dir $TMPDIR/out --ExecutePreprocessor.timeout=3600 $2.ipynb
E
time bash $TMPDIR/runnb.sh b behaviour 2>&1 | tail -30; date -u
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import nbconvert,ipykernel
ModuleNotFoundError: No module named 'nbconvert'
/tmp/claude-1001/v/bin/python: No module named nbconvert

real	0m0.390s
user	0m0.309s
sys	0m0.061s
Fri Jan  1 17:02:28 UTC 2027
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; uv pip install -q nbconvert ipykernel nbformat pyyaml jsonschema 2>&1 | tail -2; time bash $TMPDIR/runnb.sh b behaviour 2>&1 | tail -30; cat > $TMPDIR/show.py <<'E'
import sys,nbformat,base64,os
nb=nbformat.read(sys.argv[1],4); o=sys.argv[2]; os.makedirs(o,exist_ok=True)
for i,c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    print("-----",i,c.metadata.get("tags",[]))
    for x in c.outputs:
        if x.output_type=="stream": print(x.text.rstrip())
        elif x.output_type=="error": print(x.ename,x.evalue)
        elif "image/png" in x.get("data",{}): open(f"{o}/{i:03d}.png","wb").write(base64.b64decode(x.data["image/png"])); print("[png]")
        elif "text/plain" in x.get("data",{}): print(x.data["text/plain"][:200])
E
python $TMPDIR/show.py $TMPDIR/out/behaviour.ipynb $TMPDIR/png_b > $TMPDIR/b.out; wc $TMPDIR/b.out
```

```
[NbConvertApp] Converting notebook behaviour.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 884526 bytes to /tmp/claude-1001/out/behaviour.ipynb

real	0m51.203s
user	0m47.363s
sys	0m7.514s
  326  4808 30893 /tmp/claude-1001/b.out
```

**Agent calls Bash**

```bash
date -u; sed -n 1,175p $TMPDIR/b.out | cut -c1-330
```

```
Fri Jan  1 17:03:28 UTC 2027
----- 1 []
602 files in ds004460 1.1.0; 5320 test trials of 19 participants, loaded in 20 s
----- 3 ['sanity']
Test trials per participant: physR [np.int64(140)]  joyR [np.int64(140)]
Trials per participant, condition, direction and speed: min 35 max 35
Sphere end angles (degrees: trials), sub-01 physR: {30.0: 4, 33.0: 4, 36.0: 4, 39.0: 4, 42.0: 4, 45.0: 4, 48.0: 4, 51.0: 4, 54.0: 4, 57.0: 4, 60.0: 4, 67.0: 4, 75.0: 4, 78.0: 4, 81.0: 4, 84.0: 4, 87.0: 4, 90.0: 4, 93.0: 4, 96.0: 4, 99.0: 4, 102.0: 4, 105.0: 4, 112.0: 4, 120.0: 4, 123.0: 4, 126.0: 4, 129.0: 4, 132.0: 4, 135.0: 4,
sub-08 physR: 31 test trials started, 30 completed (the participant who stopped); joyR: 140
condition  outward_s  sphere_deg_per_s_min  sphere_deg_per_s_max  yaw_speed_median  yaw_speed_99  turned_deg_median  sphere_deg_median
    physR        7.2                 11.60                 13.08              7.55         94.20              75.54               90.0
     joyR        7.2                 11.61                 13.08              3.92         68.41              75.12               90.0
EEG recordings: 40, with distinct content ids: 40; frames (160 channels, float32, 1000 Hz): 1098360 to 3886280
----- 5 ['sanity']
Median |yaw in the motion file minus logged yaw| (degrees), median and maximum over recordings, by shift of the motion file:
  -0.5 s: 1.665, 5.531
  -0.1 s: 0.146, 0.678
  +0.0 s: 0.001, 0.009
  +0.1 s: 0.144, 0.569
  +0.5 s: 0.559, 2.262
Recordings with logged yaw: 34 of 38 ; without: [('sub-01', 'physR'), ('sub-01', 'joyR'), ('sub-02', 'physR'), ('sub-02', 'joyR')]
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 176,330p $TMPDIR/b.out | cut -c1-430; . $TMPDIR/v/bin/activate; cat > $TMPDIR/mont.py <<'E'
import sys,glob,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f=sorted(glob.glob(sys.argv[1]+"/*.png"))[int(sys.argv[3]):int(sys.argv[4])]; n=int(sys.argv[5]); r=-(-len(f)//n); fig,a=plt.subplots(r,n,figsize=(6.2*n,4.2*r),squeeze=False)
for x in a.flat: x.axis("off")
for x,p in zip(a.flat,f): x.imshow(plt.imread(p)); x.set_title(p[-7:-4],fontsize=8)
plt.tight_layout(pad=.2); plt.savefig(sys.argv[2],dpi=80)
E
python $TMPDIR/mont.py $TMPDIR/png_b $TMPDIR/m1.png 0 9 3; python $TMPDIR/mont.py $TMPDIR/png_b $TMPDIR/m2.png 9 20 3
```

```
wrapped, start, signed 3 SD        joyR means [14.41 19.34 23.65]; Wilcoxon p, 45-90 0.00013, 45-135 0.00016, 90-135 0.0053; below 0.05/9: 3, below 0.05/3: 3
wrapped, 200 ms, abs 3 SD          joyR means [14.37 19.26 23.11]; Wilcoxon p, 45-90 0.00013, 45-135 0.00021, 90-135 0.0062; below 0.05/9: 2, below 0.05/3: 3
wrapped, 200 ms, signed 3 SD       joyR means [14.42 19.34 23.64]; Wilcoxon p, 45-90 9.5e-05, 45-135 0.00016, 90-135 0.0053; below 0.05/9: 3, below 0.05/3: 3
unwrapped, start, abs 3 SD         joyR means [14.62 19.35 23.46]; Wilcoxon p, 45-90 0.00013, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
unwrapped, start, signed 3 SD      joyR means [14.67 19.43 24.04]; Wilcoxon p, 45-90 9.5e-05, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
unwrapped, 200 ms, abs 3 SD        joyR means [14.63 19.35 23.5 ]; Wilcoxon p, 45-90 0.00013, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
unwrapped, 200 ms, signed 3 SD     joyR means [14.68 19.43 24.02]; Wilcoxon p, 45-90 9.5e-05, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
[png]
----- 37 ['claim:fig1d-physr-135-only', 'claim:fig1d-physr-45-90-same']
wrapped, start, abs 3 SD           physR means [ 6.68  7.73 12.19]; Wilcoxon p, 45-135 1.1e-05, 90-135 7.6e-06; 45-90 0.08, mean difference 90 minus 45 1.05 degrees
wrapped, start, signed 3 SD        physR means [ 6.74  7.82 12.51]; Wilcoxon p, 45-135 2.7e-05, 90-135 1.1e-05; 45-90 0.066, mean difference 90 minus 45 1.08 degrees
wrapped, 200 ms, abs 3 SD          physR means [ 6.78  7.79 12.22]; Wilcoxon p, 45-135 1.9e-05, 90-135 1.1e-05; 45-90 0.087, mean difference 90 minus 45 1.01 degrees
wrapped, 200 ms, signed 3 SD       physR means [ 6.81  7.84 12.51]; Wilcoxon p, 45-135 1.9e-05, 90-135 1.1e-05; 45-90 0.087, mean difference 90 minus 45 1.03 degrees
unwrapped, start, abs 3 SD         physR means [ 6.83  7.82 12.51]; Wilcoxon p, 45-135 1.1e-05, 90-135 1.1e-05; 45-90 0.13, mean difference 90 minus 45 0
[... 137 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import re
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
i=s.index("def noise_rdm("); j=s.index("# ---------------------------------------------------------------- summaries used")
s=s[:i]+'''def noise_rdm(x, rng, n=1000):
    """Mean ranked RDM of n shuffles of the values. Shuffling the values only reorders the rows and columns of the
    ranked RDM, so the ranking is done once."""
    m = len(x)
    i, j = np.triu_indices(m, 1)
    R = np.zeros((m, m))
    R[i, j] = rank_rdm(x)
    R += R.T
    out = np.zeros(len(i))
    for _ in range(n):
        p = rng.permutation(m)
        out += R[p[i], p[j]]
    return out / n


'''+s[j:]
s=s.replace('''        out[name] = (m, fdr_mask(perm_p(D, rng, boot=boot), q))      # diff is joyR minus physR, as in Figure 3
    return out''','''        p = perm_p(D, rng, boot=boot)                                  # diff is joyR minus physR, as in Figure 3
        r = np.sort(p.ravel())
        out[name] = (m, fdr_mask(p, q))
        out["p_" + name], out["minq_" + name] = p, float((r * len(r) / np.arange(1, len(r) + 1)).min())
    return out


def remask(E, q):
    """The same maps with another FDR level."""
    return {k: (v[0], fdr_mask(E["p_" + k], q)) for k, v in E.items() if k in ("physR", "joyR", "diff")}''')
open(p,"w").write(s)
q=__import__("os").environ["TMPDIR"]+"/nb/b.txt"; t=open(q).read()
R=[("main F(1,18) = 30.37","main F(1,18) = 30.41"),
("just misses in the main reading, which would make the claim partially reproduced, and passes in four of the eight readings with unwrapped errors and in both with the signed outlier rule.","just misses with wrapped errors and the absolute outlier rule, which would make the claim partially reproduced; it passes in the other six of the eight readings."),
("In physR between 0.5% and 28% of the head tracking frames are missing","In physR up to 27% of the head tracking frames are missing (sub-16, 65.0 of 89.5 per second)"),
('f"{t}\\n{e}" for t in ("clockwise", "anti-clockwise")','f"{t}\\n{e}" for t in ("clockw.", "anti-cl.")'),
('for i, (d, e, n) in enumerate([(d, e, f"{(\'clockwise\', \'anti-cw\')[d]}\\n{(45, 90, 135)[e]}") for d in (0, 1) for e in range(3)]):','for i, (d, e) in enumerate([(d, e) for d in (0, 1) for e in range(3)]):'),
("between 96 and 130 degrees","between about 96 and 130 degrees")]
for a,b in R:
    assert a in t,a; t=t.replace(a,b)
open(q,"w").write(t)
E
python3 $TMPDIR/ed.py
cat > $TMPDIR/nb/e.txt <<'E'
#%% md
# Gramann et al. (2021), part 2: source clusters, velocity and amplitude, spectral perturbations

**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).

**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0), the published version that the claims file names; the paper cites none. The EEG is streamed in byte ranges from that snapshot and nothing is written to disk.

**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement and the images of Figures 1 to 3. `behaviour.ipynb` holds the data checks and the claims on behaviour. M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`; BP is the authors' toolbox, bemobil-pipeline at commit 4161fd5f.

**What had to be substituted.** The dataset holds raw EEG only. The channels and segments the authors removed by hand, their AMICA decomposition and their clusters are not in it and not public. This notebook therefore makes a new decomposition (reading (b) of M4), with these steps in place of theirs:

| Paper | Here |
|---|---|
| bad channels removed by hand (mean 17.6) | automatic rule on the correlation of each channel with its interpolation from its neighbours |
| bad segments removed by hand | the worst 10% of 1 s windows by amplitude |
| AMICA | extended infomax ICA (one model), 250 Hz, after PCA to the data's rank |
| DIPFIT | the same head model (DIPFIT's `standard_vol.mat`), lead field by MNE, one dipole per component |
| ICLabel in EEGLAB | the same network, through mne-icalabel |

All outcomes here rest on this substitution.

| Claims | Tested |
|---|---|
| `fig1e-rsc-cluster`, `fig1e-parietal-occipital-clusters`, `fig1e-eye-neck-clusters` | here |
| `fig2-neck-amplitude-velocity`, `fig2-eye-amplitude-velocity`, `fig2-brain-amplitude-falls`, `fig2-joyr-broad-distance`, `fig2-physr-narrow-distance`, `fig2-occipital-physr-none` | here |
| `supp-rsa-neck`, `supp-rsa-eye`, `supp-rsa-rsc`, `supp-rsa-parietal`, `supp-rsa-occipital` | here |
| `fig3-neck-ersp`, `fig3-eye-ersp`, `fig3-rsc-difference`, `fig3-parietal-occipital-difference`, `fig3-rsc-physr-synchronization`, `fig3-parietal-joyr`, `fig3-parietal-physr`, `fig3-occipital-joyr`, `fig3-occipital-physr`, `fig3-alpha-desync-joyr`, `fig3-no-alpha-desync-physr` | here |
| all others | in `behaviour.ipynb` |
#%% code
import time
from multiprocessing import get_context

import spotrot as sr                       # sets one linear-algebra thread per process before numpy loads

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 100)
t_start = time.time()
fork = get_context("fork")
BLUE, ORANGE = "#0072B2", "#D55E00"
NAMES = list(sr.LEGEND)
TITLE = dict(rsc="RSC", parietal="parietal", occipital="occipital", eye="eye", neck="neck")
R_, P_, N_ = "reproduced", "partially_reproduced", "not_reproduced"
files = sr.files()
with fork.Pool(4) as pool:
    got = pool.map(sr.behaviour, sr.SUBJECTS, chunksize=1)
B = pd.concat([g[0] for g in got], ignore_index=True)
MOT = {s: g[1] for s, g in zip(sr.SUBJECTS, got)}
TR, MON, MOFF = sr.eeg_trials(B)
print(f"{len(B)} test trials of {B.s.nunique()} participants; warp targets: movement onset {MON:.3f} s, offset {MOFF:.3f} s after the sphere "
      f"({time.time() - t_start:.0f} s)")
#%% md
## Data check

The EEG of both conditions of each participant is read, high-pass filtered, cleaned, decomposed and localised.
#%% code sanity
H = sr.head_model()
with fork.Pool(4, maxtasksperchild=1) as pool:
    RL = sr.all_subjects(TR, H, MON, MOFF, pool)
log = pd.DataFrame([r["log"] for r in RL]).set_index("s")
print(f"{len(RL)} participants, {len(RL) * 70} components ({(time.time() - t_start) / 60:.1f} min so far)")
print("recorded minutes, physR and joyR:", [f"sub-{r['s']:02d} {r['lens'][0] / sr.FS / 60:.0f}+{r['lens'][1] / sr.FS / 60:.0f}" for r in RL])
print("SD of the first components' activity (unit variance by construction):", np.round([r["act"][0].astype("f4").std() for r in RL[:3]], 3))
print(log[["bad", "bad_body", "bad_joy", "rank", "frames", "coreg_mm", "rv_median", "brain70"]].round(2).to_string())
print(f"interpolated channels: mean {log.bad.mean():.1f}, SD {log.bad.std():.1f}, max {log.bad.max()} (paper 17.6, SD 9.5)")
#%% md
`bad` is the number of channels interpolated in either condition, `frames` the samples the ICA used, `coreg_mm` the mean distance of the electrodes from the head model's skin after fitting, `rv_median` the median residual variance of the dipoles, `brain70` the components ICLabel calls brain with more than 0.7. sub-18 has many channels without signal. The recordings have the two conditions of each of the 19 participants, and the number of interpolated channels is near the paper's.
#%% md
## Clustering

M4. 1330 components (19 × 70) are clustered on dipole position (weight 6), ERSPs (3), spectra (1) and maps (1), into 50 clusters, with outliers beyond 3 SD set apart. In each solution the cluster nearest the ROI (0, -45, 10) is scored, and the best solution is kept. The claim's own seed uses 10,000 solutions as the paper does. The four check seeds use 1,000 each, to stay within the time limit.

The other four clusters are taken from the same solution, as M4 says: the qualifying cluster (at least 14 participants) nearest to the centroid in the legend of Figure 1E.
#%% code
NSOL = 10000
pos = np.concatenate([r["tal"] for r in RL])
rv = np.concatenate([r["rv"] for r in RL])
lab = np.concatenate([r["lab"] for r in RL])
sub, ic = np.repeat(sr.SUBJECTS, 70), np.tile(np.arange(70), len(sr.SUBJECTS))
F = sr.feature_space(RL)
SOL = []
with fork.Pool(4) as pool:
    for k in range(5):
        sc, seeds, Q = sr.repeated_clustering(F, pos, sub, rv, NSOL if k == 0 else NSOL // 10, sr.seed("fig1e-rsc-cluster", 1000 * k), pool)
        b = int(sc.argmax())
        L = sr.kmeans_labels(F, seeds[b])
        SOL.append(dict(L=L, tab=sr.cluster_table(L, pos, sub, rv), ranked=Q[b, 0], sc=sc, Q=Q, b=b))
print(f"five repeated clusterings done ({(time.time() - t_start) / 60:.1f} min so far)")
COLS = ["n_sub", "n_ic", "ratio", "rv", "x", "y", "z", "d"]


def qualifying(k, n):
    """The cluster each fig1e claim is judged on."""
    t = sr.nearest(SOL[k]["tab"], n)
    return t[t.k == SOL[k]["ranked"]].iloc[0] if n == "rsc" else t[t.n_sub >= 14].iloc[0]


def dipoles(names, pick, title):
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
    for ax, (a, b, t) in zip(axes, ((1, 2, "from the side"), (0, 2, "from behind"), (0, 1, "from above"))):
        ax.plot(H["skin"][:, a], H["skin"][:, b], ",", color="0.8")
        for n, c in zip(names, (BLUE, ORANGE)):
            i = SOL[0]["L"] == pick(0, n).k
            ax.plot(pos[i][:, a], pos[i][:, b], ".", ms=5, color=c, label=f"{TITLE[n]}: components" if a == 1 else None)
            m = pos[i].mean(0)
            ax.plot(m[a], m[b], "o", ms=9, color=c, mec="k", label="centroid here" if a == 1 else None)
            g = sr.LEGEND[n]
            ax.plot(g[a], g[b], "k*", ms=9, label="centroid in the paper, 17.2 units" if a == 1 else None)
            ax.add_patch(plt.Circle((g[a], g[b]), sr.MAX_DIST, fill=False, color="k", lw=.8))
        ax.set(title=t, xlabel=f"{'xyz'[a]} (Talairach)", ylabel=f"{'xyz'[b]} (Talairach)", aspect="equal")
    axes[0].legend(fontsize=6, loc="lower left")
    fig.suptitle(title)
    plt.tight_layout()
    plt.show()
#%% md
### fig1e-rsc-cluster

> The final solution for the RSC cluster contained the ICs from 15 participants, a ratio of 1.13 ICs per participant, a mean RV of 10.3%, and a spread of 296 with a distance of 10.2 units in the Talairach space
#%% code claim:fig1e-rsc-cluster
W = dict(n_sub=(15, 1.5), ratio=(1.13, .113), rv=(10.3, 1.03), spread=(296, 29.6), dist=(10.2, 1.02))
O1 = []
for k in range(5):
    c = qualifying(k, "rsc")
    c5 = {n: abs(c[n] - w) <= t for n, (w, t) in W.items()}
    near = c.d <= sr.MAX_DIST
    alt = all(v for n, v in c5.items() if n != "spread") and abs(c.spread_roi - 296) <= 29.6
    O1.append(R_ if near and (all(c5.values()) or alt) else P_ if near and c.n_sub >= 14 else N_)
    print(f"seed +{1000 * k}: participants {c.n_sub:.0f}, components {c.n_ic:.0f}, ratio {c.ratio:.2f}, RV {c.rv:.1f}%, spread (a) {c.spread:.0f}, (b about the ROI) {c.spread_roi:.0f}, "
          f"distance to ROI {c.dist:.1f}; centroid {c.x:.0f}, {c.y:.0f}, {c.z:.0f}, {c.d:.1f} from the legend's; within tolerance {[n for n, v in c5.items() if v]} -> {O1[-1]}")
print("paper: participants 15, ratio 1.13, RV 10.3%, spread 296, distance 10.2; centroid 8, -42, 18 (to be within 17.2)")
Q = SOL[0]["Q"]
print("cluster nearest the ROI over all solutions of the main seed, median (5th to 95th percentile):")
for i, n in enumerate(("participants", "components", "ratio", "spread", "RV %", "x", "y", "z", "distance")):
    print(f"   {n:12s} {np.median(Q[:, i + 1]):.1f} ({np.percentile(Q[:, i + 1], 5):.1f} to {np.percentile(Q[:, i + 1], 95):.1f})")
dipoles(["rsc"], qualifying, "RSC cluster, main seed")
#%% md
RSC_RESULT
#%% md
### fig1e-parietal-occipital-clusters

> The final solution for the right parietal cluster contained 20 ICs from 14 participants, a ratio of 1.43 ICs per participant, and a mean RV of 12.4%. The final solution for the occipital cluster contained 22 ICs from 15 participants, a ratio of 1.46 ICs per participant, and a mean RV of 8.2%
#%% code claim:fig1e-parietal-occipital-clusters
W2 = dict(parietal=((14, 1.4), (1.43, .143), (12.4, 1.24)), occipital=((15, 1.5), (1.46, .146), (8.2, .82)),
          eye=((14, 1.4), (1.86, .186), (23.1, 2.31)), neck=((16, 1.6), (1.25, .125), (34.8, 3.48)))


def pair(names):
    out = []
    for k in range(5):
        near, full = [], []
        for n in names:
            c = qualifying(k, n)
            v = [abs(c[m] - w) <= t for m, (w, t) in zip(("n_sub", "ratio", "rv"), W2[n])]
            near.append(c.d <= sr.MAX_DIST)
            full.append(all(v))
            print(f"seed +{1000 * k} {n:9s}: participants {c.n_sub:.0f}, components {c.n_ic:.0f}, ratio {c.ratio:.2f}, RV {c.rv:.1f}%; centroid {c.x:.0f}, {c.y:.0f}, {c.z:.0f}, "
                  f"{c.d:.2f} from the legend's; counts, ratio, RV within tolerance: {v}")
        out.append(R_ if all(near) and all(full) else P_ if all(near) else N_)
        print("   ->", out[-1])
    for n in names:
        print(f"{n}: clusters nearest to the legend's centroid {sr.LEGEND[n]} in the main solution, with any number of participants")
        print(sr.nearest(SOL[0]["tab"], n)[COLS].head(4).round(2).to_string(index=False))
    return out


O2 = pair(["parietal", "occipital"])
print("paper: parietal 14, 1.43, 12.4%; occipital 15, 1.46, 8.2%")
dipoles(["parietal", "occipital"], qualifying, "Parietal and occipital clusters, main seed")
#%% md
PO_RESULT
#%% md
### fig1e-eye-neck-clusters

> For the eye cluster, 26 ICs from 14 participants were included with a ratio of 1.86 ICs per participant and a mean RV of 23.1%. The neck cluster contained 20 ICs from 16 participants, a ratio of 1.25 ICs per participant and a mean RV of 34.8%
#%% code claim:fig1e-eye-neck-clusters
O3 = pair(["eye", "neck"])
print("paper: eye 14, 1.86, 23.1%; neck 16, 1.25, 34.8%")
dipoles(["eye", "neck"], qualifying, "Eye and neck clusters, main seed")
#%% md
EN_RESULT
#%% md
## The clusters used below

The later claims need a cluster for each source. Where the qualifying cluster lies more than 17.2 units from the paper's centroid it is another source, and testing a claim on, say, eye activity with it would say nothing about the claim. The rule used here, fixed before any result of Figures 2 and 3 was looked at, takes the nearest cluster with at least 10 participants in that case. It is an assumption. ICLabel then removes, from the three brain clusters, components that it gives an artefact class with more than 0.7 (Methods: classes "brain" and "other", threshold 0.7).

For each of the five clustering solutions the whole chain is run, so the seeds below cover the clustering and the permutation tests together.
#%% code
TOUT = np.r_[np.linspace(-.2, -.01, 8), np.linspace(0, MOFF, 100)]       # 8 baseline times, 100 warped times
CHAIN, PICK = {}, {}
for k in range(5):
    for n in NAMES:
        c = PICK[k, n] = sr.pick(SOL[k]["tab"], SOL[k]["ranked"], n)
        keep = sr.members(SOL[k]["L"], c.k, lab, n)
        CHAIN[k, n] = [(int(s), tuple(ic[keep & (sub == s)])) for s in sr.SUBJECTS if (keep & (sub == s)).any()]
        print(f"seed +{1000 * k} {n:9s}: {c.n_sub:.0f} participants, {c.n_ic:.0f} components, {c.d:.1f} from the legend's centroid; "
              f"after ICLabel {len(CHAIN[k, n])} participants, {keep.sum()} components")
main = {x for n in NAMES for x in CHAIN[0, n]}
todo = sorted({x for v in CHAIN.values() for x in v})
with fork.Pool(4) as pool:
    DONE = dict(pool.map(sr._group_job, [(s, c, (s, c) in main, TR[TR.s == s], MOT[s], MON, MOFF, TOUT) for s, c in todo], chunksize=1))
ep = np.array([np.r_[DONE[x][1], DONE[x][3]] for x in sorted(main)])
print("epochs per participant and cluster, physR and joyR: baseline set {:.1f}, {:.1f} (paper 127.5, 131.9); ERSP set {:.1f}, {:.1f} (104.4, 125.0); velocity {:.1f}, {:.1f} (108, 111)".format(*ep.mean(0)[[0, 2, 1, 3, 4, 5]]))
print("participants in the main solution's clusters:", {n: len(CHAIN[0, n]) for n in NAMES}, "(paper: RSC 15, parietal 14, occipital 15, eye 14, neck 16)")
print(f"{(time.time() - t_start) / 60:.1f} min so far")
#%% md
## Velocity, amplitude and RSA (Figure 2)

M6. Each claim on the percentage of significant fields uses its own seed. The claims on amplitudes and on velocity-graded distances use the group RDM and test II of the cluster they name, from the same seed. Test II is run in both readings, paired and unpaired.
#%% code
with fork.Pool(4) as pool:
    RSA = dict(pool.map(sr._rsa_job, [((k, n), np.array([DONE[x][2] for x in CHAIN[k, n]]), "supp-rsa-" + n, 1000 * k) for k in range(5) for n in NAMES], chunksize=1))
BL = [f"{a:g}-{b:g}" for a, b in sr.BANDS]


def q_of(k):
    return {n: RSA[k, n] for n in NAMES}


def outcomes_rsa(claim):
    o = {r: [sr.judge_rsa(claim, q_of(k), r) for k in range(5)] for r in ("paired", "unpaired")}
    for r, v in o.items():
        print(f"outcome by the criterion, {r} permutation, seeds +0, +1000, ... +4000:", v)
    return o["paired"]


def rsa_table(n):
    w = sr.RSA_PAPER[n]
    print(f"{n}: percent of fields, physR, joyR, between (paper, test II: {w})")
    for r, t in (("paired", "test II, paired"), ("unpaired", "test II, unpaired"), ("test1_by", "test I, Benjamini-Yekutieli"), ("test1_bh", "test I, Benjamini-Hochberg")):
        v = np.array([[RSA[k, n]["pct"][r][c] for c in ("physR", "joyR", "between")] for k in range(5)])
        print(f"   {t:28s} {v[0].round(1)}  range over seeds {v.min(0).round(1)} to {v.max(0).round(1)}")
    v = np.array([[RSA[k, n]["pct"]["paired"][c] for c in ("physR", "joyR", "between")] for k in range(5)])
    fig, ax = plt.subplots(figsize=(4.6, 3))
    for i in range(3):
        ax.bar(i - .18, v[0, i], .34, color=BLUE, label="here, main seed" if i == 0 else None)
        ax.plot(np.full(4, i - .18), v[1:, i], "k.", ms=5, label="here, other seeds" if i == 0 else None)
        ax.errorbar(i + .18, w[i], .5 if w[i] == 0 else .1 * w[i], fmt="D", color=ORANGE, capsize=3, label="paper, with tolerance" if i == 0 else None)
    ax.set(xticks=range(3), xticklabels=["physR", "joyR", "between"], ylabel="significant fields (%)", title=f"{TITLE[n]}: RDM fields above the noise estimate", ylim=(-1, None))
    ax.legend(fontsize=7)
    plt.show()


def amp_table(n):
    a = pd.DataFrame(sr.amp_rho(RSA[0, n]).round(2), index=BL, columns=["physR", "joyR"])
    print(f"{n}: Spearman rho between velocity bin and amplitude\n{a.T.to_string()}")
    print("   bands that rise, physR and joyR, by seed:", [tuple(int(x) for x in (sr.amp_rho(RSA[k, n]) > 0).sum(0)) for k in range(5)])


def grade_table(n, c):
    for k in range(5):
        g = sr.grading(RSA[k, n], c)
        print(f"{n} {'physR' if c == 'body' else 'joyR'} seed +{1000 * k}: graded bands {list(g.index[g.graded])}" + ("" if k else "\n" + g[["rho", "sig_pct"]].round(2).T.to_string()))


def amp_plot(names, conds=(0, 1)):
    fig, axes = plt.subplots(len(names), 2, figsize=(7.5, 2.6 * len(names)), squeeze=False, sharex=True)
    for row, n in zip(axes, names):
        a = RSA[0, n]["amp"]
        for c, ax in enumerate(row):
            for b in range(9):
                ax.plot(range(1, 11), a[c, b], "o-", ms=3, lw=1, color=plt.cm.viridis(b / 8.5), label=BL[b] + " Hz")
            ax.axhline(0, color="k", lw=.5)
            ax.set_title(f"{TITLE[n]}, {('physR', 'joyR')[c]}", fontsize=9)
            ax.set_ylim(a.min() - .01, a.max() + .01)
        row[0].set_ylabel("amplitude minus\nbaseline (SD units)", fontsize=8)
    for ax in axes[-1]:
        ax.set_xlabel("velocity bin (slow to fast)")
    axes[0, 1].legend(fontsize=6, bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout()
    plt.show()


def grade_plot(items):
    fig, axes = plt.subplots(1, len(items), figsize=(3.3 * len(items) + 1, 3.2), squeeze=False)
    for ax, (n, c) in zip(axes[0], items):
        o = 90 * sr.CONDS.index(c)
        R = RSA[0, n]["rdm"][o:o + 90, o:o + 90].sum(1).reshape(9, 10) / 89
        g = sr.grading(RSA[0, n], c)
        im = ax.imshow(R, aspect="auto", origin="lower", cmap="viridis", extent=(.5, 10.5, -.5, 8.5))
        ax.set(yticks=range(9), yticklabels=[f"{b}{' *' if s else ''}" for b, s in zip(BL, g.graded)], xlabel="velocity bin", title=f"{TITLE[n]}, {'physR' if c == 'body' else 'joyR'}")
        fig.colorbar(im, ax=ax)
    axes[0, 0].set_ylabel("band (Hz); * graded")
    fig.suptitle("Mean ranked distance of each velocity bin to the other fields", fontsize=10)
    plt.tight_layout()
    plt.show()


print(f"RSA of 25 clusters done ({(time.time() - t_start) / 60:.1f} min so far)")
#%% md
### fig2-neck-amplitude-velocity

> increasing grand average IC amplitudes were visible with increasing rotation velocities across a wide range of frequencies, most pronounced for the theta and beta bands ... was only observed for the physR condition with increasing Mahalanobis distance with increasing movement velocity for the neck muscle cluster (beta range 13–27.5 Hz)
#%% code claim:fig2-neck-amplitude-velocity
amp_table("neck")
grade_table("neck", "body")
grade_table("neck", "joy")
outcomes_rsa("fig2-neck-amplitude-velocity")
amp_plot(["neck"])
grade_plot([("neck", "body"), ("neck", "joy")])
#%% md
RES:fig2-neck-amplitude-velocity
#%% md
### supp-rsa-neck

> permutation-significant results were obtained for 39 % (physR) of RDM fields, 0 % (joyR), and 30 % (physR vs. joyR)
#%% code claim:supp-rsa-neck
rsa_table("neck")
outcomes_rsa("supp-rsa-neck")
#%% md
RES:supp-rsa-neck
#%% md
### fig2-eye-amplitude-velocity

> For the IC cluster representing eye movements, in contrast, decreased grand average amplitudes with increasing movement velocity, restricted to the theta frequency range, were observed ... for the eye cluster, both movement conditions revealed velocity-associated modulations (theta range 4–6.5 Hz)
#%% code claim:fig2-eye-amplitude-velocity
amp_table("eye")
for k in range(5):
    m = RSA[k, "eye"]["amp"][:, 0]
    print(f"seed +{1000 * k}: theta rho physR {sr.amp_rho(RSA[k, 'eye'])[0, 0]:.2f}, joyR {sr.amp_rho(RSA[k, 'eye'])[0, 1]:.2f}, mean of both {sr.ss.spearmanr(range(10), m.mean(0)).statistic:.2f}")
grade_table("eye", "body")
grade_table("eye", "joy")
outcomes_rsa("fig2-eye-amplitude-velocity")
amp_plot(["eye"])
grade_plot([("eye", "body"), ("eye", "joy")])
#%% md
RES:fig2-eye-amplitude-velocity
#%% md
### supp-rsa-eye

> Permutation-significant results were obtained for 20 % (physR) of RDM fields, 35 % (joyR), and 40 % (physR vs. joyR)
#%% code claim:supp-rsa-eye
rsa_table("eye")
outcomes_rsa("supp-rsa-eye")
#%% md
RES:supp-rsa-eye
#%% md
### fig2-brain-amplitude-falls

> In the brain clusters (RSC, right parietal, occipital) both joyR and physR conditions showed velocity dependent variations in Hilbert-transformed amplitudes throughout the entire frequency range with decreasing amplitudes associated with increasing velocities
#%% code claim:fig2-brain-amplitude-falls
for n in ("rsc", "parietal", "occipital"):
    amp_table(n)
outcomes_rsa("fig2-brain-amplitude-falls")
amp_plot(["rsc", "parietal", "occipital"])
#%% md
RES:fig2-brain-amplitude-falls
#%% md
### fig2-joyr-broad-distance

> in joyR, increasing distance was observed in all three clusters in broad frequency ranges of approx. 4–21.5 Hz (theta, alpha bands: RSC, parietal, occipital; beta: RSC, occipital)
#%% code claim:fig2-joyr-broad-distance
for n in ("rsc", "parietal", "occipital"):
    grade_table(n, "joy")
outcomes_rsa("fig2-joyr-broad-distance")
grade_plot([(n, "joy") for n in ("rsc", "parietal", "occipital")])
#%% md
RES:fig2-joyr-broad-distance
#%% md
### fig2-physr-narrow-distance

> for physR the effect was pronounced only in the alpha (RSC, 7–9.5 Hz) and alpha/beta frequency ranges (parietal: 10–15.5 Hz)
#%% code claim:fig2-physr-narrow-distance
for n in ("rsc", "parietal"):
    grade_table(n, "body")
    print(f"   band with most significant fields, by seed: {[sr.grading(RSA[k, n], 'body').sig_pct.idxmax() for k in range(5)]}")
outcomes_rsa("fig2-physr-narrow-distance")
grade_plot([(n, "body") for n in ("rsc", "parietal")])
#%% md
RES:fig2-physr-narrow-distance
#%% md
### fig2-occipital-physr-none

> without significant velocity-associated distance modulations in the occipital cortex
#%% code claim:fig2-occipital-physr-none
for k in range(5):
    q = RSA[k, "occipital"]
    print(f"seed +{1000 * k}: significant fields in physR {q['pct']['paired']['physR']:.2f}% paired, {q['pct']['unpaired']['physR']:.2f}% unpaired (criterion below 0.5%); largest mean ranked distance {q['rdm'][:90, :90].max():.2f} (joyR {q['rdm'][90:, 90:].max():.2f})")
outcomes_rsa("fig2-occipital-physr-none")
fig, axes = plt.subplots(1, 2, figsize=(7, 3.2))
for ax, o, t in zip(axes, (0, 90), ("physR", "joyR")):
    m = RSA[0, "occipital"]["masks"]["paired"][o:o + 90, o:o + 90]
    ax.imshow(np.where(m, RSA[0, "occipital"]["rdm"][o:o + 90, o:o + 90], np.nan), origin="lower", vmin=0, vmax=1)
    ax.set(title=f"occipital, {t}: {m[np.triu_indices(90, 1)].mean() * 100:.1f}% of fields", xticks=range(0, 90, 10), yticks=range(0, 90, 10))
    ax.set_xticklabels([b.split("-")[0] for b in BL], fontsize=7)
    ax.set_yticklabels([b.split("-")[0] for b in BL], fontsize=7)
    ax.set_xlabel("band start (Hz), velocity bins within")
plt.suptitle("Fields above the noise estimate (test II), colour: ranked distance", fontsize=10)
plt.tight_layout()
plt.show()
#%% md
RES:fig2-occipital-physr-none
#%% md
### supp-rsa-rsc

> Permutation-significant results were obtained for 7 % (physR) of RDM fields, 14 % (joyR), and 15 % (physR vs. joyR)
#%% code claim:supp-rsa-rsc
rsa_table("rsc")
outcomes_rsa("supp-rsa-rsc")
#%% md
RES:supp-rsa-rsc
#%% md
### supp-rsa-parietal

> Permutation-significant results were obtained for 5 % (physR) of RDM fields, 16 % (joyR), and 33 % (physR vs. joyR)
#%% code claim:supp-rsa-parietal
rsa_table("parietal")
outcomes_rsa("supp-rsa-parietal")
#%% md
RES:supp-rsa-parietal
#%% md
### supp-rsa-occipital

> Permutation-significant results were obtained for 0 % (physR) of RDM fields, 22 % (joyR), and 44 % (physR vs. joyR)
#%% code claim:supp-rsa-occipital
rsa_table("occipital")
outcomes_rsa("supp-rsa-occipital")
#%% md
RES:supp-rsa-occipital
#%% md
## Event-related spectral perturbations (Figure 3)

M5. Each claim runs its own permutation tests (2000 sign flips of the participants' maps, two-sided, FDR 0.01 by Benjamini-Hochberg over 3 to 100 Hz and sphere onset to movement offset), with its own seed. The difference maps are joyR minus physR, as in Figure 3.

Variants: the 5 degree rule over the 200 ms baseline (`pre200`) and not the 500 ms before the sphere; the 100 ms EEG shift of M6 (`shift`); the baseline from the ERSP epochs (`base_ersp`, BP); power averaged over participants before dividing (`avg_bp`, BP); the bootstrap test (`boot`, BP); alpha as 7 to 12.5 Hz (`alpha_b`); and, to show how the threshold matters, FDR 0.05 (`fdr05`).
#%% code
OC3 = ["rsc", "parietal", "occipital"]
NEED = {"fig3-neck-ersp": ["neck"], "fig3-eye-ersp": ["eye"], "fig3-rsc-difference": ["rsc"], "fig3-parietal-occipital-difference": OC3[1:],
        "fig3-rsc-physr-synchronization": ["rsc"], "fig3-parietal-joyr": ["parietal"], "fig3-parietal-physr": ["parietal"],
        "fig3-occipital-joyr": ["occipital"], "fig3-occipital-physr": ["occipital"], "fig3-alpha-desync-joyr": OC3, "fig3-no-alpha-desync-physr": OC3}
T_ = TOUT[8:]
PRE, OUT = T_ <= MON, T_ >= MON


def maps_in(k, n, v):
    return np.array([DONE[x][0][v][..., 8:] for x in CHAIN[k, n]])


jobs = [((c, k, n, "main"), maps_in(k, n, "main"), c, 1000 * k, False, False) for c, ns in NEED.items() for n in ns for k in range(5)]
jobs += [((c, 0, n, v), maps_in(0, n, v), c, 0, False, v == "avg_bp") for c, ns in NEED.items() for n in ns for v in ("pre200", "shift", "base_ersp", "avg_bp")]
jobs += [((c, 0, n, "boot"), maps_in(0, n, "main"), c, 0, True, False) for c, ns in NEED.items() for n in ns]
with fork.Pool(4) as pool:
    ERSP = dict(pool.imap_unordered(sr._ersp_job, jobs, chunksize=2))
del jobs


def e_of(c, k=0, v="main"):
    return {n: ERSP[c, k, n, v] for n in NEED[c]}


def outcomes_ersp(c):
    o = [sr.judge_ersp(c, e_of(c, k), PRE, OUT, T_) for k in range(5)]
    print("outcome by the criterion, seeds +0, +1000, ... +4000:", o)
    v = {x: sr.judge_ersp(c, e_of(c, 0, x), PRE, OUT, T_) for x in ("pre200", "shift", "base_ersp", "avg_bp", "boot")}
    v["alpha_b"] = sr.judge_ersp(c, e_of(c), PRE, OUT, T_, "alpha_b")
    v["fdr05"] = sr.judge_ersp(c, {n: sr.remask(x, .05) for n, x in e_of(c).items()}, PRE, OUT, T_)
    print("outcome by variant, main seed:", v)
    return o


def bands(c, cond, names, pre=()):
    """Mean dB, and the percent of bins significantly below and above 0, for the seeds and the variants."""
    for n in NEED[c]:
        print(f"{n} {cond}, smallest FDR-corrected p of any bin, by seed: {[round(ERSP[c, k, n, 'main']['minq_' + cond], 4) for k in range(5)]}")
        for w, win, bs in (("outward rotation", OUT, names), ("sphere to movement onset", PRE, pre)):
            for b in bs:
                f = lambda e: "{:+.2f} ({:.0f}/{:.0f})".format(*sr.band(e, cond, b, win))
                lo, hi = sr.EDGES[b]
                print(f"   {lo:g}-{hi:g} Hz, {w}: " + "; ".join(f(ERSP[c, k, n, "main"]) for k in range(5)) + "  | variants " + "; ".join(
                    f"{v} {f(ERSP[c, 0, n, v])}" for v in ("pre200", "shift", "base_ersp", "avg_bp", "boot")) + f"; fdr05 {f(sr.remask(ERSP[c, 0, n, 'main'], .05))}")


def ersp_plot(c, conds):
    ns = NEED[c]
    fig, axes = plt.subplots(len(ns), len(conds), figsize=(4 * len(conds) + .8, 2.9 * len(ns)), squeeze=False)
    for row, n in zip(axes, ns):
        for ax, cond in zip(row, conds):
            e = ERSP[c, 0, n, "main"]
            m, s = e[cond]
            im = ax.pcolormesh(T_, sr.FREQS, m, cmap="RdBu_r", vmin=-2, vmax=2, shading="nearest", rasterized=True)
            for q, ls in ((.01, "-"), (.05, ":")):
                k = sr.remask(e, q)[cond][1]
                if k.any():
                    ax.contour(T_, sr.FREQS, k.astype(float), [.5], colors="k", linewidths=.9, linestyles=ls)
            ax.axvline(MON, color="k", ls="--", lw=.8)
            ax.set(yscale="log", yticks=[4, 8, 13, 30, 60, 100], yticklabels=[4, 8, 13, 30, 60, 100], title=f"{TITLE[n]}, {'joyR minus physR' if cond == 'diff' else cond}; {(abs(m) > 2).mean() * 100:.0f}% of bins beyond ±2 dB")
            ax.minorticks_off()
            ax.title.set_fontsize(8)
            fig.colorbar(im, ax=ax, label="dB")
        row[0].set_ylabel("frequency (Hz)")
    for ax in axes[-1]:
        ax.set_xlabel("warped time from the sphere (s); dashed: movement onset")
        ax.xaxis.label.set_fontsize(8)
    fig.suptitle("Contours: FDR 0.01 (solid) and 0.05 (dotted)", fontsize=9)
    plt.tight_layout()
    plt.show()


print(f"{len(ERSP)} ERSP tests done ({(time.time() - t_start) / 60:.1f} min so far)")
print("The lines below give, for each band, the mean in dB and (percent of bins significantly below / above zero), for the seeds +0 to +4000 and then the variants.")
#%% md
### fig3-neck-ersp

> significant desynchronizations in the entire frequency range, most pronounced for the theta and alpha bands, were visible in the joyR condition while in the physR condition significant and long-lasting synchronizations up to 10 Hz with additional shorter bursts of synchronization in higher frequency bands were observed
#%% code claim:fig3-neck-ersp
c = "fig3-neck-ersp"
bands(c, "joyR", ["theta", "alpha", "13-60"])
bands(c, "physR", ["3-10", "10-60"])
outcomes_ersp(c)
ersp_plot(c, ["joyR", "physR"])
#%% md
RES:fig3-neck-ersp
#%% md
### fig3-eye-ersp

> the time-warped ERSPs revealed pronounced desynchronizations in the entire frequency range during joystick rotations while no clear modulation in the lower frequency bands but significant synchronization in the alpha and higher beta bands were observed for the physical outward rotation
#%% code claim:fig3-eye-ersp
c = "fig3-eye-ersp"
bands(c, "joyR", ["theta", "alpha", "13-60"])
bands(c, "physR", ["theta", "alpha", "hibeta", "hibeta_b"])
outcomes_ersp(c)
ersp_plot(c, ["joyR", "physR"])
#%% md
RES:fig3-eye-ersp
#%% md
### fig3-rsc-difference

> power differences between physR and joyR were present in a wide frequency range from 3 to 60 Hz. The largest differences in terms of power increases in the RSC were observed in the 4–7 Hz theta range, as well as in the alpha and beta frequency ranges (8–30 Hz)
#%% code claim:fig3-rsc-difference
c = "fig3-rsc-difference"
bands(c, "diff", ["theta", "alphabeta", "gamma"])
outcomes_ersp(c)
ersp_plot(c, ["joyR", "physR", "diff"])
#%% md
RES:fig3-rsc-difference
#%% md
### fig3-parietal-occipital-difference

> Pronounced differences in time-warped ERSPs between joystick and physical rotation conditions were also visible for all brain clusters
#%% code claim:fig3-parietal-occipital-difference
c = "fig3-parietal-occipital-difference"
bands(c, "diff", ["theta", "alphabeta", "gamma"])
outcomes_ersp(c)
ersp_plot(c, ["diff"])
#%% md
RES:fig3-parietal-occipital-difference
#%% md
### fig3-rsc-physr-synchronization

> During physical rotation, varying rotation velocities were accompanied by pronounced wide frequency band synchronization in RSC, the parietal and occipital cortices
#%% code claim:fig3-rsc-physr-synchronization
c = "fig3-rsc-physr-synchronization"
bands(c, "physR", ["theta", "alpha", "beta", "alphabeta", "gamma"])
outcomes_ersp(c)
ersp_plot(c, ["physR"])
#%% md
RES:fig3-rsc-physr-synchronization
#%% md
### fig3-parietal-joyr

> In parietal cortex, both movement conditions led to an initial synchronization in the theta band with onset of the sphere. In the joyR condition, this was followed by an early desynchronization of frequencies up to 9 Hz that later extended to higher frequencies including the beta and gamma band
#%% code claim:fig3-parietal-joyr
c = "fig3-parietal-joyr"
bands(c, "joyR", ["3-9", "beta", "gamma"], pre=["theta"])
outcomes_ersp(c)
ersp_plot(c, ["joyR"])
#%% md
RES:fig3-parietal-joyr
#%% md
### fig3-parietal-physr

> No such initial synchronization or later wide-band desynchronization was observed for physical rotations ... For physical outward rotations, an initial burst of synchronization shifted from the theta and alpha band to the alpha and beta bands
#%% code claim:fig3-parietal-physr
c = "fig3-parietal-physr"
bands(c, "physR", ["theta", "alpha", "beta"], pre=["theta", "alpha"])
outcomes_ersp(c)
ersp_plot(c, ["physR"])
#%% md
RES:fig3-parietal-physr
#%% md
### fig3-occipital-joyr

> we observed desynchronization in the entire frequency range during joystick rotations following a short burst of low frequency synchronization after onset of the sphere ... For the occipital cluster, a similar pattern of early synchronization in the theta range followed by desynchronization during outward rotation like in the parietal cluster was visible
#%% code claim:fig3-occipital-joyr
c = "fig3-occipital-joyr"
bands(c, "joyR", ["theta", "alpha", "13-60"], pre=["theta"])
outcomes_ersp(c)
ersp_plot(c, ["joyR"])
#%% md
RES:fig3-occipital-joyr
#%% md
### fig3-occipital-physr

> For the physical outward rotation, in contrast only the theta range demonstrated significant desynchronizations approximately during the apex of the outward rotations accompanied by shorter initial bursts of alpha and longer lasting bursts of gamma synchronization
#%% code claim:fig3-occipital-physr
c = "fig3-occipital-physr"
bands(c, "physR", ["theta", "alpha", "gamma"], pre=["alpha"])
t = T_[OUT]
mid = (T_ >= t[0] + (t[-1] - t[0]) / 4) & (T_ <= t[-1] - (t[-1] - t[0]) / 4)
print("theta in the middle half of the rotation, mean dB (percent below / above), by seed:", ["{:+.2f} ({:.0f}/{:.0f})".format(*sr.band(ERSP[c, k, "occipital", "main"], "physR", "theta", mid)) for k in range(5)])
outcomes_ersp(c)
ersp_plot(c, ["physR"])
#%% md
RES:fig3-occipital-physr
#%% md
### fig3-alpha-desync-joyr

> ERSPs over the entire time course of the outward rotation in the joyR condition displayed pronounced desynchronization of alpha oscillations in the occipital and parietal areas and, to a lesser degree, also in the RSC
#%% code claim:fig3-alpha-desync-joyr
c = "fig3-alpha-desync-joyr"
bands(c, "joyR", ["alpha", "alpha_b"])
outcomes_ersp(c)
ersp_plot(c, ["joyR"])
#%% md
RES:fig3-alpha-desync-joyr
#%% md
### fig3-no-alpha-desync-physr

> The present study used a baseline in which participants stood still before the rotation revealing no alpha desynchronization during active physical rotations
#%% code claim:fig3-no-alpha-desync-physr
c = "fig3-no-alpha-desync-physr"
bands(c, "physR", ["alpha", "alpha_b"])
outcomes_ersp(c)
ersp_plot(c, ["physR"])
#%% md
RES:fig3-no-alpha-desync-physr
#%% md
## Summary

SUMMARY
#%% code
print(f"run time {(time.time() - t_start) / 60:.1f} min")
E
. $TMPDIR/v/bin/activate
python - <<'E'
import os; T=os.environ["TMPDIR"]; s=open(T+"/nb/e.txt").read()
s=s.replace("    RL = sr.all_subjects(TR, H, MON, MOFF, pool)","    import pickle\n    RL = pickle.load(open('%s/RL.pkl','rb'))\n    RL = [pickle.load(open('%s/r%%02d.pkl'%%s,'rb'))|dict(tal=r['tal']) for s,r in zip(sr.SUBJECTS,RL)]\n    sr.STORE.update({r['s']:r for r in RL})"%(T,T)).replace("NSOL = 10000","NSOL = 800")
open(T+"/nb/et.txt","w").write(s)
E
time bash $TMPDIR/runnb.sh et eegtest 2>&1 | tail -30; rm -f entries/gramann-2021/eegtest.ipynb; python $TMPDIR/show.py $TMPDIR/out/eegtest.ipynb $TMPDIR/png_e > $TMPDIR/e.out; wc $TMPDIR/e.out; date -u
```

```
[NbConvertApp] Converting notebook eegtest.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2145445 bytes to /tmp/claude-1001/out/eegtest.ipynb

real	5m47.061s
user	18m30.683s
sys	0m32.992s
  467  6576 49164 /tmp/claude-1001/e.out
Fri Jan  1 17:11:39 UTC 2027
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cut -c1-360 $TMPDIR/e.out | sed -n '30,75p;200,330p'; grep "min so far\|run time" $TMPDIR/e.out; python $TMPDIR/mont.py $TMPDIR/png_e $TMPDIR/m3.png 0 9 3; python $TMPDIR/mont.py $TMPDIR/png_e $TMPDIR/m4.png 9 30 3
```

**Agent calls Bash**

```bash
ls $TMPDIR/png_e; grep -c . $TMPDIR/e.out
```

```
five repeated clusterings done (1.4 min so far)
----- 8 ['claim:fig1e-rsc-cluster']
seed +0: participants 16, components 21, ratio 1.31, RV 7.3%, spread (a) 585, (b about the ROI) 771, distance to ROI 13.6; centroid 7, -33, 9, 12.7 from the legend's; within tolerance ['n_sub'] -> partially_reproduced
seed +1000: participants 16, components 23, ratio 1.44, RV 7.8%, spread (a) 594, (b about the ROI) 804, distance to ROI 14.5; centroid 8, -33, 11, 11.8 from the legend's; within tolerance ['n_sub'] -> partially_reproduced
seed +2000: participants 16, components 22, ratio 1.38, RV 7.2%, spread (a) 597, (b about the ROI) 799, distance to ROI 14.2; centroid 7, -33, 10, 12.4 from the legend's; within tolerance ['n_sub'] -> partially_reproduced
seed +3000: participants 16, components 22, ratio 1.38, RV 8.0%, spread (a) 584, (b about the ROI) 777, distance to ROI 13.9; centroid 8, -33, 10, 12.0 from the legend's; within tolerance ['n_sub'] -> partially_reproduced
seed +4000: participants 17, components 24, ratio 1.41, RV 8.9%, spread (a) 619, (b about the ROI) 821, distance to ROI 14.2; centroid 7, -33, 12, 11.0 from the legend's; within tolerance [] -> partially_reproduced
paper: participants 15, ratio 1.13, RV 10.3%, spread 296, distance 10.2; centroid 8, -42, 18 (to be within 17.2)
cluster nearest the ROI over all solutions of the main seed, median (5th to 95th percentile):
   participants 13.0 (5.0 to 17.0)
   components   21.0 (9.0 to 25.0)
   ratio        1.6 (1.4 to 1.8)
   spread       567.4 (368.5 to 633.9)
   RV %         10.8 (4.9 to 14.3)
   x            8.0 (3.3 to 13.0)
   y            -36.5 (-49.6 to -18.1)
   z            13.6 (0.6 to 17.9)
   distance     13.3 (8.6 to 27.5)
[png]
----- 11 ['claim:fig1e-parietal-occipital-clusters']
[... 163 more lines not kept]
```

```
008.png
011.png
014.png
021.png
024.png
027.png
030.png
033.png
036.png
039.png
042.png
045.png
048.png
051.png
056.png
059.png
062.png
065.png
068.png
071.png
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m4.png"
}
```

Result: no output.

**Message**

[Image: original 1488x2016, displayed at 1476x2000. Multiply coordinates by 1.01 to map to original image.]

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python - <<'E'
import os,re; p=os.environ["TMPDIR"]+"/nb/e.txt"; t=open(p).read()
t=re.sub(r"(?m)^(outcomes_(?:rsa|ersp)\()",r"_ = \1",t)
a='    axes[0].legend(fontsize=6, loc="lower left")\n'; assert a in t
t=t.replace(a,'    fig.legend(*axes[0].get_legend_handles_labels(), fontsize=7, loc="center left", bbox_to_anchor=(1, .5))\n')
t=t.replace("v = [abs(c[m] - w) <= t for m","v = [bool(abs(c[m] - w) <= t) for m")
open(p,"w").write(t)
E
cat > entries/gramann-2021/requirements.in <<'E'
matplotlib
mne
mne-icalabel
numba
numpy
onnxruntime
pandas
requests
scikit-learn
scipy
E
cat > entries/gramann-2021/entry.yaml <<'E'
schema_version: 1
name: gramann-2021
type: reproduction
title: Heading changes by body or joystick, behaviour and EEG (Gramann et al. 2021)
description: Tests the findings of Gramann, Hohlefeld, Gehrke and Klug (2021) on OpenNeuro ds004460, EEG
  and motion capture of 20 participants who turned their whole body or a joystick-controlled view. It
  recomputes heading errors, reaction times and movement velocity from the motion files. From the raw EEG
  it makes a new source decomposition and clustering, and tests the velocity-related amplitudes and the
  event-related spectral perturbations of the retrosplenial, parietal, occipital, eye and neck clusters.
license: Apache-2.0
notebooks:
- path: behaviour.ipynb
  title: Gramann et al. (2021), part 1, dataset checks, heading error, reaction time and movement
  runtime_minutes: 1
- path: eeg.ipynb
  title: Gramann et al. (2021), part 2, source clusters, velocity and amplitude, spectral perturbations
  runtime_minutes: 35
helpers:
- spotrot.py
related:
- id: openneuro:ds004460/1.1.0
  relation: uses_data
- id: doi:10.1038/s41598-021-97749-8
  relation: reproduces
E
echo "# draft" > entries/gramann-2021/README.md
python $TMPDIR/nb/build.py $TMPDIR/nb/b.txt entries/gramann-2021/behaviour.ipynb; python $TMPDIR/nb/build.py $TMPDIR/nb/e.txt entries/gramann-2021/eeg.ipynb
bash $TMPDIR/ep.sh lock entries/gramann-2021 2>&1 | tail -5; bash $TMPDIR/ep.sh check entries/gramann-2021 2>&1 | tail -12; grep -E "^(numpy|scipy|mne|numba|pandas|onnxruntime|mne-icalabel)==" entries/gramann-2021/requirements.lock.txt; uv pip freeze | grep -E "^(numpy|scipy|mne|numba|pandas|onnxruntime|mne-icalabel)=="; free -g | head -2; date -u
```

```
wrote gramann-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
mne==1.13.2 \
mne-icalabel==0.10.0 \
numba==0.68.1 \
numpy==2.5.5 \
onnxruntime==1.32.0 \
pandas==3.1.2 \
scipy==1.18.1 \
Using Python 3.13.18 environment at: /tmp/claude-1001/v
mne==1.13.2
mne-icalabel==0.10.0
numba==0.68.1
numpy==2.5.5
onnxruntime==1.32.0
pandas==3.1.2
scipy==1.18.1
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           8          14
Fri Jan  1 17:12:19 UTC 2027
```

**Agent calls Bash**

```bash
time bash $TMPDIR/ep.sh all entries/gramann-2021 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-gramann-2021 in executed/gramann-2021/.venv/share/jupyter/kernels/registry-gramann-2021
0 error(s)
pass  behaviour.ipynb  (54 s)
pass  eeg.ipynb  (2142 s)

real	36m57.326s
user	117m37.564s
sys	3m48.432s
Fri Jan  1 17:49:21 UTC 2027
```

**Agent**

Both notebooks pass in the clean environment: `behaviour.ipynb` took 54 s and `eeg.ipynb` 36 min. Now I'll read the EEG numbers.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; cp executed/gramann-2021/eeg.ipynb $TMPDIR/run1_eeg.ipynb; python $TMPDIR/show.py $TMPDIR/run1_eeg.ipynb $TMPDIR/png_1 > $TMPDIR/r1.out; grep -n "^-----" $TMPDIR/r1.out | head -60; sed -n 1,110p $TMPDIR/r1.out | cut -c1-420
```

```
1:----- 1 []
3:----- 3 ['sanity']
86:----- 6 []
88:----- 8 ['claim:fig1e-rsc-cluster']
106:----- 11 ['claim:fig1e-parietal-occipital-clusters']
136:----- 14 ['claim:fig1e-eye-neck-clusters']
166:----- 17 []
195:----- 19 []
197:----- 21 ['claim:fig2-neck-amplitude-velocity']
223:----- 24 ['claim:supp-rsa-neck']
232:----- 27 ['claim:fig2-eye-amplitude-velocity']
263:----- 30 ['claim:supp-rsa-eye']
272:----- 33 ['claim:fig2-brain-amplitude-falls']
291:----- 36 ['claim:fig2-joyr-broad-distance']
319:----- 39 ['claim:fig2-physr-narrow-distance']
341:----- 42 ['claim:fig2-occipital-physr-none']
350:----- 45 ['claim:supp-rsa-rsc']
359:----- 48 ['claim:supp-rsa-parietal']
368:----- 51 ['claim:supp-rsa-occipital']
377:----- 54 []
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/claim:fig2-neck/{f=1} /claim:fig3-neck/{f=0} f' $TMPDIR/r1.out | cut -c1-400
```

```
----- 21 ['claim:fig2-neck-amplitude-velocity']
neck: Spearman rho between velocity bin and amplitude
       4-6.5  7-9.5  10-12.5  13-15.5  16-18.5  19-21.5  22-24.5  25-27.5  28-30.5
physR   0.70  -0.04    -0.43     0.81     0.99     0.78     0.95     0.81     0.83
joyR   -0.08  -0.85    -0.95    -0.98    -0.88    -0.52    -0.81    -0.13    -0.72
   bands that rise, physR and joyR, by seed: [(7, 0), (8, 2), (9, 0), (7, 0), (9, 0)]
neck physR seed +0: graded bands ['13-15.5', '19-21.5', '22-24.5', '25-27.5', '28-30.5']
         4-6.5  7-9.5  10-12.5  13-15.5  16-18.5  19-21.5  22-24.5  25-27.5  28-30.5
rho      -0.58  -0.64    -0.66     0.82    -0.09     0.45     0.22     0.35     0.58
sig_pct   4.16   1.91     4.72     0.56     0.11     7.75     2.36     2.13     8.20
neck physR seed +1000: graded bands ['7-9.5', '13-15.5', '16-18.5', '19-21.5']
neck physR seed +2000: graded bands ['4-6.5', '13-15.5', '16-18.5', '19-21.5', '25-27.5']
neck physR seed +3000: graded bands ['13-15.5', '19-21.5', '22-24.5', '25-27.5', '28-30.5']
neck physR seed +4000: graded bands ['13-15.5', '19-21.5', '22-24.5', '28-30.5']
neck joyR seed +0: graded bands ['7-9.5', '13-15.5', '22-24.5', '25-27.5', '28-30.5']
         4-6.5  7-9.5  10-12.5  13-15.5  16-18.5  19-21.5  22-24.5  25-27.5  28-30.5
rho      -0.02   0.82    -0.43     0.09    -0.18    -0.08     0.59     0.14     0.67
sig_pct   1.35  15.62     2.13     0.11     3.71     0.34     7.53     1.80     4.27
neck joyR seed +1000: graded bands ['10-12.5', '28-30.5']
neck joyR seed +2000: graded bands []
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/claim:fig3-neck/{f=1} f' $TMPDIR/r1.out
```

```
----- 56 ['claim:fig3-neck-ersp']
neck joyR, smallest FDR-corrected p of any bin, by seed: [0.0175, 0.0869, 0.0112, 0.0274, 0.0689]
   4-7 Hz, outward rotation: -0.35 (0/0); -0.24 (0/0); -0.53 (0/0); -0.35 (0/0); -0.22 (0/0)  | variants pre200 -0.37 (0/0); shift -0.32 (0/0); base_ersp -0.39 (0/0); avg_bp -0.45 (0/0); boot -0.35 (0/0); fdr05 -0.35 (5/0)
   8-12 Hz, outward rotation: -0.08 (0/0); +0.12 (0/0); -0.47 (0/0); -0.08 (0/0); +0.05 (0/0)  | variants pre200 -0.04 (0/0); shift -0.28 (0/0); base_ersp -0.05 (0/0); avg_bp -0.28 (0/0); boot -0.08 (0/0); fdr05 -0.08 (6/0)
   13-60 Hz, outward rotation: +0.14 (0/0); +0.27 (0/0); -0.52 (0/0); +0.14 (0/0); +0.20 (0/0)  | variants pre200 +0.17 (0/0); shift +0.09 (0/0); base_ersp +0.15 (0/0); avg_bp -0.03 (0/0); boot +0.14 (0/0); fdr05 +0.14 (0/0)
neck physR, smallest FDR-corrected p of any bin, by seed: [0.1176, 0.4998, 0.0192, 0.1138, 0.1304]
   3-10 Hz, outward rotation: +0.58 (0/0); +0.55 (0/0); +1.00 (0/0); +0.58 (0/0); +0.57 (0/0)  | variants pre200 +0.59 (0/0); shift +0.59 (0/0); base_ersp +0.51 (0/0); avg_bp +0.47 (0/0); boot +0.58 (0/0); fdr05 +0.58 (0/0)
   10-60 Hz, outward rotation: +0.20 (0/0); +0.12 (0/0); +0.45 (0/0); +0.20 (0/0); +0.20 (0/0)  | variants pre200 +0.16 (0/0); shift +0.35 (0/0); base_ersp +0.16 (0/0); avg_bp +0.09 (0/0); boot +0.20 (0/0); fdr05 +0.20 (0/0)
outcome by the criterion, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
outcome by variant, main seed: {'pre200': 'not_reproduced', 'shift': 'not_reproduced', 'base_ersp': 'not_reproduced', 'avg_bp': 'not_reproduced', 'boot': 'not_reproduced', 'alpha_b': 'not_reproduced', 'fdr05': 'not_reproduced'}
[png]
----- 59 ['claim:fig3-eye-ersp']
eye joyR, smallest FDR-corrected p of any bin, by seed: [0.0263, 0.0232, 0.0256, 0.0194, 0.0363]
   4-7 Hz, outward rotation: -0.46 (0/0); -0.63 (0/0); -0.31 (0/0); -0.70 (0/0); -0.32 (0/0)  | variants pre200 -0.42 (0/0); shift +0.37 (0
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
s=s.replace('''def _eeg_job(a):
    r = eeg_subject(a)
''','''def _eeg_job(a):
    fd = os.open(os.devnull, os.O_WRONLY)        # onnxruntime prints a hardware notice from C++; errors still
    os.dup2(fd, 2)                               # reach the notebook as exceptions through the pool
    r = eeg_subject(a)
''')
s=s.replace("import numba\n",'warnings.filterwarnings("ignore", message="IProgress not found")\n\nimport numba\n',1)
open(p,"w").write(s)
E
cat > $TMPDIR/det.py <<'E'
import sys,os,hashlib; sys.path.insert(0,os.path.join(os.getcwd(),"entries/gramann-2021")); import spotrot as sr, numpy as np, pandas as pd
from multiprocessing import Pool
def go(a):
    k,x=a; junk=[np.zeros(1000*k+17) for _ in range(50*k)]; r=sr._eeg_job(x); h=lambda v: hashlib.md5(np.ascontiguousarray(v).tobytes()).hexdigest()[:8]; return x[0],k,h(r["A"]),h(r["pos"]),h(r["act"]),h(r["ersp"]),h(r["lab"]),r["log"]["it1"],r["log"]["it2"]
if __name__=="__main__":
    import pickle; B,M=pickle.load(open(os.environ["TMPDIR"]+"/beh.pkl","rb")); del M; d,mon,moff=sr.eeg_trials(B); H=sr.head_model(); print(mon,moff)
    with Pool(4,maxtasksperchild=1) as p:
        for r in p.imap_unordered(go,[(k,(s,d[d.s==s],H,mon,moff,(.7,.4))) for s in (9,17) for k in (0,3)]): print(r,flush=True)
E
. $TMPDIR/v/bin/activate; time python $TMPDIR/det.py; date -u
```

```
0.8485083075088626 4.712377064415997
(17, 0, '75f334a4', '04d04e97', 'cee8925a', 'c9be4b3e', 'c629a3bf', 53, 11)
(17, 3, '75f334a4', '04d04e97', 'cee8925a', 'c9be4b3e', 'c629a3bf', 53, 11)
(9, 3, '191bff93', '02470361', '0c260b21', '8600b96d', 'b4a84f59', 46, 39)
(9, 0, '191bff93', '02470361', '0c260b21', '8600b96d', 'b4a84f59', 46, 39)

real	5m17.625s
user	15m22.821s
sys	0m22.761s
Fri Jan  1 17:55:04 UTC 2027
```

**Agent**

The decomposition repeats exactly, so the numbers from this run will hold. Next, the remaining cluster lines and the plots.

**Agent calls Bash**

```bash
sed -n 106,196p $TMPDIR/r1.out | cut -c1-330; . $TMPDIR/v/bin/activate; python $TMPDIR/mont.py $TMPDIR/png_1 $TMPDIR/m5.png 0 9 3; python $TMPDIR/mont.py $TMPDIR/png_1 $TMPDIR/m6.png 14 26 4
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m6.png"
}
```

```
----- 11 ['claim:fig1e-parietal-occipital-clusters']
seed +0 parietal : participants 14, components 26, ratio 1.86, RV 29.8%; centroid 70, -50, -10, 43.39 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
seed +0 occipital: participants 15, components 28, ratio 1.87, RV 27.3%; centroid 12, -100, 4, 24.67 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
   -> not_reproduced
seed +1000 parietal : participants 16, components 21, ratio 1.31, RV 16.5%; centroid 59, -67, 30, 17.15 from the legend's; counts, ratio, RV within tolerance: [False, True, False]
seed +1000 occipital: participants 14, components 23, ratio 1.64, RV 10.0%; centroid 19, -73, 39, 22.66 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
   -> not_reproduced
seed +2000 parietal : participants 16, components 32, ratio 2.00, RV 23.9%; centroid 54, -71, 16, 14.58 from the legend's; counts, ratio, RV within tolerance: [False, False, False]
seed +2000 occipital: participants 16, components 30, ratio 1.88, RV 11.1%; centroid 15, -76, 43, 24.09 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
   -> not_reproduced
seed +3000 parietal : participants 14, components 20, ratio 1.43, RV 12.9%; centroid 14, -81, 37, 37.40 from the legend's; counts, ratio, RV within tolerance: [True, True, True]
seed +3000 occipital: participants 14, components 20, ratio 1.43, RV 12.9%; centroid 14, -81, 37, 17.25 from the legend's; counts, ratio, RV within tolerance: [True, True, False]
   -> not_reproduced
seed +4000 parietal : participants 15, components 24, ratio 1.60, RV 18.1%; centroid 53, -70, 32, 13.96 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
seed +4000 occipital: participants 15, components 27, ratio 1.80, RV 10.6%; centroid 9, -77, 44, 24.49 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
   -> not_reproduced
parietal: clusters nearest to the legend's centroi
[... 74 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
import os,re
T=os.environ["TMPDIR"]; p=T+"/nb/e.txt"; t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b)
rep('''def outcomes_ersp(c):
    o = [sr.judge_ersp(c, e_of(c, k), PRE, OUT, T_) for k in range(5)]
''','''def untestable(c, k):
    """Clusters with too few participants for the sign-flip test to reach p < 0.01 at all: n participants have 2^n
    sign patterns, so the smallest two-sided p is 2 / 2^n, and n has to be 8 or more."""
    return [n for n in NEED[c] if 2 / 2 ** len(CHAIN[k, n]) >= .01]


def decided(c, k):
    """The outcome by the criterion, or "blocked" when a cluster cannot be tested and the outcome depends on it: the
    criterion is applied with none and with all of that cluster's bins taken as significant."""
    small, o = untestable(c, k), set()
    for full in (False, True):
        e = {n: ({x: (v[0], np.full(v[1].shape, full)) for x, v in m.items() if x in ("physR", "joyR", "diff")} if n in small else m) for n, m in e_of(c, k).items()}
        o.add(sr.judge_ersp(c, e, PRE, OUT, T_))
    return o.pop() if len(o) == 1 else "blocked"


def outcomes_ersp(c):
    o = [decided(c, k) for k in range(5)]
    for n in NEED[c]:
        m = [len(CHAIN[k, n]) for k in range(5)]
        print(f"{n}: participants by seed {m}; smallest p the test can reach {[round(max(2 / 2 ** x, 1 / 2001), 4) for x in m]}")
''')
rep('''For each of the five clustering solutions the whole chain is run''','''The permutation test of Figure 3 flips the sign of each participant's map. With n participants there are 2^n patterns, so with fewer than 8 no bin can reach p < 0.01, whatever the data. A claim of Figure 3 whose outcome depends on such a cluster cannot be tested and is marked blocked. This check was added after a first full run, which showed that the occipital cluster of the main seed keeps 6 participants.

For each of the five clustering solutions the whole chain is run''')
A="Assumed: the substituted decomposition"
RES={
"fig2-neck-amplitude-velocity":f"**Result: partially reproduced.** In physR the amplitude rises with velocity in 7 of 9 bands, among them 4-6.5 Hz and all five from 13 to 27.5 Hz, and falls in all bands in joyR. The distance is graded in four of those five bands in physR, as in the paper, but it is also graded in five bands in joyR, which the paper excludes. The outcome depends on the seed: with one of the four check seeds no joyR band is graded and the claim is reproduced. {A} and the cluster rule.",
"supp-rsa-neck":f"**Result: not reproduced.** The percentages are 3.5, 4.1 and 19.9 against the paper's 39, 0 and 30, and their order differs. All five seeds agree on the outcome, although physR ranges from 3.3% to 21.7% between them. {A} and the cluster rule.",
"fig2-eye-amplitude-velocity":f"**Result: reproduced.** Theta amplitude falls with velocity in each condition, and the 4-6.5 Hz distances are graded in both. The outcome depends on the seed: with three of the four check seeds theta is not graded in physR, which makes the claim partially reproduced. The fall is not restricted to theta, since 7-9.5 Hz and, in physR, further bands fall too. {A}.",
"supp-rsa-eye":f"**Result: partially reproduced.** The percentages are 19.9, 21.4 and 23.6 against 20, 35 and 40. The order is the paper's and the physR value is within tolerance, the other two are too low. The differences are small, and with two of the four check seeds the order changes and the claim is not reproduced. {A}.",
"fig2-brain-amplitude-falls":f"**Result: partially reproduced.** Amplitudes fall with velocity in all nine bands in five of the six combinations. The sixth, occipital in physR, shows rising amplitudes. That cluster keeps 6 participants in the main solution and lies 24.7 units from the paper's centroid. With all four check seeds the occipital cluster has 14 or more participants and amplitudes fall in all six combinations, which makes the claim reproduced. {A} and the cluster rule.",
"fig2-joyr-broad-distance":f"**Result: partially reproduced.** In joyR the distance is graded in alpha in all three clusters and in beta in RSC and occipital cortex. Theta is graded in the parietal and occipital clusters and not in RSC. All five seeds agree. {A} and the cluster rule.",
"fig2-physr-narrow-distance":f"**Result: partially reproduced.** In RSC the band with the most significant fields in physR is 7-9.5 Hz and it is graded, as the paper says, in every seed. In parietal cortex the band is 10-12.5 Hz in the main solution but it is not graded. Theta (4-6.5 Hz), which the Discussion names for RSC, is graded with fewer significant fields. {A} and the cluster rule.",
"fig2-occipital-physr-none":f"**Result: not reproduced.** In physR 2.75% of the occipital fields exceed the noise estimate, above the 0.5% of the criterion. The share is small in every seed (0.22% to 2.75%), and with two of the four check seeds it is below 0.5% and the claim is reproduced. In the main solution the cluster keeps 6 participants. {A} and the cluster rule.",
"supp-rsa-rsc":f"**Result: partially reproduced.** The percentages are 2.7, 12.2 and 20.7 against 7, 14 and 15. The order is the paper's in every seed; joyR is close, physR is lower and the comparison between conditions higher. {A}.",
"supp-rsa-parietal":f"**Result: partially reproduced.** The percentages are 0.7, 11.3 and 18.8 against 5, 16 and 33. The order is the paper's in every seed, all three are too low in the main solution, where the cluster keeps 9 participants. {A} and the cluster rule.",
"supp-rsa-occipital":f"**Result: not reproduced.** The percentages are 2.7, 1.5 and 11.7 against 0, 22 and 44, with physR above joyR. In the main solution the cluster keeps 6 participants. With all four check seeds, where it has 14 or more, the order is the paper's and the claim is partially reproduced. {A} and the cluster rule.",
"fig3-neck-ersp":f"**Result: not reproduced.** No bin is significant at FDR 0.01 in either condition, in any seed or variant. The means go the paper's way at low frequencies (joyR negative in theta, physR positive in 3 to 10 Hz), not above 13 Hz in joyR. {A} and the cluster rule.",
"fig3-eye-ersp":f"**Result: not reproduced.** joyR has negative means in all three bands without a significant bin. physR has a strong increase in theta and alpha (+1.50 and +1.05 dB), whose alpha bins are significant in two of the check seeds and at FDR 0.05, and no significant bin from 22 to 30.5 Hz in any seed. All seeds and variants give the same outcome. {A}.",
"fig3-rsc-difference":f"**Result: not reproduced.** Power from 8 to 30 Hz is 0.99 dB higher in physR than in joyR, and the difference is negligible in theta and small above 30 Hz. The alpha and beta part goes the paper's way, but no bin passes FDR 0.01 in any seed or variant (smallest corrected p 0.023 in the main seed). At FDR 0.05, 23% of the bins from 8 to 30 Hz are significant, which would make the claim partially reproduced. {A}.",
"fig3-parietal-occipital-difference":"**Result: blocked.** The occipital cluster of the main solution keeps 6 participants, too few for the test to reach p < 0.01, and the parietal cluster (9 participants) has no significant bin, so the outcome depends on the part that cannot be tested. In both clusters physR has more power from 8 to 30 Hz (by 0.96 and 0.99 dB), the paper's direction. With the check seeds the occipital difference is significant in three of four, which gives a partially reproduced claim, and the parietal difference in none.",
"fig3-rsc-physr-synchronization":f"**Result: not reproduced.** In physR RSC power rises in theta (+0.20 dB) and from 8 to 30 Hz (+0.68 dB), most in alpha, as the paper says, but no bin is significant at FDR 0.01 or 0.05 in the main seed, nor at 0.01 in the others. {A}.",
"fig3-parietal-joyr":f"**Result: not reproduced.** The means follow the paper's sequence (theta +0.90 dB before movement onset, then slight decreases in 3 to 9 and 13 to 30 Hz), but no bin is significant in any seed or variant. The main cluster keeps 9 participants, with which the test has little power; the clusters of two check seeds have 14 and give the same outcome. {A} and the cluster rule.",
"fig3-parietal-physr":f"**Result: not reproduced.** Theta and alpha rise before movement onset and alpha and beta during the rotation (+1.00 and +0.55 dB), the paper's pattern, but no bin is significant in any seed or variant. The main cluster keeps 9 participants; the clusters of two check seeds have 14 and give the same outcome. {A} and the cluster rule.",
"fig3-occipital-joyr":"**Result: blocked.** The occipital cluster of the main solution keeps 6 participants, too few for the test to reach p < 0.01. The means are negative in all bands during the rotation. With the check seeds, where the cluster has 14 or more participants, the claim is reproduced in two, partially reproduced in one and not reproduced in one.",
"fig3-occipital-physr":"**Result: blocked.** The occipital cluster of the main solution keeps 6 participants, too few for the test to reach p < 0.01. With the four check seeds, where it has 14 or more, no bin is significant and the claim is not reproduced; the mean in theta in the middle of the rotation is negative there (-0.31 to -0.40 dB), as the paper says.",
"fig3-alpha-desync-joyr":f"**Result: not reproduced.** Alpha falls in RSC (-0.31 dB) and in the occipital cluster (-0.63 dB) and not in the parietal one (0.00 dB), and no parietal bin is significant in any seed, which settles the outcome. With the check seeds the occipital decrease is strong and significant (-1.46 to -1.78 dB) and RSC has a smaller one than occipital cortex, as the paper says, without significant bins. {A} and the cluster rule.",
"fig3-no-alpha-desync-physr":"**Result: blocked.** No cluster has a significant negative alpha bin in physR, and the mean alpha change is positive in all three (+0.92, +1.00 and +0.26 dB). But the occipital cluster of the main solution keeps 6 participants, with which no bin could have been significant, so its part of the absence is not tested. With the four check seeds, where every cluster has 11 or more participants, the claim is reproduced.",
}
for k,v in RES.items(): rep("RES:"+k+"\n",v+"\n")
assert "RES:" not in t
rep("RSC_RESULT\n",f"**Result: partially reproduced.** The best solution has an RSC cluster with 15 participants and 1.13 components per participant, the paper's values, and a centroid at 2, -30, 15, 14.1 units from the paper's. The residual variance (6.4%) is lower than the paper's, and the spread (489, or 750 about the ROI) and the distance to the ROI (16.1) are larger. With one of the four check seeds the centroid is 18.7 units away and the claim is not reproduced. {A}.\n")
rep("PO_RESULT\n",f"**Result: not reproduced.** In the main solution the nearest clusters with 14 or more participants lie 43.4 units (parietal) and 24.7 units (occipital) from the paper's centroids. With the check seeds a parietal cluster is near enough in three of four, and the occipital one in none. All five seeds give the same outcome. {A}.\n")
rep("EN_RESULT\n",f"**Result: not reproduced.** An eye cluster with 14 participants is 7.5 units from the paper's centroid. The qualifying neck cluster is 22.3 units away, more than the 17.2 allowed; a cluster with 13 participants, one short of the rule, is 17.17 units away. With one of the four check seeds both are near enough and the claim is partially reproduced. {A}.\n")
OUT={"fig1e-rsc-cluster":"partially reproduced, seed-sensitive","fig1e-parietal-occipital-clusters":"not reproduced","fig1e-eye-neck-clusters":"not reproduced, seed-sensitive"}
SENS={"fig2-neck-amplitude-velocity","fig2-eye-amplitude-velocity","supp-rsa-eye","fig2-brain-amplitude-falls","fig2-occipital-physr-none","supp-rsa-occipital"}
for k,v in RES.items():
    o=re.match(r"\*\*Result: (.*?)\.\*\*",v)[1]; OUT[k]=("blocked, `other` (too few participants in the cluster)" if o=="blocked" else o)+(", seed-sensitive" if k in SENS else "")
S="| Claim | Outcome |\n|---|---|\n"+"".join(f"| `{k}` | {v} |\n" for k,v in OUT.items())+'''
"Seed-sensitive" means that the five seeds do not all give the same outcome. All outcomes here are assumed in the protocol's sense, since they rest on the substituted decomposition.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**What the results say together.** A cluster near RSC with the paper's number of participants is found, and its amplitudes fall with velocity, more strongly told apart in joyR than in physR, as in the paper. The spectral changes have the paper's direction in RSC (alpha and beta up in physR, down in joyR), but are not significant at the paper's threshold. The other clusters move with the seed, and the claims on them with it. While the notebook was prepared, a version of the code that differed only in the rounding of one interpolation step gave other clusters as well (not run here). The clusters therefore depend on small details of the decomposition, and the claims that need them cannot be settled without the authors' own decomposition.

**Differences from the paper.** Automatic rejection of channels and time windows; extended infomax in place of AMICA; 250 Hz; dipoles that may leave the brain, with a bound near the head; 1,000 and not 10,000 clusterings for the four check seeds; other clusters picked by a rule; the reading of the ICLabel threshold.

**The dataset.** It holds raw EEG only. The cleaned data, the lists of rejected channels and segments and the decomposition are not deposited, and the claims on EEG rest on them. The other findings are in `behaviour.ipynb`.'''
rep("SUMMARY\n",S+"\n")
open(p,"w").write(t)
E
python3 $TMPDIR/ed2.py && . $TMPDIR/v/bin/activate && python $TMPDIR/nb/build.py $TMPDIR/nb/b.txt entries/gramann-2021/behaviour.ipynb && python $TMPDIR/nb/build.py $TMPDIR/nb/e.txt entries/gramann-2021/eeg.ipynb
grep -n "—\|rather\| – " $TMPDIR/nb/*.txt entries/gramann-2021/spotrot.py | head
cat > $TMPDIR/dt.py <<'E'
# test the new functions of the eeg notebook on synthetic masks
import re,os,sys; sys.path.insert(0,"entries/gramann-2021"); import spotrot as sr, numpy as np
t=open(os.environ["TMPDIR"]+"/nb/e.txt").read(); i=t.index("def untestable"); j=t.index("    print(\"outcome by the criterion, seeds",i); rng=np.random.default_rng(0)
NEED={"fig3-no-alpha-desync-physr":["rsc","parietal","occipital"],"fig3-alpha-desync-joyr":["rsc","parietal","occipital"],"fig3-occipital-joyr":["occipital"]}
T_=np.linspace(0,4.7,100); PRE,OUT=T_<=.85,T_>=.85; CHAIN={(k,n):[0]*(6 if (k==0 and n=="occipital") else 14) for k in range(5) for n in sr.LEGEND}
def e_of(c,k=0): return {n:{x:(rng.normal(.0,1,(len(sr.FREQS),100))-(.0 if n=="occipital" else -.5),np.zeros((len(sr.FREQS),100),bool)) for x in("physR","joyR","diff")}|{"p_physR":0} for n in NEED[c]}
exec(t[i:j]+"    return o\n")
for c in NEED: print(c,outcomes_ersp(c))
E
python $TMPDIR/dt.py; date -u
```

```
rsc: participants by seed [14, 14, 14, 14, 14]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
parietal: participants by seed [14, 14, 14, 14, 14]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
occipital: participants by seed [6, 14, 14, 14, 14]; smallest p the test can reach [0.0312, 0.0005, 0.0005, 0.0005, 0.0005]
fig3-no-alpha-desync-physr ['blocked', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
rsc: participants by seed [14, 14, 14, 14, 14]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
parietal: participants by seed [14, 14, 14, 14, 14]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
occipital: participants by seed [6, 14, 14, 14, 14]; smallest p the test can reach [0.0312, 0.0005, 0.0005, 0.0005, 0.0005]
fig3-alpha-desync-joyr ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
occipital: participants by seed [6, 14, 14, 14, 14]; smallest p the test can reach [0.0312, 0.0005, 0.0005, 0.0005, 0.0005]
fig3-occipital-joyr ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
Fri Jan  1 17:56:28 UTC 2027
```

**Agent**

The blocking check works on synthetic masks. I'll write the README before the final run, because any later edit to the entry would void that run.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed3.py <<'E'
import os; p=os.environ["TMPDIR"]+"/nb/e.txt"; t=open(p).read()
a="and its amplitudes fall with velocity, more strongly told apart in joyR than in physR, as in the paper."; assert a in t
t=t.replace(a,"its amplitudes fall with velocity, and its velocity bins are told apart better in joyR than in physR, as in the paper.")
open(p,"w").write(t)
E
python3 $TMPDIR/ed3.py; . $TMPDIR/v/bin/activate; python $TMPDIR/nb/build.py $TMPDIR/nb/e.txt entries/gramann-2021/eeg.ipynb; sed -i 's/runtime_minutes: 35/runtime_minutes: 36/' entries/gramann-2021/entry.yaml
cat > entries/gramann-2021/README.md <<'E'
# Gramann, Hohlefeld, Gehrke & Klug (2021) on OpenNeuro ds004460

Tests the findings of [Gramann et al. (2021)](https://doi.org/10.1038/s41598-021-97749-8) on
[ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0. Participants turned
their whole body in virtual reality (physR) or a joystick-controlled view (joyR) after a moving sphere, and
turned back to the heading they started from, while EEG and motion were recorded.

| Claims | Outcome |
|---|---|
| Heading error, absolute (`fig1d-`, 7 claims) | all reproduced |
| Heading error, signed (`supp-relative-`, 5 claims) | 4 reproduced; the change of sign at about 110 degrees partially reproduced |
| Reaction time (`supp-reaction-time`, `supp-reaction-time-no-direction`) | reproduced |
| Duration of the rotation and its velocity bins (`supp-velocity-bins`) | not reproduced; the durations match, the bins do not |
| Presence and simulator sickness (`supp-presence`, `supp-sickness-increase`, `supp-sickness-same`) | blocked, data missing |
| Source clusters (`fig1e-`, 3 claims) | RSC partially reproduced; the two claims on the other clusters not reproduced |
| Amplitude and velocity (`fig2-`, 6 claims) | eye reproduced; neck, brain amplitudes, joyR and physR distances partially reproduced; no modulation in occipital cortex not reproduced |
| Percentages of significant RSA fields (`supp-rsa-`, 5 claims) | eye, RSC, parietal partially reproduced; neck and occipital not reproduced |
| Spectral perturbations (`fig3-`, 11 claims) | 7 not reproduced, 4 blocked because the occipital cluster keeps too few participants for the test |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The behavioural results match the paper closely. The EEG claims rest on a source decomposition and on
segments and channels rejected by hand, none of which are in the dataset. The attempt makes its own
decomposition from the raw EEG, by automatic steps, and its clusters change with small details and with the
random seed. Nine of the outcomes on EEG differ between seeds. The attempt record, with the reasons and the
differences from the paper's method, is [`attempts/gramann-2021-01.yaml`](../../attempts/gramann-2021-01.yaml).

- `behaviour.ipynb`: checks of the dataset, its problems, heading errors, reaction times and movement
  velocity. It takes about a minute.
- `eeg.ipynb`: decomposition of the EEG, clustering, velocity-related amplitudes with RSA, and event-related
  spectral perturbations. It takes about 36 minutes, most of it streaming and decomposing the EEG.
- `spotrot.py`: loading of trials, motion and EEG, and the measures. Its docstrings say where each
  parameter comes from. Other notebooks on this dataset can import it.

Checks made: counts of participants, trials, angles and channels; that no EEG recording is stored twice; that
the motion files share the clock of the events, by the yaw logged at the markers (not possible in sub-01 and
sub-02); the rates and gaps of the motion files; the units of the motion files; electrodes against channels.
E
bash $TMPDIR/ep.sh check entries/gramann-2021 | tail -4; time bash $TMPDIR/ep.sh all entries/gramann-2021 2>&1 | tail -5; date -u
```

```
0 error(s)
Installed kernelspec registry-gramann-2021 in executed/gramann-2021/.venv/share/jupyter/kernels/registry-gramann-2021
0 error(s)
pass  behaviour.ipynb  (55 s)
pass  eeg.ipynb  (2122 s)

real	36m39.362s
user	117m52.728s
sys	3m24.373s
Fri Jan  1 18:33:46 UTC 2027
```

**Agent**

Both notebooks pass again. Now I'll compare this run's numbers with the previous run, and check whether editing the README would void the run stamp.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python $TMPDIR/show.py executed/gramann-2021/eeg.ipynb $TMPDIR/png_2 > $TMPDIR/r2.out; python $TMPDIR/show.py executed/gramann-2021/behaviour.ipynb $TMPDIR/png_b2 > $TMPDIR/b2.out; diff <(grep -v "min so far\|onnx\|tqdm\|run time" $TMPDIR/r1.out) <(grep -v "min so far\|onnx\|tqdm\|run time" $TMPDIR/r2.out); echo; diff $TMPDIR/b.out $TMPDIR/b2.out | head; sed -n '/^def entry_hash/,/^def reus/p' tools/entry.py; grep -n "critical\|finding" tools/entry.py | head -30
```

**Agent calls Bash**

```bash
sed -n '/^findings:/,/^verif/p' attempts/fouke-2025-01.yaml | grep -n "output\|notebook\|severity" | head; python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s["properties"]["findings"])[:3500]); print(json.dumps(s["properties"]["inputs"])[:900])
E
```

```
2c2
< 5320 test trials of 19 participants; warp targets: movement onset 0.849 s, offset 4.712 s after the sphere (20 s)
---
> 5320 test trials of 19 participants; warp targets: movement onset 0.849 s, offset 4.712 s after the sphere (19 s)
325a326
> neck: participants by seed [13, 11, 15, 13, 12]; smallest p the test can reach [0.0005, 0.001, 0.0005, 0.0005, 0.0005]
338a340
> eye: participants by seed [14, 14, 15, 14, 12]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
346a349
> rsc: participants by seed [14, 15, 15, 15, 14]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
359c362,364
< outcome by the criterion, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
---
> parietal: participants by seed [9, 14, 11, 11, 14]; smallest p the test can reach [0.0039, 0.0005, 0.001, 0.001, 0.0005]
> occipital: participants by seed [6, 14, 16, 14, 15]; smallest p the test can reach [0.0312, 0.0005, 0.0005, 0.0005, 0.0005]
> outcome by the criterion, seeds +0, +1000, ... +4000: ['blocked', 'not_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
368a374
> rsc: participants by seed [14, 15, 15, 15, 14]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
377a384
> parietal: participants by seed [9, 14, 11, 11, 14]; smallest p the test can reach [0.0039, 0.0005, 0.001, 0.001, 0.0005]
[... 73 more lines not kept]
```

```
6:    notebooks only. Nine of the paper's main findings cannot be tested.
9:    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
12:  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident f
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ dataset(id:\"ds004460\"){ snapshots { tag created } latestSnapshot { tag } } }"}'; echo; cat papers/datasets/gramann-2021.yaml 2>/dev/null; grep -n "1\.0\|newest\|latest" $TMPDIR/nb/*.txt | head; . $TMPDIR/v/bin/activate; python $TMPDIR/mont.py $TMPDIR/png_2 $TMPDIR/m7.png 9 14 2
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m7.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed4.py <<'E'
import os; T=os.environ["TMPDIR"]
def ed(p,R):
    t=open(p).read()
    for a,b in R: assert a in t,a; t=t.replace(a,b)
    open(p,"w").write(t)
ed(T+"/nb/b.txt",[("1.1.0 is the version the claims file and the task name, and it is a published snapshot, so its files are fixed.","1.1.0 (2024-02-08) is the newest published snapshot, the other being 1.0.0 (2023-02-02), and both are later than the paper. Its files are fixed.")])
ed(T+"/nb/e.txt",[("the published version that the claims file names; the paper cites none.","the newest published snapshot; the paper cites none."),
('''    fig, ax = plt.subplots(figsize=(4.6, 3))
    for i in range(3):''','''    print("   test II, paired, by seed:", "; ".join(f"+{1000 * k} {np.round(x, 1)}" for k, x in enumerate(v)))
    fig, ax = plt.subplots(figsize=(4.6, 3))
    for i in range(3):''')])
ed("entries/gramann-2021/README.md",[("Nine of the outcomes on EEG differ between seeds.","Eight of the tested EEG outcomes differ between seeds.")])
E
python3 $TMPDIR/ed4.py; . $TMPDIR/v/bin/activate; for x in "b behaviour" "e eeg"; do set -- $x; python $TMPDIR/nb/build.py $TMPDIR/nb/$1.txt entries/gramann-2021/$2.ipynb; done; bash $TMPDIR/ep.sh check entries/gramann-2021 | tail -3; ls -a entries/gramann-2021; git status --short; date -u
```

```
0 error(s)
.
..
README.md
__pycache__
behaviour.ipynb
eeg.ipynb
entry.yaml
requirements.in
requirements.lock.txt
spotrot.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
N1,N2="behaviour.ipynb","eeg.ipynb"
R,P,N,B="reproduced","partially_reproduced","not_reproduced","blocked"
SUB="Source decomposition substituted (M4, reading b). The dataset holds raw EEG only, so channels (Methods, ICA, by hand) and segments were rejected by automatic rules, AMICA was replaced by extended infomax on 250 Hz data, and dipoles used DIPFIT's head model with one dipole per component. Assumed to stand for the authors' decomposition because the steps, their order and the clustering follow the Methods."
PICK="Assumed cluster rule. Where the cluster with at least 14 participants nearest to the paper's centroid is more than 17.2 units away, the nearest with at least 10 participants is analysed, since the other is a different source. The paper does not say how clusters other than RSC were picked."
ICL="Assumed reading of \"brain\" and \"other\", threshold 0.7 (Methods, Cluster cleaning with IClabel). Components that ICLabel gives an artefact class with more than 0.7 are left out of the brain clusters."
CHK="The four check seeds use 1,000 clusterings each and the claim's seed 10,000, for run time. They cover the clustering and the permutation tests together."
WR="Assumed that heading errors are taken modulo 360 degrees, because two orientations cannot differ by more than 180. The paper does not say how full extra turns were treated (Methods, Absolute heading error). 9 physR and 17 joyR trials exceed 180 degrees."
RD="Every reading of M2 was run (start yaw at the button press or over 200 ms, outliers on absolute or signed errors), with errors wrapped and unwrapped."
O=[]
def o(c,out,notes,nb=N1,dev=(),meas=None,assumed=False,sens=False,by=None,tag=None):
    d=dict(claim=c,outcome=out)
    if by: d["blocked_by"]=by
    if nb: d["notebook"],d["output"]=nb,tag or "claim:"+c
    if meas is not None: d["measured"]=meas
    d["notes"]=notes
    if dev: d["deviations"]=list(dev)
    if assumed: d["assumed"]=True
    if sens: d["seed_sensitive"]=True
    O.append(d)
o("fig1d-physr-smaller-error",R,"Mean absolute error 8.87 degrees in physR and 18.90 in joyR, smaller in physR in all 19 participants. F(1,18) = 30.41, p = 3.1e-05, partial eta squared 0.63 (paper 33.78, 0.65). Over the eight readings F is 25.9 to 32.5.",dev=[RD])
o("fig1d-eccentricity-effect",R,"Means over both conditions 10.52, 13.49 and 17.63 degrees at 45, 90 and 135. F(1.27,22.89) = 26.43, p = 1.1e-05, partial eta squared 0.59 (paper F(1.28,23.11) = 26.59, 0.6). Over the eight readings F is 21.6 to 26.4.",dev=[RD])
o("fig1d-interaction",R,"F(2,36) = 4.77, p = 0.015, partial eta squared 0.21 (paper F(1.78,31.97) = 5.75, p = 0.009). p is 0.012 to 0.034 over the eight readings.",dev=[RD,"Mauchly's test is not significant here, so no Greenhouse-Geisser correction applies, where the paper has one."])
o("fig1d-error-by-eccentricity",R,"All six means are within tolerance in every reading, for both ways of averaging directions. The three Wilcoxon tests have p = 7.6e-06 or less in the main reading, below 0.05/9. SDs are 2.75, 2.17 and 4.61 in physR and 8.81, 10.14 and 7.00 in joyR, close to the paper's.",meas=[6.68,14.36,7.73,19.26,12.19,23.07],dev=[RD])
o("fig1d-joyr-increases",R,"joyR means rise (14.36, 19.26, 23.07). Wilcoxon p = 0.00016 (45 against 90), 0.00021 (45 against 135) and 0.0062 (90 against 135), all below the 0.01 the paper prints and below 0.05/3. Against 0.05/9 = 0.0056 the last test fails with wrapped errors and the absolute outlier rule, which would make the claim partially reproduced, and passes in the other six of eight readings. Open question for the authors, the number of comparisons in the post hoc family.",dev=["Assumed a family of 3 comparisons (M3, reading b), the pairs of eccentricities within joyR. The Methods say only that p-values were judged at 0.05 over the number of comparisons.",RD],assumed=True)
o("fig1d-physr-135-only",R,"Wilcoxon p = 1.1e-05 (135 against 45) and 7.6e-06 (135 against 90), larger at 135 degrees. Both pass 0.05/9 in every reading.",dev=[RD])
o("fig1d-physr-45-90-same",R,"Wilcoxon p = 0.08, mean difference 1.05 degrees. p is 0.066 to 0.16 over the eight readings, above 0.05/3 and 0.05/9.",tag="claim:fig1d-physr-45-90-same",dev=[RD])
o("supp-relative-eccentricity",R,"Mean signed error +6.50 at 45 and -6.53 at 135 degrees, positive and negative in both conditions. F(1.24,22.34) = 31.23, p = 4.2e-06 (paper 33.63). With unwrapped errors the 45 degree mean is +7.74, out of tolerance, and the claim would be partially reproduced.",meas=[6.50,-6.53],dev=[WR,RD],assumed=True)
o("supp-relative-direction",R,"F(1,18) = 8.39, p = 0.0096 (paper 6.82, 0.018); p is 0.0096 to 0.016 over the eight readings. Clockwise +2.31 and anti-clockwise -0.31 degrees, the more positive clockwise as in Supplement Figure 1.",dev=[RD])
o("supp-relative-interactions",R,"Condition by eccentricity F(2,36) = 10.64, p = 0.00023 (paper 13.27). Condition by direction by eccentricity p = 0.033 in the main reading and 0.024 to 0.046 in the four wrapped readings (paper 0.039). Unwrapped it is 0.037 and 0.044 with the absolute outlier rule and 0.08 with the signed rule, where the claim would be partially reproduced.",dev=[WR,RD],assumed=True)
o("supp-relative-joyr-larger",R,"Reading (b), the cells of Supplement Figure 1. Clockwise 45 degrees, physR +5.2 and joyR +10.6, p = 0.0056. Anti-clockwise 135 degrees, -4.4 and -13.1, p = 0.0019. Both pass 0.05/6 in all eight readings. At 0.05/18 only the second passes. The cells of the supplement's text (a) have p = 0.24 and 0.54, so the data agree with the figure and not with the text.",dev=[RD])
o("supp-relative-flip-110",P,"Crossing for physR clockwise, physR anti-clockwise, joyR clockwise and joyR anti-clockwise. By the median 129.8, 96.0, 108.2 and 99.8 degrees (two within 11 of 110), by the mean 113.0, 98.5, 120.7 and 105.7 (three). Two or three are within tolerance in all 16 readings, never four. No single value is given as measured, since there are four.",dev=[RD,"Shown with and without filler trials and with the median and the mean, as the criterion asks."])
o("supp-reaction-time",R,"Means 0.479 (SD 0.217) and 1.134 s (0.309), F(1,18) = 71.2, p = 1.1e-07. Valid trials 105.6 (21.6) and 127.5 (19.8), against 110 and 127. Taking the quantile over both conditions changes little. With the toolbox's fine threshold the means are 0.558 and 1.217 s and the physR mean is out of tolerance.",meas=[0.479,1.134],dev=["The length of the 6 Hz low-pass filter (1.1 s) is a standard choice."])
o("supp-reaction-time-no-direction",R,"Direction p = 0.785 (partial eta squared 0.004), condition by direction p = 0.077 (0.163). Clockwise minus anti-clockwise is +37 ms in physR and -29 ms in joyR. With the toolbox's fine threshold the interaction has p = 0.007 to 0.013 and the claim would not be reproduced.",dev=["Assumed the fine threshold of the Methods, 5% of the maximum velocity (Motion capture data analysis), because the reaction times themselves match the paper only with it. The authors' toolbox has the minimum plus 5% of the range."],assumed=True)
o("supp-presence",B,"The IPQ answers are not in the dataset (no questionnaire file, and participants.tsv has only age, sex and handedness), nor does the paper name another place for them.",nb=None,by="data_missing")
o("supp-sickness-increase",B,"The SSQ answers are not in the dataset, nor does the paper name another place for them.",nb=None,by="data_missing")
o("supp-sickness-same",B,"The SSQ answers are not in the dataset, nor does the paper name another place for them.",nb=None,by="data_missing")
o("fig1e-rsc-cluster",P,"15 participants, 17 components (1.13 per participant), RV 6.4%, spread 489 about the centroid (750 about the ROI), 16.1 from the ROI, centroid 2, -30, 15, 14.1 units from the paper's. By seed (claim's, +1000 to +4000) the centroid is 14.1, 17.2, 15.2, 18.7 and 14.2 units away with 15 or 16 participants; +3000 is over 17.2 and gives not_reproduced. Clusters also change with rounding-level changes in the decomposition. Open question for the authors, whether the decomposition and the rejected channels and segments can be shared.",nb=N2,meas=[15,1.13,6.4,489,16.1],dev=[SUB,CHK],assumed=True,sens=True)
o("fig1e-parietal-occipital-clusters",N,"The nearest clusters with 14 or more participants are 43.4 units (parietal, RV 29.8%) and 24.7 units (occipital, RV 27.3%) from the paper's centroids. By seed the parietal distance is 43.4, 17.2, 14.6, 37.4 and 14.0, and the occipital 24.7, 22.7, 24.1, 17.25 and 24.5, so the outcome is the same in all five.",nb=N2,meas=[14,1.86,29.8,15,1.87,27.3],dev=[SUB,CHK],assumed=True)
o("fig1e-eye-neck-clusters",N,"The eye cluster (14 participants) is 7.5 units from the paper's centroid. The neck cluster with 14 or more participants is 22.3 units away; one with 13 participants is 17.17 away. By seed, eye 7.5, 8.4, 5.0, 10.2 and 47.2, neck 22.3, 21.0, 10.6, 21.2 and 22.0; seed +2000 gives partially_reproduced.",nb=N2,meas=[14,2.29,16.8,16,2.38,28.0],dev=[SUB,CHK],assumed=True,sens=True)
o("supp-velocity-bins",N,"Durations 3.80 (SD 0.77) and 3.98 s (0.72) match. The upper bin edges are 7.1 to 35.5 degrees/s against 9 to 47, none within tolerance, with the paper's 1.28 to 1.35 times ours. Pooling epochs or taking the quantile over both conditions changes nothing. With the toolbox's fine threshold five edges match and the durations do not (1.55 and 1.67 s). If joyR velocity is multiplied by 1.5, as if its 60 Hz data had been taken as 90 Hz, all ten edges are within tolerance. That is a hypothesis and a question for the authors.",meas=[3.80,3.98,7.1,9.9,12.1,14.1,16.4,19.3,22.9,27.0,31.0,35.5],dev=["No rejection of epochs by EEG amplitude, which needs a cluster; all epochs that pass the movement rules are used, as the criterion allows."])
D=[SUB,PICK,CHK]; DB=[SUB,PICK,ICL,CHK]; DS=[SUB,CHK]; DR=[SUB,ICL,CHK]
STAT="Amplitudes and distances are those of the cluster's supp-rsa claim, with its seed."
o("fig2-neck-amplitude-velocity",P,"In physR the amplitude rises in 7 of 9 bands, among them 4-6.5 Hz and all five from 13 to 27.5 Hz. The distance is graded in 4 of those five in physR, and in 5 bands in joyR, where the paper has none. By seed the bands that rise in physR are 7, 8, 9, 7 and 9, and the graded joyR bands 5, 2, 0, 4 and 3; +2000 gives reproduced. The cluster has 13 participants.",nb=N2,dev=D+[STAT],assumed=True,sens=True)
o("supp-rsa-neck",N,"Test II 3.5, 4.1 and 19.9% (unpaired 4.0, 4.6, 21.1). Test I by Benjamini-Yekutieli 12.0, 13.2 and 35.6% (paper 92, 28, 94). Over the five seeds 3.3 to 21.7, 0 to 4.1 and 19.5 to 27.3%, with the same outcome.",nb=N2,meas=[3.5,4.1,19.9],dev=D,assumed=True)
o("fig2-eye-amplitude-velocity",R,"Theta (4-6.5 Hz) falls with velocity in both conditions (rho -1.00 in physR, -0.59 in joyR) and is graded in both (rho 0.49 and 0.92, 87% of fields significant). By seed theta falls in every one and is graded in joyR in every one, in physR in the claim's seed and +3000 only; the others give partially_reproduced. \"Restricted to\" theta does not hold, 7-9.5 Hz falls too.",nb=N2,dev=DS+[STAT],assumed=True,sens=True)
o("supp-rsa-eye",P,"Test II 19.9, 21.4 and 23.6% (unpaired 20.3, 21.7, 24.0), the paper's order. Test I by Benjamini-Yekutieli 42.3, 45.8 and 61.5% (paper 51, 68, 82). @EYE@ +2000 and +4000 change the order and give not_reproduced.",nb=N2,meas=[19.9,21.4,23.6],dev=DS,assumed=True,sens=True)
o("fig2-brain-amplitude-falls",P,"Amplitudes fall in all nine bands in RSC and parietal cortex in both conditions and in occipital cortex in joyR, and rise in all nine in occipital cortex in physR (the combination on which the Discussion and the Results disagree). The occipital cluster of the claim's seed keeps 6 participants. With the four check seeds amplitudes fall in all six combinations, which gives reproduced.",nb=N2,dev=DB+[STAT],assumed=True,sens=True)
o("fig2-joyr-broad-distance",P,"In joyR alpha is graded in all three clusters, beta in RSC and occipital cortex, theta in parietal and occipital cortex and not in RSC. The outcome is the same in all five seeds and both permutation readings.",nb=N2,dev=DB+[STAT],assumed=True)
o("fig2-physr-narrow-distance",P,"In RSC the band with most significant fields in physR is 7-9.5 Hz (11.1%) and it is graded, in every seed. In parietal cortex it is 10-12.5 Hz (1.9%) and not graded, or theta with three of the check seeds. RSC theta, named in the Discussion, is graded with 2.6% of fields.",nb=N2,dev=DB+[STAT],assumed=True)
o("fig2-occipital-physr-none",N,"2.75% of fields in physR are significant (unpaired 4.57%), above 0.5%. By seed 2.75, 0.22, 0.75, 2.37 and 0.27%, so +1000 and +4000 give reproduced. Largest mean ranked distance 0.85. The cluster of the claim's seed keeps 6 participants.",nb=N2,dev=DB+[STAT],assumed=True,sens=True)
o("supp-rsa-rsc",P,"Test II 2.7, 12.2 and 20.7% (unpaired 3.1, 12.6, 21.9), the paper's order, with joyR nearest to it. Test I by Benjamini-Yekutieli 28.0, 31.5 and 57.1% (paper 52, 62, 65). Over the five seeds 2.7 to 7.6, 12.1 to 15.1 and 19.0 to 22.0%.",nb=N2,meas=[2.7,12.2,20.7],dev=DR,assumed=True)
o("supp-rsa-parietal",P,"Test II 0.7, 11.3 and 18.8% (unpaired 1.0, 13.6, 21.1), the paper's order. Test I by Benjamini-Yekutieli 0.1, 0 and 1.7% (paper 33, 44, 67). Over the five seeds 0.7 to 1.8, 3.5 to 13.5 and 18.8 to 36.2%. The cluster keeps 9 participants.",nb=N2,meas=[0.7,11.3,18.8],dev=DB,assumed=True)
o("supp-rsa-occipital",N,"Test II 2.7, 1.5 and 11.7% (unpaired 4.6, 1.9, 15.9), not the paper's order. Test I 0% throughout (paper 39, 72, 80). @OCC@ The check seeds have the paper's order and give partially_reproduced. The cluster of the claim's seed keeps 6 participants.",nb=N2,meas=[2.7,1.5,11.7],dev=DB,assumed=True,sens=True)
V="Variants run are the 200 ms baseline rule, the 100 ms shift, the baseline from the ERSP epochs, averaging before division, the bootstrap test, alpha as 7 to 12.5 Hz, and FDR 0.05."
o("fig3-neck-ersp",N,"No bin is significant at FDR 0.01 in any seed or variant (smallest corrected p 0.0175 in joyR, 0.118 in physR). joyR theta -0.35, alpha -0.08, 13 to 60 Hz +0.14 dB. physR 3 to 10 Hz +0.58 and 10 to 60 Hz +0.20 dB. Over the seeds joyR theta is -0.53 to -0.22 and physR 3 to 10 Hz +0.55 to +1.00 dB. "+V,nb=N2,dev=D,assumed=True)
o("fig3-eye-ersp",N,"joyR theta -0.46, alpha -0.23, 13 to 60 Hz -0.11 dB, no significant bin. physR theta +1.50 and alpha +1.05 dB, significant at FDR 0.01 with two check seeds and at 0.05 with the claim's. physR 22 to 30.5 Hz +0.13 dB, no significant bin in any seed. Same outcome in all seeds and variants. "+V,nb=N2,dev=DS,assumed=True)
o("fig3-rsc-difference",N,"joyR minus physR is -0.16 dB in theta, -0.99 in 8 to 30 Hz and -0.20 in 30 to 60 Hz, so the alpha and beta part has the paper's sign, but no bin passes FDR 0.01 (smallest corrected p 0.023; 0.014 to 0.040 over the seeds). At FDR 0.05, 23% of the bins in 8 to 30 Hz are significant, which would be partially reproduced. Over the seeds 8 to 30 Hz is -0.99 to -0.68 dB. "+V,nb=N2,dev=DR,assumed=True)
FEW="The occipital cluster of the claim's seed keeps 6 participants, and 2^6 sign patterns give a smallest p of 0.031, above the 0.01 of the test."
o("fig3-parietal-occipital-difference",B,FEW+" The parietal difference (9 participants) is not significant, so the outcome depends on the occipital one. joyR minus physR in 8 to 30 Hz is -0.96 dB (parietal) and -0.99 (occipital), the paper's sign. With the check seeds the occipital difference is significant in three of four, giving partially_reproduced, and the claim is not reproduced in one.",nb=N2,dev=DB,by="other",sens=True)
o("fig3-rsc-physr-synchronization",N,"physR theta +0.20, alpha +0.92, 13 to 30 Hz +0.51 and 8 to 30 Hz +0.68 dB, all with the paper's sign, and no significant bin at FDR 0.01 in any seed or variant (smallest corrected p 0.074). Over the seeds theta is +0.20 to +0.26 and 8 to 30 Hz +0.40 to +0.68 dB. "+V,nb=N2,dev=DR,assumed=True)
o("fig3-parietal-joyr",N,"Theta +0.90 dB between sphere and movement onset, then 3 to 9 Hz -0.11, 13 to 30 Hz -0.38 and 30 to 60 Hz +0.02 dB. No significant bin in any seed or variant (smallest corrected p 0.235; 0.045 to 0.235 over the seeds). The cluster keeps 9 participants, so the test has little power; those of two check seeds have 14. Over the seeds 3 to 9 Hz is -0.67 to -0.11 dB. "+V,nb=N2,dev=DB,assumed=True)
o("fig3-parietal-physr",N,"Before movement onset theta +0.66 and alpha +0.41 dB, in the rotation alpha +1.00 and 13 to 30 Hz +0.55 dB, the paper's pattern, with no significant bin in any seed or variant (smallest corrected p 0.158; 0.035 to 0.158 over the seeds). The cluster keeps 9 participants. Over the seeds alpha in the rotation is +0.92 to +1.36 dB. "+V,nb=N2,dev=DB,assumed=True)
o("fig3-occipital-joyr",B,FEW+" The means are theta -0.55, alpha -0.63 and 13 to 60 Hz -0.28 dB in the rotation and theta +0.12 dB before it. With the check seeds the outcome is partially_reproduced, reproduced, not_reproduced and reproduced, with alpha at -1.46 to -1.78 dB.",nb=N2,dev=DB,by="other",sens=True)
o("fig3-occipital-physr",B,FEW+" Theta in the middle half of the rotation is +0.21, alpha +0.26 and gamma +0.56 dB. With the four check seeds no bin is significant and the claim is not reproduced; theta is -0.31 to -0.40 dB there.",nb=N2,dev=DB,by="other",sens=True)
o("fig3-alpha-desync-joyr",N,"Alpha (8 to 12 Hz) is -0.31 dB in RSC, 0.00 in the parietal and -0.63 in the occipital cluster. No parietal bin is significant in any seed, which settles the outcome although the occipital cluster (6 participants) could not be tested with the claim's seed. With the check seeds occipital alpha is -1.46 to -1.78 dB and significant, and RSC -0.24 to -0.28 dB without significant bins. "+V,nb=N2,dev=DB,assumed=True)
o("fig3-no-alpha-desync-physr",B,FEW+" No cluster has a significant negative alpha bin and the means are positive (RSC +0.92, parietal +1.00, occipital +0.26 dB), but the occipital part of this absence is untested. With the four check seeds (11 or more participants in every cluster) the claim is reproduced, with occipital alpha at -0.04 to +0.19 dB.",nb=N2,dev=DB,by="other",sens=True)
def f(kind,st,sev=None,out=None,nb=N1):
    d=dict(kind=kind)
    if sev: d.update(about="data",severity=sev)
    else: d["about"]="paper"
    d["statement"]=st
    if out: d["notebook"],d["output"]=nb,out
    return d
F=[f("metadata_error","In participants.tsv the age, sex and handedness of sub-11 to sub-20 are an exact repeat of those of sub-01 to sub-10. The file gives 12 women, mean age 26.00 (SD 3.89, 21 to 34), where the paper and the README give 11 women, 30.25 (SD 7.68, 20 to 46). At least half of the demographics are wrong. The EEG recordings themselves are not repeated.","critical","finding-demographics-repeated"),
f("data_missing","The questionnaire data (Simulator Sickness Questionnaire and Igroup Presence Questionnaire) are not in the dataset. Three claims of the supplement rest on them.","major","finding-questionnaires-missing"),
f("data_missing","Head tracking frames are missing in physR. Files hold 65.0 to 89.5 samples per second against 89.5 between neighbouring samples, so up to 27% are lost (sub-16), and sub-06 has a gap of 26.3 s. SamplingFrequency is given as 90 Hz. Time has to be taken from the latency column; SamplingFrequencyEffective gives the rate over the file.","minor","finding-motion-frames-lost"),
f("data_missing","The README says the original recordings are in /sourcedata, which the snapshot does not hold. BIDSVersion in dataset_description.json is \"n/a\".","minor","finding-sourcedata-missing"),
f("data_missing","The PhaseSpace body tracking of physR is absent for sub-06, sub-13, sub-16, sub-19 and sub-20.","minor","finding-phasespace-missing"),
f("metadata_insufficient","The events of sub-01 and sub-02 do not log position and orientation at the markers, which the other 18 participants do. The alignment of motion and EEG can be checked with these strings in the others and not in these two.","minor","finding-logged-yaw-missing"),
f("metadata_insufficient","The marker strings in events.tsv hold the trial type, direction, speed profile, angle and logged pose in one undocumented string; events.json says only \"Unparsed marker string\".","minor","finding-event-strings-undocumented"),
f("format_error","The HTCVive motion file of sub-06 physR is stored twice, in the session folder and in sub-06/motion/, outside any session.","minor","finding-motion-file-twice"),
f("metadata_error","Channels N29, N30 and N31 are typed EEG and hold no signal (SD below 1 microvolt in sub-03 physR); the 157 electrodes listed leave them out.","minor","finding-spare-eeg-channels"),
f("metadata_error","The channels.tsv files of the motion data give the unit of quaternion components as rad, where they are unitless with norm 1, and the unit of position in joyR as vm, which is not defined.","minor","finding-motion-units"),
f("methods_unavailable","Can the authors share the cleaned EEG or the lists of rejected channels and segments, the AMICA decomposition and its settings, and the cluster memberships? None is in the dataset or named in the paper, all claims on EEG rest on them, and here the clusters change with the random seed and with small details of the decomposition. It was assumed that an automatic rejection with extended infomax stands for them."),
f("methods_unavailable","How were the parietal, occipital, eye and neck clusters picked in the solution optimised for RSC, and how was the ICLabel threshold of 0.7 for \"brain\" and \"other\" applied? It was assumed that the nearest cluster to each printed centroid was meant, and that components with an artefact class above 0.7 were removed."),
f("methods_unavailable","How was the joyR velocity computed for the velocity bins (Supplement, Results, Single trial movement velocity binning)? The bin edges recomputed from the files are about three quarters of the printed ones, while the durations match. They would match if the joyR view rotation, sampled at 60 Hz, had been differentiated as if sampled at 90 Hz like the head tracking."),
f("methods_unavailable","Were heading errors taken modulo 360 degrees (Methods, Absolute heading error), was the 3 SD rule applied to absolute or signed errors, and how many comparisons did each Bonferroni correction count? Wrapped errors and a family of 3 per condition were assumed; unwrapped errors change supp-relative-eccentricity and supp-relative-interactions, and a family of 9 changes fig1d-joyr-increases."),
f("methods_unavailable","Was the fine threshold of the movement detector 5% of the maximum velocity, as the Methods say, or the minimum plus 5% of the range, as the toolbox has it? The first was assumed, since only it gives the printed reaction times and durations. The direction interaction in reaction time depends on it."),
f("paper_inconsistency","The supplement's text says that the signed error is larger in joyR for anti-clockwise 45 and clockwise 135 degrees; its Figure 1 marks clockwise 45 and anti-clockwise 135. The data agree with the figure (p = 0.0056 and 0.0019, against 0.24 and 0.54 for the cells of the text).",None,"claim:supp-relative-joyr-larger")]
A=dict(schema_version=3,id="gramann-2021-01",datasets=[dict(archive="openneuro",id="ds004460",version="1.1.0",doi="10.18112/openneuro.ds004460.v1.1.0",relation="primary")],paper="doi:10.1038/s41598-021-97749-8",date="2027-01-01",entry="gramann-2021",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53156538645")),
inputs=[dict(what="Head model for the dipole fits, DIPFIT's standard_BEM/standard_vol.mat (meshes and conductivities), read by the notebook.",source="https://github.com/sccn/dipfit at commit 11b264a49322bf1805d659d2415deb65dde39c80"),
dict(what="ICLabel network weights, through the Python package mne-icalabel 0.10.0 (pinned in the lock file).",source="https://pypi.org/project/mne-icalabel/0.10.0/"),
dict(what="Method details only, read and not run. The movement detector, the clustering and its ranking, and the order of averaging in the ERSPs, from the authors' toolbox bemobil-pipeline.",source="https://github.com/BeMoBIL/bemobil-pipeline at commit 4161fd5f"),
dict(what="Method details only, read and not run. EEGLAB functions for clustering features, k-means, time-frequency transform, permutation p-values and FDR.",source="https://github.com/sccn/eeglab, develop branch as of 2027-01-01 (commit not recorded) and tag 2020.0 for the permutation p-values")],
outcomes=O,findings=F)
import sys,os
txt=yaml.safe_dump(A,sort_keys=False,width=100,allow_unicode=True)
for k in("EYE","OCC"): txt=txt.replace(f"@{k}@",os.environ.get(k,f"@{k}@"))
yaml.safe_load(txt); open("attempts/gramann-2021-01.yaml","w").write(txt)
ids=re.findall(r"^- id: (\S+)",open("claims/gramann-2021.yaml").read(),re.M); got=[x["claim"] for x in O]; print("missing",set(ids)-set(got),"extra",set(got)-set(ids),len(got)); O.sort(key=lambda x:ids.index(x["claim"])); txt2=yaml.safe_dump(A,sort_keys=False,width=100,allow_unicode=True)
for k in("EYE","OCC"): txt2=txt2.replace(f"@{k}@",os.environ.get(k,f"@{k}@"))
open("attempts/gramann-2021-01.yaml","w").write(txt2)
import collections; print(collections.Counter(x["outcome"] for x in O), "sens",sum("seed_sensitive" in x for x in O)); print([l for l in json_dump if 0] if 0 else "—" in txt2, "rather" in txt2)
E
. $TMPDIR/v/bin/activate; python $TMPDIR/rec.py; bash $TMPDIR/ep.sh check entries/gramann-2021 | tail -20; date -u
```

```
missing set() extra set() 43
Counter({'reproduced': 14, 'not_reproduced': 13, 'partially_reproduced': 9, 'blocked': 7}) sens 12
False False
0 error(s)
Fri Jan  1 18:35:53 UTC 2027
```

**Agent**

The record passes the entry check with all 43 claims covered. Starting the final clean run, which should finish around 19:13.

**Agent calls Bash**

```bash
rm -rf entries/gramann-2021/__pycache__; time bash $TMPDIR/ep.sh all entries/gramann-2021 2>&1 | tail -4; date -u
```

```
Installed kernelspec registry-gramann-2021 in executed/gramann-2021/.venv/share/jupyter/kernels/registry-gramann-2021
0 error(s)
pass  behaviour.ipynb  (55 s)
pass  eeg.ipynb  (2128 s)

real	36m45.299s
user	117m52.840s
sys	3m35.711s
Fri Jan  1 19:12:45 UTC 2027
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python $TMPDIR/show.py executed/gramann-2021/eeg.ipynb $TMPDIR/png_f > $TMPDIR/r3.out; python $TMPDIR/show.py executed/gramann-2021/behaviour.ipynb $TMPDIR/png_fb > $TMPDIR/b3.out; diff <(grep -v "min so far\|run time\|loaded in" $TMPDIR/r2.out) <(grep -v "min so far\|run time" $TMPDIR/r3.out); diff $TMPDIR/b2.out $TMPDIR/b3.out; grep "test II, paired, by seed" $TMPDIR/r3.out; cmp $TMPDIR/png_2/086.png $TMPDIR/png_f/086.png && echo same; python $TMPDIR/mont.py $TMPDIR/png_f $TMPDIR/m8.png 0 12 3; python $TMPDIR/mont.py $TMPDIR/png_f $TMPDIR/m9.png 14 26 4; python $TMPDIR/mont.py $TMPDIR/png_fb $TMPDIR/m10.png 0 20 4
```

```
2c2
< 5320 test trials of 19 participants; warp targets: movement onset 0.849 s, offset 4.712 s after the sphere (19 s)
---
> 5320 test trials of 19 participants; warp targets: movement onset 0.849 s, offset 4.712 s after the sphere (20 s)
167a168
>    test II, paired, by seed: +0 [ 3.5  4.1 19.9]; +1000 [ 5.5  0.1 21.7]; +2000 [21.7  0.  27.3]; +3000 [ 3.3  4.1 19.5]; +4000 [ 5.1  0.2 22.9]
207a209
>    test II, paired, by seed: +0 [19.9 21.4 23.6]; +1000 [20.8 20.9 24.4]; +2000 [17.9 17.9 20.3]; +3000 [20.4 21.1 25.4]; +4000 [18.2 14.2 24.2]
294a297
>    test II, paired, by seed: +0 [ 2.7 12.2 20.7]; +1000 [ 7.2 15.1 20.1]; +2000 [ 4.6 13.4 22. ]; +3000 [ 7.6 12.1 19. ]; +4000 [ 3.8 12.7 20.5]
303a307
>    test II, paired, by seed: +0 [ 0.7 11.3 18.8]; +1000 [ 1.8  9.2 36.2]; +2000 [ 1.   7.7 18.8]; +3000 [ 1.5  3.5 33.9]; +4000 [ 1.6 13.5 36.1]
312a317
>    test II, paired, by seed: +0 [ 2.7  1.5 11.7]; +1000 [ 0.2 27.9 40. ]; +2000 [ 0.7 30.9 41.6]; +3000 [ 2.4 30.7 37. ]; +4000 [ 0.3 31.5 42.8]
2c2
< 602 files in ds004460 1.1.0; 5320 test trials of 19 participants, loaded in 21 s
---
> 602 files in ds004460 1.1.0; 5320 test trials of 19 participants, loaded in 20 s
   test II, paired, by seed: +0 [ 3.5  4.1 19.9]; +1000 [ 5.5  0.1 21.7]; +2000 [21.7  0.  27.3]; +3000 [ 3.3  4.1 19.5]; +4000 [ 5.1  0.2 22.9]
   test II, paired, by seed: +0 [19.9 21.4 23.6]; +1000 [20.8 20.9 24.4]; +2000 [17.9 17.9 20.3]; +3000 [20.4 21.1 25.4]; +4000 [18.2 14.2 24.2]
[... 4 more lines not kept]
```

**Agent**

The numbers are identical to the previous run. Now I'll finalise the record, hand over, and look at the executed plots.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; EYE="By seed (physR, joyR, between) 19.9, 21.4, 23.6; 20.8, 20.9, 24.4; 17.9, 17.9, 20.3; 20.4, 21.1, 25.4; 18.2, 14.2, 24.2%." OCC="By seed (physR, joyR, between) 2.7, 1.5, 11.7; 0.2, 27.9, 40.0; 0.7, 30.9, 41.6; 2.4, 30.7, 37.0; 0.3, 31.5, 42.8%." python $TMPDIR/rec.py; grep -c "@" attempts/gramann-2021-01.yaml; rm -rf entries/gramann-2021/__pycache__; bash $TMPDIR/ep.sh all entries/gramann-2021 2>&1 | tail -4; bash $TMPDIR/ep.sh handover entries/gramann-2021 | tail; ls executed/gramann-2021/handover; grep -c "Result:\|## Summary" executed/gramann-2021/handover/*.ipynb; git status --short entries attempts questions claims executed; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m10.png"
}
```

```
missing set() extra set() 43
Counter({'reproduced': 14, 'not_reproduced': 13, 'partially_reproduced': 9, 'blocked': 7}) sens 12
False False
0
0 error(s)
pass  behaviour.ipynb  (55 s, reused)
pass  eeg.ipynb  (2128 s, reused)
reused the executed copies of 2027-01-01 19:12 UTC: nothing the run reads has changed since (hash d641759708d8). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/gramann-2021/handover
behaviour.ipynb
eeg.ipynb
gramann-2021.yaml
spotrot.py
executed/gramann-2021/handover/behaviour.ipynb:0
executed/gramann-2021/handover/eeg.ipynb:0
?? attempts/gramann-2021-01.yaml
?? entries/gramann-2021/
Fri Jan  1 19:14:13 UTC 2027
```

Result: no output.

Result: no output.

Result: no output.

**Agent**

The attempt is finished: of 43 claims, 14 are reproduced, 9 partially reproduced, 13 not reproduced and 7 blocked. The behaviour matches the paper closely. The EEG outcomes are much weaker evidence, because the authors' cleaned data and decomposition are not available. The entry passes its checks and its clean run, and the handover package is built. I have not committed or verified anything.

## 1. Outcomes

"(a)" means the outcome rests on an assumption. "(s)" means it changes between the five seeds.

| Claim | Outcome |
|---|---|
| fig1d-physr-smaller-error, -eccentricity-effect, -interaction, -error-by-eccentricity, -physr-135-only, -physr-45-90-same | reproduced |
| fig1d-joyr-increases | reproduced (a) |
| supp-relative-direction, supp-relative-joyr-larger | reproduced |
| supp-relative-eccentricity, supp-relative-interactions | reproduced (a) |
| supp-relative-flip-110 | partially reproduced |
| supp-reaction-time | reproduced |
| supp-reaction-time-no-direction | reproduced (a) |
| supp-velocity-bins | not reproduced (durations match, none of the ten bin edges do) |
| supp-presence, supp-sickness-increase, supp-sickness-same | blocked, `data_missing` |
| fig1e-rsc-cluster | partially reproduced (a, s) |
| fig1e-parietal-occipital-clusters | not reproduced (a) |
| fig1e-eye-neck-clusters | not reproduced (a, s) |
| fig2-eye-amplitude-velocity | reproduced (a, s) |
| fig2-neck-amplitude-velocity, fig2-brain-amplitude-falls | partially reproduced (a, s) |
| fig2-joyr-broad-distance, fig2-physr-narrow-distance | partially reproduced (a) |
| fig2-occipital-physr-none | not reproduced (a, s) |
| supp-rsa-rsc, supp-rsa-parietal | partially reproduced (a) |
| supp-rsa-eye | partially reproduced (a, s) |
| supp-rsa-neck | not reproduced (a) |
| supp-rsa-occipital | not reproduced (a, s) |
| fig3-neck-ersp, -eye-ersp, -rsc-difference, -rsc-physr-synchronization, -parietal-joyr, -parietal-physr, -alpha-desync-joyr | not reproduced (a) |
| fig3-parietal-occipital-difference, -occipital-joyr, -occipital-physr, -no-alpha-desync-physr | blocked, `other` (s) |

- **RSC spectral changes:** they go the paper's way in alpha and beta but miss FDR 0.01. The smallest corrected p for the physR/joyR difference is 0.023.
- **The four blocked fig3 claims:** the occipital cluster keeps only 6 participants after ICLabel cleaning, so the test cannot reach p < 0.01 whatever the data show.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** the age, sex and handedness of sub-11 to sub-20 exactly repeat those of sub-01 to sub-10.
- **Major:** the sickness and presence questionnaires are missing.
- **Minor:**
  - up to 27% of head-tracking frames are lost in physR, and sub-06 has a 26 s gap
  - `/sourcedata` and some PhaseSpace files are absent
  - one motion file is stored twice
  - sub-01 and sub-02 have no logged yaw, so their clock could not be confirmed
  - marker strings are undocumented
  - three EEG channels are empty
  - some motion units are wrong or undefined

**Main assumptions**
- Automatic cleaning and infomax ICA stand in for the authors' manual cleaning and AMICA.
- Where the qualifying cluster is too far from the paper's centroid, the nearest one with at least 10 participants is used.
- Components with an ICLabel artefact class above 0.7 are removed from the brain clusters.
- Heading errors are taken modulo 360°.
- The post hoc family has 3 comparisons.
- The movement threshold is 5% of the maximum, as the Methods say.

**Questions for the paper's authors** (in the record)
1. Can the cleaned EEG, the rejection lists, the AMICA decomposition and the cluster memberships be shared?
2. How were the four clusters other than RSC picked, and how was the ICLabel threshold applied?
3. Was joyR velocity computed as if sampled at 90 Hz when it is 60 Hz? That would bring all ten bin edges within tolerance.
4. Were heading errors wrapped, which outlier rule was used, and how many comparisons were corrected for?
5. Which fine threshold did the movement detector use?

The supplement's text and its Figure 1 name opposite cells for the signed error; the data agree with the figure. I had no questions for a reader, because I found no misreading in the claims file.

## 3. Protocol points

1. **Five seeds and an expensive step:** the protocol does not say what to do when one seed takes minutes. I used 10,000 clusterings for the claim's seed and 1,000 for each check seed.
2. **Seeds of dependent claims:** the protocol does not say which seed applies to an upstream random step. I used the cluster claim's seed for the clustering and each claim's own seed for its tests. The fig2 claims share the RSA claims' seeds.
3. **Claims that depend on a claim that was not reproduced:** only dependence on a blocked claim is covered. I tested them anyway with a fallback cluster rule.
4. **Nearest qualifying cluster** (claims file): this can select a different source, up to 47 units away. I followed it for the fig1e claims and used the fallback elsewhere.
5. **Tests that cannot reach significance:** "not reproduced", or a "reproduced" absence, would mean nothing there. I blocked a claim only when its outcome depended on the untestable cluster. I added this rule after the first full run, and the notebook says so.
6. **Seed-sensitive and blocked together:** the protocol does not say whether both can apply. I set both on those four claims.
7. **Small numerical changes:** the protocol asks about seeds only. A rounding-level change in my code also moved the clusters. I noted this in the notebook without numbers.
8. **`measured` with several values for one expected value** (flip-110): I left it out and explained in the notes.
9. **README in the run hash:** correcting one word there forces a full re-run. I re-ran.
10. **Running `entry.py`:** it needs packages the default Python lacks. I ran it through `uv run --with`.

## 4. Runtime and failures

- **Runtime:** `behaviour.ipynb` takes 55 s and `eeg.ipynb` about 36 min, which is under the limit of 60 but well over the ten-minute aim.
- **Runs:** I did three full clean runs. All passed, with identical numbers apart from the added blocking rule and per-seed printouts.
- **Failures:** no run failed, and no claim was blocked for time.
- **Not pinned:** I read EEGLAB's `develop` branch for method details without recording its commit; the record says so.

## End of run

113 turns, 231 minutes, $12.62 at API prices, result: success.
