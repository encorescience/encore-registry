# stephan-otto-2017 · author-revise-1 · run 52868706961

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/stephan-otto-2017/verifier-1-report.md; ls -laR entries/stephan-otto-2017 | head -80; ls paper questions transcripts/stephan-otto-2017
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bd0a2f32-994c-4304-82ab-1afaf18e6344/tool-results/bkri1krbs.txt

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
Thu Dec 31 00:30:34 UTC 2026
**Verifier report, round 1: doi:10.1371/journal.pone.0169551, ds000203 v00001**

The claims file holds 30 claims. My outcomes are 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. They follow the claims file's rule: where the readings disagree, the (a) readings decide. Problems 1 and 2 list the outcomes that depend on that rule.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| recall-scores | reproduced | PP 25.38 and WP 9.54 (cell 25), against 25.4 and 9.5. |
| rt-false-memories-longer | reproduced | 1860 against 1576 ms, t(25) = 4.43, two-sided p = 0.00017 (cell 27). I recomputed the test. It still holds without sub-13. |
| imagery-subgroups | reproduced | 7 and 9 participants, means 2.86 and 0.67, t(14) = 9.62 (cell 29). The groups come from the file's own flag, because the two items are not deposited. |
| imagery-correlates-with-proneness | reproduced | All 26 participants: r = .426 (sum) or .451 (non-verbal), rho = .454, all p < .05 and within tolerance (cell 31). |
| imagery-lower-than-norm | blocked (data_missing) | The 210 participants' scores are not in the archive. The sample's own mean, 1.77, matches. |
| table1-pictures-over-words | reproduced | 4/4 regions under the (a) readings, by both O4 rules (cell 34). |
| table1-words-over-pictures | not_reproduced | 0/2. The right supramarginal cluster has 70 voxels, FWE p = 0.367 (cell 38). With 3.5 s events in SRI24 space it is 2/2. |
| table1-encoding-pictures-loc | partially_reproduced | Left cluster p = 0.107, so it fails. The right cluster exists at T = 3 (p = 0.203), so it counts only under "bilateral" reading (a) (cell 41). With 3.5 s events both sides count. |
| table1-encoding-words-none | reproduced | No significant cluster, lowest p 0.976. Clean in 16 of 16 readings (cell 50). |
| table1-encoding-words-over-pictures | partially_reproduced | 2/4: precuneus and the right temporal/angular/parietal cluster (cell 44). With 3.5 s events it is 4/
[... 499 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
cd entries/stephan-otto-2017; cat README.md entry.yaml requirements.in; cat falsememory.py grouptests.py; ls  grep -rl stephan-otto  --include=*.yaml --include=*.md --include=*.json -s | head -30
```

**Agent calls Bash**

```bash
cat entries/stephan-otto-2017/spmlike.py; cat questions/stephan-otto-2017.yaml; nproc; free -g; df -h .; ls data cache ~/.cache 2>/dev/null; env | grep -i -E 'data|cache|dir' | head
```

```
<persisted-output>
Output too large (42.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bd0a2f32-994c-4304-82ab-1afaf18e6344/tool-results/buofmqvy3.txt

Preview (first 2KB):
# Stephan-Otto et al. (2017) from OpenNeuro ds000203

Tests the findings of [Stephan-Otto et al. (2017)](https://doi.org/10.1371/journal.pone.0169551) on
[OpenNeuro ds000203](https://openneuro.org/datasets/ds000203/versions/00001), snapshot 00001. The
dataset holds questionnaire scores, recall scores and fMRI of 26 healthy participants who saw words
with or without pictures (encoding) and then said which had a picture (recall).

| Claim | Outcome |
|---|---|
| recall-scores | Reproduced |
| rt-false-memories-longer | Reproduced |
| imagery-subgroups | Reproduced |
| imagery-correlates-with-proneness | Reproduced |
| imagery-lower-than-norm | Blocked: data missing |
| table1-pictures-over-words | Reproduced |
| table1-words-over-pictures | Not reproduced |
[... 29 more lines not kept]
```

```
cat: entries/stephan-otto-2017/spmlike.py: No such file or directory
cat: questions/stephan-otto-2017.yaml: No such file or directory
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
Swap:              2           0           2
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       145G   61G   84G  43% 
/home/runner/.cache:
claude
claude-cli-nodejs
PKG_CONFIG_PATH=/opt/hostedtoolcache/Python/3.13.18/x64/lib/pkgconfig
ACTIONS_RUNNER_ACTION_ARCHIVE_CACHE=/opt/actionarchivecache
Python_ROOT_DIR=/opt/hostedtoolcache/Python/3.13.18/x64
pythonLocation=/opt/hostedtoolcache/Python/3.13.18/x64
PIPX_BIN_DIR=/opt/pipx_bin
NODE_DISABLE_COMPILE_CACHE=1
NoDefaultCurrentDirectoryInExePath=1
GOROOT_1_27_X64=/opt/hostedtoolcache/go/1.27.5/x64
GOROOT_1_25_X64=/opt/hostedtoolcache/go/1.25.14/x64
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -n +42 entries/stephan-otto-2017/README.md; cat entries/stephan-otto-2017/entry.yaml entries/stephan-otto-2017/requirements.in; ls; ls executed/stephan-otto-2017 -la; ls attempts/stephan* claims/stephan*; cat questions/stephan-otto-2017.yaml
```

**Agent calls Read**

```json
{
 "file_path": "entries/stephan-otto-2017/falsememory.py"
}
```

```
1	"""Loading and first-level analysis for OpenNeuro ds000203 (Stephan-Otto et al. 2017, PLoS ONE,
2	doi:10.1371/journal.pone.0169551): encoding (run-01) and recall (run-02) fMRI of 26 participants.
3	
4	Everything is read into memory from the pinned snapshot 00001; nothing is written to disk.
5	
6	Where the parameters come from:
7	
8	- Methods, "fMRI data preprocessing": realignment to the first image, transformation to SRI24 space
9	  with an EPI template as target, 8 mm smoothing, no slice-timing correction.
10	- Methods, "fMRI data analysis": four event types set by the response at recall, canonical HRF with
11	  its time derivative, six motion parameters, 200 s high-pass filter, AR(1).
12	- Results, paragraph 2: missed responses are not modelled.
13	- Methods, "fMRI data acquisition": the first seven volumes of each run were discarded. See
14	  DROP_VOLUMES.
15	- The claims file: the 3 mm grid, the readings O1 (event duration 0 or 3.5 s) and O2 (SRI24 or MNI
16	  template).
17	- Assumption, EVENT_SHIFT: the event times are used 4 s earlier than the files give them, because
18	  the images respond as if two volumes were missing before the first stored one (the notebook's
19	  cell `finding-event-clock`). The analysis with the times as given is run as well.
20	- Standard choices that cannot change a result: SPM8's defaults, named in spmlike.py.
[... 303 more lines not kept]
```

```
and the differences from the paper's method.

The paper used SPM8. This entry uses a Python port of the SPM8 steps its Methods name. The paper
leaves open the event duration, the exact template, and which auditory score is a covariate, among
other details. The notebook shows every reading, and several outcomes rest on the ones the claims
file lets decide. With events of 3.5 s and the non-verbal auditory score, the main recall finding
(table4-imagery-wp-ww) would be reproduced in full under one of the two rules for matching regions.

The attempt asked a reader whether the non-verbal score should decide, since only that score matches
Table 5 to within 0.01. The reader kept the claims file as it is: the paper does not say which score
it used, so the sum decides. No outcome changed. With only the score changed to the non-verbal one,
table2-imagery-correct-none and encoding-delusion-none would be reproduced, and table2-imagery-wp-pp
and table4-imagery-wp-ww partially reproduced.

The event times are used 4 s earlier than the files give them, since the images respond at that
shift. The files do not say which runs the paper left out, so they are inferred. Both choices are
also run the other way.

Checks made: scores, counts and subgroup sizes against the paper; event labels against
`participants.tsv`; duplicate images and event files; matrix, voxel size and TR; the clock of the
[... 122 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/stephan-otto-2017/grouptests.py"
}
```

```
1	"""The paper's group tests on the condition estimates of falsememory.py, one entry per fMRI claim.
2	
3	Contrasts, samples, covariates, thresholds and regions are those of the claims file
4	(claims/stephan-otto-2017.yaml), which cites the Methods and Tables 1 to 4. Printed peaks are the
5	SRI24 and MNI columns of those tables. The readings O1 to O5 are the claims file's:
6	
7	  O1 duration   (a) impulse, (b) 3.5 s
8	  O2 space      (a) SRI24, (b) MNI
9	  O3 variance   (a) unequal, (b) equal
10	  O4 matching   (a) a listed local maximum carries the region's label, (b) a cluster voxel lies
11	                within 8 mm of a printed peak
12	  O5 auditory   (a) LSHS items 4, 5, 7, 9, 10, (b) verbal items 4, 9, 10, (c) non-verbal items 5, 7
13	
14	Two more choices are assumptions of this attempt, each run both ways: the event clock (4 s earlier,
15	or as given) and which run was left out for machine errors where the paper's subgroup sizes allow
16	two (EXCLUDED).
17	"""
18	
19	from __future__ import annotations
20	
[... 325 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/stephan-otto-2017/spmlike.py"
}
```

```
1	"""A NumPy port of the parts of SPM8 that Stephan-Otto et al. (2017) name in their Methods.
2	
3	The paper analysed its images with SPM8 under MATLAB 2009a, which cannot be installed from a Python
4	lock file. The functions here follow the published SPM source (GitHub spm/spm8 at commit
5	SPM8_COMMIT, and spm/spm12, folder toolbox/OldNorm, at commit SPM12_COMMIT for the "old" normalise
6	that SPM8 used). Each docstring names the SPM function it follows and says where it differs.
7	Parameters are SPM8's defaults unless the paper gives another value.
8	
9	Coordinates: voxel indices are 0-based here, affines are NIfTI affines (voxel to mm).
10	"""
11	
12	from __future__ import annotations
13	
14	import numpy as np
15	from scipy import linalg, ndimage, special, stats
16	
17	SPM8_COMMIT = "29d67c03ecd49bac7daca905c734aacc15dadc78"
18	SPM12_COMMIT = "03ac9473cad402407b6472228377c0167fdc54b8"
19	FWHM = np.sqrt(8 * np.log(2))
20	
[... 587 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/stephan-otto-2017-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: stephan-otto-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds000203
6	  version: '00001'
7	  doi: 10.18112/openneuro.ds000203.v00001
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0169551
10	date: '2026-12-30'
11	entry: stephan-otto-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 914 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/stephan-otto-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Stephan-Otto et al. (2017), PLoS ONE, "Visual Imagery and False Memory for Pictures:
2	# A Functional Magnetic Resonance Imaging Study in Healthy Participants",
3	# doi:10.1371/journal.pone.0169551. Its data are in OpenNeuro ds000203.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC5207728, JATS XML flattened to text under
8	# paper/), main text, Methods, Tables 1 to 5 and the legends. No PDF was supplied. The supplement is
9	# two figures (S1 Fig and S2 Fig, activity for each trial type at encoding and at recall). Their
10	# images were not supplied, only their legends, which state no finding, so no claim is made from
11	# them. The text gives only the title of the Figure 1 legend; the numbers of Figure 1 are in Table 2.
12	# The bold type the tables use for peak-level significance is lost in the text and is not used.
13	#
14	# Code: the paper links none. It names SPM8 under MATLAB 2009a, and Presentation for the stimuli.
15	# The text supplied has no data availability statement and names no dataset version.
16	# Of the dataset, only its record in targets/openneuro.json was read (title, and the counts and
17	# names of files: 26 subjects, two functional runs each). No data file was opened.
18	#
19	# DATA THE PAPER USED (Methods)
20	# - 26 healthy participants (10 female, age mean 37.3, sd 9.1), with education level and verbal IQ
[... 772 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"=== [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
        print('--- out'); print(t[:int(sys.argv[2])])
E
python $TMPDIR/dump.py executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb 6000 > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; cat executed/stephan-otto-2017/result.json executed/stephan-otto-2017/.clean-run.json; echo $TMPDIR
```

```
2520  23191 174863 /tmp/claude-1001/nb.txt
{
 "entry": "stephan-otto-2017",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_stephan_otto_2017.ipynb",
   "ok": true,
   "seconds": 813,
   "error": null
  }
 ]
}
{
 "entry": "stephan-otto-2017",
 "hash": "a58c0e9dd74c707a91343eb0d034d5a73891a214900986aafa7b88e036d73998",
 "finished": 1798674612,
 "results": [
  {
   "notebook": "reproduce_stephan_otto_2017.ipynb",
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 1000,
 "allow_large": true
}
```

```
1	=== [0] markdown id=71dd8d5e tags=None
2	# Reproducing Stephan-Otto et al. (2017) from OpenNeuro ds000203
3	
4	Paper. Stephan-Otto C, Siddi S, Senior C, Muñoz-Samons D, Ochoa S, Sánchez-Laforga AM, Brébion G
5	(2017). Visual imagery and false memory for pictures: a functional magnetic resonance imaging study
6	in healthy participants. PLoS ONE 12(1): e0169551.
7	[doi:10.1371/journal.pone.0169551](https://doi.org/10.1371/journal.pone.0169551). The claims file
8	was written from the full text, which is open access. This attempt used the same text.
9	
10	Dataset. [OpenNeuro ds000203](https://openneuro.org/datasets/ds000203/versions/00001), snapshot
11	00001 (doi:10.18112/openneuro.ds000203.v00001). It is the only published snapshot, so there was no
12	other to choose. It holds the questionnaire and recall scores, the events, and the fMRI of 26
13	participants for the encoding run (run-01) and the recall run (run-02). Files are listed with the
14	archive's anonymous API at the pinned snapshot and read into memory.
15	
16	Outside inputs. SPM8's EPI template and grey matter prior (GitHub `spm/spm8`), the SRI24 atlas
17	images and SRI24/TZO labels (GitHub `muschellij2/sri24`), and the AAL labels in MNI space (GIN,
18	`aal_for_SPM12`). `falsememory.py` gives commits and addresses.
19	
20	Method. SPM8 runs under MATLAB, so `spmlike.py` ports the parts of it the Methods name: realignment,
[... 980 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1001,
 "limit": 1600,
 "allow_large": true
}
```

```
1001	WW > PP, encoding; n = 25, 22 degrees of freedom
1002	
1003	The (a) readings of O1, O2, O3 and O5:
1004	O4 matching   T found              outcome                                                    regions
1005	          a 3.0   2/4 partially_reproduced            Precuneus R/L, Mid. temporal R, Inf. parietal R
1006	          b 3.0   2/4 partially_reproduced Precuneus R/L, Mid. temporal R, Angular R, Inf. parietal R
1007	lowest cluster FWE p within 8 mm of each printed peak: {'Ant. cingulate R': '0.559', 'Med. sup. frontal L': '0.824', 'Precuneus R/L': '0.00171', 'Mid. temporal R': '0.00147', 'Angular R': '0.00147', 'Inf. parietal R': '0.00147', 'Mid. temporal L': '0.993', 'Angular L (not judged)': '0.189'}
1008	
1009	--- out
1010	
1011	Clusters in SRI24 space at T = 3.00, the (a) readings (smoothness 14.2, 14.3, 13.2 mm; 21 clusters; at most six shown):
1012	 voxels   p_FWE peak_T                                                                                     peaks
1013	    282 0.00147    6.4       (51, -64, 2) Temporal_Mid_R; (60, -61, -7) Background; (48, -67, 29) Parietal_Inf_R
1014	    275 0.00171    5.2            (-3, -76, 20) Precuneus_L; (6, -73, 20) Precuneus_R; (12, -79, 20) Precuneus_R
1015	     88   0.189    4.2                                  (-42, -67, 20) Angular_L; (-33, -73, 17) Occipital_Mid_L
1016	     71   0.308    5.0                             (-42, -22, -4) Temporal_Sup_L; (-57, -22, -13) Temporal_Mid_L
1017	     49   0.559    4.9 (12, 17, 29) Cingulum_Ant_R; (6, 23, 23) Cingulum_Ant_R; (9, 11, 35) Frontal_Sup_Medial_R
1018	     36   0.752    4.1                                 (57, -43, 2) Temporal_Sup_R; (54, -43, -7) Temporal_Mid_R
1019	
1020	Clusters in SRI24 space at T = 3.00, events of 3.5 s (smoothness 14.5, 14.5, 13.7 mm; 27 clusters; at most six shown):
[... 1501 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls schemas; python - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=open(f).read()
    try:
        d=json.loads(s)
        print(f); print(json.dumps(d['properties'].get('verifications') or d.get('$defs',{}).get('verification'),indent=1)[:6000])
        print([k for k in d.get('$defs',{})])
        for k in d.get('$defs',{}):
            if 'verif' in k or 'review' in k: print(k, json.dumps(d['$defs'][k],indent=1)[:4000])
    except Exception as e: print(f,e, s[:300])
E
f=$(grep -l "pilot-20" attempts/*.yaml | xargs grep -l "^verifications" | head -3); echo $f; for x in $f; do sed -n '/^verifications/,$p' $x | head -90; echo ======; done
```

```
Thu Dec 31 00:31:24 UTC 2026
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
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/stephan-otto-2017; ls ../../executed/stephan-otto-2017/.venv/bin | head -30; cat > $TMPDIR/j.py <<'E'
import falsememory as fm, json
f=fm.list_files()
print([k for k in f if '/' not in k])
j=json.loads(fm.fetch(f['participants.json']['urls'][0]))
print(json.dumps(j,indent=1)[:5000])
print(fm.fetch(f['README']['urls'][0]).decode()[:3000] if 'README' in f else 'no readme')
ev=fm.read_events(f)
import pandas as pd
print(pd.concat(ev.values()).duration.value_counts())
E
PYTHONPATH=. ../../executed/stephan-otto-2017/.venv/bin/python $TMPDIR/j.py; git -C ../.. status --short
```

**Agent calls Bash**

```bash
cat executed/stephan-otto-2017/.venv/bin/../pyvenv.cfg | head; python tools/entry.py --help | head -40; grep -n "Hallucination proneness\|hallucination proneness" paper/*.txt | cut -c1-700 | head -20; grep -n -i "270 volumes\|first seven\|machine errors\|presentation" paper/*.txt | cut -c1-600 | head
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
jupyter-kernel
[... 154 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/entry.py --help | head -30; grep -n -i "hallucination proneness" paper/*.txt | cut -c1-900 | head -12; grep -n -i "270 \|first seven\|machine errors" paper/*.txt | cut -c1-900 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/stephan-otto-2017; cat > $TMPDIR/j2.py <<'E'
import falsememory as fm, pandas as pd
f=fm.list_files()
ev=fm.read_events(f)
print(pd.concat(ev.values()).duration.value_counts())
for n in ('CHANGES','README','dataset_description.json'):
    try: print(n, fm.fetch(f[n]['urls'][0],2).decode()[:2500])
    except Exception as e: print(n,e)
E
PYTHONPATH=. timeout 120 ../../executed/stephan-otto-2017/.venv/bin/python $TMPDIR/j2.py
```

```
duration
3.5    4680
Name: count, dtype: int64
CHANGES Revision history for ds000203

1.0.2 2017-08-27

  - Added anatomical data
  - Reran mriqc
  - Fixed bugs in several top-level metadata files

1.0.1 2016-10-17

  - Fixed events files, which were all identical to one another in R1.0.0

1.0.0 2016-07-17

  - Initial release

README HTTP Error 500: Internal Server Error
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/stephan-otto-2017; cat > $TMPDIR/edit1.py <<'E'
p='falsememory.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''           "impulse, times as given": (0.0, 0.0), "3.5 s, times as given": (0.0, STIMULUS_S)}
''','''           "impulse, times as given": (0.0, 0.0), "3.5 s, times as given": (0.0, STIMULUS_S)}
# Impulse models at other event shifts (s), fitted in SRI24 space only, to show what the shift decides.
OTHER_SHIFTS = (-6.0, -5.0, -3.0, -2.0)
SHIFT_DESIGNS = {f"impulse, {s:+.0f} s": (s, 0.0) for s in OTHER_SHIFTS}
KEPT_VOLUMES = 263                                  # Methods: 270 collected, the first seven discarded
''')
rep('''def process_run(files, events, templates, subject, run, designs=DESIGNS, drop=DROP_VOLUMES):
''','''def process_run(files, events, templates, subject, run, designs=None, drop=DROP_VOLUMES):
''')
rep('''    canonical estimates of each event type in percent of the global mean."""
    data, affine = read_bold(files, subject, run)
    n_all = data.shape[3]
''','''    canonical estimates of each event type in percent of the global mean. `drop` is the number of
    stored volumes left out at the start; None leaves out as many as keep the paper's 263 (DROP_VOLUMES
    in the one run with fewer)."""
    designs = designs or {**DESIGNS, **SHIFT_DESIGNS}
    data, affine = read_bold(files, subject, run)
    n_all = data.shape[3]
    if drop is None:
        drop = n_all - KEPT_VOLUMES if n_all >= KEPT_VOLUMES else DROP_VOLUMES
''')
rep('''"n_volumes": n_all, "motion_mm"''','''"n_volumes": n_all, "dropped": drop, "motion_mm"''')
rep('''        for name, (columns, _) in fits.items():
            beta,''','''        for name, (columns, _) in fits.items():
            if name in SHIFT_DESIGNS and space != "SRI24":
                continue
            beta,''')
rep('''    return process_run(_shared["files"], _shared["events"], _shared["templates"], *key)


def process_all(files, events, templates, keys, processes=4):
    """process_run over (subject, run) keys in parallel processes."""
    _shared.update(files=files, events=events, templates={
''','''    return process_run(_shared["files"], _shared["events"], _shared["templates"], *key, **_shared["options"])


def process_all(files, events, templates, keys, processes=4, **options):
    """process_run over (subject, run) keys in parallel processes; options go to process_run."""
    _shared.update(files=files, events=events, options=options, templates={
''')
i=s.index('def clock_curve('); 
s=s[:i]+'''def clock_curve(files, events, subject, run, more, less, shifts=SHIFTS):
    """T as a function of a shift of all event times, for two questions asked of one run.

    "contrast": T between two sets of event types (pictures against words at encoding; "with
    picture" against "without picture" answers at recall). It varies from trial to trial without a
    pattern, so, unlike the response to any event, it cannot repeat at the trial interval.
    "all trials": T of all answered trials together against the baseline. This response is much
    stronger, and the varied trial intervals (5.4 to 8.0 s) tell a shift from the same shift plus one trial.

    Voxels: the posterior 30% of the head in native space, smoothed by 8 mm; the value is the mean T
    of the 100 highest voxels at each shift, which is above zero by selection, so only its peak
    against the other shifts means something."""
    data, affine = read_bold(files, subject, run)
    motion, mean = spm.realign(data, affine), data.mean(3)
    mask = mean > 0.8 * spm.spm_global(mean)
    y_mm = spm.apply(affine, np.argwhere(mask).T.astype(float))[1]
    back = y_mm < np.percentile(y_mm, 30)
    y = np.stack([spm.smooth(data[..., t], SMOOTHING_MM, affine)[mask][back] for t in range(data.shape[3])]).astype(float)
    n = len(y)
    q = np.linalg.qr(np.hstack([motion, spm.highpass_basis(n, TR, HIGHPASS_S), np.ones((n, 1))]))[0]
    y -= q @ (q.T @ y)
    table = events[subject, run]
    out = {}
    for name, sets, c in (("contrast", (more, less), np.array([1.0, -1.0])), ("all trials", ([*more, *less],), np.array([1.0]))):
        values = []
        for shift in shifts:
            x = np.stack([spm.event_regressors(table.onset[table.event_type.isin(kinds)] + shift, STIMULUS_S, n, TR)[:, 0]
                          for kinds in sets], 1)
            x -= q @ (q.T @ x)
            pinv = np.linalg.pinv(x)
            beta = pinv @ y
            variance = ((y - x @ beta) ** 2).sum(0) / (n - q.shape[1] - x.shape[1])
            t = (c @ beta) / np.sqrt(variance * (c @ pinv @ pinv.T @ c))
            values.append(np.sort(t)[-100:].mean())
        out[name] = np.array(values)
    return out


def _clock_worker(key):
    return clock_curve(_shared["files"], _shared["events"], *key)


def clock_curves(files, events, run, more, less, processes=4):
    """clock_curve for every participant: for each question, participants x shifts."""
    _shared.update(files=files, events=events)
    with get_context("fork").Pool(processes) as pool:
        curves = pool.map(_clock_worker, [(s, run, more, less) for s in SUBJECTS], chunksize=1)
    return {k: pd.DataFrame([c[k] for c in curves], index=SUBJECTS, columns=SHIFTS) for k in curves[0]}


# ---------------------------------------------------------------------------------------------
# Does the normalisation find a known deformation?
# ---------------------------------------------------------------------------------------------
def normalisation_test(template, affine, seed, size_mm=4.0):
    """Deforms SPM8's EPI template by a known affine and smooth warp, resamples it on the grid of the
    study's images with noise, normalises it with spm.normalise, and returns the distance (mm) between
    where each brain voxel of the template should be read and where it is read: before (the affine and
    warp left in, centres of mass matched) and after.

    The affine has a turn of up to 6 degrees, a shift of up to 10 mm and zooms of up to 10%; the warp
    is a sum of the lowest 4 x 4 x 4 cosines with an sd of `size_mm` per axis in the brain; the noise has
    an sd of 5% of the mean. These sizes are choices of this check and enter no result."""
    rng = np.random.default_rng(seed)
    p = np.concatenate([rng.uniform(-10, 10, 3), rng.uniform(-0.1, 0.1, 3), rng.uniform(0.9, 1.1, 3), np.zeros(3)])
    m = spm.spm_matrix(p)                            # template mm to source mm, before the warp
    shape = np.array(template.shape)
    vox = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij")).reshape(3, -1).astype(float)
    mm = spm.apply(affine, vox)
    brain = template.ravel() > 0.8 * spm.spm_global(template)
    basis = [spm.dct_basis(n, 4) for n in shape]
    warp = np.stack([np.einsum("abc,ia,jb,kc->ijk", rng.normal(size=(4, 4, 4)), *basis, optimize=True).ravel() for _ in range(3)])
    warp *= size_mm / warp[:, brain].std(1, keepdims=True)
    truth = spm.apply(m, mm + warp)                  # source position of each template voxel
    # The source image at y is the template at the x with truth(x) = y, found by fixed-point steps.
    src_affine = np.array([[3.75, 0, 0, -120], [0, 3.75, 0, -135], [0, 0, 5.0, -60], [0, 0, 0, 1.0]])
    src_shape = (64, 64, 26)
    grid = np.stack(np.meshgrid(*[np.arange(n) for n in src_shape], indexing="ij")).reshape(3, -1).astype(float)
    target = spm.apply(np.linalg.inv(m), spm.apply(src_affine, grid))
    x, inverse = target.copy(), np.linalg.inv(affine)
    for _ in range(30):
        at = np.clip(spm.apply(inverse, x), 0, shape[:, None] - 1.001)
        x = target - np.stack([spm.sample(w.reshape(template.shape), at) for w in warp])
    image = _read_at(template, affine, x).reshape(src_shape)
    image = image + rng.normal(0, 0.05 * spm.spm_global(template), src_shape)
    sn = spm.normalise(image, src_affine, template, affine)
    axes = [affine[i, i] * np.arange(n) + affine[i, 3] for i, n in enumerate(shape)]
    found = spm.apply(src_affine, spm.warp_grid(sn, axes).reshape(3, -1))
    in_view = spm.inside(spm.apply(np.linalg.inv(src_affine), truth), src_shape) & brain
    offset = (truth - mm)[:, in_view].mean(1, keepdims=True)
    return (np.linalg.norm((mm + offset - truth)[:, in_view], axis=0), np.linalg.norm((found - truth)[:, in_view], axis=0),
            mm[:, in_view], sn["correlation"])
'''
open(p,'w').write(s)
p='grouptests.py'; s=open(p).read()
rep('''            "02": {"assumed": ["sub-02", "sub-21"], "other candidate": ["sub-02", "sub-24"]}}
''','''            "02": {"assumed": ["sub-02", "sub-21"], "other candidate": ["sub-02", "sub-24"],
                   # the four pairs that fit the subgroup sizes and keep sub-02's short run
                   **{f"{a}, {b}": [a, b] for a in ("sub-21", "sub-24") for b in ("sub-25", "sub-26")}}}
''')
rep('''    out = out + sign''','''    out = out + sign''') if False else None
rep('''                     "regions": ", ".join(r for r in found if found[r][how]),
''','''                     "regions": ", ".join(loc_sides(found) if claim == "table1-encoding-pictures-loc" else [r for r in found if found[r][how]]),
''')
rep('''_context = {}
''','''def loc_sides(found):
    """The sides that count for table1-encoding-pictures-loc, and the reading of "bilateral" each meets:
    the left must pass FWE; the right counts (a) with any cluster, as in Table 1, or (b) when it passes."""
    right = found["LOC R"]
    return (["left, FWE p < 0.05"] if found["LOC L"]["b"] else []) + (
        ["right, bilateral (a) and (b)"] if right["b"] else ["right, bilateral (a) only"] if np.isfinite(right["near_p"]) else [])


_context = {}
''')
rep('''                     **{f"found, O4 ({h})": "{1}/{2}".format(*verdict(claim, found, h)) for h in ("a", "b")}})
''','''                     **{f"found, O4 ({h})": "{1}/{2}".format(*verdict(claim, found, h)) for h in ("a", "b")
                        if not (h == "a" and claim == "table1-encoding-pictures-loc")}})
''')
# generic outcome under any setting
s+='''

def outcome(study, claim, design="impulse", excluded="assumed"):
    """A claim's outcome under the (a) readings of O1 to O5, for another first-level design (such as
    another event shift) or another choice of left-out runs, with the numbers behind it."""
    if claim in PRESENCE:
        run, contrast, u, kind, regions = PRESENCE[claim]
        result = study.test(run, contrast, kind, design, "SRI24", excluded=excluded)
        if u == FWE:
            u = spm.voxel_threshold(0.05, result["df"], result["resels"], int(result["mask"].sum()))
        found = match_regions(study, result, u, "SRI24", regions)
        name, n, total = verdict(claim, found, "b" if claim == "table1-encoding-pictures-loc" else "a")
        return name, f"{n}/{total}"
    run, contrasts, kind = ABSENCE[claim]
    lowest = 1.0
    for contrast in contrasts:
        table = study.cluster_table(study.test(run, contrast, kind, design, "SRI24", excluded=excluded), 3.0, "SRI24")
        lowest = min([lowest, *table.p_FWE])
    return ("not_reproduced" if lowest < 0.05 else "reproduced"), f"p {lowest:.2g}"


def _outcome_job(job):
    return outcome(_context["study"], *job)


def outcomes(study, claims, settings, processes=4):
    """outcome() for each claim (rows) and each setting, a dict name -> (design, excluded) (columns)."""
    _context["study"] = study
    jobs = [(c, *setting) for c in claims for setting in settings.values()]
    with get_context("fork").Pool(processes) as pool:
        out = pool.map(_outcome_job, jobs, chunksize=2)
    short = {"reproduced": "yes", "partially_reproduced": "part", "not_reproduced": "no"}
    cells = [f"{short[name]} ({detail})" for name, detail in out]
    n = len(settings)
    return pd.DataFrame([cells[i * n:(i + 1) * n] for i in range(len(claims))], index=claims, columns=list(settings))


def coverage(study, claim, radius=8.0):
    """How much of the sphere around each printed SRI24 peak is in the claim's group mask, and how
    many participants' own masks hold the peak voxel."""
    run, contrast, _, kind, regions = PRESENCE[claim]
    result = study.test(run, contrast, kind, "impulse", "SRI24")
    subjects = study.sample(run)
    if kind:
        g = study.groups(subjects, kind)
        subjects = list(g[g.notna()].index)
    masks = {s: np.isin(np.arange(result["mask"].size), study.runs[s, run]["spaces"]["SRI24"]["voxels"]) for s in subjects}
    mm = np.stack(np.meshgrid(*fm.GRID, indexing="ij")).reshape(3, -1)
    rows = []
    for name, _, sri, _ in regions:
        distance = np.linalg.norm(mm - np.array(sri, float)[:, None], axis=0)
        ball, centre = distance <= radius, int(distance.argmin())
        rows.append({"claim": claim, "region": name, "peak": sri, "analysed": int((ball & result["mask"].ravel()).sum()), "of": int(ball.sum()),
                     "peak in mask": bool(result["mask"].ravel()[centre]), "participants with the peak": f"{sum(bool(m[centre]) for m in masks.values())}/{len(masks)}"})
    return pd.DataFrame(rows)
'''
open(p,'w').write(s)
E
python $TMPDIR/edit1.py
cat > $TMPDIR/t_norm.py <<'E'
import falsememory as fm, numpy as np, time
t=time.time(); T=fm.load_templates(); print('templates',time.time()-t)
import zlib
for sp in ('SRI24','MNI'):
  for k in range(2):
    t=time.time(); b,a,mm,c=fm.normalisation_test(T[sp]['template'],T[sp]['affine'],k)
    print(sp,k,'before',np.percentile(b,[50,95]).round(2),'after',np.percentile(a,[50,95]).round(2),round(c,3),round(time.time()-t,1))
E
cat > $TMPDIR/t_run.py <<'E'
import falsememory as fm, time, resource
f=fm.list_files(); ev=fm.read_events(f)
t=time.time(); c=fm.clock_curve(f,ev,'sub-05','02',["hit","false_alarm"],["cor_rejec","omiss"]); print('clock',time.time()-t)
for k,v in c.items(): print(k,dict(zip(fm.SHIFTS.astype(int).tolist(),v.round(1).tolist())))
T=fm.load_templates(); T={'SRI24':T['SRI24'],'MNI':T['MNI']}
t=time.time(); r=fm.process_run(f,ev,T,'sub-05','02'); print('run',time.time()-t, r['dropped'],list(r['spaces']['SRI24']['betas']),list(r['spaces']['MNI']['betas']))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
export PYTHONPATH=. ; V=../../executed/stephan-otto-2017/.venv/bin/python
$V $TMPDIR/t_norm.py & $V $TMPDIR/t_run.py & wait
```

```
templates 7.093076229095459
SRI24 0 before [ 9.12 15.69] after [2.5  5.12] 0.998 4.0
SRI24 1 before [ 8.16 14.99] after [2.17 5.2 ] 0.998 3.9
MNI 0 before [ 9.68 16.01] after [2.51 6.03] 0.998 5.4
MNI 1 before [ 7.31 13.36] after [2.27 5.39] 0.998 5.7
clock 3.7719836235046387
contrast {-16: 2.1, -15: 2.1, -14: 2.3, -13: 2.6, -12: 2.9, -11: 3.2, -10: 3.6, -9: 3.9, -8: 4.1, -7: 4.3, -6: 4.3, -5: 4.4, -4: 4.5, -3: 4.7, -2: 4.8, -1: 4.8, 0: 4.6, 1: 4.4, 2: 4.3, 3: 4.2, 4: 4.0, 5: 3.8, 6: 3.7, 7: 3.6, 8: 3.7, 9: 3.8, 10: 3.8, 11: 3.8, 12: 3.7, 13: 3.7, 14: 3.7, 15: 3.7, 16: 3.8}
all trials {-16: 4.3, -15: 4.1, -14: 4.0, -13: 4.0, -12: 4.1, -11: 4.7, -10: 5.2, -9: 4.6, -8: 3.9, -7: 3.3, -6: 3.4, -5: 4.7, -4: 5.8, -3: 5.4, -2: 4.2, -1: 3.2, 0: 3.0, 1: 3.1, 2: 3.5, 3: 3.9, 4: 3.7, 5: 3.6, 6: 3.8, 7: 4.1, 8: 4.4, 9: 4.2, 10: 4.0, 11: 4.0, 12: 4.0, 13: 4.0, 14: 4.0, 15: 4.2, 16: 4.4}
run 21.750123023986816 5 ['impulse', '3.5 s', 'impulse, times as given', '3.5 s, times as given', 'impulse, -6 s', 'impulse, -5 s', 'impulse, -3 s', 'impulse, -2 s'] ['impulse', '3.5 s', 'impulse, times as given', '3.5 s, times as given']
1.434832
```

**Agent calls Bash**

```bash
cd entries/stephan-otto-2017; cat > $TMPDIR/t_clock.py <<'E'
import falsememory as fm, pickle, os
f=fm.list_files(); ev=fm.read_events(f)
C={"01":fm.clock_curves(f,ev,"01",["hit","omiss"],["cor_rejec","false_alarm"]),"02":fm.clock_curves(f,ev,"02",["hit","false_alarm"],["cor_rejec","omiss"])}
V={(s,r):fm.read_header(f,s,r).get_data_shape()[3] for s in fm.SUBJECTS for r in ("01","02")}
pickle.dump((C,V),open(os.environ['TMPDIR']+'/clock.pkl','wb'))
for r in C:
  for k,c in C[r].items():
    b=c.idxmax(axis=1); print(r,k,'mean peak',c.mean().idxmax(), dict(b.astype(int)))
    for n in (242,265,267):
      p=[s for s in fm.SUBJECTS if V[s,r]==n]
      if p: print('  ',n,len(p),c.loc[p].mean().idxmax(), c.loc[p].mean().loc[-12:4].round(2).tolist())
E
time PYTHONPATH=. ../../executed/stephan-otto-2017/.venv/bin/python $TMPDIR/t_clock.py
```

```
01 contrast mean peak -4.0 {'sub-01': np.int64(-4), 'sub-02': np.int64(-4), 'sub-03': np.int64(-4), 'sub-04': np.int64(-3), 'sub-05': np.int64(-4), 'sub-06': np.int64(-4), 'sub-07': np.int64(-4), 'sub-08': np.int64(-5), 'sub-09': np.int64(-5), 'sub-10': np.int64(-5), 'sub-11': np.int64(-5), 'sub-12': np.int64(-4), 'sub-13': np.int64(-4), 'sub-14': np.int64(12), 'sub-15': np.int64(-5), 'sub-16': np.int64(-5), 'sub-17': np.int64(-4), 'sub-18': np.int64(-4), 'sub-19': np.int64(-4), 'sub-20': np.int64(-5), 'sub-21': np.int64(-14), 'sub-22': np.int64(-4), 'sub-23': np.int64(-4), 'sub-24': np.int64(-4), 'sub-25': np.int64(-4), 'sub-26': np.int64(-5)}
   265 2 -5.0 [2.77, 2.84, 2.86, 2.83, 2.74, 3.25, 4.33, 5.14, 5.08, 4.18, 3.23, 2.67, 2.49, 2.38, 2.16, 2.04, 1.94]
   267 24 -4.0 [2.91, 2.88, 2.83, 2.82, 3.0, 3.85, 5.23, 6.4, 6.64, 5.87, 4.67, 3.79, 3.39, 3.12, 2.91, 2.75, 2.6]
01 all trials mean peak -4.0 {'sub-01': np.int64(2), 'sub-02': np.int64(-4), 'sub-03': np.int64(-4), 'sub-04': np.int64(-4), 'sub-05': np.int64(-4), 'sub-06': np.int64(-4), 'sub-07': np.int64(-4), 'sub-08': np.int64(-5), 'sub-09': np.int64(-9), 'sub-10': np.int64(15), 'sub-11': np.int64(-5), 'sub-12': np.int64(16), 'sub-13': np.int64(15), 'sub-14': np.int64(-3), 'sub-15': np.int64(14), 'sub-16': np.int64(-4), 'sub-17': np.int64(-3), 'sub-18': np.int64(12), 'sub-19': np.int64(-4), 'sub-20': np.int64(-4), 'sub-21': np.int64(-5), 'sub-22': np.int64(-4), 'sub-23': np.int64(-15), 'sub-24': np.int64(-8), 'sub-25': np.int64(-4), 'sub-26': np.int64(-15)}
   265 2 -4.0 [3.89, 3.86, 3.61, 3.65, 3.31, 3.0, 2.95, 4.21, 5.52, 5.17, 3.75, 3.12, 2.75, 2.82, 3.34, 3.56, 3.51]
   267 24 -4.0 [3.82, 3.97, 3.95, 3.97, 3.65, 3.47, 3.79, 4.54, 4.8, 4.24, 3.41, 2.9, 2.71, 2.81, 3.0, 3.0, 2.89]
02 contrast mean peak -3.0 {'sub-01': np.int64(-5), 'sub-02': np.int64(-3), 'sub-03': np.int64(-4), 'sub-04': np.int64(12), 'sub-05': np.int64(-2), 'sub-06': np.int64(-16), 'sub-07': np.int64(-6), 'sub-08': np.int64(-11), 'sub-09'
[... 11 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b6e3d6ba3b2f05434f3f6871e2610e12/dataviz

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

**Agent**

The figures stay as greyscale small multiples with no categorical colours, so no palette is needed. Now the notebook cells.

**Agent calls Bash**

```bash
cd entries/stephan-otto-2017; cat > $TMPDIR/edit2.py <<'E'
import json
P='reproduce_stephan_otto_2017.ipynb'; nb=json.load(open(P)); C=nb['cells']
def at(i): return next(k for k,c in enumerate(C) if c['id']==i)
def src(i): return ''.join(C[at(i)]['source'])
def put(i,s): C[at(i)]['source']=s.strip('\n').splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def after(i,new,kind,s,tags=None):
    c={'cell_type':kind,'id':new,'metadata':{'tags':tags} if tags else {},'source':s.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    C.insert(at(i)+1,c)

put('b6ae8de2','''
# Encoding: pictures against words. Recall: "with picture" against "without picture" answers. And, in both, all trials against the baseline.
clock = {"encoding": fm.clock_curves(files, events, "01", ["hit", "omiss"], ["cor_rejec", "false_alarm"]),
         "recall": fm.clock_curves(files, events, "02", ["hit", "false_alarm"], ["cor_rejec", "omiss"])}
curves = {"encoding, picture > word": clock["encoding"]["contrast"], "recall, 'with' > 'without' picture": clock["recall"]["contrast"],
          "encoding, all trials": clock["encoding"]["all trials"], "recall, all trials": clock["recall"]["all trials"]}
for name, c in curves.items():
    mean, best = c.mean(), c.idxmax(axis=1)
    print(f"{name}: mean T over participants by shift of the event times (s)")
    print("  " + "  ".join(f"{int(s):+d}:{mean[s]:.2f}" for s in c.columns if -10 <= s <= 6))
    print("  own best shift outside -5 to -3 s:", {s[4:]: int(b) for s, b in best.items() if not -5 <= b <= -3})
    print(f"  best shift of the mean curve {mean.idxmax():+.0f} s (T {mean.max():.2f}; as given {mean[0.0]:.2f}); participants whose own best "
          f"shift is -5 to -3 s: {int(best.between(-5, -3).sum())} of {len(best)}; within 1 s of 0: {int(best.between(-1, 1).sum())}")
''')
put('b210c4ab','''
fig, axes = plt.subplots(2, 2, figsize=(10, 5.6), sharex=True, sharey="row")
for ax, (name, c) in zip(axes.flat, curves.items()):
    ax.plot(c.columns, c.T.values, color="0.8", lw=0.7)
    ax.plot(c.columns, c.mean(), color="k", lw=2)
    ax.axvline(0, color="0.4", lw=0.8, ls=":")
    ax.set_title(name, fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
for ax in axes[1]:
    ax.set_xlabel("shift of the event times (s)")
for ax in axes[:, 0]:
    ax.set_ylabel("mean T of the 100 highest voxels", fontsize=9)
plt.tight_layout()
plt.show()
print("Grey: participants; black: mean. Plotted range:", {k: (round(float(c.min().min()), 2), round(float(c.max().max()), 2)) for k, c in curves.items()})
''')
after('b210c4ab','c10c4a01','markdown','''
Does one shift suit every run? The next cell splits the curves by run length and compares the shift
used, -4 s, with others, pairing the values of each participant.
''')
after('c10c4a01','c10c4a02','code','''
lengths = shape.set_index(["subject", "run"]).volumes
rows = []
for name, c in curves.items():
    run = "01" if name.startswith("encoding") else "02"
    groups = {"all": fm.SUBJECTS, **{str(n): [s for s in fm.SUBJECTS if lengths[s, run] == n] for n in (242, 265, 267)}}
    for group, who in groups.items():
        if not who:
            continue
        d = c.loc[who]
        row = {"curve": name, "volumes": group, "runs": len(who), "best shift of the mean": int(d.mean().idxmax()), **{f"T at {s:+d}": round(d.mean()[s], 2) for s in (-6, -5, -4, -3, -2, 0)}}
        for s in (-5, -3, 0):
            gain = d[-4.0] - d[float(s)]
            row[f"-4 over {s:+d}"] = f"{int((gain > 0).sum())}/{len(who)}" + (f", p {stats.ttest_1samp(gain, 0).pvalue:.1g}" if len(who) > 2 else "")
        rows.append(row)
print("Mean T by run length. '-4 over s': runs in which the T at -4 s is the higher, and the two-sided p of a paired t-test:")
print(pd.DataFrame(rows).to_string(index=False))
''',['sanity'])
put('f8b08571','PLACE clock')
rep('92fb42de','''short = volumes.idxmin()''','''print("Missing if 270 were collected:", {int(n): f"{270 - n} volumes = {(270 - n) * fm.TR:.0f} s" for n in sorted(volumes.unique())},
      f"; the shift of {-fm.EVENT_SHIFT:.0f} s is {-fm.EVENT_SHIFT / fm.TR:.0f} volumes; volumes used after dropping {fm.DROP_VOLUMES}:", {int(n): int(n - fm.DROP_VOLUMES) for n in sorted(volumes.unique())})
short = volumes.idxmin()''')
rep('7cb16b29','''print("Files that describe''','''print("Durations in the event files (s):", pd.concat(list(events.values())).duration.value_counts().to_dict())
print("Files that describe''')
after('7cb16b29','a0d17001','code','''
# How the dataset itself describes the two auditory sub-scores (O5).
described = json.loads(fm.fetch(files["participants.json"]["urls"][0]))
for column in ("LSHSaudit_items57", "LSHSvoice_items4910"):
    print(f"{column}: {described[column]['Description']}")
''',['sanity'])
rep('ebd93eed','''interval is shorter than the paper says.''','''interval is shorter than the paper says. All events have a duration of 3.5 s in the files. That is how
long an item was shown, and does not say what the authors entered in SPM, so it does not settle O1.
It does make 3.5 s a plausible reading. `participants.json` calls items 5 and 7 (the non-verbal score)
"related to auditory hallucinations" and items 4, 9 and 10 "related to verbal hallucinations". The
paper's "auditory hallucination proneness" is thus the dataset's own wording for the non-verbal score.''')
rep('ebd93eed','''paper's labels most often. It uses the paper's peaks and labels only, and no result of this attempt.''','''paper's labels most often. It uses the paper's peaks and labels only, and no result of this attempt.
Fitting the origin to the printed peaks can favour a match by label, O4 (a), slightly. O4 (b) goes by
distance and does not use the atlas.''')
after('ca512229','a0d17002','markdown','''
Does the normalisation work? The next cell deforms SPM's EPI template by a known affine and a smooth
warp, samples it on the grid of the study's images with noise, and normalises it back. Five
deformations are drawn, seeded by the entry's name.
''')
after('a0d17002','a0d17003','code','''
seed = zlib.crc32(b"stephan-otto-2017/normalisation-check")
for space in ("SRI24", "MNI"):
    for k in range(5):
        before, left, where, r = fm.normalisation_test(templates[space]["template"], templates[space]["affine"], seed + 1000 * k)
        printed = np.array([p[2 if space == "SRI24" else 3] for p in peaks if "Amygdala" in p[0]], float)
        near = np.array([np.linalg.norm(where - q[:, None], axis=0) <= 8 for q in printed]).any(0)
        print(f"{space}, deformation {k + 1}: error over the brain, median (95th percentile) {np.median(before):.1f} ({np.percentile(before, 95):.1f}) mm before and "
              f"{np.median(left):.1f} ({np.percentile(left, 95):.1f}) mm after; within 8 mm of the printed amygdala peaks {np.median(left[near]):.1f} mm after; template correlation {r:.3f}")
''',['sanity'])
rep('043566b8','import time\n','import time\nimport zlib\n')
rep('7b1139e4','''Each run is realigned, normalised to both templates, smoothed and modelled under both event
durations and both clocks.''','''Each run is realigned, normalised to both templates, smoothed and modelled under both event
durations and both clocks, and under impulses at four more shifts of the event times.''')
rep('7b1139e4','coefficient.','''coefficient. A second pass, in SRI24 space, keeps the paper's 263 volumes of each run in place of
dropping five.''')
rep('75075aef','study = gt.Study(people, runs, templates)','''study = gt.Study(people, runs, templates)
started = time.time()
runs263 = fm.process_all(files, events, {"SRI24": templates["SRI24"]}, list(runs), designs={"impulse": fm.DESIGNS["impulse"]}, drop=None)
study263 = gt.Study(people, runs263, templates)
print(f"second pass in {(time.time() - started) / 60:.1f} min; volumes dropped:", pd.Series([v["dropped"] for v in runs263.values()]).value_counts().to_dict())''')
after('75075aef','a0d17004','markdown','''
Two checks of the normalised images. Does each participant's mean image line up with the template,
also around the amygdala? And is each printed peak inside the voxels the group tests analyse?
''')
after('a0d17004','a0d17005','code','''
grid = np.stack(np.meshgrid(*fm.GRID, indexing="ij")).reshape(3, -1)
target = fm._read_at(templates["SRI24"]["template"], templates["SRI24"]["affine"], grid)
inside = target > 0.8 * spm.spm_global(target)
amygdala = np.min([np.linalg.norm(grid - np.array(p, float)[:, None], axis=0) for p in ((30, -1, -13), (-27, -4, -13))], 0) <= 20
images, rows = {}, []
for (s, r), v in sorted(runs.items()):
    entry = v["spaces"]["SRI24"]
    image = np.full(grid.shape[1], np.nan)
    image[entry["voxels"]] = entry["mean"]
    images[s, r] = image
    own = np.isfinite(image)
    both = own & amygdala
    rows.append({"subject": s, "run": r, "overlap": 2 * (own & inside).sum() / (own.sum() + inside.sum()), "r_amygdala": np.corrcoef(image[both], target[both])[0, 1],
                 "kept_amygdala": both.sum() / (amygdala & inside).sum()})
quality = pd.DataFrame(rows).set_index(["subject", "run"])
print("Over the 52 runs, in SRI24 space: overlap (Dice) of the analysed voxels with the template's brain; correlation with the template within 20 mm of the")
print("printed amygdala peaks; and analysed voxels there as a share of the template's brain voxels:")
print(quality.describe().loc[["min", "50%", "max"]].round(3).to_string())
print("lowest correlation around the amygdala:", quality.r_amygdala.nsmallest(4).round(3).to_dict())
order = quality.xs("01", level="run").r_amygdala.sort_values().index
shown = [*order[:3], order[13], order[-1]]
fig, axes = plt.subplots(2, 6, figsize=(12, 4.6))
views = (("y = -4 mm", lambda a: a.reshape(fm.GRID_SHAPE)[:, 36, :].T), ("z = -13 mm", lambda a: a.reshape(fm.GRID_SHAPE)[:, :, 19].T))
for row, (view, cut) in zip(axes, views):
    for ax, (name, image) in zip(row, [("template", target / spm.spm_global(target)), *[(s, images[s, "01"]) for s in shown]]):
        ax.imshow(cut(image), origin="lower", cmap="gray", vmin=0, vmax=1.8)
        ax.contour(cut(inside.astype(float)), levels=[0.5], colors="w", linewidths=0.8)
        ax.set_title(f"{name}, {view}", fontsize=8); ax.set_xticks([]); ax.set_yticks([])
plt.tight_layout()
plt.show()
print("Mean encoding images of the three participants with the lowest correlation around the amygdala, the median and the highest, with the template's brain outline:", shown)
print("scale 0 to 1.8 of the global mean; share of the analysed voxels of the images shown above the scale:", round(float(np.mean([np.nanmean(images[s, '01'][np.isfinite(images[s, '01'])] > 1.8) for s in shown])), 4))
''',['sanity'])
after('a0d17005','a0d17006','code','''
covered = pd.concat([gt.coverage(study, claim) for claim in gt.PRESENCE], ignore_index=True)
print("Voxels within 8 mm of each printed SRI24 peak that the group test analyses, and participants whose own mask holds the peak:")
print(covered.to_string(index=False))
print("peaks outside the group mask:", int((~covered["peak in mask"]).sum()), "of", len(covered), "; smallest share of a sphere analysed:", round(float((covered.analysed / covered.of).min()), 2))
''',['sanity'])
after('a0d17006','a0d17007','markdown','PLACE quality')
put('f1e34cab',src('f1e34cab').replace('''## Group tests

All readings are computed here and shown claim by claim below.''','''Choosing sub-23 by its map of pictures against words uses the data that the claims then test, so it is
mildly circular for table1-pictures-over-words. That claim is therefore also shown with sub-20 left
out. At recall four more pairs fit the subgroup sizes if sub-02's short run was kept. They are run
below too.

sub-13 has no WP trial. It is absent from every contrast with WP alone on one side. In P > W and
W > P, where WW and WP together are the words, it stays in, with WW alone as its word side.

## Group tests

All readings are computed here and shown claim by claim below. O4 (a) and (b), and every other
reading the claims file names, are in the claim's own section. The cell after this one shows how far
the choices of this attempt decide the outcomes.'''))
assert 'mildly circular' in src('f1e34cab')
after('432141ae','a0d17008','code','''
# The outcome of every fMRI claim, with the (a) readings of O1 to O5, under other choices of this attempt.
claims = [*gt.PRESENCE, *gt.ABSENCE]
run_of = {c: (gt.PRESENCE.get(c) or gt.ABSENCE[c])[0] for c in claims}
shifts = {f"{s:+.0f} s": ("impulse, times as given" if s == 0 else "impulse" if s == fm.EVENT_SHIFT else f"impulse, {s:+.0f} s", "assumed") for s in (-6, -5, -4, -3, -2, 0)}
print("Cells: yes, part or no (reproduced, partially, not), with the items found or, for a finding of absence, the lowest cluster FWE p.")
print("\\nBy the shift of the event times (-4 s is used):")
by_shift = gt.outcomes(study, claims, shifts)
by_shift["-4 s, 263 volumes"] = gt.outcomes(study263, claims, {"x": ("impulse", "assumed")})["x"]
print(by_shift.to_string())
print("\\nEncoding claims, by the run left out:")
print(gt.outcomes(study, [c for c in claims if run_of[c] == "01"], {", ".join(v): ("impulse", k) for k, v in gt.EXCLUDED["01"].items()}).to_string())
print("\\nRecall claims, by the two runs left out:")
by_pair = gt.outcomes(study, [c for c in claims if run_of[c] == "02"], {" + ".join(s[4:] for s in v): ("impulse", k) for k, v in gt.EXCLUDED["02"].items()})
print(by_pair.to_string())
print("subgroup sizes, imagery high/low, for each pair:", {" + ".join(s[4:] for s in v): "/".join(str(int((study.groups(study.sample("02", k), "imagery") == g).sum())) for g in (1, 0)) for k, v in gt.EXCLUDED["02"].items()})
''',['sanity'])
after('a0d17008','a0d17009','markdown','PLACE choices')
s=src('71dd8d5e'); 
rep('71dd8d5e','No random numbers are drawn anywhere.','Random numbers are drawn only in the test\nof the normalisation on made-up deformations; no result uses them.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git diff --stat; tail -c 50 reproduce_stephan_otto_2017.ipynb | xxd | tail -2; python $TMPDIR/edit2.py && git diff --stat .; sed -n '/^def main/,$p' ../../tools/entry.py | head -5; cd ../..; date -u; (time python tools/entry.py run entries/stephan-otto-2017) 2>&1 | tail -30; date -u
```

```
entries/stephan-otto-2017/falsememory.py | 113 ++++++++++++++++++++++++-------
 entries/stephan-otto-2017/grouptests.py  |  72 +++++++++++++++++++-
 2 files changed, 156 insertions(+), 29 deletions(-)
00000020: 666f 726d 6174 5f6d 696e 6f72 223a 2035  format_minor": 5
00000030: 0a7d                                     .}
 entries/stephan-otto-2017/falsememory.py           | 113 +++++++--
 entries/stephan-otto-2017/grouptests.py            |  72 +++++-
 .../reproduce_stephan_otto_2017.ipynb              | 279 ++++++++++++++++++---
 3 files changed, 403 insertions(+), 61 deletions(-)
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
    parser.add_argument("entry", type=Path, nargs="+",
Thu Dec 31 00:36:11 UTC 2026
        ax.imshow(cut(image), origin="lower", cmap="gray", vmin=0, vmax=1.8)
        ax.contour(cut(inside.astype(float)), levels=[0.5], colors="w", linewidths=0.8)
        ax.set_title(f"{name}, {view}", fontsize=8); ax.set_xticks([]); ax.set_yticks([])
plt.tight_layout()
plt.show()
[... 26 more lines not kept]
```

**Agent**

The pipeline ran, but one of my new cells misread the stored mean image, which covers the full grid. Before paying for another full run, I'll smoke-test all the new cells on made-up runs.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
P='entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'; s=open(P).read()
a='''    image = np.full(grid.shape[1], np.nan)\\n",\n    "    image[entry[\\"voxels\\"]] = entry[\\"mean\\"]\\n'''
assert s.count(a)==1
s=s.replace(a,'''    image = np.full(grid.shape[1], np.nan)\\n",\n    "    image[entry[\\"voxels\\"]] = entry[\\"mean\\"][entry[\\"voxels\\"]]\\n''')
open(P,'w').write(s)
E
python $TMPDIR/edit3.py
cat > $TMPDIR/smoke.py <<'E'
import matplotlib; matplotlib.use('Agg')
import json,os,sys,numpy as np
from scipy import ndimage
nb=json.load(open('reproduce_stephan_otto_2017.ipynb')); src={c['id']:''.join(c['source']) for c in nb['cells']}
g={}
exec(src['043566b8'],g)
exec(src['ca512229'],g)
fm,gt,ev=g['fm'],g['gt'],g['events']; rng=np.random.default_rng(0)
T=g['templates']; grid=np.stack(np.meshgrid(*fm.GRID,indexing='ij')).reshape(3,-1)
t=fm._read_at(T['SRI24']['template'],T['SRI24']['affine'],grid); vox=np.flatnonzero(t>0.8*g['spm'].spm_global(t))
names=list({**fm.DESIGNS,**fm.SHIFT_DESIGNS}); runs={}
for s in fm.SUBJECTS:
  for r in ('01','02'):
    _,n=fm.design(ev[s,r],-4,0,260,5); base={c:ndimage.gaussian_filter(rng.normal(size=fm.GRID_SHAPE),2).ravel()[vox].astype('f4') for c in n if n[c]}
    e=dict(voxels=vox,fit=1,mean=(t/t.max()).astype('f2'),betas={k:base for k in names},ar={k:0 for k in names})
    runs[s,r]=dict(trials=n,spaces={'SRI24':e,'MNI':e},signal=np.ones(9)*100,n_volumes=267,motion_mm=1)
g.update(runs=runs,study=gt.Study(g['people'],runs,T)); g['study263']=g['study']
g['counts']=None
for i in ('a0d17001','a0d17003','a0d17005','a0d17006','a0d17008'):
    print('=====',i); exec(src[i],g)
gt._context['study']=g['study']; print(gt._presence_job(("table1-encoding-pictures-loc","4 s earlier","assumed","impulse","SRI24",None,None,None)))
E
cd entries/stephan-otto-2017 && time PYTHONPATH=. ../../executed/stephan-otto-2017/.venv/bin/python $TMPDIR/smoke.py 2>&1 | cut -c1-260
```

```
OpenNeuro ds000203, snapshot 00001: 301 files listed in 13 s
SRI24: the atlas gives 37 of 41 printed peaks a label the paper gives them; others: [('Amygdala L', (-30, -7, -16), 'Background'), ('Caudate R', (6, 11, 2), 'Olfactory_R'), ('Caudate R', (9, -4, 14), 'LateralVentricle_R_y126'), ('Precentral L', (-30, -43, 50),
MNI: the atlas gives 30 of 41 printed peaks a label the paper gives them; others: [('Fusiform L', (-30, -73, -6), 'Occipital_Inf_L'), ('Lingual R/L', (-4, -89, -6), 'Calcarine_L'), ('Inf. parietal R', (49, -41, 59), 'Parietal_Sup_R'), ('Med. sup. frontal L', (

Printed SRI24 to MNI pairs: one affine transform fits them to a median of 0.7 mm; worst: [('Fusiform R', (24, -64, -13), (28, -72, -6), 6.7), ('Med. sup. frontal L', (-6, 23, 32), (6, 33, 27), 10.5), ('Precuneus R/L', (3, -73, 26), (-5, -67, 43), 7.4)]
This entry's template warp is a median of 2.8 mm (90th percentile 5.0) from the printed MNI coordinates
===== a0d17001
LSHSaudit_items57: Items 5 and 7 of the LSHS scale, related to auditory hallucinations
LSHSvoice_items4910: Items 4, 9, and 10 of the LSHS scale, related to verbal hallucinations
===== a0d17003
SRI24, deformation 1: error over the brain, median (95th percentile) 7.4 (13.7) mm before and 2.3 (5.7) mm after; within 8 mm of the printed amygdala peaks 1.6 mm after; template correlation 0.997
SRI24, deformation 2: error over the brain, median (95th percentile) 9.1 (14.9) mm before and 2.5 (6.1) mm after; within 8 mm of the printed amygdala peaks 1.8 mm after; template correlation 0.998
SRI24, deformation 3: error over the brain, median (95th percentile) 6.0 (14.3) mm before and 2.9 (5.5) mm after; within 8 mm of the printed amygdala peaks 2.4 mm after; template correlation 0.997
SRI24, deformation 4: error over the brain, median (95th percentile) 8.5 (13.1) mm before and 2.4 (6.6) mm after; within 8 mm of the printed amygdala peaks 2.3 mm after; template correlation 0.998
SRI24, deformation 5: error over the brain, median (95th perce
[... 123 more lines not kept]
```

**Agent**

All the new cells run. Now the full run, about 17 minutes since it reprocesses every scan.

**Agent calls Bash**

```bash
cd  (time python tools/entry.py run entries/stephan-otto-2017) 2>&1 | tail -8; python $TMPDIR/dump.py executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb 20000 > $TMPDIR/nb2.txt; cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
for c in nb['cells']:
    if c['id'] in sys.argv[1:]:
        print('=====',c['id']); 
        for o in c.get('outputs',[]): print(''.join(o.get('text',[])),end='')
E
python $TMPDIR/show.py b6ae8de2 b210c4ab c10c4a02 92fb42de a0d17005 a0d17006 a0d17008 a41e2ada; date -u
```

```
Installed kernelspec registry-stephan-otto-2017 in executed/stephan-otto-2017/.venv/share/jupyter/kernels/registry-stephan-otto-2017
pass  reproduce_stephan_otto_2017.ipynb  (850 s)

real	14m16.019s
user	45m56.714s
sys	2m45.145s
===== b6ae8de2
encoding, picture > word: mean T over participants by shift of the event times (s)
  -10:2.84  -9:2.82  -8:2.98  -7:3.80  -6:5.16  -5:6.30  -4:6.52  -3:5.74  -2:4.56  -1:3.71  +0:3.32  +1:3.07  +2:2.86  +3:2.70  +4:2.55  +5:2.39  +6:2.28
  own best shift outside -5 to -3 s: {'14': 12, '21': -14}
  best shift of the mean curve -4 s (T 6.52; as given 3.32); participants whose own best shift is -5 to -3 s: 24 of 26; within 1 s of 0: 0
recall, 'with' > 'without' picture: mean T over participants by shift of the event times (s)
  -10:2.58  -9:2.64  -8:2.74  -7:2.88  -6:3.07  -5:3.24  -4:3.39  -3:3.48  -2:3.45  -1:3.33  +0:3.16  +1:2.98  +2:2.81  +3:2.68  +4:2.63  +5:2.65  +6:2.69
  own best shift outside -5 to -3 s: {'04': 12, '05': -2, '06': -16, '07': -6, '08': -11, '09': 0, '10': 14, '14': 15, '15': 2, '16': 0, '17': 9, '18': -1, '19': -7, '20': -2, '21': -16, '22': 16, '25': -1, '26': -16}
  best shift of the mean curve -3 s (T 3.48; as given 3.16); participants whose own best shift is -5 to -3 s: 8 of 26; within 1 s of 0: 4
encoding, all trials: mean T over participants by shift of the event times (s)
  -10:3.92  -9:3.95  -8:3.63  -7:3.43  -6:3.73  -5:4.52  -4:4.85  -3:4.32  -2:3.43  -1:2.92  +0:2.71  +1:2.81  +2:3.02  +3:3.04  +4:2.94  +5:2.90  +6:2.90
  own best shift outside -5 to -3 s: {'01': 2, '09': -9, '10': 15, '12': 16, '13': 15, '15': 14, '18': 12, '23': -15, '24': -8, '26': -15}
  best shift of the mean curve -4 s (T 4.85; as given 2.71); participants whose own best shift is -5 to -3 s: 16 of 26; within 1 s of 0: 0
recall, all trials: mean T over participants by shift of the event times (s)
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit4.py <<'E'
p='entries/stephan-otto-2017/falsememory.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('''    stronger, and the varied trial intervals (5.4 to 8.0 s) tell a shift from the same shift plus one trial.
''','''    stronger, and the varied trial intervals (5.4 to 8.0 s) tell a shift from the same shift plus one trial.

    Both are fitted with events of 3.5 s, the time an item was shown, and again ("..., impulse") with
    impulses. An event of 3.5 s has its middle 1.75 s after its onset, so the best shift of an impulse
    is later by about that much, and the shift found depends on how long the response is taken to last.
''')
rep('''    for name, sets, c in (("contrast", (more, less), np.array([1.0, -1.0])), ("all trials", ([*more, *less],), np.array([1.0]))):
        values = []''','''    questions = (("contrast", (more, less), np.array([1.0, -1.0])), ("all trials", ([*more, *less],), np.array([1.0])))
    for (name, sets, c), duration in ((q_, d) for d in (STIMULUS_S, 0.0) for q_ in questions):
        values = []''')
rep('''isin(kinds)] + shift, STIMULUS_S, n, TR)[:, 0]
                          for''','''isin(kinds)] + shift, duration, n, TR)[:, 0]
                          for''')
rep('''        out[name] = np.array(values)''','''        out[name if duration else name + ", impulse"] = np.array(values)''')
open(p,'w').write(s)
E
python $TMPDIR/edit4.py; cd entries/stephan-otto-2017; time PYTHONPATH=. ../../executed/stephan-otto-2017/.venv/bin/python $TMPDIR/t_clock.py | grep -v "^   242" | sed 's/np.int64//g'
```

```
01 contrast mean peak -4.0 {'sub-01': (-4), 'sub-02': (-4), 'sub-03': (-4), 'sub-04': (-3), 'sub-05': (-4), 'sub-06': (-4), 'sub-07': (-4), 'sub-08': (-5), 'sub-09': (-5), 'sub-10': (-5), 'sub-11': (-5), 'sub-12': (-4), 'sub-13': (-4), 'sub-14': (12), 'sub-15': (-5), 'sub-16': (-5), 'sub-17': (-4), 'sub-18': (-4), 'sub-19': (-4), 'sub-20': (-5), 'sub-21': (-14), 'sub-22': (-4), 'sub-23': (-4), 'sub-24': (-4), 'sub-25': (-4), 'sub-26': (-5)}
   265 2 -5.0 [2.77, 2.84, 2.86, 2.83, 2.74, 3.25, 4.33, 5.14, 5.08, 4.18, 3.23, 2.67, 2.49, 2.38, 2.16, 2.04, 1.94]
   267 24 -4.0 [2.91, 2.88, 2.83, 2.82, 3.0, 3.85, 5.23, 6.4, 6.64, 5.87, 4.67, 3.79, 3.39, 3.12, 2.91, 2.75, 2.6]
01 all trials mean peak -4.0 {'sub-01': (2), 'sub-02': (-4), 'sub-03': (-4), 'sub-04': (-4), 'sub-05': (-4), 'sub-06': (-4), 'sub-07': (-4), 'sub-08': (-5), 'sub-09': (-9), 'sub-10': (15), 'sub-11': (-5), 'sub-12': (16), 'sub-13': (15), 'sub-14': (-3), 'sub-15': (14), 'sub-16': (-4), 'sub-17': (-3), 'sub-18': (12), 'sub-19': (-4), 'sub-20': (-4), 'sub-21': (-5), 'sub-22': (-4), 'sub-23': (-15), 'sub-24': (-8), 'sub-25': (-4), 'sub-26': (-15)}
   265 2 -4.0 [3.89, 3.86, 3.61, 3.65, 3.31, 3.0, 2.95, 4.21, 5.52, 5.17, 3.75, 3.12, 2.75, 2.82, 3.34, 3.56, 3.51]
   267 24 -4.0 [3.82, 3.97, 3.95, 3.97, 3.65, 3.47, 3.79, 4.54, 4.8, 4.24, 3.41, 2.9, 2.71, 2.81, 3.0, 3.0, 2.89]
01 contrast, impulse mean peak -3.0 {'sub-01': (-3), 'sub-02': (-2), 'sub-03': (-3), 'sub-04': (-2), 'sub-05': (-2), 'sub-06': (-2), 'sub-07': (-3), 'sub-08': (-3), 'sub-09': (-3), 'sub-10': (-3), 'sub-11': (-3), 'sub-12': (-2), 'sub-13': (-3), 'sub-14': (15), 'sub-15': (-3), 'sub-16': (-3), 'sub-17': (-2), 'sub-18': (-3), 'sub-19': (-3), 'sub-20': (-3), 'sub-21': (-2), 'sub-22': (-2), 'sub-23': (-2), 'sub-24': (-3), 'sub-25': (-2), 'sub-26': (-3)}
   265 2 -3.0 [2.09, 2.56, 2.57, 2.66, 2.74, 2.65, 2.68, 3.46, 4.64, 5.34, 4.97, 3.83, 3.0, 2.54, 2.5, 2.28, 2.08]
   267 24 -3.0 [2.66, 2.88, 2.88, 2.89, 2.87, 2.82, 3.06, 4.11, 5.58, 6.58, 6.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit5.py <<'E'
import json,re,textwrap
P='entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'; nb=json.load(open(P)); C=nb['cells']
B={c['id']:c for c in C}
src=lambda i:''.join(B[i]['source'])
def put(i,s): B[i]['source']=s.strip('\n').splitlines(True)
def rep(i,a,b):
    s=src(i)
    pat=r'\s+'.join(map(re.escape,a.split())) if B[i]['cell_type']=='markdown' else re.escape(a)
    assert len(re.findall(pat,s))==1,(i,a,len(re.findall(pat,s))); put(i,re.sub(pat,lambda m:b,s))
wrap=lambda s:'\n\n'.join(textwrap.fill(' '.join(p.split()),100,break_long_words=False,break_on_hyphens=False) for p in s.strip().split('\n\n'))
def rewrap(i): put(i,wrap(src(i)))
# clock cells
rep('b6ae8de2','''          "encoding, all trials": clock["encoding"]["all trials"], "recall, all trials": clock["recall"]["all trials"]}
''','''          "encoding, all trials": clock["encoding"]["all trials"], "recall, all trials": clock["recall"]["all trials"]}
curves.update({f"{name}, impulse": clock[run][f"{question}, impulse"] for name, run, question in
               zip(list(curves), ("encoding", "recall") * 2, ("contrast", "contrast", "all trials", "all trials"))})
print("Events of 3.5 s, the time an item was shown, unless the name says impulse.\\n")
''')
rep('b6ae8de2','''f"shift is -5 to -3 s: {int(best.between(-5, -3).sum())} of {len(best)}; within''','''f"shift is -5 to -3 s: {int(best.between(-5, -3).sum())} of {len(best)}; -3 or -2 s: {int(best.between(-3, -2).sum())}; within''')
rep('b210c4ab','zip(axes.flat, curves.items())','zip(axes.flat, list(curves.items())[:4])')
rep('b210c4ab','''    ax.plot(c.columns, c.mean(), color="k", lw=2)
''','''    ax.plot(c.columns, c.mean(), color="k", lw=2, label="mean, events of 3.5 s")
    ax.plot(c.columns, curves[name + ", impulse"].mean(), color="k", lw=1.5, ls="--", label="mean, impulses")
''')
rep('b210c4ab','plt.tight_layout()','axes[0, 1].legend(fontsize=8, frameon=False)\nplt.tight_layout()')
rep('b210c4ab','print("Grey: participants; black: mean. Plotted range:"','print("Grey: participants, events of 3.5 s. Range of the participants\' values:"')
rep('c10c4a02','in ("all") if','') if 0 else None
rep('f590eab0','''below moves the event times in steps of 1 s, fits an impulse HRF model at each step, and averages
the T of the 100 highest voxels in the back of the brain. For recall it contrasts "with picture" and
"without picture" answers.''','''below moves the event times in steps of 1 s, fits an HRF model at each step, and averages the T of
the 100 highest voxels in the back of the brain. For recall it contrasts "with picture" and "without
picture" answers. That contrast is weak, so the cell also fits the response to all trials together,
which is stronger. Each is fitted with events of 3.5 s, the time an item was shown, and with impulses.''')
put('f8b08571',wrap('''
The files' event times are too late for the images. With events of 3.5 s, the encoding contrast and the
encoding response to all trials are both highest with the event times 4 s earlier. In the contrast
24 of 26 participants have their own best shift at -5 to -3 s, and all 26 have a higher T at -4 s than
with the times as given. The model already contains the haemodynamic delay, so this is not a slow response.

At recall the contrast settles nothing. Its mean peaks at -3 s and is nearly flat, and -4 s is no
better than the times as given (p = 0.2). The response to all trials does settle it for the group. It
peaks at -4 s in the 11 runs of 265 volumes and in the 14 of 267, and is higher at -4 s than as
given in 24 of 26 participants. Single participants are not settled, as 14 of 26 have their own
best shift at -5 to -3 s.

The size of the offset depends on how long the response is taken to last. With impulses the mean curves
peak 1 to 3 s earlier than the files' times, since an impulse stands for the middle of a longer
response. This entry reads the clock with events of 3.5 s, because that is how long items were shown,
and so uses 4 s, or two volumes. That is an assumption. The same 4 s is used with the impulse
model of O1 (a), where the images fit better at 2 to 3 s. The section "Group tests" shows every image
claim at shifts from -6 to 0 s.

The volume counts do not explain the offset. If 270 volumes were collected, runs of 267 lack three (6 s)
and runs of 265 lack five (10 s), not two. The cause is unknown. Five more volumes are dropped here,
which with the two assumed missing makes the seven of the Methods. That leaves 262 or 260 volumes, not
263, so a variant keeps 263. Results with the times as given are shown for every claim.

### Volumes, left-out runs and other checks

The Methods say 270 volumes were collected and the first seven discarded.
'''))
# figure scale
rep('a0d17005','images[s, r] = image\n','images[s, r] = image / np.nanmedian(image)\n')
rep('a0d17005','target / spm.spm_global(target)','target / np.median(target[inside])')
s=src('a0d17005').replace('vmax=1.8','vmax=1.6').replace('scale 0 to 1.8 of the global mean','scale 0 to 1.6 of each image\'s median').replace('> 1.8)','> 1.6)'); put('a0d17005',s)
put('a0d17007',wrap('''
The normalisation removes most of a known deformation, from a median of 6 to 10 mm down to 2 to 3 mm, and
to 3 mm or less around the amygdala. The participants' images overlap the template's brain closely
(Dice 0.94 or more). Around the amygdala the match in contrast is moderate (median correlation 0.65) and
is lowest in sub-21 (0.46 and 0.47). All 43 printed peaks lie inside the group masks, and the voxels
within 8 mm of the printed amygdala peaks are all analysed. So a region that is not found below was
tested. The least covered peak is the left middle temporal one of WW > PP, with 49 of 81 voxels, which
can make a cluster there smaller.
'''))
put('a0d17009',wrap('''
What this shows. The outcomes that hold at every shift from -5 to -2 s, with 263 volumes, and with every
choice of left-out runs are the failures table2-imagery-wp-ww, table2-imagery-wp-pp, table4-imagery-pp-ww
and table4-imagery-wp-pp, and the findings of absence table1-encoding-words-none,
table1-false-memory-none-over-ww, encoding-hallucination-none, table3-recall-ww-none,
table4-imagery-correct-none, recall-hallucination-none and recall-delusion-none.

The others depend on the shift. At -3 s, where impulses fit the encoding contrast best, the lateral
occipital complex and WW > PP are found in full, W > P in part, and table2-imagery-correct-none and
encoding-delusion-none hold. But P > W gives three of four regions, and table3-recall-false-none fails
(p = 0.014). At -5 s most findings of Tables 1 and 3 are lost.

table3-recall-pp-pw is the least stable. It gives 0 of 5 at -5 and -2 s, 1 of 5 at -4 s and 3 of 5 at -3
s. It gives 0 of 5 when 263 volumes are kept. Of the six pairs of left-out runs, one gives 3 of 5, two
give 1 of 5 and three give none. table3-recall-pp-ww is partial under all six pairs.
'''))
# conclusions
S='This rests on the sum of the two auditory scores, which the claims file lets decide and which is very probably not the score the paper used (see table5-other-response-times). With the non-verbal score the claim would be '
R={}
def res(i,head,new=None,tail=''):
    t=' '.join(src(i).split())
    m=re.match(r'(\*\*Result: [a-z ]+\.\*\*)(.*)',t); assert m,i
    put(i,wrap(m.group(1)+(' '+head if head else '')+m.group(2)+(' '+tail if tail else '')))
res('d821c7ff','',tail='Among other shifts of the event times it is found in full at -2 s and in part (3 of 4) at -5 and -3 s. sub-23 was left out for how unlike the others its map of this contrast is, which is mildly circular here. With sub-20 left out in its place all four regions are found as well.')
res('e3bf1876','',tail='With impulses at -3 or -2 s in place of -4 s, one of the two is found.')
put('3a6ea253',src('3a6ea253').replace('Under the deciding readings the left cluster','One side counts, the right one, and only under reading (a) of "bilateral". Under the deciding readings the left cluster'))
res('3a6ea253','',tail='It would also be reproduced with impulses at -3 or -2 s in place of -4 s.')
res('a64e35db','',tail='With impulses at -3 s in place of -4 s all four are found too, and at -5 s none is.')
res('c6d441de','',tail='With impulses, both regions are found at a shift of -2 s and neither at -5, -4 or -3 s.')
res('52adb531',S+'reproduced.',tail='With impulses at -5, -3 or -2 s in place of -4 s no cluster passes either.')
res('410a936d',S+'partially reproduced, with one of four regions.')
res('9b06fff9',S+'reproduced.',tail='With impulses at -5, -3 or -2 s in place of -4 s no cluster passes either. A p this close to 0.05 could also move with the differences between this port and SPM8.')
res('a2c3c71f',S+'partially reproduced, with two of five regions, and with events of 3.5 s as well it would be reproduced under O4 (b).')
res('8e744e21','',tail='It also rests on small choices of this attempt. With 263 volumes kept in place of 262 none is found. At a shift of -3 s three of five are, and at -5 or -2 s none. Over the six pairs of left-out runs that fit the paper, one gives three, two give one and three give none. The differences between this port and SPM8 could move a p of 0.0495 as well.')
res('15e5431c','',tail='All six pairs of left-out runs that fit the paper give a partial result, as do shifts of -3 and -2 s and 263 volumes. At -5 s nothing is found.')
res('f151287e','',tail='This depends on the shift of the event times. With impulses at -3 s in place of -4 s a cluster passes (p = 0.014) and the claim would fail; at -5 and -2 s none does.')
res('1bdfc86f','',tail='The amygdala and occipital peaks lie inside the voxels tested.')
res('bf619e3a','',tail='The dataset points the same way, since `participants.json` calls these items "related to auditory hallucinations" and the verbal ones "related to verbal hallucinations".')
rep('435fce68','','' ) if 0 else None
# header + summary
rep('71dd8d5e','so the sum still decides.','so the sum still decides. The sum is very probably not what the paper used, and four outcomes turn on it.')
rep('71dd8d5e','Two more choices are assumptions of this attempt, and both are also run the other way.','Two more choices are assumptions of this attempt, and both are also run in other ways.')
s=src('7cfec2d5')
for c in ('table3-recall-pp-ww | partially reproduced','table3-recall-false-none | reproduced'):
    assert f'| {c} | no |' in s; s=s.replace(f'| {c} | no |',f'| {c} | yes |')
put('7cfec2d5',s)
rep('7cfec2d5','The paper states neither detail, and the claims file lets the impulse model and the sum decide.','''The paper states neither detail, and the claims
file lets the impulse model and the sum decide.

The shift of the event times matters as much. That the files' times are too late is clear. By how much
is not, since impulses fit best 1 to 3 s earlier and events of 3.5 s fit best 4 s earlier. The table after
"Group tests" gives every image claim at each shift, for 263 volumes, and for each choice of left-out runs.''')
rep('7cfec2d5','The table gives the outcomes of the image claims that use the score, with only the score changed.','''The dataset itself calls the non-verbal items
"related to auditory hallucinations". The sum is therefore very probably not the paper's score, and the
four outcomes that differ in this table should be read with that in mind. It gives the outcomes of the
image claims that use the score, with only the score changed.''')
rep('7cfec2d5','- Event times are used 4 s earlier than the files give them.','''- Event times are used 4 s earlier than the files give them, and 262 or 260 volumes are kept where the
  paper has 263. Both are assumptions, shown under other choices.
- Realignment uses linear interpolation, and normalisation starts from the centres of mass. Results near
  a threshold, such as p = 0.0495 and 0.030, could change with these.
- The origin of the SRI24 atlas is set by the paper's printed peaks, which can favour a match by label
  slightly.''')
rep('7cfec2d5','- Contrasts with false memories have one participant fewer than the paper\'s, as sub-13 has none.','''- Contrasts with false memories have one participant fewer than the paper's, as sub-13 has none. In P > W
  and W > P, sub-13 stays in with WW alone as its word side.''')
rep('7cfec2d5','The events fit the images best when moved 3 to 4 s earlier.','''The events fit the images best when moved 4 s earlier
  if a response lasts the 3.5 s of an item, and 1 to 3 s earlier if it is brief.''')
rep('7cfec2d5','- The event files have no trial response times,','- The event files give every event a duration of 3.5 s. They have no trial response times,')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
assert 'PLACE' not in open(P).read()
E
python $TMPDIR/edit5.py && python - <<'E'
import json
nb=json.load(open('entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
for c in nb['cells']:
    if c['id'] in ('71dd8d5e','ebd93eed','7cfec2d5','3a6ea253','8e744e21','f1e34cab'): print('==',c['id']);print(''.join(c['source'])[-3800:])
    if '—' in ''.join(c['source']) or 'rather' in ''.join(c['source']).lower(): print('STYLE',c['id'])
E
(time python tools/entry.py run entries/stephan-otto-2017) 2>&1 | tail -5; python $TMPDIR/show.py b6ae8de2 b210c4ab c10c4a02 a0d17003 a0d17005; date -u
```

```
== 71dd8d5e
ures: a functional magnetic resonance imaging study
in healthy participants. PLoS ONE 12(1): e0169551.
[doi:10.1371/journal.pone.0169551](https://doi.org/10.1371/journal.pone.0169551). The claims file
was written from the full text, which is open access. This attempt used the same text.

Dataset. [OpenNeuro ds000203](https://openneuro.org/datasets/ds000203/versions/00001), snapshot
00001 (doi:10.18112/openneuro.ds000203.v00001). It is the only published snapshot, so there was no
other to choose. It holds the questionnaire and recall scores, the events, and the fMRI of 26
participants for the encoding run (run-01) and the recall run (run-02). Files are listed with the
archive's anonymous API at the pinned snapshot and read into memory.

Outside inputs. SPM8's EPI template and grey matter prior (GitHub `spm/spm8`), the SRI24 atlas
images and SRI24/TZO labels (GitHub `muschellij2/sri24`), and the AAL labels in MNI space (GIN,
`aal_for_SPM12`). `falsememory.py` gives commits and addresses.

Method. SPM8 runs under MATLAB, so `spmlike.py` ports the parts of it the Methods name: realignment,
the old normalisation, smoothing, the first-level model with AR(1), the group t-tests and the
random-field cluster p-values. Random numbers are drawn only in the test
of the normalisation on made-up deformations; no result uses them.
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,base64,os
nb=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
for c in nb['cells']:
    if c['id'] in('b210c4ab','a0d17005'):
        for o in c['outputs']:
            d=o.get('data',{}).get('image/png')
            if d: open(os.environ['TMPDIR']+'/'+c['id']+'.png','wb').write(base64.b64decode(d))
E
python - <<'E'
import re
s=open('/tmp/claude-1001/nb.txt').read()
E
python tools/entry.py check entries/stephan-otto-2017 2>&1 | tail -15
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b210c4ab.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a0d17005.png"
}
```

```
0 error(s)
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  git log -1 --format=%ad --date=iso; cat > $TMPDIR/edit6.py <<'E'
import json,re,textwrap,os
exec(open(os.environ['TMPDIR']+'/edit5.py').read().split('# clock cells')[0])
rep('a0d17005','ax.set_title(f"{name}, {view}", fontsize=8)','ax.set_facecolor("k"); ax.set_title(f"{name}, {view}", fontsize=8)')
old=src('f8b08571'); i=old.index('The size of the offset depends'); j=old.index('The volume counts do not')
new=wrap('''
The size of the offset depends on how long the response is taken to last, and the images do not say. An
impulse stands for the middle of a longer response, so with impulses the mean curves peak later, at -3
to -1 s. The two models fit about equally well at their own best shifts (T of 6.52 and 6.48 for the encoding
contrast, 4.31 and 4.39 for all trials at recall). With impulses at recall, -4 s is no better than the
times as given (all trials, 10 of 26 participants). An offset of two volumes with a response of 3.5 s,
and one of one volume with a brief response, are both possible.

This entry reads the clock with events of 3.5 s, because that is how long items were shown, and so uses
4 s, or two volumes. That is an assumption, made before the group tests and kept. The same 4 s is used
with the impulse model of O1 (a), which fits better at -3 to -2 s. The section "Group tests" shows every
image claim at shifts from -6 to 0 s.
''')
put('f8b08571',old[:i]+new+'\n\n'+old[j:])
rep('a0d17009','At -5 s most findings of Tables 1 and 3 are lost.','At -2 s, where impulses fit the response to all trials best, W > P gives one region of two, WP > PP both, WW > PP three of four, and the lateral occipital complex and all findings of absence hold. At -5 s several findings of Tables 1 and 3 are lost.')
rewrap('a0d17009')
# reflow paragraphs touched
def reflow(i,starts):
    ps=src(i).split('\n\n'); n=0
    for k,p in enumerate(ps):
        if any(p.startswith(x) for x in starts): ps[k]=wrap(p); n+=1
    assert n==len(starts),(i,n); put(i,'\n\n'.join(ps))
reflow('71dd8d5e',['Method.','This attempt asked'])
reflow('ebd93eed',['What these checks','The paper prints'])
reflow('f590eab0',['Do the event times'])
rep('7cfec2d5','since impulses fit best 1 to 3 s earlier and events of 3.5 s fit best 4 s earlier.','since impulses fit best 1 to 3 s earlier and events of 3.5 s fit best 4 s earlier, and equally well. With impulses at -2 s, three claims of Tables 1 and 2 that fail here would be reproduced (table1-false-memory-over-pp, table2-imagery-correct-none and encoding-delusion-none), and table3-recall-pp-pw would fail.')
reflow('7cfec2d5',['The shift of the event','Which auditory score','Two open details'])
rep('7cfec2d5','They have no trial response times, no encoding answers and no description of their\n  labels.','They have no trial response\n  times, no encoding answers and no description of their labels.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/stephan-otto-2017/falsememory.py'; s=open(p).read()
a=s.index('- Assumption, EVENT_SHIFT:'); b=s.index('- Standard choices that')
s=s[:a]+'''- Assumption, EVENT_SHIFT: the event times are used 4 s earlier than the files give them, as if two
  volumes were missing before the first stored one. The images fit events of 3.5 s best there, and
  impulses 1 to 3 s earlier (the notebook's cell `finding-event-clock`), so the size of the shift is
  not settled. The analysis with other shifts, and with the times as given, is run as well.
- Assumption, DROP_VOLUMES: five, which with the two taken as missing makes the seven of the Methods.
  A variant keeps the paper's 263 volumes.
'''+s[b:]
open(p,'w').write(s)
E
python $TMPDIR/edit6.py
cat > $TMPDIR/rec.py <<'E'
import yaml,re,textwrap
P='attempts/stephan-otto-2017-01.yaml'; raw=open(P).read(); d=yaml.safe_load(raw)
class D(yaml.SafeDumper): pass
def dump(x): return yaml.dump(x,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
print('roundtrip identical:',dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}
S='This rests on the sum of the two auditory scores, which the claims file lets decide and which is very probably not the score the paper used (table5-other-response-times). With the non-verbal score the claim would be '
shiftq='Question for the authors: how far are the event times from the first stored volume?'
T={
'table1-pictures-over-words':('','Among other shifts of the event times it is found in full at -2 s and in part (3 of 4) at -5 and -3 s. With sub-20 left out in place of sub-23 all four regions are found as well.'),
'table1-words-over-pictures':('','With impulses at -3 or -2 s in place of -4 s, one of the two is found.'),
'table1-encoding-pictures-loc':('One side counts, the right one, and only under reading (a) of "bilateral".','It would also be reproduced with impulses at -3 or -2 s in place of -4 s.'),
'table1-encoding-words-over-pictures':('','With impulses at -3 s in place of -4 s all four are found too, and at -5 s none is.'),
'table1-false-memory-over-pp':('','With impulses, both regions are found at a shift of -2 s and neither at -5, -4 or -3 s.'),
'table2-imagery-correct-none':(S+'reproduced.','With impulses at -5, -3 or -2 s in place of -4 s no cluster passes either.'),
'table2-imagery-wp-ww':('','The amygdala and occipital peaks lie inside the voxels tested.'),
'table2-imagery-wp-pp':(S+'partially reproduced, with one of four regions.',''),
'encoding-delusion-none':(S+'reproduced.','With impulses at -5, -3 or -2 s in place of -4 s no cluster passes either. A p this close to 0.05 could also move with the differences between this port and SPM8.'),
'table3-recall-pp-pw':('','It also rests on small choices of this attempt. With 263 volumes kept in place of 262 none is found. At a shift of -3 s three of five are, and at -5 or -2 s none. Over the six pairs of left-out runs that fit the paper, one gives three, two give one and three give none. The differences between this port and SPM8 could move a p of 0.0495 as well.'),
'table3-recall-pp-ww':('','All six pairs of left-out runs that fit the paper give a partial result, as do shifts of -3 and -2 s and 263 volumes. At -5 s nothing is found.'),
'table3-recall-false-none':('','This depends on the shift of the event times. With impulses at -3 s in place of -4 s a cluster passes (p = 0.014) and the claim would fail; at -5 and -2 s none does.'),
'table4-imagery-wp-ww':(S+'partially reproduced, with two of five regions, and with events of 3.5 s as well it would be reproduced under O4 (b).',''),
'table5-other-response-times':('','The dataset points the same way: participants.json calls these items "related to auditory hallucinations" and the verbal ones "related to verbal hallucinations".'),
}
for c,(h,t) in T.items():
    o=O[c]; n=o['notes']
    if t:
        m=re.search(r'(A reader answered this attempt|Question for the authors)',n)
        k=m.start() if m else len(n)
        n=(n[:k].rstrip()+' '+t+' '+n[k:]).strip()
    o['notes']=(h+' ' if h else '')+n
SH='Assumption (O6): event times are used 4 s earlier than the files give them, and five more volumes are dropped. The images fit events of 3.5 s, the time an item was shown, best at that shift, at encoding and at recall (finding-event-clock). They fit impulses best 1 to 3 s earlier than the files\' times, and equally well, so the size of the shift is not settled. Outcomes at shifts of -6 to 0 s, and with the paper\'s 263 volumes kept, are in the notebook.'
for o in d['outcomes']:
    dv=o.get('deviations',[])
    for i,x in enumerate(dv):
        if x.startswith('Event times are used 4 s earlier'): dv[i]=SH
        elif x.startswith('Assumption, the runs left out.') and 'at encoding; sub-23' in x:
            dv[i]=x+" Choosing it by that map uses the data under test, which is mildly circular for table1-pictures-over-words."
        elif x.startswith('Assumption, the runs left out.'):
            dv[i]=x.replace('leave few pairs; sub-02 (run cut short) and sub-21 are assumed, with sub-02 and sub-24 as the variant.','leave six pairs. sub-02 (run cut short) and sub-21 are assumed, on weak evidence. The other five pairs are run as variants.')
            assert dv[i]!=x
        elif x.startswith('SPM8 is replaced by'):
            dv[i]=x+' Realignment uses linear interpolation, and normalisation starts from the centres of mass.'
        elif x.startswith('The Methods say the series were "transformed into SRI24'):
            dv[i]=x+' The origin of the SRI24 atlas was set by how often it gives the printed peaks the paper\'s labels, which can favour O4 (a) slightly.'
        elif 'the sum of the verbal and non-verbal scores is "auditory' in x:
            dv[i]=x.replace('the paper does not say which it used.','participants.json calls its items "related to auditory hallucinations", and the paper does not say which it used.'); assert dv[i]!=x
for c in('table1-pictures-over-words','table1-words-over-pictures'):
    O[c]['deviations'].append('sub-13 has no WP trial and stays in this contrast with WW alone as the word side.')
for c in('table3-recall-pp-ww','table3-recall-false-none'): 
    o=O[c]; o['assumed']=True
F=d['findings']
F[0]['statement']='The event times and the images do not share a clock. The contrast of pictures against words in the back of the brain is strongest with the event times 4 s earlier than events.tsv gives them (mean T 6.52, against 3.32 as given; higher in 26 of 26 participants). At recall the response to all trials is also strongest at 4 s earlier, in runs of 265 and of 267 volumes (mean T 4.31, against 2.69; higher in 24 of 26). These use events of 3.5 s, the time an item was shown. With impulses the best shift is 1 to 3 s earlier than the files. Nothing in the files mentions an offset, and the stored volumes (three or five fewer than the 270 collected) do not explain it.'
F[1]['statement']=F[1]['statement'].replace('and the first seven discarded; the','and the first seven discarded, which leaves 263; the')
F[2]['statement']='The paper left out one encoding run and two recall runs for machine errors. The dataset has all 52 runs and does not mark the three. The paper\'s subgroup sizes narrow them to sub-20 or sub-23 at encoding and to six pairs at recall, two of them with sub-02, whose recall run is cut short.'
F[3]['statement']=F[3]['statement'].replace('The event files hold onset, duration and event_type only.','The event files hold onset, duration (3.5 s for every event) and event_type only.')
F[8]['statement']=F[8]['statement'].replace('Which was used?','The event files give every event 3.5 s, the time an item was shown. Which was used?')
F[9]['statement']=F[9]['statement'].replace('with the non-verbal score only.','with the non-verbal score only, whose items participants.json calls "related to auditory hallucinations".')
F[12]['statement']=F[12]['statement'].replace('The dataset has 265 or 267 volumes per run.','The dataset has 265 or 267 volumes per run, and the images fit the event times best when these are moved 1 to 4 s earlier.')
# round 1
rep=open('transcripts/stephan-otto-2017/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| ([a-z_]+)(?: \(data_missing\))? \| (.*) \|$',rep,re.M); assert len(rows)==30
P1='(Problem 1) The deciding auditory score (O5) is very probably not the paper\'s. The non-verbal score matches all 24 printed Table 5 values to within 0.01; the sum misses by up to 0.30. participants.json describes items 5 and 7 as "related to auditory hallucinations", which the notebook does not mention. With the non-verbal score and the other (a) readings this outcome becomes %s. Any "not reproduced" should state this dependence prominently.'
P2='(Problem 2) Event duration (O1) decides this outcome, and evidence for 3.5 s is left out: all 4,680 event rows have a duration of 3.50 s. This shows how long items were displayed, not what the authors entered in SPM, so it does not settle O1. With 3.5 s events in SRI24 space it becomes %s.'
P3='(Problem 3) The 4 s shift of the event times is weak at recall, where the mean peaks at -3 s and only 8 of 26 participants fall in the window. The volume counts do not fit the explanation. With the times as given, both partial Table 3 outcomes become not reproduced.'
extra={
'table1-pictures-over-words':'(Problem 3) At encoding the shift is well supported: 24 of 26 participants peak between -5 and -3 s, and the P > W map collapses without it. (Problem 4) Sub-23 was chosen by how unlike the others its P > W map is, which is mildly circular for this claim. That claim also holds with sub-20 left out. (Problem 5) The notebook does not say in its text that sub-13 stays in P > W with WW alone on the word side. (Problem 6) The SRI24 atlas origin was tuned to the paper\'s printed peaks, which favours O4 (a) matches slightly.',
'table1-words-over-pictures':P2%'reproduced',
'table1-encoding-pictures-loc':P2%'reproduced'+' (Problem 7) The LOC table is unclear. It prints "1/2" with an empty regions column. The notebook should name the side and the "bilateral" reading used.',
'table1-encoding-words-over-pictures':P2%'reproduced','table1-false-memory-over-pp':P2%'partial',
'table2-imagery-correct-none':P1%'reproduced','encoding-delusion-none':P1%'reproduced'+' (Problem 8) The differences from SPM8 could move borderline clusters such as p = 0.0495 and 0.030.',
'table2-imagery-wp-pp':P1%'partially reproduced','table4-imagery-wp-ww':P1%'partially reproduced',
'table2-imagery-wp-ww':'(What could not be checked) The normalisation was not tested on synthetic data, and overlays around the amygdala would help. The notebook does not show whether the printed peaks lie inside each group mask.',
'table3-recall-pp-pw':P3+' (Problem 4) The excluded recall run is a weak guess, which the notebook admits. Leaving out sub-24 instead of sub-21 turns this from 1/5 to 0/5. Four other pairs that fit the paper\'s subgroup sizes, all keeping sub-02, were not run. (Problem 8) The differences from SPM8 could move borderline clusters such as p = 0.0495 and 0.030.',
'table3-recall-pp-ww':P3+' (Problem 4) Four other pairs of left-out recall runs were not run.'}
O5='No change of outcome. A reader has confirmed that the claims file lets the sum decide. The result, notes and summary now open with the dependence on the score and say that the sum is very probably not the paper\'s. The descriptions in participants.json are printed and cited.'
O1='No change of outcome, as the claims file lets the impulse reading decide. The notebook now prints the durations and says what they do and do not show. It also gives the outcome at other shifts of the event times, which change this one too.'
CL='The recall clock is now also read from the response to all trials, split by run length and compared by paired tests. With events of 3.5 s it peaks at -4 s in runs of 265 and of 267 volumes, and is higher than as given in 24 of 26 participants. Doing this showed an error in the text: the check had used events of 3.5 s, not impulses. With impulses the best shift is 1 to 3 s earlier than the files, so the size of the shift is now stated as an assumption, and every image claim is shown at shifts of -6 to 0 s. The volume counts are now said not to explain it, and a variant keeps 263 volumes.'
resp={
'table1-pictures-over-words':'No change of outcome. The circular choice of sub-23 is stated, with the result for sub-20 beside it. The text says how sub-13 is treated and that the atlas origin can favour O4 (a). Outcomes at other shifts are added: three of four regions at -3 and -5 s.',
'table1-words-over-pictures':O1,'table1-encoding-words-over-pictures':O1,'table1-false-memory-over-pp':O1,
'table1-encoding-pictures-loc':O1+' The table names the side that counts and the reading of "bilateral" it meets, and the result says so.',
'table2-imagery-correct-none':O5,'encoding-delusion-none':O5+' The result says that a p of 0.030 could move with the differences from SPM8.','table2-imagery-wp-pp':O5,'table4-imagery-wp-ww':O5,
'table2-imagery-wp-ww':'No change of outcome. The normalisation is tested on five known deformations per template (median error 2 to 3 mm after, from 6 to 10 mm). Overlays are shown, and a table gives the voxels analysed within 8 mm of each printed peak. All 43 peaks lie inside the group masks and the amygdala peaks are fully covered.',
'table3-recall-pp-pw':'No change of outcome. '+CL+' All six pairs of left-out runs are run: one gives 3 of 5, two give 1 of 5 and three give none. With 263 volumes none is found. The result now says how fragile it is.',
'table3-recall-pp-ww':'No change of outcome, now marked as resting on an assumption. '+CL+' All six pairs of left-out runs give a partial result.',
'table3-recall-false-none':'No change of outcome, now marked as resting on an assumption. The added runs show that with impulses at a shift of -3 s a cluster passes (p = 0.014).',
'table5-other-response-times':'No change of outcome. The descriptions of the items in participants.json are now printed and cited.'}
res=[]
for c,oc,why in rows:
    assert O[c]['outcome']==oc,(c,oc)
    res.append(dict(claim=c,agrees=True,outcome=oc,reason=why+(' '+extra[c] if c in extra else ''),response=resp.get(c,'No change.')))
assert set(r['claim'] for r in res)==set(O)
d.pop('verifications',None)
d['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='Round 1. The executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper\'s text. The verifier tested helper functions on synthetic data, recomputed the tests on scores and response times, and checked the archive\'s file list. It did not download images or re-run the notebook. Its outcomes are the same as the attempt\'s for all 30 claims. Its report is transcripts/stephan-otto-2017/verifier-1-report.md. The cell numbers in its reasons are those of the notebook it was handed. It reported no misreading in the claims file, so no question was added.',
 results=res)]
import collections; print(collections.Counter(r[1] for r in rows))
open(P,'w').write(dump(d))
# README
p='entries/stephan-otto-2017/README.md'; s=open(p).read()
a=s.index('The event times are used 4 s earlier'); b=s.index('Checks made:')
s=s[:a]+'''The dataset describes the non-verbal items as "related to auditory hallucinations", so the sum is very
probably not the score the paper used.

The files' event times are too late for the images. They are used 4 s earlier, the shift that fits
events of 3.5 s best. Impulses fit best 1 to 3 s earlier, and equally well, so the size of the shift is an
assumption. The files do not say which runs the paper left out, so they are inferred. The notebook shows
every image claim at six shifts, with the paper's 263 volumes kept, and for every choice of left-out runs.
Several outcomes change with these, table3-recall-pp-pw most of all.

'''+s[b:]
s=s.replace('events against the images; atlas labels','events against the images, by run length; the normalisation on known deformations and on the\nparticipants\' images; the voxels tested around each printed peak; atlas labels').replace('It takes 10 to 16 minutes','It takes about 15 minutes').replace('realigning and normalising the 52 runs','realigning and normalising the 52 runs, once and again for the 263-volume variant')
open(p,'w').write(s)
E
python $TMPDIR/rec.py; git diff --stat; sed -n '/^Checks made/,$p' entries/stephan-otto-2017/README.md; grep -n -i "—\|\brather\b" attempts/stephan-otto-2017-01.yaml entries/stephan-otto-2017/README.md entries/stephan-otto-2017/*.py; python tools/entry.py check entries/stephan-otto-2017 | tail
```

```
2026-12-31 00:14:04 +0000
roundtrip identical: False
Counter({'reproduced': 16, 'not_reproduced': 9, 'partially_reproduced': 4, 'blocked': 1})
 attempts/stephan-otto-2017-01.yaml                 | 1482 ++++++++++++--------
 entries/stephan-otto-2017/README.md                |   18 +-
 entries/stephan-otto-2017/falsememory.py           |  127 +-
 entries/stephan-otto-2017/grouptests.py            |   72 +-
 .../reproduce_stephan_otto_2017.ipynb              |  496 +++++--
 5 files changed, 1518 insertions(+), 677 deletions(-)
Checks made: scores, counts and subgroup sizes against the paper; event labels against
`participants.tsv`; duplicate images and event files; matrix, voxel size and TR; the clock of the
events against the images, by run length; the normalisation on known deformations and on the
participants' images; the voxels tested around each printed peak; atlas labels and template warp against the printed coordinates.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/stephan-otto-2017-01.yaml`](../../attempts/stephan-otto-2017-01.yaml).

- `reproduce_stephan_otto_2017.ipynb`: the analysis. It takes about 15 minutes on 4 CPUs, most of it
  realigning and normalising the 52 runs, once and again for the 263-volume variant.
- `falsememory.py`: loading the dataset and the templates, the event clock check, and the
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml,subprocess
P='attempts/stephan-otto-2017-01.yaml'
raw=subprocess.run(['git','show','HEAD:'+P],capture_output=True,text=True).stdout; o=yaml.safe_load(raw)
best=min(range(80,121),key=lambda w:sum(a!=b for a,b in zip(yaml.dump(o,sort_keys=False,allow_unicode=True,width=w).split('\n'),raw.split('\n'))))
print(best, yaml.dump(o,sort_keys=False,allow_unicode=True,width=best)==raw)
d=yaml.safe_load(open(P)); open(P,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=best))
p='entries/stephan-otto-2017/README.md'; s=open(p).read()
s=s.replace("printed peak; atlas labels and template warp against the printed coordinates.","printed peak; atlas labels and template\nwarp against the printed coordinates."); open(p,'w').write(s)
E
git diff --stat attempts
(time python tools/entry.py all entries/stephan-otto-2017) 2>&1 | tail -6; date -u
python $TMPDIR/dump.py executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb 20000 > $TMPDIR/nb3.txt
diff <(grep -v '^===' $TMPDIR/nb2.txt) <(grep -v '^===' $TMPDIR/nb3.txt) | grep '^[<>]' | cut -c1-230 | grep -v "^> *\(encoding\|recall\).*impulse " | head -150
```

```
98 True
 attempts/stephan-otto-2017-01.yaml | 911 +++++++++++++++++++++++++++----------
 1 file changed, 660 insertions(+), 251 deletions(-)
0 error(s)
pass  reproduce_stephan_otto_2017.ipynb  (872 s)

real	14m46.847s
user	46m56.619s
sys	3m19.557s
Thu Dec 31 01:40:28 UTC 2026
< random-field cluster p-values. Random numbers are drawn only in the test
< of the normalisation on made-up deformations; no result uses them.
> random-field cluster p-values. Random numbers are drawn only in the test of the normalisation on
> made-up deformations; no result uses them.
< so the sum still decides. Each claim that uses the score shows the outcome under all three beside
< each other.
> so the sum still decides. The sum is very probably not what the paper used, and four outcomes turn
> on it. Each claim that uses the score shows the outcome under all three beside each other.
< Two more choices are assumptions of this attempt, and both are also run the other way. Event times
> Two more choices are assumptions of this attempt, and both are also run in other ways. Event times
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb $TMPDIR/prev.ipynb
cat > $TMPDIR/edit7.py <<'E'
import os,yaml
exec(open(os.environ['TMPDIR']+'/edit5.py').read().split('# clock cells')[0])
def one(i,a,b,start):
    rep(i,a,b); ps=src(i).split('\n\n'); put(i,'\n\n'.join(wrap(p) if p.startswith(start) else p for p in ps))
one('f8b08571','That is an assumption, made before the group tests and kept.','That is an assumption. It was set in the first version of this attempt and is kept, as the images do not favour the other choice.','This entry reads')
one('f8b08571','The response to all trials does settle it for the group.','The response to all trials does show an offset for the group.','At recall')
one('7cfec2d5','three claims of Tables 1 and 2 that fail here would','three encoding claims that fail here would','The shift of the event')
one('bf619e3a','since `participants.json` calls these items','since `participants.json` calls the non-verbal items','**Result')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
A='attempts/stephan-otto-2017-01.yaml'; d=yaml.safe_load(open(A)); n=0
for o in d['outcomes']:
    if 'calls these items' in o['notes']: o['notes']=o['notes'].replace('calls these items','calls the non-verbal items'); n+=1
assert n==1
open(A,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=98))
E
python $TMPDIR/edit7.py && (time python tools/entry.py all entries/stephan-otto-2017) 2>&1 | tail -5
cat > $TMPDIR/cmp.py <<'E'
import json,subprocess,re
new=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
import os
# compare claim outputs with round-1 dump
def dump(c): return ''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
old=open('/tmp/claude-1001/nb.txt').read(); oldl=set(l.strip() for l in old.split('\n'))
for c in new['cells']:
    if c['cell_type']=='code' and any('claim:' in t for t in c['metadata'].get('tags',[])):
        d=[l for l in dump(c).split('\n') if l.strip() and l.strip() not in oldl]
        if d: print(c['metadata']['tags'],*d[:8],sep='\n   ')
prev=json.load(open(os.environ['TMPDIR']+'/prev.ipynb'))
a={c['id']:dump(c) for c in prev['cells']}
print('changed since last run:',[c['id'] for c in new['cells'] if a[c['id']]!=dump(c)])
E
python $TMPDIR/cmp.py; python tools/entry.py check entries/stephan-otto-2017 | tail -3; git status --short | grep -v '^?? \.'; date -u
```

```
pass  reproduce_stephan_otto_2017.ipynb  (918 s)

real	15m32.810s
user	49m18.144s
sys	3m42.484s
['claim:table1-encoding-pictures-loc']
   O4 matching   T found              outcome                   regions
             b 3.0   1/2 partially_reproduced right, bilateral (a) only
['claim:table1-encoding-pictures-loc']
   O1 duration O5 auditory   T  the paper's T found, O4 (b)
       impulse             3.0           True           1/2
       impulse             3.5          False           1/2
       impulse             4.0          False           1/2
         3.5 s             3.0           True           2/2
         3.5 s             3.5          False           2/2
         3.5 s             4.0          False           2/2
changed since last run: ['75075aef']
0 error(s)
 M attempts/stephan-otto-2017-01.yaml
 M entries/stephan-otto-2017/README.md
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/stephan-otto-2017-01.yaml')); r=d['verifications'][0]['results']
o={x['claim']:x for x in d['outcomes']}
print(len(r),all(x['agrees'] and o[x['claim']]['outcome']==x['outcome'] for x in r), sum(bool(x.get('assumed')) for x in d['outcomes']))
print(o['table3-recall-pp-pw']['notes']); print(r[17])
E
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 00:13 scripts
30 True 13
One of five clusters is found under the deciding readings, the right caudate (55 voxels, FWE p = 0.0495, paper 94 voxels, p = 0.007). The left caudate (42 voxels, p = 0.0913) and the calcarine and lingual cluster (31 voxels, p = 0.159) are present and do not pass. This is fragile: the right caudate only just passes, with sub-24 left out in place of sub-21 none is found under the same readings, and with the event times as given none is found under any. At all six printed peaks the contrast is positive without a search (one-sided p of 0.027 or less). It also rests on small choices of this attempt. With 263 volumes kept in place of 262 none is found. At a shift of -3 s three of five are, and at -5 or -2 s none. Over the six pairs of left-out runs that fit the paper, one gives three, two give one and three give none. The differences between this port and SPM8 could move a p of 0.0495 as well. Question for the authors: were events modelled as impulses or with a duration of 3.5 s? The Methods give none. Question for the authors: which runs were left out for machine errors?
{'claim': 'table3-recall-pp-pw', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': "1/5, right caudate only, p = 0.0495 (cell 68). With the other excluded run it is 0/5. (Problem 3) The 4 s shift of the event times is weak at recall, where the mean peaks at -3 s and only 8 of 26 participants fall in the window. The volume counts do not fit the explanation. With the times as given, both partial Table 3 outcomes become not reproduced. (Problem 4) The excluded recall run is a weak guess, which the notebook admits. Leaving out sub-24 instead of sub-21 turns this from 1/5 to 0/5. Four other pairs that fit the paper's subgroup sizes, all keeping sub-02, were not run. (Problem 8) The differences from SPM8 could move borderline clusters such as p = 0.0495 and 0.030.", 'response': 'No change of outcome. The recall clock is now also read 
[... 1 more lines not kept]
```

**Agent**

Round 1 is recorded. The verifier gave the same outcome as the attempt on all 30 claims, and I changed none: 16 reproduced, 4 partially reproduced, 9 not reproduced, 1 blocked. The entry re-ran cleanly in about 15 minutes with 0 check errors. The numbers behind the claims are the same as before.

## Corrected
- **Event clock:** the notebook said the clock check fitted impulses, but it fitted events of 3.5 s; the verifier did not report this.
    - With 3.5 s events, the images fit best with event times 4 s earlier. With impulses the best shift is 1 to 3 s earlier, and the fit is about as good.
    - The files' times are wrong either way, but the size of the offset is now stated as an assumption. I kept 4 s, because switching after seeing the outcomes would be choosing by result.
- **Assumptions:** `table3-recall-pp-ww` and `table3-recall-false-none` are now marked as resting on one.
- **Auditory score:** four outcomes now open by saying they rest on the summed score, which is very probably not the one the paper used. They are `table2-imagery-correct-none`, `table2-imagery-wp-pp`, `encoding-delusion-none` and `table4-imagery-wp-ww`. The dataset's own item descriptions are now cited.
- **Smaller points:** I also clarified the lateral occipital table, how sub-13 is treated, the circular choice of sub-23, the atlas origin and the 3.5 s durations.

## Added
- **Recall clock by run length:** with 3.5 s events, the response to all trials peaks at −4 s in both the 265- and 267-volume runs.
- **Sensitivity tables:** every image claim is shown at six shifts, with the paper's 263 volumes kept, and for every choice of left-out runs.
- **Normalisation and coverage:** the normalisation was tested on known deformations, with a median error of 2 to 3 mm. There are also overlays, and all 43 printed peaks lie inside the tested voxels.

## For round 2
- **Impulses at −2 s:** three encoding claims that now fail would be reproduced: `table1-false-memory-over-pp`, `table2-imagery-correct-none` and `encoding-delusion-none`.
- **`table3-recall-pp-pw`:** this is the least stable outcome. It drops from 1 of 5 regions to none when 263 volumes are kept.

## Not done
- **Median response times:** the archive has no single-trial times.
- **Validation sample:** its scores are not in the archive, so `imagery-lower-than-norm` stays blocked.
- **Reader question:** none added, because the verifier found no misreading in the claims file.

## End of run

36 turns, 86 minutes, $4.41 at API prices, result: success.
