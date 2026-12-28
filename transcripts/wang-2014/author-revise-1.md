# wang-2014 · author-revise-1 · run 52224772427

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/wang-2014/verifier-1-report.md; ls -la entries/wang-2014 entries/wang-2014/* transcripts/wang-2014 questions paper claims 2>/dev/null | head -100
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Mon Dec 28 04:45:37 UTC 2026
# Verifier report, round 1: Wang et al. (doi:10.1038/nn.3904) on CRCNS hc-5

The claims file has 29 claims: 3 simulation claims were tested and 26 were treated as blocked. I did not re-run the notebook or download the dataset. I ran `hc5.simulate` and `hc5.model_measures` separately on synthetic inputs and small seed sets. My runs for theta/no cues and no theta/no cues matched the cell 19 means.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig3c-model-theta-builds-fields | **partially_reproduced** | With theta, sequences are present in 5/5 seeds. Without theta, sequences are in 0/5 and fields last 1.33 cycles (cell 21). The "longer than three cycles" condition is not robustly met: the mean is 3.01, but only 2/5 seeds exceed 3. It is 2.98 with 0/5 seeds at 30 s (cell 22), and 2.88 with 0/5 under common noise. |
| fig3d-model-cues-keep-fields | **reproduced** | Adopted noise, speeds v and 2v: sequences go from 5/5 to 0/5 seeds without theta. Fields stay at 5.90 and 3.32 cycles (5/5 seeds each) and travel at 1.00 times the cue speed (cell 24). Speed v/2 is not a valid test, because sequences are absent there even with theta. Under common noise the field condition is not robust: 2/5 seeds at v, 0/5 at 2v. |
| figs10-model-dc-no-fields | **reproduced** | At I = 6 and 10 the bump moves at 6.36 and 14.85 rad/s, against 2.99 with theta. Fields are 0.224 and 0.147 s, against 0.431 s, in 5/5 seeds (cell 26). I = 4 fails on speed under the adopted noise (2.61 rad/s, 1/5 seeds faster). Supp. Fig. 10c has a DC axis reaching 10, so I = 6 and 10 are within the paper's range. |
| cells-per-recording | **blocked (data_missing)** | The seven alternation sessions have wheel-run medians of 15.3–23.1 s, and the shortest run is 12.1 s (cell 15). The paper's rats ran 9 or 10 s. The count can be computed on rat i01, but only as a variant (see B4). |
| fig1d-theta-power, fig1e-performance, fig1e-performance-restored, figs1-activity-unchanged 
[... 169 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 60000 docs/protocol.md
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results/bmxj9dq77.txt

Preview (first 2KB):
  648  6351 38555 docs/protocol.md
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper transcripts/wang-2014 questions | head -40; find . -name "wang-2014*" -not -path "./.git/*"; cat claims/wang-2014.yaml; cat entries/wang-2014/README.md entries/wang-2014/entry.yaml entries/wang-2014/requirements.in
```

```
<persisted-output>
Output too large (51.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results/br9m9ngvw.txt

Preview (first 2KB):
paper:
10.1038-nn.3904.pdf
10.1038-nn.3904.supp.pdf
10.1038-nn.3904.txt
hc-5.data-description.txt

questions:
README.md
ashworth-2025.yaml
athalye-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
bennett-2024.yaml
berg-2020.yaml
boran-2022.yaml
bouchard-2013.yaml
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wang-2014/hc5.py
```

```
"""Helpers for CRCNS hc-5 (rat i01) and the rate model of Wang et al. (2015).

Data access. The data set is 13 tar.gz files in the public S3 bucket
``crcnsarchive`` (docs/archives.md, "CRCNS"). A tar.gz cannot be read at an
offset, so each file is streamed once from the start (``tarfile`` mode
``r|gz`` over an HTTP response) and only the members needed are kept in
memory; nothing is written to disk. The processed file of each session
(``*_BehavElectrData.mat``, MATLAB 5, or ``*_BehavElectrDataLFP.mat``,
MATLAB 7.3) comes within the first ~1 GB of each tar, so reading it stops
early. A full inventory (every member, and the small text members such as
the ``.xml`` parameter file, which comes last) streams the whole file.

Parameters and where they come from:
- THETA_BAND (6-10 Hz) and the Thomson multitaper estimate with NW = 4: the
  paper, Online Methods, "LFP power" ("Thomson multi-taper methods (NW = 4,
  30). The peak power in the theta frequency range (6-10Hz) was detected").
  The 2 s window is a standard choice (the "30" after NW = 4 is not
  explained); it is used here only to describe the sessions, not to test a
  claim. DELTA_BAND (2-4 Hz) for a theta/delta ratio is a standard choice.
- Model equations and parameters: Supplementary Modeling, equations 1-3,
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/wang-2014/reproduce_wang_2014.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n===== {i} {c['cell_type']} {c.get('id')} {c['metadata']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out', o['output_type'], ''.join(o.get('text',[]))[:6000] or list(o.get('data',{}).keys()))
E
```

```
<persisted-output>
Output too large (36KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results/b83j8ejtk.txt

Preview (first 2KB):
===== 0 markdown c2e00d8a {}
# Wang, Romani, Lustig, Leonardo & Pastalkova (2015) on CRCNS hc-5

**Paper.** Y. Wang, S. Romani, B. Lustig, A. Leonardo, E. Pastalkova, "Theta sequences are essential
for internally generated hippocampal firing fields", *Nature Neuroscience* 18, 282-288 (2015),
doi:10.1038/nn.3904.

**Claims.** `claims/wang-2014.yaml`, written from the version of record (main text, figure legends,
Online Methods) and the Supplementary Information (Supplementary Modeling, Supplementary Table 1 and
the legends of Supplementary Figures 1 to 17), checked by a second reader.

**Dataset and version.** CRCNS hc-5, doi:10.6080/K0KS6PHF, read from the public S3 bucket
`crcnsarchive` (`https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-5/`). CRCNS data sets are not
versioned and this one has a single published copy, so the version is recorded as `unversioned`
(docs/archives.md, "CRCNS"); the paper cites no version. The MD5 sums of the files read are printed
below from the data set's own `checksums.md5`, so that a later change of a file can be detected. The
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p docs/protocol.md
```

```
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,648p docs/protocol.md
```

```
value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
     (`claim`, `question`, the passage of the paper, and why the misreading
     could change the outcome), test the claim as the file has it, show the
     paper's reading as a variant where it can be run, and say in the
     claim's notes that it is asked. A reader decides whether to amend the
     claims file (reader, step 6), and a later run, `author-answers`,
     re-runs the claims it changed.

### 2. Check the data against its description

Descriptive metadata is often wrong. For every quantity the analysis uses,
check the description against the values: units and ranges, sampling rates,
counts of subjects, sessions, trials and cells, the size of an arena, which
conditions exist. Show that every data stream shares the clock of the trial
tables, using a contrast between conditions where an overall check cannot
tell a response from an offset (with spikes and a trial table only, decoding
a task variable in windows around the trial start does this; for continuous
sessions, decoding the annotations with the labels shifted in time), and name any
session where this could not be established. A description that a check
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results; head -c 24000 $D/b83j8ejtk.txt
```

```
===== 0 markdown c2e00d8a {}
# Wang, Romani, Lustig, Leonardo & Pastalkova (2015) on CRCNS hc-5

**Paper.** Y. Wang, S. Romani, B. Lustig, A. Leonardo, E. Pastalkova, "Theta sequences are essential
for internally generated hippocampal firing fields", *Nature Neuroscience* 18, 282-288 (2015),
doi:10.1038/nn.3904.

**Claims.** `claims/wang-2014.yaml`, written from the version of record (main text, figure legends,
Online Methods) and the Supplementary Information (Supplementary Modeling, Supplementary Table 1 and
the legends of Supplementary Figures 1 to 17), checked by a second reader.

**Dataset and version.** CRCNS hc-5, doi:10.6080/K0KS6PHF, read from the public S3 bucket
`crcnsarchive` (`https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-5/`). CRCNS data sets are not
versioned and this one has a single published copy, so the version is recorded as `unversioned`
(docs/archives.md, "CRCNS"); the paper cites no version. The MD5 sums of the files read are printed
below from the data set's own `checksums.md5`, so that a later change of a file can be detected. The
files are 13 `tar.gz` archives, one per session; a `tar.gz` cannot be read at an offset, so each is
streamed from its start and only the members needed are kept in memory. Nothing is written to disk.

**What the data check finds.** The data set holds 13 sessions of one rat (i01) recorded in June 2008:
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results; tail -c +24000 $D/b83j8ejtk.txt
```

```
a=30, I_L=0, f_theta=7), 7, None),
    "no theta/no cues": (dict(I=2, I_theta=0, I_L=0), 7, None),
}
for lab, v in [("v/2", np.pi / 5), ("v", 2 * np.pi / 5), ("2v", 4 * np.pi / 5)]:
    CONDS[f"theta/cues {lab}"] = (dict(I=2, I_theta=30, I_L=5, f_theta=8, cue_speed=v), 8, v)
    CONDS[f"no theta/cues {lab}"] = (dict(I=2, I_theta=0, I_L=5, cue_speed=v), 8, v)
for I in (4, 6, 10):
    CONDS[f"no theta/no cues I={I}"] = (dict(I=I, I_theta=0, I_L=0), 7, None)
SEEDS = range(5)
NOISES = ("unit", "common")

def run_one(job):
    name, noise, seed = job
    kw, fc, cs = CONDS[name]
    R = hc5.simulate(**kw, seed=seed, noise=noise)
    return dict(condition=name, noise=noise, seed=seed, **hc5.model_measures(R, fc, cue_speed=cs))

jobs = [(c, n, s) for c in CONDS for n in NOISES for s in SEEDS]
t = time.time()
with ProcessPoolExecutor(3) as ex:
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/wang-2014-01.yaml | head -c 29000
```

```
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
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-14
  runner:
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/wang-2014-01.yaml | tail -c +29000; ls -R executed/wang-2014; cat papers/datasets/wang-2014.yaml | head -60; cat questions/README.md; head -40 questions/fan-2024.yaml
```

```
executed/wang-2014:
reproduce_wang_2014.ipynb
result.json
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/nn.3904
title: Theta sequences are essential for internally generated hippocampal firing fields
datasets:
- archive: crcns
  id: hc-5
  relation: primary
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "^- id\|^  - id\|id: " claims/wang-2014.yaml | head -40; sed -n 10,75p claims/wang-2014.yaml; grep -n "cells-per-recording" -A45 claims/wang-2014.yaml | head -70
```

```
Mon Dec 28 04:45:51 UTC 2026
107:- id: cells-per-recording
141:- id: fig1d-theta-power
168:- id: fig1e-performance
193:- id: fig1e-performance-restored
210:- id: figs1-activity-unchanged
224:- id: fig2c-wheel-field-info
254:- id: fig2b-wheel-sequence-lost
269:- id: figs4a-residual-fields-early
285:- id: fig2d-wheel-rate
311:- id: fig2e-wheel-theta-sequences
345:- id: fig2h-maze-field-info
372:- id: fig2i-maze-order-preserved
397:- id: fig2j-maze-theta-sequences
431:- id: figs5-compression-lost
454:- id: fig3c-model-theta-builds-fields
477:- id: fig3d-model-cues-keep-fields
494:- id: figs10-model-dc-no-fields
509:- id: fig4b-linear-track-info
540:- id: fig4b-linear-track-theta-modulation
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
for c in fig3c-model fig3d-model figs10-model fig2h-maze-field fig2i-maze-order fig2j; do grep -n "id: $c" -A48 claims/wang-2014.yaml; echo =======; done; tail -60 claims/wang-2014.yaml
```

```
454:- id: fig3c-model-theta-builds-fields
455-  statement: In a recurrent network model with asymmetric connections, short-term depression and
456-    facilitation, and theta input but no sensory cues, a bump of activity travels in each theta
457-    cycle (theta sequences) and neurons fire over several cycles (firing fields); removing the
458-    theta input disrupts both.
459-  source: Results, Network model reproduced the effect of MS inactivation, paragraphs 1 and 3;
460-    Figure 3c; Supplementary Modeling
461-  quote: As a result, individual neurons fire during several subsequent theta cycles, forming theta
462-    modulated firing fields (Fig. 3c and Supplementary Fig. 9e–g), despite complete absence of
463-    sensory cues. ... This manipulation resulted in the disruption of firing fields and theta
464-    sequences in the model (Fig. 3c)
465-  criterion: A simulation; it uses no recorded data. The rate model of Supplementary Modeling
466-    (equations 1-3) with N = 100, tau = 10 ms, J1 = 15, J0 = 30, tau_R = 0.1 s, tau_F = 0.3 s,
467-    U = 0.05, g = 1.5, k = 2.5, delta = 0.2 rad, Ornstein-Uhlenbeck noise (10 ms, s.d. 5), and the
468-    external currents of Supplementary Table 1 (theta/no cues - I = 2, I_theta = 30, I_L = 0,
469-    f = 7 Hz; no theta/no cues - I = 2, I_theta = 0). Open - the duration, integration step,
470-    initial state and seed; standard choices (10 s, 0.1 ms Euler, uniform low rates, several
471-    seeds). The paper gives no measure of theta sequences or fields in the model; the following
472-    are fixed here and are a deviation. Theta sequences measured as the bump's displacement within
473-    each cycle; fields as the duration over which a unit's rate, smoothed over a cycle, stays above
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "Supplementary Modeling" paper/10.1038-nn.3904.txt | head; grep -n -i "supplementary figure 9\|supplementary figure 10\|Supplementary Fig. 9\|Supplementary Fig. 10\|white noise\|Fig. 3\|theta-sequence speed\|duration" paper/10.1038-nn.3904.txt | head -60; which pdftoppm mutool gs; python3 -c "import fitz" ; python3 -c "import pypdfium2"; which uv python3; python3 --version
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/wang-2014/reproduce_wang_2014.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i in (6,7,9,3,4): continue
    print(f"\n===== {i}")
    for o in c.get('outputs',[]):
        print(''.join(o.get('text',[]))[:7000] or o.get('ename') or list(o.get('data',{}).keys()))
E
cat executed/wang-2014/result.json | head -40; cat entries/wang-2014/README.md entries/wang-2014/entry.yaml entries/wang-2014/requirements.in; git log --oneline | head; git status --short | head -5
```

```
===== 1

===== 10
processed files read in 100 s; peak memory of this process 2.2 GB
          file          task layout  minutes   xml_date  clusters  interneurons  shanks  spikes  laps          behav_type  wheel_runs  wheel_run_s_median wheel_run_s_range
i01_maze05.005 LRalternation     v5     18.5 2008-06-01       105            23      10  525786  16.0 {0: 1, 1: 14, 2: 1}          15               15.30      (12.1, 26.0)
i01_maze06.002 LRalternation     v5     18.2 2008-06-02       106            30      10  793134  18.0 {0: 1, 1: 16, 2: 1}          17               18.80      (14.7, 27.2)
i01_maze06.005 LRalternation     v5     20.1 2008-06-02       111            28      10  723601  13.0 {0: 1, 1: 10, 2: 2}          12               21.15      (18.0, 46.9)
i01_maze08.001 LRalternation     v5     35.9 2008-06-02       109            28      12  998725  28.0 {0: 1, 1: 25, 2: 2}          27               18.50      (13.6, 26.1)
i01_maze08.003 WheelHomeCage     v5     35.1 2008-06-02        92            12      10  589730   NaN                None          10               22.35      (10.1, 41.3)
i01_maze08.004 LRalternation     v5     25.0 2008-06-02       148            34      11 1164579  10.0  {0: 1, 1: 5, 2: 4}           9               20.10      (18.6, 89.7)
 i01_maze8.006            2D   v7.3     61.7 2008-06-02        98            20      11  395805   NaN                None           0                 NaN              None
i01_maze09.002            2D   v7.3     38.8 2008-06-02        68            11      11  252925   NaN                None           0                 NaN              None
i01_maze13.002 WheelHomeCage     v5     51.8 2008-06-12       103            23      10 1161841   NaN                None           0                 NaN              None
i01_maze13.003 LRalternation     v5     60.2 2008-06-12       110            21      11 1303858  54.0 {0: 1, 1: 51, 2: 2}          53               19.10      (15.7, 94.0)
i01_maze15.001 WheelHome
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 355,400p paper/10.1038-nn.3904.txt; sed -n 495,525p paper/10.1038-nn.3904.txt; grep -n "Figure 3 " -A14 paper/10.1038-nn.3904.txt | head -60; sed -n 1536,1660p paper/10.1038-nn.3904.txt; sed -n 1835,1885p paper/10.1038-nn.3904.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q pdfenv && uv pip install -q --python pdfenv/bin/python pypdfium2 pillow && R= && pdfenv/bin/python - <<E
import pypdfium2 as p
for n in ["10.1038-nn.3904.pdf","10.1038-nn.3904.supp.pdf"]:
    d=p.PdfDocument("$R/paper/"+n); print(n,len(d))
    for i in range(len(d)):
        t=d[i].get_textpage().get_text_range()
        if "Figure 3 " in t or "figure 9." in t or "figure 10." in t or "Figure 9" in t: print(i, t[:80].replace("\n"," "))
E
pwd
```

Result: not kept, because it reads the paper's text.

**Agent**

The PDF pages render, so I can check the verifier's figure readings directly.

**Agent calls Bash**

```bash
R=$PWD; $TMPDIR/pdfenv/bin/python - <<E
import pypdfium2 as p, os
T=os.environ["TMPDIR"]
d=p.PdfDocument("$R/paper/10.1038-nn.3904.supp.pdf")
for i in (21,23,24):
    im=d[i].render(scale=2.2).to_pil(); im.save(f"{T}/s{i}.png"); print(im.size)
d=p.PdfDocument("$R/paper/10.1038-nn.3904.pdf")
im=d[2].render(scale=3).to_pil(); im.save(f"{T}/m2.png"); print(im.size)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s23.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.png"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 1782x2349, displayed at 1517x2000. Multiply coordinates by 1.17 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s21.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
R=$PWD; $TMPDIR/pdfenv/bin/python - <<E
import pypdfium2 as p, os
T=os.environ["TMPDIR"]
d=p.PdfDocument("$R/paper/10.1038-nn.3904.supp.pdf")
im=d[23].render(scale=8).to_pil(); s=8/2.2
im.crop([int(v*s) for v in (750,420,1050,660)]).save(f"{T}/hdc.png")
im.crop([int(v*s) for v in (240,660,720,1130)]).save(f"{T}/s10c.png")
im=d[21].render(scale=8).to_pil()
im.crop([int(v*s) for v in (550,150,1050,430)]).save(f"{T}/s9b.png")
d=p.PdfDocument("$R/paper/10.1038-nn.3904.pdf")
im=d[2].render(scale=8).to_pil(); s=8/3*1.175
im.crop([int(v*s) for v in (980,460,1400,830)]).save(f"{T}/f3d.png")
E
grep -n -i "episode cell firing fields\|Firing fields of place cells in" paper/*.txt; cat paper/hc-5.data-description.txt | head -150; grep -n "openpyxl\|def cmd_\|venv\|matplotlib" tools/entry.py | head -30; ls ~/.cache 2>/dev/null; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hdc.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s10c.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3d.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s9b.png"
}
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

```
Launching skill: dataviz
```

**Message**

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b84c54a5a54a647f6b62ccbfb246f116/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
sed -n 1225,1330p paper/10.1038-nn.3904.txt; sed -n 100,107p claims/wang-2014.yaml; sed -n 75,106p claims/wang-2014.yaml; sed -n 1885,2100p paper/10.1038-nn.3904.txt | grep -n -i "figure 17" -A14; grep -n -i "amplipex\|RC elec\|wheel" paper/10.1038-nn.3904.txt | sed -n 1,60p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 150,400p paper/hc-5.data-description.txt; cd $TMPDIR; uv venv -q dev --python 3.13; uv pip install -q --python dev/bin/python -r $OLDPWD/entries/wang-2014/requirements.in matplotlib; cat > peek.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import hc5,io,numpy as np,scipy.io as sio,time
t=time.time()
for f in ["i01_maze06.005.tar.gz","i01_maze13.003.tar.gz"]:
    n,b=hc5.processed_bytes(f); print(f,len(b)/1e6,time.time()-t)
    d=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
    for k in ("Par","Laps","Track","Clu","Spike"):
        for fn in d[k]._fieldnames:
            a=np.asarray(getattr(d[k],fn))
            s=""
            if a.dtype.kind in "fiu" and a.size:
                u=np.unique(a[np.isfinite(a)] if a.dtype.kind=='f' else a); s=f"{u[:14]} n={len(u)} max={u[-1] if len(u) else None}"
            elif a.size<8: s=str(a)[:200]
            print("  ",k,fn,a.shape,a.dtype,s)
E
dev/bin/python -I peek.py $OLDPWD/entries/wang-2014; cd $OLDPWD; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

I'll map maze sections to positions and trial types on one session, so the arm runs can be defined for the count variant.

**Agent calls Bash**

```bash
P=$PWD; cd $TMPDIR; cat > peek2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import hc5,io,numpy as np,scipy.io as sio
f=sys.argv[2]
n,b=hc5.processed_bytes(f); print("####",f)
d=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
L,T,P=d["Laps"],d["Track"],d["Par"]
ms=L.MazeSection.astype(int); X=T.X if hasattr(T,"X") else T.xPix; Y=T.Y if hasattr(T,"Y") else T.yPix
print("BehavType",P.BehavType,"TrialType",P.TrialType)
print("MazeSectEnterLeft[1]",np.asarray(P.MazeSectEnterLeft[1]).tolist())
for s in range(14):
    q=(ms==s)&(X>1)
    if q.sum(): print("sec",s,"s=%.0f"%(q.sum()/1250),"x med %.0f [%.0f %.0f] y med %.0f [%.0f %.0f]"%(np.median(X[q]),*np.percentile(X[q],[5,95]),np.median(Y[q]),*np.percentile(Y[q],[5,95])), "linDist %.0f %.0f"%tuple(np.percentile(T.linDist[q],[5,95])), "lin-1 frac %.2f"%np.mean(T.linDist[q]<0))
nl=L.NLap.astype(int)
for lap in range(1,7):
    i=np.where(nl==lap)[0]; m=ms[i]; c=np.r_[0,np.where(np.diff(m))[0]+1]
    print("lap",lap,"tt",np.unique(L.TrialType[i]),"seq",[(int(m[k]),round((np.r_[c,len(m)][j+1]-k)/1250,1)) for j,k in enumerate(c)][:40])
    w=L.NLapCW[i]; ww=np.where(w>0)[0]; print("    wheel at s",(ww[0]/1250,ww[-1]/1250) if len(ww) else None, "speed>0 frac in wheel", np.mean(L.WhlSpeedCW[i][ww]>200) if len(ww) else None)
E
for f in i01_maze06.002 i01_maze13.003 i01_maze08.001 i01_maze15.002; do dev/bin/python -I peek2.py $P/entries/wang-2014 $f.tar.gz > pk_$f.txt 2>&1 & done; wait; cat pk_*; cd $P; date -u
```

```
#### i01_maze06.002.tar.gz
BehavType [0 1 1 1 1 1 1 1 1 1 1 2 1 1 1 1 1 1] TrialType [2 1 2 1 2 1 2 1 2 3 1 2 1 2 1 2 1 2]
MazeSectEnterLeft[1] [[163420, 164802], [164803, 165640], [0, 0], [165641, 166696], [0, 0], [166697, 167631], [0, 0], [167632, 182613], [0, 0], [182614, 183154], [183155, 214508], [192885, 193982], [188649, 214200]]
sec 0 s=0 x med 1041 [1041 1041] y med 259 [259 259] linDist 2301 2301 lin-1 frac 0.00
sec 1 s=19 x med 657 [368 938] y med 493 [471 520] linDist 126 696 lin-1 frac 0.00
sec 2 s=17 x med 88 [21 303] y med 499 [347 611] linDist 762 1132 lin-1 frac 0.00
sec 3 s=10 x med 92 [53 284] y med 172 [101 293] linDist 1186 1525 lin-1 frac 0.00
sec 4 s=9 x med 76 [10 277] y med 826 [671 915] linDist 1132 1526 lin-1 frac 0.00
sec 5 s=8 x med 560 [332 786] y med 109 [90 121] linDist 1573 2028 lin-1 frac 0.00
sec 6 s=6 x med 566 [335 799] y med 936 [911 956] linDist 1584 2049 lin-1 frac 0.00
sec 7 s=136 x med 1074 [914 1095] y med 167 [92 215] linDist 2158 2321 lin-1 frac 0.00
sec 8 s=119 x med 1079 [872 1099] y med 901 [798 955] linDist 2124 2320 lin-1 frac 0.00
sec 9 s=9 x med 1046 [1006 1068] y med 304 [266 351] linDist 4 2321 lin-1 frac 0.00
sec 10 s=2 x med 1043 [1006 1075] y med 733 [722 753] linDist 2265 2320 lin-1 frac 0.00
sec 11 s=268 x med 1025 [993 1096] y med 516 [399 661] linDist 0 66 lin-1 frac 0.01
sec 12 s=20 x med 1198 [1124 1225] y med 440 [403 492] linDist 0 0 lin-1 frac 0.00
sec 13 s=383 x med 1164 [1091 1197] y med 594 [539 619] linDist 0 0 lin-1 frac 0.00
lap 1 tt [2] seq [(1, np.float64(1.0)), (2, np.float64(1.5)), (3, np.float64(0.8)), (5, np.float64(0.7)), (7, np.float64(16.1)), (9, np.float64(0.4)), (11, np.float64(1.0)), (13, np.float64(0.7)), (11, np.float64(4.8)), (13, np.float64(0.0)), (11, np.float64(0.1)), (13, np.float64(0.2)), (11, np.float64(5.6)), (12, np.float64(0.6)), (13, np.float64(14.4)), (11, np.float64(1.0)), (13, np.float64(1.8)), (11, np.float64(0.2))]
    wheel at s (np.float64(35.2568), np.float64(50.
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
P=$PWD; cd $TMPDIR; nproc; free -g | head -2; uv pip install -q --python dev/bin/python isal && cat > inv.py <<'E'
import tarfile,time,urllib.request,hashlib,sys
from isal import igzip
U="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-5/"
class H:
    def __init__(s,f): s.f=f; s.h=hashlib.md5(); s.n=0
    def read(s,n=-1):
        b=s.f.read(n); s.h.update(b); s.n+=len(b); return b
f="i01_maze08.001.tar.gz"; t=time.time()
raw=H(urllib.request.urlopen(U+f)); g=igzip.IGzipFile(fileobj=raw,mode="rb")
tx={}
tf=tarfile.open(fileobj=g,mode="r|",bufsize=1<<20)
k=0
for m in tf:
    k+=1
    if m.name.endswith((".xml",".meta")): tx[m.name]=tf.extractfile(m).read().decode(errors="replace")
while raw.read(1<<20): pass
print(k,raw.n,raw.h.hexdigest(),time.time()-t)
print([l for l in urllib.request.urlopen(U+"checksums.md5").read().decode().splitlines() if "08.001" in l])
import re
for n,x in tx.items():
    print(n); a=x.split("<anatomicalDescription>")[1].split("</anatomicalDescription>")[0]
    for i,gp in enumerate(re.findall(r"<group>(.*?)</group>",a,re.S)): print(i+1,re.findall(r">(\d+)<",gp))
    s=x.split("<spikeDetection>")[1][:6000]
    for i,gp in enumerate(re.findall(r"<channels>(.*?)</channels>",s,re.S)): print("spk",i+1,re.findall(r">(\d+)<",gp))
    print(re.findall(r"<(?:description|notes|experimenters)>.*?</",x,re.S))
E
dev/bin/python -I inv.py; cd $P; date -u
```

```
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
Traceback (most recent call last):
  File "/tmp/claude-1001/inv.py", line 11, in <module>
    tf=tarfile.open(fileobj=g,mode="r|",bufsize=1<<20)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/tarfile.py", line 1984, in open
    t = cls(name, filemode, stream, **kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/tarfile.py", line 1860, in __init__
    self.firstmember = self.next()
                       ~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/tarfile.py", line 2889, in next
    raise e
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/tarfile.py", line 2862, in next
    tarinfo = self.tarinfo.fromtarfile(self)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/tarfile.py", line 1395, in fromtarfile
    return cls._fromtarfile(tarfile)
           ~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/tarfile.py", line 1402, in _fromtarfile
    buf = tarfile.fileobj.read(BLOCKSIZE)
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
P=$PWD; cd $TMPDIR; python3 - <<'E'
s=open('inv.py').read()
s=s.replace("""        b=s.f.read(n); s.h.update(b); s.n+=len(b); return b
""","""        b=s.f.read(n); s.h.update(b); s.n+=len(b); return b
    def readinto(s,b):
        d=s.read(len(b)); b[:len(d)]=d; return len(d)
""")
open('inv.py','w').write(s)
E
timeout 300 dev/bin/python -I inv.py; cd $P; date -u
```

```
115 2680726742 a5795d8a7239080094e550e1a8fb8a39 45.68783378601074
['a5795d8a7239080094e550e1a8fb8a39  i01_maze08.001.tar.gz']
i01_maze08_MS.001.xml
1 ['0', '4', '5', '6', '7']
2 ['8', '9', '10', '11', '12', '13', '14', '15']
3 ['16', '17', '18', '19', '20', '21', '22', '23']
4 ['24', '25', '26', '27', '28', '29', '30']
5 ['32', '33', '34', '35', '36', '37', '38', '39']
6 ['40', '41', '42', '43', '44', '45', '46', '47']
7 ['48', '49', '50', '52', '53', '54', '55']
8 ['56', '57', '58', '59', '60', '61', '62', '63']
9 ['64', '65', '66', '67', '68', '69', '70', '71']
10 ['72', '73', '74', '75', '76', '77', '78', '79']
11 ['80', '81', '82', '83']
12 ['90', '91', '92', '93', '94', '95', '96', '97']
13 ['98', '99', '100', '101']
spk 1 ['0', '4', '5', '6', '7']
spk 2 ['8', '9', '10', '11', '12', '13', '14', '15']
spk 3 ['16', '17', '18', '19', '20', '21', '22', '23']
spk 4 ['24', '25', '26', '27', '28', '29', '30']
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o "streamed in [0-9]* s" executed/wang-2014/reproduce_wang_2014.ipynb | head -20
cat > $TMPDIR/edit.py <<'E'
import re
p='entries/wang-2014/hc5.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)

# ---- docstring
rep('''  excitability, neurons in the network were activated randomly"); one
  process common''','''  excitability, neurons in the network were activated randomly"); one
  process common''') if False else None
i=s.index("  is run as a variant. sigma is read as"); j=s.index('from __future__')
s=s[:i]+'''  is run as a variant. "Driven by white noise with a standard deviation
  sigma = 5" does not say what has the standard deviation 5. It is read as
  the stationary standard deviation of the process (an assumption); the
  notebook also runs the other readings (SIGMA_READINGS): 5/sqrt(2), the
  stationary value of eta' = -eta/tau_n + sigma sqrt(1/tau_n) xi; 0.354,
  that of tau_n eta' = -eta + sigma xi with xi redrawn at each 0.1 ms step;
  and 35.4, that of tau_n eta' = -eta + sigma xi with xi white in seconds.
- Model measures. The claims file fixes them in the criterion (its text says
  the paper gives none for the model): the bump's position is the population
  vector angle; within each theta cycle (the cycles of the theta input) the
  bump's displacement is measured between the first and last time the
  population rate is at least half its peak in that cycle; a unit's field
  is the time over which its rate, smoothed with a boxcar one theta cycle
  long, stays at or above half its peak. "Half its peak" is read two ways,
  both reported: (a) the run that contains the unit's peak over the whole
  simulation (one field per unit), and (b) every run above half that peak
  (a unit may pass through the bump several times as it travels round the
  ring). The theta modulation of the population rate (the ratio of the
  population rate's minimum to its maximum, per cycle) tells whether the
  activity is chunked into theta cycles at all.
- The paper's figures do plot model measures, without a definition of the
  field's edge: firing field duration (Supplementary Fig. 9g, top, and 10f),
  the ratio of theta sequence speed to field sequence speed (Supplementary
  Fig. 9b, right, and 9g, bottom), and speed and coherence against DC and
  noise (Supplementary Fig. 10c). For comparison, not for the outcome,
  model_measures also gives the field at edges of 20, 10 and 5% of the peak
  and the theta sequence speed (displacement over the time between the two
  half-peak times of the cycle).
- Cell counts (count_cells): Online Methods, "Episode cell firing fields"
  and "Firing fields of place cells in the alternation task"; the constants
  and the choices made for this rat's maze are listed at the function.
"""
'''+s[j:]
rep("import io\nimport re\n","import hashlib\nimport io\nimport re\n")

# ---- inventory with md5
rep('''def open_stream(fname''','''class _Hashed:
    """A readable stream that hashes and counts the bytes read through it."""

    def __init__(self, f):
        self.f, self.md5, self.n = f, hashlib.md5(), 0

    def read(self, n=-1):
        b = self.f.read(n)
        self.md5.update(b)
        self.n += len(b)
        return b

    def readinto(self, buf):
        b = self.read(len(buf))
        buf[: len(b)] = b
        return len(b)


def open_stream(fname''')
rep('''    Keeps nothing large in memory."""
    t0 = time.time()
    members, texts = [], {}
    tf = open_stream(fname)
''','''    The MD5 of the compressed bytes is computed as they stream, to be compared
    with the data set's checksums.md5. Keeps nothing large in memory. isal
    (igzip) decompresses, faster than Python's gzip."""
    from isal import igzip
    t0 = time.time()
    members, texts = [], {}
    raw = _Hashed(urllib.request.urlopen(BUCKET + fname))
    tf = tarfile.open(fileobj=igzip.IGzipFile(fileobj=raw, mode="rb"), mode="r|", bufsize=1 << 20)
''')
rep('''    xml = next((v for k, v in texts.items()''','''    while raw.read(1 << 20):  # anything after the end of the archive
        pass
    xml = next((v for k, v in texts.items()''')
rep('''file=fname, seconds=time.time() - t0, members''','''file=fname, seconds=time.time() - t0, md5=raw.md5.hexdigest(), n_bytes=raw.n, members''')

# ---- session: keep what the counts use
rep('''            spike_x=g(S, "X", "xPix"),''','''            maze_section=L.MazeSection.astype(np.int16), nlap=L.NLap.astype(int),
            spike_x=g(S, "X", "xPix"),''')

# ---- model
i=s.index("def simulate("); j=s.index("def model_measures(")
s=s[:i]+'''SIGMA_READINGS = {  # stationary s.d. of eta under each reading of "standard deviation sigma = 5"
    "5 (stationary s.d.)": 5.0,
    "5/sqrt(2)": 5.0 / np.sqrt(2),
    "0.354 (per 0.1 ms step)": 5.0 * np.sqrt(1e-4 / (2 * 0.01)),
    "35.4 (white in s)": 5.0 / np.sqrt(2 * 0.01),
}


def simulate_batch(conds, T=10.0, dt=1e-4, N=100, tau=0.01, J1=15.0, J0=30.0, tau_R=0.1, tau_F=0.3,
                   U=0.05, g=1.5, k=2.5, delta=0.2, tau_n=0.01, rec_dt=1e-3):
    """Euler integration of Supplementary Modeling equations 1-3 (1D ring) for
    several conditions at once; each has its own random generator, so a
    condition's result does not depend on what it is run with.

    tau m' = -m + g[I_R + I_E]+, I_R = (1/N) sum W m x u,
    W = J1 exp(k cos(theta - theta' - delta)) / I0(k) - J0,
    x' = (1 - x)/tau_R - u x m, u' = (U - u)/tau_F + U (1 - u) m,
    I_E = I + I_theta cos(2 pi f t) + I_L cos(theta - theta_ext(t)) + eta(t),
    theta_ext(t) = cue_speed * t.
    conds: dicts with any of I, I_theta, I_L, f_theta, cue_speed, sigma (the
    stationary s.d. of eta), noise ("unit", the adopted reading, or "common")
    and seed. Returns rates (Hz), conditions x time (every rec_dt) x units."""
    from scipy.special import i0
    base = dict(I=2.0, I_theta=0.0, I_L=0.0, f_theta=7.0, cue_speed=2 * np.pi / 5, sigma=5.0, noise="unit", seed=0)
    C = [{**base, **c} for c in conds]
    B = len(C)
    col = lambda name: np.array([c[name] for c in C], float)
    I, It, IL, f, v, sig = (col(n) for n in ("I", "I_theta", "I_L", "f_theta", "cue_speed", "sigma"))
    rngs = [np.random.default_rng(c["seed"]) for c in C]
    size = [N if c["noise"] == "unit" else 1 for c in C]
    th = 2 * np.pi * np.arange(N)[:, None] / N
    W = (J1 * np.exp(k * np.cos(th - th.T - delta)) / i0(k) - J0) / N
    m = np.column_stack([1.0 + 0.1 * r.random(N) for r in rngs])
    x, u, eta = np.ones((N, B)), np.full((N, B), U), np.zeros((N, B))
    a = np.exp(-dt / tau_n)
    b = sig * np.sqrt(1 - a * a)
    nstep, every, chunk = int(round(T / dt)), int(round(rec_dt / dt)), 500
    R = np.empty((B, nstep // every, N), np.float32)
    has_cue = np.any(IL != 0)
    for s in range(nstep):
        if s % chunk == 0:
            nc = min(chunk, nstep - s)
            Z = np.empty((nc, N, B))
            for j, r in enumerate(rngs):
                Z[:, :, j] = r.standard_normal((nc, size[j]))
            Z *= b
        t = s * dt
        ux = u * x
        ux *= m
        cur = W @ ux + eta + (I + It * np.cos(2 * np.pi * f * t))
        if has_cue:
            cur += IL * np.cos(th - v * t)
        m_new = m + dt / tau * (g * np.maximum(cur, 0.0) - m)
        x += dt * ((1 - x) / tau_R - ux)
        u += dt * ((U - u) / tau_F + U * (1 - u) * m)
        m = m_new
        eta = a * eta + Z[s % chunk]
        if s % every == 0:
            R[:, s // every] = m.T
    return R


def simulate(T=10.0, dt=1e-4, **cond):
    """One condition of simulate_batch; returns time x units."""
    return simulate_batch([cond], T=T, dt=dt)[0]


'''+s[j:]
rep('''    sweeps, mod = [], []
''','''    sweeps, speeds, mod = [], [], []
''')
rep('''        sweeps.append(upos[sl][act[-1]] - upos[sl][act[0]] if (tt.max() > 0 and len(act) > 1) else np.nan)
''','''        ok = tt.max() > 0 and len(act) > 1
        sweeps.append(upos[sl][act[-1]] - upos[sl][act[0]] if ok else np.nan)
        speeds.append(sweeps[-1] / ((act[-1] - act[0]) * rec_dt) if ok else np.nan)
''')
rep('''    peak_field, all_runs = [], []
''','''    peak_field, all_runs = [], []
    edge = {0.2: [], 0.1: [], 0.05: []}
''')
rep('''        peak_field.append(dur[j[0]])
''','''        peak_field.append(dur[j[0]])
        for q in edge:
            lo = np.where(r < q * r.max())[0]
            left, right = lo[lo < ip], lo[lo > ip]
            edge[q].append(((right[0] if len(right) else len(r)) - (left[-1] + 1 if len(left) else 0)) * rec_dt)
''')
rep('''        drift_rad_s=float(drift),
''','''        drift_rad_s=float(drift),
        # slope of the position sample by sample: unlike drift_rad_s it does not
        # wrap when the bump covers more than half the ring in one window
        fast_drift_rad_s=float(np.polyfit(np.arange(len(upos)) * rec_dt, upos, 1)[0]),
        sweep_speed_rad_s=float(np.nanmedian(speeds)),
''')
rep('''        field_all_cycles=float(np.median(all_runs) * f_cycle),
    )
''','''        field_all_cycles=float(np.median(all_runs) * f_cycle),
        **{f"field_{int(100 * q)}pct_s": float(np.median(v)) for q, v in edge.items()},
    )
    out["speed_ratio"] = out["sweep_speed_rad_s"] / drift if drift else np.nan
''')
# ---- cell counts
s=s.rstrip()+'''


# ------------------------------------------- cell counts (variant, rat i01)

# Online Methods, "Episode cell firing fields" (default values)
SMOOTH_S = 0.075       # "smoothed with a Gaussian function (s.d. = 75 ms)"
MIN_RATE, TH_P2M = 0.1, 3.0   # "FRm >= 0.1 Hz"; "Thp2m = 3" (read as FRp2m >= 3, claims file)
TH_HI, TH_LO = 0.9, 0.3       # "Thl = 0.3*FRm, and Thh = 0.9*FRm"
MAX_FIELD_S, MIN_SPK_PER_TRIAL, MIN_TRIAL_FRAC = 4.0, 2.0, 0.4
WHEEL_S = 10.0         # "the 9 or 10 s of running before the doors opened"; rat i01 ran longer
MARGINS_S = (0.5, 1.0)  # "small" field margin: the claims file's readings
EC_SHANKS = (1, 2, 3, 4)  # .xml groups 1-4 hold channels 0-31, the descriptor's "Right EC: channels 1-32"


def has_field(trials, dur_s, margin_s, fs=FS):
    """Whether one neuron has a firing field on one trajectory.

    trials: one array of spike times (s from onset) per trial; dur_s: the
    length of each trial. The rate is the smoothed spike count over trials
    divided, at each time, by the number of trials still running; times
    reached by fewer than half of the trials are not used."""
    from scipy.ndimage import gaussian_filter1d
    nt = len(trials)
    dur_s = np.asarray(dur_s)
    n = int(np.median(dur_s) * fs)
    if nt == 0 or n < 2:
        return False
    cnt = np.zeros(n)
    for tr in trials:
        i = (np.asarray(tr) * fs).astype(int)
        np.add.at(cnt, i[(i >= 0) & (i < n)], 1)
    occ = (dur_s[:, None] * fs > np.arange(n)[None]).sum(0)
    rate = gaussian_filter1d(cnt, SMOOTH_S * fs, mode="nearest") / occ * fs
    frm = rate.mean()
    if frm < MIN_RATE or rate.max() < TH_P2M * frm:
        return False
    for a, b in zip(*_runs(rate >= TH_P2M * frm)):
        edges = []
        for step, start in ((-1, a), (1, b - 1)):
            seg = rate[start::step]
            hi, lo = np.where(seg < TH_HI * frm)[0], np.where(seg < TH_LO * frm)[0]
            if len(lo) == 0 or (lo[0] - hi[0]) / fs > margin_s:
                break
            edges.append(start + step * lo[0])
        if len(edges) < 2 or (edges[1] - edges[0]) / fs > MAX_FIELD_S:
            continue
        inside = np.array([np.sum((np.asarray(tr) * fs >= edges[0]) & (np.asarray(tr) * fs <= edges[1])) for tr in trials])
        if inside.mean() >= MIN_SPK_PER_TRIAL and np.mean(inside > 0) >= MIN_TRIAL_FRAC:
            return True
    return False


def count_cells(s: dict) -> list[dict]:
    """Episode and place cells of one alternation session of rat i01.

    Units: Clu.isIntern == 0 (the data set's label), all shanks or CA1 only.
    Episode fields: the first WHEEL_S seconds of each wheel run (Laps.NLapCW),
    split by the arm entered next. Place fields: this maze is a figure of
    eight (stem, side arm, return arm to the water area, then the wheel), so
    there is no inbound run on the arm; a maze run goes from entering the stem
    (Laps.MazeSection 1), or in a second reading the side arm (3 or 4), to
    entering the water area (7 or 8). The two arms are the trajectories. The
    section numbers were read from the tracked positions, since the files do
    not describe them. All laps are used, errors included."""
    ms, nlap, cw = s["maze_section"], s["nlap"], s["nlap_cw"]
    runs = {"stem": {3: [], 4: []}, "arm": {3: [], 4: []}}
    side_of_lap, lap_start = {}, {}
    for lap in range(1, nlap.max() + 1):
        i = np.where(nlap == lap)[0]
        sec = ms[i]
        side = np.where((sec == 3) | (sec == 4))[0]
        water = np.where((sec == 7) | (sec == 8))[0]
        stem = np.where(sec == 1)[0]
        lap_start[lap] = i[0]
        if not len(side):
            continue
        sd = int(sec[side[0]])
        side_of_lap[lap] = sd
        water = water[water > side[0]]
        if len(water):
            runs["arm"][sd].append((i[side[0]], i[water[0]]))
            if len(stem) and stem[0] < side[0]:
                runs["stem"][sd].append((i[stem[0]], i[water[0]]))
    wheel = {3: [], 4: []}
    n_unassigned = 0
    for a, b in zip(*_runs(cw > 0)):
        nxt = int(nlap[a]) + 1  # the wheel run ends the lap; the next lap holds the choice
        if nxt in side_of_lap:
            wheel[side_of_lap[nxt]].append((a, min(b, a + int(WHEEL_S * FS))))
        else:
            n_unassigned += 1
    res, clu = s["res"] - 1, s["totclu"]
    order = np.argsort(clu, kind="stable")
    res, clu = res[order], clu[order]
    units = [(c + 1, sh) for c, (sh, it) in enumerate(zip(s["clu_shank"], s["clu_isintern"])) if it == 0]
    def fields(trajs, margin):
        got = {}
        for c, sh in units:
            t = np.sort(res[np.searchsorted(clu, c): np.searchsorted(clu, c, "right")])
            got[c, sh] = [has_field([(t[np.searchsorted(t, a): np.searchsorted(t, b)] - a) / FS for a, b in tr],
                                    [(b - a) / FS for a, b in tr], margin) for tr in trajs.values()]
        return got
    rows = []
    for margin in MARGINS_S:
        ep = fields(wheel, margin)
        pl = {k: fields(v, margin) for k, v in runs.items()}
        for region in ("all shanks", "CA1 shanks"):
            keep = [u for u in units if region == "all shanks" or u[1] not in EC_SHANKS]
            for maze in ("stem", "arm"):
                rows.append(dict(
                    file=s["file"].replace(".tar.gz", ""), margin_s=margin, units=region, maze_run=maze, n_units=len(keep),
                    wheel_runs=(len(wheel[3]), len(wheel[4])), wheel_runs_unassigned=n_unassigned,
                    maze_runs=(len(runs[maze][3]), len(runs[maze][4])),
                    episode_a=sum(any(ep[u]) for u in keep), episode_b=sum(sum(ep[u]) for u in keep),
                    place_a=sum(any(pl[maze][u]) for u in keep), place_b=sum(sum(pl[maze][u]) for u in keep)))
    return rows
'''
rep('''    s = load_session(fname)
    n = len(s["eeg"])
''','''    s = load_session(fname)
    n = len(s["eeg"])
    counts = count_cells(s) if s["task"] == "LRalternation" else []
''')
rep('''    out["res_range"] =''','''    out["cell_counts"] = counts
    out["res_range"] =''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit.py && printf 'h5py\nisal\nmatplotlib\nnumpy\npandas\nscipy\n' > entries/wang-2014/requirements.in; sed -n 18,75p entries/wang-2014/hc5.py
```

```
streamed in 1799 s
streamed in 140 s
streamed in 96 s
streamed in 114 s
streamed in 47 s
streamed in 160 s
streamed in 135 s
streamed in 456 s
streamed in 235 s
streamed in 359 s
streamed in 427 s
streamed in 109 s
streamed in 154 s
streamed in 1234 s
  explained); it is used here only to describe the sessions, not to test a
  claim. DELTA_BAND (2-4 Hz) for a theta/delta ratio is a standard choice.
- Model equations and parameters: Supplementary Modeling, equations 1-3,
  "The network parameters used are: tau = 10 ms, J1 = 15, J0 = 30,
  tau_R = 0.1 s, tau_F = 0.3 s, U = 0.05, g = 1.5, k = 2.5, delta = 0.2 rad,
  N = 100", the Ornstein-Uhlenbeck noise "with a time constant of 10ms driven
[... 52 more lines not kept]
```

**Agent**

Decompression wasn't the bottleneck: 45 s alone against 47 s before. I'll check whether it's per-connection bandwidth, and validate the batched model against the old one at the same time.

**Agent calls Bash**

```bash
P=$PWD; cd $TMPDIR; cat > net.py <<'E'
import urllib.request as u,time
from concurrent.futures import ThreadPoolExecutor
U="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-5/i01_maze8.006.tar.gz"
def g(i,n=50_000_000):
    r=u.Request(U,headers={"Range":f"bytes={i*n}-{(i+1)*n-1}"}); d=u.urlopen(r); k=0
    while (b:=d.read(1<<20)): k+=len(b)
    return k
for w in (1,4,8,16):
    t=time.time()
    with ThreadPoolExecutor(w) as e: s=sum(e.map(g,range(w*2)))
    print(w,"conns",round(s/1e6/(time.time()-t)),"MB/s")
E
cat > mod.py <<'E'
import sys,os; os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,sys.argv[1]); import hc5,time,numpy as np
t=time.time(); C=[dict(I=2,I_theta=30,f_theta=7,seed=s,noise=n) for n in("unit","common") for s in range(5)]+[dict(I=2,seed=s) for s in range(5)]
R=hc5.simulate_batch(C); print("batch 15:",time.time()-t)
for i in (0,1,2,3,4,5,10):
    m=hc5.model_measures(R[i],7); print({k:round(v,3) for k,v in m.items()})
print("mean field cyc unit",np.mean([hc5.model_measures(R[i],7)["field_peak_cycles"] for i in range(5)]))
t=time.time(); hc5.simulate_batch(C*6,T=1); print("batch 90, 1 s:",time.time()-t)
E
dev/bin/python -I net.py; dev/bin/python -I mod.py $P/entries/wang-2014; cd $P; date -u
```

```
1 conns 31 MB/s
4 conns 131 MB/s
8 conns 253 MB/s
16 conns 487 MB/s
batch 15: 3.49698543548584
{'mean_rate_hz': 8.129, 'cycle_s': 0.143, 'pop_min_over_max': 0.002, 'bump_concentration': 0.843, 'sweep_rad': 0.473, 'frac_cycles_forward': 1.0, 'drift_rad_s': 3.064, 'fast_drift_rad_s': 12.454, 'sweep_speed_rad_s': 3.33, 'field_peak_s': 0.422, 'field_peak_cycles': 2.958, 'field_all_s': 0.418, 'field_all_cycles': 2.926, 'field_20pct_s': 0.591, 'field_10pct_s': 0.712, 'field_5pct_s': 0.837, 'speed_ratio': 1.087}
{'mean_rate_hz': 8.131, 'cycle_s': 0.143, 'pop_min_over_max': 0.002, 'bump_concentration': 0.84, 'sweep_rad': 0.446, 'frac_cycles_forward': 0.984, 'drift_rad_s': 3.02, 'fast_drift_rad_s': 7.37, 'sweep_speed_rad_s': 3.127, 'field_peak_s': 0.427, 'field_peak_cycles': 2.992, 'field_all_s': 0.426, 'field_all_cycles': 2.986, 'field_20pct_s': 0.674, 'field_10pct_s': 0.8, 'field_5pct_s': 0.849, 'speed_ratio': 1.035}
{'mean_rate_hz': 8.144, 'cycle_s': 0.143, 'pop_min_over_max': 0.002, 'bump_concentration': 0.841, 'sweep_rad': 0.442, 'frac_cycles_forward': 1.0, 'drift_rad_s': 2.841, 'fast_drift_rad_s': 11.616, 'sweep_speed_rad_s': 3.113, 'field_peak_s': 0.446, 'field_peak_cycles': 3.122, 'field_all_s': 0.433, 'field_all_cycles': 3.031, 'field_20pct_s': 0.696, 'field_10pct_s': 0.82, 'field_5pct_s': 0.952, 'speed_ratio': 1.096}
{'mean_rate_hz': 8.118, 'cycle_s': 0.143, 'pop_min_over_max': 0.002, 'bump_concentration': 0.841, 'sweep_rad': 0.461, 'frac_cycles_forward': 0.968, 'drift_rad_s': 3.023, 'fast_drift_rad_s': 8.833, 'sweep_speed_rad_s': 3.22, 'field_peak_s': 0.423, 'field_peak_cycles': 2.961, 'field_all_s': 0.421, 'field_all_cycles': 2.947, 'field_20pct_s': 0.599, 'field_10pct_s': 0.73, 'field_5pct_s': 0.852, 'speed_ratio': 1.065}
{'mean_rate_hz': 8.127, 'cycle_s': 0.143, 'pop_min_over_max': 0.002, 'bump_concentration': 0.84, 'sweep_rad': 0.439, 'frac_cycles_forward': 0.968, 'drift_rad_s': 3.013, 'fast_drift_rad_s': 5.239, 'sweep_speed_rad_s': 3.042, 'field_peak_s': 0.43
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
P=$PWD; cat > $TMPDIR/edit2.py <<'E'
p='entries/wang-2014/hc5.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''def model_measures(R, f_cycle, rec_dt=1e-3, burn=1.0, cue_speed=None):
    """Measures of the claims file's criterion (see the module docstring).
''','''def model_measures(R, f_cycle, rec_dt=1e-3, burn=1.0, cue_speed=None, start_at="trough"):
    """Measures of the claims file's criterion (see the module docstring).

    Cycles run from trough to trough of the theta input I_theta cos(2 pi f t),
    so that the burst of activity around its peak lies inside one window.
    start_at="peak" gives windows that begin at the peak and cut each burst in
    two; it was used before round 1 of verification and is kept only to show
    what the correction changes.
''')
rep('''    L = int(round(1 / f_cycle / rec_dt))
    ncyc = len(R) // L
''','''    L = int(round(1 / f_cycle / rec_dt))
    # burn is a whole number of cycles for 7 and 8 Hz, but not for every frequency run
    phase = (burn * f_cycle + (0.5 if start_at == "trough" else 0.0)) % 1.0
    first = ((1.0 - phase) % 1.0) / f_cycle
    ncyc = int((len(R) * rec_dt - first) * f_cycle + 1e-9)
    edges_i = np.round((first + np.arange(ncyc + 1) / f_cycle) / rec_dt).astype(int)
''')
rep("        sl = slice(c * L, (c + 1) * L)\n","        sl = slice(edges_i[c], edges_i[c + 1])\n")
rep('''zc = np.array([(R[c * L:(c + 1) * L] * np.exp(1j * th)).sum() for c in range(ncyc)])''','''zt = (R * np.exp(1j * th)).sum(1)
    zc = np.array([zt[edges_i[c]:edges_i[c + 1]].sum() for c in range(ncyc)])''')
rep("np.polyfit(np.arange(ncyc) * L * rec_dt, wpos, 1)","np.polyfit(np.arange(ncyc) / f_cycle, wpos, 1)")
rep('''    edge = {0.2: [], 0.1: [], 0.05: []}
''','''    field_edges = {0.2: [], 0.1: [], 0.05: []}
''')
rep("for q in edge:","for q in field_edges:"); rep("edge[q].append","field_edges[q].append"); rep("in edge.items()","in field_edges.items()")
# ranged reader
rep('''class _Hashed:''','''class _Ranged:
    """An S3 object read forward through parallel range requests (one connection
    gives about 30 MB/s). Parts are fetched ahead and returned in order; at most
    `ahead` parts of 16 MB are in memory."""

    def __init__(self, fname, ahead=6, part=16 << 20):
        from concurrent.futures import ThreadPoolExecutor
        self.url = BUCKET + fname
        with urllib.request.urlopen(urllib.request.Request(self.url, method="HEAD")) as r:
            self.size = int(r.headers["Content-Length"])
        self.part, self.ahead, self.next = part, ahead, 0
        self.pool, self.queue, self.buf, self.pos = ThreadPoolExecutor(ahead), [], b"", 0

    def _get(self, start):
        end = min(start + self.part, self.size)
        for attempt in range(4):
            try:
                req = urllib.request.Request(self.url, headers={"Range": f"bytes={start}-{end - 1}"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    b = r.read()
                if len(b) == end - start:
                    return b
            except OSError:
                pass
            time.sleep(2 ** attempt)
        raise OSError(f"could not read bytes {start}-{end} of {self.url}")

    def read(self, n=-1):
        assert n >= 0, "forward reads of a given size only"
        if self.pos == len(self.buf):
            while len(self.queue) < self.ahead and self.next < self.size:
                self.queue.append(self.pool.submit(self._get, self.next))
                self.next += self.part
            if not self.queue:
                return b""
            self.buf, self.pos = self.queue.pop(0).result(), 0
        b = self.buf[self.pos: self.pos + n]
        self.pos += len(b)
        return b

    def close(self):
        self.pool.shutdown(wait=True, cancel_futures=True)


class _Hashed:''')
i=s.index("def open_stream("); j=s.index("def read_text(")
s=s[:i]+'''def open_stream(fname: str):
    """Open one tar.gz of the bucket as a forward-only stream. Returns the tar
    and the hashed raw stream (close raw.f when stopping early). isal (igzip)
    decompresses, faster than Python's gzip."""
    from isal import igzip
    raw = _Hashed(_Ranged(fname))
    return tarfile.open(fileobj=igzip.IGzipFile(fileobj=raw, mode="rb"), mode="r|", bufsize=1 << 20), raw


'''+s[j:]
rep(''' Keeps nothing large in memory. isal
    (igzip) decompresses, faster than Python's gzip."""
    from isal import igzip
''',''' Keeps nothing large in memory."""
''')
rep('''    raw = _Hashed(urllib.request.urlopen(BUCKET + fname))
    tf = tarfile.open(fileobj=igzip.IGzipFile(fileobj=raw, mode="rb"), mode="r|", bufsize=1 << 20)
''','''    tf, raw = open_stream(fname)
''')
rep('''        pass
    xml = next''','''        pass
    raw.f.close()
    xml = next''')
rep('''    tf = open_stream(fname)
    for m in tf:
        if re.search(r"_BehavElectrData(LFP)?\\.mat$", m.name):
            return m.name, tf.extractfile(m).read()
''','''    tf, raw = open_stream(fname)
    try:
        for m in tf:
            if re.search(r"_BehavElectrData(LFP)?\\.mat$", m.name):
                return m.name, tf.extractfile(m).read()
    finally:
        raw.f.close()
''')
rep('''``r|gz`` over an HTTP response)''','''``r|`` over parallel range requests)''')
# boundary reading for has_field
rep('''def has_field(trials, dur_s, margin_s, fs=FS):''','''def has_field(trials, dur_s, margin_s, edge_ok=False, fs=FS):''')
rep('''    reached by fewer than half of the trials are not used."""''','''    reached by fewer than half of the trials are not used. edge_ok: whether a
    field may run to the start or end of the profile, where the rate has not
    been seen to fall below Thl (the Methods do not say)."""''')
rep('''            if len(lo) == 0 or (lo[0] - hi[0]) / fs > margin_s:
                break
''','''            if len(lo) == 0 and edge_ok:
                edges.append(start + step * (len(seg) - 1))
                continue
            if len(lo) == 0 or (lo[0] - hi[0]) / fs > margin_s:
                break
''')
rep("def fields(trajs, margin):","def fields(trajs, margin, edge_ok):")
rep("margin) for tr in trajs.values()]","margin, edge_ok) for tr in trajs.values()]")
rep('''    for margin in MARGINS_S:
        ep = fields(wheel, margin)
        pl = {k: fields(v, margin) for k, v in runs.items()}
''','''    for margin, edge_ok in [(mg, e) for mg in MARGINS_S for e in (False, True)]:
        ep = fields(wheel, margin, edge_ok)
        pl = {k: fields(v, margin, edge_ok) for k, v in runs.items()}
''')
rep("margin_s=margin, units=region","margin_s=margin, edge_ok=edge_ok, units=region")
open(p,'w').write(s)
E
python3 $TMPDIR/edit2.py
cd $TMPDIR
cat > t1.py <<'E'
import sys,os; os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,sys.argv[1]); import hc5,numpy as np,pandas as pd
v=2*np.pi/5
C={"th/no":(dict(I_theta=30,f_theta=7),7),"no/no":(dict(),7),"th/cue v":(dict(I_theta=30,f_theta=8,I_L=5,cue_speed=v),8),"no/cue v":(dict(I_L=5,cue_speed=v),8),
"th/cue v/2":(dict(I_theta=30,f_theta=8,I_L=5,cue_speed=v/2),8),"th/cue 2v":(dict(I_theta=30,f_theta=8,I_L=5,cue_speed=2*v),8),"no/cue 2v":(dict(I_L=5,cue_speed=2*v),8),"I10":(dict(I=10),7)}
J=[(k,n,s) for k in C for n in("unit","common") for s in range(5)]
R=hc5.simulate_batch([dict(**C[k][0],noise=n,seed=s) for k,n,s in J])
rows=[dict(c=k,n=n,w=w,**hc5.model_measures(r,C[k][1],start_at=w)) for (k,n,s),r in zip(J,R) for w in("peak","trough")]
print(pd.DataFrame(rows).groupby(["n","c","w"],sort=False)[["pop_min_over_max","frac_cycles_forward","sweep_rad","sweep_speed_rad_s","drift_rad_s","speed_ratio","field_peak_cycles","field_20pct_s","field_10pct_s","field_5pct_s","bump_concentration"]].mean().round(3).to_string())
E
cat > t2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import hc5,time,pandas as pd
t=time.time()
if sys.argv[2]=="inv":
    d=hc5.inventory("i01_maze08.001.tar.gz"); print(d["seconds"],d["md5"],len(d["members"]))
else:
    s=hc5.load_session("i01_maze06.002.tar.gz"); t1=time.time(); print("load",t1-t); r=hc5.count_cells(s); print("count",time.time()-t1); print(pd.DataFrame(r).to_string())
E
A=$P/entries/wang-2014; dev/bin/python -I t1.py $A > o1 2>&1 & dev/bin/python -I t2.py $A inv > o2 2>&1 & dev/bin/python -I t2.py $A cnt > o3 2>&1 & wait; cat o1 o2 o3; cd $P; date -u
```

```
pop_min_over_max  frac_cycles_forward  sweep_rad  sweep_speed_rad_s  drift_rad_s  speed_ratio  field_peak_cycles  field_20pct_s  field_10pct_s  field_5pct_s  bump_concentration
n      c          w                                                                                                                                                                                       
unit   th/no      peak               0.002                0.984      0.452              3.143        2.988        1.052              3.015          0.648          0.774         0.871               0.841
                  trough             0.002                1.000      0.714             13.540        2.987        4.536              3.015          0.648          0.774         0.871               0.841
common th/no      peak               0.001                1.000      0.422              2.974        3.039        0.979              2.880          0.596          0.714         0.839               0.852
                  trough             0.001                1.000      0.703             13.473        3.036        4.437              2.880          0.596          0.714         0.839               0.852
unit   no/no      peak               0.776                0.606      2.245             10.536        0.618       18.835              1.331          0.569          1.380         3.463               0.188
                  trough             0.773                0.558      2.183              8.835        0.616        2.181              1.331          0.569          1.380         3.463               0.188
common no/no      peak               0.033                0.870      0.295              4.003        2.336        1.728              1.970          3.317          8.997         9.000               0.000
                  trough             0.035                0.865      0.280              3.662        2.327        1.589              1.970          3.317          8.997         9.000               0.
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb1.py <<'E'
import json
p='entries/wang-2014/reproduce_wang_2014.ipynb'; nb=json.load(open(p)); C=nb['cells']
assert len(C)==32
S=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(keepends=True)
def rep(i,a,b):
    s=S(i); assert s.count(a)==1,(i,s.count(a),a[:60]); put(i,s.replace(a,b))
import uuid
def new(kind,t,tag=None):
    c=dict(cell_type=kind,id=uuid.uuid4().hex[:8],metadata=({'tags':[tag]} if tag else {}),source=t.strip('\n').splitlines(keepends=True))
    if kind=='code': c.update(outputs=[],execution_count=None)
    return c
rep(1,"import pandas as pd\n","import pandas as pd\nimport matplotlib.pyplot as plt\n")
# inventory
rep(6,'''    INV = {d["file"]: d for d in ex.map(hc5.inventory, hc5.FILES)}
print(f"inventory streamed in {time.time() - t:.0f} s")''','''    size = dict(zip(files.key.str.replace("hc-5/", ""), files.size_gb))  # largest first, to balance the workers
    INV = {d["file"]: d for d in ex.map(hc5.inventory, sorted(hc5.FILES, key=lambda f: -size[f]))}
print(f"inventory streamed in {time.time() - t:.0f} s")
same = {f: INV[f]["md5"] == md5[f] for f in hc5.FILES}
print(f"MD5 of the streamed bytes equals checksums.md5 for {sum(same.values())} of {len(same)} archives; not for:",
      [f for f, v in same.items() if not v] or "none")''')
# theta
s=S(13); put(13,s+'''
print("\\ntheta/delta with the running mask shifted in time (s); 0 is unshifted:")
print(pd.DataFrame([dict(file=f.replace(".tar.gz", ""), **{str(sh): round(v["theta_delta"], 2) if v else np.nan
      for sh, v in sorted({0: SUM[f]["theta_run"], **SUM[f]["theta_run_shifted"]}.items())}) for f in hc5.FILES]).to_string(index=False))
print("\\nrunning windows behind each third's theta/delta:")
print({f.replace(".tar.gz", ""): [x["n_windows"] if x else 0 for x in SUM[f]["theta_run_thirds"]] for f in hc5.FILES})
''')
C15b=new('code','''
# What each session's own files say about how it was recorded (nothing states an injection status)
rows = []
for f in hc5.FILES:
    d, s = INV[f], SUM[f]
    meta = " ".join(v for k, v in d["texts"].items() if k.endswith(".meta"))
    system = re.findall(r"^\\s*(System[^\\n]*)", meta, re.M)
    w = s["wheel_run_s"]
    rows.append(dict(file=f.replace(".tar.gz", ""), acquisition=" / ".join(sorted({x.strip() for x in system})) or "not stated",
                     descriptor=DESCRIPTOR[f], wheel_runs_s=f"{min(w)}-{max(w)}" if w else "none",
                     xml_description=d["xml_description"], xml_notes=d["xml_notes"]))
print(pd.DataFrame(rows).to_string(index=False))
''','sanity')
CNT_md=new('markdown','''
### Variant: episode and place cells of rat i01 (`cells-per-recording`)

> On average per recording the paper isolated 42.8, 15 and 16.38 episode cells and 19.6, 11 and
> 10.33 place cells in rats 1, 2 and 3.

The claim is blocked: its counts are of three other rats. The same detection can be run on rat i01,
as a description of the data set only. `hc5.count_cells` uses the default parameters of Online Methods,
"Episode cell firing fields". Rows give every reading: the field margin called "small" (at most 0.5 or
1 s); whether a field may run to the edge of the profile (`edge_ok`), which the Methods do not say; all
shanks or CA1 only; and maze runs from the stem or from the side arm. Count (a) takes a neuron once,
(b) each neuron and trajectory. The first 10 s of each wheel run are used, although this rat ran longer,
and this figure-of-eight maze has no inbound arm run.
''')
CNT=new('code','''
CC = pd.DataFrame([r for f in hc5.FILES for r in SUM[f]["cell_counts"]])
base = CC[(CC.margin_s == 0.5) & ~CC.edge_ok & (CC.units == "CA1 shanks") & (CC.maze_run == "stem")]
print("per session, one reading (CA1, margin 0.5 s, runs from the stem):")
print(base.drop(columns=["margin_s", "edge_ok", "units", "maze_run"]).to_string(index=False))
keys = ["margin_s", "edge_ok", "units", "maze_run"]
M = CC.groupby(keys)[["episode_a", "place_a", "episode_b", "place_b"]].mean()
PAPER = {"rat 1": (42.8, 19.6), "rat 2": (15, 11), "rat 3": (16.38, 10.33)}  # claims file, expected, 10% tolerance
def match(e, p):
    return [r for r, (a, b) in PAPER.items() if abs(e - a) <= 0.1 * a and abs(p - b) <= 0.1 * b]
M["match_a"] = [match(r.episode_a, r.place_a) or "-" for r in M.itertuples()]
M["match_b"] = [match(r.episode_b, r.place_b) or "-" for r in M.itertuples()]
print(f"\\nmean per recording over {CC.file.nunique()} alternation sessions, every reading, and the paper's rats matched on both counts:")
print(M.round(1).to_string())
print("readings that match a rat:", int((M.match_a != "-").sum() + (M.match_b != "-").sum()), "of", 2 * len(M))
''','sanity')
# model
RUN='''
V = 2 * np.pi / 5
SEEDS = range(5)
NOISES = ("unit", "common")
def cond(cycle_hz, cue=None, **kw):
    return dict(kw=kw if cue is None else dict(kw, cue_speed=cue), cycle_hz=cycle_hz, cue=cue)
CONDS = {"theta/no cues": cond(7, I_theta=30, f_theta=7), "no theta/no cues": cond(7)}
# cue speeds: the criterion's three readings, and the two read by eye from the panels of Figure 3d
SPEEDS = {"v/2": V / 2, "v": V, "2v": 2 * V, "1.9 (panel, slow)": 1.9, "4.0 (panel, fast)": 4.0}
for lab, v in SPEEDS.items():
    CONDS[f"theta/cues {lab}"] = cond(8, v, I_theta=30, I_L=5, f_theta=8)
    CONDS[f"no theta/cues {lab}"] = cond(8, v, I_L=5)
for I in (4, 6, 10):
    CONDS[f"no theta/no cues I={I}"] = cond(7, I=I)

def run_batch(job):
    """job: (list of (labels, condition, extra kwargs)), T, dt, start_at) -> rows of measures"""
    items, T, dt, start_at = job
    R = hc5.simulate_batch([{**c["kw"], **x} for _, c, x in items], T=T, dt=dt)
    return [dict(**lab, **hc5.model_measures(r, c["cycle_hz"], cue_speed=c["cue"], start_at=w), **({"start_at": w} if len(start_at) > 1 else {}))
            for (lab, c, x), r in zip(items, R) for w in start_at]

def run_model(items, T=10.0, dt=1e-4, start_at=("trough",), size=50):
    jobs = [(items[i:i + size], T, dt, start_at) for i in range(0, len(items), size)]
    with ProcessPoolExecutor(3) as ex:
        return pd.DataFrame([r for rows in ex.map(run_batch, jobs) for r in rows])

def seq_present(d, chunk=0.1, fwd=0.9):
    return (d.pop_min_over_max < chunk) & (d.frac_cycles_forward >= fwd)

t = time.time()
MODEL = run_model([(dict(condition=c, noise=n, seed=s), CONDS[c], dict(noise=n, seed=s)) for c in CONDS for n in NOISES for s in SEEDS])
MODEL["sequences"] = seq_present(MODEL)
print(f"{len(MODEL)} simulations in {time.time() - t:.0f} s")
cols = ["pop_min_over_max", "frac_cycles_forward", "sweep_rad", "sweep_speed_rad_s", "drift_rad_s", "speed_ratio", "bump_concentration",
        "field_peak_s", "field_peak_cycles", "field_all_cycles", "mean_rate_hz", "drift_over_cue_speed"]
MEAN = MODEL.groupby(["noise", "condition"], sort=False)[cols].mean()
print(MEAN.round(3).to_string())
'''
put(19,RUN.strip('\n'))
WIN=new('code','''
# What the correction of the cycle windows changes: windows from peak to peak of the theta input (used
# before round 1 of verification) cut each burst in two; windows from trough to trough hold one burst
OLD = run_model([(dict(condition=c, seed=s), CONDS[c], dict(seed=s)) for c in CONDS for s in SEEDS if "theta/" in c and "I=" not in c],
                start_at=("peak", "trough"))
OLD["sequences"] = seq_present(OLD)
print(OLD.groupby(["condition", "start_at"], sort=False).agg(sequences=("sequences", "sum"), forward=("frac_cycles_forward", "mean"),
      sweep_rad=("sweep_rad", "mean"), sweep_speed=("sweep_speed_rad_s", "mean"), drift=("drift_rad_s", "mean"),
      speed_ratio=("speed_ratio", "mean"), field_peak_cycles=("field_peak_cycles", "mean")).round(2).to_string())
''')
THR=new('code','''
# Whether the two thresholds that define "sequences present" matter: seeds with sequences, of five
rows = []
for chunk in (0.02, 0.05, 0.1, 0.2, 0.3, 0.5):
    for fwd in (0.7, 0.8, 0.9, 0.95):
        q = seq_present(MODEL, chunk, fwd).groupby([MODEL.noise, MODEL.condition], sort=False).sum()
        rows.append(dict(chunk=chunk, forward=fwd, **{f"{n}: {c}": int(q[n, c]) for n in NOISES for c in
                    ["theta/no cues", "no theta/no cues", "theta/cues v", "no theta/cues v", "no theta/cues 2v"]}))
print(pd.DataFrame(rows).to_string(index=False))
''')
SIGMA=new('code','''
# Readings of "driven by white noise with a standard deviation 5", for the conditions of all three claims.
# value: stationary s.d. of eta (hc5.SIGMA_READINGS)
sc = ["theta/no cues", "no theta/no cues", "no theta/cues v", "no theta/cues 2v", "no theta/no cues I=6", "no theta/no cues I=10"]
SIG = run_model([(dict(sigma=lab, noise=n, condition=c, seed=s), CONDS[c], dict(noise=n, seed=s, sigma=sg))
                 for lab, sg in hc5.SIGMA_READINGS.items() for n in NOISES for c in sc for s in SEEDS])
SIG["sequences"] = seq_present(SIG)
SIG["above3"] = SIG.field_peak_cycles > 3
print(SIG.groupby(["noise", "sigma", "condition"], sort=False).agg(sequences=("sequences", "sum"), concentration=("bump_concentration", "mean"),
      field_cycles=("field_peak_cycles", "mean"), lo=("field_peak_cycles", "min"), hi=("field_peak_cycles", "max"), above3=("above3", "sum"),
      field_s=("field_peak_s", "mean"), drift=("drift_rad_s", "mean")).round(2).to_string())
''')
RAST=new('code','''
# Network rate in time, as Figure 3c,d and Supplementary Figure 10b show it (one seed, 0.8 s from 5 s)
panels = [("theta/no cues", "Theta, no cues"), ("theta/cues 1.9 (panel, slow)", "Theta, slow cue"),
          ("theta/cues 4.0 (panel, fast)", "Theta, fast cue"), (None, None),
          ("no theta/no cues", "No theta, no cues"), ("no theta/cues 1.9 (panel, slow)", "No theta, slow cue"),
          ("no theta/cues 4.0 (panel, fast)", "No theta, fast cue"), ("no theta/no cues I=10", "No theta, no cues, I = 10")]
RR = dict(zip([c for c, _ in panels if c], hc5.simulate_batch([dict(CONDS[c]["kw"], seed=0) for c, _ in panels if c], T=6.0)))
fig, axs = plt.subplots(2, 4, figsize=(11, 5), sharex=True, sharey=True, layout="constrained")
for ax, (c, title) in zip(axs.flat, panels):
    if c is None:
        ax.set_visible(False)
        continue
    r = RR[c][5000:5800]
    im = ax.imshow(r.T / r.max(), aspect="auto", cmap="Blues", vmin=0, vmax=1, extent=(0, 0.8, 100.5, 0.5), interpolation="nearest")
    ax.set_title(title, fontsize=9)
    f = CONDS[c]["kw"].get("f_theta")
    if f:
        tt = np.arange(800) / 1000
        ax.plot(tt, 50 - 45 * np.cos(2 * np.pi * f * (tt + 5)), color="0.55", lw=0.8)
    print(f"{title}: rates {r.min():.1f} to {r.max():.1f} Hz (scaled to the panel's maximum)")
for ax in axs[1]:
    ax.set_xlabel("Time (s)")
for ax in axs[:, 0]:
    ax.set_ylabel("Unit")
fig.colorbar(im, ax=axs, label="Rate / panel maximum", shrink=0.6)
fig.suptitle("Model network rate (grey: theta input, arbitrary units, peak at the top)", fontsize=10)
plt.show()
''')
rep(21,'''forward in {100*m.frac_cycles_forward:.0f}% of cycles, sweep {m.sweep_rad:.2f} rad; "''','''forward in {100*m.frac_cycles_forward:.0f}% of cycles, sweep {m.sweep_rad:.2f} rad at {m.sweep_speed_rad_s:.1f} rad/s; "''')
put(22,'''# How the field length with theta depends on the open simulation choices (adopted noise reading):
# the Euler step (0.1 ms against 0.05 ms) and the duration (10 s against 30 s)
SENS = pd.concat([run_model([(dict(dt_ms=dt * 1e3, T_s=T, seed=s), CONDS["theta/no cues"], dict(seed=s)) for s in SEEDS], T=T, dt=dt, size=2)
                  for dt, T in [(1e-4, 10.0), (5e-5, 10.0), (1e-4, 30.0)]])
g = SENS.groupby(["dt_ms", "T_s"])
print(pd.DataFrame({"field_peak_cycles_mean": g.field_peak_cycles.mean(), "min": g.field_peak_cycles.min(),
                    "max": g.field_peak_cycles.max(), "seeds_above_3": g.field_peak_cycles.apply(lambda x: int((x > 3).sum())),
                    "field_all_cycles_mean": g.field_all_cycles.mean(), "frac_cycles_forward": g.frac_cycles_forward.mean(),
                    "drift_rad_s": g.drift_rad_s.mean()}).round(3).to_string())''')
t3='claim:fig3c-model-theta-builds-fields'; t4='claim:fig3d-model-cues-keep-fields'; t10='claim:figs10-model-dc-no-fields'
EDGE=new('code','''
# Against the paper's own plots of the model (read by eye from the figures, not used for the outcome):
# field duration about 0.9-1.0 s at 7 Hz and amplitude 30 (Supp. Fig. 9g, top); theta sequence speed about
# 5 times the field sequence speed (Supp. Fig. 9b, right). The paper does not define the field's edge.
u = MODEL[(MODEL.noise == "unit") & (MODEL.condition == "theta/no cues")]
for name, col in [("50% (criterion)", "field_peak_s"), ("20%", "field_20pct_s"), ("10%", "field_10pct_s"), ("5%", "field_5pct_s")]:
    print(f"field with its edge at {name:15s} of the peak: {u[col].mean():.2f} s = {7 * u[col].mean():.1f} cycles (seeds {u[col].min():.2f}-{u[col].max():.2f} s)")
print(f"theta sequence speed {u.sweep_speed_rad_s.mean():.1f} rad/s, field sequence speed {u.drift_rad_s.mean():.2f} rad/s, ratio {u.speed_ratio.mean():.2f} (seeds {u.speed_ratio.min():.2f}-{u.speed_ratio.max():.2f})")
G = run_model([(dict(f_theta=f, I_theta=A, seed=s), cond(f, I_theta=A, f_theta=f), dict(seed=s)) for f in (6.5, 7, 7.5, 8, 8.5) for A in (20, 30, 40) for s in range(3)])
for name, col in [("field duration, edge at 5% (s)", "field_5pct_s"), ("field duration, edge at 50% (s)", "field_peak_s"), ("speed ratio", "speed_ratio")]:
    print("\\n" + name + ", rows theta amplitude, columns theta frequency (Hz); 3 seeds")
    print(G.pivot_table(index="I_theta", columns="f_theta", values=col).sort_index(ascending=False).round(2).to_string())
''',t3)
rep(25,'''for lab in ["v/2", "v", "2v"]:''','''for lab in SPEEDS:''')
rep(25,'''print(f"  {c:18s}: sequences''','''print(f"  {c:32s}: sequences''')
rep(25,'''forward {100*m.frac_cycles_forward:.0f}%); bump''','''forward {100*m.frac_cycles_forward:.0f}%, speed within a cycle / overall {m.speed_ratio:.1f}); bump''')
CUE=new('code','''
# "Strong enough" cue: fields without theta against the cue's amplitude I_L (adopted noise reading). The
# criterion tests I_L = 5 (Supplementary Table 1) only.
IL = run_model([(dict(cue_speed=lab, I_L=il, seed=s), cond(8, SPEEDS[lab], I_L=il), dict(seed=s))
                for lab in ("v", "1.9 (panel, slow)", "2v") for il in (0, 0.5, 1, 2, 3, 5, 10) for s in SEEDS])
IL["above3"] = IL.field_peak_cycles > 3
print(IL.groupby(["cue_speed", "I_L"], sort=False).agg(travel_over_cue_speed=("drift_over_cue_speed", "mean"), concentration=("bump_concentration", "mean"),
      cue_lag_spread_rad=("bump_cue_lag_mad_rad", "mean"), field_cycles=("field_peak_cycles", "mean"), every_run=("field_all_cycles", "mean"), above3=("above3", "sum")).round(2).to_string())
''',t4)
DC=new('code','''
# Speed and coherence against DC input and noise, for Supplementary Figure 10c (3 seeds each).
# Coherence here is the bump concentration; the paper does not define its measure.
DCG = run_model([(dict(theta=th, I=I, sigma=sg, seed=s), cond(7, I=I, **(dict(I_theta=30, f_theta=7) if th else {})), dict(seed=s, sigma=sg))
                 for th in (True, False) for I in (1, 2, 4, 6, 8, 10) for sg in (0.0, 2.5, 5.0, 10.0) for s in range(3)])
DCG["abs_drift"] = DCG.drift_rad_s.abs()
for th in (True, False):
    for name, col in [("coherence", "bump_concentration"), ("speed (rad/s)", "abs_drift")]:
        print(f"\\n{'theta' if th else 'no theta'}: {name}, rows noise s.d., columns DC input I")
        print(DCG[DCG.theta == th].pivot_table(index="sigma", columns="I", values=col).round(2).to_string())
# The high level of Supplementary Figure 10b: the bump there goes round the ring in about 0.07 s, some
# 85-90 rad/s (read by eye from the panel). Speed is the slope of the position sample by sample, which
# does not wrap within a cycle's window.
HI = run_model([(dict(I=I, seed=s), cond(7, I=I), dict(seed=s)) for I in (6, 10, 20, 30, 50, 100) for s in range(3)])
print("\\nno theta, higher DC input:")
print(HI.groupby("I").agg(speed_rad_s=("fast_drift_rad_s", "mean"), concentration=("bump_concentration", "mean"), mean_rate_hz=("mean_rate_hz", "mean")).round(2).to_string())
''',t10)
nb['cells']=C[:16]+[C15b,C[16],C[17],CNT_md,CNT,C[18],C[19],WIN,THR,SIGMA,RAST,C[20],C[21],C[22],EDGE,C[23],C[24],C[25],CUE,C[26],C[27],C[28],DC,C[29],C[30],C[31]]
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cp entries/wang-2014/reproduce_wang_2014.ipynb $TMPDIR/orig.ipynb; python3 $TMPDIR/nb1.py
cat > $TMPDIR/runmodel.py <<'E'
import sys,json,os
sys.path.insert(0,sys.argv[1]); nb=json.load(open(sys.argv[1]+"/reproduce_wang_2014.ipynb"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt; plt.show=lambda: plt.savefig(os.environ["TMPDIR"]+"/rast.png",dpi=110)
import time
src=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
k=[i for i,s in enumerate(src) if s.startswith("V = 2")][0]
for s in [src[0]]+src[k:]:
    t=time.time(); print("\n#### ",s[:70].replace("\n"," | ")); exec(s,globals()); print("[%.0f s]"%(time.time()-t),flush=True)
E
$TMPDIR/dev/bin/python -I $TMPDIR/runmodel.py $PWD/entries/wang-2014 2>&1; date -u
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results/bosnolbku.txt

Preview (first 2KB):
####  import os | os.environ.setdefault("OMP_NUM_THREADS", "1") | os.environ.set
[0 s]

####  V = 2 * np.pi / 5 | SEEDS = range(5) | NOISES = ("unit", "common") | def con
150 simulations in 16 s
                                        pop_min_over_max  frac_cycles_forward  sweep_rad  sweep_speed_rad_s  drift_rad_s  speed_ratio  bump_concentration  field_peak_s  field_peak_cycles  field_all_cycles  mean_rate_hz  drift_over_cue_speed
noise  condition                                                                                                                                                                                                                                
unit   theta/no cues                               0.002                1.000      0.714             13.540        2.987        4.536               0.841         0.431              3.015             2.983         8.130                   NaN
common theta/no cues                               0.001                1.000      0.703             13.473        3.036        4.437               0.852         0.411              2.880             2.918         8.118                   NaN
unit   no theta/no cues                            0.773                0.558      2.183              8.835        0.616        2.181               0.188         0.190              1.331             0.652         2.383                   NaN
common no theta/no cues                            0.035                0.865      0.280              3.662        2.327        1.589               0.000         0.281              1.970             0.915         1.983                   NaN
unit   theta/cues v/2                              0.004                1.000      1.012             21.369        0.641       
[... 2 more lines not kept]
```

**Agent**

The model section now runs quickly. While I read it, I'll run the seven-session cell counts.

**Agent calls Bash**

```bash
cut -c1-330 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results/bosnolbku.txt | sed -n 12,215p
```

```
common no theta/no cues                            0.035                0.865      0.280              3.662        2.327        1.589               0.000         0.281              1.970             0.915         1.983                   NaN
unit   theta/cues v/2                              0.004                1.000      1.012             21.369        0.641       33.353               0.846         1.812             14.499            10.201         8.085                 1.020
common theta/cues v/2                              0.002                1.000      0.999             21.332        0.643       33.197               0.857         1.797             14.374             8.669         8.101                 1.023
unit   no theta/cues v/2                           0.751                0.744      0.103              0.661        0.630        1.048               0.894         1.042              8.338             1.328         3.783                 1.003
common no theta/cues v/2                           0.139                0.749      0.277              2.382        0.624        3.814               0.900         0.348              2.782             1.184         3.778                 0.993
unit   theta/cues v                                0.004                1.000      0.723             15.303        1.265       12.094               0.879         1.000              7.998             7.901         8.871                 1.007
common theta/cues v                                0.003                1.000      0.714             15.268        1.261       12.103               0.884         0.973              7.787             7.627         8.821                 1.004
unit   no theta/cues v                             0.765                0.952      0.164              1.317        1.257        1.048               0.907         0.737              5.898             4.476         4.387                 1.000
common no theta/cues v                             0.171                
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-330 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ceeb716d-e3db-48cf-a528-a77d6ddf1d58/tool-results/bosnolbku.txt | sed -n '216,$p'
```

```
--- noise read as 'unit' (adopted)
  theta/cues v/2                  : sequences in 5/5 seeds (pop min/max 0.004, forward 100%, speed within a cycle / overall 33.4); bump travel / cue speed 1.02 (follows); field 14.50 cycles around peak (seeds 13.98-15.18), 10.20 every run; > 3 cycles in 5/5 seeds
  no theta/cues v/2               : sequences in 0/5 seeds (pop min/max 0.751, forward 74%, speed within a cycle / overall 1.0); bump travel / cue speed 1.00 (follows); field 8.34 cycles around peak (seeds 7.95-8.98), 1.33 every run; > 3 cycles in 5/5 seeds
  theta/cues v                    : sequences in 5/5 seeds (pop min/max 0.004, forward 100%, speed within a cycle / overall 12.1); bump travel / cue speed 1.01 (follows); field 8.00 cycles around peak (seeds 7.94-8.06), 7.90 every run; > 3 cycles in 5/5 seeds
  no theta/cues v                 : sequences in 0/5 seeds (pop min/max 0.765, forward 95%, speed within a cycle / overall 1.0); bump travel / cue speed 1.00 (follows); field 5.90 cycles around peak (seeds 5.62-6.06), 4.48 every run; > 3 cycles in 5/5 seeds
  theta/cues 2v                   : sequences in 5/5 seeds (pop min/max 0.005, forward 100%, speed within a cycle / overall 5.0); bump travel / cue speed 1.00 (follows); field 4.06 cycles around peak (seeds 4.03-4.09), 4.04 every run; > 3 cycles in 5/5 seeds
  no theta/cues 2v                : sequences in 0/5 seeds (pop min/max 0.794, forward 100%, speed within a cycle / overall 1.0); bump travel / cue speed 1.00 (follows); field 3.32 cycles around peak (seeds 3.24-3.38), 3.23 every run; > 3 cycles in 5/5 seeds
  theta/cues 1.9 (panel, slow)    : sequences in 5/5 seeds (pop min/max 0.005, forward 100%, speed within a cycle / overall 7.1); bump travel / cue speed 1.00 (follows); field 5.27 cycles around peak (seeds 5.22-5.31), 5.24 every run; > 3 cycles in 5/5 seeds
  no theta/cues 1.9 (panel, slow) : sequences in 0/5 seeds (pop min/max 0.787, forward 99%, speed within a cycle / overall 1.0); bump travel / cue s
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/runcnt.py <<'E'
import sys,json
sys.path.insert(0,sys.argv[1]); import hc5,pandas as pd,numpy as np,time
from concurrent.futures import ProcessPoolExecutor
pd.set_option("display.width",220); pd.set_option("display.max_columns",30)
nb=json.load(open(sys.argv[1]+"/reproduce_wang_2014.ipynb"))
F=[f for f in hc5.FILES if f[4:14] in ("maze05.005","maze06.002","maze06.005","maze08.001","maze08.004","maze13.003","maze15.002")]
def go(f): return dict(file=f,cell_counts=hc5.count_cells(hc5.load_session(f)))
t=time.time()
with ProcessPoolExecutor(3) as ex: SUM={d["file"]:d for d in ex.map(go,F)}
print(len(SUM),time.time()-t)
class H: FILES=F
c=[''.join(c['source']) for c in nb['cells'] if ''.join(c['source']).startswith("CC = ")][0]
exec(c.replace("hc5.FILES","F"))
E
$TMPDIR/dev/bin/python -I $TMPDIR/runcnt.py $PWD/entries/wang-2014 2>&1; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/rast.png"
}
```

```
7 27.341249465942383
per session, one reading (CA1, margin 0.5 s, runs from the stem):
          file  n_units wheel_runs  wheel_runs_unassigned maze_runs  episode_a  episode_b  place_a  place_b
i01_maze05.005       69     (8, 7)                      0    (8, 8)         12         15       14       15
i01_maze06.002       62     (9, 8)                      0   (10, 8)         12         14       15       21
i01_maze06.005       73     (5, 7)                      0    (6, 7)         19         23       17       22
i01_maze08.001       54   (13, 14)                      0  (13, 15)          9         12        8       10
i01_maze08.004       89     (6, 3)                      0    (7, 3)         21         25       24       28
i01_maze13.003       75   (28, 25)                      0  (29, 25)         11         15        8        9
i01_maze15.002       76     (8, 9)                      0    (9, 9)         16         17       11       13

mean per recording over 7 alternation sessions, every reading, and the paper's rats matched on both counts:
                                      episode_a  place_a  episode_b  place_b match_a  match_b
margin_s edge_ok units      maze_run                                                         
0.5      False   CA1 shanks arm            14.3      3.9       17.3      3.9       -        -
                            stem           14.3     13.9       17.3     16.9       -        -
                 all shanks arm            16.7      5.9       20.6      5.9       -        -
                            stem           16.7     16.4       20.6     19.7       -        -
         True    CA1 shanks arm            24.1     17.0       33.9     18.9       -        -
                            stem           24.1     25.3       33.9     32.3       -        -
[... 12 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/wang-2014/hc5.py'; s=open(p).read()
a='''float(np.abs(np.angle(np.exp(1j * (lag - np.angle(np.exp(1j * lag).mean())))).mean()))'''
assert s.count(a)==1
s=s.replace(a,'''float(np.abs(np.angle(np.exp(1j * (lag - np.angle(np.exp(1j * lag).mean()))))).mean())''')
open(p,'w').write(s)
E
cat > $TMPDIR/runth.py <<'E'
import sys,json
sys.path.insert(0,sys.argv[1]); nb=json.load(open(sys.argv[1]+"/reproduce_wang_2014.ipynb"))
import matplotlib; matplotlib.use("Agg")
src=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
exec(src[0],globals())
with ProcessPoolExecutor(3) as ex: SUM={d["file"]:d for d in ex.map(hc5.summarize_session,hc5.FILES)}
print(time.time()-T0)
exec([s for s in src if "TH = pd.DataFrame" in s][0],globals())
E
(python tools/entry.py lock entries/wang-2014 > $TMPDIR/lock.txt 2>&1; tail -3 $TMPDIR/lock.txt) & 
$TMPDIR/dev/bin/python -I $TMPDIR/runth.py $PWD/entries/wang-2014 2>&1 | tail -45 & wait; git diff --stat -- entries; date -u; sed -n 1,60p schemas/attempt.schema.json | head -5; ls schemas; grep -ln "verifications:" attempts/*.yaml | head -4
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*.json'):
    d=json.load(open(f)); t=json.dumps(d)
    if 'verifications' in t:
        def find(o,k):
            if isinstance(o,dict):
                if k in o: return o[k]
                for v in o.values():
                    r=find(v,k)
                    if r is not None: return r
            if isinstance(o,list):
                for v in o:
                    r=find(v,k)
                    if r is not None: return r
        print(f); print(json.dumps(find(d,'verifications'),indent=1)[:4500]); print(json.dumps(d.get('$defs',{}).get('verification',{}),indent=1)[:4500])
E
f=$(grep -ln "round: 1\|verifications:" attempts/*.yaml | head -1); echo $f; grep -n "^verifications:" -A45 $f
```

```
wrote wang-2014/requirements.lock.txt (Python 3.13, with hashes)
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "entries/wang-2014/hc5.py", line 516, in summarize_session
    s = load_session(fname)
  File "entries/wang-2014/hc5.py", line 269, in load_session
    maze_section=L.MazeSection.astype(np.int16), nlap=L.NLap.astype(int),
                                                      ^^^^^^
AttributeError: 'mat_struct' object has no attribute 'NLap'. Did you mean: 'NLapCW'?
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
[... 38 more lines not kept]
```

```
schemas/attempt.schema.json
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
[... 98 more lines not kept]
```

**Agent**

Three sessions have no laps. I'll read the lap fields only where they exist.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/wang-2014/hc5.py'; s=open(p).read()
a='maze_section=L.MazeSection.astype(np.int16), nlap=L.NLap.astype(int),'
assert a in s
s=s.replace(a,'''# only the alternation sessions have laps and maze sections
            maze_section=L.MazeSection.astype(np.int16) if hasattr(L, "MazeSection") else None,
            nlap=L.NLap.astype(int) if hasattr(L, "NLap") else None,''')
open(p,'w').write(s)
E
$TMPDIR/dev/bin/python -I $TMPDIR/runth.py $PWD/entries/wang-2014 2>&1 | tail -52; date -u
```

```
48.958948373794556
          file          task  run_windows  run_theta_hz  run_theta_delta  still_theta_delta  run_over_still_theta_power    thirds_theta_delta  clock_r_lag0  clock_best_lag_s  clock_r_best  clock_r_lag_pm30
i01_maze05.005 LRalternation          142           7.5             9.31               3.05                        1.97   (9.82, 10.24, 8.26)         0.318               0.0         0.318             0.007
i01_maze06.002 LRalternation          200           7.5             8.15               3.83                        1.66    (8.38, 7.98, 8.16)         0.213               0.0         0.213             0.046
i01_maze06.005 LRalternation          170           7.5            10.74               3.13                        1.61   (9.93, 11.5, 11.14)         0.367               0.0         0.367             0.086
i01_maze08.001 LRalternation          339           7.5             3.40               0.69                        2.15     (4.76, 2.3, 4.01)         0.347               1.0         0.356             0.056
i01_maze08.003 WheelHomeCage          174           7.0             2.57               1.02                        1.18     (1.96, 2.49, 3.9)         0.142               1.0         0.218             0.009
i01_maze08.004 LRalternation          128           7.5             3.65               0.49                        2.13     (3.62, 3.89, 3.4)         0.323              -1.0         0.348             0.039
 i01_maze8.006            2D          156           6.5             2.84               2.65                        1.05    (3.54, 1.76, 2.73)         0.011             -10.0         0.065             0.020
i01_maze09.002            2D          101           7.0            17.35               1.82                        4.06 (17.75, 15.28, 18.62)         0.381               1.0         0.382             0.259
i01_maze13.002 WheelHomeCage           59           7.5             5.96               1.06                        1.93    (7.3
[... 30 more lines not kept]
```

**Agent**

Eight of 13 sessions have their highest theta/delta with the running mask unshifted. I have the numbers I need, so I'll write the notebook text and start the full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb2.py <<'E'
import json
p='entries/wang-2014/reproduce_wang_2014.ipynb'; nb=json.load(open(p)); C=nb['cells']
def idx(start):
    k=[i for i,c in enumerate(C) if ''.join(c['source']).startswith(start)]; assert len(k)==1,(start,k); return k[0]
def put(start,t): C[idx(start)]['source']=t.strip('\n').splitlines(keepends=True)
def rep(start,a,b):
    i=idx(start); s=''.join(C[i]['source']); assert s.count(a)==1,(a[:60],s.count(a)); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
H="# Wang, Romani"
rep(H,"versioned and this one has a single published copy, so the version is recorded as `unversioned`\n(docs/archives.md, \"CRCNS\"); the paper cites no version. The MD5 sums of the files read are printed\nbelow from the data set's own `checksums.md5`, so that a later change of a file can be detected.",
"versioned and this one has a single published copy, so the version is recorded as `unversioned`\n(docs/archives.md, \"CRCNS\"); the paper cites no version. The MD5 of every archive is computed as it\nstreams and compared below with the data set's own `checksums.md5`.")
rep(H,"session and five open-platform sessions. None of them is a muscimol, saline, pre- or post-injection\nsession, and there is no linear track.","session and five open-platform sessions. None of them is identified as a muscimol, saline, pre- or\npost-injection session, and there is no linear track.")
rep(H,"| cells-per-recording | blocked, data_missing |","| cells-per-recording | blocked, data_missing (the counts of rat i01 are shown as a variant) |")
rep(H,"Runtime: about 20 minutes, most of it the full streaming of the 130 GB of archives for the inventory.","Most of the runtime is the full streaming of the 130 GB of archives for the inventory (its time and the\nnotebook's are printed below).")
T="### Theta in every session"
rep(T,"Figure 1d) and the paper's muscimol sessions were recorded about 20 min after an injection. If any\nsession of the data set were a muscimol session, its theta during running would be weak. For every\nsession:",
"Figure 1d), measured against the same day's pre session. No session here has such a reference, so this\ncheck describes theta and cannot show that a session was or was not recorded under muscimol. For every\nsession:")
rep(T,"with the running series shifted by -30 to +30 s:","with the running series shifted by -30 to +30 s (and the theta/delta ratio is printed for a few shifts):")
K="**Checks of the description"
i=idx(K); s=''.join(C[i]['source']); a=s.index("- *No injection sessions.*")
s=s[:a]+'''- *No session identified as an injection session.* No description, note or member name mentions
  muscimol, saline, an injection, the septum, a linear track or novelty, and no session has a pre or post
  partner. This rests on the metadata. Theta cannot settle it: muscimol's 81% loss in the paper is relative
  to a pre session, which is missing here. During running theta peaks at 6.5 to 8 Hz in every session, but
  its strength varies widely (theta/delta 1.5 to 17.4). It is low in `i01_maze15.002` (1.47, and 0.99 in
  its first third) and hardly differs from stillness in `i01_maze8.006` (ratio 1.07). In `i01_maze16.002`
  it rises from 3.9 in the first third to 22.1 and 19.5 in the others, where only 23 and 13 windows of
  running remain. The cause of these differences is not known. The unshifted running mask gives the
  highest theta/delta of the seven shifts in 8 of 13 sessions.
- *Against the descriptor's own statement.* The descriptor lists this paper among three in which "some of
  these data were included". The files do not bear this out for the paper's findings, though they
  cannot rule out a use the paper does not mention. The recordings date from June 2008; the wheel runs last a
  median of about 20 s and none is as short as the paper's 9-10 s; where the acquisition system is stated
  (the platform sessions' `.meta` files, table above) it is not the Amplipex system the paper used; and
  the probes include a right entorhinal shank group, which the paper's rats did not have. All of this fits
  the other two papers named, Pastalkova et al. (2008) and Mizuseki et al. (2009).
- *File names.* The `MS` in the file names is not the medial septum: the `.cat.evt` files show that it
  marks a maze recording (`M`) concatenated with the following sleep recording (`S`).
'''
C[i]['source']=s.strip('\n').splitlines(keepends=True)
put("## Claims on recorded data",'''
## Claims on recorded data: all blocked

Every claim of the paper on recorded data compares pre-injection, muscimol, post-injection or saline
sessions, or uses a linear track, novel and familiar platforms under muscimol or saline, or the paper's
three rats; no session of the data set is identified as any of these (checks above). They are blocked as
`data_missing`. The alternation sessions of rat i01 have wheel runs of 15-20 s and more, so they cannot
stand for the pre or post sessions of rats 1 to 3, which ran 9 or 10 s, and `cells-per-recording` is
blocked too. Its counts are run on rat i01 below as a variant, which decides nothing.
''')
i=idx("CC = pd.DataFrame"); C.insert(i+1,dict(cell_type='markdown',id='c0a17b52',metadata={},source='''**The variant's result.** With the strictest reading (CA1, margin 0.5 s, fields inside the profile, runs
from the stem) rat i01 has on average 14.3 episode and 13.9 place cells per recording by count (a), of the
same order as the paper's rats 2 and 3 (15 and 11; 16.38 and 10.33). The counts depend strongly on
the open choices: 14 to 52 episode cells and 4 to 51 place cells over the readings. One of 32 readings
matches a rat on both counts (count (b), CA1, margin 1 s, fields allowed to run to the profile's edge, side
arm: 43.6 and 20.4 against rat 1's 42.8 and 19.6). With so wide a spread and three targets, one match is
weak evidence, and the wheel runs show that i01 is not rat 1. The claim stays blocked.'''.splitlines(keepends=True)))
M="## The network model"
i=idx(M); s=''.join(C[i]['source']); a=s.index("Measures (per simulation")
s=s[:a].rstrip()+''' "Driven by white
noise with a standard deviation 5" is read as a stationary standard deviation of 5, also an assumption; the
other readings are run below.

Measures (per simulation, after the first second), over cycles that run from trough to trough of the
theta input:
`pop_min_over_max`, the minimum over the maximum of the population rate within each cycle (near 0
when activity is confined to theta cycles); `frac_cycles_forward`, the share of cycles in which the
bump moves forward (in the direction of its drift) between the first and last time the population
rate is at half its cycle peak; `sweep_rad`, the median size of that displacement, and
`sweep_speed_rad_s`, its speed; `drift_rad_s`, the bump's mean travel over cycles; `speed_ratio`, the
speed within a cycle over the mean travel (about 1 when the bump only drifts); `bump_concentration`, how
concentrated the activity is on the ring (1 at one place, near 0 spread out); `field_peak_cycles`, the
median over units of the time the unit's rate, smoothed over one cycle, stays above half its peak around the
peak, in theta cycles; and `field_all_cycles`, the same over every run above half the peak. Theta
sequences are counted as present when activity is confined to cycles (`pop_min_over_max` < 0.1) and the
bump moves forward in at least 90% of them. These two thresholds are choices, part of the deviation the
criterion records; a sweep of both is shown below.

**Correction after round 1.** The cycles used to start at the peak of the theta input. The network is
active around that peak, so each burst was cut in two, and the displacement "within a cycle" was mostly
that between one burst and the next. The cell after the next compares the two windows.
'''
C[i]['source']=s.strip('\n').splitlines(keepends=True)
i=idx("# Readings of \"driven"); C.insert(i+1,dict(cell_type='markdown',id='5d1fe0a3',metadata={},source='''**What the open choices change.** Cycle windows: with windows from trough to trough the bump moves
0.71 rad within a cycle at 13.5 rad/s, 4.5 times its mean travel; the old windows gave 0.45 rad and a ratio
of 1.05. No field length changes. Sequences are now also found with theta at the slowest cue (5 of 5 seeds,
before 0 of 5). Sequence thresholds: under the adopted noise reading every setting of the sweep gives 5 of
5 seeds with theta and 0 of 5 without. With shared noise the no-theta conditions can pass at looser settings,
because the noise itself makes the whole network's rate rise and fall together.

Noise amplitude (independent noise): at 5/sqrt(2) the results are those at 5 (fields with theta 3.01 cycles,
above three in 4 of 5 seeds instead of 2). At 0.354 fields with theta last 3.08 cycles (5 of 5), but
without theta the network at I = 2 forms a bump (concentration 0.61) running at 14.9 rad/s, not the
scattered activity of Figure 3c. At 35.4 the noise swamps the model: there are no sequences or long fields
even with theta. So only 5 and 5/sqrt(2) give the paper's Figure 3c, and they agree.'''.splitlines(keepends=True)))
i=idx("# Network rate in time"); C.insert(i+1,dict(cell_type='markdown',id='77c2b9e4',metadata={},source='''The panels show the patterns of Figure 3c,d: with theta, one short burst per cycle that sweeps along the ring
and starts a little further on each time; without theta and cues, scattered activity; without theta but with a
cue, a continuous band that follows the cue. At I = 10 a bump circles the ring as in Supplementary Figure 10b,
but in about 0.4 s, where the paper's panel shows about 0.07 s (see `figs10-model-dc-no-fields`).'''.splitlines(keepends=True)))
put("**Result: partially reproduced, resting",'''
**Result: partially reproduced, resting on the model choices stated above.** With theta, activity is
confined to theta cycles (population minimum over maximum 0.002) and the bump moves forward within
every cycle (median 0.71 rad at 13.5 rad/s), so theta sequences are present in all five seeds; without theta
they are absent in all five, and the activity is scattered over the ring (concentration 0.19 against 0.84
with theta). By the criterion's half-peak measure, fields with theta last 3.01 cycles on average (2.96 to
3.12 over seeds, two of five above three), 2.98 counting every run, and 2.88 with the shared-noise variant;
with a 0.05 ms step or 30 s simulated the mean stays between 2.98 and 3.02. Without theta they last 1.33
cycles (0.65 counting every run). So theta lengthens the fields two- to fivefold and its removal disrupts
both, but the field length sits on the criterion's threshold for "several" (more than three cycles) and
does not clearly exceed it.

The threshold is met or missed because of where the field's edge is put, which the paper does not say. Its
Supplementary Figure 9g plots field durations of about 0.9 to 1.0 s at 7 Hz and amplitude 30 (read by eye);
the model here gives 0.43 s with the edge at half the peak and 0.87 s (6.1 cycles) at 5% of it. The speed
ratio is 4.5 against about 5 in Supplementary Figure 9b, and, as in Supplementary Figure 9g, the 5% duration
grows with theta frequency and falls with theta amplitude, and the ratio grows with both. So the model
appears to be the paper's, and the statement that units fire over several cycles is better supported than
the half-peak measure alone suggests. The outcome follows the criterion as written; whether the criterion
should use the paper's own plots is asked of a reader (`questions/wang-2014.yaml`).
''')
rep("### fig3d-model-cues","8 Hz), and following the cue as the bump's mean travel within 20% of the cue's speed (set here).","8 Hz), and following the cue as the bump's mean travel within 20% of the cue's speed (set here). Two more\nspeeds are shown as variants, 1.9 and 4.0 rad/s, read by eye from the slow and fast panels of Figure 3d with\nthe 8 Hz theta trace as the clock.")
put("**Result: reproduced under the adopted",'''
**Result: reproduced under the adopted noise reading, not under the shared-noise variant.** With
independent noise per unit, sequences are present with theta in 5 of 5 seeds at each of the criterion's
speeds (v/2, v and 2v) and absent without theta in all: activity is no longer confined to cycles (population
minimum over maximum 0.75 to 0.79 against 0.004 to 0.005), and the bump moves within a cycle no faster
than the cue carries it (speed ratio 1.0, against 5.0 to 33.4 with theta). The bump still follows the cue
(travel 1.00 times the cue speed), and units keep fields of 8.34, 5.90 and 3.32 cycles of 8 Hz at v/2, v
and 2v, longer than three cycles in every seed. Counted over every run above half the peak they are 1.33,
4.48 and 3.23 cycles, so they hold at v and 2v under that count.

At the speeds read from the panels, the slow cue gives the same result (4.23 cycles without theta, 5 of 5
seeds). At the fast cue fields fall below three cycles both with theta (2.74) and without (2.22): a bump
that fast passes each unit in less than three cycles whatever theta does, so there the three-cycle rule
says nothing about losing theta. The fields need a strong enough cue, as the paper says: at v, fields without
theta last 1.6 to 2.2 cycles with I_L of 0.5 to 1 and exceed three cycles in every seed from I_L = 2. With one
noise process shared by all units, fields without theta last 2.78, 3.00 and 2.28 cycles at v/2, v and 2v, not
longer than three, so the outcome rests on the noise reading, taken from the paper's Figure 3c,d. That
dependence is itself tied to the noise amplitude: with shared noise of 5/sqrt(2) fields at v last 4.10 cycles
(5 of 5 seeds).
''')
put("**Result: reproduced at I = 6",'''
**Result: reproduced at I = 6 and I = 10, not at I = 4, resting on the reading of "high".** With
theta the field sequence travels at 2.99 rad/s and fields last 0.43 s (adopted noise reading). Without
theta, at I = 10 the bump forms (concentration 0.88) and travels at 14.8 rad/s, and at I = 6 at 6.4
rad/s, faster than with theta in every seed, while fields last 0.15 and 0.22 s around the peak,
shorter in every seed. At I = 4 the bump is weak (concentration 0.30) and travels at 2.6 rad/s on
average, faster than with theta in one seed of five. The shared-noise variant gives a faster bump at all
three levels. Supplementary Figure 10c plots the DC input from 1 to 10, so I = 6 and 10 lie in the paper's
range, and I = 10 is the reading adopted.

The grid over DC and noise has the shape of Supplementary Figure 10c: with theta, coherence and speed are
nearly flat (0.80 to 0.86 and 2.8 to 4.0 rad/s); without theta, coherence is low at low DC and rises with it,
later when the noise is stronger. One difference from the paper remains. In Supplementary Figure 10b the bump
at the high DC level circles the ring in about 0.07 s (read by eye), some 85 to 90 rad/s. The model here
reaches 14.8 rad/s at I = 10 and 57.6 rad/s even at I = 100. The direction of the claim does not depend on it, but the
panel's setting is not one found here, and it is asked of the authors.
''')
Z="## Summary"
rep(Z,'''the structure of the noise chosen here (the noise from the paper's Figure 3c,d); the measures of
sequences and fields are the claims file's, since the paper gives none.''','''the structure and amplitude of the noise chosen here (the structure from the paper's Figure 3c,d); the
measures of sequences and fields are the claims file's. The paper plots model field durations and speed
ratios (Supplementary Figures 9b,g and 10c) without defining them; they are compared with the model above
and do not decide an outcome.''')
rep(Z,'''No session is a
muscimol, saline, pre- or post-injection session, there is no linear track, and the rat is not one of
the paper's three rats, whose wheel runs were 9 or 10 s; the data set lists the paper among three that
used "some of these data" but holds none of the data its findings rest on.''','''No session is
identified as a muscimol, saline, pre- or post-injection session, there is no linear track, and the wheel
runs are longer than those of the paper's three rats, 9 or 10 s; the data set lists the paper among three
that used "some of these data", but no recording its findings rest on could be identified in it.''')
for c in C:
    t=''.join(c['source']); assert '—' not in t and '\u2013' not in t and ' rather ' not in t, t[:80]
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cp entries/wang-2014/reproduce_wang_2014.ipynb $TMPDIR/pre2.ipynb; python3 $TMPDIR/nb2.py && (time timeout 3500 python tools/entry.py all entries/wang-2014) 2>&1 | tail -25; date -u
```

```
Installed kernelspec registry-wang-2014 in executed/wang-2014/.venv/share/jupyter/kernels/registry-wang-2014
0 error(s)
pass  reproduce_wang_2014.ipynb  (586 s)

real	9m53.726s
user	15m23.627s
sys	5m37.307s
Mon Dec 28 05:08:14 UTC 2026
```

**Agent**

The clean run passed in 9.8 minutes; it took 34 before. Now I'll check the conclusions against the executed outputs.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/wang-2014/reproduce_wang_2014.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source']); o=''.join(''.join(x.get('text',[])) for x in c['outputs'])
    errs=[x for x in c['outputs'] if x['output_type']=='error' or x.get('name')=='stderr']
    if errs: print(i,"STDERR/ERR",str(errs)[:500])
    if 'INV = ' in s: print(i,o[:260])
    if s.startswith('# What each') : print(i,o[:9000])
    if s.startswith(('CC =','# "Strong','# Speed and','print(f"notebook','# Against','# How the','# What the corr')): print(i,o[:2600])
    if 'Network rate' in s: print(i,o,[x['output_type'] for x in c['outputs']])
E
grep -n "acquisition\|System" -r paper/hc-5.data-description.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent**

Every sentence I checked matches the outputs, MD5 is verified for all 13 archives, and the inventory took 396 s. That leaves the record, the questions file, the README and the metadata.

**Agent calls Bash**

```bash
head -8 questions/chen-2017.yaml questions/deweese-2004.yaml; cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/wang-2014-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def sub(o,k,a,b):
    assert o[k].count(a)==1,(a,o[k].count(a)); o[k]=o[k].replace(a,b)
c=O['cells-per-recording']
c['notes']=("The counts are per recording of the paper's three rats, from the pre or post sessions of their muscimol recordings, whose doors opened after 9 (rat 1) or 10 s (rats 2 and 3) of wheel running. The data set holds one rat (i01), recorded in June 2008, whose alternation wheel runs last a median of 19.7 s (150 runs, 5th to 95th percentile 14.0 to 27.6 s, shortest 12.1 s), so it is not one of the paper's rats, and no session is identified as pre or post. "
 "As a variant that decides nothing, the paper's detection with default parameters was run on the seven alternation sessions of rat i01 (first 10 s of each wheel run). With the strictest reading (CA1 shanks, field margin at most 0.5 s, fields inside the profile, maze runs from the stem) it gives 14.3 episode and 13.9 place cells per recording, counting each neuron once. Over 32 readings the means run from 14.3 to 51.6 episode cells and from 3.9 to 51.4 place cells; one reading (43.6 and 20.4) matches a rat of the paper (rat 1) on both counts, which is weak evidence given the spread and the wheel-run lengths.")
f=O['fig1d-theta-power']
f['notes']="Needs pre and muscimol sessions of the alternation task; no session of the data set is identified as a muscimol, saline, pre or post session (no description, note or file name mentions an injection). Theta alone cannot tell, since the paper's 81% reduction is relative to a pre session, which is missing."
O['fig5c-platform-info']['notes']=O['fig5c-platform-info']['notes'].replace("recorded without injections and with no label of novelty","with no label of an injection or of novelty")
assert "no label of an injection" in O['fig5c-platform-info']['notes']
m=O['fig3c-model-theta-builds-fields']
m['notes']=("A simulation; it uses no recorded data, so it says nothing about the data set. With theta (adopted noise reading, 5 seeds) activity is confined to theta cycles (population minimum over maximum 0.002) and the bump moves forward within every cycle by a median 0.71 rad at 13.5 rad/s, so theta sequences are present in 5 of 5 seeds; without theta they are present in 0 of 5 and the activity is scattered (concentration 0.19 against 0.84). Fields with theta last 0.431 s, 3.01 cycles of 7 Hz around the peak (2.96 to 3.12 over seeds, 2 of 5 above three cycles), 2.98 cycles counting every run, against 1.33 and 0.65 cycles without theta (ratios 2.26 and 4.57). With a 0.05 ms step the mean is 3.00 (3 of 5 seeds above three), with 30 s simulated 2.98 (0 of 5), with noise of 5/sqrt(2) 3.01 (4 of 5), with the shared-noise variant 2.88 (0 of 5). The sequence part and the disruption by removing theta hold; the field length sits at the criterion's threshold of three cycles and does not clearly exceed it, hence partially reproduced. "
 "The paper does plot model field durations, without saying where the field's edge is. Supplementary Figure 9g shows about 0.9 to 1.0 s at 7 Hz and amplitude 30 (read by eye); here the field lasts 0.65, 0.77 and 0.87 s with the edge at 20, 10 and 5% of the peak. The theta sequence travels 4.5 times faster than the field sequence, against about 5 in Supplementary Figure 9b, and both measures change with theta frequency and amplitude as in Supplementary Figure 9g. The statement is therefore better supported than the half-peak measure alone suggests. Whether the claims file misreads the paper in saying that it gives no measure is asked in questions/wang-2014.yaml. Open for the authors - the edge of a field, and what has the standard deviation 5 in the noise.")
g=O['fig3d-model-cues-keep-fields']
g['notes']=("A simulation; it uses no recorded data. Adopted noise reading, 5 seeds. With theta and cues (I_L = 5) sequences are present in 5 of 5 seeds at each of the criterion's cue speeds (pi/5, 2pi/5 and 4pi/5 rad/s). Without theta no seed has them (population minimum over maximum 0.75 to 0.79 against 0.004 to 0.005 with theta; speed within a cycle 1.0 times the bump's mean travel against 5.0 to 33.4), the bump travels at 1.00 times the cue speed, and fields around the peak last 8.34, 5.90 and 3.32 cycles of 8 Hz, above three cycles in 5 of 5 seeds at each speed (counting every run 1.33, 4.48 and 3.23 cycles). "
 "Variants. At the speeds read by eye from Figure 3d, 1.9 rad/s gives fields of 4.23 cycles without theta (5 of 5 seeds above three); at 4.0 rad/s they last 2.22 cycles without theta and 2.74 with it, so there the three-cycle rule fails with or without theta. The part of the statement on cue strength holds - at 2pi/5 rad/s fields without theta exceed three cycles in no seed at I_L of 1 or less and in every seed from I_L = 2. With shared noise, fields without theta last 2.78, 3.00 and 2.28 cycles (above three in 2, 2 and 0 of 5 seeds), so the outcome rests on the noise reading; with shared noise of 5/sqrt(2) they last 4.10 cycles at 2pi/5 (5 of 5). The question for the authors is whether the noise is independent in each unit.")
h=O['figs10-model-dc-no-fields']
h['notes']=("A simulation; it uses no recorded data. Adopted noise reading, 5 seeds. With theta the field sequence travels at 2.99 rad/s and fields last 0.431 s. Without theta, at I = 10 the bump (concentration 0.88) travels at 14.85 rad/s and at I = 6 at 6.35 rad/s, faster than with theta in 5 of 5 seeds, and fields last 0.147 and 0.224 s, shorter in 5 of 5. At I = 4 the bump is weak (concentration 0.30) and travels at 2.60 rad/s, faster in 1 of 5 seeds. The shared-noise variant gives a faster bump at all three levels (3.94, 6.42, 14.67 rad/s). Over DC inputs of 1 to 10 and noise of 0 to 10, coherence and speed vary as in Supplementary Figure 10c. "
 "One difference remains. In Supplementary Figure 10b the bump at the high level circles the ring in about 0.07 s (read by eye), some 85 to 90 rad/s, while the model here reaches 14.8 rad/s at I = 10 and 57.6 at I = 100. The direction of the claim does not depend on it.")
sig=("Assumption. \"Driven by white noise with a standard deviation 5\" is read as a stationary standard deviation of 5. Other readings were run for all three claims - 5/sqrt(2), which gives the same results; 0.354 (noise redrawn at each 0.1 ms step), with which the network without theta or cues forms a fast bump, unlike Figure 3c; and 35.4 (white noise in seconds), with which no sequences or long fields form even with theta.")
win=("Theta cycles are taken from trough to trough of the theta input. Before round 1 they ran from peak to peak, which cut each burst of activity in two; the notebook shows both. The change alters the within-cycle displacement and speed, not the field lengths or any outcome.")
for o in (m,g,h):
    D=o['deviations']
    k=[i for i,x in enumerate(D) if x.startswith('Assumption. The noise')][0]; D.insert(k+1,sig)
    k=[i for i,x in enumerate(D) if x.startswith('The paper gives no measure')][0]
    D[k]=D[k].replace("The paper gives no measure of theta sequences or fields in the model; the claims file's measures are used","The paper plots model field durations and speeds (Supplementary Figures 9b,g and 10c,f) but defines no measure; the claims file's measures are used")
    assert D[k].startswith("The paper plots"); D[k]+=" A sweep of both thresholds is shown; under the adopted noise reading no setting changes a count of seeds for the conditions swept."
    D.insert(k+1,win)
k=[i for i,x in enumerate(g['deviations']) if x.startswith('The cue speed')][0]
g['deviations'][k]="The cue speed for Figure 3d is not stated in the text; the criterion's readings (2pi/5 rad/s, the 2D case's speed, and half and twice it) are all run, and 1.9 and 4.0 rad/s, read by eye from the slow and fast panels of Figure 3d, are shown as variants. Following the cue is judged as the bump's mean travel within 20% of the cue speed, a threshold set here."
k=[i for i,x in enumerate(h['deviations']) if x.startswith('Assumption. The high DC')][0]
h['deviations'][k]="Assumption. The high DC level is not given; the readings I = 4, 6 and 10 differ in outcome at I = 4. I = 10 is adopted because Supplementary Figure 10c plots the DC input from 1 to 10; I = 6 gives the same outcome."
F=d['findings']
F[0]['statement']=("CRCNS hc-5 names this paper among three that used some of its data, but none of the recordings the paper's findings rest on could be identified in it. Its 13 sessions are of one rat (i01) recorded on 1 to 19 June 2008 (dates in the .xml files) in the alternation maze (wheel runs with a median of 19.7 s over 150 runs, none shorter than 12.1 s), its home cage and an open platform. No session is labelled as a muscimol, saline, pre- or post-injection session, and no description, note or file name mentions an injection; there is no linear track; the paper's rats ran 9 or 10 s before the doors opened; and the acquisition system, where stated (three platform sessions), is RC Electronics, while the paper used Amplipex. All 26 claims on recorded data are blocked. The data are consistent with the rat of Pastalkova et al. (2008) and Mizuseki et al. (2009), the other papers the descriptor names. A statement of which sessions this paper used, and of each session's injection status, would settle it.")
k=[i for i,x in enumerate(F) if x['statement'].startswith('The .xml description of i01_maze08.001')][0]
F[k]['statement']+=" The .xml of i01_maze09.002 gives 60 min, against 38 min in the descriptor and 38.8 min of data, and that of i01_maze08.004 gives 34 min, against 24 min and 25.0 min."
k=[i for i,x in enumerate(F) if x['kind']=='methods_unavailable'][0]
F[k]['statement']=("For the authors. (1) The model's noise eta(t) is printed without a unit index; is it independent in each unit, as Figure 3c,d suggest, or shared by all units? The outcome of Figure 3d depends on it here. (2) Is 5 the stationary standard deviation of the Ornstein-Uhlenbeck process, or that of the white noise that drives it, and in what units? (3) How is firing field duration measured in Supplementary Figures 9g and 10f? With the published parameters fields last 0.43 s at half the peak rate and 0.87 s at 5% of it, against about 0.9 to 1.0 s in Supplementary Figure 9g. (4) What are the cue speeds of Figure 3d, and what DC level is the high level of Supplementary Figure 10b? The bump there circles the ring in about 0.07 s, which the model run here does not reach even at I = 100. (5) How long were the simulations, and what was the integration step?")
# verification
blk="No change to the outcome. "
no="The verifier's reason is given for the group of claims this one belongs to. "
def V(claim,out,reason,resp): return dict(claim=claim,agrees=True,outcome=out,reason=reason,response=resp)
R=[]
R.append(V('cells-per-recording','blocked',"The seven alternation sessions have wheel-run medians of 15.3-23.1 s, and the shortest run is 12.1 s. The paper's rats ran 9 or 10 s. The count can be computed on rat i01, but only as a variant; the criterion allows a match to any of the three rats, so the counts should have been shown as a variant.",
 "Added the variant, with the paper's detection at default parameters on all seven alternation sessions and every open reading shown. The outcome stays blocked."))
r1="These need pre, muscimol and post sessions, and none is identified."
for x in ['fig1d-theta-power','fig1e-performance','fig1e-performance-restored','figs1-activity-unchanged']: R.append(V(x,'blocked',r1,"No change to the outcome."))
R[1]['reason']+=" \"No session shows the loss of theta\" is stronger than the evidence: an 81% reduction needs a pre-injection reference, and there is none; some values are low; i01_maze16.002 rises from 3.87 to about 20 across thirds, with no comment. The blocking rests on the metadata, not on this check."
R[1]['response']="Corrected. The notebook and the record now say that the block rests on the metadata and that theta cannot settle it, name the low sessions, and comment on i01_maze16.002 with the number of running windows behind each third. The ratios with a shifted running mask, computed but not reported before, are printed. A table of each session's acquisition system, wheel-run lengths and laboratory notes was added."
for x in ['fig2c-wheel-field-info','fig2b-wheel-sequence-lost','figs4a-residual-fields-early','fig2d-wheel-rate','fig2e-wheel-theta-sequences','fig2h-maze-field-info','fig2i-maze-order-preserved','fig2j-maze-theta-sequences','figs5-compression-lost']:
    R.append(V(x,'blocked',"Same reason as the Figure 1 claims (needs pre, muscimol and post sessions, and none is identified).","No change to the outcome."))
for r in R:
    if r['claim'] in('fig2h-maze-field-info','fig2i-maze-order-preserved'):
        r['reason']+=" The Results cite Fig. 2g for maze information and Fig. 2h,i for field order; the claims file gives 2f-h and 2g,i."
        r['response']="No change to the outcome. The panel is asked of a reader in questions/wang-2014.yaml."
R.append(V('fig3c-model-theta-builds-fields','partially_reproduced',
 "With theta, sequences are present in 5/5 seeds. Without theta, sequences are in 0/5 and fields last 1.33 cycles. The \"longer than three cycles\" condition is not robustly met: the mean is 3.01, but only 2/5 seeds exceed 3. It is 2.98 with 0/5 seeds at 30 s, and 2.88 with 0/5 under common noise. The claims file's statement that the paper gives no measure of model fields or sequences is a misreading: Supp. Fig. 9g plots firing field duration (about 0.9-1.0 s at 7 Hz and amplitude 30) and Supp. Fig. 9b and 9g the ratio of theta-sequence to field-sequence speed, about 5. The qualitative claim is therefore probably better supported than the half-peak criterion suggests. No other reading of sigma than the stationary s.d. was run.",
 "Outcome kept. Added field durations at edges of 50, 20, 10 and 5% of the peak, the speed ratio, their dependence on theta frequency and amplitude, four readings of sigma, a sweep of the two sequence thresholds, and rate rasters. The misreading is asked of a reader in questions/wang-2014.yaml. Adding the speed ratio exposed an error the report does not mention. The cycle windows began at the peak of the theta input and cut each burst in two. They now run from trough to trough, which raises the ratio from 1.05 to 4.5 and the forward cycles from 98 to 100%, and leaves the field lengths and the outcome as they were."))
R.append(V('fig3d-model-cues-keep-fields','reproduced',
 "Adopted noise, speeds v and 2v: sequences go from 5/5 to 0/5 seeds without theta. Fields stay at 5.90 and 3.32 cycles (5/5 seeds each) and travel at 1.00 times the cue speed. Speed v/2 is not a valid test, because sequences are absent there even with theta. Under common noise the field condition is not robust: 2/5 seeds at v, 0/5 at 2v. The Figure 3d speeds can be estimated from the panels, about 1.9 rad/s (slow) and 4 rad/s (fast); at 1.9 fig3d still holds, and at 4.2 the three-cycle rule fails regardless of theta. frac_cycles_forward is 95-100% without theta because the cue itself moves the bump. The dependence on cue strength is untested.",
 "Outcome kept. Added the two panel speeds, seven cue strengths, and the speed within a cycle over the mean travel, which is 1.0 when only the cue moves the bump. With the corrected cycle windows sequences are present with theta at v/2 in 5 of 5 seeds, so v/2 is now a valid test and gives the same result. The cue speeds are asked of a reader in questions/wang-2014.yaml. simulate now defaults to the adopted noise reading."))
R.append(V('figs10-model-dc-no-fields','reproduced',
 "At I = 6 and 10 the bump moves at 6.36 and 14.85 rad/s, against 2.99 with theta. Fields are 0.224 and 0.147 s, against 0.431 s, in 5/5 seeds. I = 4 fails on speed under the adopted noise (2.61 rad/s, 1/5 seeds faster). Supp. Fig. 10c has a DC axis reaching 10, so I = 6 and 10 are within the paper's range.",
 "Outcome kept. Added speed and coherence over DC input and noise for Supplementary Figure 10c, a raster at I = 10, and DC inputs up to 100. These show that the bump of Supplementary Figure 10b is about six times faster than the model at I = 10, which is recorded in the notes and asked of the authors. The speed at I = 6 is now 6.35 and at I = 4 2.60, from the corrected cycle windows."))
for x in ['fig4b-linear-track-info','fig4b-linear-track-theta-modulation','fig4a-linear-track-remap','figs11-control-fields-stable']: R.append(V(x,'blocked',"The archive has no linear-track session.","No change to the outcome."))
for x in ['fig5c-platform-info','fig5b-platform-wall-fields','figs14-no-stable-fields','figs15-higher-speed','figs16-small-platform']:
    R.append(V(x,'blocked',"Five large-platform sessions exist, but none is labelled muscimol, saline or post."+(" The fallback in fig5c (muscimol against post) is also impossible." if x.startswith('fig5c') else ""),"No change to the outcome."))
for x in ['fig6-repeated-muscimol-low','fig6-repeated-post-normal','fig6-familiar-impervious']: R.append(V(x,'blocked',"There is no muscimol series or familiarization series.","No change to the outcome."))
assert {r['claim'] for r in R}==set(O) and len(R)==29
d['verifications']=[dict(date='2026-12-28',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper. The verifier queried the archive's S3 listing, filelist.txt and the CRCNS hc-5 page, and ran hc5.simulate and hc5.model_measures on synthetic inputs and small seed sets. It did not re-run the notebook or download the data set. Report in transcripts/wang-2014/verifier-1-report.md. The notebook and helper were changed after this round. Points of the report not tied to one claim were also taken up - the descriptor's statement that this paper used some of the data is now addressed, the MD5 of every archive is checked against the streamed bytes (13 of 13 match), and the runtime is corrected.",results=R)]
class D(yaml.SafeDumper): pass
D.increase_indent=lambda self,flow=False,indentless=False: yaml.SafeDumper.increase_indent(self,flow,True)
t=yaml.dump(d,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
assert '—' not in t and '–' not in t and ' rather ' not in t
open(p,'w').write(t)
q=dict(paper='doi:10.1038/nn.3904',questions=[
 dict(claim='fig3c-model-theta-builds-fields',asked='2026-12-28',
  question="The criterion says that the paper gives no measure of theta sequences or fields in the model, and fixes a field's duration as the time above half the peak rate, with more than three cycles for \"several\". Supplementary Figure 9g plots the model's firing field duration against theta frequency and amplitude, and Supplementary Figures 9b and 9g the ratio of theta sequence speed to field sequence speed. Should the criterion use these (about 0.9 to 1.0 s, 6 to 7 cycles, at 7 Hz and amplitude 30, and a ratio of about 5, both read by eye), and what should it say about the field's edge, which the paper does not define?",
  passage="\"(g) Firing field duration (top) and ratio of theta sequence speed to episode field sequence speed (bottom) as a function of theta frequency and theta power.\" and \"(b) Left: the speed of theta sequences and of firing field sequences as a function of connection asymmetry. Right: ratio of the theta sequence speed to the firing field sequence speed as a function of connection asymmetry.\" (Supplementary figure 9 legend). The claims file's opening comment says the figures were not rendered.",
  why="The outcome is partially reproduced only because the half-peak duration sits at three cycles (3.01 on average, 2 of 5 seeds above). With the field's edge at 5% of the peak the model gives 0.87 s (6.1 cycles), close to the plotted value, and its speed ratio is 4.5, so a criterion built on the paper's plots could give reproduced."),
 dict(claim='fig3d-model-cues-keep-fields',asked='2026-12-28',
  question="The criterion says that the speed of the cue is not given for Figure 3d and reads it as 2pi/5 rad/s, half and twice it. The speeds can be estimated from the slow and fast panels of Figure 3d, with the 8 Hz theta trace as the clock, as about 1.9 and 4 rad/s. Should these be the readings, and if so, how should fields be judged at the fast speed, where a bump passes a unit in less than three cycles even with theta?",
  passage="\"(d) Data are presented as in c, but in the presence of slow (middle) and fast (bottom) changing sensory cues. Gray trace: ongoing theta input.\" (Figure 3 legend), and the panels of Figure 3d",
  why="At 1.9 rad/s the claim holds as at the criterion's speeds (fields of 4.23 cycles without theta). At 4.0 rad/s fields last 2.22 cycles without theta and 2.74 with it, so the three-cycle rule would fail for a reason unrelated to theta. The outcome under the present criterion does not change."),
 dict(claim='fig2h-maze-field-info',asked='2026-12-28',
  question="The source gives Figure 2f-h. The Results cite Figure 2g for the firing field information in the maze. Should the source be Figure 2g (with 2f for the maintained fields)?",
  passage="\"There was a small, but significant, decrease in firing field information (pre-muscimol: 1.4 ± 0.67 bits, muscimol: 1.2 ± 0.8 bits; K-S, P < 0.05; Online Methods, Fig. 2g and Supplementary Fig. 7)\" (Results, MS inactivation impairs memory and the wheel firing fields, paragraph 3)",
  why="It cannot change the outcome, which is blocked for lack of data. It would point a later attempt at the wrong panel."),
 dict(claim='fig2i-maze-order-preserved',asked='2026-12-28',
  question="The source gives Figure 2g,i. The Results cite Figure 2h,i for the order of firing fields along the maze arms. Should the source be Figure 2h,i?",
  passage="\"but the order of firing fields along the maze arms was preserved (r = 0.4 ± 0.06, Kruskal-Wallis test (K-W), df = 2, P > 0.05; Fig. 2h,i)\" (Results, MS inactivation impairs memory and the wheel firing fields, paragraph 3)",
  why="It cannot change the outcome, which is blocked for lack of data. It would point a later attempt at the wrong panel.")])
open('questions/wang-2014.yaml','w').write(yaml.dump(q,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
# README, entry.yaml
r=open('entries/wang-2014/README.md').read()
def s2(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
s2("of one rat (i01) recorded in June 2008 without any injection: alternation sessions with 15-20 s wheel\nruns, home-cage wheel running and open-platform exploration. None of the paper's medial septum\nmuscimol or saline recordings, its linear track or its platform experiments are in it, so every\nclaim on recorded data is blocked.",
"of one rat (i01) recorded in June 2008, none labelled as an injection session: alternation sessions with\nwheel runs of 12 s and more (median about 20 s), home-cage wheel running and open-platform exploration.\nNone of the paper's medial septum muscimol or saline recordings, its linear track or its platform\nexperiments could be identified in it, so every claim on recorded data is blocked. The paper's cell\ndetection is run on this rat as a description only.")
s2("The notebook streams all 130 GB of the data set's archives to list their contents and read each","In the model, fields with theta last 3.01 theta cycles at half their peak rate, right at the claims file's\nthreshold of three, which is why Fig. 3c is only partially reproduced. The model otherwise behaves as the\npaper's supplementary figures show.\n\nThe notebook streams all 130 GB of the data set's archives to list their contents and read each")
open('entries/wang-2014/README.md','w').write(r)
e=open('entries/wang-2014/entry.yaml').read(); assert "runtime_minutes: 24" in e
open('entries/wang-2014/entry.yaml','w').write(e.replace("runtime_minutes: 24","runtime_minutes: 10"))
E
python3 $TMPDIR/rec.py && python tools/entry.py check entries/wang-2014 2>&1 | tail -15; ls tools/*valid* tools/*check* 2>/dev/null; sed -n 1,40p questions/README.md | head -3; git status --short | grep -v "tools/\|docs/\|schemas/"; date -u
```

```
==> questions/chen-2017.yaml <==
dandiset: "000015"
paper: doi:10.1016/j.neuron.2017.05.005
questions:
- claim: ephys-pt-it-onset-not-detected
  asked: 2026-10-21
  question: The tagged units of Li et al. (2015) are on DANDI (dandiset 000010, 45 PT and 27 IT, see
    li2015-tagged-units-link). How is the onset test of fig8d-pt-earlier-than-it to be applied to
    them? (1) The spike counts for the 3-way ANOVA, the paper's own 400 ms windows in 100 ms steps or

==> questions/deweese-2004.yaml <==
questions:
- claim: culling-controls
  question: Does the paper's random culling control apply the 10-trial tone criterion again after
    the random removal? The criterion says "the tone criteria are then applied". Read that way, a
    control that removes as many trials per tone as LFP-based culling drops exactly the tones that
    LFP-based culling drops, and here it gives 3.82 mV, not the paper's 4.5 mV with "no effect".
    Without the criterion applied again (every tone included before culling kept), the
    LFP-matched control gives 4.83 mV (SD over 20 simulations 0.97). The paper's own results
error: attempts/wang-2014-01.yaml: not valid YAML: while scanning a simple key
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 22,34p attempts/wang-2014-01.yaml; ls -la scripts .bashrc | head -4
```

```
platform: GitHub Actions
url: https://github.com/catalystneuro/encore/actions/runs/42692838519
outcomes:
-
claim: cells-per-recording
outcome: blocked
blocked_by: data_missing
notes: The counts are per recording of the paper's three rats, from the pre or post sessions of their
muscimol recordings, whose doors opened after 9 (rat 1) or 10 s (rats 2 and 3) of wheel running. The data
set holds one rat (i01), recorded in June 2008, whose alternation wheel runs last a median of 19.7 s (150
runs, 5th to 95th percentile 14.0 to 27.6 s, shortest 12.1 s), so it is not one of the paper's rats, and
no session is identified as pre or post. As a variant that decides nothing, the paper's detection with
default parameters was run on the seven alternation sessions of rat i01 (first 10 s of each wheel run).
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 28 04:33 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 28 04:33 scripts
```

**Agent**

My YAML dumper override stripped the indentation. I'll restore the three files from git and regenerate them with the default dumper.

**Agent calls Bash**

```bash
git show HEAD:attempts/wang-2014-01.yaml > attempts/wang-2014-01.yaml; git show HEAD:entries/wang-2014/README.md > entries/wang-2014/README.md; git show HEAD:entries/wang-2014/entry.yaml > entries/wang-2014/entry.yaml
sed -i '/^D.increase_indent/d' $TMPDIR/rec.py && python3 $TMPDIR/rec.py && python tools/entry.py check entries/wang-2014 2>&1 | tail -15
python3 - <<'E'
import yaml,re
d=yaml.safe_load(open('attempts/wang-2014-01.yaml')); old=yaml.safe_load(__import__('subprocess').check_output(['git','show','HEAD:attempts/wang-2014-01.yaml']))
print([ (a['claim'],a['outcome'],b['outcome']) for a,b in zip(d['outcomes'],old['outcomes']) if a['outcome']!=b['outcome']], len(d['outcomes']), len(d['verifications'][0]['results']))
q=yaml.safe_load(open('questions/wang-2014.yaml')); print([x['claim'] for x in q['questions']])
for f in ['attempts/wang-2014-01.yaml','questions/wang-2014.yaml','entries/wang-2014/README.md','entries/wang-2014/hc5.py']:
    t=open(f).read(); print(f, '—' in t, bool(re.search(r'\brather\b',t)))
nb=__import__('json').load(open('executed/wang-2014/reproduce_wang_2014.ipynb')); s=__import__('json').load(open('entries/wang-2014/reproduce_wang_2014.ipynb'))
print("executed matches source:", [''.join(c['source']) for c in nb['cells']]==[''.join(c['source']) for c in s['cells']])
import difflib
E
sed -n 24,48p attempts/wang-2014-01.yaml; grep -n "^verifications" -A22 attempts/wang-2014-01.yaml; git status --short claims executed entries attempts questions; ls executed/wang-2014; date -u
```

```
0 error(s)
[] 29 29
['fig3c-model-theta-builds-fields', 'fig3d-model-cues-keep-fields', 'fig2h-maze-field-info', 'fig2i-maze-order-preserved']
attempts/wang-2014-01.yaml False False
questions/wang-2014.yaml False False
entries/wang-2014/README.md False False
entries/wang-2014/hc5.py False False
executed matches source: True
- claim: cells-per-recording
  outcome: blocked
  blocked_by: data_missing
  notes: The counts are per recording of the paper's three rats, from the pre or post sessions of their
    muscimol recordings, whose doors opened after 9 (rat 1) or 10 s (rats 2 and 3) of wheel running. The
    data set holds one rat (i01), recorded in June 2008, whose alternation wheel runs last a median of
    19.7 s (150 runs, 5th to 95th percentile 14.0 to 27.6 s, shortest 12.1 s), so it is not one of the
    paper's rats, and no session is identified as pre or post. As a variant that decides nothing, the
    paper's detection with default parameters was run on the seven alternation sessions of rat i01 (first
    10 s of each wheel run). With the strictest reading (CA1 shanks, field margin at most 0.5 s, fields
    inside the profile, maze runs from the stem) it gives 14.3 episode and 13.9 place cells per recording,
    counting each neuron once. Over 32 readings the means run from 14.3 to 51.6 episode cells and from
[... 47 more lines not kept]
```

**Agent**

I've taken up every point in the round-1 report, and no outcome changed. `entry.py all` passes from a clean environment in 9.8 minutes (34 before), and I checked the conclusions against the new outputs. Nothing is committed.

**Outcomes**
- The verifier agrees with all 29 outcomes, recorded claim by claim under `verifications`.
- 26 claims are blocked (`data_missing`), `fig3c` is partially reproduced, and `fig3d` and `figs10` are reproduced.

**An error the report did not mention**
- The model's theta cycles were cut at the peak of the theta input, which split each burst of activity in two. They now run from trough to trough.
- The ratio of theta-sequence speed to field-sequence speed goes from 1.05 to 4.5; the paper plots about 5.
- Sequences now also appear with theta at the slowest cue speed. Field lengths don't change.

**Added**
- **Fig. 3c:**
  - Field durations at four edge definitions. At 5% of the peak they last 0.87 s, close to the 0.9 to 1.0 s the paper plots.
  - Four readings of the noise amplitude, a sweep of the sequence thresholds, and rate rasters.
- **Fig. 3d:** the two cue speeds read from the panels, and seven cue strengths.
- **Supp. Fig. 10:** speed and coherence over DC input and noise.
- **Rat i01:** episode and place cell counts as a variant only. One of 32 readings matches a rat of the paper, which I treat as weak evidence.
- **Archive:** a per-session recording table, and MD5 checks that match for all 13 archives.

**Corrected**
- The blocks now rest on the metadata, not on theta strength.
- The descriptor's statement that this paper used some of these data is now addressed.
- The model code defaults to the adopted noise reading.

**Questions for a reader** are in `questions/wang-2014.yaml`: the paper's own model measures (`fig3c`), the Fig. 3d cue speeds, and the source panels for `fig2h` and `fig2i`. I did not change the claims file.

**Still open**
- In Supp. Fig. 10b the high-input bump circles the ring in about 0.07 s, roughly six times faster than this model at I = 10. No input up to 100 reaches that speed. This is recorded and asked of the authors.
- No output can show that the sequence thresholds were set before the model was run, so I dropped that statement. With the adopted noise reading, no threshold setting in the sweep changes the result.
- The injection status of each session can't be established from the archive.
- My figure readings are by eye.

## End of run

52 turns, 25 minutes, $4.03 at API prices, result: success.
