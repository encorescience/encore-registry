# ammann-2025 · author-revise-1 · run 52080954771

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/ammann-2025/verifier-1-report.md; ls -la entries/ammann-2025 transcripts/ammann-2025 paper questions 2>&1; git log --oneline | head -5
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/bgl0w4gmy.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/blzd93fav.txt

Preview (first 2KB):
Sun Dec 27 08:29:23 UTC 2026
## A. Outcomes

Tested: 15 claims. Blocked: 15 claims.

| Claim | Outcome | Reason |
|---|---|---|
| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 15: BF+0 is 0.352 (RMT) and 0.580 (test MEP), both below 1. All four means are within tolerance (47.14/46.3; 1.467/1.347). |
| `fig2ab-isi-similar` | reproduced | Cell 18: the BFincl of interval is 0.24/0.162 (PD) and 0.353/0.192 (HC), below 1 under both subject-term readings. |
| `fig2-hemispheres-similar` | reproduced | Cell 20: BFincl is 0.478/0.417 (PD) and 0.81/0.667 (HC), and the paired BF+0 is 0.551. All are below 1, and the four means are within tolerance. |
| `fig2c-sici-reduced-in-pd` | reproduced | Cell 22: -39.8 against -58.6%, BF+0 = 3.57 (above 3). The margin is thin: 2.57 without the outlier, a variant the criterion does not use. |
| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 24: r = 0.149 (BF 0.488) and tau = 0.128 (BF 0.727). Both BFs are at most 3, and also below 1. |
| `fig3a-sst12-lower-in-pd` | reproduced | Cell 26: 6.6 against 9.34, BF-0 = 7.98e4. |
| `fig3b-deficit-not-item-specific` | reproduced | Cell 29: BFincl is 4.09e9 (items), 8.27e3 (group) and 0.00686 (interaction). |
| `anosmia-proportions` | partially_reproduced | Cell 31: patients 23/45 = 51.1%. Controls are 2/35 = 5.7%, outside 9.3 ± 0.93. |
| `fig3c-sst12-updrs-no-correlation` | reproduced | Cell 33: r = -0.163 (BF 0.552) and tau = -0.067 (BF 0.351). |
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/ammann-2025/verifier-1-report.md"
}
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

```
1	## A. Outcomes
2	
3	Tested: 15 claims. Blocked: 15 claims.
4	
5	| Claim | Outcome | Reason |
6	|---|---|---|
7	| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 15: BF+0 is 0.352 (RMT) and 0.580 (test MEP), both below 1. All four means are within tolerance (47.14/46.3; 1.467/1.347). |
8	| `fig2ab-isi-similar` | reproduced | Cell 18: the BFincl of interval is 0.24/0.162 (PD) and 0.353/0.192 (HC), below 1 under both subject-term readings. |
9	| `fig2-hemispheres-similar` | reproduced | Cell 20: BFincl is 0.478/0.417 (PD) and 0.81/0.667 (HC), and the paired BF+0 is 0.551. All are below 1, and the four means are within tolerance. |
10	| `fig2c-sici-reduced-in-pd` | reproduced | Cell 22: -39.8 against -58.6%, BF+0 = 3.57 (above 3). The margin is thin: 2.57 without the outlier, a variant the criterion does not use. |
11	| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 24: r = 0.149 (BF 0.488) and tau = 0.128 (BF 0.727). Both BFs are at most 3, and also below 1. |
12	| `fig3a-sst12-lower-in-pd` | reproduced | Cell 26: 6.6 against 9.34, BF-0 = 7.98e4. |
13	| `fig3b-deficit-not-item-specific` | reproduced | Cell 29: BFincl is 4.09e9 (items), 8.27e3 (group) and 0.00686 (interaction). |
14	| `anosmia-proportions` | partially_reproduced | Cell 31: patients 23/45 = 51.1%. Controls are 2/35 = 5.7%, outside 9.3 ± 0.93. |
15	| `fig3c-sst12-updrs-no-correlation` | reproduced | Cell 33: r = -0.163 (BF 0.552) and tau = -0.067 (BF 0.351). |
16	| `fig4a-sici-sst12-all` | reproduced | Cell 35: r = -0.501 (BF 1.46e4) and tau = -0.341 (BF 5.55e3). |
17	| `fig4b-sici-sst12-patients` | reproduced | Cell 38: r = -0.454 (BF 38.4) and tau = -0.318 (BF 39.1). Both BFs are above 10. |
18	| `fig4c-sici-sst12-controls` | reproduced | Cell 40: r = -0.496 (BF 34.6) and tau = -0.304 (BF 10.6). |
19	| `supp-facilitation-not-increased` | reproduced | Cell 42: BF+0 is 0.217 (ICF) and 0.0954 (SICF), both below 1/3. |
20	| `supp-icf-sst12-correlation` | partially_reproduced | Cell 44: all
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR entries/ammann-2025 | head -60; ls -la transcripts/ammann-2025 paper questions; wc entries/ammann-2025/* 2>/dev/null; git status --short
```

```
entries/ammann-2025:
total 232
drwxr-xr-x   2 runner runner   4096 Dec 27 08:24 .
drwxr-xr-x 619 runner runner  20480 Dec 27 08:24 ..
-rw-r--r--   1 runner runner   3032 Dec 27 08:24 README.md
-rw-r--r--   1 runner runner   1043 Dec 27 08:24 entry.yaml
-rw-r--r--   1 runner runner  46936 Dec 27 08:24 reproduce_ammann_2025.ipynb
-rw-r--r--   1 runner runner     63 Dec 27 08:24 requirements.in
-rw-r--r--   1 runner runner 130432 Dec 27 08:24 requirements.lock.txt
-rw-r--r--   1 runner runner  19218 Dec 27 08:24 sici.py
paper:
total 528
drwxr-xr-x  2 runner runner   4096 Dec 27 08:29 .
drwxr-xr-x 21 runner runner   4096 Dec 27 08:29 ..
-rw-r--r--  1 runner runner 150903 Dec 27 08:29 10.1002-mds.30171.supp-MDS-40-1085-s002.docx
-rw-r--r--  1 runner runner 311993 Dec 27 08:29 10.1002-mds.30171.supp-MDS-40-1085-s003.docx
-rw-r--r--  1 runner runner  65217 Dec 27 08:29 10.1002-mds.30171.txt

questions:
total 1832
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/ammann-2025-01.yaml; cat entries/ammann-2025/README.md entries/ammann-2025/entry.yaml; ls executed/ammann-2025 2>&1; ls questions/ammann-2025.yaml; cat questions/README.md
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/b4ch2pho2.txt

Preview (first 2KB):
schema_version: 3
id: ammann-2025-01
datasets:
- archive: zenodo
  id: '15053174'
  version: '15053174'
  doi: 10.5281/zenodo.15053174
  relation: primary
paper: doi:10.1002/mds.30171
date: 2026-12-27
entry: ammann-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/ammann-2025/sici.py"
}
```

```
1	"""Loading, MEP measures and JASP-style Bayes factors for Ammann et al. (2025), Zenodo 15053174.
2	
3	Where each parameter comes from ([M], [T], [C], [A], [R], [O] are the shared methods in the header of
4	claims/ammann-2025.yaml):
5	
6	- MEP window, 10 to 60 ms after the test stimulus, peak to peak: [M], paper Methods, Data Analysis.
7	- SICI (%) = 100 x (MEP_CS - MEP_TS) / MEP_TS, intervals pooled by available trials, subject value the
8	  plain mean of the two hemispheres: [M].
9	- Meaning of the state codes: not in the files. Read from the stimulus artifacts (`artifact_ratio`) and
10	  the intervals in Data S1, Transcranial magnetic stimulation (SICI 2 and 3 ms, ICF 10 ms with the
11	  conditioning stimulus first; SICF 1.2, 1.4 and 1.6 ms with it second).
12	- Two states hold the test stimulus alone. They are pooled, as Data S1 gives 12 to 14 test trials
13	  and 6 to 7 per interval.
14	- Recorded muscle: the files hold both FDI muscles and do not say which hemisphere was stimulated. The
15	  target is the FDI with the larger median response to the test stimulus alone (assumption; the MEP
16	  is recorded from the contralateral FDI, Figure 1 legend).
17	- t-test prior Cauchy 0.707 [T]; correlation priors [C]; ANOVA fixed effects scale 0.5 [A], random
18	  effects scale 1 (the default of JASP and of the BayesFactor package it uses; the paper is silent);
19	  regression JZS scale 0.354 with uniform model prior [R].
20	"""
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('entries/ammann-2025/reproduce_ammann_2025.ipynb'))
for i,c in enumerate(d['cells']):
    print(f"\n=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/b3xy7y11i.txt

Preview (first 2KB):
=== 0 markdown cell-000 None
# Reproducing Ammann et al. (2025) from Zenodo 15053174

**Paper.** Ammann C, Pagge C, et al. (2025). Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in
Parkinson's Disease. *Movement Disorders*. [doi:10.1002/mds.30171](https://doi.org/10.1002/mds.30171). The claims
were written from the open access full text (PMC12160977) with Data S1 and Tables S1 and S2.

**Dataset.** [ZENODO:15053174](https://zenodo.org/records/15053174), DOI 10.5281/zenodo.15053174. This is the record
the paper cites in its data statement, and the only version of the deposit. It holds one file, `RAW data.zip`
(281,638,707 bytes, MD5 `0db6108aaee970a9cdabf2cba0886bee`), read into memory and checked against that MD5 below.

**What it holds.** 160 EMG recordings (45 patients and 35 controls, both hemispheres) and a spreadsheet with SST-12
totals and items, total MDS-UPDRS-III and resting motor thresholds. It has no age, gender, levodopa status or
lateralized MDS-UPDRS-III. No outside data are used.

| Claim | Status |
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/ammann-2025.yaml
```

```
<persisted-output>
Output too large (55.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/b21cu0ljg.txt

Preview (first 2KB):
# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
# available as images; only their legends were read. The dataset's title and description on Zenodo
# were read; none of its files was opened or listed.
#
# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
# statistics were run in JASP 0.18.
#
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/b4ch2pho2.txt"
}
```

```
1	schema_version: 3
2	id: ammann-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '15053174'
6	  version: '15053174'
7	  doi: 10.5281/zenodo.15053174
8	  relation: primary
9	paper: doi:10.1002/mds.30171
10	date: 2026-12-27
11	entry: ammann-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 503 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/b3xy7y11i.txt"
}
```

```
1	
2	=== 0 markdown cell-000 None
3	# Reproducing Ammann et al. (2025) from Zenodo 15053174
4	
5	**Paper.** Ammann C, Pagge C, et al. (2025). Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in
6	Parkinson's Disease. *Movement Disorders*. [doi:10.1002/mds.30171](https://doi.org/10.1002/mds.30171). The claims
7	were written from the open access full text (PMC12160977) with Data S1 and Tables S1 and S2.
8	
9	**Dataset.** [ZENODO:15053174](https://zenodo.org/records/15053174), DOI 10.5281/zenodo.15053174. This is the record
10	the paper cites in its data statement, and the only version of the deposit. It holds one file, `RAW data.zip`
11	(281,638,707 bytes, MD5 `0db6108aaee970a9cdabf2cba0886bee`), read into memory and checked against that MD5 below.
12	
13	**What it holds.** 160 EMG recordings (45 patients and 35 controls, both hemispheres) and a spreadsheet with SST-12
14	totals and items, total MDS-UPDRS-III and resting motor thresholds. It has no age, gender, levodopa status or
15	lateralized MDS-UPDRS-III. No outside data are used.
16	
17	| Claim | Status |
18	|---|---|
19	| `tables2-rmt-test-amplitude-similar` | tested |
20	| `fig2ab-isi-similar` | tested |
[... 576 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4990ffbf-d796-416e-8d2b-54ebc77c175c/tool-results/b21cu0ljg.txt"
}
```

```
1	# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
2	# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
8	# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
9	# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
10	# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
11	# available as images; only their legends were read. The dataset's title and description on Zenodo
12	# were read; none of its files was opened or listed.
13	#
14	# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
15	# statistics were run in JASP 0.18.
16	#
17	# Data the paper used: 45 patients with early to mid-stage Parkinson's disease (PD; 17 women, 58.0
18	# +/- 10.3 years), of whom 20 were levodopa-naive, and 35 healthy controls (15 women, 57.4 +/- 12.0
19	# years). Patients were tested levodopa-naive or OFF medication for at least 12 h. For each hemisphere, EMG of
20	# the contralateral first dorsal interosseous (FDI) muscle at 5 kHz during TMS: test stimulus alone
[... 1079 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "SICF\|ICF\|confounder\|trials\|weighted\|levodopa\|naïve\|naive\|centers\|recruit\|CTRL\|SMACR" paper/10.1002-mds.30171.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat questions/adams-2017.yaml | head -30; python tools/entry.py --help | head -40; python - <<'E'
import json
d=json.load(open('executed/ammann-2025/reproduce_ammann_2025.ipynb'))
for i,c in enumerate(d['cells']):
    if c['cell_type']!='code': continue
    print(f"\n=== {i} {c['metadata'].get('tags')}")
    for o in c['outputs']:
        print(o.get('text') and ''.join(o['text']) or list(o.get('data',{}).keys()))
E
```

```
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
    predicted class, and counts a match under either. The Results sentence speaks of "the
    classification probabilities" and the Fig 9 legend labels the groups PD and non-PD, which reads
    as true status; Group A's text groups by predicted class, but there every participant was
    classified correctly, so the two coincide. Should reading (b) be dropped for Group B, where
    predicted and true classes differ?
  passage: Results and discussion, Group B Participants, paragraph 2, "A one-way ANOVA showed a
    significant difference between the classification probabilities at the p < 0.01 level [Welch's
    F(1, 18.465) = 57.80, p < 0.001]"; Fig 9 legend.
  why: Grouping by predicted class cuts P_PD at 0.5 and then compares P_PD on the two sides, so it
    gives a large F by construction. In the notebook random features give p < 0.01 in all 20 draws
    grouped this way, with F from 68 to 349. The claim is reproduced only under reading (b), 9 of
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/ammann-2025/result.json | head -40; grep -rl "verifications:" attempts | head -3; f=$(grep -l "kind: agent" attempts/*2026-01.yaml | xargs grep -l "^verifications:" | tail -1); echo $f; sed -n '/^verifications:/,/^[a-u]/p' $f | head -80
```

```
{
 "entry": "ammann-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_ammann_2025.ipynb",
   "ok": true,
   "seconds": 91,
   "error": null
  }
 ]
}
attempts/fiorilli-2024-01.yaml
attempts/wimmer-2023-01.yaml
attempts/yuan-2025-01.yaml
attempts/zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
[... 76 more lines not kept]
```

**Agent**

The verifier agrees with every outcome, so this revision is about text fixes and extra outputs. I'll load the data and look into the open diagnostics: the SICF mismatch, PD41, and the code prefixes.

**Agent calls Bash**

```bash
sed -n 225,292p paper/10.1002-mds.30171.txt | cut -c1-300; sed -n 299p paper/10.1002-mds.30171.txt | cut -c2300-4000; python -c "
import fsspec,scipy,pandas,openpyxl,matplotlib,aiohttp;print('ok')"; cat entries/ammann-2025/requirements.in; ls -a ~/.venvs .venv 2>/dev/null | head; sed -n 540,600p transcripts/ammann-2025/author.md | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > load.py <<'E'
import sys,io,zipfile,pickle,time
sys.path.insert(0,sys.argv[1])
import sici,numpy as np
t=time.time(); raw,md5=sici.fetch(); print(len(raw),md5==sici.MD5,time.time()-t)
zf=zipfile.ZipFile(io.BytesIO(raw)); table=sici.read_table(zf)
recs=[]
for n in sici.recordings(zf):
    r=sici.load_recording(zf,n)
    w=sici.read_mat(zf,n); v=np.asarray(w.values,float); tg=0 if r["muscle"]=="right" else 1
    r["seg"]=v[900:1500,tg].astype("f4"); r["seg2"]=v[900:1500,1-tg].astype("f4")
    r["fi"]=[{k:getattr(f,k) for k in f._fieldnames} for f in w.frameinfo]
    recs.append(r)
pickle.dump((table,recs),open("d.pkl","wb")); print(time.time()-t); print(recs[0]["fi"][:3])
E
python load.py $OLDPWD/entries/ammann-2025; free -g|head -2
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/load.py", line 3, in <module>
    import sici,numpy as np
  File "entries/ammann-2025/sici.py", line 28, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && E=$OLDPWD/entries/ammann-2025; cat > r.sh <<'E'
uv run --no-project --with numpy --with scipy --with pandas --with matplotlib --with openpyxl --with fsspec --with aiohttp --with requests python "$@"
E
time bash r.sh load.py $E 2>&1 | tail -8
```

```
Downloaded matplotlib
 Downloaded numpy
 Downloaded pandas
 Downloaded scipy
Installed 29 packages in 55ms
281638707 True 57.14349174499512
69.85634803771973
[{'number': 1, 'points': 2000, 'start': 0.0010999999999999998, 'state': 3, 'tag': 0, 'sweeps': 0, 'label': 'State 3'}, {'number': 2, 'points': 1999, 'start': 6.5935, 'state': 7, 'tag': 0, 'sweeps': 0, 'label': 'State 7'}, {'number': 3, 'points': 1999, 'start': 12.998199999999999, 'state': 4, 'tag': 0, 'sweeps': 0, 'label': 'State 4'}]

real	1m14.919s
user	0m19.226s
sys	0m2.640s
Shell cwd was reset to
```

**Agent**

The data loaded and the MD5 matches. The derived trial data is cached now, so the diagnostics won't need another download. I'm running three of them in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > a.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import sici,numpy as np,pandas as pd
table,recs=pickle.load(open("d.pkl","rb")); tr=sici.trials(recs); s=sici.subject_table(tr,table)
s["prefix"]=[x[:-2] for x in s.index]
g=s.groupby(["group","prefix"]); print(g.agg(n=("SST","size"),UPDRS=("UPDRS","mean"),sd=("UPDRS","std"),SST=("SST","mean"),SICI=("SICI","mean")).round(2))
m=pd.DataFrame(recs).pivot(index="subject",columns="hemi",values="muscle")
P=s[s.PD==1]
for p in P.prefix.unique():
    d=P[P.prefix==p]; print(p,len(d),"MA left",(m.MA[d.index]=="left").sum(),{k:round(float(v),3) for k,v in sici.correlate(d.SICI,d.SST,-1).items()}, list(d.index))
E
cat > b.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import sici,numpy as np,pandas as pd,copy
table,recs=pickle.load(open("d.pkl","rb"))
def allres(recs,drop=None,lab=""):
    tr=sici.trials(recs); s=sici.subject_table(tr,table); h=sici.change(tr,["SICI2","SICI3"])
    if drop: s=s.drop(drop); h=h.drop(drop)
    o=pd.Series(s.index=="SMACR08",s.index); P=s[s.PD==1]; H=s[s.PD==0]
    print(lab, "SICI/TS PD41", None if drop else (s.SICI["PD41"].round(1),s.TS["PD41"].round(2),h.loc["PD41","MA"].round(1)))
    print("  TS BF",round(sici.ttest(P.TS,H.TS,1)["BF"],3),"SICI",{k:round(float(v),3) for k,v in sici.ttest(P.SICI,H.SICI,1).items() if k in("mean_a","BF")},"ICF",round(sici.ttest(P.ICF,H.ICF,1)["BF"],3),"SICF",round(sici.ttest(P.SICF,H.SICF,1)["BF"],3))
    for lb,x,y,d,sd,k in (("UPDRS","SICI","UPDRS",P,1,None),("all","SICI","SST",s,-1,o),("PD","SICI","SST",P,-1,o[P.index]),("ICFall","ICF","SST",s,-1,None),("ICFPD","ICF","SST",P,-1,None),("SICFall","SICF","SST",s,-1,None),("SICFPD","SICF","SST",P,-1,None)):
        c=sici.correlate(d[x],d[y],sd,k); print("  ",lb,*(f"{q} {c[q]:.3g}" for q in("r","BF_r","tau","BF_tau")))
allres(recs,None,"main")
r2=[dict(r) for r in recs]
for r in r2:
    if r["subject"]=="PD41" and r["hemi"]=="MA": print(r["file"],r["muscle"],r["med_target"],r["med_other"]); r["muscle"]={"left":"right","right":"left"}[r["muscle"]]
allres(r2,None,"other FDI"); allres(recs,"PD41","dropped")
print("LA muscle",[r["muscle"] for r in recs if r["subject"]=="PD41"])
E
cat > c.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import sici,numpy as np,pandas as pd
table,recs=pickle.load(open("d.pkl","rb")); tr=sici.trials(recs); s=sici.subject_table(tr,table); H=s.index[s.PD==0]; P=s.index[s.PD==1]
def line(lab,x):
    x=pd.Series(x).reindex(s.index); f=lambda i:sici.correlate(x[i],s.SST[i],-1)
    a,b,c=f(s.index),f(P),f(H); print(f"{lab:32s} all {a['r']:.3f} {a['tau']:.3f} | PD {b['r']:.3f} {b['tau']:.3f} | HC {c['r']:.3f} {c['tau']:.3f} | BF {sici.ttest(x[P],x[H],1)['BF']:.3f}")
print("paper: all -.08 -.05 | PD -.27 -.22 | HC -.01 -.03 | .11")
C=["SICF1.2","SICF1.4","SICF1.6"]; h=sici.change(tr,C); line("main",h.mean(axis=1))
hs=pd.DataFrame({"a":h.MA.fillna(h.D),"b":h.LA.fillna(h.ND)}); line("MA/D",hs.a); line("LA/ND",hs.b)
for k in (("SICF1.2","SICF1.4"),("SICF1.4","SICF1.6"),("SICF1.2","SICF1.6")): line("+".join(k),sici.change(tr,list(k)).mean(axis=1))
g=tr.groupby(["subject","hemi","cond"]).amp.mean().unstack(); 
r=lambda F:F.groupby("subject").mean()
line("ICF",s.ICF); line("max interval",r(100*(g[C].max(axis=1)/g.TS-1)))
ag=tr.assign(k=tr.cond.where(~tr.cond.isin(C),"F")).groupby(["subject","k"]).amp.mean().unstack(); line("pool hemispheres first",100*(ag.F/ag.TS-1))
line("log ratio",r(np.log(g[C].mean(axis=1)/g.TS)))
line("absolute mV",r(g[C].mean(axis=1)-g.TS))
gm=tr.groupby(["subject","hemi","cond"]).amp.apply(lambda v:np.exp(np.log(v).mean())).unstack(); line("geometric",r(100*(gm[C].mean(axis=1)/gm.TS-1)))
# windows
for a,b in ((10,60),(15,60),(15,50),(20,45),(10,100)):
    ww=[]
    for q in recs:
        v=q["seg"][100+a*5:100+b*5+1]; A=np.ptp(v,axis=0); st=q["states"]; t=A[np.isin(st,(1,8))].mean()
        ww.append((q["subject"],100*(A[np.isin(st,(5,6,7))].mean()/t-1),100*(A[np.isin(st,(2,3))].mean()/t-1)))
    w=pd.DataFrame(ww,columns=["s","f","i"]).groupby("s").mean(); line(f"window {a}-{b}",w.f); print("    outlier SICI",round(w.i["SMACR08"],1))
u=sici.change(tr,["SICI2"]);v=sici.change(tr,["SICI3"]); print("outlier unweighted",((u+v)/2).loc["SMACR08"].mean())
x=s.SICF[H]; print("controls leave one out r:",sorted((round(np.corrcoef(x.drop(i),s.SST[H].drop(i))[0,1],3),i,round(x[i]),int(s.SST[i])) for i in H)[:4])
bad=[(q["subject"],q["hemi"],(q["last"][4:7]-q["last"][7]).round(1).tolist()) for q in recs if not np.all(np.diff(q["last"][4:7])>0)]; print("order fails",bad)
n=tr.groupby(["subject","hemi","state"]).size().unstack(); print(n.describe().loc[["min","50%","max"]])
E
E=$OLDPWD/entries/ammann-2025
for x in a b c; do bash r.sh $x.py $E > $x.txt 2>&1 & done; wait; cat a.txt b.txt c.txt
```

```
n  UPDRS     sd   SST   SICI
group prefix                               
HC    CTRL    34    NaN    NaN  9.44 -60.88
      HC       1    NaN    NaN  6.00  20.18
PD    PD      33  18.48  11.08  6.45 -45.86
      SMACR    8  21.38   4.84  7.62 -19.02
      STN      4  33.25   6.99  5.75 -31.74
PD 33 MA left 10 {'n_r': 33.0, 'r': -0.51, 'p_r': 0.002, 'BF_r': 35.562, 'n_tau': 33.0, 'tau': -0.412, 'p_tau': 0.001, 'BF_tau': 106.936} ['PD05', 'PD06', 'PD09', 'PD17', 'PD18', 'PD19', 'PD20', 'PD21', 'PD22', 'PD23', 'PD25', 'PD26', 'PD28', 'PD29', 'PD30', 'PD31', 'PD32', 'PD33', 'PD34', 'PD36', 'PD37', 'PD38', 'PD39', 'PD40', 'PD41', 'PD42', 'PD43', 'PD45', 'PD46', 'PD47', 'PD48', 'PD49', 'PD50']
SMACR 8 MA left 4 {'n_r': 8.0, 'r': 0.371, 'p_r': 0.366, 'BF_r': 0.257, 'n_tau': 8.0, 'tau': 0.154, 'p_tau': 0.608, 'BF_tau': 0.303} ['SMACR01', 'SMACR02', 'SMACR03', 'SMACR04', 'SMACR05', 'SMACR06', 'SMACR07', 'SMACR08']
STN 4 MA left 2 {'n_r': 4.0, 'r': -0.146, 'p_r': 0.854, 'BF_r': 0.674, 'n_tau': 4.0, 'tau': -0.183, 'p_tau': 0.718, 'BF_tau': 0.753} ['STN19', 'STN21', 'STN22', 'STN23']
main SICI/TS PD41 (np.float64(-62.4), np.float64(1.17), np.float64(-48.5))
  TS BF 0.58 SICI {'BF': 3.571, 'mean_a': -39.835} ICF 0.217 SICF 0.095
   UPDRS r 0.149 BF_r 0.488 tau 0.128 BF_tau 0.727
   all r -0.501 BF_r 1.46e+04 tau -0.341 BF_tau 5.55e+03
   PD r -0.454 BF_r 38.4 tau -0.318 BF_tau 39.1
   ICFall r -0.248 BF_r 3.09 tau -0.153 BF_tau 2.07
   ICFPD r -0.395 BF_r 12.2 tau -0.245 BF_tau 6
   SICFall r 0.0422 BF_r 0.107 tau -0.0188 BF_tau 0.179
   SICFPD r -0.237 BF_r 1.15 tau -0.218 BF_tau 3.31
PD_SICI MA_mat/PD41_SICI_001.mat right 0.70709228515625 0.390777587890625
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,re
p="entries/ammann-2025/reproduce_ammann_2025.ipynb"
raw=open(p).read(); d=json.loads(raw); C=d["cells"]
def idx(i): return next(k for k,c in enumerate(C) if c.get("id")==i)
def lines(s): return s.strip("\n").splitlines(keepends=True)
def sub(i,a,b):
    c=C[idx(i)]; s="".join(c["source"]); assert s.count(a)==1,(i,a,s.count(a)); c["source"]=lines(s.replace(a,b))
def add(after,kind,id,src,tags=None):
    c=dict(cell_type=kind,id=id,metadata={"tags":tags} if tags else {},source=lines(src))
    if kind=="code": c.update(execution_count=None,outputs=[])
    C.insert(idx(after)+1,c)

sub("cell-004",'''"; increasing 5 < 6 < 7 in", int(((d[:, 0] < d[:, 1]) & (d[:, 1] < d[:, 2])).sum()), "of 160")''',
'''"; increasing 5 < 6 < 7 in", int(((d[:, 0] < d[:, 1]) & (d[:, 1] < d[:, 2])).sum()), "of 160")
print("the others:", {f"{r['subject']} {r['hemi']}": x.round(1).tolist() for r, x in zip(recs, d) if not (x[0] < x[1] < x[2])}, "(one sample is 0.2 ms)")''')
sub("cell-006","The states are named by the artifacts in every recording. States 1",
'''The artifacts name states 1 to 4 and 8 in every recording. The order
of the three SICF intervals (states 5, 6 and 7) shows in 155 of 160; in the other five, listed above, the end of the
artifact ties or steps back by one sample or two. The three are pooled, so SICF does not depend on their order. States 1''')
sub("cell-011",'''The subjects are matched by prefix and number (`sici.subject_key`). The correlations of SICI with SST-12 below, which
need the right match and come out as printed, support it.''',
'''The subjects are matched by prefix and number (`sici.subject_key`). This pairs all 80 spreadsheet rows with the 80
subjects of the recordings, with none left over on either side.''')
add("cell-008","markdown","cell-008b",'''
No field marks the 20 levodopa-naive patients of Table S1. The codes carry prefixes that the files do not explain. The
next cell sets them against the row of Table S1 for the levodopa-naive patients.''')
add("cell-008b","code","cell-008c",'''
pre = PD.assign(prefix=PD.index.str.replace(r"\\d+$", "", regex=True), items=PD.index.isin(full.index))
print(pre.groupby("prefix").agg(patients=("SST", "size"), UPDRS_mean=("UPDRS", "mean"), UPDRS_SD=("UPDRS", "std"), with_items=("items", "sum")).round(1).to_string())
print("Table S1, levodopa-naive patients: 20, MDS-UPDRS-III 13.3 +/- 7.2")''',["check-prefixes"])
add("cell-013","markdown","cell-013b",'''
### Values per subject

SICI, ICF, SICF and SICF per interval in percent change, test MEP in mV, each the mean of the two hemispheres, with the
FDI taken as the target in the first recording (D or MA). The second recording always has the other hand.''')
add("cell-013b","code","cell-013c",'''
SICF_ISI = {c: sici.change(tr, [c]).mean(axis=1) for c in ("SICF1.2", "SICF1.4", "SICF1.6")}
per = sub[["group", "SICI", "ICF", "SICF"]].assign(**SICF_ISI, TS=sub.TS.round(3), SST=sub.SST, UPDRS=sub.UPDRS, RMT=sub.RMT, first_FDI=muscle.MA.fillna(muscle.D))
print(per.round({c: 1 for c in ["SICI", "ICF", "SICF", *SICF_ISI]}).to_string())''',["per-subject"])
add("cell-013c","markdown","cell-013d",'''
### The recording with the least clear target hand

In PD41's more-affected recording the chosen FDI responds only 1.8 times as much as the other. The next cell repeats
every result that uses this recording with the other FDI, and without the subject.''')
add("cell-013d","code","cell-013e",'''
for r in recs:
    if r["subject"] == "PD41":
        print(r["file"], "target", r["muscle"], f"FDI, median test MEP {r['med_target']:.2f} mV; other FDI {r['med_other']:.2f} mV")
swap = [dict(r, muscle={"left": "right", "right": "left"}[r["muscle"]]) if (r["subject"], r["hemi"]) == ("PD41", "MA") else r for r in recs]


def pd41_results(trials):
    s = sici.subject_table(trials, table); P, H = s[s.PD == 1], s[s.PD == 0]
    k = pd.Series(s.index == o, s.index)
    y = np.stack([sici.change(trials, [c]).loc[P.index, ["MA", "LA"]] for c in ("SICI2", "SICI3")], 1)
    h = sici.change(trials, ["SICI2", "SICI3"]).loc[P.index]
    res = {"test MEP, BF+0": sici.ttest(P.TS, H.TS, 1)["BF"]}
    for slopes, lab in ((True, "random slopes"), (False, "random intercept")):
        for claim, e, n in (("fig2ab-isi-similar", "A", "interval"), ("fig2-hemispheres-similar", "B", "hemisphere")):
            res[f"{n} in patients, BFincl, {lab}"] = sici.rm_anova(y, np.random.default_rng(seeds(claim)[0]), slopes)[e]["BFincl"]
    res["MA against LA, BF+0"] = sici.bf_t(stats.ttest_rel(h.MA, h.LA)[0], len(h), None, 1)
    res["SICI in patients, mean"] = P.SICI.mean()
    for m in ("SICI", "ICF", "SICF"):
        res[f"{m}, BF+0"] = sici.ttest(P[m], H[m], 1)["BF"]
    for lab, x, yv, d, side, drop in (("SICI and UPDRS", "SICI", "UPDRS", P, 1, None), ("SICI and SST-12, all", "SICI", "SST", s, -1, k),
                                      ("SICI and SST-12, patients", "SICI", "SST", P, -1, k[P.index]), ("ICF and SST-12, all", "ICF", "SST", s, -1, None),
                                      ("ICF and SST-12, patients", "ICF", "SST", P, -1, None), ("SICF and SST-12, all", "SICF", "SST", s, -1, None),
                                      ("SICF and SST-12, patients", "SICF", "SST", P, -1, None)):
        c = sici.correlate(d[x], d[yv], side, drop)
        res.update({f"{lab}, r": c["r"], f"{lab}, BF of r": c["BF_r"], f"{lab}, tau": c["tau"], f"{lab}, BF of tau": c["BF_tau"]})
    return res


show(pd.DataFrame({"as used": pd41_results(tr), "other FDI": pd41_results(sici.trials(swap)), "without PD41": pd41_results(tr[tr.subject != "PD41"])}))''',["check-pd41"])
add("cell-013e","markdown","cell-013f",'''
The choice of the right FDI rests on more than the larger response. PD41's other recording shows the left hand clearly,
and the two files are opposite hemispheres. Only the correlation of ICF with SST-12 depends on it for its outcome. With
the other FDI the patients' BF-0 is 1.68 for r and 1.73 for tau, and without the subject 3.52 and 2.87, where the claim
needs both above 3. For every other claim the levels its criterion asks for stay as they are.''')
add("cell-060","markdown","cell-060b",'''
The values for the controls differ from the printed ones, so SICF is taken apart further: each hemisphere alone, the
hemispheres pooled before the ratio, the logarithm of the ratio, and the controls without the largest SICF. These
are diagnostics that the paper does not describe, and they decide nothing.''')
add("cell-060b","code","cell-060c",'''
isi = ["SICF1.2", "SICF1.4", "SICF1.6"]
f = sici.change(tr, isi)
amp = tr.assign(c=tr.cond.where(~tr.cond.isin(isi), "SICF"))
both = amp.groupby(["subject", "c"]).amp.mean().unstack()
each = amp.groupby(["subject", "hemi", "c"]).amp.mean().unstack()
top = HC.SICF.idxmax()
alt = {"as used": sub.SICF, "MA or D alone": f.MA.fillna(f.D), "LA or ND alone": f.LA.fillna(f.ND),
       "hemispheres pooled first": 100 * (both.SICF / both.TS - 1), "log ratio": np.log(each.SICF / each.TS).groupby("subject").mean(),
       f"without {top}": sub.SICF.drop(top)}
rows = {}
for k, x in alt.items():
    rows[k] = {}
    for lab, ix in (("all", sub.index), ("PD", PD.index), ("HC", HC.index)):
        ix = ix.intersection(x.index); c = sici.correlate(x[ix], sub.SST[ix], -1)
        rows[k].update({f"{lab} r": c["r"], f"{lab} tau": c["tau"]})
rows["paper"] = {"all r": -0.08, "all tau": -0.05, "PD r": -0.27, "PD tau": -0.22, "HC r": -0.01, "HC tau": -0.03}
show(pd.DataFrame(rows).T)
print(f"largest SICF in controls: {top}, {HC.SICF[top]:.0f}% with SST-12 {HC.SST[top]}; next {HC.SICF.drop(top).max():.0f}%")''',["check-sicf"])
add("cell-060c","code","cell-060d",'''
fig, axes = plt.subplots(1, 4, figsize=(14, 3.2), sharey=True)
low, high = [], []
for ax, (h, title) in zip(axes, (("D", "Controls, dominant"), ("ND", "Controls, non-dominant"), ("MA", "Patients, more affected"), ("LA", "Patients, less affected"))):
    for c, col, lab in (("TS", INK, "test alone"), ("SICF1.2", BLUE, "1.2 ms"), ("SICF1.4", ORANGE, "1.4 ms"), ("SICF1.6", AQUA, "1.6 ms")):
        w = np.mean([r["mean_wave"][c] for r in recs if r["hemi"] == h], 0)
        w = w - w[:90].mean(); v = w[(tms >= 8) & (tms <= 60)]; low.append(v.min()); high.append(v.max())
        ax.plot(tms, w, color=col, lw=2, label=lab)
        print(f"{title}, {lab}: peak to peak of the mean {np.ptp(v):.2f} mV", end="; " if c != "SICF1.6" else "\\n")
    ax.set(xlim=(8, 60), ylim=(-1.2, 1.2), title=title, xlabel="ms after the test stimulus")
axes[0].set_ylabel("mean EMG (mV)"); axes[0].legend()
plt.tight_layout(); plt.show()
print(f"plotted means run from {min(low):.2f} to {max(high):.2f} mV, inside the axes: {min(low) > -1.2 and max(high) < 1.2}")''',["check-sicf-waveforms"])
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n" if raw.endswith("\n") else "")
s=open("entries/ammann-2025/sici.py").read()
a='''                           for c in ("TS", "SICI2", "SICI3")},'''
assert s.count(a)==1; open("entries/ammann-2025/sici.py","w").write(s.replace(a,'''                           for c in dict.fromkeys(CONDITIONS.values())},'''))
E
python3 $TMPDIR/edit.py && git diff --stat
cat > $TMPDIR/t.py <<'E'
import sys,pickle,json,re; sys.path.insert(0,sys.argv[1]); import sici,numpy as np
import matplotlib; matplotlib.use("Agg")
table,recs=pickle.load(open(sys.argv[2],"rb"))
for r in recs:
    r["mean_wave"]={c:r["seg"][:500][:,[sici.CONDITIONS[s]==c for s in r["states"]]].mean(1) for c in dict.fromkeys(sici.CONDITIONS.values())}
G={}
d=json.load(open(sys.argv[1]+"/reproduce_ammann_2025.ipynb"))
import os
for c in d["cells"]:
    if c["cell_type"]!="code": continue
    s="".join(c["source"]); i=c["id"]
    if i=="cell-001": s=s.replace("%matplotlib inline","")
    if i=="cell-002": G.update(table=table,recs=recs); s=s[s.index("tr = sici.trials"):]
    if i in("cell-007","cell-008","cell-019","cell-022","cell-035"): continue
    new=i in("cell-004","cell-005","cell-008c","cell-013c","cell-013e","cell-060c","cell-060d")
    o=sys.stdout
    if not new: sys.stdout=open(os.devnull,"w")
    try: exec(s,G)
    finally: sys.stdout=o
E
cd $TMPDIR; time bash r.sh t.py $OLDPWD/entries/ammann-2025 d.pkl
```

```
Exit code 1
 entries/ammann-2025/reproduce_ammann_2025.ipynb | 191 +++++++++++++++++++++++-
 entries/ammann-2025/sici.py                     |   2 +-
 2 files changed, 189 insertions(+), 4 deletions(-)
recordings 160  subjects 80  spreadsheet rows 80  subjects in one only: set()
group  hemi
HC     D       35
       ND      35
PD     LA      45
       MA      45
identical traces deposited twice: 0
sampling interval (s): {0.0002}  units: {'mV'}  first channels: {('rfdi', 'lfdi')}

trials per recording and condition (median, min, max)
cond    ICF10  SICF1.2  SICF1.4  SICF1.6  SICI2  SICI3    TS
median    7.0      7.0      7.0      7.0    7.0    7.0  14.0
min       7.0      6.0      4.0      6.0    5.0    6.0  14.0
max       9.0      9.0      9.0      9.0    9.0    9.0  18.0

artifact over baseline, median of 160 recordings (rows: state 1 to 8)
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/ammann-2025/reproduce_ammann_2025.ipynb"; s=open(p).read()
for a,b in (("s = sici.subject_table(trials, table); P, H","s = sici.subject_table(trials, table[table.subject.isin(trials.subject)]); P, H"),("ties or steps back by one sample or two.","ties or steps back by one sample.")):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,"w").write(s)
E
sed -i 's/"cell-004","cell-005","cell-008c","cell-013c",//' $TMPDIR/t.py
cd $TMPDIR; time bash r.sh t.py $OLDPWD/entries/ammann-2025 d.pkl
```

```
PD_SICI MA_mat/PD41_SICI_001.mat target right FDI, median test MEP 0.71 mV; other FDI 0.39 mV
PD_SICI_LA_mat/PD41_SICI_000.mat target left FDI, median test MEP 1.15 mV; other FDI 0.06 mV
                                                   as used other FDI without PD41
test MEP, BF+0                                        0.58     0.538        0.613
interval in patients, BFincl, random slopes           0.24      0.24        0.243
hemisphere in patients, BFincl, random slopes        0.478     0.546        0.448
interval in patients, BFincl, random intercept       0.162     0.162        0.163
hemisphere in patients, BFincl, random intercept     0.417     0.515        0.374
MA against LA, BF+0                                  0.551     0.644        0.504
SICI in patients, mean                               -39.8     -39.3        -39.3
SICI, BF+0                                            3.57      4.07         3.86
ICF, BF+0                                            0.217     0.181         0.19
SICF, BF+0                                          0.0954    0.0907       0.0949
SICI and UPDRS, r                                    0.149     0.141        0.142
SICI and UPDRS, BF of r                              0.488     0.457        0.461
SICI and UPDRS, tau                                  0.128     0.126        0.123
SICI and UPDRS, BF of tau                            0.727     0.706        0.674
SICI and SST-12, all, r                             -0.501    -0.526       -0.539
SICI and SST-12, all, BF of r                     1.46e+04  5.39e+04     9.45e+04
SICI and SST-12, all, tau                           -0.341    -0.358       -0.354
[... 40 more lines not kept]
```

**Agent**

Every criterion except ICF's comes out the same with either hand. I'll run the full entry now, and write the text and record while it runs.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
p="entries/ammann-2025/reproduce_ammann_2025.ipynb"
d=json.load(open(p)); C={c["id"]:c for c in d["cells"]}
def sub(i,a,b):
    s="".join(C[i]["source"]); assert s.count(a)==1,(i,a); C[i]["source"]=s.replace(a,b).splitlines(keepends=True)
sub("cell-013f","For every other claim the levels its criterion asks for stay as they are.","Every other outcome is the same in all three columns.")
sub("cell-060d","ylim=(-1.2, 1.2)","ylim=(-0.6, 1.4)")
sub("cell-060d","{min(low) > -1.2 and max(high) < 1.2}","{min(low) > -0.6 and max(high) < 1.4}")
sub("cell-058","so the full outcome is missed by this margin under every reading.",'''so the full outcome is missed by this margin under every reading.

The outcome also depends on one recording. The patients' evidence comes in part from PD41, who has the lowest SST-12 score and whose more-affected recording has the least clear target hand (cell `check-pd41`). With the other FDI their BF-0 would be 1.68 and 1.73, and without the subject 3.52 and 2.87, and either would make the claim not reproduced. The hand used here is the one with the larger response, and the opposite of the hand that PD41's other recording shows clearly.''')
sub("cell-061","and neither does either test state alone or the median.",'''and neither does either test state alone or the median.

The further diagnostics do not explain the difference. The non-dominant hemisphere alone gives values near the printed ones in controls (-0.015 and -0.026), but the same choice moves the patients away from theirs (-0.143 and -0.147). One control, CTRL12, has the largest SICF (360%); without that subject the controls' r is 0.12, still positive. The mean waveforms show the expected facilitation at all three intervals in every group and hemisphere.''')
sub("cell-064","No trial was rejected, as the paper states no rule.","No trial was rejected, as the paper states no rule.\nSmall differences from the printed values remain unexplained: the outlier's SICI is 134.9% against 137.7%, and F for the\ncontrols' hemispheres is 2.41 against 2.77.")
sub("cell-064","- Eight controls have spreadsheet","- The code prefixes (33 PD, 8 SMACR, 4 STN) do not mark the 20 levodopa-naive patients: no prefix has 20 patients.\n- Eight controls have spreadsheet")
sub("cell-064","- The group SICI, its","- The ICF correlation in patients depends on which hand is read as the target in one recording, PD41's more-affected one.\n- The group SICI, its")
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n")
p="entries/ammann-2025/README.md"; s=open(p).read()
a="the match of the hands between a subject's two recordings. The attempt record"
assert a in s
s=s.replace(a,"the match of the hands between a subject's two recordings. The recording with the least clear target hand was\nalso run with the other hand and left out: only the ICF correlation depends on it. The attempt record")
open(p,"w").write(s)
E
python3 $TMPDIR/edit2.py; git diff --stat -- entries
(date -u; python tools/entry.py all entries/ammann-2025 2>&1 | tail -15; date -u) &
f=$(grep -l "^verifications:" attempts/*.yaml | xargs grep -l "outcome: blocked" | tail -1); echo $f; python3 - <<E
import re
s=open("$f").read(); s=s[s.index("\nverifications:"):]
i=s.find("outcome: blocked"); print(s[:900]); print("....."); print(s[max(0,i-200):i+900])
E
ls schemas* ; grep -n -A75 '"verifications"' schemas/*attempt* | head -110
wait
```

```
entries/ammann-2025/README.md                   |   3 +-
 entries/ammann-2025/reproduce_ammann_2025.ipynb | 205 +++++++++++++++++++++++-
 entries/ammann-2025/sici.py                     |   2 +-
 3 files changed, 202 insertions(+), 8 deletions(-)
Sun Dec 27 08:33:38 UTC 2026
attempts/zhuang-2025-01.yaml

verifications:
- date: '2026-10-28'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The handover of the first run, the executed notebook with the conclusions and summary removed,
    the helper module and the claims file, with the paper under paper/. The verifier also queried the DANDI
    API for the assets' metadata.
  results:
  - claim: fig1b-th-loss
    agrees: true
    outcome: partially_reproduced
    reason: Per-cohort normalisation, DLS and DMS do not differ (Dunn p = 0.38) and VS is less depleted than
      both (p < 0.001), but the losses are 64.3% and 56.8%, outside 50 +/- 5. With all-controls normalisation
[... 105 more lines not kept]
```

**Agent**

The clean run passes. Next I'll check its outputs, then write the attempt record and the reader question.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
p="attempts/ammann-2025-01.yaml"; txt=open(p).read(); A=yaml.safe_load(txt)
def dump(x): return yaml.safe_dump(x,sort_keys=False,allow_unicode=True,width=105)
print("round trip identical:", dump(A)==txt)
O={o["claim"]:o for o in A["outcomes"]}
O["supp-icf-sst12-correlation"]["notes"]+=(" The outcome depends on one recording, PD41's more-affected one, where the target hand is least clear (response ratio 1.8). "
 "With the other FDI the patients' BF-0 would be 1.68 for r and 1.73 for tau, and without the subject 3.52 and 2.87; either would make the claim not reproduced. "
 "The hand used has the larger response and is the opposite of the one PD41's other recording shows clearly.")
n=O["supp-sicf-sst12-correlation"]; a=" Open for the paper's authors:"; assert a in n["notes"]
n["notes"]=n["notes"].replace(a," Further diagnostics (each hemisphere alone, hemispheres pooled first, a log ratio, and without CTRL12, the control with the largest SICF) do not give the six printed values either. The non-dominant hemisphere alone comes near them in controls (-0.015 and -0.026) but not in patients (-0.143 and -0.147 for the less-affected one)."+a)
O["fig4d-sici-sst12-levodopa-naive"]["notes"]+=" The prefixes do not mark them either: 33 patients are PD (MDS-UPDRS-III 18.5), 8 SMACR (21.4) and 4 STN (33.2), where Table S1 has 20 levodopa-naive patients with 13.3."
O["supp-pd-not-moderator-facilitation"]["notes"]+=" Data S1 does not say in its paragraphs on ICF and SICF that age was in these models. Whether the claims file is right to require it is asked in questions/ammann-2025.yaml. Without age the outcome would depend on the outlier: all four values are at most 3 with it, and one is 3.75 without it."
O["supp-only-sici-predicts-sst12"]["notes"]+=" These values meet the part of the criterion that concerns regression (1)."
F=A["findings"]
f=next(x for x in F if x["output":] ) if False else next(x for x in F if x.get("output")=="finding-state-codes")
a="5 to 7 SICF at 1.2, 1.4 and 1.6 ms."; assert a in f["statement"]
f["statement"]=f["statement"].replace(a,a+" The order of the last three shows in 155 of the 160 recordings.")
f=next(x for x in F if x["kind"]=="methods_unavailable"); a="and no single interval, test state or median gives"; assert a in f["statement"]
f["statement"]=f["statement"].replace(a,"and no single interval, hemisphere, test state or median gives")
age=("No age.","No change.")
R=[
("tables2-rmt-test-amplitude-similar","reproduced","BF+0 is 0.352 (RMT) and 0.580 (test MEP), both below 1. All four means are within tolerance (47.14/46.3; 1.467/1.347). (Problem 6) Patients' RMT labels conflict with the recordings. The notebook discloses this. Only the mean of the two hemispheres is used, and it matches Table S2 exactly.","No change of outcome. The new cell check-pd41 shows the test MEP result with PD41's other hand (0.538) and without the subject (0.613)."),
("fig2ab-isi-similar","reproduced","The BFincl of interval is 0.24/0.162 (PD) and 0.353/0.192 (HC), below 1 under both subject-term readings.","No change of outcome. The cell check-pd41 adds the patients' values with PD41's other hand and without the subject, all below 1."),
("fig2-hemispheres-similar","reproduced","BFincl is 0.478/0.417 (PD) and 0.81/0.667 (HC), and the paired BF+0 is 0.551. All are below 1, and the four means are within tolerance. (Problem 8) The control hemisphere F is 2.41 against 2.77, which suggests a small undocumented processing difference.","No change of outcome. The summary now states the difference in F as unexplained. The cell check-pd41 adds the patients' values with PD41's other hand and without the subject, all below 1."),
("fig2c-sici-reduced-in-pd","reproduced","-39.8 against -58.6%, BF+0 = 3.57 (above 3). The margin is thin: 2.57 without the outlier, a variant the criterion does not use.","No change of outcome. The conclusion already gave the 2.57. With PD41's other hand BF+0 is 4.07 and without the subject 3.86 (check-pd41)."),
("fig2d-sici-updrs-no-correlation","reproduced","r = 0.149 (BF 0.488) and tau = 0.128 (BF 0.727). Both BFs are at most 3, and also below 1.","No change of outcome. The values with PD41's other hand and without the subject are added (check-pd41), all below 1."),
("fig3a-sst12-lower-in-pd","reproduced","6.6 against 9.34, BF-0 = 7.98e4.","No change."),
("fig3b-deficit-not-item-specific","reproduced","BFincl is 4.09e9 (items), 8.27e3 (group) and 0.00686 (interaction).","No change."),
("anosmia-proportions","partially_reproduced","Patients 23/45 = 51.1%. Controls are 2/35 = 5.7%, outside 9.3 ± 0.93.","No change."),
("fig3c-sst12-updrs-no-correlation","reproduced","r = -0.163 (BF 0.552) and tau = -0.067 (BF 0.351).","No change."),
("fig4a-sici-sst12-all","reproduced","r = -0.501 (BF 1.46e4) and tau = -0.341 (BF 5.55e3). (Problem 7) Partly circular support for subject matching: agreement of the SICI-SST-12 correlation with the paper is offered as evidence for the match. The prefix-and-number key and the complete 80-to-80 match are sufficient without it. (Problem 8) The outlier is 134.9% against 137.7%.","No change of outcome. The circular sentence is removed; the text now rests the match on the key and the complete pairing. The summary states the outlier's difference as unexplained. The values with PD41's other hand and without the subject are added (check-pd41); both BF-0 stay above 1000."),
("fig4b-sici-sst12-patients","reproduced","r = -0.454 (BF 38.4) and tau = -0.318 (BF 39.1). Both BFs are above 10. (Problem 5) Target muscle is inferred from the larger response. The assumption is stated and well supported: opposite hands in all 80 subjects, median ratio 42. PD41 MA is weak, at 1.8. It asked for the affected results with this recording's other FDI, or without the subject.","No change of outcome. The new cell check-pd41 gives every affected result both ways. Here BF-0 becomes 89.6 and 84.6 with the other hand, and 143 and 83.5 without the subject. Among all claims only supp-icf-sst12-correlation depends on this recording for its outcome."),
("fig4c-sici-sst12-controls","reproduced","r = -0.496 (BF 34.6) and tau = -0.304 (BF 10.6). (Problem 2) Pooling states 1 and 8 is an inference. It is reasonable: the artifacts are identical and the 14 trials match Data S1. It matters for one variant: with state 8 alone, fig4c has BF 8.69 and 2.69, which would be partial. The all-trials reading fits the paper best.","No change. The conclusion, the notes and the deviations already give the pooling and the values with state 8 alone."),
("supp-facilitation-not-increased","reproduced","BF+0 is 0.217 (ICF) and 0.0954 (SICF), both below 1/3.","No change of outcome. The values with PD41's other hand and without the subject are added (check-pd41), all below 1/3."),
("supp-icf-sst12-correlation","partially_reproduced","All six coefficients are within tolerance under reading (a), and the patient and control levels hold. The all-subject Pearson BF-0 is 3.09 to 3.10 in every reading, just above the required maximum of 3.","No change of outcome. The check of PD41 that the verifier asked for shows that this outcome depends on that recording: with its other hand the patients' BF-0 is 1.68 and 1.73, and without the subject 3.52 and 2.87, and either would make it not reproduced. The hand used is kept, as it has the larger response and is the opposite of the one the subject's other recording shows clearly. The conclusion, the notes and the summary now say so."),
("supp-sicf-sst12-correlation","partially_reproduced","Both absences hold and the patients' coefficients are negative. No reading puts the patients' r within -0.27 ± 0.027: it is -0.237 in (a) and -0.318 in (b) and (c). (Problem 1) SICF differs from the paper without explanation. In controls r = +0.20 against -0.01 printed, and tau = +0.147 against -0.03. SICI and ICF match closely, so something specific to SICF probably differs. The state, median and single-interval variants do not resolve it. (Problem 4) Overstatement: the text says the states are named by the artifacts in every recording, but the SICF order 1.2 < 1.4 < 1.6 ms shows in 155 of 160. All three intervals are pooled, so the main SICF result does not depend on this order. It asked for SICF per subject and interval, with the mean waveforms after the test stimulus.","No change of outcome. A table of every subject's measures, with SICF per interval (cell per-subject), and the mean waveforms for the three intervals (check-sicf-waveforms) are added. A further cell (check-sicf) tries each hemisphere alone, the hemispheres pooled first, a log ratio and the controls without the largest value; none gives the six printed values, so the cause stays open as a question for the paper's authors. The sentence on the states is corrected and the five recordings are listed."),
("tables1-groups-matched","blocked","data_missing: no age or gender.","No change."),
("sici-lateralized-updrs-no-correlation","blocked","data_missing: only the total MDS-UPDRS-III is deposited.","No change."),
("fig4d-sici-sst12-levodopa-naive","blocked","metadata_insufficient: the recordings are present, but no field marks the 20 levodopa-naive patients. Codes carry prefixes such as PD, SMACR and STN. Patient counts and mean UPDRS per prefix, set against Table S1 (n = 20, 13.3 ± 7.2), would show whether a prefix is a candidate. Even a match would be an inference, not a label.","No change of outcome. The new cell check-prefixes gives the counts and scores: PD 33 patients (18.5), SMACR 8 (21.4), STN 4 (33.2). No prefix is a candidate."),
]
R+=[(c,"blocked","data_missing: no age.","No change.") for c in ("figs1a-sst12-age-controls","figs1b-sst12-age-patients","figs1c-sici-age-controls","figs1d-sici-age-patients","partial-age-sici-sst12-all-and-patients","partial-age-sici-sst12-controls")]
R+=[("fig5a-pd-not-moderator-sici-predicts-sst12","blocked","data_missing: the criterion's model needs age.","No change."),
("fig5b-pd-not-moderator-sst12-predicts-sici","blocked","data_missing: the criterion's model needs age.","No change."),
("fig5cd-indirect-effect-favours-model-1","blocked","data_missing: the mediation needs age as background confounder.","No change."),
("fig5cd-direct-effect-equal","blocked","data_missing: the mediation needs age as background confounder.","No change."),
("supp-pd-not-moderator-facilitation","blocked","data_missing: the criterion uses the fig5a model, which needs age. (Problem 3) Possible over-reading in the claims file: Data S1 does not say that age was in the ICF and SICF moderation models. Without age, the notebook gives 0.858 and 0.388 for ICF with the outlier, close to the printed 0.91 and 0.39. SICF does not match: 1.37 and 1.53, against 0.53 and 0.45. Without the outlier, one SICF value is 3.75, above the criterion's bound of 3. The two outlier readings would therefore disagree if age were dropped.","No change of outcome, as the claims file decides the test. The point is put to a reader in questions/ammann-2025.yaml, and the notes say so."),
("supp-only-sici-predicts-sst12","blocked","data_missing: regressions (2) and (3) need age. Regression (1) is testable and meets its part: SICI 3040, ICF 0.346, SICF 0.537. ICF is barely above 1/3.","No change of outcome. The notes now say that regression (1) meets its part of the criterion.")]
assert {r[0] for r in R}==set(O) and len(R)==30
for c,o,_,_ in R: assert O[c]["outcome"]==o,c
order=[o["claim"] for o in A["outcomes"]]; R.sort(key=lambda r:order.index(r[0]))
V=dict(date="2026-12-27",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
 reviewed="Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper under paper/. The verifier tested the t-test, correlation, ANOVA, regression, mediation and change helpers, and read the file list and description from the Zenodo API. It did not download the data. Its report is transcripts/ammann-2025/verifier-1-report.md.",
 results=[dict(claim=c,agrees=True,outcome=o,reason=r,response=s) for c,o,r,s in R])
new={}
for k,v in A.items():
    if k=="findings": new["verifications"]=[V]
    new[k]=v
open(p,"w").write(dump(new))
E
cat > questions/ammann-2025.yaml <<'E'
# Questions from attempt ammann-2025-01 (author revision after verifier round 1, 2026-12-27) about
# the claims file claims/ammann-2025.yaml. Asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criterion as written.
dataset: zenodo:15053174
paper: doi:10.1002/mds.30171
questions:
- claim: supp-pd-not-moderator-facilitation
  asked: 2026-12-27
  question: The criterion runs the four regressions "as in fig5a and fig5b", so with age as a
    predictor. The paragraphs of Data S1 on ICF and SICF do not say that age was in these models.
    Should the criterion allow a reading without age, beside the one with it?
  passage: Data S1, Supplementary Results, Analysis of ICF and SICF, paragraph 2, "moderation
    analysis did not provide evidence that the disease affected the ability of ICF to predict SST-12
    scores (ICF×group, BFincl=0.91) or viceversa (SST-12×group, BFincl=0.39)", and the same for SICF
    in paragraph 3. Neither names age. Statistical analyses, paragraph 2, describes the moderation
    models for SICI and SST-12 only, "adding group as a moderator ... age as a confounder, and
    including interaction terms in the models". Paragraph 4 of the ICF and SICF section names age
    when it is added ("Adding age as a confounder").
  why: Age is not in the dataset, so the claim is blocked as the criterion stands. Without age it
    could be tested. The notebook (cell variant-no-age) then gives BFincl 0.86 and 0.39 for ICF and
    1.37 and 1.53 for SICF with the SICI outlier, all at most 3, and 0.89, 0.39, 3.75 and 2.23
    without it, one above 3. The two readings of the outlier would give different outcomes.
E
cat > $TMPDIR/cmp.py <<'E'
import json,subprocess
d=json.load(open("executed/ammann-2025/reproduce_ammann_2025.ipynb"))
for c in d["cells"]:
    if c["cell_type"]!="code": continue
    t=c["metadata"].get("tags") or [""]
    if t[0].startswith(("check-","claim:supp","variant")) or c["id"] in("cell-004",):
        x="".join("".join(o.get("text",[])) for o in c["outputs"]); print("==",t[0]); print(x[-1500:] if t[0]!="check-pd41" else x)
E
python3 $TMPDIR/cmp.py
(cd $TMPDIR; uv run -q --no-project --with pyyaml python - <<'E'
import yaml;print(yaml.__version__)
E
)
uv run -q --no-project --with pyyaml python $TMPDIR/rec.py && git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
d=json.load(open("executed/ammann-2025/reproduce_ammann_2025.ipynb"))
c=next(c for c in d["cells"] if c["id"]=="cell-060d")
for o in c["outputs"]:
    if "data" in o and "image/png" in o["data"]: open(os.environ["TMPDIR"]+"/f.png","wb").write(base64.b64decode(o["data"]["image/png"]))
E
echo $TMPDIR; sed -n 303p paper/10.1002-mds.30171.txt | head -c 500
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import json,yaml,subprocess
p="entries/ammann-2025/reproduce_ammann_2025.ipynb"; d=json.load(open(p))
extra=" The levels in patients or controls also fail with test state 1 alone (controls' BF-0 for tau 1.24) and with medians (patients' 2.36), and hold with test state 8 alone."
c=next(c for c in d["cells"] if c["id"]=="cell-058"); c["source"][-1]+=extra
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n")
q="questions/ammann-2025.yaml"; s=open(q).read(); a="Statistical analyses, paragraph 2, describes"; assert a in s; open(q,"w").write(s.replace(a,"Statistical analyses 2 describes"))
q="attempts/ammann-2025-01.yaml"; A=yaml.safe_load(open(q))
o=next(o for o in A["outcomes"] if o["claim"]=="supp-icf-sst12-correlation"); o["notes"]+=extra
old=subprocess.check_output(["git","show","HEAD:"+q],text=True); B=yaml.safe_load(old)
D=lambda x,w:yaml.safe_dump(x,sort_keys=False,allow_unicode=True,width=w)
w=next((w for w in range(80,130) if D(B,w)==old),None); print("width",w)
open(q,"w").write(D(A,w or 100))
for r in A["verifications"][0]["results"]: assert r["agrees"]
yaml.safe_load(open("questions/ammann-2025.yaml"))
E
uv run -q --no-project --with pyyaml python $TMPDIR/e3.py
python3 - <<'E'
import json
d=json.load(open("executed/ammann-2025/reproduce_ammann_2025.ipynb"))
t="".join("".join(o.get("text",[])) for c in d["cells"] if c["id"]=="cell-013c" for o in c["outputs"])
print([l for l in t.splitlines() if len(l.split())>9 and l.split()[9] in("1","2")])
E
python tools/entry.py all entries/ammann-2025 2>&1 | tail -4
git diff --stat; git status --short | grep -v "^?? \.\|scripts"
git diff -U0 | grep "^+" | grep -n "—\|\brather\b"; grep -n "—\|rather" questions/ammann-2025.yaml; python tools/entry.py check entries/ammann-2025; ls tools | grep -i quest; date -u
```

```
width 100
['PD41       PD  -62.4  188.0  119.8    136.5    119.2    103.8  1.174    1   13.0  49.0     right']
Installed kernelspec registry-ammann-2025 in executed/ammann-2025/.venv/share/jupyter/kernels/registry-ammann-2025
0 error(s)
pass  reproduce_ammann_2025.ipynb  (74 s)
 attempts/ammann-2025-01.yaml                    | 255 ++++++++++++++++++++++--
 entries/ammann-2025/README.md                   |   3 +-
 entries/ammann-2025/reproduce_ammann_2025.ipynb | 205 ++++++++++++++++++-
 entries/ammann-2025/sici.py                     |   2 +-
 4 files changed, 444 insertions(+), 21 deletions(-)
 M attempts/ammann-2025-01.yaml
 M entries/ammann-2025/README.md
 M entries/ammann-2025/reproduce_ammann_2025.ipynb
 M entries/ammann-2025/sici.py
?? questions/ammann-2025.yaml
0 error(s)
Sun Dec 27 08:38:14 UTC 2026
```

**Agent**

The verifier agreed with all 30 outcomes in round 1, and none has changed: 12 reproduced, 3 partially reproduced and 15 blocked. The entry was re-run and passes with 0 errors. The conclusions match the new outputs, and nothing is committed.

**One result is more fragile than round 1 showed.** The partial outcome of `supp-icf-sst12-correlation` depends on one recording, PD41's more-affected side, where the target hand is least clear. The claim would become not reproduced in any of these cases:

| Change | Patients' BF-0 (r, tau) | Controls' BF-0 (tau) |
|---|---|---|
| None (as used) | 12.2, 6.0 | 0.45 |
| Other hand read as the target | 1.68, 1.73 | not affected |
| PD41 left out | 3.52, 2.87 | not affected |
| Test state 1 only | 4.95, 4.32 | 1.24 |
| Medians over trials | 3.37, 2.36 | 0.45 |

I kept the original choice of hand. It has the larger response, and it is the opposite of the hand PD41's other recording shows clearly. No other claim's outcome depends on this recording. The conclusion and the record's notes state all of this; the summary and README give only the PD41 dependence.

**Added at the verifier's request**
- **Per-subject table:** all measures for the 80 subjects, with SICF at each interval.
- **PD41:** every affected result with the other hand and without the subject.
- **Code prefixes:** PD has 33 patients, SMACR 8 and STN 4, so no prefix marks the 20 levodopa-naive patients.
- **SICF:** mean waveforms, and further checks by hemisphere, pooling, log ratio and without the largest control.

**Corrected**
- The text no longer says the artifacts name the states in every recording. The SICF order shows in 155 of 160, and the other five are listed.
- The circular argument for the subject matching is removed.
- The small unexplained differences in SICI are now in the summary.

**Question for a reader:** `questions/ammann-2025.yaml` asks whether `supp-pd-not-moderator-facilitation` should require age, since Data S1 does not say those models included it. The claim stays blocked as written.

**Not resolved**
- The SICF mismatch in controls (r = 0.20 against -0.01 printed) is still unexplained. It remains a question for the paper's authors.
- The small differences in SICI (134.9% against 137.7% for the outlier) are stated but not explained.

Round 1 is recorded under `verifications`. No finding is rated critical, so round 2 has none to review.

## End of run

27 turns, 9 minutes, $2.42 at API prices, result: success.
