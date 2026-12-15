# erb-2018 · author-revise-1 · run 49494796410

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/erb-2018 transcripts/erb-2018 questions 2>/dev/null | head -50; wc -l docs/protocol.md transcripts/erb-2018/verifier-1-report.md
```

```
Tue Dec 15 08:24:24 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 64 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/erb-2018/verifier-1-report.md"
}
```

```
1	**A. Outcomes** (34 claims in `erb-2018.yaml`: 28 with_inputs, 5 elsewhere, 1 dataset. No claim is tested in the notebook.)
2	
3	| Claim id | My outcome | Reason |
4	|---|---|---|
5	| fig1a-modulation-model-above-chance | blocked: metadata_insufficient | The runs carry no sound onsets or identities (cell 15: no .prt/.sdm/.mat/.txt/.tsv/.csv/.wav, empty header extensions and `descrip`), and the descriptor names none. The sounds are on Dryad, which returned HTTP 401 (cell 23). I confirmed both myself. |
6	| fig1a-tonotopy-model-above-chance | blocked: metadata_insufficient | Same as above. |
7	| fig1a-modulation-beats-tonotopy | blocked: metadata_insufficient | Same as above. |
8	| fig1b-mirror-symmetric-tonotopy | blocked: metadata_insufficient | CF maps need a per-sound GLM and sound features; same as above. |
9	| fig1b-posterior-low-frequency-area | blocked: metadata_insufficient | Same as above. |
10	| figs4-myelin-a1 | blocked: data_missing | No T1w or T2w image exists: all 187 files are 4-D EPI at 0.75 mm (cell 17). The claims file already says T2w acquisition is undescribed. |
11	| fig2b-temporal-modulation-topography | blocked: metadata_insufficient | Same as fig1a. |
12	| fig2c-spectral-modulation-topography | blocked: metadata_insufficient | Same as fig1a. |
13	| ctm-csm-negative-correlation | blocked: metadata_insufficient | Same as fig1a. |
14	| cf-ctm-positive-correlation | blocked: metadata_insufficient | Same as fig1a. |
15	| cf-csm-negative-correlation | blocked: metadata_insufficient | Same as fig1a. |
16	| maps-homologous-to-human | blocked: metadata_insufficient | It depends on three blocked macaque claims. |
17	| figs6a-macaque-temporal-highpass | blocked: metadata_insufficient | Decoding needs per-sound responses and features; same as fig1a. |
18	| figs6b-human-temporal-peak | blocked: data_missing | Not in the EBRAINS dataset. The human runs are in Dryad np4hs (Exp1_S1a…S5b, cell 23) but need a token. The notebook's label "not_runnable" is not 
[... 49 more lines not kept]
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

**Agent calls Bash**

```bash
ls attempts | grep erb; ls transcripts/erb-2018; cat attempts/erb-2018-01.yaml | head -400; wc -l attempts/erb-2018-01.yaml
```

```
erb-2018-01.yaml
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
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
[... 390 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/erb-2018-01.yaml",
 "offset": 400
}
```

```
400	  output: finding-no-stimulus-protocols
401	- claim: accuracy-follows-stimulus-energy
402	  outcome: blocked
403	  blocked_by: metadata_insufficient
404	  notes: The claim needs each voxel's response to each sound, from a GLM with one predictor per sound
405	    (Methods, Estimation of fMRI Responses to Sounds), and the sounds' spectrotemporal features. The dataset
406	    holds the 187 functional runs of M1 to M3 (53, 77 and 57) and the name of the sequence each run used
407	    (train1 to train6, test1, test2), but no stimulation protocol, so when each sound was played and which
408	    one is unknown (finding 1). The sounds, and the human stimulation protocols the paper says were identical
409	    (Methods, Stimuli and Experimental Procedure), are on Dryad (doi:10.5061/dryad.np4hs), whose downloads
410	    answered HTTP 401 in this run (no Dryad token). No analysis was run. It also needs the anatomy (the
411	    auditory core and belt mask, O4, and the surfaces), which is not in the dataset (finding 2).
412	  notebook: reproduce_erb_2018.ipynb
413	  output: finding-no-stimulus-protocols
414	- claim: figs6a-frequency-trough
415	  outcome: blocked
416	  blocked_by: metadata_insufficient
417	  notes: The claim needs each voxel's response to each sound, from a GLM with one predictor per sound
418	    (Methods, Estimation of fMRI Responses to Sounds), and the sounds' spectrotemporal features. The dataset
419	    holds the 187 functional runs of M1 to M3 (53, 77 and 57) and the name of the sequence each run used
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/erb-2018/entry.yaml entries/erb-2018/README.md; ls questions/erb-2018.yaml 2>&1; cat questions/README.md | head -60; head -80 claims/erb-2018.yaml; grep -n "data:\|where:\|depends_on\|^- id:" claims/erb-2018.yaml | head -150
```

```
schema_version: 1
name: erb-2018
type: reproduction
title: Natural sound encoding in macaque auditory cortex (Erb et al. 2019)
description: Tests the findings of Erb, Armendariz, De Martino, Goebel, Vanduffel and Formisano
  (2019) on EBRAINS dataset 10.25493/1CC5-0BE (v1), which holds the functional MRI runs of three
  macaques listening to 168 natural sounds. The dataset holds no stimulation protocols, so the runs
  cannot be linked to the sounds and no claim could be tested; the notebook checks the files against
  the paper and the data descriptor and shows what is missing.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_erb_2018.ipynb
  title: Data check of the macaque fMRI runs, and why the claims are blocked
  runtime_minutes: 3
helpers:
- monkeyaud.py
related:
- id: ebrains:1CC5-0BE/v1
  relation: uses_data
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,456p claims/erb-2018.yaml; grep -n -i "dryad" docs/archives.md | head -30; env | grep -i -E "dryad|token|ebrains" | sed 's/=.*/=.../'
```

```
n: 10 human hemispheres of 5 subjects
  data: elsewhere
  where: >-
    Human 7 T fMRI of Santoro et al. 2017 (doi:10.1073/pnas.1617622114), reanalyzed with the macaque
    decomposition; the paper names no archive for it.
  expected:
  - quantity: temporal modulation rate of the peak of the human profile
    value: 3.7
    tolerance: 0
    unit: Hz
  - quantity: Wilcoxon z, 2.4 to 5.7 Hz against 32.5 to 77.7 Hz
    value: 4.7
    tolerance: 0.47
  criterion: >-
    As figs6a-macaque-temporal-highpass on the human data (O10, 30 pairs). Reproduced when the peak
    is at 3.7 Hz and the test gives p < 0.001 with low rates higher.
- id: species-rate-interaction-whole-cortex
8:this file (`docs/archives.md, "Dryad"`): that section is now
9:[archives/dryad.md](archives/dryad.md).
52:   Dryad does), give the module a `stage(target, root)` that downloads the
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dryad.md; sed -n 40,70p docs/archives.md; echo "DATASETS=$DATASETS"
```

```
# Dryad

- **Datasets.** A Dryad dataset, named by its DOI's suffix without the
  `dryad.` prefix: `10.5061/dryad.bvq83bkk9` is `DRYAD:bvq83bkk9`, in folders
  `dryad-bvq83bkk9` (Dryad DOIs ignore case). The registry's list,
  `targets/dryad.json`, is built from chosen DOIs by
  `tools/build_dryad_targets.py`, which reads each dataset's metadata, latest
  version and file list from the public API v2; for now it holds three datasets
  outside neuroscience, to test the pipeline on a general-purpose repository.
  The papers are the dataset's related works marked `primary_article` (and
  `preprint`); related works marked `software` are the paper's code, usually on
  Zenodo.
- **Versions.** The DOI always resolves to the latest version, and versions
  have no DOIs of their own. Each version has an id in the API
  (`/api/v2/versions/<id>`), which is `published_version` in the target list
  and pins it; a version's number (`versionNumber`) counts metadata edits as
  well as file changes, so it is not a pin. Record the version id under
  `dataset: version` and the DOI under `dataset: doi`, and give in the notebook
  header the digest of each file read that the file list gives: its SHA-256,
  or for an older file that Dryad lists with an MD5 only, its MD5.
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad /tmp/ 2>&1 | head; curl -s -o /dev/null -w "%{http_code}\n" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.np4hs"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/erb-2018; python - <<'EOF'
import json
nb=json.load(open('reproduce_erb_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"--- cell {i} [{c['cell_type']}] tags={c.get('metadata',{}).get('tags')}")
    print(''.join(c['source']))
EOF
```

```
--- cell 0 [markdown] tags=None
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
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/erb-2018/monkeyaud.py; ls executed/erb-2018/
```

```
"""Loading for EBRAINS dataset 10.25493/1CC5-0BE (v1), the macaque fMRI of Erb et al. (2019).

Erb, Armendariz, De Martino, Goebel, Vanduffel & Formisano (2019), "Homology and Specificity of
Natural Sound-Encoding in Human and Monkey Auditory Cortex", Cerebral Cortex 29(9), 3636-3650,
doi:10.1093/cercor/bhy243.

The dataset (Knowledge Graph id 889aefd8-70ca-4f12-a6c1-fe844bbab084, version v1, the only one)
holds a data descriptor (PDF) and one zip per monkey (m1.zip, m2.zip, m3.zip), each holding
uncompressed NIfTI-1 files of functional runs, named
`mX_<YYMMDD>_run<NN>_<sequence>_<volumes>_d<series>.nii`. The `.file-segments/` objects the data
proxy also lists are the object store's segments of the same three zips. Every file is streamed
from the EBRAINS data proxy with fsspec and read in memory; nothing is written to disk. A zip
member is read from its start, so reading a header or the first volume costs only the first
megabytes of the member.

Nothing here takes a method parameter from the paper: no claim could be tested on this dataset
(the files hold no stimulus timing or sound identities), so the module only lists, parses and
reads the files for the data checks. The name parsing follows the data descriptor ("YYYY
describes the run sequence used in each acquisition"); reading the number after the sequence as
the run's volume count is checked against each header.
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; grep -n "blocked_by" -A12 schemas/attempt*.json | head -40; grep -n '"verifications"' -A80 schemas/attempt*.json | head -120
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
261:          "blocked_by": {
262-            "description": "Required when outcome is blocked.",
263-            "enum": [
264-              "data_missing",
265-              "metadata_insufficient",
266-              "methods_underspecified",
267-              "data_unreadable",
268-              "dataset_missing",
269-              "too_large",
270-              "not_runnable",
271-              "other"
272-            ]
273-          },
--
334:              "blocked_by": {
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; grep -l "verifications:" *.yaml | head -3; grep -B3 -A8 "agrees: false" *.yaml | grep -i -B4 -A6 "blocked_by\|reason for\|data_missing" | head -60
```

```
adams-2017-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml:    agrees: false
alonso-2020-01.yaml-    outcome: not_reproduced
alonso-2020-01.yaml-    reason: 'Not reproduced (provisional). Ramps cell 9: on the reading that was run, 22 of 38 models are similar,
alonso-2020-01.yaml-      against 34+-3; it is 28 even at a 20% bound. The notebook calls this blocked (too_large), but the reason is
alonso-2020-01.yaml-      compute time, not data size, and "too_large" is not a valid blocked reason for a run of about one hour. The
alonso-2020-01.yaml-      alternative 60-minute 10-25 C ramp was not run, and that is the ramp the paper cites for this sentence (Fig.
alonso-2020-01.yaml-      1-S2E), so the reading left out may be the one the paper used.'
alonso-2020-01.yaml-    response: 'Kept blocked (too_large); the disagreement is recorded. The criterion is met when either reading
alonso-2020-01.yaml-      is within tolerance, so the first reading''s 22 cannot decide the outcome while the second is untested. The
--
alonso-2020-01.yaml-    reason: 'Cell 50: FGFKQS PD fires 1005 spikes; still 336 at 0 mV, cell 71. The assumption is stated and reasonable.'
--
alonso-2020-01.yaml-    reason: 'Reproduced is ruled out, because B7SD0L, J9U8SQ and SJR46Y share a pattern (cell 53). Partial is not
alonso-2020-01.yaml-      ruled out: it needs six distinct patterns among eight and every model crashing. The 7 models present give
alonso-2020-01.yaml-      5 patterns, so the missing Q8FBN1 could supply the sixth, and the notes themselves say "at most six could
alonso-2020-01.yaml-      be". fig7 is in the same position (partial possible only through the missing models) and is marked blocked.
alonso-2020-01.yaml-      For consistency fig6s1 should be blocked (data_missing), or both records should say that the outcome can be
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper; grep -n -i "dryad\|santoro et al. 2017\|Santoro, \|9BGG\|ebrains\|available at" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 170,190p paper/10.1093-cercor-bhy243.txt; cat questions/asari-2009.yaml | head -30; git log --oneline -3 -- questions | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -rn "questions" tools/entry.py | head; grep -rln "questions/" tools tests | head
```

```
tools/submission.py
tools/migrate_paper_first.py
tools/blind.sh
tools/runner/chain.sh
tools/runner/cutover_paper_first.py
tools/intake.py
tools/__pycache__/paper_records.cpython-313.pyc
tools/__pycache__/datasets.cpython-313.pyc
tools/datasets.py
tools/paper_records.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -o doi.html -w "%{http_code} %{url_effective}\n" https://doi.org/10.25493/9BGG-8QU; curl -sL -o doi2.html -w "%{http_code} %{url_effective}\n" https://doi.org/10.25493/1CC5-0BE
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for id in 555f6a0e-e524-4a27-8c12-e1b92107efae; do curl -s -w "\n%{http_code}\n" "https://data-proxy.ebrains.eu/api/v1/public/datasets/$id?limit=5" | head -c 600; echo; curl -s -w "\n%{http_code}\n" "https://data-proxy.ebrains.eu/api/v1/datasets/$id?limit=5" | head -c 400; echo; curl -s -w "\n%{http_code}\n" "https://search.kg.ebrains.eu/api/groups/public/repositories/$id/files" | head -c 400; echo; curl -s -w "\n%{http_code}\n" "https://search.kg.ebrains.eu/api/groups/public/documents/$id" | head -c 3000; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://search.kg.ebrains.eu/api/groups/public/documents/555f6a0e-e524-4a27-8c12-e1b92107efae" | python -c "
import json,sys; d=json.load(sys.stdin); f=d['fields']
for k,v in f.items(): print(k, '=>', json.dumps(v)[:400])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/erb-2018 && date -u && timeout 600 python - <<'EOF'
import time, numpy as np, monkeyaud as ma
from scipy import ndimage
z = ma.zip_members("m1")
mem = sorted(z[z.member.str.contains("test1")].member)[0]
t0=time.time(); d = ma.load_run("m1", mem); print(mem, d.shape, time.time()-t0)
d = d.astype(np.float32)
mask = d.mean(3) > np.percentile(d.mean(3), 80)
com = np.array([ndimage.center_of_mass(d[..., t] * mask) for t in range(d.shape[3])])
step = np.linalg.norm(np.diff(com, axis=0), axis=1) * 0.75
print("COM range vox per axis", np.ptp(com, 0), "max step mm", step.max(), "median step mm", np.median(step), "steps>0.1mm", (step>0.1).sum())
EOF
```

```
Exit code 1
Tue Dec 15 08:25:50 UTC 2026
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  grep -n "venv\|\.env" tools/entry.py | head -20; ls -a entries/erb-2018 executed/erb-2018; cat entries/erb-2018/requirements.in
```

```
478:    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
entries/erb-2018:
.
..
.claude
README.md
entry.yaml
monkeyaud.py
reproduce_erb_2018.ipynb
requirements.in
requirements.lock.txt

executed/erb-2018:
.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/erb-2018 && timeout 600 ../../executed/erb-2018/.venv/bin/python - <<'EOF'
import time, numpy as np, monkeyaud as ma
for m in ma.MONKEYS:
    z = ma.zip_members(m)
    mem = sorted(z[z.member.str.contains("test1")].member)[0]
    t0=time.time(); d = ma.load_run(m, mem)
    w = d.mean(3); mask = w > np.percentile(w, 80)
    idx = np.argwhere(mask)
    vals = d[mask].astype(np.float64)          # voxels x time
    com = (idx.T.astype(np.float64) @ vals) / vals.sum(0)   # 3 x time, voxels
    com = com.T * 0.75
    step = np.linalg.norm(np.diff(com, axis=0), axis=1)
    print(m, mem, f"{time.time()-t0:.0f}s", "COM range mm", np.round(np.ptp(com, 0),3), "max step", step.max().round(3), "median", np.median(step).round(4), "steps>0.05", (step>0.05).sum())
    del d
EOF
```

```
m1 m1/m1_140228_run06_test1_233_d013.nii 13s COM range mm [0.127 0.345 0.138] max step 0.19 median 0.0201 steps>0.05 12
m2 m2/m2_140218_run07_test1_233_d023.nii 12s COM range mm [0.185 0.399 0.361] max step 0.441 median 0.0294 steps>0.05 66
m3 m3/m3_150420_run08_test1_233_d024.nii 13s COM range mm [0.121 0.395 0.131] max step 0.409 median 0.0346 steps>0.05 53
```

**Agent calls Bash**

```bash
cd entries/erb-2018 && python3 - <<'EOF'
p='monkeyaud.py'; s=open(p).read()
s=s.replace('NAME = re.compile(r"(m\\d)/m\\d_(\\d{6})', 'NAME = re.compile(r"(m\\d)/\\1_(\\d{6})')
s=s.replace('''def parse_name(member: str) -> dict | None:
''','''def parse_name(member: str) -> dict | None:
    """The fields of a run's name, or None when it does not match (the monkey in the file name
    must be the zip folder's)."""
''')
open(p,'w').write(s)
EOF
grep -n "NAME = \|def parse_name" -A2 monkeyaud.py; ../../executed/erb-2018/.venv/bin/python -c "
import monkeyaud as ma
print(ma.parse_name('m2/m3_140218_run07_test1_233_d023.nii'), ma.parse_name('m2/m2_140218_run07_test1_233_d023.nii'))"
```

```
/bin/bash: line 1: cd: entries/erb-2018: No such file or directory
44:NAME = re.compile(r"(m\d)/m\d_(\d{6})_run(\d+)_(train\d|test\d)_(\d+)_d(\d+)\.nii$")
45-
46-
--
67:def parse_name(member: str) -> dict | None:
68-    m = NAME.search(member)
69-    if not m:
{'monkey': 'm2', 'date': '140218', 'run': 7, 'sequence': 'test1', 'volumes_in_name': 233, 'series': 23} {'monkey': 'm2', 'date': '140218', 'run': 7, 'sequence': 'test1', 'volumes_in_name': 233, 'series': 23}
```

**Agent**

Cwd is already the entry; rerunning the edit there.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='monkeyaud.py'; s=open(p).read()
a='NAME = re.compile(r"(m\\d)/m\\d_(\\d{6})'
assert a in s
s=s.replace(a, 'NAME = re.compile(r"(m\\d)/\\1_(\\d{6})')
s=s.replace('''def parse_name(member: str) -> dict | None:
''','''def parse_name(member: str) -> dict | None:
    """The fields of a run's name, or None when it does not match. The monkey in the file name
    must be the zip folder's."""
''')
open(p,'w').write(s)
EOF
../../executed/erb-2018/.venv/bin/python -c "
import monkeyaud as ma
print(ma.parse_name('m2/m3_140218_run07_test1_233_d023.nii'), ma.parse_name('m2/m2_140218_run07_test1_233_d023.nii'))"
```

```
None {'monkey': 'm2', 'date': '140218', 'run': 7, 'sequence': 'test1', 'volumes_in_name': 233, 'series': 23}
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
p='reproduce_erb_2018.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source']=s.splitlines(keepends=True)
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}
def code(s, tags=None): 
    c={"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":s.splitlines(keepends=True)}
    if tags: c["metadata"]["tags"]=tags
    return c

# cell 0
s=src(0)
s=s.replace("| elsewhere | blocked: not_runnable |", "| elsewhere | blocked: other |")
old="""(Dryad downloads need an API token). So no claim can be tested here. The notebook checks the
files against the paper and the data descriptor, and shows each problem found."""
new="""(Dryad downloads need an API token). So no claim can be tested here. The claims on macaque data
are blocked by what the dataset lacks; whether the Dryad protocols would make them testable could
not be checked. The human claims are blocked because their data, public on Dryad, could not be
downloaded in this run (`other`). A second EBRAINS dataset of the same project and paper,
10.25493/9BGG-8QU, is controlled access and could not be read either. The notebook checks the
files against the paper and the data descriptor, and shows each problem found."""
assert old in s; s=s.replace(old,new); setsrc(0,s)

# cell 13: add centre-of-mass trace
s=src(13)
old="""    g = d.reshape(-1, d.shape[3]).mean(0)
"""
new="""    g = d.reshape(-1, d.shape[3]).mean(0)
    # centre of mass of the brightest 20% of voxels in each volume, in mm (0.75 mm voxels)
    w = d[bright].astype(np.float64)
    com = (np.argwhere(bright).T @ w / w.sum(0)).T * 0.75
    step = np.linalg.norm(np.diff(com, axis=0), axis=1)
"""
assert old in s; s=s.replace(old,new)
old="""          f"global mean {g.min():.1f} to {g.max():.1f}, read in {time.time() - t0:.0f} s")
"""
new="""          f"global mean {g.min():.1f} to {g.max():.1f}, read in {time.time() - t0:.0f} s")
    print(f"    centre of mass: range over the run {np.round(np.ptp(com, 0), 3)} mm (x, y, z); "
          f"volume-to-volume shift median {np.median(step):.3f} mm, largest {step.max():.3f} mm, "
          f"{int((step > 0.05).sum())} of {len(step)} shifts above 0.05 mm")
"""
assert old in s; s=s.replace(old,new); setsrc(13,s)

s=src(14)
old="""The values are unscaled 16-bit integers (`scl_slope` 1) with a different scanner affine per run in
M1 and M2, which is consistent with unprocessed scanner data; the files do not say whether the
paper's preprocessing (slice-time and motion correction, high-pass filtering, Methods,
Preprocessing) was applied, and the descriptor does not either."""
new="""The values are unscaled 16-bit integers (`scl_slope` 1) with a different scanner affine per run in
M1 and M2, which is consistent with unprocessed scanner data. The centre of mass of the bright
voxels moves by up to 0.2 to 0.4 mm along y over one run and by up to 0.19 to 0.44 mm between
consecutive volumes (numbers above), which is consistent with head motion left in the data, as
before motion correction; intensity changes also move a centre of mass, so this does not show it.
The files do not say whether the paper's preprocessing (slice-time and motion correction,
high-pass filtering, Methods, Preprocessing) was applied, and the descriptor does not either."""
assert old in s; s=s.replace(old,new); setsrc(14,s)

# after cell 19: interpretation
interp=md("""Neither M1's nor M2's deposit is the set the paper reports. M1 has 53 runs, 7 fewer than the 60
the paper reports; M2 has 77, neither the 80 collected nor the 60 analysed. So the deposit cannot
be read as "the runs as deposited" are the analysed runs (reading O3(a) of the claims file). An
attempt with the stimulation protocols would have to apply a movement criterion the paper does
not give (O3(b)) and, in M2, drop runs to reach 60 from 77, not the paper's 20 lowest of 80, so
the paper's selection cannot be repeated from these files.""")

# cell 23: also the website route
s=src(23)
old="""except urllib.error.HTTPError as e:
    print(f"download of DesignProtocolsStimuli_Experiment1.zip without a token: HTTP {e.code}")"""
new="""except urllib.error.HTTPError as e:
    print(f"download of DesignProtocolsStimuli_Experiment1.zip without a token: HTTP {e.code}")
try:
    urllib.request.urlopen("https://datadryad.org/downloads/file_stream/41978")
    print("website download of DesignProtocolsStimuli_Experiment1.zip: allowed")
except urllib.error.HTTPError as e:
    print(f"website download of DesignProtocolsStimuli_Experiment1.zip: HTTP {e.code}")"""
assert old in s; s=s.replace(old,new); setsrc(23,s)

s=src(24)
old="""A download needs
a Dryad API token, which this run does not have; the registry stages Dryad files only for Dryad
targets (docs/archives/dryad.md). Even with them,"""
new="""A download needs
a Dryad API token, which this run does not have (the API answers 401 and the website route 403,
above); the registry stages Dryad files only for Dryad targets (docs/archives/dryad.md). So the
claims on macaque data, which need the sounds, are blocked here by this run's access to Dryad
as well as by what the EBRAINS dataset lacks. Whether the Experiment 1 protocols fit the macaque
runs could not be checked: their per-run volume counts and train/test names would have to be set
beside the per-sequence lengths printed above (243, 223, 232, 245, 235, 238 for train1 to train6,
233 and 233 for test1 and test2), and a GLM of all sounds against baseline on one run per
sequence would confirm the onsets. Even with them,"""
assert old in s, s; s=s.replace(old,new); setsrc(24,s)

sib_md=md("""## A second EBRAINS dataset of the paper

The Knowledge Graph project of this dataset (`ea17adb8-5982-4f06-b0eb-ef23c06738b1`) has a second
dataset, 10.25493/9BGG-8QU, "Comparative analyses of Natural Sound-Encoding in Human and Monkey
Auditory Cortex", described as the cross-species comparison of Erb et al. (2019). Its public
metadata are read here, and its file list is requested from the data proxy.""")
sib=code('''SIBLING = "555f6a0e-e524-4a27-8c12-e1b92107efae"   # KG id that doi:10.25493/9BGG-8QU resolves to
doc = get_json(f"https://search.kg.ebrains.eu/api/groups/public/documents/{SIBLING}")
f = doc["fields"]
print(doc["title"], "| DOI", f["doi"]["value"], "| released", f["releasedAt"]["value"])
print("project:", [p["value"] for p in f["projects"]], "| accessibility:", f["accessibility"]["value"])
print("description:", " ".join(f["description"]["value"].split())[:420])
print("techniques:", [t["value"] for t in f["technique"]])
try:
    urllib.request.urlopen(f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{SIBLING}?limit=5")
    print("file list from the data proxy: allowed")
except urllib.error.HTTPError as e:
    print(f"file list from the data proxy: HTTP {e.code}", e.read().decode()[:160])''', ["sanity"])
sib_after=md("""The second dataset is the paper's own deposit (its description names Erb et al., 2019, the
macaques at 3 T and the humans at 7 T), but it is controlled access: its file list needs an
EBRAINS account and a granted request. What it holds (protocols, anatomy, masks, ROIs or the
human data) could not be seen, so whether the claims blocked here could be tested with it is open.""")

new_cells = C[:20] + [interp] + C[20:25] + [sib_md, sib, sib_after] + C[25:]
nb['cells']=new_cells
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
EOF
python3 -c "
import json; nb=json.load(open('reproduce_erb_2018.ipynb'))
for i,c in enumerate(nb['cells']): print(i, c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:60].replace(chr(10),' '))"; git diff --stat
```

```
0 markdown None # Reproducing Erb et al. (2019) from EBRAINS dataset 10.2549
1 code None import json import resource import time import urllib.error 
2 markdown None ## Data check  ### The archive's file list and the data desc
3 code ['sanity'] objects = ma.list_objects() print(f"{len(objects)} objects, 
4 code ['sanity'] descriptor = ma.read_descriptor_text() for key in ["TR) = 26
5 markdown None The data descriptor gives the same acquisition as the paper 
6 code ['sanity'] members = pd.concat([ma.zip_members(m) for m in ma.MONKEYS],
7 markdown None ### Every run's header and first volume  The NIfTI header (3
8 code ['sanity'] t0 = time.time() with ThreadPoolExecutor(3) as ex:     runs 
9 code ['sanity'] print("Runs per monkey and day:") print(hdr.groupby(["monkey
10 markdown None Checks of the description against the values:  - TR 2.6 s, 3
11 code ['sanity'] print("Runs sharing a CRC-32:", int(hdr.crc32.duplicated(kee
12 markdown None No run is deposited twice: no two runs share a CRC-32 or a f
13 code ['sanity'] for m in ma.MONKEYS:     member = sorted(hdr[(hdr.monkey == 
14 markdown None The values are unscaled 16-bit integers (`scl_slope` 1) with
15 code ['finding-no-stimulus-protocols'] print("File types in the dataset:", sorted(set(members.ext))
16 markdown None ### No anatomy, mask or ROI
17 code ['finding-no-anatomy'] four_d = hdr.dim.str[3] > 1 print(f"{int(four_d.sum())} of {
18 markdown None ### Run counts and days differ from the paper
19 code ['finding-run-counts'] paper_runs = {"m1": 60, "m2": 80, "m3": 57}     # Methods, S
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json; nb=json.load(open('../../executed/erb-2018/reproduce_erb_2018.ipynb'))
for i in (9,13,19):
  for o in nb['cells'][i]['outputs']: print(''.join(o.get('text','')))"
```

```
Runs per monkey and day:
monkey  date  
m1      140228    15
        140303    11
        140307    14
        140310    13
m2      140218    25
        140219    18
        140220    16
        140221    18
m3      150420    17
        150421    21
        150423    19

Runs per monkey and sequence (with the volumes of that sequence):
sequence  test1  test2  train1  train2  train3  train4  train5  train6
monkey                                                                
m1            6      6       6       7       7       7       7       7
m2            9      9      11      10       8      10      10      10
m3            7      7       8       7       7       7       7       7
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
p='reproduce_erb_2018.ipynb'; nb=json.load(open(p)); C=nb['cells']
s=''.join(C[29]['source'])
reps=[("| Human-only results (Santoro et al. 2017 data, on Dryad) | 5 | blocked: not_runnable |",
       "| Human-only results (Santoro et al. 2017 data, on Dryad) | 5 | blocked: other (no access to Dryad in this run) |"),
("""The
human data are public on Dryad but could not be read in this run.""",
"""The
human data are public on Dryad but could not be read in this run. The sounds and the human
protocols are on Dryad too, so the macaque claims are also blocked by this run's access to Dryad;
whether the Dryad protocols fit the macaque runs was not checked. The paper's second EBRAINS
dataset, 10.25493/9BGG-8QU, is controlled access, and what it holds could not be seen."""),
("""(`finding-run-counts`).""","""(`finding-run-counts`). The deposit is neither the collected nor the analysed set, so the
  paper's run selection cannot be repeated from these files."""),
]
for a,b in reps:
    assert a in s, a; s=s.replace(a,b)
C[29]['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
EOF
git diff reproduce_erb_2018.ipynb | head -30; date -u
```

```
diff --git a/entries/erb-2018/reproduce_erb_2018.ipynb b/entries/erb-2018/reproduce_erb_2018.ipynb
index 38192f64..98fe52a8 100644
--- a/entries/erb-2018/reproduce_erb_2018.ipynb
+++ b/entries/erb-2018/reproduce_erb_2018.ipynb
@@ -27,7 +27,11 @@
     "runs only: no stimulation protocol (onsets, sound identities), no anatomy, no mask or ROI. The\n",
     "sounds and the human stimulation protocols are deposited on Dryad\n",
     "([doi:10.5061/dryad.np4hs](https://doi.org/10.5061/dryad.np4hs)), which this run cannot read\n",
-    "(Dryad downloads need an API token). So no claim can be tested here. The notebook checks the\n",
+    "(Dryad downloads need an API token). So no claim can be tested here. The claims on macaque data\n",
+    "are blocked by what the dataset lacks; whether the Dryad protocols would make them testable could\n",
+    "not be checked. The human claims are blocked because their data, public on Dryad, could not be\n",
+    "downloaded in this run (`other`). A second EBRAINS dataset of the same project and paper,\n",
+    "10.25493/9BGG-8QU, is controlled access and could not be read either. The notebook checks the\n",
     "files against the paper and the data descriptor, and shows each problem found.\n",
     "\n",
     "| Claim | Data | Outcome |\n",
@@ -45,25 +49,25 @@
     "| cf-csm-negative-correlation | with_inputs | blocked: metadata_insufficient |\n",
     "| maps-homologous-to-human | with_inputs | blocked: metadata_insufficient |\n",
[... 11 more lines not kept]
```

**Agent**

Now run the entry.

**Agent calls Bash**

```bash
cd  && time python tools/entry.py all entries/erb-2018 2>&1 | tail -20
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-erb-2018 in executed/erb-2018/.venv/share/jupyter/kernels/registry-erb-2018
0 error(s)
pass  reproduce_erb_2018.ipynb  (133 s)

real	2m21.220s
user	0m19.874s
sys	0m2.982s
```

**Agent calls Bash**

```bash
python3 -c "
import json; nb=json.load(open('entries/erb-2018/reproduce_erb_2018.ipynb')); print(nb.get('nbformat'), nb.get('nbformat_minor'), [c.get('id') for c in nb['cells']][:5])
nb=json.load(open('executed/erb-2018/reproduce_erb_2018.ipynb'))
for i in (13,24,27,30):
  for o in nb['cells'][i]['outputs']: print(''.join(o.get('text',''))[-2500:])"
```

```
4 5 ['71258c22', 'b4f6ea2d', '0546f57c', 'aa05dbbd', '066feb18']
m1/m1_140228_run06_test1_233_d013.nii: shape (106, 96, 33, 233) int16, values 0 to 4095, median tSNR in the brightest 20% of voxels 12.5, global mean 279.7 to 299.9, read in 14 s
    centre of mass: range over the run [0.127 0.345 0.138] mm (x, y, z); volume-to-volume shift median 0.020 mm, largest 0.190 mm, 12 of 232 shifts above 0.05 mm

m2/m2_140218_run07_test1_233_d023.nii: shape (106, 96, 33, 233) int16, values 0 to 4095, median tSNR in the brightest 20% of voxels 11.4, global mean 317.2 to 327.8, read in 14 s
    centre of mass: range over the run [0.185 0.399 0.361] mm (x, y, z); volume-to-volume shift median 0.029 mm, largest 0.441 mm, 66 of 232 shifts above 0.05 mm

m3/m3_150420_run08_test1_233_d024.nii: shape (106, 106, 33, 233) int16, values 0 to 3671, median tSNR in the brightest 20% of voxels 12.2, global mean 220.7 to 226.5, read in 13 s
    centre of mass: range over the run [0.121 0.395 0.131] mm (x, y, z); volume-to-volume shift median 0.035 mm, largest 0.409 mm, 53 of 232 shifts above 0.05 mm
peak memory 1.22 GB

Data from: Reconstructing the spectrotemporal modulations of real-life sounds from fMRI response patterns | related: ['https://doi.org/10.1073/pnas.1617622114'] | version /api/v2/versions/9827

s
                            Exp2_S3_Session1a.zip  964.2 This data file contains functional MRI data of subject 3 in Experiment 2. Specifically, the data file contains
                            Exp2_S3_Session1b.zip  577.7 This data file contains functional MRI data of subject 3 in Experiment 2. Specifically, the data file contains
                            Exp2_S3_Session2a.zip  725.6 This data file contains functional MRI data of subject 3 in Experiment 2. Specifically, the data file contains
                            Exp2_S3_Session2b.zip  805.6 This data file contains functional MRI data of subject 3 in Experiment 2. Specifically, the data file contains
                    
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://search.kg.ebrains.eu/api/groups/public/documents/889aefd8-70ca-4f12-a6c1-fe844bbab084" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['fields'].get('projects'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/erb-2018 && python3 - <<'EOF'
import json, uuid
p='reproduce_erb_2018.ipynb'; nb=json.load(open(p)); C=nb['cells']
for c in C:
    if 'id' not in c: c['id']=uuid.uuid4().hex[:8]
s=''.join(C[27]['source'])
old='''f = doc["fields"]
'''
new='''f = doc["fields"]
ours = get_json(f"https://search.kg.ebrains.eu/api/groups/public/documents/{ma.KG_ID}")["fields"]
print("project of 10.25493/1CC5-0BE:", [(p["reference"], p["value"]) for p in ours["projects"]])
print("project of 10.25493/9BGG-8QU:", [(p["reference"], p["value"]) for p in f["projects"]])
'''
assert old in s; s=s.replace(old,new)
s=s.replace('''print("project:", [p["value"] for p in f["projects"]], "| accessibility:", f["accessibility"]["value"])''','''print("accessibility:", f["accessibility"]["value"])''')
C[27]['source']=s.splitlines(keepends=True)
s=''.join(C[14]['source'])
old="moves by up to 0.2 to 0.4 mm along y over one run"
assert old in s; s=s.replace(old,"moves by 0.35 to 0.40 mm along y over one run")
C[14]['source']=s.splitlines(keepends=True)
s=''.join(C[26]['source'])
old="""The Knowledge Graph project of this dataset (`ea17adb8-5982-4f06-b0eb-ef23c06738b1`) has a second
dataset,"""
assert old in s
s=s.replace(old,"""The Knowledge Graph project of this dataset (`ea17adb8-5982-4f06-b0eb-ef23c06738b1`, named
after the paper) has a second dataset,""")
C[26]['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
EOF
cd ../.. && python tools/entry.py all entries/erb-2018 2>&1 | tail -3 && python3 -c "
import json; nb=json.load(open('executed/erb-2018/reproduce_erb_2018.ipynb'))
for o in nb['cells'][27]['outputs']: print(''.join(o.get('text',''))[:600])"
```

```
Installed kernelspec registry-erb-2018 in executed/erb-2018/.venv/share/jupyter/kernels/registry-erb-2018
0 error(s)
pass  reproduce_erb_2018.ipynb  (183 s)
project of 10.25493/1CC5-0BE: [('ea17adb8-5982-4f06-b0eb-ef23c06738b1', 'Homology and Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex')]
project of 10.25493/9BGG-8QU: [('ea17adb8-5982-4f06-b0eb-ef23c06738b1', 'Homology and Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex')]
Comparative analyses of Natural Sound-Encoding in Human and Monkey Auditory Cortex (v1) | DOI 10.25493/9BGG-8QU | released 2019-10-11
accessibility: controlled access
description: Goal: Cross-species comparison of natural sound processing in Human and Monkey Auditory Cortex
file list from the data proxy: HTTP 401 {"status_code":401,"detail":"You need to be authenticated to access controlled datasets","can_request_access":false}
```

**Agent calls Bash**

```bash
grep -n '"missing_datasets"' -A40 schemas/attempt.schema.json | head -50
```

```
88:    "missing_datasets": {
89-      "description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.",
90-      "type": "array",
91-      "items": {
92-        "type": "object",
93-        "additionalProperties": false,
94-        "required": [
95-          "why"
96-        ],
97-        "properties": {
98-          "archive": {
99-            "type": "string"
100-          },
101-          "id": {
102-            "type": "string"
103-          },
104-          "name": {
105-            "type": "string"
106-          },
107-          "why": {
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "import ruamel.yaml; print('ruamel ok')"; python3 -c "import yaml; print(yaml.__version__)"; grep -n "^[a-z_]*:" attempts/erb-2018-01.yaml
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ruamel.yaml; print('ruamel ok')
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'ruamel'
6.0.5
1:schema_version: 3
2:id: erb-2018-01
3:datasets:
9:missing_datasets:
17:paper: doi:10.1093/cercor/bhy243
18:date: '2026-12-15'
19:entry: erb-2018
20:provenance:
31:inputs:
36:outcomes:
479:findings:
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'EOF'
import yaml
p='attempts/erb-2018-01.yaml'
r=yaml.safe_load(open(p))
HUMAN={'figs6b-human-temporal-peak','fig3b-human-roi-low-frequency-temporal','fig3-high-frequency-highpass-human','figs8a-human-spectral-lowpass','figs8b-human-frequency-profile'}
human_notes=("The claim rests on the human 7 T data of Santoro et al. 2017, which the claims file lists as "
 "elsewhere with no archive named in the paper. They are public on Dryad (doi:10.5061/dryad.np4hs, version 9827, "
 "files Exp1_S1a to Exp1_S5b, with the design protocols and stimuli), the deposit the paper cites for its stimuli "
 "(Methods, Stimuli and Experimental Procedure); a question to a reader asks whether the claims file should name it "
 "(questions/erb-2018.yaml). Dryad downloads need an API token, and the registry stages Dryad files only for Dryad "
 "targets; the notebook shows the file list and the answers to a download, HTTP 401 from the API and 403 from the "
 "website. Blocked as other, for lack of access to Dryad in this run: the data are public, so not data_missing, "
 "which the protocol does not allow for a claim on data elsewhere, and no fetch was shown not to fit the time "
 "limit, so not not_runnable. The paper's second EBRAINS dataset, 10.25493/9BGG-8QU, may hold the human data but "
 "is controlled access. The reanalysis would also need BrainVoyager-style preprocessing and the anatomical ROIs "
 "HG, PT and PP of each subject. Not run.")
extra=(" Whether the Dryad Experiment 1 protocols (.prt) fit the macaque runs was not checked, as they could not be "
 "downloaded; each macaque sequence has one length in all three monkeys (243, 223, 232, 245, 235, 238 volumes for "
 "train1 to train6, 233 for test1 and test2), which a fixed protocol per sequence would give. The paper's second "
 "EBRAINS dataset, 10.25493/9BGG-8QU, is controlled access, so whether it holds the protocols or the anatomy is "
 "not known.")
for o in r['outcomes']:
    if o['claim'] in HUMAN:
        o['blocked_by']='other'; o['notes']=human_notes
    elif o['blocked_by']=='metadata_insufficient':
        o['notes']=o['notes']+extra
r['missing_datasets'].append({'archive':'ebrains','id':'9BGG-8QU',
 'name':'Comparative analyses of Natural Sound-Encoding in Human and Monkey Auditory Cortex (v1)',
 'why':("The paper's second deposit on EBRAINS (same Knowledge Graph project, its description names Erb et al., "
  "2019, the macaques and the humans). It is controlled access, so its file list could not be read; what it holds "
  "(protocols, anatomy, masks, ROIs or the human data) is not known, and no claim is blocked on it alone.")})
f=r['findings']
f[0]['statement']+=(" The paper's second EBRAINS dataset (10.25493/9BGG-8QU), which might hold them, is "
 "controlled access.")
f[2]['statement']+=(" The deposit is thus neither the collected nor the analysed set: the runs as deposited cannot "
 "stand for the analysed ones, and the paper's selection of 60 runs in M2 cannot be repeated from 77.")
open(p,'w').write(yaml.safe_dump(r, sort_keys=False, width=105, allow_unicode=True))
EOF
python3 $TMPDIR/rec.py && git diff --stat attempts/
```

```
attempts/erb-2018-01.yaml | 768 +++++++++++++++++++++++++++-------------------
 1 file changed, 454 insertions(+), 314 deletions(-)
```

**Agent calls Bash**

```bash
grep -n -A6 "^verifications:" attempts/barzo-2025-02.yaml attempts/asari-2009-02.yaml | head -20
```

```
attempts/barzo-2025-02.yaml:561:verifications:
attempts/barzo-2025-02.yaml-562-- date: '2026-12-14'
attempts/barzo-2025-02.yaml-563-  kind: agent
attempts/barzo-2025-02.yaml-564-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
attempts/barzo-2025-02.yaml-565-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
attempts/barzo-2025-02.yaml-566-    and the claims file, with the paper's full text. The verifier checked the DANDI API for the blocked claims
attempts/barzo-2025-02.yaml-567-    and tested cell_features on a synthetic trace. It had no attempt record. Its report is
--
attempts/asari-2009-02.yaml:627:verifications:
attempts/asari-2009-02.yaml-628-- date: '2026-11-15'
attempts/asari-2009-02.yaml-629-  kind: agent
attempts/asari-2009-02.yaml-630-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
attempts/asari-2009-02.yaml-631-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
attempts/asari-2009-02.yaml-632-    module and the claims file, with the paper's full text. The verifier tested fit_exponentials,
attempts/asari-2009-02.yaml-633-    choose_n_exp, running_mean_0_2t, psth_sd and frac_power on synthetic inputs and read the archive's
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'EOF'
import yaml
p='attempts/erb-2018-01.yaml'
r=yaml.safe_load(open(p))
HUMAN={'figs6b-human-temporal-peak','fig3b-human-roi-low-frequency-temporal','fig3-high-frequency-highpass-human','figs8a-human-spectral-lowpass','figs8b-human-frequency-profile'}
V = {  # verifier's reasons, from its table
 'fig1a-modulation-model-above-chance': "Blocked (metadata_insufficient). The runs carry no sound onsets or identities (cell 15: no .prt/.sdm/.mat/.txt/.tsv/.csv/.wav, empty header extensions and descrip), and the descriptor names none. The sounds are on Dryad, which returned HTTP 401 (cell 23). Confirmed by the verifier.",
 'fig1b-mirror-symmetric-tonotopy': "Blocked (metadata_insufficient). CF maps need a per-sound GLM and sound features; same as fig1a.",
 'figs4-myelin-a1': "Blocked (data_missing). No T1w or T2w image exists: all 187 files are 4-D EPI at 0.75 mm (cell 17). The claims file already says T2w acquisition is undescribed.",
 'maps-homologous-to-human': "Blocked (metadata_insufficient). It depends on three blocked macaque claims.",
 'figs6a-macaque-temporal-highpass': "Blocked (metadata_insufficient). Decoding needs per-sound responses and features; same as fig1a.",
 'species-rate-interaction-whole-cortex': "Blocked (metadata_insufficient). It needs both the macaque and the human results.",
 'fig3a-macaque-roi-low-frequency-temporal': "Blocked (metadata_insufficient). Same as fig1a. There are also no ROIs and no anatomy.",
 'fig3-macaque-human-temporal-profiles-anticorrelated': "Blocked (metadata_insufficient). It depends on fig3a and fig3b.",
 'fig3-high-frequency-profiles-correlated': "Blocked (metadata_insufficient). It depends on the two claims above.",
 'accuracy-follows-stimulus-energy': "Blocked (metadata_insufficient). It needs the stimulus .wav files (Dryad, 401) and the decoding results.",
}
same = {
 'fig1a-tonotopy-model-above-chance':'fig1a-modulation-model-above-chance','fig1a-modulation-beats-tonotopy':'fig1a-modulation-model-above-chance',
 'fig1b-posterior-low-frequency-area':'fig1b-mirror-symmetric-tonotopy',
 'fig2b-temporal-modulation-topography':None,'fig2c-spectral-modulation-topography':None,'ctm-csm-negative-correlation':None,
 'cf-ctm-positive-correlation':None,'cf-csm-negative-correlation':None,
 'fig3-species-rate-interaction-rois':'fig3-macaque-human-temporal-profiles-anticorrelated','fig3-species-main-effect':'fig3-macaque-human-temporal-profiles-anticorrelated',
 'fig3-high-frequency-highpass-macaque':'fig3a-macaque-roi-low-frequency-temporal','fig3-caudal-faster-modulations':'fig3a-macaque-roi-low-frequency-temporal',
 'figs8a-spectral-a1-only':'fig3a-macaque-roi-low-frequency-temporal','figs8b-roi-frequency-trough':'fig3a-macaque-roi-low-frequency-temporal',
 'figs6a-spectral-lowpass':'figs6a-macaque-temporal-highpass','figs6a-frequency-trough':'figs6a-macaque-temporal-highpass',
 'macaque-modulations-decodable':'figs6a-macaque-temporal-highpass',
 'spectral-no-species-interaction':'dep','species-frequency-interaction':'dep',
}
for k,v in same.items():
    if v is None: V[k]="Blocked (metadata_insufficient). Same as fig1a."
    elif v=='dep': V[k]="Blocked (metadata_insufficient). It depends on blocked claims."
    else: V[k]="Blocked (metadata_insufficient). Same as "+v.split('-')[0]+(" (its sound onsets and identities are missing)." if True else "")
# Use the verifier's short wording for the "same as" rows
for k in ['fig1a-tonotopy-model-above-chance','fig1a-modulation-beats-tonotopy','fig1b-posterior-low-frequency-area',
          'fig3-species-rate-interaction-rois','fig3-species-main-effect']:
    V[k]="Blocked (metadata_insufficient). Same as above."
for k in ['fig3-high-frequency-highpass-macaque','fig3-caudal-faster-modulations','figs8a-spectral-a1-only','figs8b-roi-frequency-trough']:
    V[k]="Blocked (metadata_insufficient). Same as fig3a."
for k in ['figs6a-spectral-lowpass','figs6a-frequency-trough','macaque-modulations-decodable']:
    V[k]="Blocked (metadata_insufficient). Same as figs6a."
hreason=("Blocked (data_missing). Not in the EBRAINS dataset. The human runs are in Dryad np4hs (Exp1_S1a to S5b, cell 23) "
 "but need a token. The notebook's label \"not_runnable\" is not a valid reason; it should be data_missing or other (access), "
 "with that location stated.")
V['figs6b-human-temporal-peak']=hreason
for k in HUMAN - {'figs6b-human-temporal-peak'}: V[k]="Blocked (data_missing). Same as figs6b. "+hreason.split('. ',1)[1]
mac_resp=("Outcome kept. On the verifier's problem 1 (the pinned Dryad inputs were never obtained): they still could not be, "
 "as this run has no Dryad token and the registry stages Dryad files only for Dryad targets; the notebook now shows the "
 "API's 401 and the website's 403, says that these claims are blocked by the run's access to Dryad as well as by the "
 "dataset, and sets the per-sequence volume counts (243, 223, 232, 245, 235, 238, 233, 233) beside the comparison with "
 "the Dryad .prt files that a later run with the files should make. metadata_insufficient is kept as the main reason, "
 "as the verifier found it right for the EBRAINS dataset alone; the notes now say this and name the paper's second "
 "EBRAINS dataset, 10.25493/9BGG-8QU, controlled access (problem 5).")
myel_resp="No change of outcome."
hum_resp=("Changed from not_runnable to other (no access to Dryad in this run), not to data_missing: the protocol "
 "(Author, step 4) says a claim on data elsewhere that cannot be tested is blocked for the reason that applies, never "
 "data_missing, and data_missing is for data not public anywhere, while these are public on Dryad. not_runnable is a "
 "valid reason under the protocol, but it is for software or a fetch shown not to fit the time limit, which is not the "
 "case here. The notes state the location (doi:10.5061/dryad.np4hs, version 9827, files Exp1_S1a to Exp1_S5b), and the "
 "claims file's reading that the paper names no archive is asked of a reader in questions/erb-2018.yaml (problem 3).")
res=[]
for o in r['outcomes']:
    c=o['claim']
    if c in HUMAN:
        res.append({'claim':c,'agrees':False,'outcome':'blocked','reason':V[c],'response':hum_resp})
    elif c=='figs4-myelin-a1':
        res.append({'claim':c,'agrees':True,'outcome':'blocked','reason':V[c],'response':myel_resp})
    else:
        res.append({'claim':c,'agrees':True,'outcome':'blocked','reason':V[c],'response':mac_resp})
r['verifications']=[{
 'date':'2026-12-15','kind':'agent',
 'by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':("The first executed notebook with the conclusion cells and the summary removed, the helper module and the "
  "claims file, with the paper's full text. The verifier read the EBRAINS data proxy and bucket listing and each zip's "
  "central directory itself, read the descriptor, tried the Dryad API and website downloads (401 and 403), found the "
  "controlled-access dataset 10.25493/9BGG-8QU, and tested parse_name on synthetic names. Its report is "
  "transcripts/erb-2018/verifier-1-report.md. Its other points, and the replies, are these. Problem 4 (run counts not "
  "interpreted for O3): a cell after finding-run-counts now says that the deposit is neither the collected nor the "
  "analysed set, so O3(a) is not available and M2's 60 runs cannot be chosen as the paper's 20 lowest of 80; finding 3 "
  "says so too. Problem 6 (echo time left unresolved): no change, as the verifier found the wording appropriate and the "
  "field is cut in the file. Problem 7 (monkeyaud.NAME loose): the pattern now requires the monkey in the file name to "
  "be the folder's (a backreference); all 187 runs still parse. Not checked, raw or preprocessed runs: cell 13 now "
  "prints the centre-of-mass trace of one run per monkey (range 0.35 to 0.40 mm along y, largest shift between volumes "
  "0.19 to 0.44 mm), reported as consistent with uncorrected motion, not as shown. Not checked, the contents of "
  "9BGG-8QU: its public metadata are now printed and its file list answers 401; it is listed under missing_datasets."),
 'results':res}]
open(p,'w').write(yaml.safe_dump(r, sort_keys=False, width=105, allow_unicode=True))
EOF
python3 $TMPDIR/ver.py && grep -c "claim:" attempts/erb-2018-01.yaml
```

```
68
```

**Agent calls Write**

```json
{
 "file_path": "questions/erb-2018.yaml",
 "content": "questions:\n- claim: figs6b-human-temporal-peak\n  question: The header comment of the claims file and the `where` field of each claim on human data\n    alone (figs6b-human-temporal-peak, fig3b-human-roi-low-frequency-temporal,\n    fig3-high-frequency-highpass-human, figs8a-human-spectral-lowpass, figs8b-human-frequency-profile)\n    say that the paper names no archive for the human 7 T data of Santoro et al. 2017. The paper cites\n    dx.doi.org/10.5061/dryad.np4hs, which is the deposit of Santoro et al. 2017 (its related work is\n    doi:10.1073/pnas.1617622114) and holds that study's human runs (files Exp1_S1a to Exp1_S5b) with\n    its stimulation protocols and stimuli. Should these claims name that deposit under `where`? The\n    paper cites it for the stimuli only, so whether it names it as the source of the human data is a\n    reading of the paper, which is why it is asked.\n  passage: 'Materials and Methods, Stimuli and Experimental Procedure, \"The category of animal sounds\n    contained 5 monkey calls; stimuli are available at dx.doi.org/10.5061/dryad.np4hs.\" Figure S6\n    legend, \"Five human subjects from (Santoro et al. 2017) were reanalyzed using an identical sound\n    decomposition\".'\n  why: In this attempt the five claims are blocked either way, as Dryad downloads need a token the run\n    did not have. The `where` field tells a later attempt where the data are, and whether they are\n    public decides how a claim that cannot be tested is blocked (data elsewhere and public, or not\n    public and data_missing). The verifier of erb-2018-01 reported this (round 1, problem 3).\n"
}
```

```
File created successfully at: questions/erb-2018.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -n 1832,1836p paper/10.1093-cercor-bhy243.txt; python3 -c "import yaml;yaml.safe_load(open('questions/erb-2018.yaml'))" && grep -n "[a-z]: [a-z]" questions/erb-2018.yaml | grep -v "^ *[0-9]*: *[a-z_]*: \|^[0-9]*:- claim"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1822,1831p paper/10.1093-cercor-bhy243.txt | cut -c1-120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/contained 5 monkey calls; stimuli are available at dx.doi.org\/10.5061\/dryad.np4hs." Figure S6/contained 5 monkey calls; stimuli are available at dx.doi.org\/10.5061\/dryad.np4hs." Figure S8/' questions/erb-2018.yaml && grep -n "Figure S8" questions/erb-2018.yaml; date -u
```

```
13:    contained 5 monkey calls; stimuli are available at dx.doi.org/10.5061/dryad.np4hs." Figure S8
Tue Dec 15 08:34:36 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/erb-2018 && python3 - <<'EOF'
p='README.md'; s=open(p).read()
reps=[("| Human-only results, on the Santoro et al. 2017 data (5 claims) | Blocked: not runnable |",
"| Human-only results, on the Santoro et al. 2017 data (5 claims) | Blocked: other (no access to Dryad in this run) |"),
("""([doi:10.5061/dryad.np4hs](https://doi.org/10.5061/dryad.np4hs)), which this run could not download.""",
"""([doi:10.5061/dryad.np4hs](https://doi.org/10.5061/dryad.np4hs)), which this run could not download,
so whether the Dryad protocols fit the macaque runs was not checked. The paper's second EBRAINS
dataset, [10.25493/9BGG-8QU](https://doi.org/10.25493/9BGG-8QU), is controlled access, and what it
holds could not be seen."""),
("""one whole
run per monkey read, with its value range and temporal SNR; the echo time in the headers; the Dryad
file list.""","""one whole
run per monkey read, with its value range, temporal SNR and the centre-of-mass trace of its bright
voxels (consistent with motion left in the data); the echo time in the headers; the Dryad file list
and its downloads; the public metadata of 10.25493/9BGG-8QU.""")]
for a,b in reps:
    assert a in s, a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "—\|rather" README.md reproduce_erb_2018.ipynb monkeyaud.py ../../attempts/erb-2018-01.yaml ../../questions/erb-2018.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/erb-2018 2>&1 | tail -3; python tools/entry.py check entries/erb-2018 2>&1 | tail -5; python3 - <<'EOF'
import re
for p in ['attempts/erb-2018-01.yaml']:
    for i,l in enumerate(open(p),1):
        s=l.strip()
        m=re.match(r"^(- )?[a-z_]+: (.*)$", s)
        body = m.group(2) if m else s
        if ': ' in body and not body.startswith(("'",'"')): print(i, s[:120])
EOF
```

```
Installed kernelspec registry-erb-2018 in executed/erb-2018/.venv/share/jupyter/kernels/registry-erb-2018
0 error(s)
pass  reproduce_erb_2018.ipynb  (136 s)
0 error(s)
267 API and 403 from the website. Blocked as other, for lack of access to Dryad in this run: the data are public,
318 API and 403 from the website. Blocked as other, for lack of access to Dryad in this run: the data are public,
405 API and 403 from the website. Blocked as other, for lack of access to Dryad in this run: the data are public,
491 API and 403 from the website. Blocked as other, for lack of access to Dryad in this run: the data are public,
576 API and 403 from the website. Blocked as other, for lack of access to Dryad in this run: the data are public,
651 M3 3 days (20, 21 and 23 April 2015). The deposit is thus neither the collected nor the analysed set: the
677 these. Problem 4 (run counts not interpreted for O3): a cell after finding-run-counts now says that the
681 loose): the pattern now requires the monkey in the file name to be the folder''s (a backreference); all
682 187 runs still parse. Not checked, raw or preprocessed runs: cell 13 now prints the centre-of-mass trace
684 as consistent with uncorrected motion, not as shown. Not checked, the contents of 9BGG-8QU: its public
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import yaml
p='attempts/erb-2018-01.yaml'; r=yaml.safe_load(open(p))
def fix(s):
    return (s.replace("in this run: the data are public","in this run. The data are public")
     .replace("analysed set: the runs","analysed set, so the runs")
     .replace("interpreted for O3): a cell","interpreted for O3). A cell")
     .replace("Problem 7 (monkeyaud.NAME loose): the pattern","Problem 7 (monkeyaud.NAME loose). The pattern")
     .replace("raw or preprocessed runs: cell 13","raw or preprocessed runs. Cell 13")
     .replace("the contents of 9BGG-8QU: its public","the contents of 9BGG-8QU. Its public")
     .replace("Its other points, and the replies, are these. Problem 4","Its other points and the replies follow. Problem 4")
     .replace("Problem 6 (echo time left unresolved): no change","Problem 6 (echo time left unresolved). No change"))
def walk(x):
    if isinstance(x,dict): return {k:walk(v) for k,v in x.items()}
    if isinstance(x,list): return [walk(v) for v in x]
    if isinstance(x,str): return fix(x)
    return x
r=walk(r)
open(p,'w').write(yaml.safe_dump(r, sort_keys=False, width=105, allow_unicode=True))
for k in ['statement','notes','reason','response','reviewed','why']:
    pass
import re
def scan(x,path=''):
    if isinstance(x,dict): [scan(v,path+'/'+k) for k,v in x.items()]
    elif isinstance(x,list): [scan(v,path) for v in x]
    elif isinstance(x,str) and ': ' in x: print(path, x[max(0,x.find(': ')-50):x.find(': ')+20])
scan(r)
EOF
```

```
/missing_datasets/name Data from: Reconstructing the
/verifications/results/reason  runs carry no sound onsets or identities (cell 15: no .prt/.sdm/.mat/
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/reason Blocked (data_missing). No T1w or T2w image exists: all 187 files are 
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response  access to Dryad in this run), not to data_missing: the protocol (Auth
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still could n
/verifications/results/response  access to Dryad in this run), not to data_missing: the protocol (Auth
/verifications/results/response em 1 (the pinned Dryad inputs were never obtained): they still co
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import yaml
p='attempts/erb-2018-01.yaml'; r=yaml.safe_load(open(p))
for v in r['verifications'][0]['results']:
    v['response']=(v['response'].replace("were never obtained): they still could not be,","were never obtained), they still could not be obtained,")
                   .replace("not to data_missing: the protocol","not to data_missing. The protocol"))
open(p,'w').write(yaml.safe_dump(r, sort_keys=False, width=105, allow_unicode=True))
EOF
python tools/entry.py check entries/erb-2018 2>&1 | tail -3; ls tools | grep -i -E "valid|check|record"
```

```
0 error(s)
claims_check.py
paper_records.py
```

**Agent calls Bash**

```bash
python3 -c "
import json,yaml,jsonschema
s=json.load(open('schemas/attempt.schema.json')); r=yaml.safe_load(open('attempts/erb-2018-01.yaml'))
jsonschema.validate(r,s); print('valid')"; grep -n "attempt" tools/entry.py | head -5; git status --short
```

```
valid
13:`check` validates entry.yaml, and the claims and attempt files that mention
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
90:    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
98:    """The identifiers of every dataset an attempt record used."""
113:def lookup(index: dict, attempt: dict):
 M attempts/erb-2018-01.yaml
 M entries/erb-2018/README.md
 M entries/erb-2018/monkeyaud.py
 M entries/erb-2018/reproduce_erb_2018.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
[... 2 more lines not kept]
```

**Agent**

I've revised the attempt for every point in the round-1 report. Re-running `python tools/entry.py all entries/erb-2018` passed (0 errors, about 2.3 min), `check` passed, and the record is valid against its schema. All 34 claims are still blocked, since no claim could be tested.

**Changes in the outcomes**
- **The 5 human-only claims:** the blocked reason changed from `not_runnable` to `other` (no access to Dryad in this run). I did not use `data_missing`, which the verifier asked for. The protocol never allows it for a claim whose data are deposited elsewhere, and these data are public on Dryad. I recorded the verifier as disagreeing on these five, with this reply.
- **The other 29 claims:** no change. The verifier agreed with each.

**What I added or corrected**
- **Dryad (problem 1):** the files still could not be downloaded. The notebook now shows the API's 401 and the website's 403. It says the macaque claims are blocked by this run's lack of Dryad access as well as by what the dataset lacks. It also sets out the comparison a later run with the files should make: each macaque sequence's run length (243, 223, 232, 245, 235, 238, 233 and 233 volumes) against the Dryad protocol files. The notes of the 28 claims blocked as `metadata_insufficient` now say this.
- **Claims file (problem 3):** I added a question to `questions/erb-2018.yaml` asking whether the human claims should name the Dryad deposit as their location. The claim itself is unchanged.
- **Run counts (problem 4):** a new cell, and finding 3, now say the deposit is neither the collected nor the analysed set of runs. So "the runs as deposited" cannot stand for the analysed runs, and M2's 60 runs cannot be picked as the paper's "20 lowest of 80" from the 77 deposited.
- **Second EBRAINS dataset (problem 5):** 10.25493/9BGG-8QU is now in the notebook, from its public metadata. It belongs to the same project, its description names Erb et al. 2019, and its file list answers 401 (controlled access). I listed it under `missing_datasets` and mention it in finding 1.
- **File-name pattern (problem 7):** the helper now requires the monkey in a file name to match its folder. All 187 runs still parse.
- **Raw or preprocessed (not checked by the verifier):** cell 13 now tracks the centre of the bright voxels through one run per monkey. It moves 0.35 to 0.40 mm along one axis over a run and up to 0.19 to 0.44 mm between volumes. That is consistent with head motion left in the data, but it does not prove the runs are uncorrected.
- **Round 1 recorded:** it is under `verifications`, with the verifier's reasons for each claim and my replies. The README, the notebook's header and its summary now match these results.

**What I did not do**
- **Echo time (problem 6):** no change, since the verifier found the wording right.
- **Dryad protocol comparison and the test fit:** not done, because the files cannot be downloaded without a Dryad token.
- **Contents of 9BGG-8QU:** not checked, because seeing them needs an EBRAINS account and granted access.
- **Critical findings:** none to record. No finding is rated `critical`, and this is round 1.
- **Stray files:** `git status` shows untracked files (`.bashrc`, `.profile`, `.idea`, `scripts` and others) that I did not create. I left them alone.

The paper should be listed on EBRAINS 10.25493/9BGG-8QU, which its authors deposited for this paper. It is controlled access, so a later attempt can use it only if someone with an EBRAINS account is granted access.

## End of run

46 turns, 13 minutes, $2.25 at API prices, result: success.
