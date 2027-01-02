# karimi-rouzbahani-2025 · author-revise-2 · run 53178041773

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/karimi-rouzbahani-2025/verifier-2-report.md; ls -la entries/karimi-rouzbahani-2025 transcripts/karimi-rouzbahani-2025 attempts* 2>/dev/null | head -60; git status --short | head
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/bi0wlu170.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Fri Jan  1 18:26:45 UTC 2027
# Verifier report, round 2: doi:10.1162/netn_a_00454 on ds004100 v1.1.3

`docs/protocol.md` and `questions/karimi-rouzbahani-2025.yaml` were not among my materials. I used the definitions in the task and did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 35 outcomes: 14 reproduced, 6 partially reproduced, 15 not reproduced, none blocked.** I counted them from the claims file and the attempt record. They match the `OUTCOME` lines in the notebook, including the two `seed_sensitive` marks.

The least secure are:
- **figs4-no-demographic-effects (reproduced).** It fails under one seed, O3 (b), O1 (b) with weights as lengths for eccentricity, O1+O2+O3 (b), 5 folds, per recording, and class scores (cell 106).
- **fig5a-betweenness (not reproduced).** Two seeds reproduce it and one is partial. Without the filter edge it is partial (cells 80, 136).
- **fig4b-within-patient-correlation (reproduced).** It is decided by DCOH, with median r 0.060 and mean -0.001 (cell 65).

Eleven outcomes carry `assumed: true`, and each states its assumption.

| Assumption | Claims | Reasonable? |
|---|---|---|
| O1 (a), orientation | fig3a-sink, fig3b-source, figs2-in, figs2-out, figs3-interictal, fig4b-within, fig5a-eccentricity | Yes, as the claims file's main reading. Cell 141 suggests the authors used (b): 90 of 130 entries match, against 73. |
| O2 (a), lengths of 1/weight | fig5a-eccentricity, fig5b-betweenness | Yes. It fits the paper better for betweenness and worse for eccentricity. |
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p docs/protocol.md | tail -n +45 | head -c 26000
```

**Agent calls Bash**

```bash
tail -n +45 docs/protocol.md | tail -c +26000
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 336 more lines not kept]
```

```
too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
   by subject, session and condition, and the ranges and units of every
   variable used. State each check of the metadata against the data.
3. **One section per tested claim.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR entries/karimi-rouzbahani-2025 | head -60; ls transcripts/karimi-rouzbahani-2025; wc attempts/karimi-rouzbahani-2025-01.yaml questions/karimi-rouzbahani-2025.yaml; cat questions/karimi-rouzbahani-2025.yaml; ls paper; cat entries/karimi-rouzbahani-2025/README.md
```

```
entries/karimi-rouzbahani-2025:
total 388
drwxr-xr-x   2 runner runner   4096 Jan  1 18:08 .
drwxr-xr-x 785 runner runner  36864 Jan  1 18:08 ..
-rw-r--r--   1 runner runner   8093 Jan  1 18:08 README.md
-rw-r--r--   1 runner runner   1006 Jan  1 18:08 entry.yaml
-rw-r--r--   1 runner runner  11024 Jan  1 18:08 forest.py
-rw-r--r--   1 runner runner  19765 Jan  1 18:08 pairwise.py
-rw-r--r--   1 runner runner   3495 Jan  1 18:08 reference.py
-rw-r--r--   1 runner runner 159792 Jan  1 18:08 reproduce_karimi_rouzbahani_2025.ipynb
-rw-r--r--   1 runner runner    107 Jan  1 18:08 requirements.in
-rw-r--r--   1 runner runner  94119 Jan  1 18:08 requirements.lock.txt
-rw-r--r--   1 runner runner  26143 Jan  1 18:08 seeg_flow.py
-rw-r--r--   1 runner runner   8835 Jan  1 18:08 study.py
author-report.md
author-revise-1-report.md
author-revise-1.md
author.md
claims-check-report.md
claims-check.md
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/karimi-rouzbahani-2025* 2>/dev/null; cat transcripts/karimi-rouzbahani-2025/author-revise-1-report.md; python - <<'E'
import json
nb=json.load(open('entries/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); print(i,c['cell_type'],c.get('id'),c['metadata'].get('tags'),len(s),repr(s[:90]))
E
cat entries/karimi-rouzbahani-2025/entry.yaml
```

```
total 2436
drwxr-xr-x 3 runner runner    4096 Jan  1 17:44 .
drwxr-xr-x 3 runner runner    4096 Jan  1 18:26 ..
-rw-r--r-- 1 runner runner     339 Jan  1 17:44 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 17:06 .venv
-rw-r--r-- 1 runner runner 2473968 Jan  1 17:44 reproduce_karimi_rouzbahani_2025.ipynb
-rw-r--r-- 1 runner runner     193 Jan  1 17:44 result.json
The round-1 revision is finished: every outcome stays as it was, at 14 reproduced, 6 partially reproduced and 15 not reproduced. The verifier's outcomes match all 35. The final full run and the entry check pass, and the text, tables and record match that run. Nothing is committed.

**Changes to flags**
- **`figs4-no-demographic-effects`** is now also marked seed sensitive. Its region effect in ictal data has BF 6.9, but one of the five seeds goes just above 10. It also now rests on how first passage time is read, which is recorded as an assumption.
- **`fig5a-betweenness`** stays not reproduced and seed sensitive. Averaged over all 50 draws, ANM (BF 7.52) and CDS (BF 9.86) both stay just below 10.

**Errors corrected**
- **Spectral measures:** the package comparison the verifier asked for showed that DTF, DCOH and PDCOH were off by up to 0.05, because each pair was factorised in one order only. All ten measures those packages provide now agree with them.
- **Repeatability:** two runs of the same code gave slightly different numbers, because numba's relaxed arithmetic depended on its cache. With strict arithmetic, the last two full runs gave identical numbers and plots.
- **Blinding:** the summary sat inside a conclusion cell, so it reached the verifier. It is now split off, and the handover removes it.
- **Stale text:** several conclusions did not match the numbers, and all were rewritten.

**Added**
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p attempts/karimi-rouzbahani-2025-01.yaml | head -c 29500
```

```
schema_version: 3
id: karimi-rouzbahani-2025-01
datasets:
- archive: openneuro
  id: ds004100
  version: 1.1.3
  doi: 10.18112/openneuro.ds004100.v1.1.3
  relation: primary
paper: doi:10.1162/netn_a_00454
date: 2027-01-01
entry: karimi-rouzbahani-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/karimi-rouzbahani-2025-01.yaml'))
print(d.keys())
seen=set()
for o in d['outcomes'][10:]:
    print('##',o['claim'],o['outcome'],{k:v for k,v in o.items() if k not in('claim','outcome','notes','deviations','notebook','output')})
    print('N:',o['notes'])
    for x in o['deviations']:
        if x in seen: print(' D: same',x[:40])
        else: print(' D:',x); seen.add(x)
E
```

```
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications'])
## figs3-ictal-in-strength reproduced {}
N: Ictal in strength is higher outside the SOZ for CDS only (BF 25.4) and higher in the SOZ for ANM (BF 1e4), under both readings of O1 and O4 and all five seeds. RECI, SGC and LMFIT also have BF above 10 with the SOZ higher. The paper's figure shows them below 10, which the criterion does not judge.
 D: The 13 measures were rewritten from PySpi v1.1.0 and the packages it calls, as the paper names PySpi without a release (O5). That release existed when the paper's code was uploaded, and v0.4 to v1.1.1 define these measures alike. DTF, DCOH and PDCOH are factorised for both orders of a pair, as PySpi does. Ten of the measures were compared with cdt and spectral_connectivity on one real epoch and agree (cell package-check). DI and CCE use the Gaussian estimator and the history of 10 of Text S1. PySpi's "kernel" estimator, a variant in the claims file, was not run, as it was estimated at about 13 hours.
 D: Contacts are drawn 10 times (Methods, Preprocessing), in one step shared by all claims and seeded from fig3a-sink-five-measures. The notch filter's design and the atlas file (Harvard-Oxford subcortical, from TemplateFlow) are standard choices. HUP111 ictal run 4 is left out as a duplicate of run 2, HUP180's corrected SOZ list is used for all its recordings, and two contacts are left out of the recordings where their trace is constant. HUP179 has 38 SOZ contacts and so no non-SOZ contact under reading (a) of O4, which leaves 54 patients in the group tests. SOZ contacts are exempt from the 10 mm spacing, as in the paper, and lie closer together than the others (nearest contact at a median 5.7 mm against 13.5 mm). The first interictal epoch starts at the file's first sample, as in the paper's code, so the filter's edge effect is in it. The outcome is the same without that effect, without HUP1
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/karimi-rouzbahani-2025-01.yaml'))
for i,f in enumerate(d['findings'],1): print(i,yaml.safe_dump(f,width=120,sort_keys=False))
v=d['verifications']
print({k:x for k,x in v[0].items() if k!='claims'})
print(yaml.safe_dump(v[0]['claims'][:3],width=120))
print([k for k in d if k not in('outcomes','findings','verifications')])
E
tail -40 attempts/karimi-rouzbahani-2025-01.yaml; grep -n "^[a-z]" attempts/karimi-rouzbahani-2025-01.yaml
grep -n "AUC\|threshold-free" -i paper/*.txt | cut -c1-600 | head -20; grep -n "only AUC\|AUC" claims/karimi-rouzbahani-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))
def show(i,out=True):
    c=nb['cells'][i]; print(f'\n=== {i} {c["cell_type"]}'); print(''.join(c['source']))
    if out:
        for o in c.get('outputs',[]):
            if 'text' in o: print('--OUT\n'+''.join(o['text'])[:3500])
            elif 'data' in o: print('--D',[k for k in o['data']]);print(''.join(o['data'].get('text/plain',''))[:2500])
for i in [0,1,4,5,8,16,17,18,19,22,23,25,21]: show(i)
E
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/bc4s21nqe.txt

Preview (first 2KB):
=== 0 markdown
# Reproducing Karimi-Rouzbahani & McGonigal (2025) from OpenNeuro ds004100

Paper. Karimi-Rouzbahani H, McGonigal A (2025), "Directionality of neural activity in and out of the seizure onset zone in focal epilepsy", Network Neuroscience, [doi:10.1162/netn_a_00454](https://doi.org/10.1162/netn_a_00454).

Dataset. OpenNeuro ds004100, the HUP intracranial EEG dataset, snapshot 1.1.3 ([doi:10.18112/openneuro.ds004100.v1.1.3](https://doi.org/10.18112/openneuro.ds004100.v1.1.3)). It is the version the paper cites and also the newest published one. Every file is streamed from the snapshot's pinned addresses.

Claims file. `claims/karimi-rouzbahani-2025.yaml`, written from the full text on PubMed Central (PMC12226147), the supplement (Table S1, Text S1, Figures S1 to S5) and the authors' code at commit 0ffc3fb. The numbers printed inside Figures 3 to 6 were not available to its writer.

Outside inputs. The Harvard-Oxford subcortical atlas (from TemplateFlow, pinned by object version) labels the tissue at each contact, as the paper's method asks. Public code was read to rewrite the measures: PySpi v1.1.0, cdt 0.5.23, spectral_connectivity 1.1.2, the Brain Connectivity Toolbox (BCT) and bayesFactor.

The idea. In each 2 s epoch, 13 directed connectivity measures give a contact by contact matrix. Node metrics of that matrix (in strength, out strength and four others) are compared between the seizure onset zone (SOZ) and other contacts. The paper reports that the SOZ receives more between seizures ("sink") and sends more during them ("source").

Readings. The claims file names details the paper leaves open. They are written below as:
- O1, the direction of the matrices of DTF, DCOH, PDCOH and SGC. (a) in strength is what a contact re
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))
def show(i,out=True):
    c=nb['cells'][i]; print(f'\n=== {i} {c["cell_type"]}'); print(''.join(c['source']))
    if out:
        for o in c.get('outputs',[]):
            if 'text' in o: print('--OUT\n'+''.join(o['text'])[:3000])
            elif 'data' in o: print(''.join(o['data'].get('text/plain',''))[:3000])
for i in [44,45,47,92,105,106,107,108,109,110,117,118,119,135,136,137,139,140,141,142]: show(i)
E
```

```
<persisted-output>
Output too large (49.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/blqm51spv.txt

Preview (first 2KB):
=== 44 code
def f(r, s):
    a, b = higher(G("interictal", "in", r, s)[1])[0], higher(G("ictal", "out", r, s)[1])[0]
    k = [m for m in M13 if m in a and m in b]
    return (RP if k == ["ANM"] else PP if "ANM" in k else NP), f"both hypotheses: {k}"

judge("fig3-anm-supports-both", f, R14)
fig, ax = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
for a, r, ti in zip(ax, ("", "1"), ("O1 (a), main", "O1 (b)")):
    x, y = (G(p, k, r)[1].loc[M13] for p, k in (("interictal", "in"), ("ictal", "out")))
    u, v = (np.clip(np.log10(z.BF) * np.sign(z["diff"]), -6, 6) for z in (x, y))
    for m in M13:
        if m == "PDCOH":                                            # the same point as DTF
            continue
        c = ORANGE if (x.BF[m] > 10 and y.BF[m] > 10 and x["diff"][m] > 0 and y["diff"][m] > 0) else GREY
        a.plot(u[m], v[m], "o", color=c)
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/bxkai9ej5.txt"
}
```

```
1	1 kind: metadata_error
2	about: data
3	severity: critical
4	statement: One seizure of HUP111 is deposited twice, as ictal run-02 and ictal run-04. All 104 channels are identical over
5	  the whole file but for 50 samples (0.1 s) at the end, where run-02 holds zeros and run-04 the signal. Both files give the
6	  same onset, offset and duration, and nothing says that they are one recording. Run-05 has the same length and is a different
7	  recording.
8	notebook: reproduce_karimi_rouzbahani_2025.ipynb
9	output: finding-hup111-duplicate
10	versions:
11	- 1.1.0
12	- 1.1.1
13	- 1.1.2
14	- 1.1.3
15	
16	2 kind: other
17	about: data
18	severity: major
19	statement: Two contacts carry one signal and are both marked good, LB1 and LB2 of HUP133 in all five ictal recordings and
20	  RA9 and RA10 of HUP144 in all seven recordings. They differ by at most 3.1 uV, two steps of the files' scale, while their
[... 223 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/bc4s21nqe.txt"
}
```

```
1	
2	=== 0 markdown
3	# Reproducing Karimi-Rouzbahani & McGonigal (2025) from OpenNeuro ds004100
4	
5	Paper. Karimi-Rouzbahani H, McGonigal A (2025), "Directionality of neural activity in and out of the seizure onset zone in focal epilepsy", Network Neuroscience, [doi:10.1162/netn_a_00454](https://doi.org/10.1162/netn_a_00454).
6	
7	Dataset. OpenNeuro ds004100, the HUP intracranial EEG dataset, snapshot 1.1.3 ([doi:10.18112/openneuro.ds004100.v1.1.3](https://doi.org/10.18112/openneuro.ds004100.v1.1.3)). It is the version the paper cites and also the newest published one. Every file is streamed from the snapshot's pinned addresses.
8	
9	Claims file. `claims/karimi-rouzbahani-2025.yaml`, written from the full text on PubMed Central (PMC12226147), the supplement (Table S1, Text S1, Figures S1 to S5) and the authors' code at commit 0ffc3fb. The numbers printed inside Figures 3 to 6 were not available to its writer.
10	
11	Outside inputs. The Harvard-Oxford subcortical atlas (from TemplateFlow, pinned by object version) labels the tissue at each contact, as the paper's method asks. Public code was read to rewrite the measures: PySpi v1.1.0, cdt 0.5.23, spectral_connectivity 1.1.2, the Brain Connectivity Toolbox (BCT) and bayesFactor.
12	
13	The idea. In each 2 s epoch, 13 directed connectivity measures give a contact by contact matrix. Node metrics of that matrix (in strength, out strength and four others) are compared between the seizure onset zone (SOZ) and other contacts. The paper reports that the SOZ receives more between seizures ("sink") and sends more during them ("source").
14	
15	Readings. The claims file names details the paper leaves open. They are written below as:
16	- O1, the direction of the matrices of DTF, DCOH, PDCOH and SGC. (a) in strength is what a contact receives, as the Methods define it; (b) PySpi's output of the time, which is the transpose for these four, is used unchanged, so in and out are exchanged.
17	- O2, lengths for shortest paths. (a) 
[... 427 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/blqm51spv.txt"
}
```

```
1	
2	=== 44 code
3	def f(r, s):
4	    a, b = higher(G("interictal", "in", r, s)[1])[0], higher(G("ictal", "out", r, s)[1])[0]
5	    k = [m for m in M13 if m in a and m in b]
6	    return (RP if k == ["ANM"] else PP if "ANM" in k else NP), f"both hypotheses: {k}"
7	
8	judge("fig3-anm-supports-both", f, R14)
9	fig, ax = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
10	for a, r, ti in zip(ax, ("", "1"), ("O1 (a), main", "O1 (b)")):
11	    x, y = (G(p, k, r)[1].loc[M13] for p, k in (("interictal", "in"), ("ictal", "out")))
12	    u, v = (np.clip(np.log10(z.BF) * np.sign(z["diff"]), -6, 6) for z in (x, y))
13	    for m in M13:
14	        if m == "PDCOH":                                            # the same point as DTF
15	            continue
16	        c = ORANGE if (x.BF[m] > 10 and y.BF[m] > 10 and x["diff"][m] > 0 and y["diff"][m] > 0) else GREY
17	        a.plot(u[m], v[m], "o", color=c)
18	        a.annotate("DTF, PDCOH" if m == "DTF" else m, (u[m], v[m]), xytext=(4, -10) if m in ("GD", "DI", "DTF") else (4, 3), textcoords="offset points", fontsize=8)
19	    a.axvline(1, ls="--", lw=.8, color="k"); a.axhline(1, ls="--", lw=.8, color="k")
20	    a.set(title=ti, xlabel="sink: interictal in strength,\nlog10 BF with the sign of SOZ minus non-SOZ", xlim=(-2.5, 7))
[... 637 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/karimi-rouzbahani-2025/study.py; grep -n "def \|sha\|cache" entries/karimi-rouzbahani-2025/seeg_flow.py | head -60; tail -60 claims/karimi-rouzbahani-2025.yaml
```

```
"""From node metrics to the tested numbers: group values, correlations, classification, contributions.

Works on the dictionaries seeg_flow.analyse_patient returns. Definitions are those of the claims file
(M5 to M7 and the readings O1 to O4, which cite the paper and its code). A reading is a short string:
"" is the main one, and the letters it holds switch a detail to its reading (b): "1" PySpi's old
orientation of DTF, DCOH, PDCOH and SGC; "2" weights passed as lengths, and "e" the same for eccentricity
alone; "3" passage time to the contact;
"4" a random 30 contacts for the patient with 30 or more SOZ contacts.
"""
import numpy as np
import pandas as pd
from scipy.stats import pearsonr

import forest
import pairwise as pw
import seeg_flow as sf

M13 = pw.MEASURES                                   # the paper's measures; sf.MEASURES adds variants
NODE = ["in", "out", "fpt", "cc", "ecc", "btw"]     # the paper's six node metrics
FREQ = ["GD", "PSI", "DTF", "DCOH", "PDCOH", "SGC"]
[... 286 more lines not kept]
```

**Agent**

The round-2 report agrees on all 35 outcomes, so this is corrections plus a few added outputs. Next I'm checking the AUC passage and the supplement's Table S1.

**Agent calls Bash**

```bash
sed -n 277,283p paper/*.txt | cut -c1-6000; grep -n "204\|110 " paper/*.txt | cut -c1-900; which pdftotext; python -c "import pypdf" ; python -c "import fitz"; (pdftotext -layout paper/*.pdf - || true) | head -130
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 395,475p claims/karimi-rouzbahani-2025.yaml; sed -n 479,492p claims/karimi-rouzbahani-2025.yaml;  sed -n 555,625p claims/karimi-rouzbahani-2025.yaml; sed -n 1,140p claims/karimi-rouzbahani-2025.yaml
```

```
quote: In the ictal period, results were less consistent across measures in terms of first passage time
    and clustering coefficient , with two connectivity measures higher for SOZ and one higher for
    non-SOZ
  data: with_labels
  criterion: Ictal first passage time and clustering coefficient by M1 to M6, tested by M7, counting
    measures with BF > 10 in each direction. The measures are named only in Figure 5B, which was not
    read. The counts can be read as (a) two and one for each metric, or (b) two and one over the two
    metrics together. Reproduced when the counts match under either; partially reproduced when, for at
    least one metric, measures with BF > 10 exist in both directions. Run under both readings of O1, O3
    and O4.
- id: fig6a-interictal-above-chance
  statement: A random forest on the six node metrics of the 13 measures tells SOZ from non-SOZ contacts
    above chance from interictal data, at the group level.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 1; Figure 6A
  quote: There was evidence (BF > 10) for above-chance (i.e., AUC > 0.5) localisation of the SOZ in both
    interictal and ictal periods at the group level
  data: with_labels
  criterion: Within each patient, the 78 absolute metrics of M5 per contact, with the contacts of all
    interictal recordings and epochs pooled as observations
    (Pap_Classification_of_channels_usampling_pooled_trials_epchs.m) and z-scored. Random forest of 50
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))
for i in [6,7,11,12,26,80,81,94,95,98,112,115,116]:
    c=nb['cells'][i]; print(f'\n=== {i} {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT\n'+''.join(o['text'])[:4500])
E
python - <<'E'
import json
c=json.load(open('entries/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))['cells'][27]
print(''.join(c['source']))
E
cat executed/karimi-rouzbahani-2025/{result,.clean-run}.json; python tools/entry.py --help | head -40; cat docs/agents/author-revise-2.md 2>/dev/null | head -60; python tools/entry.py check entries/karimi-rouzbahani-2025 | tail -5
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/bph41j8pr.txt

Preview (first 2KB):
=== 6 markdown
Clock and labels. The events give a seizure onset, and the channel tables name SOZ contacts. If both are right, activity should rise at the marked onset, and first or most in SOZ contacts. The cell reads 30 s on each side of the onset in each patient's first seizure and computes the line length (mean absolute step between samples) per second.

=== 7 code
def around_onset(s):
    r = recs[(recs["sub"] == s) & (recs.period == "ictal")].iloc[0].to_dict()
    j = jobs[SUBS.index(s)]["contacts"]
    hd = sf.edf_header(r["url"])
    t = int(round(r["onset"]))
    x = sf.read_edf(r["url"], hd, t - 30, t + 30)[j["index"]]
    L = np.abs(np.diff(x.reshape(len(x), 60, -1), axis=2)).mean(2)
    b = np.median(L[:, :25], 1, keepdims=True)                  # the contact's own baseline
    L, j = L[b[:, 0] > 0] / b[b[:, 0] > 0], j[b[:, 0] > 0]      # without constant traces
    return np.median(L[j.soz], 0), np.median(L[~j.soz], 0)

with ThreadPoolExecutor(4) as ex:
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,500p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/bph41j8pr.txt | cut -c1-900; sed -n 33p paper/*.txt | tail -c 900; grep -rn "204\|207" entries/karimi-rouzbahani-2025/*.ipynb attempts/karimi-rouzbahani-2025-01.yaml | cut -c1-200|head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00454.supp-netn-9-2-798-s001.pdf",
 "pages": "1-3"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/b83a7pbah.txt | sed -n 30,420p | cut -c1-700 | head -c 24000
```

```
T = pd.DataFrame({m: dict(smallest=np.nanmin(R[m][off]), largest=np.nanmax(R[m][off]), largest_difference=np.nanmax(np.abs(M[m][off] - R[m][off])),
                          undefined_here=int(np.isnan(M[m][off]).sum()), undefined_in_package=int(np.isnan(R[m][off]).sum())) for m in reference.MEASURES}).T
print(f"{r['name'].split('/')[-1]}, early epoch, {len(x)} contacts, {off.sum()} ordered pairs")
print(T.to_string(float_format=lambda v: f"{v:.3g}"))
--OUT
executed/karimi-rouzbahani-2025/.venv/lib/python3.13/site-packages/spectral_connectivity/connectivity.py:353: SyntaxWarning: invalid escape sequence '\p'
  a cross-spectrum with phase angle of 0 (perfectly in-phase) or \pi
executed/karimi-rouzbahani-2025/.venv/lib/python3.13/site-packages/spectral_connectivity/connectivity.py:1000: SyntaxWarning: invalid escape sequence '\p'
  2 \pi phase jumps, but we can look at a range of possible delays

--OUT
sub-HUP060_ses-presurgery_task-ictal_acq-seeg_run-01_ieeg.edf, early epoch, 7 contacts, 42 ordered pairs
       smallest  largest  largest_difference  undefined_here  undefined_in_package
ANM       0.222     2.85             0.00106               0                     0
IGCI     -0.194    0.194            8.17e-14               0                     0
CDS      0.0363    0.102            2.78e-17               0                     0
RECI    0.00728   0.0514            1.27e-16               0                     0
GD     0.000771     10.1            1.25e-12               0                     0
PSI       0.237     49.6             2.3e-12               0                     0
DTF      0.0582     0.44            1.48e-14               0                     0
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; python -m venv v && v/bin/pip -q install pymupdf 2>&1 | tail -2; cat > t.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]); print(len(d))
for p in range(3): print(f'--- page {p}'); print(d[p].get_text()[:3500])
E
v/bin/python -I t.py paper/*.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > parse.py <<'E'
import pymupdf,sys,re
d=pymupdf.open(sys.argv[1]); t=" ".join(d[p].get_text().replace("\n"," ") for p in range(1,4))
r=re.findall(r'(\d0-\d9|\d\d)\s+([MF])\s+(R|L|n/a|A)\s+([SF])\s+(\d[A-D]?)\s+(ABLATION|RESECTION)\s+(SEEG|ECOG)\s+([A-Z]+)',t)
print(len(r), len(re.findall('ABLATION|RESECTION',t)))
open('s1.txt','w').write("\n".join("\t".join(x) for x in r))
E
v/bin/python -I parse.py paper/*.pdf
cd entries/karimi-rouzbahani-2025 && PYTHONDONTWRITEBYTECODE=1 ../../executed/karimi-rouzbahani-2025/.venv/bin/python - <<'E'
import os,seeg_flow as sf
f=sf.snapshot_files(); s=sf.read_small(f); p=sf.tsv(s["participants.tsv"])
print(len(p), list(p.columns))
r=sf.recordings(f,s); n=r.groupby(['period','sub']).size().unstack(0)
print(n.ictal.describe(), n.ictal.value_counts().to_dict(), n.index[n.ictal>4].tolist())
T=[l.split("\t") for l in open(os.environ["TMPDIR"]+"/w/s1.txt")]
ids=[v.strip()[4:] for v in p.participant_id]
import itertools
use=p.to_dict('records')
print([ (i,x['outcome'],x['engel'],x['target'],x['implant'],x['therapy'] if 'therapy' in x else '') for i,x in zip(ids,use)][:4])
for drop in (["132"],["132","158"],["132","158","165"],["132","165"]):
    q=[(i,x) for i,x in zip(ids,use) if i[3:] not in drop]
    if len(q)==len(T):
        print(drop,len(q)); print([(i,x['outcome'],x['engel'],x['target'],t[3],t[4],t[7]) for (i,x),t in zip(q,T) if (x['outcome'],x['engel'],x['target'])!=(t[3],t[4],t[7].strip())])
        print(" ".join(t[3]+t[4] for t in T))
E
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && curl -sSL https://codeload.github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity/tar.gz/0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e | tar xz 2>&1 | tail -2; ls -R | head -30; grep -rn -i "ictal_rec\|num_rec\|203\|perfcurve\|inds_ictal\|runs" --include=*.m . | cut -c1-260 | head -50
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025 && PYTHONDONTWRITEBYTECODE=1 ../../executed/karimi-rouzbahani-2025/.venv/bin/python - <<'E'
import os,seeg_flow as sf
f=sf.snapshot_files(); s=sf.read_small(f); p=sf.tsv(s["participants.tsv"])
p['id']=p.participant_id.str.strip().str[4:]
q=p[~p.id.isin(['HUP132','HUP158','HUP165'])].reset_index(drop=True)
print(p[p.id.isin(['HUP157','HUP158','HUP165','HUP132'])].to_string())
T=[l.rstrip("\n").split("\t") for l in open(os.environ["TMPDIR"]+"/w/s1.txt")]
print(T[38-1],T[38],T[36])
m={'MTL':'MESIOTEMPORAL','FP':'FRONTOPARIETAL'}
for i,t in enumerate(T):
    x=q.iloc[i]; a=[str(x[c]) for c in ['age','sex','hand','outcome','engel','therapy','implant','target']]
    a[7]=m.get(a[7],a[7]); a=['n/a' if v=='nan' else v for v in a]
    if a!=t: print(i,x.id,a,t)
r=sf.recordings(f,s); n=r.groupby(['period','sub']).size().unstack(0); print(n.ictal.to_dict())
E
cd $TMPDIR/code/*/ && grep -n -i "trial\|ictal\|run-\|load\|for p=" Pap_Classification_of_channels_usampling_per_epoch_sel.m Pap_method_visulisation.m Pap_Measures_plotting.m | cut -c1-230 | head -70; cd
```

```
participant_id  age sex hand outcome engel   therapy implant    target lesion_status  age_onset      id
25     sub-HUP132   47   F  NaN       F    3A  ABLATION    SEEG  TEMPORAL  NON-LESIONAL         25  HUP132
39     sub-HUP157   25   M    L       S    1B  ABLATION    SEEG       MTL  NON-LESIONAL         16  HUP157
40     sub-HUP158   32   M    R       F    3A  ABLATION    SEEG   INSULAR  NON-LESIONAL          7  HUP158
45     sub-HUP165   21   F    R       F    3A  ABLATION    SEEG       MTL  NON-LESIONAL         12  HUP165
['30-39', 'M', 'R', 'F', '2A', 'ABLATION', 'SEEG', 'MFL'] ['30-39', 'M', 'R', 'F', '3A', 'ABLATION', 'SEEG', 'INSULAR'] ['10-19', 'M', 'R', 'S', '1B', 'ABLATION', 'SEEG', 'INSULAR']
0 HUP060 ['42', 'F', 'R', 'F', '3A', 'ABLATION', 'SEEG', 'FRONTAL'] ['40-49', 'F', 'R', 'F', '3A', 'ABLATION', 'SEEG', 'FRONTAL']
1 HUP064 ['21', 'M', 'L', 'S', '1D', 'RESECTION', 'ECOG', 'FRONTAL'] ['20-29', 'M', 'L', 'S', '1D', 'RESECTION', 'ECOG', 'FRONTAL']
2 HUP065 ['36', 'M', 'R', 'S', '1B', 'RESECTION', 'ECOG', 'TEMPORAL'] ['30-39', 'M', 'R', 'S', '1B', 'RESECTION', 'ECOG', 'TEMPORAL']
3 HUP070 ['33', 'M', 'L', 'S', '1B', 'RESECTION', 'ECOG', 'FRONTOPARIETAL'] ['30-39', 'M', 'L', 'S', '1B', 'RESECTION', 'ECOG', 'FRONTOPARIETAL']
4 HUP074 ['25', 'F', 'L', 'S', '1C', 'RESECTION', 'ECOG', 'TEMPORAL'] ['20-29', 'F', 'L', 'S', '1C', 'RESECTION', 'ECOG', 'TEMPORAL']
5 HUP075 ['57', 'F', 'L', 'F', '4A', 'RESECTION', 'ECOG', 'TEMPORAL'] ['50-59', 'F', 'L', 'F', '4A', 'RESECTION', 'ECOG', 'TEMPORAL']
6 HUP080 ['41', 'F', 'L', 'F', '2C', 'RESECTION', 'ECOG', 'TEMPORAL'] ['40-49', 'F', 'L', 'F', '2C', 'RESECTION', 'ECOG', 'TEMPORAL']
7 HUP082 ['56', 'F', 'R', 'S', '1A', 'RESECTION', 'ECOG', 'TEMPORAL'] ['50-59', 'F', 'R', 'S', '1A', 'RESECTION', 'ECOG', 'TEMPORAL']
8 HUP086 ['25', 'F', 'L', 'F', '2A', 'RESECTION', 'ECOG', 'TEMPORAL'] ['20-29', 'F', 'L', 'F', '2A', 'RESECTION', 'ECOG', 'TEMPORAL']
9 HUP087 ['24', 'M', 'L', 'S', '1D', 'RESECTION', 'ECOG', 'FRONTAL'] ['20-
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/; sed -n 1,75p Pap_method_visulisation.m; cat > $TMPDIR/w/runs.py <<'E'
import re,sys
t=open(sys.argv[1]).read()
b=re.split(r'(?:else)?if\s+(?=[Pp]atient)',t)
E
grep -n "atient==\|atient=" Pap_method_visulisation.m | head -80; sed -n 30,110p Pap_Classification_of_channels_usampling_plotting_ANOVA.m; cd - >/dev/null
```

```
% This code extracts features from the interictal and ictal recordings
% and saves the extracted features in new files
% Some features are extracted using external functions which should be
% available in paths accissible to Matlab

% INPUTS: epoched and cleaned data from C1_ds4100_ictal_interictal_epoching
% OUTPUTS: features data to be used by C3_Separating_target_non_target_contacts_all_feats
%% Feature extraction
clc
clear all;
close all;
% adding eeglab toolbox
addpath(genpath('F:\Toolbox\eeglab2021.1'))
ictal_or_inter='interictal'; % 'ictal' or 'interictal'

Patient=23
if Patient==1
    Patient_initials='060';
    modality='seeg';
    ictal_trials=[1:3];
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/; grep -rn "subjects_analysed *=\|Patients *=\|for Patient\|participants_info *=\|setdiff\|readtable\|tdfread" *.m | cut -c1-260; sed -n 536,565p Pap_method_visulisation.m
cat > $TMPDIR/w/runs.py <<'E'
import re,sys
t=open(sys.argv[1]).read()[:14000]
r=re.findall(r"Patient==(\d+)\s*\n(.*?)(?=elseif|\nend)",t,re.S)
D={'HUP060':3,'HUP064':1,'HUP065':3,'HUP070':5,'HUP074':5,'HUP075':1,'HUP080':4,'HUP082':5,'HUP086':2,'HUP087':2,'HUP088':3,'HUP089':4,'HUP094':3,'HUP097':5,'HUP105':2,'HUP106':3,'HUP107':5,'HUP111':5,'HUP112':5,'HUP114':4,'HUP116':3,'HUP117':3,'HUP123':4,'HUP126':4,'HUP130':5,'HUP133':5,'HUP134':1,'HUP135':2,'HUP138':5,'HUP139':3,'HUP140':3,'HUP141':5,'HUP142':3,'HUP144':5,'HUP146':3,'HUP148':5,'HUP150':5,'HUP151':5,'HUP157':5,'HUP158':1,'HUP160':3,'HUP162':5,'HUP163':3,'HUP164':3,'HUP166':2,'HUP171':4,'HUP172':5,'HUP173':5,'HUP177':3,'HUP179':2,'HUP180':5,'HUP181':5,'HUP185':5,'HUP187':5,'HUP188':5,'HUP190':3}
tot=0; seen=[]
for n,b in r:
    s='HUP'+re.search(r"initials='(\d+)'",b)[1]; seen.append(s)
    act="\n".join(l for l in b.splitlines() if not l.strip().startswith('%'))
    k=re.search(r"(?<!_)ictal_trials=\[([^\]]*)\]",act)[1]; i=re.search(r"inter_ictal_trials=\[([^\]]*)\]",act)
    e=sum(len(range(int(x.split(':')[0]),int(x.split(':')[-1])+1)) for x in re.split(r'[ ,]+',k.strip()))
    tot+=e if s!='HUP158' else 0
    if e!=D.get(s) or n in '39 40 18': print(n,s,'code ictal',k,'n',e,'dataset',D.get(s),'inter',i and i[1])
print(len(r),'total without 158',tot, set(D)-set(seen), set(seen)-set(D))
E
python $TMPDIR/w/runs.py Pap_method_visulisation.m; cd - >/dev/null
```

```
Pap_Classification_of_channels_usampling_per_epoch_sel.m:11:for Patient=all_patients % patient indices
Pap_Classification_of_channels_usampling_plotting_ANOVA.m:6:participants_info=tdfread(['F:\RESEARCH\Hamid\Multicentre dataset\ds004100\participants.tsv']);
Pap_Classification_of_channels_usampling_plotting_ANOVA.m:7:subjects_analysed=[1:25 27:40 42:45 47:58]; % already remove 41 becuase "data" does not exist
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m:11:for Patient=all_patients % patient indices
Pap_Measures_SOZ_NON_plotting.m:40:for Patient=all_patients % patient indices
Pap_Measures_SOZ_NON_plotting.m:179:participants_info=tdfread(['F:\RESEARCH\Hamid\Multicentre dataset\ds004100\participants.tsv']);
Pap_Measures_SOZ_NON_plotting.m:180:subjects_analysed=[1:25 27:40 42:45 47:58]; % already remove 41 becuase "data" does not have that
Pap_Measures_across_contacts_and_time_comparison_plotting.m:44:    for Patient=all_patients % patient indices
Pap_Measures_across_time_comparison_plotting.m:44:    for Patient=all_patients % patient indices
Pap_Measures_cross_time_correlation.m:41:    for Patient=all_patients % patient indices
Pap_Measures_cross_time_correlation_SOZ_NON.m:39:    for Patient=all_patients % patient indices
Pap_Measures_plotting.m:38:for Patient=all_patients % patient indices
Pap_method_visulisation.m:369:channel_info=tdfread([folder_address,'_channels.tsv']);
Pap_method_visulisation.m:593:T = readtable(filePath, opts);

Patient=23

if strcmp(ictal_or_inter,'interictal')
    if Patient==2
        trials=2;
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))
c=nb['cells']
print(''.join(c[27]['source']))
def out(i): return ''.join(''.join(o.get('text','')) for o in c[i].get('outputs',[]))
print(out(118)[-1400:]); print(out(109)[out(109).find('criterion applied'):][:1800]); print(out(136)[out(136).find('fig6a-interictal-above'):]); print(out(139))
for i in (48,120,121,122): print(i,''.join(c[i]['source'])[:2600])
E
sed -n 440,520p entries/karimi-rouzbahani-2025/seeg_flow.py
grep -n "HUP157\|insular\|Insular" -r entries/karimi-rouzbahani-2025 attempts/karimi-rouzbahani-2025-01.yaml | cut -c1-260
grep -n "predict(\|perfcurve\|preds" $TMPDIR/code/*/Pap_Class*pooled*.m | cut -c1-250; sed -n 76,90p $TMPDIR/code/*/Pap_method_visulisation.m >/dev/null; grep -n -A4 "'070'\|'074'\|'111'\|'157'\|'158'" $TMPDIR/code/*/Pap_method_visulisation.m; sed -n 1,30p $TMPDIR/code/*/Pap_Classification_of_channels_usampling_plotting_ANOVA.m
```

```
<persisted-output>
Output too large (34.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/b10oa4dx5.txt

Preview (first 2KB):
RP, PP, NP = "reproduced", "partially_reproduced", "not_reproduced"
OUTCOME, FN, SEEDS = {}, {}, range(5)
step = lambda s: sf.SEED_STEPS[s]
label = lambda r: "main (all a)" if r == "" else " ".join("2b(ecc)" if c == "e" else c + "b" for c in r) if set(r) <= set("1234e") else r
combos = lambda letters: ["".join(c for c, on in zip(letters, f) if on) for f in sorted(product((0, 1), repeat=len(letters)), key=lambda f: (sum(f), [-v for v in f]))]
sig = lambda b, d: ("%.3g" % b if b < 1e4 else "%.0e" % b) + ("+" if d > 0 else "-")
EP = ["early", "mid", "late"]
_cache = {}


def G(period, metric, reading="", s=0, epoch=None):
    k = (period, metric, reading, s, epoch)
    if k not in _cache:
        V = group_values(OUT, period, metric, reading, step(s), epoch)
        _cache[k] = V, tests(V)
    return _cache[k]
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
nproc; free -g | head -2; grep -n "finding\|severity\|about\|kind" tools/entry.py | head -40; python - <<'E'
import json,base64,os
nb=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))
d=os.environ['TMPDIR']
for i in (17,44,47):
    for o in nb['cells'][i]['outputs']:
        if 'data' in o and 'image/png' in o['data']: open(f'{d}/old{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
print(d)
E
```

```
4
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
262:        kinds_by_target[claims_target(data)] = {
284:        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
291:                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
292:                numbers = [f.get("finding") for f in rec.get("findings") or []]
294:                    report.error(where, f"reconciliation: give each of the {n_then} findings of "
296:                for f in rec.get("findings") or []:
299:                        report.error(where, f"reconciliation: earlier finding {f.get('finding')} needs `now` "
302:                        report.error(where, f"reconciliation: finding {now} is not in this record")
309:            kinds = {f.get("kind") for f in attempt.get("findings") or []}
310:            if not attempt.get("inputs") or not kinds & {"metadata_insufficient", "identifier_missing"}:
312:                                    "list the source under `inputs` and record the missing names as a finding "
328:        # A finding is about the data (its dataset's page) or the paper (the paper's page). Its kind says which,
329:        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
330:        # names the datasets it is about (docs/protocol.md, the attempt record).
336:        # hazon-2022 did on 2026-11-12), and the site takes such a finding by its kind.
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 42,500p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/b10oa4dx5.txt | cut -c1-1100 | head -c 29500
```

```
"""Signed BF of all measures by reading, the paired variant, the difference, and patients with SOZ higher."""
    V, t = G(period, metric, "", 0, epoch)
    d = {label(r): [sig(*v) for v in G(period, metric, r, 0, epoch)[1][["BF", "diff"]].to_numpy()] for r in readings}
    if paired:
        d["paired, main"] = [sig(*v) for v in tests(V, True)[["BF", "diff"]].to_numpy()]
    d["diff main"] = t["diff"].round(3).tolist()
    d["SOZ higher in"] = [f"{int((V[:, 0, m] > V[:, 1, m]).sum())}/{t.n.iloc[m]}" for m in range(len(t))]
    T = pd.DataFrame(d, index=t.index)
    print(f"{period}, {metric}: signed BF per measure (last three rows: variants of the measure)")
    print(T.to_string())


def strips(ax, period, metric, reading, title, named=(), epoch=None):
    """One dot per patient: SOZ minus non-SOZ; bar the mean; BF above."""
    V, t = G(period, metric, reading, 0, epoch)
    j = np.random.default_rng(0).uniform(-.25, .25, len(V))
    for m, k in enumerate(M13):
        y = V[:, 0, m] - V[:, 1, m]
        b, d = t.BF[k], t["diff"][k]
        c = GREY if not b > 10 else (ORANGE if d > 0 else BLUE)
[... 287 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/old47.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/edit.py <<'E'
import json
P='entries/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'
nb=json.load(open(P)); C=nb['cells']
def sub(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a[:70]); s=s.replace(a,b)
    C[i]['source']=s.splitlines(True)

# --- data check: count of recordings
sub(5,('print("patients without interictal:"','''# the recordings the paper's code names per patient (Pap_method_visulisation.m, the list of patients and lines 540 to 560)
CODE_RUNS = {"HUP070": (1, 2, 3), "HUP074": (1, 2, 3)}              # for every other patient it names all that are here
in55 = recs[recs["sub"].isin(SUBS) & (recs.period == "ictal")]
left = in55[[s in CODE_RUNS and r not in CODE_RUNS[s] for s, r in zip(in55["sub"], in55.run)]]
print("ictal recordings the paper's code does not name:", [(r.sub_, r.run) for r in left.rename(columns={"sub": "sub_"}).itertuples()], "| it names", len(in55) - len(left), "in the 55 patients, and with HUP158's",
      len(in55) - len(left) + int((recs[recs["sub"] == "HUP158"].period == "ictal").sum()), "(the Methods say 204); HUP111 runs 1 to 5 are among them")
print("patients without interictal:"'''))
sub(8,("The 55 patients include 36 with Engel I outcome where the paper has 35.","The dataset has 207 ictal recordings in the 55 patients. The paper counts 204, and its code names 203 for these patients, since it takes runs 1 to 3 of HUP070 and HUP074, which have five each. It names all five of HUP111, so the seizure deposited twice is counted twice there. This attempt uses all recordings but that duplicate. The 55 patients include 36 with Engel I outcome where the paper has 35, because the paper's Table S1 has the row of HUP158 in place of HUP157 (see the smaller problems below)."))

# --- HUP111
sub(17,('print("values where runs 2 and 4 differ, first channel: run 2", X[2][0, (X[2] != X[4]).any(0)][:4], "run 4", X[4][0, (X[2] != X[4]).any(0)][:4].round(1))',
'''w = np.nonzero((X[2] != X[4]).any(0))[0]
end = slice(w[-1] + 1, X[2].shape[1])
print(f"the {w.size} samples where runs 2 and 4 differ lie {(X[2].shape[1] - w[0]) / fs:.2f} to {(X[2].shape[1] - w[-1] - 1) / fs:.2f} s before the end of the file")
print(f"  there run 2 is 0 in {int((X[2][:, w] == 0).all(1).sum())} of {len(X[2])} channels; run 4 is 0 throughout in {int((X[4][:, w] == 0).all(1).sum())}, and its values run from {X[4][:, w].min():.0f} to {X[4][:, w].max():.0f} uV")
print(f"  in the {end.stop - end.start} samples after them both runs are 0 in all channels:", bool((X[2][:, end] == 0).all() and (X[4][:, end] == 0).all()))'''),
('fig, ax = plt.subplots(2, 1, figsize=(8, 4), sharex=True, sharey=True)\nfor a, b in zip(ax, (4, 5)):','fig, ax = plt.subplots(3, 1, figsize=(8, 6.3))\nax[1].sharey(ax[0])\nfor a, b in zip(ax, (4, 5)):'),
('''largest difference {np.abs(X[2] - X[b])[:, :n].max():.0f} uV over all channels" + (" (one recording)" if b == 4 else " (reference: two recordings)"), fontsize=10)''',
'''" + ("one recording" if b == 4 else "two recordings, for reference") + f"\\n(largest difference before the last 2 s, all channels: {np.abs(X[2] - X[b])[:, :n].max():.0f} uV)", fontsize=10)'''),
('ax[1].set_xlabel("time in the file (s); seizure onset marked at 120 s")','''ax[1].set_xlabel("time in the file (s); seizure onset marked at 120 s")
k = slice(n, X[2].shape[1])
ax[2].plot(np.arange(k.start, k.stop) / fs, X[2][c, k], color=ORANGE, lw=3, alpha=.6, label="run 2")
ax[2].plot(np.arange(k.start, k.stop) / fs, X[4][c, k], color="k", lw=.8, label="run 4")
ax[2].axvspan(w[0] / fs, (w[-1] + 1) / fs, color=BLUE, alpha=.2, label=f"the {w.size} samples that differ")
ax[2].set(ylabel="uV", xlabel="time in the file (s), to its end")
ax[2].set_title(f"run 2 and run 4, contact {name}, the last 2 s: the only part that differs", fontsize=10)
ax[2].legend(frameon=False, loc="lower left", fontsize=8)'''))
# --- twins
sub(19,('.loc[[a, b], "status"].tolist()','.loc[[a, b]]\n        soz = st2.status_description.astype(str).str.contains("soz").tolist()'),
 ('| status {st2}")','| status {st2.status.tolist()}, listed as SOZ {soz}")'))
# --- HUP157
sub(25,('print("HUP157 in participants.tsv:", people.loc["HUP157", ["outcome", "engel"]].to_dict(), "| the paper\'s Table S1 gives F, 3A for the same row; Engel I in the 55:", int((people.loc[SUBS].outcome == "S").sum()), "here, 35 in the paper")',
'''# outcome and Engel class of the 55 rows of the paper's Table S1, in its order; it gives no identifiers
S1 = ("F3A S1D S1B S1B S1C F4A F2C S1A F2A S1D S1D S1B S1B S1D S1A S1B S1A S1B F3A F3A S1A S1A S1A S1A S1B F3A S1B F2A "
      "F4A S1A S1B S1C S1D S1D S1A S1A S1B F2A F3A S1A F3A S1D S1D F3A F2A F2A S1A S1A F3A S1A F3A S1A F2A F3A F3A").split()
p55 = people.loc[SUBS]
print("rows of Table S1 whose outcome or Engel class differs from the file's row at the same place:", [(i + 1, s, a, b) for i, (s, a, b) in enumerate(zip(SUBS, p55.outcome + p55.engel, S1)) if a != b], "of", len(S1))
print("row 39 of Table S1: age 30-39, M, R, F, 3A, ABLATION, SEEG, INSULAR, NON-LESIONAL, onset age 0-9")
print(people.loc[["HUP157", "HUP158"]].drop(columns="participant_id").to_string())
print("Engel I in the 55:", int((p55.outcome == "S").sum()), "here;", sum(v[0] == "S" for v in S1), "in Table S1; with HUP158 in place of HUP157:", int((people.loc[[s for s in SUBS if s != "HUP157"] + ["HUP158"]].outcome == "S").sum()))'''))

# --- tools: labels that do not overlap
s=''.join(C[27]['source'])
k='R14, O1T = combos("14")'
assert s.count(k)==1
s=s.replace(k,'''def name_points(ax, pts):
    """Label points {name: (x, y)} without overlap, with a line to the point where the label is not beside it. Call last."""
    fig = ax.figure
    fig.canvas.draw()
    xy, size, done = {m: ax.transData.transform(v) for m, v in pts.items()}, fig.dpi / 72, []
    boxes = [(x - 4 * size, y - 4 * size, x + 4 * size, y + 4 * size) for x, y in xy.values()]
    lim = ax.get_window_extent()
    for m, (x, y) in xy.items():
        t = ax.text(0, 0, m, fontsize=8)
        e = t.get_window_extent(); w, h = e.width, e.height
        t.remove()
        for r, a in product(np.arange(8, 90, 6) * size, np.deg2rad([0, 180, 45, 135, 315, 225, 90, 270])):
            cx, cy = x + np.cos(a) * (r + w / 2), y + np.sin(a) * (r + h / 2)
            b = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
            if b[0] > lim.x0 and b[1] > lim.y0 and b[2] < lim.x1 and b[3] < lim.y1 and not any(b[0] < q[2] and q[0] < b[2] and b[1] < q[3] and q[1] < b[3] for q in boxes + done):
                break
        done.append(b)
        ax.annotate(m, pts[m], xytext=((cx - x) / size, (cy - y) / size), textcoords="offset points", ha="center", va="center", fontsize=8,
                    arrowprops=dict(arrowstyle="-", lw=.5, color=GREY, shrinkA=0, shrinkB=2) if r > 10 * size else None)


'''+k)
C[27]['source']=s.splitlines(True)

# --- cell 44
s=''.join(C[44]['source']); a=s.index('fig, ax = plt.subplots')
s=s[:a]+'''PT = [m for m in M13 if m != "PDCOH"]                                  # PDCOH is the same point as DTF
fig, ax = plt.subplots(1, 2, figsize=(10, 4.6), sharex=True, sharey=True)
pts = []
for a, r, ti in zip(ax, ("", "1"), ("O1 (a), main", "O1 (b)")):
    x, y = (G(p, k, r)[1].loc[M13] for p, k in (("interictal", "in"), ("ictal", "out")))
    print(f"\\n{ti}, signed BF and difference")
    print(pd.DataFrame({f"{n} {c}": [sig(*v) for v in z[["BF", "diff"]].to_numpy()] if c == "BF" else z["diff"].round(3) for n, z in (("interictal in", x), ("ictal out", y)) for c in ("BF", "diff")}, index=M13).to_string())
    for m in PT:
        sink, source = (z.BF[m] > 10 and z["diff"][m] > 0 for z in (x, y))
        a.plot(x["diff"][m], y["diff"][m], "o" if sink and source else ">" if sink else "^" if source else "o", ms=7, color=ORANGE if sink and source else BLUE if sink or source else "#bbbbbb")
    a.axhline(0, lw=.6, color="k"); a.axvline(0, lw=.6, color="k")
    a.set(title=ti, xlabel="sink: interictal in strength, SOZ minus non-SOZ")
    pts.append({"DTF, PDCOH" if m == "DTF" else m: (x["diff"][m], y["diff"][m]) for m in PT})
for l, mk, c in (("both, SOZ higher with BF > 10", "o", ORANGE), ("sink only", ">", BLUE), ("source only", "^", BLUE), ("neither", "o", "#bbbbbb")):
    ax[0].plot([], [], mk, color=c, label=l)
ax[0].set_ylabel("source: ictal out strength, SOZ minus non-SOZ")
fig.legend(*ax[0].get_legend_handles_labels(), frameon=False, fontsize=8, ncol=4, loc="lower center")
fig.suptitle("Which measures support the sink and the source hypothesis (mean differences; color by evidence)", fontsize=10)
ax[0].margins(.12)
plt.tight_layout(rect=(0, .05, 1, 1))
for a, q in zip(ax, pts):
    name_points(a, q)
plt.show()
v = np.array([z for q in pts for z in q.values()])
print(f"differences drawn: sink {v[:, 0].min():.3f} to {v[:, 0].max():.3f}, source {v[:, 1].min():.3f} to {v[:, 1].max():.3f}, all inside the axes")
'''
C[44]['source']=s.rstrip('\n').splitlines(True)
# --- cell 47
sub(47,("print(\"with HUP157 in Engel II-IV, as in the paper's Table S1:\"","print(\"with HUP157 in Engel II-IV, the group of the row at its place in the paper's Table S1 (HUP158's):\""),
("fig, ax = plt.subplots(1, 2, figsize=(9, 4))\n","fig, ax = plt.subplots(1, 2, figsize=(10, 4.8))\npts = []\n"),
('''        a.annotate("DTF, PDCOH" if m == "DTF" else m, (x[m], y[m]), xytext=(4, 3) if m not in ("DI", "DTF", "RECI", "SGC") else (4, -9), textcoords="offset points", fontsize=8)\n''',''),
("plt.tight_layout(); plt.show()","plt.tight_layout()\nfor a, q in zip(ax, pts):\n    name_points(a, q)\nplt.show()"),
('''    l = 1.15 * max''','''    pts.append({"DTF, PDCOH" if m == "DTF" else m: (x[m], y[m]) for m in M13 if m != "PDCOH"})\n    l = 1.15 * max'''))
# --- joint readings for single windows
sub(109,("enumerate(JOINT[:2])","enumerate(JOINT)"),('"4", *JOINT[:2], "5 folds"]','"4", *JOINT, "5 folds"]'))
# seed offsets: 8 + i, as the pooled runs
# --- sensitivity
sub(136,('"no filter edge": NOEDGE,','"the code\'s recordings": CODE203, "no filter edge": NOEDGE,'),
('CHANGED = {','''CODE203 = {**OUT, "HUP111": FULL111}                                 # all five of HUP111, runs 1 to 3 of HUP070 and HUP074
for s in CODE_RUNS:
    for q in (4, 5):
        CODE203[s] = sf.without(CODE203[s], "ictal", q)
CHANGED = {'''),
('e, rng = ENV["no filter edge"]','''e, rng = ENV["the code's recordings"], np.random.default_rng(sf.seed("fig6a-ictal-above-chance", 15))
e["RUN"]["ictal", "", 0] = ENV["with HUP111 run 4"]["RUN"]["ictal", "", 0]
for s in CODE_RUNS:
    e["RUN"]["ictal", "", 0] = put(e["RUN"]["ictal", "", 0], s, st.classify({s: CODE203[s]}, "ictal", rng, importance=True))
for p, q, k in SETS:
    if p == "ictal" and q >= 3:
        t = ENV["with HUP111 run 4"]["ES"]["", 0, p, q, k]
        for s in CODE_RUNS:
            t = put((t,), s, None)[0]
        e["ES"]["", 0, p, q, k] = t
e, rng = ENV["no filter edge"]'''),
('"seizures |", round','"seizures; the code\'s recordings:", sum(len(st.rows_of(o, "ictal")) for o in CODE203.values()), "ictal |", round'),
('if n not in ("with HUP111 run 4", "all 50 draws")','if n not in ("with HUP111 run 4", "the code\'s recordings", "all 50 draws")'))
sub(135,("- With HUP111 run 4: the duplicate seizure is counted twice, as the paper's count of files suggests.","- With HUP111 run 4: the duplicate seizure is counted twice, as in the paper's code, which names runs 1 to 5 of HUP111.\n- The code's recordings: the 203 ictal recordings the paper's code names, which are all five of HUP111 and only runs 1 to 3 of HUP070 and HUP074."))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
head -c 300 entries/karimi-rouzbahani-2025/*.ipynb; cp entries/karimi-rouzbahani-2025/*.ipynb $TMPDIR/w/orig.ipynb; python $TMPDIR/w/edit.py && git diff --stat
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Karimi-Rouzbahani & McGonigal (2025) from OpenNeuro ds004100\n",
    "\n",
    "Paper. Karimi-Rouzbahani H, McGonigal A (2025), \"Directionality of neural activity in and out of the se .../reproduce_karimi_rouzbahani_2025.ipynb         | 137 ++++++++++++++++-----
 1 file changed, 106 insertions(+), 31 deletions(-)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dev.py <<'E'
import json,os,sys,re
sys.path.insert(0,'entries/karimi-rouzbahani-2025')
import matplotlib; matplotlib.use('Agg')
D=os.environ['TMPDIR']
C=json.load(open('entries/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))['cells']
src=lambda i:''.join(C[i]['source'])
if __name__=='__main__':
    g=globals(); mode=sys.argv[1]
    exec(src(1),g)
    n=[0]
    def save(): n[0]+=1; plt.savefig(f'{D}/new_{mode}_{n[0]}.png',dpi=90); plt.close()
    plt.show=save
    if mode=='data':
        s=src(5); exec(s[:s.index('ck = pd.DataFrame')],g)
        for i in (17,19,25): print('==',i); exec(src(i),g)
    if mode=='plots':
        N=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))['cells']
        OUT={}; exec(src(27),g)
        def table(i):
            t=''.join(''.join(o.get('text','')) for o in N[i]['outputs']); d={}
            for l in t.splitlines():
                w=l.split()
                if w and w[0] in M13 and w[0] not in d and len(w)>4: d[w[0]]=(float(w[1][:-1]),float(w[-2]))
            return pd.DataFrame(d,index=['BF','diff']).T.loc[M13]
        tin,tout=table(23),table(29); print(tin,tout)
        G=lambda p,k,r='',s=0,e=None:(None,tin if k=='in' else tout)
        def judge(*a,**k): print('judge skipped')
        exec(src(44),g)
        t=''.join(''.join(o.get('text','')) for o in N[47]['outputs']); part=t.split('ictal out strength')
        def grp(t,k):
            return pd.DataFrame({l.split()[0]:(float(l.split()[1+2*k][:-1]),float(l.split()[2+2*k])) for l in t.splitlines() if l.split() and l.split()[0] in M13},index=['BF','diff']).T
        s=src(47); s=s[:s.index('t = groups')]; exec(s,g)
        def groups(*a): return {('interictal','in','I'):grp(part[0],0),('interictal','in','II-IV'):grp(part[0],1),('ictal','out','I'):grp(part[1],0),('ictal','out','II-IV'):grp(part[1],1)}
        f=lambda *a:('x','y'); exec(src(47)[src(47).index('t = groups'):],g)
    if mode=='sens':
        S3=['HUP070','HUP074','HUP111','HUP133','HUP144']
        t=time.time(); OUT=sf.analyse_all([j for j in jobs if j['sub'] in S3]); print('analysed',time.time()-t)
        SUBS=S3; FULL111=OUT['HUP111']; OUT['HUP111']=sf.without(FULL111,'ictal',4); CODE_RUNS={"HUP070":(1,2,3),"HUP074":(1,2,3)}
        exec(src(27),g); PER=("interictal","ictal"); rng0=np.random.default_rng(0)
        RUN={(p,'',s):st.classify(OUT,p,rng0,importance=True,draws=2) for p in PER for s in SEEDS}
        SETS=[(p,q,e) for p,q0 in (("interictal",2),("ictal",5)) for q in range(q0) for e in range(3)]
        ES={('',s,p,q,e):st.classify(OUT,p,rng0,run=q,epochs=(e,),draws=2)[0] for p,q,e in SETS for s in SEEDS}
        OUT50={s:sf.all_draws(o) for s,o in OUT.items()}; FN={}; _w={}; _c={}
        s=src(136); exec(s.replace('print(T.to_string())','print(T.to_string() if len(T) else "")'),g)
        for k,e in ENV.items(): print(k); print(e['RUN']['ictal','',0][0].round(3).to_string()); print(e['ES']['',0,'ictal',3,0].auc_c.round(3).to_dict())
E
PY=executed/karimi-rouzbahani-2025/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
cp -r entries/karimi-rouzbahani-2025/*.py $TMPDIR/w/ 2>/dev/null
(time $PY $TMPDIR/w/dev.py data) > $TMPDIR/o1 2>&1 & (time $PY $TMPDIR/w/dev.py plots) > $TMPDIR/o2 2>&1 & (time $PY $TMPDIR/w/dev.py sens) > $TMPDIR/o3 2>&1 & wait
cat $TMPDIR/o1; tail -60 $TMPDIR/o2; tail -90 $TMPDIR/o3; date -u; git status --short entries
```

```
1343 files, 319 recordings, 57 patients, 55 with both periods
recordings per period: {'ictal': 208, 'interictal': 111} | in the 55 patients: {'ictal': 207, 'interictal': 109}
ictal recordings the paper's code does not name: [('HUP070', 4), ('HUP070', 5), ('HUP074', 4), ('HUP074', 5)] | it names 203 in the 55 patients, and with HUP158's 204 (the Methods say 204); HUP111 runs 1 to 5 are among them
patients without interictal: ['HUP158'] | without ictal: ['HUP165'] | with one interictal: ['HUP064']
implant {'SEEG': 35, 'ECOG': 20} | outcome S (Engel I), F (Engel II-IV) {'S': 36, 'F': 19}
the paper's Table 1: SEEG 35, ECoG 20; Engel I 35, Engel II-IV 20
outcome S against Engel class 1: True
== 17
     duration  onset  offset      size
run                                   
1     436.998  120.0   377.0  45524954
2     240.998  120.0   181.0  25118610
3     259.998  120.0   200.0  27096776
4     240.998  120.0   181.0  25118610
5     240.998  120.0   181.0  25118610
run 2 against run 4: 104 channels, 120500 samples; samples that differ in any channel: 50, from sample 120175 to 120224
run 2 against run 5: 104 channels, 120500 samples; samples that differ in any channel: 120425, from sample 0 to 120424
largest difference before the last 2 s: run 2 and 4 0.0 uV, run 2 and 5 14972.2 uV
the 50 samples where runs 2 and 4 differ lie 0.65 to 0.55 s before the end of the file
  there run 2 is 0 in 104 of 104 channels; run 4 is 0 throughout in 0, and its values run from -10062 to 11655 uV
[... 128 more lines not kept]
```

**Agent**

Sensitivity variant works. Two mistakes in my test harness to fix, then I'll check the plots.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python - <<'E'
s=open('dev.py').read()
s=s.replace("n=[0]\n    def save(): n[0]+=1; plt.savefig(f'{D}/new_{mode}_{n[0]}.png'","CNT=[0]\n    def save(): CNT[0]+=1; plt.savefig(f'{D}/new_{mode}_{CNT[0]}.png'")
s=s.replace("def table(i):\n            t=''.join(''.join(o.get('text','')) for o in N[i]['outputs']); d={}","def table(k):\n            A=''.join(''.join(o.get('text','')) for c in N for o in c.get('outputs',[])); t=A[A.index(k+': signed BF'):]; d={}")
s=s.replace("table(23),table(29)","table('interictal, in'),table('ictal, out')").replace("float(w[-2]))","float(w[-2] if '/' in w[-1] else w[-1]))")
s=s.replace("A.index(k+","A.index('\\n'+k+") if False else s
open('dev.py','w').write(s)
E
cd - >/dev/null; PY=executed/karimi-rouzbahani-2025/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
$PY $TMPDIR/w/dev.py data > $TMPDIR/o1 2>&1 & $PY $TMPDIR/w/dev.py plots > $TMPDIR/o2 2>&1 & wait
sed -n '/== 19/,$p' $TMPDIR/o1; tail -75 $TMPDIR/o2; ls $TMPDIR/new*
```

```
== 19
HUP133 ictal 1: LB1 and LB2 r = 0.999996, largest difference 3.1 uV, SD 280 uV | next contact LB3: r = 0.781 | status ['good', 'good'], listed as SOZ [True, True]
HUP133 ictal 2: LB1 and LB2 r = 0.999996, largest difference 3.1 uV, SD 318 uV | next contact LB3: r = 0.794 | status ['good', 'good'], listed as SOZ [True, True]
HUP133 ictal 3: LB1 and LB2 r = 0.999997, largest difference 3.1 uV, SD 349 uV | next contact LB3: r = 0.946 | status ['good', 'good'], listed as SOZ [True, True]
HUP133 ictal 4: LB1 and LB2 r = 0.999994, largest difference 3.1 uV, SD 237 uV | next contact LB3: r = 0.797 | status ['good', 'good'], listed as SOZ [True, True]
HUP133 ictal 5: LB1 and LB2 r = 0.999996, largest difference 3.1 uV, SD 291 uV | next contact LB3: r = 0.721 | status ['good', 'good'], listed as SOZ [True, True]
HUP133 interictal 1: LB1 and LB2 r = 0.844729, largest difference 108.3 uV, SD 52 uV | next contact LB3: r = 0.570 | status ['good', 'good'], listed as SOZ [True, True]
HUP133 interictal 2: LB1 and LB2 r = 0.868016, largest difference 114.4 uV, SD 41 uV | next contact LB3: r = 0.721 | status ['good', 'good'], listed as SOZ [True, True]
HUP144 ictal 1: RA9 and RA10 r = 0.999913, largest difference 3.1 uV, SD 63 uV | next contact RA8: r = 0.933 | status ['good', 'good'], listed as SOZ [True, False]
HUP144 ictal 2: RA9 and RA10 r = 0.999973, largest difference 3.1 uV, SD 113 uV | next contact RA8: r = 0.528 | status ['good', 'good'], listed as SOZ [True, False]
HUP144 ictal 3: RA9 and RA10 r = 0.999977, largest difference 3.1 uV, SD 125 uV | next contact RA8: r = 0.446 | status ['good', 'good'], listed as SOZ [True, False]
HUP144 ictal 4: RA9 and RA10 r = 0.999984, largest difference 3.1 uV, SD 145 uV | next contact RA8: r = 0.191 | status ['good', 'good'], listed as SOZ [True, False]
HUP144 ictal 5: RA9 and RA10 r = 0.999990, largest difference 3.1 uV, SD 187 uV | next contact RA8: r = 0.089 | status ['good', 'good'], listed as SOZ [True, False]
HUP144 interictal
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/s.index('t = groups')/s.index('\\\\nt = groups(\"\", 0)')/; s/index('t = groups'):/index('\\\\nt = groups(\"\", 0)'):/" $TMPDIR/w/dev.py; PYTHONDONTWRITEBYTECODE=1 executed/karimi-rouzbahani-2025/.venv/bin/python $TMPDIR/w/dev.py plots 2>&1 | tail -3
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new_data_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new_plots_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/new_plots_2.png"
}
```

```
LMFIT      23.2+   0.096     143+       0.169
judge skipped
with HUP157 in Engel II-IV, the group of the row at its place in the paper's Table S1 (HUP158's): x y
```

Result: no output.

Result: no output.

Result: no output.

**Agent**

Plots are readable now. Next, the text edits in the notebook.

**Agent calls Bash**

```bash
python - <<'E'
import json
C=json.load(open('entries/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))['cells']
for i in (16,18,22,24,91,93,96,101,104,111,113,114,116,120,128,134): print(i,''.join(C[i]['source'])[:1500],'\n')
E
```

```
16 ## Problems found in the data

### One seizure of HUP111 is deposited twice 

18 ### Pairs of contacts that carry one signal, in HUP133 and HUP144 

22 ### One recording of HUP180 lists two SOZ contacts where the others list eight 

24 ### Smaller problems in the metadata 

91 ## Figure 6: localising the SOZ with a random forest

One forest of 50 trees per training fold, on the 78 absolute metrics of a contact in one epoch. The 10 draws of contacts serve as repeats: each gets one 10-fold cross-validation with the true labels and one with shuffled labels, so a patient's AUC and chance AUC are each the mean of 10 runs. The paper used 1,000. Readings of O1 to O3 use 5 draws. O4 (b) adds one patient. The claims on contributions and ranges use these same runs and so share their seeds. 

93 ### fig6a-interictal-above-chance

Claim. A random forest on the six node metrics of the 13 measures tells SOZ from non-SOZ contacts above chance from interictal data, at the group level. (Results, Localisation of SOZ Using Network Metrics, paragraph 1; Figure 6A)

> There was evidence (BF > 10) for above-chance (i.e., AUC > 0.5) localisation of the SOZ in both interictal and ictal periods at the group level 

[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "preds" $TMPDIR/code/*/Pap_Class*pooled*.m $TMPDIR/code/*/Pap_Class*per_epoch*.m | sed 's/.*Pap/Pap/' | cut -c1-200
cat > $TMPDIR/w/text.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/w/lib.py').read())
AUCQ='The Methods call the AUC a metric for "comprehensive, threshold-free classification performance", which favours class scores, while the code gives perfcurve the predicted classes. '
sub(17,('    a.set_ylabel("uV")\n','    a.set_ylabel("uV"); a.margins(y=.25)\n'))
sub(18,('in HUP133 and HUP144','in HUP133 and HUP144\n\nLB1 and LB2 of HUP133 are both listed as SOZ. Of HUP144\'s pair RA9 is listed and RA10 is not, so one signal carries both labels there.'))
sub(24,('### Smaller problems in the metadata','### Smaller problems in the metadata\n\nThe cell also compares `participants.tsv` with the paper\'s Table S1. They agree on outcome and Engel class in 54 of 55 rows. Row 39 of the table, where HUP157 belongs, holds the values of HUP158, the patient the paper leaves out for lack of an interictal recording. So this is a slip in the paper\'s table and not in the file.'))
sub(48,("when HUP157 is moved to Engel II-IV as in the paper's Table S1","when HUP157 is moved to Engel II-IV, the group of the row that stands in its place in the paper's Table S1"))
sub(91,("The claims on contributions","The AUC is computed from predicted classes, as the paper's code does, and from class scores. "+AUCQ+"The assumption is that the code made the paper's numbers, and the medians printed in Figure S5 fit it: 18 of 21 agree from classes and 5 of 21 from scores (figs5-epochs-above-chance). The claims on contributions"))
sub(107,("The outcome rests on the AUC from predicted classes, as the code computes it, and on first passage time from the contact.",AUCQ+"The outcome rests on the code's choice, and under the Methods' wording read strictly it would be not reproduced. It also rests on first passage time from the contact."))
sub(110,("O1 to O4, O1 and O2 together and the code's 5 folds all meet the criterion","O1 to O4, every combination of O1 to O3 and the code's 5 folds all meet the criterion"),
 ("The outcome rests on the AUC from predicted classes, as the code computes it. From class scores","The outcome rests on the AUC from predicted classes. "+AUCQ+"From class scores"))
sub(116,("O1 to O4, O1 and O2 together, the 5 folds","O1 to O4, the combinations of O1 to O3, the 5 folds"))
sub(119,("under O1 to O4, O1 and O2 together, the 5-fold variant","under O1 to O4, every combination of O1 to O3, the 5-fold variant"),
 ("This rests on the AUC from predicted classes. With class scores","This rests on the AUC from predicted classes. "+AUCQ+"With class scores"),
 ("Within patients the gain is 0.027 interictal (paired BF 135) and 0.071 ictal (paired BF 2e5).","The patients' mean single-window AUC against their pooled AUC depends on the form of the test in the interictal period. There the gain is not shown by the two-sample test (BF 0.469), the form the paper's code uses elsewhere, and is shown by the paired one (BF 135, gain 0.027). In the ictal period both show it (two-sample BF 13.6, paired BF 2e5, gain 0.071)."))
sub(137,("counting HUP111's duplicate seizure, or averaging","counting HUP111's duplicate seizure, taking the 203 ictal recordings the paper's code names, or averaging"))
sub(142,
("The outcome of seven claims changes with O1, O2 or both (","The outcome of eight claims changes with O1, O2 or both. For seven it changes with O1 or with O1 and O2 ("),
("fig5a-eccentricity), and that of fig5b-betweenness with O2.","fig5a-eccentricity), and for fig5b-betweenness with O2. A ninth, figs4-no-demographic-effects, changes when O1 (b) is combined with weights as lengths for eccentricity alone."),
("and figs4 also on O3, on the seed and on the number of folds.","where the Methods' wording (\"threshold-free\") favours scores and the code uses classes. figs4 is the least firm. It also changes with O3, with O1 and weights as lengths for eccentricity, with O1, O2 and O3 together, with the number of folds, with the per-recording variant and with the seed. fig5a-betweenness changes with the seed and with the filter's edge effect. fig6a-patient-range changes in the per-recording variant."),
("and for the classifier also the combinations of O1, O2 and O3, except PySpi releases","and for the classifier also the combinations of O1, O2 and O3, for the pooled recordings and for single windows, except PySpi releases"),
("- One recording of HUP111 was left out as a duplicate.","- The AUC is computed from predicted classes, as the paper's code does. The Methods call it \"threshold-free\", which favours class scores. Both are shown.\n- One recording of HUP111 was left out as a duplicate. The paper's code names all five of HUP111 and only runs 1 to 3 of HUP070 and HUP074, which have five each, so it uses 203 ictal recordings where this attempt uses 206. With its recordings no outcome changes."),
("With numba's relaxed arithmetic the last digits depended on its cache, and two runs of the same code differed slightly in some Bayes factors and AUCs, though in no outcome.","While preparing the notebook, with numba's relaxed arithmetic, two runs of the same code differed slightly in some Bayes factors and AUCs. That comparison is not shown here."),
("and all are marked good.","and all are marked good. RA9 is listed as SOZ and RA10 is not."),
("- HUP157 has Engel class 1B in the files and 3A in the paper's Table S1.\n",""),
)
s=''.join(C[142]['source']).rstrip()+"\n\n### What was found about the paper's tables\n\n- Row 39 of Table S1 holds the values of HUP158, which the paper left out, in place of HUP157. This explains why the paper counts 35 patients with Engel I outcome and the files 36."
C[142]['source']=s.splitlines(True)
save()
E
cat > $TMPDIR/w/lib.py <<'E'
import json
P='entries/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'
nb=json.load(open(P)); C=nb['cells']
def sub(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a[:70]); s=s.replace(a,b)
    C[i]['source']=s.splitlines(True)
def save():
    json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python $TMPDIR/w/text.py && python tools/entry.py check entries/karimi-rouzbahani-2025 | tail -5; date -u
```

```
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m:113:                    preds_tmp=predict(Classifier_Model,normalize(X_test));
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m:115:                    for i=1:length(preds_tmp)
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m:116:                        preds(i,1)=str2num(preds_tmp{i});
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m:118:                    Predictions{p,iter_equalis,iter_rand,fld}=preds;
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m:119:                    classif=nanmean(preds==Y_test);
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m:121:                    clearvars preds
Pap_Classification_of_channels_usampling_per_epoch_sel.m:103:                            preds_tmp=predict(Classifier_Model,normalize(X_test));
Pap_Classification_of_channels_usampling_per_epoch_sel.m:105:                            for i=1:length(preds_tmp)
Pap_Classification_of_channels_usampling_per_epoch_sel.m:106:                                preds(i,1)=str2num(preds_tmp{i});
Pap_Classification_of_channels_usampling_per_epoch_sel.m:108:                            Predictions{p,trial,epoch,iter_equalis,iter_rand,fld}=preds;
Pap_Classification_of_channels_usampling_per_epoch_sel.m:109:                            classif=nanmean(preds==Y_test);
Pap_Classification_of_channels_usampling_per_epoch_sel.m:111:                            clearvars preds
0 error(s)
Fri Jan  1 18:36:24 UTC 2027
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/karimi-rouzbahani-2025 2>&1 | tail -8; date -u
```

```
Installed kernelspec registry-karimi-rouzbahani-2025 in executed/karimi-rouzbahani-2025/.venv/share/jupyter/kernels/registry-karimi-rouzbahani-2025
0 error(s)
pass  reproduce_karimi_rouzbahani_2025.ipynb  (2412 s)

real	40m32.792s
user	145m4.846s
sys	0m19.691s
Fri Jan  1 19:17:00 UTC 2027
```

**Agent**

Next, a diff of all printed outputs against the previous run, to confirm the old numbers are unchanged and read the new ones.

**Agent calls Bash**

```bash
git show HEAD:entries/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb >/dev/null; cat > $TMPDIR/w/cmp.py <<'E'
import json,os,base64,difflib,sys
D=os.environ['TMPDIR']
N=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))['cells']
t=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
json.dump([t(c) for c in N],open(D+'/new_out.json','w'))
for i,c in enumerate(N):
    k=0
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): k+=1; open(f'{D}/run_{i}_{k}.png','wb').write(base64.b64decode(o['data']['image/png']))
if os.path.exists(D+'/old_out.json'):
    O=json.load(open(D+'/old_out.json'))
    for i,(a,b) in enumerate(zip(O,[t(c) for c in N])):
        if a!=b:
            print('=== cell',i)
            for l in difflib.unified_diff(a.splitlines(),b.splitlines(),lineterm='',n=0):
                if not l.startswith(('---','+++','@@')): print(l[:420])
E
ls $TMPDIR/*.json; python $TMPDIR/w/cmp.py; python - <<'E'
import json,os
N=json.load(open(os.environ['TMPDIR']+'/new_out.json'))
for i in (109,112,115,118): print(i,N[i][N[i].find('criterion applied'):][:4500])
x=N[136]; print(x[:x.find('interictal in and out')])
print(N[139])
E
```

```
ls: cannot access '/tmp/claude-1001/*.json': No such file or directory
109 criterion applied to each reading (claim's own seed):
  main (all a)     reproduced            sets above chance 21 of 21, medians within 10% of the paper 18 of 21
  1b               reproduced            sets above chance 21 of 21, medians within 10% of the paper 19 of 21
  2b               reproduced            sets above chance 21 of 21, medians within 10% of the paper 20 of 21
  3b               reproduced            sets above chance 21 of 21, medians within 10% of the paper 18 of 21
  4b               reproduced            sets above chance 21 of 21, medians within 10% of the paper 18 of 21
  1b 2b            reproduced            sets above chance 21 of 21, medians within 10% of the paper 20 of 21
  1b 2b(ecc)       reproduced            sets above chance 21 of 21, medians within 10% of the paper 19 of 21
  1b 3b            reproduced            sets above chance 21 of 21, medians within 10% of the paper 20 of 21
  2b 3b            reproduced            sets above chance 21 of 21, medians within 10% of the paper 21 of 21
  1b 2b 3b         reproduced            sets above chance 21 of 21, medians within 10% of the paper 20 of 21
  5 folds          reproduced            sets above chance 21 of 21, medians within 10% of the paper 21 of 21
five seeds, deciding reading:
  seed +0     reproduced            sets above chance 21 of 21, medians within 10% of the paper 18 of 21
  seed +1000  reproduced            sets above chance 21 of 21, medians within 10% of the paper 19 of 21
  seed +2000  reproduced            sets above chance 21 of 21, medians within 10% of the paper 18 of 21
  seed +3000  reproduced            sets above chance 21 of 21, medians within 10% of the paper 20 of 21
  seed +4000  reproduced            sets above chance 21 of 21, medians within 10% of the paper 18 of 21
OUTCOME figs5-epochs-above-chance reproduced | seed sensitive: False
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,os,glob,re
N=json.load(open(os.environ['TMPDIR']+'/new_out.json')); new=set(l.rstrip() for t in N for l in t.splitlines())
d='/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85215973-9282-4fdf-897f-202626c3f7a2/tool-results/'
for f in ('bc4s21nqe.txt','blqm51spv.txt','b83a7pbah.txt','b10oa4dx5.txt'):
    on=False; miss=[];n=0
    for l in open(d+f):
        l=l.rstrip('\n')
        if l.startswith('--OUT'): on=True; continue
        if l.startswith('===') or l.startswith('--D'): on=False
        if f.startswith('b10') : on = bool(re.search(r'seed \+|^[a-z0-9-]+ .*reproduced|signed|^[A-Z]{2,5} +[\d.e+]+[+-]',l))
        if on and l.strip():
            n+=1
            if l.rstrip() not in new: miss.append(l[:200])
    print(f,n,len(miss)); print('\n'.join(miss[:25]))
E
```

```
bc4s21nqe.txt 83 16
values where runs 2 and 4 differ, first channel: run 2 [0. 0. 0. 0.] run 4 [-5293.4 -5362.  -5232.3 -5375.8]
HUP133 ictal 1: LB1 and LB2 r = 0.999996, largest difference 3.1 uV, SD 280 uV | next contact LB3: r = 0.781 | status ['good', 'good']
HUP133 ictal 2: LB1 and LB2 r = 0.999996, largest difference 3.1 uV, SD 318 uV | next contact LB3: r = 0.794 | status ['good', 'good']
HUP133 ictal 3: LB1 and LB2 r = 0.999997, largest difference 3.1 uV, SD 349 uV | next contact LB3: r = 0.946 | status ['good', 'good']
HUP133 ictal 4: LB1 and LB2 r = 0.999994, largest difference 3.1 uV, SD 237 uV | next contact LB3: r = 0.797 | status ['good', 'good']
HUP133 ictal 5: LB1 and LB2 r = 0.999996, largest difference 3.1 uV, SD 291 uV | next contact LB3: r = 0.721 | status ['good', 'good']
HUP133 interictal 1: LB1 and LB2 r = 0.844729, largest difference 108.3 uV, SD 52 uV | next contact LB3: r = 0.570 | status ['good', 'good']
HUP133 interictal 2: LB1 and LB2 r = 0.868016, largest difference 114.4 uV, SD 41 uV | next contact LB3: r = 0.721 | status ['good', 'good']
HUP144 ictal 1: RA9 and RA10 r = 0.999913, largest difference 3.1 uV, SD 63 uV | next contact RA8: r = 0.933 | status ['good', 'good']
HUP144 ictal 2: RA9 and RA10 r = 0.999973, largest difference 3.1 uV, SD 113 uV | next contact RA8: r = 0.528 | status ['good', 'good']
HUP144 ictal 3: RA9 and RA10 r = 0.999977, largest difference 3.1 uV, SD 125 uV | next contact RA8: r = 0.446 | status ['good', 'good']
HUP144 ictal 4: RA9 and RA10 r = 0.999984, largest difference 3.1 uV, SD 145 uV | next contact RA8: r = 0.191 | status ['good', 'good']
HUP144 ictal 5: RA9 and RA10 r = 0.999990, largest difference 3.1 uV, SD 187 uV | next contact RA8: r = 0.089 | status ['good', 'good']
HUP144 interictal 1: RA9 and RA10 r = 0.999926, largest difference 3.1 uV, SD 67 uV | next contact RA8: r = 0.828 | status ['good', 'good']
HUP144 interictal 2: RA9 and RA10 r = 0.999951, largest difference 3.1 uV, SD 81 uV | next cont
[... 55 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/run_44_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/run_47_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/run_17_1.png"
}
```

Result: no output.

**Agent**

Every output line that differs from the last run is one I deliberately reworded or a table with an added column. Before editing the README, I'll check whether it counts toward the run stamp.

**Agent calls Bash**

```bash
grep -n -i "stamp\|README\|def .*hash\|digest" tools/entry.py | head -40; cat executed/karimi-rouzbahani-2025/.clean-run.json; date -u
grep -n "verifications" -A70 docs/*.md | grep -n "findings:\|finding:" | head; python - <<'E'
import glob,yaml
n=0
for p in sorted(glob.glob('attempts/*.yaml')):
    if 'karimi' in p: continue
    d=yaml.safe_load(open(p))
    for v in d.get('verifications') or []:
        if v.get('findings'): print(p, {k:(x if k!='results' else '..') for k,x in v.items()}); n+=1
    if n>=2: break
E
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
375:                                    f"to the notebook and the README, and remove it from `findings`")
596:def file_hash(path: Path) -> str:
598:    return hashlib.sha256(path.read_bytes()).hexdigest()
601:def entry_hash(entry_dir: Path) -> str:
612:    return h.hexdigest()
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
637:        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
638:        for r in stamp["results"]:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
643:    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
682:        (output_dir / STAMP).write_text(json.dumps({
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 596,632p tools/entry.py; python - <<'E'
import json
N=json.load(open('executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb'))['cells']
for i in (8,18,24,91,107,119,137,142): print(i,''.join(N[i]['source'])[:5200],'\n')
E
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
[... 96 more lines not kept]
```

**Agent**

The README counts toward the run stamp, so I'll finish the README, one imprecise sentence in the summary, the record and the questions first, then do the final run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text2.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/w/lib.py').read())
sub(142,("For seven it changes with O1 or with O1 and O2 (fig3a","For six it changes with O1 (fig3a"),("fig4b-within-patient-correlation, fig5a-eccentricity), and for fig5b-betweenness with O2.","fig4b-within-patient-correlation), for fig5a-eccentricity with O2 and further with O1 and O2 together, and for fig5b-betweenness with O2."))
save()
R='entries/karimi-rouzbahani-2025/README.md'; s=open(R).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""So where such a claim is not
reproduced, it is under the claims file's main reading, and not evidence against the paper.
""","""So where such a claim is not
reproduced, it is under the claims file's main reading, and not evidence against the paper.

Other choices also matter.
- Path lengths. The paper does not say whether weights or their inverses were used as lengths. The
  outcomes for interictal eccentricity and ictal betweenness change with it.
- The AUC. The Methods call it "threshold-free", which favours class scores, and the paper's code computes
  it from predicted classes, which is followed here. From class scores the claim of no effect of outcome,
  region or pathology would be not reproduced, and two claims on single recordings and time windows would
  be partially reproduced.
- Random draws. Two outcomes are not the same under all five seeds, the one on interictal betweenness
  centrality and the one on no effect of outcome, region or pathology.
""")
r("with the duplicate seizure, without the filter's edge effect and over all 50 draws of contacts.","with the duplicate seizure, with the\n203 ictal recordings the paper's code names, without the filter's edge effect and over all 50 draws of\ncontacts.")
open(R,'w').write(s)
E
python $TMPDIR/w/text2.py; sed -n 48,95p entries/karimi-rouzbahani-2025/README.md
python - <<'E'
import yaml
p='attempts/karimi-rouzbahani-2025-01.yaml'; t=open(p).read(); d=yaml.safe_load(t)
for w in (98,99,100,101,102,105):
    o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    a,b=o.splitlines(),t.splitlines(); print(w,len(a),len(b),sum(x!=y for x,y in zip(a,b)), o==t)
E
```

```
PySpi releases of the time returned them transposed. Read as the paper's Methods define in and out
strength, several of its main effects do not hold here. Read with the transposed matrices, its
interictal sink and ictal source results do. The notebook shows both. So where such a claim is not
reproduced, it is under the claims file's main reading, and not evidence against the paper.

Other choices also matter.
- Path lengths. The paper does not say whether weights or their inverses were used as lengths. The
  outcomes for interictal eccentricity and ictal betweenness change with it.
- The AUC. The Methods call it "threshold-free", which favours class scores, and the paper's code computes
  it from predicted classes, which is followed here. From class scores the claim of no effect of outcome,
  region or pathology would be not reproduced, and two claims on single recordings and time windows would
  be partially reproduced.
- Random draws. Two outcomes are not the same under all five seeds, the one on interictal betweenness
  centrality and the one on no effect of outcome, region or pathology.

Checks made on the data: counts of patients and recordings, sampling rates, durations, channel names and
units against the metadata; a rise in activity at the marked seizure onsets, larger in SOZ contacts;
duplicate recordings, duplicate contacts and constant traces; the spacing of contacts; and the filter's
effect at the start of the files. Ten of the rewritten measures are compared with cdt and
spectral_connectivity on a real epoch. All claims are repeated without the two patients with duplicate
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml,datetime,re
p='attempts/karimi-rouzbahani-2025-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def rep(o,k,*prs):
    for a,b in prs:
        assert o[k].count(a)==1,(a,o[k].count(a)); o[k]=o[k].replace(a,b)
n=m=0
for o in d['outcomes']:
    for i,x in enumerate(o['deviations']):
        if x.startswith('Contacts are drawn 10 times'):
            a='with HUP111 run 4, and over all 50 draws'; b="HUP111 ictal run 4 is left out as a duplicate of run 2,"
            assert x.count(a)==1 and x.count(b)==1
            x=x.replace(a,"with HUP111 run 4, with the 203 ictal recordings the paper's code names, and over all 50 draws")
            x=x.replace(b,b[:-1]+". The paper's code (Pap_method_visulisation.m) takes all five of HUP111 and only runs 1 to 3 of HUP070 and HUP074, which have five each, where this attempt takes all.").replace("where this attempt takes all. HUP180's","where this attempt takes all. HUP180's"); n+=1
        if x.startswith('Assumed that the AUC is computed from predicted classes'):
            x=("Assumed that the AUC is computed from predicted classes, as the paper's code does (it gives perfcurve the output of predict). "
               'The Methods (Multivariate Pattern Classification) call the AUC a metric for "comprehensive, threshold-free classification performance". '
               "That wording favours class scores and conflicts with the code. The code is followed because it is what the paper's numbers were made with, as far as can be told. "
               "The medians printed in Figure S5 agree with this, 18 of 21 within 10% from classes and 5 of 21 from scores. The AUC from the forest's class scores was also computed and gives another outcome."); m+=1
        o['deviations'][i]=x
print(n,m)
rep(O['figs1-engel-groups-similar'],'notes',("as in the paper's Table S1","the group of the row that stands in its place in the paper's Table S1"))
q='The Methods call the AUC a metric for "comprehensive, threshold-free classification performance", which favours class scores, while the code uses predicted classes.'
rep(O['figs4-no-demographic-effects'],'notes',("The outcome rests on the AUC from predicted classes, as the code computes it, and on first passage time from the contact.",q+" The outcome rests on the code's choice, and under the Methods' wording read strictly it would be not reproduced. It also rests on first passage time from the contact."))
rep(O['figs5-epochs-above-chance'],'notes',("O1 to O4, O1 and O2 together and the code's 5 folds","O1 to O4, every combination of O1 to O3 and the code's 5 folds"),("The outcome rests on the AUC from predicted classes, as the code computes it.","The outcome rests on the AUC from predicted classes. "+q))
rep(O['figs5-ictal-early-higher'],'notes',("O1 to O4, O1 and O2 together, the 5 folds","O1 to O4, the combinations of O1 to O3, the 5 folds"))
rep(O['fig6-separate-windows-better'],'notes',("under O1 to O4, O1 and O2 together, the 5-fold","under O1 to O4, every combination of O1 to O3, the 5-fold"),("This rests on the AUC from predicted classes.","This rests on the AUC from predicted classes. "+q),
 ("Within patients the gain is 0.027 interictal (paired BF 135) and 0.071 ictal (paired BF 2e5).","The patients' mean single-window AUC against their pooled AUC depends on the form of the test in the interictal period. The gain is not shown by the two-sample test (BF 0.469), the form the paper's code uses elsewhere, and is shown by the paired one (BF 135, gain 0.027). In the ictal period both show it (two-sample BF 13.6, paired BF 2e5, gain 0.071)."))
F=d['findings']
rep(F[0],'statement',("All 104 channels are identical over the whole file but for 50 samples (0.1 s) at the end, where run-02 holds zeros and run-04 the signal.","All 104 channels are identical over the whole file but for 50 samples (0.1 s), 0.65 to 0.55 s before the end, where run-02 holds zeros in every channel and run-04 the signal. After them both files hold zeros."))
rep(F[1],'statement',("LB1 and LB2 are both seizure onset contacts.","The channels tables list LB1 and LB2 both as seizure onset contacts, and of the pair in HUP144 only RA9, so there one signal carries both labels."))
F[4]=dict(kind='paper_inconsistency',about='paper',statement="Row 39 of the paper's Table S1, where HUP157 belongs, holds the values of HUP158 in participants.tsv (male, right-handed, outcome F, Engel class 3A, insular target). The paper left HUP158 out, as it has no interictal recording, and its code analyses HUP157, which has outcome S, Engel class 1B and a mesiotemporal target in the file. The other 54 rows agree with the file on outcome and Engel class. So the paper's tables count 35 patients with Engel I and the files 36, and the Methods' second patient with an insular resection is not among the 55 analysed.",notebook=F[4]['notebook'],output=F[4]['output'])
rep(F[11],'statement',("The Methods do not say whether the AUC is computed from predicted classes or class scores, or whether the test against chance is paired. The code uses predicted classes.",'The Methods call the AUC a metric for "comprehensive, threshold-free classification performance", which favours class scores, and the code computes it from predicted classes. They do not say which was reported, or whether the test against chance is paired.'))
rep(F[14],'statement',("and the code uses 109 and 203.","and the code uses 109 and 203. The code takes runs 1 to 3 of HUP070 and HUP074, which have five ictal recordings each in the dataset, and all five of HUP111, two of which are one seizure deposited twice."))

keep="Outcome kept."
S={}
def s(c,reason,resp): S[c]=(reason,resp)
O1r='Assumption O1 (a), "Yes, as the claims file\'s main reading. Cell 141 suggests the authors used (b): 90 of 130 entries match, against 73."'
for c in ('fig3a-sink-five-measures','fig3b-source-anm-sgc','figs2-in-strength-stable','figs2-out-strength-stable','figs3-interictal-out-strength'):
    s(c,O1r,keep+" The assumption is unchanged and the question stays with the paper's authors.")
O2r='Assumption O2 (a), "Yes. It fits the paper better for betweenness and worse for eccentricity."'
s('fig5a-eccentricity',O1r+' '+O2r,keep+" The README now names path lengths among the choices that matter.")
s('fig5b-betweenness',O2r,keep+" The README now names path lengths among the choices that matter.")
s('fig4b-within-patient-correlation','Among the least secure. "It is decided by DCOH, with median r 0.060 and mean -0.001 (cell 65)." '+O1r,keep+" The notes already said that the match is fragile.")
s('fig3-anm-supports-both','Agrees with the outcome. The plot in cell 44 "misleads. It plots log10(BF) times the sign of the difference, so the side flips whenever BF is below 1." The upper-right region, "and so the conclusion, is correct."',keep+" The plot now draws the differences themselves, with the evidence shown by color and marker, and the cell prints the BF and difference of every measure.")
s('figs1-engel-groups-similar','Agrees with the outcome. The plot in cell 47 "is hard to read. Labels overlap near the origin in the right panel (SGC, DI, GD) and around CDS and DTF/PDCOH in the left."',keep+" The plot was redrawn with labels that do not overlap.")
s('fig5a-betweenness','Among the least secure. "Two seeds reproduce it and one is partial. Without the filter edge it is partial (cells 80, 136)."',keep+" The README now names it among the two claims that depend on the seed.")
A=' The AUC from predicted classes is a reasonable assumption, "as it follows the code, but its stated basis is incomplete", since the Methods call the AUC a metric for "comprehensive, threshold-free classification performance".'
Ar=" The deviation, the notes and the notebook now quote the wording and say that it favours class scores. The code is still followed, and the reason is stated. A question for a reader was added to questions/karimi-rouzbahani-2025.yaml."
s('figs4-no-demographic-effects','Among the least secure. "It fails under one seed, O3 (b), O1 (b) with weights as lengths for eccentricity, O1+O2+O3 (b), 5 folds, per recording, and class scores (cell 106)."'+A+' "Under class scores figs4 is not reproduced (BF 470)."',keep+Ar+" The summary now lists every variant that changes it.")
s('figs5-epochs-above-chance','Agrees with the outcome.'+A+' Under class scores it is partial.',keep+Ar+" The combinations of O1, O2 and O3 were run for single windows too, with the same outcome.")
s('fig6-separate-windows-better','Agrees with the outcome.'+A+' Under class scores it is partial. The notes "give only the paired BF of 135 for the interictal gain. The two-sample BF is 0.469 (cell 118)."',keep+Ar+" Both forms of the test are now given. The combinations of O1, O2 and O3 were run for single windows too, with the same outcome.")
for c in ('figs5-interictal-epochs-equal','figs5-ictal-early-higher'):
    s(c,'"I agree with all 35 outcomes."',keep+" The combinations of O1, O2 and O3 were run for single windows too, with the same outcome.")
res=[]
for c,o in O.items():
    a,b=S.get(c,('"I agree with all 35 outcomes."',keep)); res.append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=a,response=b))
V=d['verifications'][0]
R=dict(date=datetime.date(2027,1,1),kind=V['kind'],by=V['by'],
 reviewed=("Round 2. The full executed notebook after the first revision with its conclusions and summary, the helper modules, the claims file, the README, the attempt record and the paper. The report is transcripts/karimi-rouzbahani-2025/verifier-2-report.md, and its cell numbers are those of the notebook it was given. It agreed with all 35 outcomes and did not re-run anything. "
 "Replies to the points that concern no single claim. Its section 2, item 1, the count of ictal recordings. The sentence was wrong and is replaced. The paper's code takes three of the five ictal recordings of HUP070 and of HUP074 and all five of HUP111, which makes 203, and 204 with HUP158. The notebook now prints this, and all claims were repeated with those recordings. No outcome changes. "
 "Items 2 and 3, the summary now lists figs4-no-demographic-effects with the claims that change with O1 and O2, and the combinations with O3 were run for single windows. Item 4, the notebook now prints the seizure onset labels of the paired contacts. It also shows that HUP144's pair carries both labels. "
 "Item 5, the comparison with Table S1 is now printed. It showed that finding 5 was itself wrong. The row taken for HUP157 is HUP158's, so the slip is in the paper and not in the dataset. The finding keeps its number and is now about the paper, without a severity. "
 "Item 6, the place of the differing samples in HUP111's files is corrected. The README now names path lengths, the AUC and the two seed-sensitive claims. "
 "The round-1 statements on DTF, DCOH and PDCOH and on two runs that differed come from work outside the notebook, and the notebook now says so for the two runs. The plots in cells 17, 44 and 47 were redrawn."),
 results=res,
 findings=[dict(finding=1,agrees=True,severity='critical',reason='Shown in cell 17. "It prints 104 channels and 120500 samples, of which 50 differ. The difference before the last 2 s is 0.0 uV, and duration, onset and offset are the same. Run 5 differs in 120425 samples." Less fully shown, the "zeros against signal" statement is printed for four samples of one channel only. All 319 EDF files have the same content id in 1.1.0, 1.1.1 and 1.1.2 as in 1.1.3. "`critical` is right. One recording is deposited as two and nothing in the files says so."',
  response="Severity kept. The cell now shows the zeros and the signal for all 104 channels and plots the stretch that differs. The statement now places it 0.65 to 0.55 s before the end of the file.")])
d['verifications']=[V,R]
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
t=open('questions/karimi-rouzbahani-2025.yaml').read().rstrip('\n')
a="Should the remark, and the matching\n    one under checks, be removed?"
assert a in t
t=t.replace(a,"The remark follows\n    the order of Table S1, and row 39 of that table, where HUP157 belongs, holds HUP158's values. The\n    code's own list (subjects_analysed, line 7) takes HUP157 and leaves HUP158 out. Should the remark, and\n    the matching one under checks, be removed?")
t+='''
- claim: fig6a-interictal-above-chance
  asked: 2027-01-01
  question: The criterion says that the code computes the AUC from predicted classes, "where the Methods say
    only AUC", and names readings (c) predicted classes and (d) class scores. The Methods say more. They
    call the AUC a metric for threshold-free performance, which fits class scores and conflicts with the
    code. Should the criterion quote this, and should it say which of (c) and (d) decides, here and in the
    claims that use the same classifier?
  passage: Methods, Multivariate Pattern Classification, "assessed by the area-under-the-curve (AUC) metric
    for comprehensive, threshold-free classification performance"; the code at 0ffc3fb,
    Pap_Classification_of_channels_usampling_pooled_trials_epchs.m, lines 113 to 118 and 160, where
    perfcurve is given the classes that predict returns.
  why: This claim is reproduced under both. Three others change with class scores. figs4-no-demographic-effects
    would be not reproduced, and figs5-epochs-above-chance and fig6-separate-windows-better partially
    reproduced. The attempt follows the code, as an assumption.
'''
open('questions/karimi-rouzbahani-2025.yaml','w').write(t)
E
python $TMPDIR/w/rec.py && python -c "
import yaml;print(len(yaml.safe_load(open('questions/karimi-rouzbahani-2025.yaml'))['questions']))
d=yaml.safe_load(open('attempts/karimi-rouzbahani-2025-01.yaml'));print(d['outcomes'][0]['deviations'][2][:700])"
sed -i "s/^contacts, with the duplicate seizure, with the$/contacts, with the duplicate seizure, with the 203 ictal recordings the paper's code names, without the/; s/^203 ictal recordings the paper's code names, without the filter's edge effect and over all 50 draws of$/filter's edge effect and over all 50 draws of/" entries/karimi-rouzbahani-2025/README.md
sed -n 66,76p entries/karimi-rouzbahani-2025/README.md
grep -n "—\|\brather\b" -i entries/karimi-rouzbahani-2025/README.md attempts/karimi-rouzbahani-2025-01.yaml questions/karimi-rouzbahani-2025.yaml entries/karimi-rouzbahani-2025/*.ipynb | cut -c1-200
git diff attempts | grep '^-' | head -60; python tools/entry.py check entries/karimi-rouzbahani-2025 | tail; sed -n 160p $TMPDIR/code/*/Pap_Class*pooled*.m | cut -c1-200; date -u
```

```
35 3
3
Contacts are drawn 10 times (Methods, Preprocessing), in one step shared by all claims and seeded from fig3a-sink-five-measures. The notch filter's design and the atlas file (Harvard-Oxford subcortical, from TemplateFlow) are standard choices. HUP111 ictal run 4 is left out as a duplicate of run 2. The paper's code (Pap_method_visulisation.m) takes all five of HUP111 and only runs 1 to 3 of HUP070 and HUP074, which have five each, where this attempt takes all. HUP180's corrected SOZ list is used for all its recordings, and two contacts are left out of the recordings where their trace is constant. HUP179 has 38 SOZ contacts and so no non-SOZ contact under reading (a) of O4, which leaves 54 pa
effect at the start of the files. Ten of the rewritten measures are compared with cdt and
spectral_connectivity on a real epoch. All claims are repeated without the two patients with duplicate
contacts, with the duplicate seizure, with the 203 ictal recordings the paper's code names, without the
filter's edge effect and over all 50 draws of
contacts. The problems found are in the attempt record,
[`attempts/karimi-rouzbahani-2025-01.yaml`](../../attempts/karimi-rouzbahani-2025-01.yaml).

- `reproduce_karimi_rouzbahani_2025.ipynb`: the analysis, about 40 minutes on four processors.
- `seeg_flow.py`: streaming the files, contacts, node metrics and Bayes factor tests.
- `pairwise.py`: the 13 directed measures.
- `study.py`: group values, correlations and the classification under each reading.
--- a/attempts/karimi-rouzbahani-2025-01.yaml
-    from TemplateFlow) are standard choices. HUP111 ictal run 4 is left out as a duplicate of run 2, HUP180's
-    corrected SOZ list is used for all its recordings, and two contacts are left out of the recordings
-    where their trace is constant. HUP179 has 38 SOZ contacts and so no non-SOZ contact under reading
-    (a) of O4, which leaves 54 patients in the group tests. SOZ contacts are exempt from the 10 mm spacing,
-    as in the pape
[... 57 more lines not kept]
```

**Agent**

Record, README and questions are written, and the checks pass. Now the final full run on exactly these files, about 40 minutes.

**Agent calls Bash**

```bash
cp $TMPDIR/new_out.json $TMPDIR/old_out.json; python tools/entry.py all entries/karimi-rouzbahani-2025 2>&1 | tail -3; python $TMPDIR/w/cmp.py; python tools/entry.py check entries/karimi-rouzbahani-2025 | tail -3; date -u; git status --short | grep -v "^??"
```

```
Installed kernelspec registry-karimi-rouzbahani-2025 in executed/karimi-rouzbahani-2025/.venv/share/jupyter/kernels/registry-karimi-rouzbahani-2025
0 error(s)
pass  reproduce_karimi_rouzbahani_2025.ipynb  (2404 s)
=== cell 3
-55 patients, 316 recordings, 1023 s since the start
+55 patients, 316 recordings, 1015 s since the start
=== cell 92
-interictal main and readings, 218 s
-interictal variants, 276 s
-ictal main and readings, 890 s
-ictal variants, 1036 s
+interictal main and readings, 220 s
+interictal variants, 278 s
+ictal main and readings, 886 s
+ictal variants, 1030 s
=== cell 109
-runs, 239 s
+runs, 247 s
=== cell 136
-patients with a changed value: ['HUP133', 'HUP144'] left out; HUP111 with 5 seizures; the code's recordings: 203 ictal | 31 s
[... 10 more lines not kept]
```

**Agent**

The round-2 revision is done and no outcome changed: 14 claims reproduced, 6 partially reproduced and 15 not reproduced. The verifier agreed with all 35, so I proposed no changes. The final full run and the entry checks pass. Its printed results are identical to the run before it, apart from timings. Nothing is committed.

**Corrected**
- **Finding 5 (HUP157) was our mistake.** The verifier asked for evidence behind one sentence, and checking it showed that the paper's Table S1 has HUP158's values in HUP157's place. The dataset is not at fault. The finding keeps its number but is now about the paper, with no severity.
- **Count of seizure recordings.** Our explanation was wrong. The paper's code uses three of the five ictal recordings for HUP070 and for HUP074, and all five for HUP111. It therefore counts the duplicated seizure twice. That gives 203 recordings, or 204 with HUP158.
- **AUC wording.** The three claims that depend on it now quote the Methods' "threshold-free", which favours class scores. I still follow the code, which uses predicted classes, and say why. From class scores, `figs4-no-demographic-effects` would be not reproduced, and `figs5-epochs-above-chance` and `fig6-separate-windows-better` partially reproduced.
- **Finding 1 (HUP111, critical).** The verifier agreed with the rating. The statement now gives the exact place where the two files differ, shown for all 104 channels.
- **Summary and README.** The summary now lists every choice that changes an outcome. The README adds path lengths, the AUC and the two seed-sensitive claims.

**Added**
- All claims were repeated with the 203 recordings the paper's code names, and no outcome changes.
- The remaining combinations of open readings were run for single time windows, also with no change.
- The notebook now prints the seizure onset labels of the paired contacts. In HUP144, one signal carries both labels.
- Both forms of the single-window test are now given. The interictal gain shows only in the paired form.
- The plots in cells 17, 44 and 47 were redrawn, and I looked at each.
- There is a new question for a reader about the AUC wording, and the earlier question on the insular patient now cites the Table S1 slip.

**Not done**
- PySpi's kernel estimator was not run (estimated at about 13 hours), and the classifier still uses 10 repeats where the paper used 1,000.
- The notebook does not show the earlier 0.05 error in the spectral measures, or the two preparatory runs that differed slightly. It now says so for the runs, and the record says both come from work outside the notebook.
- How the matrices were oriented, which path lengths were used and how first passage time was averaged can only be settled by the paper's authors.

## End of run

53 turns, 93 minutes, $3.98 at API prices, result: success.
