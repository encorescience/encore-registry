# erb-2018 · author-revise-2 · run 49502572018

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/erb-2018/verifier-2-report.md; ls entries/erb-2018 transcripts/erb-2018; git status --short
```

```
Tue Dec 15 09:09:07 UTC 2026
**Verifier report, round 2: erb-2018-01 (Erb et al. 2019, EBRAINS 1CC5-0BE v1)**

### 1. Outcomes

The claims file has 34 claims: 28 `with_inputs`, 5 `elsewhere` and 1 `dataset`. The attempt record has 34 outcomes, all `blocked`:
- 28 are `metadata_insufficient`. These are the 28 `with_inputs` claims.
- `figs4-myelin-a1` is `data_missing`.
- The 5 human claims are `other`.

No outcome carries `assumed: true`. Cell 25 does name an assumption for a future run: that the macaque runs used the same protocol files as the humans. No outcome here rests on it.

- **28 `metadata_insufficient`: I agree.** Cell 15 shows only `.nii` files, header extensions of 0 bytes, empty `descrip` fields, and no onset or sound-identity files. The notes and the summary also say these claims are blocked by this run's lack of access to Dryad (cells 25, 29). That is the honest framing.
- **`figs4-myelin-a1` `data_missing`: I agree.** Cell 17 shows 187 of 187 files are 4-D runs and none has 0.4 mm voxels.
- **5 human claims `other`: I agree, and withdraw my round-1 `data_missing`.** The data are public on Dryad (cell 24 lists Exp1_S1a–S5b). The block is this run's access: HTTP 401 from the API and 403 from the website (cell 24). The author's protocol reasoning is sound. One gap: these 5 outcomes give no `notebook`/`output` cell, although cell 24 (tagged `sanity`) is what shows the 401/403.

### 2. Sentences the outputs do not support

- **Cell 12:** "The largest first-volume correlations (0.98 to 0.99) are between consecutive runs of one day."
  - Cell 11 shows this only for M1 (run12/run13).
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; ls attempts 2>/dev/null | head; find . -path ./node_modules -prune -o -name "erb-2018*" -print | grep -v transcripts
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 503,676p docs/protocol.md; sed -n 795,830p docs/protocol.md
```

```
### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/erb-2018-01.yaml; cat entries/erb-2018/README.md; cat questions/erb-2018.yaml
```

```
<persisted-output>
Output too large (91.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ecf4423-11b7-4b45-9d5e-fcec16e1ab05/tool-results/b6y54iavz.txt

Preview (first 2KB):
schema_version: 3
id: erb-2018-01
datasets:
- archive: ebrains
  id: 1CC5-0BE
  version: v1
  doi: 10.25493/1CC5-0BE
  relation: primary
missing_datasets:
- archive: dryad
  id: np4hs
  name: 'Data from: Reconstructing the spectrotemporal modulations of real-life sounds from fMRI response patterns
    (Santoro et al. 2017)'
  why: Holds the stimulus sounds the paper cites, the human stimulation protocols and the human 7 T runs the
    paper reanalyses. Its downloads need a Dryad API token, which this run did not have; the registry stages
    Dryad files only for Dryad targets, and the paper is not yet listed on this dataset.
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; grep -n "^[a-z_]*:\|^- claim:\|^  outcome\|^  blocked_by\|notebook:\|output:\|^- kind\|^  severity\|^- round\|^  round" erb-2018-01.yaml | head -150
```

```
1:schema_version: 3
2:id: erb-2018-01
3:datasets:
9:missing_datasets:
23:paper: doi:10.1093/cercor/bhy243
24:date: '2026-12-15'
25:entry: erb-2018
26:provenance:
37:inputs:
42:outcomes:
43:- claim: fig1a-modulation-model-above-chance
44:  outcome: blocked
45:  blocked_by: metadata_insufficient
58:  notebook: reproduce_erb_2018.ipynb
59:  output: finding-no-stimulus-protocols
60:- claim: fig1a-tonotopy-model-above-chance
61:  outcome: blocked
62:  blocked_by: metadata_insufficient
75:  notebook: reproduce_erb_2018.ipynb
76:  output: finding-no-stimulus-protocols
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 37,60p attempts/erb-2018-01.yaml; sed -n 128,137p attempts/erb-2018-01.yaml; sed -n 241,272p attempts/erb-2018-01.yaml; grep -n "^[a-z_]*:" attempts/erb-2018-01.yaml
```

```
inputs:
- what: The public metadata and file list of the Dryad deposit the paper cites for its stimuli, read to see
    whether the sounds, the stimulation protocols and the human data are public. No file of it was downloaded
    (downloads answer HTTP 401 without a token).
  source: doi:10.5061/dryad.np4hs, Dryad version 9827
outcomes:
- claim: fig1a-modulation-model-above-chance
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: The claim needs each voxel's response to each sound, from a GLM with one predictor per sound (Methods,
    Estimation of fMRI Responses to Sounds), and the sounds' spectrotemporal features. The dataset holds the
    187 functional runs of M1 to M3 (53, 77 and 57) and the name of the sequence each run used (train1 to train6,
    test1, test2), but no stimulation protocol, so when each sound was played and which one is unknown (finding
    1). The sounds, and the human stimulation protocols the paper says were identical (Methods, Stimuli and
    Experimental Procedure), are on Dryad (doi:10.5061/dryad.np4hs), whose downloads answered HTTP 401 in this
    run (no Dryad token). No analysis was run. It also needs the anatomy (the auditory core and belt mask,
    O4, and the surfaces), which is not in the dataset (finding 2). Whether the Dryad Experiment 1 protocols
    (.prt) fit the macaque runs was not checked, as they could not be downloaded; each macaque sequence has
    one length in all three monkeys (243, 223, 232, 245, 235, 238 volumes for train1 to train6, 233 for test1
    and test2), which a fixed protocol per sequence would give. The paper's second EBRAINS dataset, 10.25493/9BGG-8QU,
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 617,760p attempts/erb-2018-01.yaml; wc -l attempts/erb-2018-01.yaml
```

```
findings:
- kind: metadata_insufficient
  about: data
  severity: major
  statement: The dataset holds no stimulation protocols. The 187 functional runs are named by the sequence
    they used (train1 to train6, test1, test2; each sequence has one length, 223 to 245 volumes), but no file
    gives when each of the 168 sounds was played or which sound it was, and the NIfTI headers carry no extension
    and an empty description. Without them no response to a sound can be estimated, so none of the paper's
    macaque analyses can be run. The paper says the design was identical to the human experiments, whose protocols
    are on Dryad (doi:10.5061/dryad.np4hs); whether the macaque runs used the same protocol files is not stated
    in the dataset. The paper's second EBRAINS dataset (10.25493/9BGG-8QU), which might hold them, is controlled
    access.
  notebook: reproduce_erb_2018.ipynb
  output: finding-no-stimulus-protocols
  versions:
  - v1
- kind: data_missing
  about: data
  severity: major
  statement: The anatomy is not in the dataset. The paper and the data descriptor describe T1-weighted MPRAGE
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/erb-2018; python -c "
import json;nb=json.load(open('reproduce_erb_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print('=====',i,c['cell_type'],c['metadata'].get('tags'))
    print(''.join(c['source']))
"; cat README.md; cat entry.yaml
```

```
===== 0 markdown None
# Reproducing Erb et al. (2019) from EBRAINS dataset 10.25493/1CC5-0BE

**Paper.** Erb J, Armendariz M, De Martino F, Goebel R, Vanduffel W, Formisano E (2019). Homology
and specificity of natural sound-encoding in human and monkey auditory cortex. *Cerebral Cortex*
29(9), 3636-3650. [doi:10.1093/cercor/bhy243](https://doi.org/10.1093/cercor/bhy243). The claims
file (`claims/erb-2018.yaml`) was written from the version of record, its Materials and Methods,
figure legends and supplement (Supplementary Figures S1 to S8).

**Dataset.** EBRAINS [10.25493/1CC5-0BE](https://doi.org/10.25493/1CC5-0BE), "Homology and
Specificity of Natural Sound-Encoding in Monkey Auditory Cortex", Knowledge Graph id
`889aefd8-70ca-4f12-a6c1-fe844bbab084`, version **v1**, streamed through the EBRAINS data proxy.
Why this version: the paper cites no EBRAINS version (it does not name the dataset at all), and v1
is the only published version, so it is both the newest and the only one; no other version can
differ from it.

**What the dataset holds, and what the claims need.** Every claim of the paper on macaque data
rests on per-sound fMRI responses: a GLM with one predictor per sound needs, for each run, the
onset and identity of each of the 168 sounds, and the encoding and decoding models need the
sounds themselves (to compute their spectrotemporal features). The dataset holds the functional
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed/erb-2018; python -c "
import json;nb=json.load(open('executed/erb-2018/reproduce_erb_2018.ipynb'))
for i in [3,4,8,9,11,22]:
    c=nb['cells'][i]
    print('=====',i)
    for o in c.get('outputs',[]): print(''.join(o.get('text',''))[:4000])
"
```

```
reproduce_erb_2018.ipynb
result.json
===== 3
25 objects, 39.80 GB in all
                                     name      bytes
.file-segments/m1.zip/5489055805/00000001 1048576000
.file-segments/m1.zip/5489055805/00000002 1048576000
.file-segments/m1.zip/5489055805/00000003 1048576000
.file-segments/m1.zip/5489055805/00000004 1048576000
.file-segments/m1.zip/5489055805/00000005 1048576000
.file-segments/m1.zip/5489055805/00000006  246175805
.file-segments/m2.zip/8112134236/00000001 1048576000
.file-segments/m2.zip/8112134236/00000002 1048576000
.file-segments/m2.zip/8112134236/00000003 1048576000
.file-segments/m2.zip/8112134236/00000004 1048576000
.file-segments/m2.zip/8112134236/00000005 1048576000
.file-segments/m2.zip/8112134236/00000006 1048576000
.file-segments/m2.zip/8112134236/00000007 1048576000
.file-segments/m2.zip/8112134236/00000008  772102236
.file-segments/m3.zip/6297625102/00000001 1048576000
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; grep -rn -i "identical\|discarded\|movement\|consecutive days\|jitter\|60 runs\|80 runs\|57 runs\|T2\|Moerel\b" paper/* | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 172,200p paper/10.1093-cercor-bhy243.txt; grep -n -i "T2-weighted\|T2w\|T2 " paper/10.1093-cercor-bhy243.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "db_name\|descrip\|DATASET_VERSION\|KG_ID" entries/erb-2018/monkeyaud.py; python - <<'EOF'
import json,urllib.request
d=json.load(urllib.request.urlopen("https://search.kg.ebrains.eu/api/groups/public/documents/889aefd8-70ca-4f12-a6c1-fe844bbab084"))
print(d.keys()); print(d.get('version'), d.get('versions'))
print([k for k in d['fields']])
EOF
```

```
8:holds a data descriptor (PDF) and one zip per monkey (m1.zip, m2.zip, m3.zip), each holding
18:reads the files for the data checks. The name parsing follows the data descriptor ("YYYY
38:DATASET_VERSION = "v1"
39:KG_ID = "889aefd8-70ca-4f12-a6c1-fe844bbab084"
40:PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
77:def read_descriptor_text() -> str:
78:    """The text of the data descriptor PDF, read in memory."""
108:            "scl_slope": float(h["scl_slope"]), "db_name": bytes(h["db_name"]).decode("latin-1"),
109:            "descrip": bytes(h["descrip"]).decode("latin-1").strip("\x00"),
dict_keys(['badges', 'highlightColor', 'meta', 'id', 'type', 'category', 'title', 'fields', 'disclaimer', 'group'])
None None
['releasedAt', 'projects', 'keywords', 'accessibility', 'citation', 'custodians', 'description', 'studyTargets', 'technique', 'fileRepositoryId', 'queryBuilderText', 'behavioralProtocols', 'preparation', 'license_info', 'specimenBySubject', 'experimentalApproach', 'contributors', 'dataDescriptor', 'doi', 'publications']
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json,urllib.request
d=json.load(urllib.request.urlopen("https://search.kg.ebrains.eu/api/groups/public/documents/889aefd8-70ca-4f12-a6c1-fe844bbab084"))
s=json.dumps(d)
import re
for m in re.finditer(r'.{100}[Vv]ersion.{150}',s): print(m.group(0)); print('--')
print(d['type'], d['meta'] if 'meta' in d else '')
EOF
```

```
ame": "Homology and Specificity of Natural Sound-Encoding in Monkey Auditory Cortex", "url": null, "version": "v1"}, "id": "889aefd8-70ca-4f12-a6c1-fe844bbab084", "type": ["Dataset version"], "category": "Dataset", "title": "Homology and Specificity of Natu
--
a href=\"https://query.kg.ebrains.eu/queries?type=https%3A%2F%2Fopenminds.om-i.org%2Ftypes%2FDatasetVersion&instanceId=889aefd8-70ca-4f12-a6c1-fe844bbab084\" class=\"btn btn-secondary build-query\" style=\"color:#fff\" target=\"_blank\">Build a query for th
--
['Dataset version'] {'@context': 'https://schema.org/', '@type': 'Dataset', 'creator': [{'@type': 'Person', 'familyName': 'Erb', 'givenName': 'Julia', 'name': 'Erb, J.', 'sameAs': None}, {'@type': 'Person', 'familyName': 'Armendariz', 'givenName': 'Marcelo', 'name': 'Armendariz, M.', 'sameAs': None}, {'@type': 'Person', 'familyName': 'De Martino', 'givenName': 'Federico', 'name': 'De Martino, F.', 'sameAs': None}, {'@type': 'Person', 'familyName': 'Goebel', 'givenName': 'Rainer', 'name': 'Goebel, R.', 'sameAs': None}, {'@type': 'Person', 'familyName': 'Vanduffel', 'givenName': 'Wim', 'name': 'Vanduffel, W.', 'sameAs': None}, {'@type': 'Person', 'familyName': 'Formisano', 'givenName': 'Elia', 'name': 'Formisano, E.', 'sameAs': None}], 'description': 'The dataset contains fMRI nifti files for three monkey subjects involved in the experiment. Using fMRI responses to natural sounds, we investigated the representation of multiple acoustic features in auditory cortex of awake macaques and humans. Comparative analyses revealed homologous large-scale topographies not only for frequency but also for temporal and spectral modulations. In both species, posterior regions preferably encoded relatively fast temporal and coarse spectral information, whereas anterior regions encoded slow temporal and fine spectral modulations. Conversely, we observed a striking interspecies difference in cortical sensitivity to temporal modulations: While decoding from macaque auditory 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "output\b\|'output'\|\"output\"\|sanity\|finding-" tools/entry.py | head -40; grep -n "proposed\|verifications" tools/entry.py | head -30
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
389:            shown, tag = f.get("notebook"), f.get("output")
392:                                    f"(`notebook` and `output`)")
396:                                    f"output shows it (`notebook`, `output`)")
459:                             "and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)")
467:            tag = outcome.get("output")
584:                differ.append(f"{nb['path']} {tag}: the output differs")
665:             "--output-dir", str(output_dir.resolve()), "--output", name, name],
666:            cwd=entry_dir, capture_output=True, text=True,
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
```

**Agent calls Bash**

```bash
cd  sed -n 380,480p tools/entry.py
```

```
report.error(where, f"finding {n}: `versions` and `fixed_in` are for a finding about the data")
                elif len(f.get("datasets") or used) > 1:
                    report.error(where, f"finding {n}: `versions` and `fixed_in` name versions of one dataset; give "
                                        f"the finding the one dataset they are of (`datasets:`)")
                if f.get("fixed_in") in (f.get("versions") or []):
                    report.error(where, f"finding {n}: version {f['fixed_in']} is both one it was seen in and the "
                                        f"one it was fixed in")
            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
            # pilot-19 a critical or major finding about the data names its cell; an earlier attempt was not asked.
            shown, tag = f.get("notebook"), f.get("output")
            if bool(shown) != bool(tag):
                report.error(where, f"finding {n}: give the notebook that shows it and its cell together "
                                    f"(`notebook` and `output`)")
            if (version and int(version[1]) >= 19 and about == "data" and f.get("severity") in ("critical", "major")
                    and not shown):
                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
                                    f"output shows it (`notebook`, `output`)")
            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
            if shown and path == mine[-1]:
                if shown not in listed:
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/erb-2018; date -u; timeout 300 python -c "
import monkeyaud as ma,re
d=ma.read_descriptor_text()
for m in re.finditer(r'T2|myelin',d): print(repr(' '.join(d[max(0,m.start()-80):m.start()+80].split())))
"
```

```
Exit code 1
Tue Dec 15 09:10:08 UTC 2026
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import monkeyaud as ma,re
  File "entries/erb-2018/monkeyaud.py", line 31, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/entry.py | head -60; ls -a entries/erb-2018 ~/.cache 2>/dev/null | head; ls .venv* 2>/dev/null | head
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
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/erb-2018; uv venv -q $TMPDIR/v && uv pip install -q -p $TMPDIR/v -r requirements.lock.txt && timeout 300 $TMPDIR/v/bin/python -c "
import monkeyaud as ma,re
d=ma.read_descriptor_text()
for m in re.finditer(r'T2|myelin',d): print(repr(' '.join(d[max(0,m.start()-80):m.start()+80].split())))
print('done')
"
```

```
'acquired on a 3T Siemens Trio scanner with an AC88-insert gradient. Functional (T2*-weighted) contrast-agent enhanced images were collected using implanted 8-c'
'elling procedure (see below). The experiment had a fast event-related design. T2*-weighted functional data were acquired using an echo planar imaging sequenc'
done
```

**Agent calls Bash**

```bash
cd entries/erb-2018; python - <<'EOF'
import json
p='reproduce_erb_2018.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert a in s,(i,a); setsrc(i,s.replace(a,b))

# cell 0: version
rep(0,"""Why this version: the paper cites no EBRAINS version (it does not name the dataset at all), and v1
is the only published version, so it is both the newest and the only one; no other version can
differ from it.""","""Why this version: the paper cites no EBRAINS version (it does not name the dataset at all), and v1
is the version the Knowledge Graph gives for this DOI (printed in the section on the second EBRAINS
dataset below).""")
# cell 4: T2 search
rep(4,"""    print()
""","""    print()
print("Every mention of 'T2' in the descriptor:")
for i in [m.start() for m in __import__("re").finditer("T2", descriptor)]:
    print("   ", " ".join(descriptor[max(0, i - 60): i + 60].split()))
print("Mentions of 'myelin':", descriptor.lower().count("myelin"))
""")
rep(5,"""It names no stimulation protocol, onset or sound file.""","""It names no stimulation protocol, onset or sound file. Its only mentions of "T2" are the
T2*-weighted functional runs: it describes no T2-weighted anatomy and no myelin map.""")
# cell 10: run lengths
rep(10,"""- The run lengths are consistent with the design: a train run of 69 to 74 sounds at 2 to 4 TRs
  apart (about 3 on average), plus 6% zero trials, gives about 220 to 235 volumes; the printed
  lengths are 223 to 245.""","""- The run lengths are near what the design gives, but the arithmetic below does not cover all of
  them: a train run of 69 to 74 sounds plus 6% zero trials is 73 to 79 trials, which at 3 TRs
  apart on average (2, 3 or 4 TRs) is about 220 to 236 volumes; the printed train lengths are 223
  to 245, and train4 (245) is above this. The paper adds "an additional random jitter" and gives
  no baseline at the start or end of a run, and the intervals are drawn at random, so a sequence
  can be longer than the mean; none of this is in the files, so the excess of train4 is not
  explained here.""")
# cell 12: consecutive
rep(12,"""The largest first-volume
correlations (0.98 to 0.99) are between consecutive runs of one day, as expected for the same
head position.""","""The largest first-volume
correlations (0.98 to 0.99) are between two runs of one day in each monkey (consecutive in M1,
runs 12 and 13; runs 16 and 18 in M2, runs 5 and 9 in M3), as expected for a similar head
position.""")
# cell 20
setsrc(20,"""M2's deposit is not a set the paper reports: it has 77 runs, neither the 80 collected nor the 60
analysed, and nothing marks the 20 the paper excluded; dropping 20 from 77 would leave 57, not 60.
So for M2 the runs as deposited cannot be read as the analysed runs (reading O3(a) of the claims
file), and the paper's selection (the 20 lowest t-values of 80) cannot be repeated from 77.
M1's deposit has 53 runs, 7 fewer than the 60 the Methods give as completed. The Methods then say
that runs with too much movement were discarded and give no number analysed for M1, so M1's 53
may be the set left after that exclusion; nothing printed shows whether it is. M3's 57 equal the
number completed. An attempt with the stimulation protocols could take M1's and M3's deposits as
the analysed runs only on that assumption.
""")
# cell 22: print raw bytes
rep(22,"""print("db_name in every header:", sorted(hdr.db_name.unique()), "| field length 18 bytes")""",
"""print("db_name in every header:", sorted(hdr.db_name.unique()), "| field length 18 bytes")
print("its bytes:", [list(v.encode("latin-1")) for v in sorted(hdr.db_name.unique())])""")
rep(23,"""The 18-byte `db_name` field, written by the DICOM converter, reads `TR:2600.000 TE:18`: its TR
matches the paper, and its echo time begins with 18 (the field is cut after these digits), not
30 ms as the paper and the descriptor state.""","""The 18-byte `db_name` field reads `TR:2600.000 TE:18` after a first byte that is not a printable
character (shown as `?`, its value printed above). Which program wrote the field is not shown by
the files. Its TR matches the paper, and its echo time begins with 18 (the field is cut after these
digits), not 30 ms as the paper and the descriptor state.""")
# cell 24: tag
C[24]['metadata']['tags']=['sanity','dryad-access']
# cell 25: identical wording
rep(25,"""Even with them, the macaque claims would rest on the assumption
that the macaque runs used the same protocol files as the humans, which the paper states only as
"Stimuli and experimental design were identical to the ones presented to human subjects".""","""Even with them, the macaque claims would rest on the assumption
that the macaque runs used these protocol files. The paper says only that "Stimuli and experimental
design were identical to the ones presented to human subjects in previous experiments (Moerel et
al. 2012, 2013; Santoro et al. 2014)"; the Dryad protocols are those of Santoro et al. (2017), a
study the sentence does not name.""")
# cell 27: version
rep(27,"""print("project of 10.25493/1CC5-0BE:\"""","""print("version of 10.25493/1CC5-0BE in the Knowledge Graph:", get_json(
    f"https://search.kg.ebrains.eu/api/groups/public/documents/{ma.KG_ID}")["meta"]["version"])
print("project of 10.25493/1CC5-0BE:\"""")
# cell 29 summary
rep(29,"""(`finding-run-counts`). The deposit is neither the collected nor the analysed set, so the
  paper's run selection cannot be repeated from these files.""","""(`finding-run-counts`). M2's deposit is neither the 80 collected nor the 60 analysed, so its
  selection cannot be repeated from these files; M1's 53 may be the runs left after the movement
  exclusion the paper describes without a count, which nothing in the files shows.""")
rep(29,"""The sounds and the human
protocols are on Dryad too, so the macaque claims are also blocked by this run's access to Dryad;
whether the Dryad protocols fit the macaque runs was not checked.""","""The sounds and the human
protocols of Santoro et al. (2017) are on Dryad too, so the macaque claims are also blocked by this
run's access to Dryad; whether those protocols fit the macaque runs was not checked.""")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat .
```

```
Traceback (most recent call last):
  File "<stdin>", line 17, in <module>
  File "<stdin>", line 8, in rep
AssertionError: (4, '    print()\n')
```

**Agent calls Bash**

```bash
cd entries/erb-2018; head -c 300 reproduce_erb_2018.ipynb; tail -c 200 reproduce_erb_2018.ipynb | od -c | tail -3
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "71258c22",
   "metadata": {},
   "source": [
    "# Reproducing Erb et al. (2019) from EBRAINS dataset 10.25493/1CC5-0BE\n",
    "\n",
    "**Paper.** Erb J, Armendariz M, De Martino F, Goebel R, Vanduffel W, Formisano E (2019). Homology\n",
  0000260  \n       "   n   b   f   o   r   m   a   t   _   m   i   n   o
0000300   r   "   :       5  \n   }  \n
0000310
```

**Agent calls Bash**

```bash
cd entries/erb-2018; cat > $TMPDIR/edit.py <<'EOF'
import json
p='reproduce_erb_2018.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert a in s,(i,a); setsrc(i,s.replace(a,b))

rep(0,"""Why this version: the paper cites no EBRAINS version (it does not name the dataset at all), and v1
is the only published version, so it is both the newest and the only one; no other version can
differ from it.""","""Why this version: the paper cites no EBRAINS version (it does not name the dataset at all), and v1
is the version the Knowledge Graph gives for this DOI (printed in the section on the second EBRAINS
dataset below).""")
rep(1,"import json\n","import json\nimport re\n")
assert src(4).endswith("    print()")
setsrc(4, src(4)+"""
print("Every mention of 'T2' in the descriptor:")
for m in re.finditer("T2", descriptor):
    print("   ", " ".join(descriptor[max(0, m.start() - 60): m.start() + 60].split()))
print("Mentions of 'myelin':", descriptor.lower().count("myelin"))""")
rep(5,"""It names no stimulation protocol, onset or sound file.""","""It names no stimulation protocol, onset or sound file. Its only mentions of "T2" are the
T2*-weighted functional runs: it describes no T2-weighted anatomy and no myelin map.""")
rep(10,"""- The run lengths are consistent with the design: a train run of 69 to 74 sounds at 2 to 4 TRs
  apart (about 3 on average), plus 6% zero trials, gives about 220 to 235 volumes; the printed
  lengths are 223 to 245.""","""- The run lengths are near what the design gives, but the arithmetic below does not cover all of
  them: a train run of 69 to 74 sounds plus 6% zero trials is 73 to 79 trials, which at 3 TRs
  apart on average (2, 3 or 4 TRs) is about 220 to 236 volumes; the printed train lengths are 223
  to 245, and train4 (245) is above this. The paper adds "an additional random jitter" and gives
  no baseline at the start or end of a run, and the intervals are drawn at random, so a sequence
  can be longer than the mean; none of this is in the files, so the excess of train4 is not
  explained here.""")
rep(12,"""The largest first-volume
correlations (0.98 to 0.99) are between consecutive runs of one day, as expected for the same
head position.""","""The largest first-volume
correlations (0.98 to 0.99) are between two runs of one day in each monkey (consecutive in M1,
runs 12 and 13; runs 16 and 18 in M2, runs 5 and 9 in M3), as expected for a similar head
position.""")
setsrc(20,"""M2's deposit is not a set the paper reports: it has 77 runs, neither the 80 collected nor the 60
analysed, and nothing marks the 20 the paper excluded; dropping 20 from 77 would leave 57, not 60.
So for M2 the runs as deposited cannot be read as the analysed runs (reading O3(a) of the claims
file), and the paper's selection (the 20 lowest t-values of 80) cannot be repeated from 77.
M1's deposit has 53 runs, 7 fewer than the 60 the Methods give as completed. The Methods then say
that runs with too much movement were discarded and give no number analysed for M1, so M1's 53
may be the set left after that exclusion; nothing printed shows whether it is. M3's 57 equal the
number completed. An attempt with the stimulation protocols could take M1's and M3's deposits as
the analysed runs only on that assumption.""")
rep(22,"""print("db_name in every header:", sorted(hdr.db_name.unique()), "| field length 18 bytes")""",
"""print("db_name in every header:", sorted(hdr.db_name.unique()), "| field length 18 bytes")
print("its bytes:", [list(v.encode("latin-1")) for v in sorted(hdr.db_name.unique())])""")
rep(23,"""The 18-byte `db_name` field, written by the DICOM converter, reads `TR:2600.000 TE:18`: its TR
matches the paper, and its echo time begins with 18 (the field is cut after these digits), not
30 ms as the paper and the descriptor state.""","""The 18-byte `db_name` field reads `TR:2600.000 TE:18` after a first byte shown as `?` (its value
is printed above). Which program wrote the field is not shown by the files. Its TR matches the
paper, and its echo time begins with 18 (the field is cut after these digits), not 30 ms as the
paper and the descriptor state.""")
C[24]['metadata']['tags']=['sanity','dryad-access']
rep(25,"""Even with them, the macaque claims would rest on the assumption
that the macaque runs used the same protocol files as the humans, which the paper states only as
"Stimuli and experimental design were identical to the ones presented to human subjects".""","""Even with them, the macaque claims would rest on the assumption
that the macaque runs used these protocol files. The paper says only that "Stimuli and experimental
design were identical to the ones presented to human subjects in previous experiments (Moerel et
al. 2012, 2013; Santoro et al. 2014)"; the Dryad protocols are those of Santoro et al. (2017), a
study the sentence does not name.""")
rep(27,"""print("project of 10.25493/1CC5-0BE:\"""","""print("version of 10.25493/1CC5-0BE in the Knowledge Graph:", get_json(
    f"https://search.kg.ebrains.eu/api/groups/public/documents/{ma.KG_ID}")["meta"]["version"])
print("project of 10.25493/1CC5-0BE:\"""")
rep(29,"""(`finding-run-counts`). The deposit is neither the collected nor the analysed set, so the
  paper's run selection cannot be repeated from these files.""","""(`finding-run-counts`). M2's deposit is neither the 80 collected nor the 60 analysed, so its
  selection cannot be repeated from these files; M1's 53 may be the runs left after the movement
  exclusion the paper describes without a count, which nothing in the files shows.""")
rep(29,"""The sounds and the human
protocols are on Dryad too, so the macaque claims are also blocked by this run's access to Dryad;
whether the Dryad protocols fit the macaque runs was not checked.""","""The sounds and the human
protocols of Santoro et al. (2017) are on Dryad too, so the macaque claims are also blocked by this
run's access to Dryad; whether those protocols fit the macaque runs was not checked.""")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
python $TMPDIR/edit.py && git diff --stat .
```

```
entries/erb-2018/reproduce_erb_2018.ipynb | 72 ++++++++++++++++++++-----------
 1 file changed, 47 insertions(+), 25 deletions(-)
```

**Agent calls Bash**

```bash
cd  sed -i 's/(v1, the only version)/(v1)/' entries/erb-2018/README.md; date -u; timeout 1800 python tools/entry.py all entries/erb-2018 2>&1 | tail -30; date -u
```

```
Tue Dec 15 09:11:08 UTC 2026
Installed kernelspec registry-erb-2018 in executed/erb-2018/.venv/share/jupyter/kernels/registry-erb-2018
0 error(s)
pass  reproduce_erb_2018.ipynb  (120 s)
Tue Dec 15 09:13:20 UTC 2026
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/erb-2018/reproduce_erb_2018.ipynb'))
for i in [4,8,9,11,15,17,19,22,24,27,30]:
    c=nb['cells'][i]
    print('=====',i)
    for o in c.get('outputs',[]): print(''.join(o.get('text',''))[-2500:])
"
```

```
===== 4
[TR) = 2600] data were acquired using an echo planar imaging sequence. The acquisition parameters were as follows: repetition time (TR) = 2600 ms; acquisition time (TA) = 1200 ms; echo time (TE) = 30 ms; number of slices = 33; voxel size = 0.75 mm isotropic. Between subsequent acquisitions, there was a silent gap of 1400 ms duri

[echo time (TE)] sequence. The acquisition parameters were as follows: repetition time (TR) = 2600 ms; acquisition time (TA) = 1200 ms; echo time (TE) = 30 ms; number of slices = 33; voxel size = 0.75 mm isotropic. Between subsequent acquisitions, there was a silent gap of 1400 ms during which the sounds were presented. The slices c

[voxel size = 0.75] llows: repetition time (TR) = 2600 ms; acquisition time (TA) = 1200 ms; echo time (TE) = 30 ms; number of slices = 33; voxel size = 0.75 mm isotropic. Between subsequent acquisitions, there was a silent gap of 1400 ms during which the sounds were presented. The slices covered the brain transversally from the inferio

[T1-weighted] ion of the anterior temporal pole to the superior portion of the superior temporal gyrus bilaterally. High-resolution T1-weighted images were acquired for each monkey during a separate session under ketamine-xylazine anesthesia. The anatomical images were acquired prior to coil implantation (see above) using a sing

[20 runs] e below). Functional data were coregistered manually to the anatomical data. To improve the SNR in M2, we excluded the 20 runs which had the lowest t-values in response to sounds (in a GLM which treated all sounds as a single condition) within a bilateral AC mask. Thus, the number of runs that were analyzed (n = 60)

[DATA REGISTRY] CHORING: Data were not registered to a standard template. All the results are show in the subjects’ native space. DATA REGISTRY: data/subjects/mX X = {1,2,3} for the three subjects of the study data/subjects/mX/mX_YYYY.nii YYYY describes the run sequence used in each acquisition.

[run sequence] data/subjec
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/erb-2018/reproduce_erb_2018.ipynb'
nb=json.load(open(p))
c=nb['cells'][23]; s=''.join(c['source'])
a="""after a first byte shown as `?` (its value
is printed above)."""
assert a in s
s=s.replace(a,"""after a first byte `?` (byte 63, printed
above), which the description of the field does not explain.""")
c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -c "The sounds, and the human stimulation protocols the paper says were identical" attempts/erb-2018-01.yaml; grep -n "identical" attempts/erb-2018-01.yaml | grep -v "protocols the paper says were identical"
```

```
28
625:    macaque analyses can be run. The paper says the design was identical to the human experiments, whose protocols
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/erb-2018/reproduce_erb_2018.ipynb'
nb=json.load(open(p))
c=nb['cells'][23]; s=''.join(c['source'])
a="""after a first byte `?` (byte 63, printed
above), which the description of the field does not explain."""
assert a in s
s=s.replace(a,"""after a first character `?` (byte 63,
printed above), whose meaning the files do not give.""")
c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
python -c "
import yaml,sys
d=yaml.safe_load(open('attempts/erb-2018-01.yaml'))
yaml.dump(d,open('$TMPDIR/rt.yaml','w'),sort_keys=False,allow_unicode=True,width=110)
"; diff attempts/erb-2018-01.yaml $TMPDIR/rt.yaml | head -20
```

```
14,16c14,16
<   why: Holds the stimulus sounds the paper cites, the human stimulation protocols and the human 7 T runs the
<     paper reanalyses. Its downloads need a Dryad API token, which this run did not have; the registry stages
<     Dryad files only for Dryad targets, and the paper is not yet listed on this dataset.
---
>   why: Holds the stimulus sounds the paper cites, the human stimulation protocols and the human 7 T runs the paper
>     reanalyses. Its downloads need a Dryad API token, which this run did not have; the registry stages Dryad files
>     only for Dryad targets, and the paper is not yet listed on this dataset.
20,22c20,22
<   why: The paper's second deposit on EBRAINS (same Knowledge Graph project, its description names Erb et al.,
<     2019, the macaques and the humans). It is controlled access, so its file list could not be read; what it
<     holds (protocols, anatomy, masks, ROIs or the human data) is not known, and no claim is blocked on it alone.
---
>   why: The paper's second deposit on EBRAINS (same Knowledge Graph project, its description names Erb et al., 2019,
>     the macaques and the humans). It is controlled access, so its file list could not be read; what it holds (protocols,
>     anatomy, masks, ROIs or the human data) is not known, and no claim is blocked on it alone.
38,40c38,40
< - what: The public metadata and file list of the Dryad deposit the paper cites for its stimuli, read to see
<     whether the sounds, the stimulation protocols and the human data are public. No file of it was downloaded
<     (downloads answer HTTP 401 without a token).
```

**Agent calls Bash**

```bash
cd  for w in 100 105 108; do python -c "
import yaml
d=yaml.safe_load(open('attempts/erb-2018-01.yaml'))
yaml.dump(d,open('$TMPDIR/rt.yaml','w'),sort_keys=False,allow_unicode=True,width=$w)
"; echo $w $(diff attempts/erb-2018-01.yaml $TMPDIR/rt.yaml | wc -l); done
```

```
100 1656
105 0
108 1462
```

**Agent calls Bash**

```bash
cd  ls schemas 2>/dev/null; python - <<'EOF'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f)) if f.endswith('json') else None
    print(f)
    v=s['properties']['verifications']
    print(json.dumps(v,indent=1)[:3000])
EOF
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 95 more lines not kept]
```

**Agent**

Now the record edits.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'EOF'
import yaml
p='attempts/erb-2018-01.yaml'
d=yaml.safe_load(open(p))
HUMAN={'figs6b-human-temporal-peak','fig3b-human-roi-low-frequency-temporal','fig3-high-frequency-highpass-human',
       'figs8a-human-spectral-lowpass','figs8b-human-frequency-profile'}
OLD=("The sounds, and the human stimulation protocols the paper says were identical (Methods, Stimuli and "
     "Experimental Procedure), are on Dryad (doi:10.5061/dryad.np4hs), whose downloads answered HTTP 401 in this "
     "run (no Dryad token).")
NEW=("The sounds are on Dryad (doi:10.5061/dryad.np4hs) with the human stimulation protocols of Santoro et al. "
     "2017, and its downloads answered HTTP 401 in this run (no Dryad token). The paper says the stimuli and design "
     "were identical to those of earlier human experiments (Moerel et al. 2012, 2013; Santoro et al. 2014; Methods, "
     "Stimuli and Experimental Procedure), a list that does not name Santoro et al. 2017, so that the macaque runs "
     "used the Dryad protocol files would be an assumption.")
OLDM=("the T1-weighted acquisition is described in the paper and the data descriptor, the T2-weighted one in neither.")
NEWM=("the T1-weighted acquisition is described in the paper and the data descriptor. The descriptor mentions T2 "
      "only for the T2*-weighted functional runs and never mentions myelin (the descriptor cell of the notebook prints "
      "every mention); the paper names T2-weighted images only in the Results on the myelin maps and the Fig. S4 "
      "legend, with no acquisition.")
n=0
for o in d['outcomes']:
    if OLD in o['notes']:
        o['notes']=o['notes'].replace(OLD,NEW); n+=1
    if o['claim']=='figs4-myelin-a1':
        assert OLDM in o['notes']; o['notes']=o['notes'].replace(OLDM,NEWM)
    if o['claim'] in HUMAN:
        o['notebook']='reproduce_erb_2018.ipynb'; o['output']='dryad-access'
assert n==28, n
f1=d['findings'][0]
OLDF=("The paper says the design was identical to the human experiments, whose protocols are on Dryad "
      "(doi:10.5061/dryad.np4hs); whether the macaque runs used the same protocol files is not stated in the dataset.")
assert OLDF in f1['statement'], f1['statement']
f1['statement']=f1['statement'].replace(OLDF,
    "The paper says the stimuli and design were identical to earlier human experiments (Moerel et al. 2012, 2013; "
    "Santoro et al. 2014); the human protocols on Dryad (doi:10.5061/dryad.np4hs) are those of Santoro et al. 2017, "
    "and whether the macaque runs used them is stated neither in the paper nor in the dataset.")
d['findings'][2]['statement']=(
    "The runs deposited for M2 differ from those the paper reports, and nothing marks which were analysed. M2 has 77 "
    "runs where the paper reports 80 completed and 60 analysed after excluding the 20 with the lowest t-values; the "
    "20 are not marked, and 77 is neither 80 nor 60 (dropping 20 from 77 would leave 57). So M2's runs as deposited "
    "cannot stand for its analysed runs, and the paper's selection of 60 cannot be repeated from 77. M1 has 53 runs "
    "where the paper reports 60 completed; the paper discards runs with too much movement and gives no number "
    "analysed for M1, so the 53 may be the analysed set, which nothing in the files shows. M3 has 57 as reported. "
    "The paper says the runs were collected on 4 consecutive days; the file names give M1 4 days from 28 February to "
    "10 March 2014 and M3 3 days (20, 21 and 23 April 2015).")

R_MI=("I agree. Cell 15 shows only .nii files, header extensions of 0 bytes, empty descrip fields, and no onset or "
      "sound-identity files. The notes and the summary also say these claims are blocked by this run's lack of access "
      "to Dryad (cells 25, 29). That is the honest framing.")
S_MI=("Outcome kept. The notes now say that the Dryad protocols are those of Santoro et al. 2017, which the paper's "
      "sentence on identical stimuli and design does not name, and that their use for the macaque runs would be an "
      "assumption, as cell 25 says (verifier's section 2). The verifier's point 1, whether the Dryad Experiment 1 .prt "
      "files fit the sequence lengths, is still open: Dryad again answered 401 and 403 in this run, which has no token.")
R_MY="I agree. Cell 17 shows 187 of 187 files are 4-D runs and none has 0.4 mm voxels."
S_MY=("Outcome kept. The verifier found the notes' statement that the T2-weighted acquisition is described in neither "
      "the paper nor the descriptor unprinted; the descriptor cell now prints every mention of T2 in the descriptor "
      "(only the T2*-weighted functional runs) and the count of mentions of myelin (0), and the notes say so and give "
      "the paper's passages.")
R_HU=("I agree, and withdraw my round-1 data_missing. The data are public on Dryad (cell 24 lists Exp1_S1a to S5b). "
      "The block is this run's access, HTTP 401 from the API and 403 from the website (cell 24). The author's protocol "
      "reasoning is sound. One gap: these 5 outcomes give no notebook/output cell, although cell 24 (tagged sanity) "
      "is what shows the 401/403.")
S_HU=("Outcome kept. The Dryad cell is now also tagged dryad-access, and these outcomes name it as their notebook "
      "and output.")
results=[]
for o in d['outcomes']:
    c=o['claim']
    if c in HUMAN: r,s=R_HU,S_HU
    elif c=='figs4-myelin-a1': r,s=R_MY,S_MY
    else: r,s=R_MI,S_MI
    results.append({'claim':c,'agrees':True,'outcome':'blocked','reason':r,'response':s})
d['verifications'].append({
  'date':'2026-12-15','kind':'agent',
  'by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
  'reviewed':(
    "The full executed notebook of the first revision, with its conclusions and summary, the helper module, the "
    "claims file, the attempt record and the paper's full text. Its report is "
    "transcripts/erb-2018/verifier-2-report.md. No finding is rated critical, so none was reviewed as one; the "
    "verifier found findings 1 and 2 rightly major, finding 3 fairly major but in need of narrowing to M2, and "
    "finding 4 rightly minor. Its other points and the replies follow. "
    "Cell 12 said the largest first-volume correlations are between consecutive runs; only M1's pair is consecutive "
    "(M2 runs 16 and 18, M3 runs 5 and 9). The cell now names the pairs and says consecutive for M1 only. "
    "Cell 20, finding 3 and the summary said that neither M1's nor M2's deposit is the set the paper reports; the "
    "verifier noted that the paper gives 60 runs for M1 as completed, then discards runs with too much movement, so "
    "M1's 53 may be the analysed set, and that the statement holds for M2 only. Cell 20, finding 3 and the summary "
    "now say this, with O3(a) ruled out for M2 only. "
    "Cell 10 gave 220 to 235 volumes from the design against printed lengths of 223 to 245; train4 (245) is outside. "
    "The arithmetic is now 73 to 79 trials at 3 TRs on average, about 220 to 236 volumes, and the cell says train4 is "
    "above this and is not explained by what the files hold. "
    "Cell 23 said the db_name field was written by the DICOM converter and did not mention its leading ? byte. The "
    "converter is no longer named, and cell 22 now prints the field's bytes (the first is 63, a ?). "
    "The README said v1 is the only version without an output showing it. The README now says v1, and cell 27 "
    "prints the version the Knowledge Graph gives for the DOI (v1); cell 0 cites that output. "
    "The myelin notes and the macaque notes: see the responses below. "
    "Point 1 of round 1, the Dryad inputs, remains open for the reason given in the responses."),
  'results':results})
yaml.dump(d,open(p,'w'),sort_keys=False,allow_unicode=True,width=105)
EOF
python $TMPDIR/rec.py && git diff --stat attempts/
```

```
attempts/erb-2018-01.yaml | 977 ++++++++++++++++++++++++++++++++++------------
 1 file changed, 723 insertions(+), 254 deletions(-)
```

**Agent calls Bash**

```bash
cd  sed -n 766,778p paper/10.1093-cercor-bhy243.txt; grep -n "—\|rather" attempts/erb-2018-01.yaml entries/erb-2018/README.md | head; python -c "
import json;nb=json.load(open('entries/erb-2018/reproduce_erb_2018.ipynb'))
print([i for i,c in enumerate(nb['cells']) if '—' in ''.join(c['source']) or 'rather' in ''.join(c['source'])])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  date -u; timeout 1800 python tools/entry.py all entries/erb-2018 2>&1 | tail -8; python -c "
import json;nb=json.load(open('executed/erb-2018/reproduce_erb_2018.ipynb'))
for i in [22,27]:
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text',''))[:300])
print(''.join(nb['cells'][23]['source']))"; date -u
```

```
Tue Dec 15 09:14:32 UTC 2026
Installed kernelspec registry-erb-2018 in executed/erb-2018/.venv/share/jupyter/kernels/registry-erb-2018
0 error(s)
pass  reproduce_erb_2018.ipynb  (118 s)
db_name in every header: ['?TR:2600.000 TE:18'] | field length 18 bytes
its bytes: [[63, 84, 82, 58, 50, 54, 48, 48, 46, 48, 48, 48, 32, 84, 69, 58, 49, 56]]
Paper and data descriptor: TE = 30 ms

version of 10.25493/1CC5-0BE in the Knowledge Graph: v1
project of 10.25493/1CC5-0BE: [('ea17adb8-5982-4f06-b0eb-ef23c06738b1', 'Homology and Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex')]
project of 10.25493/9BGG-8QU: [('ea17adb8-5982-4f06-b0eb-ef23c06738b1', 'Homology
file list from the data proxy: HTTP 401 {"status_code":401,"detail":"You need to be authenticated to access controlled datasets","can_request_access":false}

The 18-byte `db_name` field reads `TR:2600.000 TE:18` after a first character `?` (byte 63,
printed above), whose meaning the files do not give. Which program wrote the field is not shown by the files. Its TR matches the
paper, and its echo time begins with 18 (the field is cut after these digits), not 30 ms as the
paper and the descriptor state.

## Outside data: the Dryad deposit the paper cites

[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/erb-2018/reproduce_erb_2018.ipynb'
nb=json.load(open(p))
c=nb['cells'][23]; s=''.join(c['source'])
a="""The 18-byte `db_name` field reads `TR:2600.000 TE:18` after a first character `?` (byte 63,
printed above), whose meaning the files do not give. Which program wrote the field is not shown by the files. Its TR matches the
paper, and its echo time begins with 18 (the field is cut after these digits), not 30 ms as the
paper and the descriptor state."""
b="""The 18-byte `db_name` field reads `TR:2600.000 TE:18` after a first character `?` (byte 63,
printed above), whose meaning the files do not give; which program wrote the field is not shown
either. Its TR matches the paper, and its echo time begins with 18 (the field is cut after these
digits), not 30 ms as the paper and the descriptor state."""
a2="(version 9827, the only one)"; b2="(version 9827, the version the API gives)"
assert a in s and a2 in s
c['source']=s.replace(a,b).replace(a2,b2).splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
timeout 1800 python tools/entry.py all entries/erb-2018 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-erb-2018 in executed/erb-2018/.venv/share/jupyter/kernels/registry-erb-2018
0 error(s)
pass  reproduce_erb_2018.ipynb  (116 s)
Tue Dec 15 09:18:57 UTC 2026
```

**Agent**

No outcome changed. All 34 claims are still blocked, and the verifier agreed with every one of them in round 2, so nothing is proposed for a third round. The entry re-ran cleanly: `tools/entry.py all` reported 0 errors and the notebook passed in 116 s.

**What I corrected (section 2 of the report):**
- **Cell 12:** the two most-correlated runs are consecutive only in M1 (runs 12 and 13). The cell now names the pairs: runs 16 and 18 in M2, runs 5 and 9 in M3, all within one day.
- **Run counts (cell 20, finding 3, summary):** these now say only M2's deposit is ruled out as the analysed set. Its 77 runs are neither the 80 completed nor the 60 analysed, and dropping the 20 excluded runs would leave 57. M1's 53 may be what is left after the paper's movement exclusion, which has no count. Finding 3 stays `major`, as the verifier agreed.
- **Cell 10:** the design gives about 220 to 236 volumes per train run. The cell now says train4 (245) is above that and that the files do not explain the excess.
- **Cell 23:** dropped "written by the DICOM converter". Cell 22 now prints the field's bytes, which show the leading `?` is a literal `?` (byte 63).
- **Version:** the README now says "(v1)" without "the only version". Cell 27 prints the version the EBRAINS Knowledge Graph gives (v1), and cell 0 points to that output. I made the same change for the Dryad "(version 9827, the only one)".
- **Myelin notes:** cell 4 now prints every mention of "T2" in the data descriptor and how often it mentions myelin. The only mentions are the T2*-weighted functional runs, and myelin appears 0 times. The notes cite the paper passages that mention T2-weighted images, which give no acquisition.
- **Macaque notes and finding 1:** the paper says the design was identical to Moerel et al. 2012/2013 and Santoro et al. 2014. These now say the Dryad protocols are from Santoro et al. 2017, so using them for the macaque runs would be an assumption. Cells 25 and 29 now read the same way.
- **Human outcomes:** the Dryad cell, which shows the 401 and 403 errors, is now also tagged `dryad-access`. The 5 human outcomes name it as their notebook output.

**Recorded:** round 2 is under `verifications` in `attempts/erb-2018-01.yaml`. For each claim it gives `agrees: true`, the outcome `blocked`, the verifier's reason in its own words, and my response. No finding is rated `critical`, so the round has no `findings` list; the `reviewed` text notes this. The report raised no new place where the claims file misreads the paper, so `questions/erb-2018.yaml` is unchanged.

**Not done:** the verifier's main open point is still open. I could not check whether the Dryad protocol files (`.prt`) fit the macaque runs, because Dryad again refused the downloads (HTTP 401 and 403) and this run has no Dryad token. Settling it would need a later attempt that can download from Dryad. Nothing is committed or pushed, as instructed.

## End of run

32 turns, 10 minutes, $1.41 at API prices, result: success.
