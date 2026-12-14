# boran-2022 · author-revise-1 · run 48929007884

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/boran-2022/verifier-1-report.md; ls entries/boran-2022 entries/boran-2022/*; ls paper questions transcripts/boran-2022
```

```
Sat Dec 12 04:20:43 UTC 2026
**A. Outcomes** (17 claims in the claims file, all run by the notebook)

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-by-set-size | reproduced | Cell 17, reading (a): 97.8 / 97.9 / 84.3 / 72.6 %, overall 88.2 %. The order holds, F(3,45) = 89.78 (paper 89.79) and p = .0002 at all 5 seeds. |
| behavior-capacity | reproduced | Cell 19, reading (a): median KP 3.23, range 2.25–5.00. Median KC (max) 3.00, range 2.11–4.50. Both ranges fall inside the reported ranges widened by 10 %. |
| table1-capacity-and-neurons | reproduced | Cell 21: all 13 neuron counts and all 13 Kmax values equal Table 1 exactly, including the per-session values. |
| behavior-rt-set-size | partially_reproduced | Cell 23: 2678 correct trials (exact). Median-RT ANOVA gives F = 48.47 (exact), p = .0002, and RT rises with set size. But the slope under readings (i)–(iii) is 68.8–76.2 ms/item, outside 106–130, so the full criterion fails. (Problem 1 explains the 118.) |
| neurons-recorded | partially_reproduced | Cell 25: 809 neurons, 50.6 ± 25.4 per session, range 11–96, all within tolerance. Region counts are out under both readings: (a) Hipp 362 and Ent 168; (b) Hipp 364 and Amg 226. |
| spike-sorting-quality | not_reproduced | Cell 27: ISI 0.79 ± 1.77 %; the SD is outside 1.39–1.69. 62.5 % of neurons are below 0.5 %. SNR is 5.93 ± 2.31 against 3.81 ± 0.82. The "ISI values only" partial condition also fails because of the SD. |
| firing-rates-by-period | reproduced | Cell 29: under both trial readings all five medians are within tolerance (for example correct trials: 1.08, 1.11, 1.09, 1.09, 1.03), and every quartile is within 10 %. |
| fig2c-maintenance-neurons | partially_reproduced | Cell 31: total 94 (paired) against the paper's 92, and every region's count has p = .002. Per-region counts are outside tolerance under every reading (by name 47/27/20; by atlas 46/20/15; unpaired by atlas 45/18/14). |
| fig2d-workload-modulated-maintenance-neurons | not_rep
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
819 docs/protocol.md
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
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 199,819p docs/protocol.md
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14a6d10a-837d-43ae-ad7f-e0ac6974c4ac/tool-results/b35mpb1a8.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14a6d10a-837d-43ae-ad7f-e0ac6974c4ac/tool-results/b35mpb1a8.txt"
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
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep boran; cat attempts/boran-2022-02.yaml; cat transcripts/boran-2022/author-report.md
```

```
boran-2022-02.yaml
schema_version: 3
id: boran-2022-02
datasets:
- archive: dandi
  id: "000575"
  version: 0.231010.1811
  doi: 10.48324/dandi.000575/0.231010.1811
  relation: primary
paper: doi:10.1016/j.neuroimage.2022.119123
date: 2026-12-12
entry: boran-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools schemas 2>/dev/null; grep -l "verifications:" attempts/*.yaml | head -5; cat questions/README.md | head -60; ls questions/ | grep boran
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/adams-2017.yaml | head -30; python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
import pprint
def find(o,k,path=''):
    if isinstance(o,dict):
        for kk,v in o.items():
            if kk==k: print(path+'/'+kk); print(json.dumps(v,indent=1)[:4000])
            find(v,k,path+'/'+kk)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,k,path+f'[{i}]')
find(s,'verifications')
EOF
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
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; wc -l mtlwm.py; python - <<'EOF'
import json
nb=json.load(open('reproduce_boran_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(src),repr(src[:100]))
EOF
ls ../../executed/boran-2022/ 2>/dev/null; cat entry.yaml
```

```
601 mtlwm.py
0 markdown None 2740 '# Reproducing Boran et al. (2022) on DANDI:000575\n\nPaper. Boran E, Hilfiker P, Stieglitz L, Sarnthei'
1 code None 588 'import time, resource, collections\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nim'
2 markdown None 304 '## Data check\n\nWhat was loaded, and each check of the description against the values. The paper and '
3 code ['sanity'] 3153 'rows = []\nfor f in FILES:\n    rows.append(dict(file=f.path.split("/")[1][:48], identifier=f.identifi'
4 markdown None 516 'The checks: 18 files hold 16 distinct sessions of 13 participants (two pairs of files repeat a\nsessi'
5 code ['finding-duplicate-files'] 845 '# Two pairs of files of participant 12 hold the same session: same identifier, same spikes.\nf12 = [f'
6 code ['finding-trial-counts'] 261 '# Sessions hold fewer than the 192 trials the description and the paper give.\nfor s in S:\n    if len'
7 code ['finding-response-times'] 530 '# The response timestamps precede the test array onset in many trials, so they are not response time'
8 code ['finding-unit-electrodes'] 850 '# Units point to rows of the electrodes table that are the 8 macro contacts of a shaft (AHR1 to AHR8'
9 code ['finding-laterality'] 526 '# Participant 12: the shaft named ECL (left entorhinal) has contacts labelled in the right hemispher'
10 markdown None 387 '### Clock\n\nSpikes and the trial table are on the same clock as far as the evoked responses show. The'
11 code ['clock'] 1004 'def n_responsive(t0):\n    out = []\n    for s in S:\n        a = mtlwm.window_counts(s, (t0, t0 + 0.4)'
12 markdown None 428 'Units respond after the memory array (46 units at its onset, 91 at 0.4 s after it) and after the tes'
13 code ['finding-no-set-size-signal'] 1068 '# No neural measure in these files distinguishes the set sizes. Per unit, the share of units whose\n#'
14 markdown None 482 "## Claims\n\nRegions. The paper does not say how a neuron's region is assigned (claim `neurons-recorde"
15 c
[... 79 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/boran-2022/mtlwm.py"
}
```

```
1	"""Loading and measures for dandiset 000575 (Boran et al. 2022, visual working memory in the human MTL).
2	
3	Everything is streamed from the DANDI archive at the pinned version (remfile + h5py); nothing is
4	written to disk. Where a parameter comes from is said next to it:
5	
6	- "claim" means the criterion of the claim in claims/boran-2022.yaml (which cites the paper);
7	- "paper" cites the passage of the paper (author, step 1.6);
8	- "assumption" is a choice the paper leaves open, stated as such in the attempt record;
9	- "standard" is a choice that cannot change an outcome.
10	
11	Trial layout in the files (checked in the notebook's sanity cell): each trial row starts at the
12	fixation epoch; fixation 0.9 s, memory array (encoding) 0.8 s, retention (maintenance) 0.9 s, test
13	array 2 s, so the trial row lasts 4.6 s and ends at test array offset. Spike times are stored only
14	inside the trial rows (units/obs_intervals equal the trial rows).
15	"""
16	from __future__ import annotations
17	
18	import zlib
19	from dataclasses import dataclass, field
20	
[... 582 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/show.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2:]):
    c=nb['cells'][i]
    print(f'==== cell {i} {c.get("metadata",{}).get("tags")}')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--out--');print(''.join(o['text'])[:6000])
        elif 'data' in o and 'text/plain' in o['data']: print('--out--');print(''.join(o['data']['text/plain'])[:3000])
EOF
python $TMPDIR/show.py executed/boran-2022/reproduce_boran_2022.ipynb 0 1 3 4 5 7 8 10 11 12 13 14 15
```

```
==== cell 0 None
# Reproducing Boran et al. (2022) on DANDI:000575

Paper. Boran E, Hilfiker P, Stieglitz L, Sarnthein J, Klaver P (2022). Persistent neuronal firing
in the medial temporal lobe supports performance and workload of visual working memory in humans.
*NeuroImage* 254, 119123.
[doi:10.1016/j.neuroimage.2022.119123](https://doi.org/10.1016/j.neuroimage.2022.119123). The
claims file (`claims/boran-2022.yaml`) was written from the version of record, with its Methods,
figure legends and Table 1; the paper has no supplement and publishes no analysis code.

Dataset. [DANDI:000575](https://dandiarchive.org/dandiset/000575/0.231010.1811), version
0.231010.1811 (doi:10.48324/dandi.000575/0.231010.1811), "Dataset of human medial temporal lobe
neurons during a visual working memory task". This version was asked for by the attempt's prompt;
it is also the only published version and the newest, so no other version needs comparing. The 18
NWB files are streamed with remfile and h5py; nothing is downloaded. The files hold, per session,
the trial table (set size, correct answer), the epochs, the participant's answers with their
timestamps, and the sorted units (spike times inside trials only, mean and SD waveforms, the
electrode each unit points to), with the macro-contact table and its atlas labels. The large files
add LFP, which is not used.

[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "table 1|AHL|amygdala|electrode|localiz|MNI|118|ms/item" paper/*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 225,260p paper/*.txt; sed -n 285,460p paper/*.txt; sed -n 495,540p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/boran-2022; ls ~/.cache 2>/dev/null; python -c "import mtlwm, sklearn; print('ok')"; cat > $TMPDIR/load.py <<'EOF'
import sys, pickle, os
sys.path.insert(0, 'entries/boran-2022')
import mtlwm
p=os.environ['TMPDIR']+'/S.pkl'
if os.path.exists(p):
    S=pickle.load(open(p,'rb'))
else:
    A=mtlwm.list_assets(); F=[mtlwm.load_session(a) for a in A]; S=mtlwm.unique_sessions(F)
    pickle.dump(S,open(p,'wb'))
EOF
time python -c "exec(open('$TMPDIR/load.py').read()); print(len(S))"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import mtlwm, sklearn; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^
  File "entries/boran-2022/mtlwm.py", line 21, in <module>
    import h5py
ModuleNotFoundError: No module named 'h5py'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    exec(open('/tmp/claude-1001/load.py').read()); print(len(S))
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 3, in <module>
  File "entries/boran-2022/mtlwm.py", line 21, in <module>
    import h5py
ModuleNotFoundError: No module named 'h5py'

real	0m0.042s
user	0m0.038s
sys	0m0.004s
```

**Agent calls Bash**

```bash
cd  grep -n -i "venv\|env" tools/entry.py | head -30; ls -a executed/boran-2022; ls -d .venv* /tmp/*venv* $TMPDIR/* 2>/dev/null | head
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
478:    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
647:    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
655:            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
.
..
.clean-run.json
.venv
reproduce_boran_2022.ipynb
result.json
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; time $PY -c "exec(open('$TMPDIR/load.py').read()); print(len(S))"
```

```
16

real	0m27.272s
user	0m1.428s
sys	0m0.138s
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/reg.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import numpy as np, pandas as pd, collections
pd.set_option("display.width",250); pd.set_option("display.max_rows",500)
rows=[]
for s in S:
    e=pd.DataFrame(s.electrodes)
    sh=[l.rstrip('0123456789') for l in s.unit_label]
    for k,n in collections.Counter(sh).items():
        c=e[e.label.isin([k+'1',k+'2'])]
        c1=c[c.label==k+'1'][['x','y','z']].values[0]; c2=c[c.label==k+'2'][['x','y','z']].values[0]
        d=(c1-c2)/np.linalg.norm(c1-c2); tip=c1+4*d
        rows.append(dict(sess=s.identifier[-20:],shaft=k,units=n,name=mtlwm.region_by_name(k+'1'),
            atlas=e[e.label==k+'1'].location.values[0][:45],c2=e[e.label==k+'2'].location.values[0][:25],x=round(c1[0],1),y=round(c1[1],1),z=round(c1[2],1),tipx=round(tip[0],1),tipy=round(tip[1],1),tipz=round(tip[2],1)))
df=pd.DataFrame(rows)
print(df.to_string())
EOF
$PY $TMPDIR/reg.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/reg.py", line 10, in <module>
    c1=c[c.label==k+'1'][['x','y','z']].values[0]; c2=c[c.label==k+'2'][['x','y','z']].values[0]
                                                      ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
IndexError: index 0 is out of bounds for axis 0 with size 0
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; $PY - <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
for s in S[:3]:
    print(list(s.electrodes['label']))
EOF
```

```
[np.str_('AHL1'), np.str_('AHL2'), np.str_('AHL3'), np.str_('AHL4'), np.str_('AHL5'), np.str_('AHL6'), np.str_('AHL7'), np.str_('AHL8'), np.str_('AHR1'), np.str_('AHR2'), np.str_('AHR3'), np.str_('AHR4'), np.str_('AHR5'), np.str_('AHR6'), np.str_('AHR7'), np.str_('AHR8'), np.str_('AL1'), np.str_('AL2'), np.str_('AL3'), np.str_('AL4'), np.str_('AL5'), np.str_('AL6'), np.str_('AL7'), np.str_('AL8'), np.str_('AR1'), np.str_('AR2'), np.str_('AR3'), np.str_('AR4'), np.str_('AR5'), np.str_('AR6'), np.str_('AR7'), np.str_('AR8'), np.str_('ECL1'), np.str_('ECL2'), np.str_('ECL3'), np.str_('ECL4'), np.str_('ECL5'), np.str_('ECL6'), np.str_('ECL7'), np.str_('ECL8'), np.str_('ECR1'), np.str_('ECR2'), np.str_('ECR3'), np.str_('ECR4'), np.str_('ECR5'), np.str_('ECR6'), np.str_('ECR7'), np.str_('ECR8'), np.str_('PHL1'), np.str_('PHL2'), np.str_('PHL3'), np.str_('PHL4'), np.str_('PHL5'), np.str_('PHL6'), np.str_('PHL7'), np.str_('PHL8'), np.str_('PHR1'), np.str_('PHR2'), np.str_('PHR3'), np.str_('PHR4'), np.str_('PHR5'), np.str_('PHR6'), np.str_('PHR7'), np.str_('PHR8')]
[np.str_('AHR1'), np.str_('AHR2'), np.str_('AHR3'), np.str_('AHR4'), np.str_('AHR5'), np.str_('AHR6'), np.str_('AHR7'), np.str_('AHR8'), np.str_('AR1'), np.str_('AR2'), np.str_('AR3'), np.str_('AR4'), np.str_('AR5'), np.str_('AR6'), np.str_('AR7'), np.str_('AR8'), np.str_('ECR1'), np.str_('ECR2'), np.str_('ECR3'), np.str_('ECR4'), np.str_('ECR5'), np.str_('ECR6'), np.str_('ECR7'), np.str_('ECR8'), np.str_('PHR1'), np.str_('PHR2'), np.str_('PHR3'), np.str_('PHR4'), np.str_('PHR5'), np.str_('PHR6'), np.str_('PHR7'), np.str_('PHR8')]
[np.str_('AHL1'), np.str_('AHL3'), np.str_('AHL4'), np.str_('AHL5'), np.str_('AHL6'), np.str_('AHL7'), np.str_('AHL8'), np.str_('AHR1'), np.str_('AHR2'), np.str_('AHR3'), np.str_('AHR4'), np.str_('AHR5'), np.str_('AHR6'), np.str_('AHR7'), np.str_('AHR8'), np.str_('AL1'), np.str_('AL2'), np.str_('AL3'), np.str_('AL4'), np.str_('AL5'), np.str_('AL6'), np.str_('AL7'), np.str_('AL8'), np.str
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/reg.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import numpy as np, pandas as pd, collections
pd.set_option("display.width",250); pd.set_option("display.max_rows",500)
rows=[]
for s in S:
    e=pd.DataFrame(s.electrodes)
    e['shaft']=e.label.str.rstrip('0123456789'); e['num']=e.label.str.extract(r'(\d+)$')[0].astype(int)
    sh=[l.rstrip('0123456789') for l in s.unit_label]
    for k,n in collections.Counter(sh).items():
        c=e[e.shaft==k].sort_values('num')
        p=c[['x','y','z']].values
        d=(p[0]-p[1])/np.linalg.norm(p[0]-p[1])*(c.num.values[1]-c.num.values[0])**0; tip=p[0]+4*d
        rows.append(dict(subj=s.subject,sess=s.identifier[-9:],shaft=k,units=n,name=mtlwm.region_by_name(k+'1'),
            first=c.label.values[0],atlas=c.location.values[0][:40],x=round(p[0][0],1),y=round(p[0][1],1),z=round(p[0][2],1),tipy=round(tip[1],1),tipz=round(tip[2],1)))
df=pd.DataFrame(rows)
print(df.to_string())
df.to_pickle(__import__('os').environ['TMPDIR']+'/reg.pkl')
EOF
$PY $TMPDIR/reg.py
```

```
subj       sess shaft  units   name first                                     atlas     x     y     z  tipy  tipz
0    01  session01   AHL     19   Hipp  AHL1  Hipp, Left Hippocampus rHipp, rostral hi  11.9  17.4 -25.0  18.9 -22.3
1    01  session01   AHR      2   Hipp  AHR1  Hipp, Right Hippocampus cHipp, caudal hi  15.9  22.4  31.8  23.5  28.0
2    01  session01    AL      1    Amg   AL1  Amyg, Left Amygdala lAmyg, lateral amygd   0.1  19.3 -25.2  20.2 -21.7
3    01  session01    AR      3    Amg   AR1  Hipp, Right Hippocampus rHipp, rostral h   3.9  25.0  22.0  27.1  18.7
4    01  session01   ECL      5    Ent  ECL1  Hipp, Left Hippocampus rHipp, rostral hi   6.4  28.9 -25.3  30.6 -22.0
5    01  session01   PHR      3   Hipp  PHR1  Hipp, Right Hippocampus cHipp, caudal hi  28.0  12.7  33.3  14.0  31.2
6    02  session01   AHR      6   Hipp  AHR1  Hipp, Right Hippocampus rHipp, rostral h  12.1  16.6  29.5  17.4  25.6
7    02  session01   ECR     30    Ent  ECR1  Amyg, Right Amygdala lAmyg, lateral amyg   0.8  26.0  29.9  27.7  26.3
8    03  session01   AHL     10   Hipp  AHL1  Hipp, Left Hippocampus rHipp, rostral hi  11.9  15.7 -30.9  15.4 -26.9
9    03  session01    AL      7    Amg   AL1  Amyg, Left Amygdala mAmyg, medial amygda   4.0  21.0 -23.7  21.4 -20.1
10   03  session01    AR     24    Amg   AR1  Hipp, Right Hippocampus rHipp, rostral h   6.2  17.5  22.9  16.9  19.5
11   03  session01   ECL      1    Ent  ECL1  PhG, Left Parahippocampal Gyrus A35-36r,   7.6  28.8 -26.2  29.3 -22.2
12   03  session01   ECR      6    Ent  ECR1  PhG, Right Parahippocampal Gyrus A35-36r   8.1  29.3  25.2  29.9  21.6
13   03  session01   PHL      4   Hipp  PHL1  Hipp, Left Hippocampus cHipp, caudal hip  29.2   7.3 -35.0   7.6 -31.2
14   03  session02   AHL      9   Hipp  AHL1  Hipp, Left Hippocampus rHipp, rostral hi  11.9  15.7 -30.9  15.4 -26.9
15   03  session02    AL      7    Amg   AL1  Amyg, Left Amygdala mAmyg, medial amygda   4.0  21.0 -23.7  21.4 -20.1
16   03  sessi
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/boran-2022/reproduce_boran_2022.ipynb 26 27 29 30 32 33
```

```
==== cell 26 ['claim:behavior-rt-set-size']
cid = "behavior-rt-set-size"
print("correct trials:", sum(int(s.correct.sum()) for s in S))
out = {}
for agg in ("mean", "median"):
    f = np.mean if agg == "mean" else np.median
    Y = np.array([[f(s.response_time[s.correct & (s.set_size == n)]) for n in (1, 2, 4, 6)] for s in S]) * 1000
    Fv = mtlwm.rm_anova_F(Y)
    g = mtlwm.rng(cid)
    null = np.array([mtlwm.rm_anova_F(np.array([g.permutation(r) for r in Y])) for _ in range(4999)])
    p = (np.sum(null >= Fv) + 1) / 5000
    ns = np.array([1, 2, 4, 6])
    s_i = np.mean([np.polyfit(ns, y, 1)[0] for y in Y])
    s_iii = np.polyfit(ns, Y.mean(0), 1)[0]
    out[agg] = (Fv, p, s_i, s_iii)
    print(f"({'a' if agg=='mean' else 'b'}) per-session {agg} RT (ms, stored timestamps) by set size, mean over sessions:",
          np.round(Y.mean(0)), f"| F(3,45) = {Fv:.2f}, permutation p = {p:.4f}")
    print(f"     slope (i) mean of per-session fits {s_i:.1f} ms/item; (iii) fit of the four set-size means {s_iii:.1f} ms/item")
for agg, f in (("mean", np.mean), ("median", np.median)):
    Y = np.array([[f(s.response_time[s.correct & (s.set_size == n)]) for n in (1, 2, 4, 6)] for s in S]) * 1000
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/boran-2022.yaml'))
for cl in c['claims']:
    if cl['id'] in ('spike-sorting-quality','fig4b-speed-lowest-in-maintenance','fig4c-distance-largest-in-maintenance','fig4a-dpca-separates-set-sizes'):
        print(yaml.safe_dump(cl,width=150))
EOF
```

```
criterion: ISI percentage per neuron, mean and SD over neurons. Open, which spikes; readings (i) the whole recording and (ii) spikes within trials only
  (the paper does not say); "majority" means more than half of the neurons below 0.5%. SNR is the peak amplitude of the mean waveform over the standard
  deviation of the noise (Results 3.2); the noise is not defined. Readings (a) the standard deviation of the single-spike waveforms around their mean, averaged
  over samples, and (b) a noise level stored with the unit by the spike sorter, if the data hold one. Reproduced when, under one reading, the ISI values
  and the majority hold and the SNR values are within tolerance; partially reproduced when the ISI values hold only.
expected:
- quantity: mean percent of ISIs under 3 ms
  tolerance: 0.079
  unit: '%'
  value: 0.79
- quantity: standard deviation of percent of ISIs under 3 ms
  tolerance: 0.154
  unit: '%'
  value: 1.54
- quantity: mean waveform peak SNR
  tolerance: 0.381
  value: 3.81
- quantity: standard deviation of waveform peak SNR
  tolerance: 0.082
  value: 0.82
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/boran-2022/reproduce_boran_2022.ipynb 50 51 52 54 55 56 58 59
```

```
==== cell 50 ['claim:fig4a-dpca-separates-set-sizes']
cid = "fig4a-dpca-separates-set-sizes"
t_d = time.time()
SM = {}
for sd in (0.2, 1 / 6):
    for ec in (True, False):
        Rs = [mtlwm.smoothed_rates(s, sd, edge_correct=ec, trials=np.flatnonzero(s.correct)) for s in S]
        SM[(sd, ec)] = [r for r, _ in Rs]
GRID = Rs[0][1]
FIXI = GRID < mtlwm.FIX[1]
SSc = [s.set_size[s.correct] for s in S]
def cond_means(R_list, ss_list):
    return np.concatenate([np.stack([R[:, ss == n].mean(1) for n in (1, 2, 4, 6)], 1) for R, ss in zip(R_list, ss_list)], 0)
print(f"smoothing {time.time() - t_d:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB")
DP = {}
for (sd, ec), R_list in SM.items():
    Xc = mtlwm.centre(cond_means(R_list, SSc), FIXI)
    lams = {"c": 0.0}
    if ec:
        td = [[R[u][ss == n] for n in (1, 2, 4, 6)] for R, ss in zip(R_list, SSc) for u in range(R.shape[0])]
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/edge.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import numpy as np, pandas as pd, time
SSc=[s.set_size[s.correct] for s in S]
def cond_means(R_list, ss_list):
    return np.concatenate([np.stack([R[:, ss == n].mean(1) for n in (1, 2, 4, 6)], 1) for R, ss in zip(R_list, ss_list)], 0)
def sd_masked(Z, grid, lo, hi):
    dt = grid[1]-grid[0]
    v = np.linalg.norm(np.diff(Z, axis=2)/dt, axis=0).mean(0); tv=(grid[1:]+grid[:-1])/2
    pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
    d=np.mean([np.linalg.norm(Z[:,i]-Z[:,j],axis=0) for i,j in pairs],0)
    sp,di={},{}
    for k,(a,b) in mtlwm.PERIODS.items():
        a2,b2=max(a,lo),min(b,hi)
        sp[k]=v[(tv>=a2)&(tv<b2)].mean(); di[k]=d[(grid>=a2)&(grid<b2)].mean()
    return sp,di
for sdk in (0.2,1/6):
  for ec in (True,False):
    t=time.time()
    Rs=[mtlwm.smoothed_rates(s, sdk, edge_correct=ec, trials=np.flatnonzero(s.correct)) for s in S]
    GRID=Rs[0][1]; R_list=[r for r,_ in Rs]; FIXI=GRID<0.9
    Xfull=cond_means(R_list,SSc); N=Xfull.shape[0]
    g=np.random.default_rng(1)
    out={'full':([],[]),'free':([],[])}
    for _ in range(100):
        idx=g.integers(0,N,int(round(0.2*N)))
        Xc=mtlwm.centre(Xfull[idx],FIXI)
        r=mtlwm.dpca(Xc,15,0.0)
        Z=(r["D"]@Xc.reshape(Xc.shape[0],-1)).reshape(15,4,-1)
        for nm,(lo,hi) in (('full',(0,4.6)),('free',(3*sdk,4.6-3*sdk))):
            sp,di=sd_masked(Z,GRID,lo,hi); out[nm][0].append(sp); out[nm][1].append(di)
    for nm in out:
        sp=pd.DataFrame(out[nm][0]); di=pd.DataFrame(out[nm][1])
        print(f"sd {sdk:.3f} ec {ec} {nm}: speed {sp.median().round(1).to_dict()} enc-highest {np.mean(sp.idxmax(1)=='encoding'):.2f}; dist {di.median().round(2).to_dict()} maint-largest {np.mean(di.idxmax(1)=='maintenance'):.2f}")
    print(time.time()-t)
EOF
$PY $TMPDIR/edge.py
```

```
sd 0.200 ec True full: speed {'fixation': 10.0, 'encoding': 18.6, 'maintenance': 12.5, 'test': 16.3} enc-highest 0.78; dist {'fixation': 5.86, 'encoding': 4.98, 'maintenance': 5.4, 'test': 5.34} maint-largest 0.22
sd 0.200 ec True free: speed {'fixation': 12.0, 'encoding': 18.6, 'maintenance': 12.5, 'test': 19.1} enc-highest 0.44; dist {'fixation': 5.4, 'encoding': 4.98, 'maintenance': 5.4, 'test': 5.16} maint-largest 0.39
12.083967208862305
sd 0.200 ec False full: speed {'fixation': 36.2, 'encoding': 18.6, 'maintenance': 12.4, 'test': 27.8} enc-highest 0.00; dist {'fixation': 5.06, 'encoding': 5.02, 'maintenance': 5.39, 'test': 5.03} maint-largest 0.50
sd 0.200 ec False free: speed {'fixation': 12.0, 'encoding': 18.6, 'maintenance': 12.4, 'test': 19.1} enc-highest 0.45; dist {'fixation': 5.42, 'encoding': 5.02, 'maintenance': 5.39, 'test': 5.15} maint-largest 0.39
11.534606456756592
sd 0.167 ec True full: speed {'fixation': 12.6, 'encoding': 23.0, 'maintenance': 14.6, 'test': 19.6} enc-highest 0.89; dist {'fixation': 6.01, 'encoding': 5.2, 'maintenance': 5.67, 'test': 5.55} maint-largest 0.25
sd 0.167 ec True free: speed {'fixation': 13.8, 'encoding': 23.0, 'maintenance': 14.6, 'test': 22.0} enc-highest 0.58; dist {'fixation': 5.62, 'encoding': 5.2, 'maintenance': 5.67, 'test': 5.41} maint-largest 0.39
11.364073991775513
sd 0.167 ec False full: speed {'fixation': 38.0, 'encoding': 23.0, 'maintenance': 14.5, 'test': 30.9} enc-highest 0.00; dist {'fixation': 5.28, 'encoding': 5.2, 'maintenance': 5.58, 'test': 5.25} maint-largest 0.48
sd 0.167 ec False free: speed {'fixation': 13.6, 'encoding': 23.0, 'maintenance': 14.5, 'test': 22.0} enc-highest 0.60; dist {'fixation': 5.63, 'encoding': 5.2, 'maintenance': 5.58, 'test': 5.37} maint-largest 0.38
11.359208583831787
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/boran-2022/reproduce_boran_2022.ipynb 60 61 62 63 68 69 | cut -c1-400
```

```
==== cell 60 None
### fig4d-decode-workload-all

> During maintenance, workload (set sizes 1 and 2 against 4 and 6) was decoded from all neurons
> pooled with median accuracy 87.5%, above chance; leaving out any one participant gave accuracies
> with IQR 85.7 to 87.6%.

Correct trials; spike counts in 1000 ms windows; pseudo-population of all neurons; linear SVM
(libsvm, C = 1); 20 cross-validation splits; accuracy is the mean over splits of one resampling
run, and the reported value the median over runs. Windows centred (a) 1.2 and 1.3 s after memory
array onset, (b) every 100 ms inside the maintenance period (0.9 to 1.6 s), median over windows.
Trials per label (c) the largest equal number available in every session, 60 (3 per split), drawn
without replacement in each run, or (d) each session's own trials dealt into the splits and
resampled within a split to the same number (so that no trial is in two splits). Features (e)
z-scored with the training data, or (f) raw counts. Main combination: (a) at 1.2 s, (c), (e), 500
runs, null from 1000 runs with labels shuffled within each session. Other combinations: 100 runs,
no null (their accuracies are printed). Leave-one-participant-out: 100 runs per participant.
==== cell 61 ['claim:fig4d-decode-workload-all']
cid = "fig4d-decode-workload-all"
t_dec = time.time()
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "gin\b\|g-node\|gin\." docs/archives.md | head; ls tools/archives; date -u
```

```
__init__.py
__pycache__
crcns.py
dandi.py
dryad.py
ebrains.py
figshare.py
local.py
openneuro.py
osf.py
physionet.py
remote.py
sparc.py
zenodo.py
Sat Dec 12 04:24:32 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; $PY - <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import numpy as np
for s in S[:4]:
    tags=np.array(s.epoch_tags); m=tags=='Probe'
    dur=s.epoch_stop[m]-s.epoch_start[m]
    print(s.identifier[-9:], np.percentile(dur,[0,5,50,95,100]).round(3), np.corrcoef(dur, s.response_time)[0,1].round(3))
    print('  rt pct', np.percentile(s.response_time,[1,5,25,50,75,95,99]).round(3))
    # next trial start minus response
    nxt=np.r_[s.trial_start[1:],np.nan]
    print('  next trial start - response ts', np.nanpercentile(nxt-(s.probe_start+s.response_time),[5,50,95]).round(3))
EOF
```

```
session01 [  2.      3.194   3.808   4.476 245.865] -0.02
  rt pct [-0.279 -0.217 -0.058  0.077  0.263  0.529  0.938]
  next trial start - response ts [2.843 3.778 4.55 ]
session01 [ 2.     3.211  3.709  4.323 52.386] -0.039
  rt pct [-0.393 -0.279 -0.183 -0.107 -0.022  0.276  1.221]
  next trial start - response ts [3.163 3.867 4.589]
session01 [ 2.     3.211  3.709  4.323 19.763] -0.05
  rt pct [-0.371 -0.238 -0.018  0.169  0.443  0.96   1.234]
  next trial start - response ts [2.474 3.563 4.562]
session02 [ 2.     3.194  3.709  4.323 36.282] -0.086
  rt pct [-0.271 -0.17  -0.015  0.135  0.385  0.853  1.026]
  next trial start - response ts [2.7   3.497 4.439]
```

**Agent calls Bash**

```bash
cd  sed -n 185,224p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -B2 -A8 "response time\|Fig. 1 c\|button" paper/*.txt | sed -n 1,80p
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2022.119123.pdf",
 "pages": "3"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/boran-2022/reproduce_boran_2022.ipynb 38 47 65 | cut -c1-300
```

```
==== cell 38 ['claim:fig2c-maintenance-neurons']
cid = "fig2c-maintenance-neurons"
Mc = [pr["maintenance"][:, s.correct] for pr, s in zip(PR, S)]
Fc = [pr["fixation"][:, s.correct] for pr, s in zip(PR, S)]
MAINT = {}
def null_counts_swap(A, B, paired, g, perms, n_rep=499):
    out = {r: [] for r in ("all",) + REGIONS}
    outa = {r: [] for r in REGIONS}
    for _ in range(n_rep):
        A2, B2 = zip(*[mtlwm.swap_within_trials(a, b, g) for a, b in zip(A, B)])
        sel = mtlwm.select_higher(A2, B2, paired, 1000, g, perms=perms)
        out["all"].append(sel.sum())
        for r in REGIONS:
            out[r].append((sel & (REG_B == r)).sum()); outa[r].append((sel & (REG_A == r)).sum())
    return out, outa
for paired in (True, False):
    lab = "(a) paired" if paired else "(b) unpaired"
    for k in range(5):
        g = mtlwm.rng(cid, k)
        perms = mtlwm.session_perms(Mc, Fc, paired, 1000, g)
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python - <<'EOF'
p='mtlwm.py'; s=open(p).read()
old='''def speed_distance(Z, grid):
    """Z: components x 4 x T trajectories. Speed: Euclidean norm of the time derivative, averaged
    over set sizes; distance: Euclidean distance between the six pairs of set-size trajectories,
    averaged over pairs. Both averaged over time within each period (claims file readings).
    Returns dicts period -> value."""'''
new='''def speed_distance(Z, grid, span=TRIAL):
    """Z: components x 4 x T trajectories. Speed: Euclidean norm of the time derivative, averaged
    over set sizes; distance: Euclidean distance between the six pairs of set-size trajectories,
    averaged over pairs. Both averaged over time within each period (claims file readings).
    span: only time points inside it are averaged; an edge-free span (3 kernel SD from the trial
    edges) removes the dependence on how the kernel is treated at the edges (verifier round 1,
    problem 5). Returns dicts period -> value."""'''
assert old in s; s=s.replace(old,new)
old='''    for k, (a, b) in PERIODS.items():
        sp[k] = v[(tv >= a) & (tv < b)].mean()'''
new='''    for k, (a, b) in PERIODS.items():
        a, b = max(a, span[0]), min(b, span[1])
        sp[k] = v[(tv >= a) & (tv < b)].mean()'''
assert old in s; s=s.replace(old,new)
old='''without replacement, k_per_label / n_splits per split. mode 'own' (reading d): all of the
    session's trials of that label dealt into the splits, then each split resampled with
    replacement to k_per_label / n_splits, so that no trial is in two splits.'''
new='''without replacement, k_per_label / n_splits per split. mode 'own': all of the session's
    trials of that label dealt into the splits, then each split resampled with replacement to
    k_per_label / n_splits, so that no trial is in two splits. This uses every trial but still
    gives the classifier k_per_label trials per label; it is not the session's own trial count
    (reading d), which `decode_session` runs.'''
assert old in s; s=s.replace(old,new)
s += '''

def decode_session(counts, labels, gen, n_folds=20, zscore=True, C=1.0, shuffle=False):
    """Reading (d) of fig4d-decode-workload-all, per session: all of a session's trials, labels
    unbalanced as they are, n_folds stratified cross-validation folds (with 20 folds the classifier
    trains on 95% of the trials, the paper's 145 to 169 of 153 to 178 correct trials, Results 3.3).
    Linear SVM as in decode_run. counts: units x trials; labels 0/1. Returns the accuracy over all
    held-out trials and the majority-class rate."""
    from sklearn.svm import SVC
    from sklearn.model_selection import StratifiedKFold
    y = gen.permutation(labels) if shuffle else np.asarray(labels)
    X = counts.T.astype(float)
    cv = StratifiedKFold(n_folds, shuffle=True, random_state=int(gen.integers(2 ** 31)))
    hit = 0
    for tr, te in cv.split(X, y):
        A, B = X[tr], X[te]
        if zscore:
            mu, sd = A.mean(0), A.std(0)
            sd[sd == 0] = 1
            A, B = (A - mu) / sd, (B - mu) / sd
        clf = SVC(kernel="precomputed", C=C)
        clf.fit(A @ A.T, y[tr])
        hit += int((clf.predict(B @ A.T) == y[te]).sum())
    return hit / len(y), max(np.mean(y), 1 - np.mean(y))
'''
open(p,'w').write(s)
EOF
grep -n "sklearn\|scikit" requirements.in
```

```
8:scikit-learn
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/align.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import importlib; importlib.reload(mtlwm)
import numpy as np, time
from scipy import stats
t=time.time()
# PSTH 10 ms around memory onset
edges=np.arange(0.4,1.71,0.01)
H=[]
for s in S:
    for u in range(s.n_units):
        rel=np.concatenate(mtlwm.rel_spikes(s,u))
        h=np.histogram(rel,edges)[0]/len(s.trial_start)/0.01
        H.append(h)
H=np.array(H); base=H[:, (edges[:-1]<0.9)]
z=(H-base.mean(1,keepdims=True))/(base.std(1,keepdims=True)+1e-9)
pop=z.mean(0)
b0=pop[edges[:-1]<0.9]; thr=b0.mean()+3*b0.std()
tc=edges[:-1]+0.005-0.9
after=tc>=0
first=tc[after][np.argmax(pop[after]>thr)]
print("pop z PSTH, 50ms means:", np.round([pop[(tc>=a)&(tc<a+0.05)].mean() for a in np.arange(-0.2,0.8,0.05)],2))
print("first bin above baseline+3SD:", first, "peak at", tc[after][np.argmax(pop[after])])
# circular shifts
def nsig(shift, w=mtlwm.ENC):
    n=0
    for s in S:
        c=mtlwm.window_counts(s,w); hi=np.isin(np.roll(s.set_size,shift),mtlwm.HIGH)
        n+=int(np.nansum(stats.ttest_ind(c[:,hi],c[:,~hi],axis=1).pvalue<0.05))
    return n
C={}
for s in S: pass
shifts=range(0,174)
res=np.array([nsig(k) for k in shifts])
print("shift 0:",res[0],"other shifts median",np.median(res[1:]),"pct",np.percentile(res[1:],[5,95]), "rank p", (np.sum(res[1:]>=res[0])+1)/len(res))
print(time.time()-t)
EOF
$PY $TMPDIR/align.py
```

```
pop z PSTH, 50ms means: [ 0.01  0.04  0.01  0.02  0.04  0.    0.04  0.06  0.03  0.   -0.02 -0.01
 -0.06 -0.03 -0.04 -0.06 -0.03 -0.01 -0.05 -0.04]
first bin above baseline+3SD: 0.0050000000000004485 peak at 0.0050000000000004485
shift 0: 26 other shifts median 36.0 pct [27.6 47. ] rank p 0.9770114942528736
7.168180465698242
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/align2.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import numpy as np
edges=np.round(np.arange(0.4,1.705,0.01),3)
H=[]
for s in S:
    for u in range(s.n_units):
        rel=np.concatenate(mtlwm.rel_spikes(s,u))
        H.append(np.histogram(rel,edges)[0]/len(s.trial_start)/0.01)
H=np.array(H); tc=edges[:-1]+0.005-0.9
pre=(tc<0)
pop=H.sum(0); popn=100*(pop/pop[pre].mean()-1)
print("population rate, % change from the 0.5 s before onset, 10 ms bins, -0.1 to 0.6 s:")
for a in np.arange(-0.1,0.6,0.1):
    m=(tc>=a-1e-9)&(tc<a+0.1-1e-9); print(f"{a:+.1f}", np.round(popn[m],0))
sd=popn[pre].std(); print("baseline SD %", round(sd,1))
k=np.flatnonzero((tc>0)&(popn>3*sd))
print("first bin > 3 SD after onset:", tc[k[0]] if len(k) else None)
# runs of 3 consecutive
ab=(popn>3*sd)&(tc>0); run=np.convolve(ab,np.ones(3),'same')
EOF
$PY $TMPDIR/align2.py
```

```
population rate, % change from the 0.5 s before onset, 10 ms bins, -0.1 to 0.6 s:
-0.1 [ 3. -1.  0.  1.  2. -0. -0. -1.  2.  0.]
+0.0 [ 6. -0. -2.  1.  1. -2. -2.  1.  2. -0.]
+0.1 [ 3. -1.  3.  2.  1. -1.  3.  1.  4.  1.]
+0.2 [ 1.  1. -0. -1. -1. -3. -0. -3.  0.  2.]
+0.3 [-2. -3.  0. -1. -1. -1.  1. -2. -4. -1.]
+0.4 [-0. -6. -5. -4. -2. -9. -4. -1. -2. -3.]
+0.5 [-3. -3. -1. -6. -2. -4. -6. -5. -4. -2.]
baseline SD % 1.8
first bin > 3 SD after onset: 0.0050000000000000044
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/align3.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import numpy as np
edges=np.round(np.arange(0,4.6001,0.05),3)
H=[];Hr=[]
for s in S:
    for u in range(s.n_units):
        rel=mtlwm.rel_spikes(s,u)
        H.append(np.histogram(np.concatenate(rel),edges)[0]/len(s.trial_start)/0.05)
        # aligned to response timestamp (test onset + rt), -1..1 s
        r=[]
        for x,rt in zip(rel,s.response_time):
            r.append(x-(2.6+rt))
        Hr.append(np.histogram(np.concatenate(r),np.arange(-1,1.0001,0.05))[0]/len(rel)/0.05)
H=np.array(H); pop=H.sum(0); b=pop[(edges[:-1]>=0.3)&(edges[:-1]<0.9)].mean()
print("pop rate % of fixation (0.3-0.9 s), 50 ms bins from 0:")
print(np.round(100*pop/b-100,0).reshape(-1,23) if len(pop)%23==0 else np.round(100*pop/b-100,0))
Hr=np.array(Hr).sum(0); print("aligned to response ts, -1..1 s, % of mean:", np.round(100*Hr/Hr.mean()-100,0))
EOF
$PY $TMPDIR/align3.py
```

```
pop rate % of fixation (0.3-0.9 s), 50 ms bins from 0:
[[ 2. -0. -0. -1. -0.  0. -1. -1. -1. -1. -0. -1. -0.  0.  1.  2.  1.  0.
   1. -0.  2.  2.  0.]
 [-1. -1. -1. -3. -4. -3. -4. -2. -2. -2. -2. -2.  0. -1.  1.  0. -0. -1.
  -0. -1. -1. -0. -2.]
 [ 1.  0. -1. -1. -3. -2. -2. -3. -3. -3. -5. -4. -4. -3. -2.  0. -2. -4.
  -5. -4. -6. -5. -5.]
 [-4. -5. -5. -4. -4. -4. -4. -5. -5. -5. -5. -4. -3. -4. -2. -2. -1. -2.
  -3. -3. -2. -3. -2.]]
aligned to response ts, -1..1 s, % of mean: [ 1.  1.  2.  2.  1.  2.  3.  3.  3.  3.  1.  1.  2.  1.  2.  2.  0.  2.
 -0.  1.  0. -0.  0. -1.  0. -0. -2. -2. -0. -1. -2. -1. -2. -3. -3. -4.
 -4. -5. -3. -2.]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/align4.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import numpy as np
for bw in (0.05,0.01):
    edges=np.round(np.arange(0,4.6001,bw),3)
    Z=[]
    for s in S:
        for u in range(s.n_units):
            rel=mtlwm.rel_spikes(s,u)
            C=np.array([np.histogram(x,edges)[0] for x in rel])   # trials x bins
            m=C.mean(0); se=C.std(0,ddof=1)/np.sqrt(len(rel))
            pre=(edges[:-1]>=0.3)&(edges[:-1]<0.9)
            mb=m[pre].mean(); sb=np.sqrt((C[:,pre].mean(1)).var(ddof=1)/len(rel)*1.0 + 1e-12)
            # z per bin of the trial-mean count against baseline mean, with the bin's own SE
            Z.append((m-mb)/np.maximum(se,1e-9) * (se>0))
    Z=np.array(Z); t=edges[:-1]
    a=np.abs(Z).mean(0); base=a[(t>=0.3)&(t<0.9)]
    lev=(a-base.mean())/base.std()
    print(bw, "units", len(Z))
    if bw==0.05:
        print(np.round(lev,1).reshape(4,-1) if len(lev)%4==0 else np.round(lev,1))
    else:
        tt=t-0.9; m=(tt>=-0.1)&(tt<0.6)
        print(np.round(lev[m],1).reshape(7,10))
        k=np.flatnonzero((tt>=0)&(lev>3)); print("first 10-ms bin above baseline + 3 SD after memory onset:", round(tt[k[0]],3) if len(k) else None)
EOF
$PY $TMPDIR/align4.py
```

```
0.05 units 809
[[ 5.1  4.   6.6  4.6  3.8  3.8  0.1  0.9  1.2 -0.4  1.9 -0.1 -0.4 -0.5
  -1.2 -1.5 -0.9  1.   2.3  3.9  4.4  5.6  8.2]
 [17.  21.4 25.6 22.3 24.7 22.4 20.6 19.8 14.4 15.2 15.2 13.  14.  15.
  13.5 14.7 13.6 13.6 13.9 10.7 13.3 11.  13. ]
 [10.   9.2 12.1  9.3 13.3 13.5 15.7 14.4 16.9 19.3 22.9 26.6 27.6 30.5
  31.4 31.1 31.5 32.  32.8 28.  30.9 23.7 25.9]
 [24.7 22.9 21.9 21.  20.9 23.1 22.  18.2 18.3 15.4 15.4 13.9 13.1 12.2
  13.3  8.8 14.1 10.7 11.9 10.8 12.5  9.7  8.4]]
0.01 units 809
[[-0.1 -0.9  1.7 -0.6 -0.3 -0.6  1.6  2.9  0.9  0.8]
 [ 2.   1.8  1.1  0.7 -1.4  1.3  0.6 -0.   0.3  1.8]
 [ 0.  -1.4 -0.8  3.4  1.1  0.7  3.4  1.9  0.9  1.3]
 [ 1.2  1.3  3.2  4.2  2.5  1.1  3.9  3.9  3.9  3.7]
 [ 2.5  5.5  5.7  4.3  4.6  2.5  5.2  8.5  6.   3.8]
 [ 4.   4.7  4.4  4.9  6.4  5.   6.2  4.6  5.   4.3]
 [ 6.5  4.7  6.   3.8  5.1  4.6  3.3  4.8  5.1  4.1]]
first 10-ms bin above baseline + 3 SD after memory onset: 0.13
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/dec.py <<'EOF'
exec(open(__import__('os').environ['TMPDIR']+'/load.py').read())
import importlib; importlib.reload(mtlwm)
import numpy as np, time
t=time.time()
g=np.random.default_rng(5)
CNT=[x[:, s.correct] for x, s in zip(mtlwm.decoding_counts(S, 1.2), S)]
LAB=[np.isin(s.set_size[s.correct], mtlwm.HIGH).astype(int) for s in S]
for c,l in zip(CNT,LAB):
    acc=[mtlwm.decode_session(c,l,g)[0] for _ in range(10)]
    null=[mtlwm.decode_session(c,l,g,shuffle=True)[0] for _ in range(50)]
    maj=mtlwm.decode_session(c,l,g)[1]
    print(c.shape, round(100*np.median(acc),1), 'maj', round(100*maj,1), 'null med', round(100*np.median(null),1), 'p', (np.sum(np.array(null)>=np.median(acc))+1)/51)
print(time.time()-t)
EOF
$PY $TMPDIR/dec.py
```

```
(33, 154) 52.6 maj 57.1 null med 50.3 p 0.39215686274509803
(36, 159) 48.7 maj 56.6 null med 50.3 p 0.7058823529411765
(52, 159) 57.9 maj 59.1 null med 51.3 p 0.23529411764705882
(54, 163) 44.8 maj 57.7 null med 50.9 p 0.8823529411764706
(85, 170) 44.7 maj 55.9 null med 50.6 p 0.9215686274509803
(29, 166) 41.0 maj 56.6 null med 50.6 p 0.9411764705882353
(96, 172) 51.5 maj 55.2 null med 51.2 p 0.43137254901960786
(48, 167) 43.7 maj 56.9 null med 50.9 p 0.9803921568627451
(87, 170) 49.7 maj 54.7 null med 49.7 p 0.5098039215686274
(63, 168) 50.9 maj 56.5 null med 50.0 p 0.39215686274509803
(23, 153) 47.1 maj 54.9 null med 49.7 p 0.7647058823529411
(62, 169) 49.4 maj 55.0 null med 51.5 p 0.7058823529411765
(11, 177) 53.1 maj 53.7 null med 48.9 p 0.27450980392156865
(28, 177) 49.2 maj 54.2 null med 51.1 p 0.6470588235294118
(29, 178) 49.4 maj 53.9 null med 50.0 p 0.6274509803921569
(73, 176) 45.5 maj 51.1 null med 50.6 p 0.8823529411764706
275.57196617126465
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python - <<'EOF'
import json
nb=json.load(open('reproduce_boran_2022.ipynb'))
print(any(c.get('outputs') for c in nb['cells'] if c['cell_type']=='code'))
print(nb['cells'][13].keys(), nb['cells'][13]['metadata'], nb['cells'][14]['metadata'])
print(''.join(nb['cells'][70]['source']))
EOF
```

```
False
dict_keys(['cell_type', 'execution_count', 'id', 'metadata', 'outputs', 'source']) {'tags': ['finding-no-set-size-signal']} {}
## Summary

| Claim | Outcome |
|---|---|
| behavior-accuracy-by-set-size | reproduced |
| behavior-capacity | reproduced |
| table1-capacity-and-neurons | reproduced |
| behavior-rt-set-size | partially reproduced |
| neurons-recorded | partially reproduced |
| spike-sorting-quality | not reproduced |
| firing-rates-by-period | reproduced |
| fig2c-maintenance-neurons | partially reproduced |
| fig2d-workload-modulated-maintenance-neurons | not reproduced |
| maintenance-neurons-correct-vs-incorrect | not reproduced |
| fig3b-test-neurons | partially reproduced |
| fig4a-dpca-separates-set-sizes | not reproduced (rests on the edge-correction assumption) |
| fig4b-speed-lowest-in-maintenance | reproduced (rests on the edge-correction assumption) |
| fig4c-distance-largest-in-maintenance | partially reproduced (rests on the edge-correction assumption) |
[... 25 more lines not kept]
```

**Agent**

Now I'll write the notebook edits.

**Agent calls Bash**

```bash
cd entries/boran-2022; cat > $TMPDIR/edit_nb.py <<'PYEOF'
import json, uuid
P='reproduce_boran_2022.ipynb'
nb=json.load(open(P))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def code(s,tags=None):
    return dict(cell_type='code',execution_count=None,id=uuid.uuid4().hex[:8],metadata=({'tags':tags} if tags else {}),outputs=[],source=s.splitlines(keepends=True))
def md(s):
    return dict(cell_type='markdown',id=uuid.uuid4().hex[:8],metadata={},source=s.splitlines(keepends=True))
def find(prefix):
    for i,c in enumerate(C):
        if ''.join(c['source']).startswith(prefix): return i
    raise KeyError(prefix)

# E1 response-time quantiles per session
i=find('# The response timestamps precede')
s=src(i)
old='''    print(f"{s.identifier[-20:]}: response minus test onset median {np.median(rt):+.3f} s, "
          f"{100*np.mean(rt < 0):4.1f}% negative, min {rt.min():+.3f} s")'''
new='''    q = np.percentile(rt, [5, 25, 50, 75, 95])
    print(f"{s.identifier[-20:]}: response minus test onset median {np.median(rt):+.3f} s, "
          f"{100*np.mean(rt < 0):4.1f}% negative, min {rt.min():+.3f} s; percentiles 5/25/50/75/95 "
          + " ".join(f"{x:+.2f}" for x in q) + f"; spread 5th to 95th {q[4] - q[0]:.2f} s")'''
assert old in s; setsrc(i,s.replace(old,new))

# E2 alignment cells after finding-no-set-size-signal
i=find('# No neural measure in these files distinguishes')
C.insert(i+1, md('''### Trial alignment (verifier round 1, problem 3)

Two checks of whether the trial rows, with their set-size labels, belong to the spikes they hold.
First, the timing of the response to the memory array at 10 ms resolution: per unit and 10 ms bin,
the trial-mean spike count is compared with the unit's mean in the 0.6 s before memory array onset
(z with the bin's standard error), and the mean of |z| over all 809 units, an unsigned measure of
modulation, is expressed in SD of its pre-onset values. Second, the per-unit set-size effect in each
period with the set-size labels circularly shifted by every offset from 1 to 173 trials within each
session (173 is the smallest session's trial count minus one): if the labels were misaligned by
some offset, that offset would stand out. A comparison with the original NIX files on G-Node GIN
was not made: GIN is not an archive the registry reads, and the claims file does not name those
files as an input.'''))
C.insert(i+2, code('''# 10 ms modulation around memory array onset (0.9 s after trial start)
edges = np.round(np.arange(0.0, 4.6001, 0.01), 3)
tb = edges[:-1]
pre = (tb >= 0.3) & (tb < 0.9)
Zm = []
for s in S:
    for u in range(s.n_units):
        Cn = np.array([np.histogram(x, edges)[0] for x in mtlwm.rel_spikes(s, u)])
        m, se = Cn.mean(0), Cn.std(0, ddof=1) / np.sqrt(Cn.shape[0])
        Zm.append(np.where(se > 0, (m - m[pre].mean()) / np.where(se > 0, se, 1), 0.0))
mod = np.abs(np.array(Zm)).mean(0)
lev = (mod - mod[pre].mean()) / mod[pre].std()
for onset, name in ((0.9, "memory array"), (2.6, "test array")):
    tt = tb - onset
    w = (tt >= -0.1) & (tt < 0.6)
    print(f"unsigned modulation around {name} onset, SD above the pre-memory baseline, 10 ms bins from -0.1 s (one row per 100 ms):")
    print(np.round(lev[w], 1).reshape(7, 10))
    above = (lev > 3) & (tt >= 0)
    run5 = np.array([above[j:j + 5].all() for j in range(len(above))])
    k = np.flatnonzero(run5)
    print(f"   first 10 ms bin after {name} onset that starts 5 bins in a row above 3 SD: "
          f"{tt[k[0]]*1000:.0f} ms" if len(k) else "   none")
pop = np.array([[np.histogram(np.concatenate(mtlwm.rel_spikes(s, u)), edges)[0].sum() for u in range(s.n_units)] for s in S], dtype=object)
popsum = sum(np.array([np.histogram(np.concatenate(mtlwm.rel_spikes(s, u)), edges)[0] for u in range(s.n_units)]).sum(0) for s in S)
p50 = popsum.reshape(-1, 5).sum(1)
print("summed population rate, % change from 0.3 to 0.9 s, 50 ms bins from 0.75 to 1.5 s:",
      np.round(100 * p50[15:30] / p50[6:18].mean() - 100, 0))
# per-unit set-size effect with the labels circularly shifted by every offset
def n_workload_units(win, shift):
    n = 0
    for s in S:
        c = mtlwm.window_counts(s, win); hi = np.isin(np.roll(s.set_size, shift), mtlwm.HIGH)
        n += int(np.nansum(stats.ttest_ind(c[:, hi], c[:, ~hi], axis=1).pvalue < 0.05))
    return n
nmin = min(len(s.trial_start) for s in S)
for per, w in mtlwm.PERIODS.items():
    res = np.array([n_workload_units(w, k) for k in range(nmin)])
    print(f"{per:12s} all trials: true labels {res[0]} units; shifted 1 to {nmin - 1}: median {np.median(res[1:]):.0f}, "
          f"5th to 95th {np.percentile(res[1:], 5):.0f} to {np.percentile(res[1:], 95):.0f}, max {res[1:].max()} (at shift {1 + np.argmax(res[1:])}); "
          f"share of shifts at or above the true labels {np.mean(res[1:] >= res[0]):.2f}")''', ['alignment']))

# E3 regions
i=find('REG_A = np.array(')
s=src(i)
old='''REGIONS = ("Hipp", "Ent", "Amg")'''
new='''REGIONS = ("Hipp", "Ent", "Amg")
# Variants asked for by the verifier (round 1, problem 2), not readings adopted here:
# (c) by name, but participant 8's amygdala-named units counted as hippocampus;
# (d) by name, but the atlas label of the shaft's deepest contact wins where it is hippocampus or
#     amygdala (the same rule for every participant).
REG_C = np.where((REG_B == "Amg") & (SUBJ_ := np.array([s.subject for s in S for _ in range(s.n_units)])) .__eq__("08"), "Hipp", REG_B)
REG_D = np.where(np.isin(REG_A, ["Hipp", "Amg"]) & (REG_B != "other"), REG_A, REG_B)
print("variant (c), name with participant 8's A shafts as hippocampus:", dict(collections.Counter(REG_C)))
print("variant (d), name with the deepest contact's atlas label where it is Hipp or Amyg:", dict(collections.Counter(REG_D)))'''
assert old in s; setsrc(i,s.replace(old,new))
C.insert(i+1, code('''# Per session: each shaft that holds units, its name, the atlas label of its deepest contact and
# that contact's coordinates (as stored; the table gives no space), and the unit count.
rows = []
for s in S:
    e = pd.DataFrame(s.electrodes)
    e["shaft"] = e.label.str.rstrip("0123456789"); e["num"] = e.label.str.extract(r"(\\d+)$")[0].astype(int)
    for sh, n in collections.Counter(l.rstrip("0123456789") for l in s.unit_label).items():
        c = e[e.shaft == sh].sort_values("num").iloc[0]
        rows.append(dict(participant=s.subject, session=s.identifier[-9:], shaft=sh, units=n, by_name=mtlwm.region_by_name(sh + "1"),
                         deepest=c.label, atlas=c.location[:44], x=round(c.x, 1), y=round(c.y, 1), z=round(c.z, 1)))
SHAFTS = pd.DataFrame(rows)
print(SHAFTS.to_string(index=False))
print("amygdala-named shafts whose deepest contact is labelled hippocampus, units per participant:",
      SHAFTS[(SHAFTS.by_name == "Amg") & SHAFTS.atlas.str.startswith("Hipp")].groupby("participant").units.sum().to_dict())''', ['regions']))

# E4 RT step slope
i=find('cid = "behavior-rt-set-size"')
s=src(i)
old='''x = np.concatenate([s.set_size[s.correct] for s in S])'''
new='''for agg, f in (("mean", np.mean), ("median", np.median)):
    Y = np.array([[f(s.response_time[s.correct & (s.set_size == n)]) for n in (1, 2, 4, 6)] for s in S]) * 1000
    print(f"variant, not a reading of the criterion: least-squares slope on the set-size step (1, 2, 3, 4), {agg} RT: "
          f"(i) mean of per-session fits {np.mean([np.polyfit([1, 2, 3, 4], y, 1)[0] for y in Y]):.1f} ms, "
          f"(iii) fit of the four means {np.polyfit([1, 2, 3, 4], Y.mean(0), 1)[0]:.1f} ms")
x = np.concatenate([s.set_size[s.correct] for s in S])'''
assert old in s; setsrc(i,s.replace(old,new))

# E5 neurons-recorded
i=find('n = np.array([s.n_units for s in S])')
s=src(i)
old='''for name, reg in (("(a) atlas, deepest contact", REG_A), ("(b) shaft name", REG_B)):'''
new='''for name, reg in (("(a) atlas, deepest contact", REG_A), ("(b) shaft name", REG_B),
                  ("variant (c), P8 A as Hipp", REG_C), ("variant (d), atlas Hipp/Amyg", REG_D)):'''
assert old in s; setsrc(i,s.replace(old,new))

# E6 fig2c, fig3b counts under the variants
i=find('cid = "fig2c-maintenance-neurons"')
s=src(i)+'''
for paired in (True, False):
    print(f"{'(a) paired' if paired else '(b) unpaired'}, claim seed, region variants: (c) {by_region(MAINT[paired], REG_C)}; (d) {by_region(MAINT[paired], REG_D)}")'''
setsrc(i,s)
i=find('cid = "fig3b-test-neurons"')
s=src(i)
old='''            sel = test_sel(reading, Tc, Ec, Mc, EMc, paired, g, perms)
'''
new='''            sel = test_sel(reading, Tc, Ec, Mc, EMc, paired, g, perms)
            if k == 0:
                TESTSEL[(reading, paired)] = sel
'''
assert old in s; s=s.replace(old,new)
s=s.replace('''for paired in (True, False):
    for reading in ("a", "b", "c"):''','''TESTSEL = {}
for paired in (True, False):
    for reading in ("a", "b", "c"):''',1)
s+='''
for (reading, paired), sel in TESTSEL.items():
    print(f"({reading}) {'paired' if paired else 'unpaired'}, claim seed, region variants: (c) {by_region(sel, REG_C)}; (d) {by_region(sel, REG_D)}")'''
setsrc(i,s)

# E7 fig4b edge-free + 167 ms
i=find('# seed check on the main reading (neurons, edge corrected)')
C.insert(i+1, code('''# Edge-free time points (verifier round 1, problem 5): speed and distance averaged only over time
# points at least 3 kernel SD from the trial edges (0.6 s for the 200 ms kernel, 0.5 s for 167 ms),
# where the edge treatment cannot matter; full-span values for the 167 ms kernel (fig4a reading b).
def runs_spans(R_list, mode, g, sd, n_runs=500):
    ef = (3 * sd, mtlwm.TRIAL[1] - 3 * sd)
    out = {"full": ([], []), "edge-free": ([], [])}
    N = sum(R.shape[0] for R in R_list)
    Xfull = cond_means(R_list, SSc)
    for _ in range(n_runs):
        if mode == "neurons":
            Xc = mtlwm.centre(Xfull[g.integers(0, N, int(round(0.2 * N)))], FIXI)
        else:
            parts = []
            for R, ss in zip(R_list, SSc):
                parts.append(np.stack([R[:, g.choice(np.flatnonzero(ss == n), max(1, int(round(0.2 * (ss == n).sum()))), replace=True)].mean(1)
                                       for n in (1, 2, 4, 6)], 1))
            Xc = mtlwm.centre(np.concatenate(parts, 0), FIXI)
        r = mtlwm.dpca(Xc, 15, 0.0)
        Z = (r["D"] @ Xc.reshape(Xc.shape[0], -1)).reshape(r["D"].shape[0], 4, -1)
        for name, span in (("full", mtlwm.TRIAL), ("edge-free", ef)):
            sp, di = mtlwm.speed_distance(Z, GRID, span)
            out[name][0].append(sp); out[name][1].append(di)
    return {k: (pd.DataFrame(a), pd.DataFrame(b)) for k, (a, b) in out.items()}
t_s = time.time()
RUNS_EF = {}
for j, (mode, sd, ec) in enumerate([("neurons", 0.2, True), ("neurons", 0.2, False), ("neurons", 1 / 6, True), ("neurons", 1 / 6, False),
                                    ("trials", 0.2, True), ("trials", 1 / 6, True)]):
    g = mtlwm.rng(cid, 0, extra=10 + j)
    res = runs_spans(SM[(sd, ec)], mode, g, sd)
    for span, (sp, di) in res.items():
        if span == "full" and sd == 0.2:
            continue   # shown above
        RUNS_EF[(mode, sd, ec, span)] = (sp, di)
        print(f"({'a' if mode == 'neurons' else 'b'}) {mode}, kernel SD {sd*1000:.0f} ms, edge {'corrected' if ec else 'truncated'}, {span}: "
              f"median speed {sp.median().round(1).to_dict()}; encoding highest in {np.mean(sp.idxmax(1) == 'encoding')*100:.0f}% of runs")
        for a, b in (("maintenance", "encoding"), ("maintenance", "test"), ("test", "encoding")):
            t, p = ptt(sp[a], sp[b], g, False)
            print(f"     {a} vs {b} unpaired: t = {t:.1f}, p = {p:.4f}")
# seed check of the edge-free reading, 100 runs each
for sd in (0.2, 1 / 6):
    for k in range(1, 5):
        gk = mtlwm.rng(cid, k, extra=10)
        sp, di = runs_spans(SM[(sd, True)], "neurons", gk, sd, n_runs=100)["edge-free"]
        RUNS_EF[("seed", sd, k)] = (sp, di)
        print(f"seed +{1000*k}, kernel {sd*1000:.0f} ms, edge-free (100 runs): median speed {sp.median().round(1).to_dict()}; "
              f"maintenance < encoding p = {ptt(sp['maintenance'], sp['encoding'], gk, False)[1]:.4f}, < test p = "
              f"{ptt(sp['maintenance'], sp['test'], gk, False)[1]:.4f}; encoding highest in {np.mean(sp.idxmax(1) == 'encoding')*100:.0f}%")
print(f"{time.time() - t_s:.0f} s")''', ['claim:fig4b-speed-lowest-in-maintenance']))

i=find('cid = "fig4c-distance-largest-in-maintenance"')
C.insert(i+1, code('''# Edge-free time points and the 167 ms kernel (runs of the fig4b cell above)
for key, (sp, di) in RUNS_EF.items():
    if key[0] == "seed":
        continue
    mode, sd, ec, span = key
    print(f"({'a' if mode == 'neurons' else 'b'}) {mode}, kernel SD {sd*1000:.0f} ms, edge {'corrected' if ec else 'truncated'}, {span}: "
          f"median distance {di.median().round(2).to_dict()}; maintenance largest in {np.mean(di.idxmax(1) == 'maintenance')*100:.0f}% of runs")
    for b in ("encoding", "fixation", "test"):
        t, p = ptt(di["maintenance"], di[b], g, False)
        print(f"     maintenance vs {b} unpaired: t = {t:.1f}, p = {p:.4f}")
for key, (sp, di) in RUNS_EF.items():
    if key[0] == "seed":
        _, sd, k = key
        print(f"seed +{1000*k}, kernel {sd*1000:.0f} ms, edge-free (100 runs): median distance {di.median().round(2).to_dict()}; "
              f"maintenance vs encoding p = {ptt(di['maintenance'], di['encoding'], g, False)[1]:.4f}; largest in {np.mean(di.idxmax(1) == 'maintenance')*100:.0f}% of runs")''', ['claim:fig4c-distance-largest-in-maintenance']))

# E8 fig4d: median-of-runs null in the main cell; reading (d) per session
i=find('cid = "fig4d-decode-workload-all"')
s=src(i)
old='''print(f"{time.time() - t_dec:.0f} s")'''
new='''# A null of the same statistic as the observed value (verifier round 1, problem 7): each null value
# is the median over 20 resampling runs under one shuffle of the labels, 100 shuffles.
def median_null(mask, labels, K, g, n_shuffles=100, n_runs=20, centre=1.2):
    out = []
    i0s = np.cumsum([0] + [s.n_units for s in S])
    for _ in range(n_shuffles):
        L = [g.permutation(l) for l in labels]
        out.append(np.median(decode(mask, centre, L, K, g, n_runs)))
    return np.array(out)
nm = median_null(ALLU, LAB_W, KW, mtlwm.rng(cid, 0, extra=21))
print(f"null of medians (100 shuffles x 20 runs): median {100*np.median(nm):.1f}%, 5th to 95th {100*np.percentile(nm, 5):.1f} to "
      f"{100*np.percentile(nm, 95):.1f}%; p of the observed median {(np.sum(nm >= np.median(acc)) + 1) / (len(nm) + 1):.3f}")
print(f"{time.time() - t_dec:.0f} s")'''
assert old in s; setsrc(i,s.replace(old,new))
i=find('g = mtlwm.rng(cid, 0, extra=11)')
s=src(i)
old='''print("per session (20 runs each):", np.round(per_s, 1))'''
new='''print("per session (20 runs each):", np.round(per_s, 1))
# Reading (d) as the paper's numbers suggest: each session's own correct trials, unbalanced, 20
# stratified folds (training on 95%, the paper's 145 to 169 trials), decoded per session, as a
# pseudo-population cannot combine sessions with different trial counts. 5 runs per session; the
# null 25 runs with labels shuffled.
rows = []
for i, (s, lab) in enumerate(zip(S, LAB_W)):
    gs = mtlwm.rng(cid, 0, extra=200 + i)
    c = CNT[1.2][i]
    a = [mtlwm.decode_session(c, lab, gs)[0] for _ in range(5)]
    nl = [mtlwm.decode_session(c, lab, gs, shuffle=True)[0] for _ in range(25)]
    rows.append(dict(session=s.identifier[-20:], trials=len(lab), train=int(round(0.95 * len(lab))), acc=100 * np.median(a),
                     majority=100 * max(lab.mean(), 1 - lab.mean()), null_median=100 * np.median(nl), p=(np.sum(np.array(nl) >= np.median(a)) + 1) / 26))
D_ = pd.DataFrame(rows)
print(D_.round(3).to_string(index=False))
print(f"reading (d), per session: median accuracy over sessions {D_.acc.median():.1f}% (range {D_.acc.min():.1f} to {D_.acc.max():.1f}); "
      f"sessions with p < .05: {(D_.p < 0.05).sum()} of {len(D_)}")'''
assert old in s; setsrc(i,s.replace(old,new))

# E9 decode-performance null of medians
i=find('cid = "decode-performance-not-significant"')
s=src(i)
old='''for k in range(1, 5):
    gk = mtlwm.rng(cid, k)'''
new='''gm = mtlwm.rng(cid, 0, extra=21)
nm = []
for _ in range(100):
    nm.append(np.median(decode_all_trials(ALLU, gm, 20, shuffle=True)))
nm = np.array(nm)
print(f"all, null of medians (100 shuffles x 20 runs): median {100*np.median(nm):.1f}%, 95th {100*np.percentile(nm, 95):.1f}%, "
      f"max {100*nm.max():.1f}%")
for k in range(1, 5):
    gk = mtlwm.rng(cid, k)'''
assert old in s; setsrc(i,s.replace(old,new))

json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
print('ok', len(C))
PYEOF
cp reproduce_boran_2022.ipynb $TMPDIR/nb_backup.ipynb; python $TMPDIR/edit_nb.py
```

```
ok 76
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python - <<'EOF'
import json
P='reproduce_boran_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']
def fix(old,new):
    n=0
    for c in C:
        s=''.join(c['source'])
        if old in s:
            c['source']=s.replace(old,new).splitlines(keepends=True); n+=1
    assert n==1,(old,n)
fix('''REG_C = np.where((REG_B == "Amg") & (SUBJ_ := np.array([s.subject for s in S for _ in range(s.n_units)])) .__eq__("08"), "Hipp", REG_B)''','''REG_C = np.where((REG_B == "Amg") & (SUBJ == "08"), "Hipp", REG_B)''')
fix('''    i0s = np.cumsum([0] + [s.n_units for s in S])
''','')
fix('''pop = np.array([[np.histogram(np.concatenate(mtlwm.rel_spikes(s, u)), edges)[0].sum() for u in range(s.n_units)] for s in S], dtype=object)
''','')
fix('''nm = []
for _ in range(100):
    nm.append(np.median(decode_all_trials(ALLU, gm, 20, shuffle=True)))
nm = np.array(nm)''','''nm = []
for _ in range(100):
    LS = [gm.permutation(l) for l in LAB_C]
    accs = [mtlwm.decode_run(CNT_ALL, mtlwm.make_splits(LS, KC_, KC_, gm, "equal"), True) for _ in range(20)]
    nm.append(np.median(accs))
nm = np.array(nm)''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
EOF
head -c 300 $TMPDIR/nb_backup.ipynb; echo; head -c 300 reproduce_boran_2022.ipynb
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "f44e8fbe",
   "metadata": {},
   "source": [
    "# Reproducing Boran et al. (2022) on DANDI:000575\n",
    "\n",
    "Paper. Boran E, Hilfiker P, Stieglitz L, Sarnthein J, Klaver P (2022). Persistent neuronal firing\n",
    "in the medial temp
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "f44e8fbe",
   "metadata": {},
   "source": [
    "# Reproducing Boran et al. (2022) on DANDI:000575\n",
    "\n",
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/harness.py <<'EOF'
import json, sys, os, time, pickle
import matplotlib; matplotlib.use('Agg')
sys.path.insert(0,'.')
nb=json.load(open('reproduce_boran_2022.ipynb'))
cells=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
stop=sys.argv[1]
ns={}
for i,src in enumerate(cells):
    if i==0:
        src=src.replace('FILES = [mtlwm.load_session(a) for a in ASSETS]','FILES = pickle.load(open(os.environ["TMPDIR"]+"/F.pkl","rb")) if os.path.exists(os.environ["TMPDIR"]+"/F.pkl") else [mtlwm.load_session(a) for a in ASSETS]\nimport pickle as _p; _p.dump(FILES, open(os.environ["TMPDIR"]+"/F.pkl","wb"))')
        src='import pickle, os\n'+src
    t=time.time()
    print(f'##### code cell {i}: {src.splitlines()[0][:70]}', flush=True)
    exec(src, ns)
    print(f'##### {time.time()-t:.0f}s', flush=True)
    if stop in src.splitlines()[0]: break
EOF
timeout 1200 $PY $TMPDIR/harness.py 'n = np.array([s.n_units' 2>&1 | tail -150
```

```
Sat Dec 12 04:32:27 UTC 2026
##### code cell 0: import pickle, os
dandiset 000575 version 0.231010.1811: 18 files, 16 distinct sessions, loaded in 27 s
##### 29s
##### code cell 1: rows = []
                                                file           identifier             start  trials  units  spikes  correct  obs_eq_trials
0    sub-01_ses-20140827T193800_behavior+ecephys.nwb  subject01_session01  2014-08-27T19:38     189     33   55038      154           True
1    sub-02_ses-20171011T152100_behavior+ecephys.nwb  subject02_session01  2017-10-11T15:21     192     36   45296      159           True
2    sub-03_ses-20170113T105000_behavior+ecephys.nwb  subject03_session01  2017-01-13T10:50     192     52   78193      159           True
3    sub-03_ses-20170113T111800_behavior+ecephys.nwb  subject03_session02  2017-01-13T11:18     191     54   97892      163           True
4    sub-04_ses-20170118T161000_behavior+ecephys.nwb  subject04_session01  2017-01-18T16:10     191     85  250782      170           True
5    sub-05_ses-20180704T132100_behavior+ecephys.nwb  subject05_session01  2018-07-04T13:21     192     29   70068      166           True
6    sub-06_ses-20171027T113600_behavior+ecephys.nwb  subject06_session01  2017-10-27T11:36     192     96  204755      172           True
7    sub-07_ses-20181027T183600_behavior+ecephys.nwb  subject07_session01  2018-10-27T18:36     189     48   73676      167           True
8    sub-08_ses-20190116T110300_behavior+ecephys.nwb  subject08_session01  2019-01-16T11:03     190     87  178178      170           True
9    sub-08_ses-20190116T125000_behavior+ecephys.nwb  subject08_session02  2019-01-16T12:50     191     63  133575      168           True
10   sub-09_ses-20150305T112000_behavior+ecephys.nwb  subject09_session01  2015-03-05T11:20     174     23   71066      153           True
11   sub-10_ses-20160303T114400_behavior+ecephys.nwb  subject10_session01  2016-03-03T11:44     188     62  209000      169           True
12
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python - <<'EOF'
import json
P='reproduce_boran_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']
def fix(old,new):
    n=0
    for c in C:
        s=''.join(c['source'])
        if old in s:
            c['source']=s.replace(old,new).splitlines(keepends=True); n+=1
    assert n==1,(old,n)
fix('''    tt = tb - onset
    w = (tt >= -0.1) & (tt < 0.6)
''','''    k0 = int(round(onset / 0.01))
    tt = (np.arange(len(tb)) - k0) * 0.01
    w = slice(k0 - 10, k0 + 60)
''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
EOF
PY=executed/boran-2022/.venv/bin/python; timeout 1200 $PY $TMPDIR/harness.py 'n = np.array([s.n_units' 2>&1 | sed -n '/code cell 9/,$p'
```

```
##### code cell 9: # 10 ms modulation around memory array onset (0.9 s after trial start)
unsigned modulation around memory array onset, SD above the pre-memory baseline, 10 ms bins from -0.1 s (one row per 100 ms):
[[-0.1 -0.9  1.7 -0.6 -0.3 -0.6  1.6  2.9  0.9  0.8]
 [ 2.   1.8  1.1  0.7 -1.4  1.3  0.6 -0.   0.3  1.8]
 [ 0.  -1.4 -0.8  3.4  1.1  0.7  3.4  1.9  0.9  1.3]
 [ 1.2  1.3  3.2  4.2  2.5  1.1  3.9  3.9  3.9  3.7]
 [ 2.5  5.5  5.7  4.3  4.6  2.5  5.2  8.5  6.   3.8]
 [ 4.   4.7  4.4  4.9  6.4  5.   6.2  4.6  5.   4.3]
 [ 6.5  4.7  6.   3.8  5.1  4.6  3.3  4.8  5.1  4.1]]
   first 10 ms bin after memory array onset that starts 5 bins in a row above 3 SD: 360 ms
unsigned modulation around test array onset, SD above the pre-memory baseline, 10 ms bins from -0.1 s (one row per 100 ms):
[[2.5 2.6 1.8 3.1 4.5 2.2 3.6 3.3 2.8 3.9]
 [3.3 3.5 2.5 3.7 3.4 4.7 2.9 5.2 0.8 4.8]
 [4.5 4.3 4.9 4.7 4.6 2.8 1.2 4.  5.8 3.7]
 [3.5 5.8 3.2 5.9 4.7 5.9 5.6 5.7 3.6 5. ]
 [3.1 6.1 3.9 6.7 7.4 6.  7.1 6.2 5.6 6.4]
 [6.7 4.6 6.7 7.2 6.1 7.4 6.9 7.2 5.9 6.9]
 [6.6 6.5 7.2 5.7 7.4 6.3 7.7 6.6 7.7 7. ]]
   first 10 ms bin after test array onset that starts 5 bins in a row above 3 SD: 90 ms
summed population rate, % change from 0.3 to 0.9 s, 50 ms bins from 0.75 to 1.5 s: [ 2.  1.  0.  1. -0.  2.  2.  0. -1. -1. -1. -3. -4. -3. -4.]
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/t4b.py <<'EOF'
import json, sys, os, pickle, time
sys.path.insert(0,'.')
import numpy as np, pandas as pd, mtlwm
nb=json.load(open('reproduce_boran_2022.ipynb'))
cells=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
F=pickle.load(open(os.environ['TMPDIR']+'/F.pkl','rb')); S=mtlwm.unique_sessions(F)
ns=dict(np=np,pd=pd,mtlwm=mtlwm,S=S,time=time)
c50=[c for c in cells if c.startswith('cid = "fig4a')][0]
# only smoothing part
exec(c50.split('DP = {}')[0], ns)
c54=[c for c in cells if c.startswith('cid = "fig4b')][0]
exec(c54.split('t_s = time.time()')[0], ns)
new=[c for c in cells if c.startswith('# Edge-free time points (verifier')][0]
new=new.replace('n_runs=500','n_runs=4').replace('n_runs=100','n_runs=3')
exec(new, ns)
ns['cid']='fig4c-distance-largest-in-maintenance'; ns['g']=mtlwm.rng(ns['cid'])
exec([c for c in cells if c.startswith('# Edge-free time points and the 167')][0], ns)
EOF
$PY $TMPDIR/t4b.py 2>&1 | tail -40
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t4b.py", line 10, in <module>
    exec(c50.split('DP = {}')[0], ns)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 13, in <module>
NameError: name 'resource' is not defined. Did you forget to import 'resource'?
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; sed -i 's/ns=dict(np=np,pd=pd,mtlwm=mtlwm,S=S,time=time)/import resource; ns=dict(np=np,pd=pd,mtlwm=mtlwm,S=S,time=time,resource=resource)/' $TMPDIR/t4b.py; $PY $TMPDIR/t4b.py 2>&1 | tail -60
```

```
maintenance vs encoding unpaired: t = -5.1, p = 0.0300
     maintenance vs test unpaired: t = -6.6, p = 0.0290
     test vs encoding unpaired: t = -0.3, p = 0.7732
(b) trials, kernel SD 167 ms, edge corrected, edge-free: median speed {'fixation': 43.9, 'encoding': 56.3, 'maintenance': 45.5, 'test': 60.5}; encoding highest in 25% of runs
     maintenance vs encoding unpaired: t = -5.1, p = 0.0250
     maintenance vs test unpaired: t = -11.1, p = 0.0300
     test vs encoding unpaired: t = 2.5, p = 0.0799
seed +1000, kernel 200 ms, edge-free (100 runs): median speed {'fixation': 10.8, 'encoding': 17.3, 'maintenance': 12.2, 'test': 19.1}; maintenance < encoding p = 0.1139, < test p = 0.1049; encoding highest in 33%
seed +2000, kernel 200 ms, edge-free (100 runs): median speed {'fixation': 11.5, 'encoding': 20.6, 'maintenance': 13.1, 'test': 18.6}; maintenance < encoding p = 0.1109, < test p = 0.0929; encoding highest in 67%
seed +3000, kernel 200 ms, edge-free (100 runs): median speed {'fixation': 11.3, 'encoding': 20.5, 'maintenance': 14.0, 'test': 24.4}; maintenance < encoding p = 0.1069, < test p = 0.0939; encoding highest in 33%
seed +4000, kernel 200 ms, edge-free (100 runs): median speed {'fixation': 12.5, 'encoding': 17.0, 'maintenance': 12.6, 'test': 16.0}; maintenance < encoding p = 0.0949, < test p = 0.1079; encoding highest in 67%
seed +1000, kernel 167 ms, edge-free (100 runs): median speed {'fixation': 12.6, 'encoding': 21.0, 'maintenance': 14.0, 'test': 22.0}; maintenance < encoding p = 0.1139, < test p = 0.1049; encoding highest in 33%
seed +2000, kernel 167 ms, edge-free (100 runs): median speed {'fixation': 14.7, 'encoding': 24.9, 'maintenance': 15.4, 'test': 21.9}; maintenance < encoding p = 0.1109, < test p = 0.0929; encoding highest in 67%
seed +3000, kernel 167 ms, edge-free (100 runs): median speed {'fixation': 13.8, 'encoding': 24.8, 'maintenance': 15.9, 'test': 27.0}; maintenance < encoding p = 0.1069, < test p = 0.0939; encoding highest in 33%
s
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/tdec.py <<'EOF'
import json, sys, os, pickle, time, re
sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('reproduce_boran_2022.ipynb'))
cells=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
ns={}
c0=cells[0].replace('FILES = [mtlwm.load_session(a) for a in ASSETS]','FILES = pickle.load(open(os.environ["TMPDIR"]+"/F.pkl","rb"))')
exec('import pickle, os\n'+c0, ns)
exec([c for c in cells if c.startswith('REG_A')][0], ns)
for pre in ('cid = "fig4d-decode-workload-all"','g = mtlwm.rng(cid, 0, extra=11)','cid = "decode-performance-not-significant"'):
    c=[c for c in cells if c.startswith(pre)][0]
    c=re.sub(r'\b(500|1000)\b','4',c); c=re.sub(r'\b(100|30|25)\b','3',c); c=c.replace('range(5)','range(2)').replace('range(1, 5)','range(1, 2)')
    c=c.replace('n_shuffles=3, n_runs=20','n_shuffles=3, n_runs=2').replace('for _ in range(20)]','for _ in range(2)]')
    t=time.time(); exec(c, ns); print('---', time.time()-t)
EOF
$PY $TMPDIR/tdec.py 2>&1 | tail -50
```

```
reading (b): {np.str_('Hipp'): 364, np.str_('Amg'): 226, np.str_('Ent'): 217, np.str_('other'): 2}
by atlas (a)  Amg  Ent  Hipp  other
by name (b)                        
Amg           102    0   124      0
Ent            44  168     5      0
Hipp            0    0   231    133
other           0    0     2      0
smallest number of correct trials per label in a session: 65; used 60 per label (3 per split)
main (a 1.2 s, c, e): median accuracy 1.3% (IQR 1.3 to 1.3); null median 1.4%, 95th pct 1.5%, max 1.5%; p = 0.8000 (Bonferroni threshold .0125)
null of medians (3 shuffles x 20 runs): median 1.6%, 5th to 95th 1.6 to 1.7%; p of the observed median 1.000
1 s
--- 1.320082187652588
   trials     features  acc_1_2  acc_1_3  median_over_maint_windows range_over_windows
(c) equal (e) z-scored      1.4      1.2                        1.4         1.2 to 1.6
(c) equal      (f) raw      1.5      1.5                        1.5         1.3 to 1.5
  (d) own (e) z-scored      1.4      1.6                        1.4         1.3 to 1.7
  (d) own      (f) raw      1.4      1.4                        1.6         1.2 to 1.8
seed +4 (3 runs, main combination): median 1.3%
leave one participant out: {np.str_('01'): np.float64(1.4), np.str_('02'): np.float64(1.2), np.str_('03'): np.float64(1.1), np.str_('04'): np.float64(1.2), np.str_('05'): np.float64(1.3), np.str_('06'): np.float64(1.3), np.str_('07'): np.float64(1.4), np.str_('08'): np.float64(1.2), np.str_('09'): np.float64(1.4), np.str_('10'): np.float64(1.3), np.str_('11'): np.float64(1.2), np.str_('12'): np.float64(1.4), np.str_('13'): np.float64(1.5)}
   IQR 1.1 to 1.4%
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd  timeout 7000 python tools/entry.py all entries/boran-2022 > $TMPDIR/run1.log 2>&1; echo exit $?; date -u; tail -30 $TMPDIR/run1.log
```

```
Sat Dec 12 04:36:19 UTC 2026
exit 1
Sat Dec 12 05:38:56 UTC 2026
Installed kernelspec registry-boran-2022 in executed/boran-2022/.venv/share/jupyter/kernels/registry-boran-2022
took 62 minutes; the limit is 60
0 error(s)
FAIL  reproduce_boran_2022.ipynb  (3745 s)
```

**Agent calls Bash**

```bash
cd  ls -la executed/boran-2022/; python - <<'EOF'
import json
nb=json.load(open('executed/boran-2022/reproduce_boran_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    m=c.get('metadata',{}).get('execution',{})
    print(i, c['metadata'].get('tags'), m.get('iopub.execute_input','')[11:19], ''.join(c['source'])[:50].replace('\n',' '))
EOF
```

```
total 304
drwxr-xr-x 3 runner runner   4096 Dec 12 04:36 .
drwxr-xr-x 3 runner runner   4096 Dec 12 04:20 ..
drwxr-xr-x 5 runner runner   4096 Dec 12 04:36 .venv
-rw-r--r-- 1 runner runner 293203 Dec 12 05:38 reproduce_boran_2022.ipynb
-rw-r--r-- 1 runner runner    200 Dec 12 05:38 result.json
1 None 04:36:34 import time, resource, collections import numpy as
3 ['sanity'] 04:37:04 rows = [] for f in FILES:     rows.append(dict(fil
5 ['finding-duplicate-files'] 04:37:04 # Two pairs of files of participant 12 hold the sa
6 ['finding-trial-counts'] 04:37:04 # Sessions hold fewer than the 192 trials the desc
7 ['finding-response-times'] 04:37:05 # The response timestamps precede the test array o
8 ['finding-unit-electrodes'] 04:37:05 # Units point to rows of the electrodes table that
9 ['finding-laterality'] 04:37:05 # Participant 12: the shaft named ECL (left entorh
11 ['clock'] 04:37:05 def n_responsive(t0):     out = []     for s in S:
13 ['finding-no-set-size-signal'] 04:37:08 # No neural measure in these files distinguishes t
15 ['alignment'] 04:37:09 # 10 ms modulation around memory array onset (0.9 
17 None 04:37:40 REG_A = np.array([mtlwm.region_by_atlas(l) for s i
18 ['regions'] 04:37:41 # Per session: each shaft that holds units, its na
20 ['claim:behavior-accuracy-by-set-size'] 04:37:41 cid = "behavior-accuracy-by-set-size" acc = np.arr
23 ['claim:behavior-capacity'] 04:37:42 K = [mtlwm.capacity(s) for s in S] KP = np.array([
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/boran-2022/reproduce_boran_2022.ipynb 59 63 66 67 73 | grep -v "^seed +.*000 (100 runs, main" | cut -c1-400
```

```
==== cell 59 ['claim:fig4b-speed-lowest-in-maintenance']
# Edge-free time points (verifier round 1, problem 5): speed and distance averaged only over time
# points at least 3 kernel SD from the trial edges (0.6 s for the 200 ms kernel, 0.5 s for 167 ms),
# where the edge treatment cannot matter; full-span values for the 167 ms kernel (fig4a reading b).
def runs_spans(R_list, mode, g, sd, n_runs=500):
    ef = (3 * sd, mtlwm.TRIAL[1] - 3 * sd)
    out = {"full": ([], []), "edge-free": ([], [])}
    N = sum(R.shape[0] for R in R_list)
    Xfull = cond_means(R_list, SSc)
    for _ in range(n_runs):
        if mode == "neurons":
            Xc = mtlwm.centre(Xfull[g.integers(0, N, int(round(0.2 * N)))], FIXI)
        else:
            parts = []
            for R, ss in zip(R_list, SSc):
                parts.append(np.stack([R[:, g.choice(np.flatnonzero(ss == n), max(1, int(round(0.2 * (ss == n).sum()))), replace=True)].mean(1)
                                       for n in (1, 2, 4, 6)], 1))
            Xc = mtlwm.centre(np.concatenate(parts, 0), FIXI)
        r = mtlwm.dpca(Xc, 15, 0.0)
        Z = (r["D"] @ Xc.reshape(Xc.shape[0], -1)).reshape(r["D"].shape[0], 4, -1)
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python - <<'EOF'
import json
P='reproduce_boran_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']
def find(prefix):
    for i,c in enumerate(C):
        if ''.join(c['source']).startswith(prefix): return i
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def src(i): return ''.join(C[i]['source'])
def rep(i,old,new):
    s=src(i); assert old in s,(old); setsrc(i,s.replace(old,new))
i=find('cid = "fig4b-speed-lowest-in-maintenance"')
rep(i,'''def runs(R_list, mode, g, n_runs=500):
    sp_all, di_all = [], []
''','''def runs(R_list, mode, g, n_runs=500, sd=0.2):
    """Speed and distance per run over the whole trial ("full") and over the time points at least
    3 kernel SD from the trial edges ("edge-free"; verifier round 1, problem 5), from the same runs."""
    ef = (3 * sd, mtlwm.TRIAL[1] - 3 * sd)
    out = {"full": ([], []), "edge-free": ([], [])}
''')
rep(i,'''        sp, di = mtlwm.speed_distance(Z, GRID)
        sp_all.append(sp); di_all.append(di)
    return pd.DataFrame(sp_all), pd.DataFrame(di_all)''','''        for name, span in (("full", mtlwm.TRIAL), ("edge-free", ef)):
            sp, di = mtlwm.speed_distance(Z, GRID, span)
            out[name][0].append(sp); out[name][1].append(di)
    return {k: (pd.DataFrame(a), pd.DataFrame(b)) for k, (a, b) in out.items()}''')
rep(i,'''RUNS = {}
''','''RUNS, RUNS_EF = {}, {}
''')
rep(i,'''        RUNS[(mode, ec)] = runs(SM[(0.2, ec)], mode, g)
''','''        res = runs(SM[(0.2, ec)], mode, g)
        RUNS[(mode, ec)] = res["full"]
        RUNS_EF[(mode, 0.2, ec, "edge-free")] = res["edge-free"]
''')
i=find('# seed check on the main reading (neurons, edge corrected)')
rep(i,'''    sp, di = runs(SM[(0.2, True)], "neurons", g, n_runs=100)
    SEEDRUNS[k] = (sp, di)''','''    res = runs(SM[(0.2, True)], "neurons", g, n_runs=100)
    sp, di = res["full"]
    SEEDRUNS[k] = (sp, di)
    RUNS_EF[("seed", 0.2, k)] = res["edge-free"]''')
i=find('# Edge-free time points (verifier round 1')
setsrc(i,'''# Edge-free time points (verifier round 1, problem 5): speed and distance averaged only over time
# points at least 3 kernel SD from the trial edges (0.6 s for the 200 ms kernel, 0.5 s for 167 ms),
# where the edge treatment cannot matter. The 200 ms values come from the runs above; the 167 ms
# kernel (fig4a reading b) is run here, 200 runs per combination, full span and edge-free.
t_s = time.time()
for j, (mode, ec) in enumerate([("neurons", True), ("neurons", False), ("trials", True)]):
    res = runs(SM[(1 / 6, ec)], mode, mtlwm.rng(cid, 0, extra=10 + j), n_runs=200, sd=1 / 6)
    for span in ("full", "edge-free"):
        RUNS_EF[(mode, 1 / 6, ec, span)] = res[span]
g = mtlwm.rng(cid, 0, extra=20)
for key in sorted((k for k in RUNS_EF if k[0] != "seed"), key=lambda k: (-k[1], k[0], not k[2], k[3])):
    mode, sd, ec, span = key
    sp, di = RUNS_EF[key]
    print(f"({'a' if mode == 'neurons' else 'b'}) {mode}, kernel SD {sd*1000:.0f} ms, edge {'corrected' if ec else 'truncated'}, {span} ({len(sp)} runs): "
          f"median speed {sp.median().round(1).to_dict()}; encoding highest in {np.mean(sp.idxmax(1) == 'encoding')*100:.0f}% of runs")
    for a, b in (("maintenance", "encoding"), ("maintenance", "test"), ("test", "encoding")):
        t, p = ptt(sp[a], sp[b], g, False)
        print(f"     {a} vs {b} unpaired: t = {t:.1f}, p = {p:.4f}")
for k in range(1, 5):
    sp, di = RUNS_EF[("seed", 0.2, k)]
    print(f"seed +{1000*k}, kernel 200 ms, neurons, edge corrected, edge-free (100 runs): median speed {sp.median().round(1).to_dict()}; "
          f"maintenance < encoding p = {ptt(sp['maintenance'], sp['encoding'], g, False)[1]:.4f}, < test p = "
          f"{ptt(sp['maintenance'], sp['test'], g, False)[1]:.4f}; encoding highest in {np.mean(sp.idxmax(1) == 'encoding')*100:.0f}%")
print(f"{time.time() - t_s:.0f} s")
''')
i=find('# Edge-free time points and the 167 ms kernel')
setsrc(i,'''# Edge-free time points and the 167 ms kernel (runs of the fig4b cells above)
for key in sorted((k for k in RUNS_EF if k[0] != "seed"), key=lambda k: (-k[1], k[0], not k[2], k[3])):
    mode, sd, ec, span = key
    sp, di = RUNS_EF[key]
    print(f"({'a' if mode == 'neurons' else 'b'}) {mode}, kernel SD {sd*1000:.0f} ms, edge {'corrected' if ec else 'truncated'}, {span} ({len(di)} runs): "
          f"median distance {di.median().round(2).to_dict()}; maintenance largest in {np.mean(di.idxmax(1) == 'maintenance')*100:.0f}% of runs")
    for b in ("encoding", "fixation", "test"):
        t, p = ptt(di["maintenance"], di[b], g, False)
        print(f"     maintenance vs {b} unpaired: t = {t:.1f}, p = {p:.4f}")
for k in range(1, 5):
    sp, di = RUNS_EF[("seed", 0.2, k)]
    print(f"seed +{1000*k}, kernel 200 ms, neurons, edge corrected, edge-free (100 runs): median distance {di.median().round(2).to_dict()}; "
          f"maintenance vs encoding p = {ptt(di['maintenance'], di['encoding'], g, False)[1]:.4f}; largest in {np.mean(di.idxmax(1) == 'maintenance')*100:.0f}% of runs")
''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
EOF
grep -n "runs(" reproduce_boran_2022.ipynb | head -20
```

```
1396:    "def runs(R_list, mode, g, n_runs=500, sd=0.2):\n",
1437:    "        res = runs(SM[(0.2, ec)], mode, g)\n",
1465:    "    res = runs(SM[(0.2, True)], \"neurons\", g, n_runs=100)\n",
1495:    "    res = runs(SM[(1 / 6, ec)], mode, mtlwm.rng(cid, 0, extra=10 + j), n_runs=200, sd=1 / 6)\n",
```

**Agent calls Bash**

```bash
cd entries/boran-2022; PY=executed/boran-2022/.venv/bin/python; cat > $TMPDIR/t4b2.py <<'EOF'
import json, sys, os, pickle, time, resource
sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
import numpy as np, pandas as pd, mtlwm, matplotlib.pyplot as plt
nb=json.load(open('reproduce_boran_2022.ipynb'))
cells=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
F=pickle.load(open(os.environ['TMPDIR']+'/F.pkl','rb')); S=mtlwm.unique_sessions(F)
ns=dict(np=np,pd=pd,mtlwm=mtlwm,S=S,time=time,resource=resource,plt=plt)
c50=[c for c in cells if c.startswith('cid = "fig4a')][0]
exec(c50.split('DP = {}')[0], ns)
for pre in ('cid = "fig4b','# seed check on the main','# Edge-free time points (verifier','cid = "fig4c','# Edge-free time points and the 167'):
    c=[c for c in cells if c.startswith(pre)][0]
    c=c.replace('mode, g)\n','mode, g, n_runs=4)\n').replace('n_runs=100','n_runs=3').replace('n_runs=200','n_runs=3')
    exec(c, ns)
EOF
$PY $TMPDIR/t4b2.py 2>&1 | tail -30
```

```
maintenance vs fixation unpaired: t = -1.0, p = 0.3966
     maintenance vs test unpaired: t = 3.2, p = 0.0629
(a) neurons, kernel SD 167 ms, edge corrected, edge-free (3 runs): median distance {'fixation': 5.19, 'encoding': 5.02, 'maintenance': 5.63, 'test': 5.73}; maintenance largest in 67% of runs
     maintenance vs encoding unpaired: t = 2.9, p = 0.0919
     maintenance vs fixation unpaired: t = 0.3, p = 0.8092
     maintenance vs test unpaired: t = 0.8, p = 0.7033
(a) neurons, kernel SD 167 ms, edge corrected, full (3 runs): median distance {'fixation': 5.5, 'encoding': 5.02, 'maintenance': 5.63, 'test': 5.98}; maintenance largest in 33% of runs
     maintenance vs encoding unpaired: t = 2.9, p = 0.0969
     maintenance vs fixation unpaired: t = -0.3, p = 0.9131
     maintenance vs test unpaired: t = 0.2, p = 0.9001
(a) neurons, kernel SD 167 ms, edge truncated, edge-free (3 runs): median distance {'fixation': 5.98, 'encoding': 4.83, 'maintenance': 5.76, 'test': 4.86}; maintenance largest in 67% of runs
     maintenance vs encoding unpaired: t = 1.2, p = 0.3277
     maintenance vs fixation unpaired: t = 0.1, p = 0.9031
     maintenance vs test unpaired: t = 1.2, p = 0.3137
(a) neurons, kernel SD 167 ms, edge truncated, full (3 runs): median distance {'fixation': 5.31, 'encoding': 4.83, 'maintenance': 5.76, 'test': 4.76}; maintenance largest in 67% of runs
     maintenance vs encoding unpaired: t = 1.2, p = 0.2837
     maintenance vs fixation unpaired: t = 1.0, p = 0.4246
     maintenance vs test unpaired: t = 1.4, p = 0.1918
(b) trials, kernel SD 167 ms, edge corrected, edge-free (3 runs): median distance {'fixation': 29.85, 'encoding': 26.73, 'maintenance': 28.23, 'test': 25.49}; maintenance largest in 0% of runs
     maintenance vs encoding unpaired: t = 0.7, p = 0.5255
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd  timeout 7000 python tools/entry.py all entries/boran-2022 > $TMPDIR/run2.log 2>&1; echo exit $?; date -u; tail -8 $TMPDIR/run2.log
```

```
Sat Dec 12 05:40:38 UTC 2026
exit 0
Sat Dec 12 06:32:00 UTC 2026
Installed kernelspec registry-boran-2022 in executed/boran-2022/.venv/share/jupyter/kernels/registry-boran-2022
0 error(s)
pass  reproduce_boran_2022.ipynb  (3071 s)
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/boran-2022/reproduce_boran_2022.ipynb 57 58 59 62 63 | grep -A200 -e "--out--" | grep -v "^--out--" | cut -c1-330
```

```
(a) subsample neurons, edge corrected: median speed per period {'fixation': 10.0, 'encoding': 18.2, 'maintenance': 12.4, 'test': 15.7}; encoding highest in 77% of runs
     maintenance vs encoding unpaired: t = -36.6, p = 0.0010
     maintenance vs encoding paired: t = -58.0, p = 0.0010
     maintenance vs test unpaired: t = -22.7, p = 0.0010
     maintenance vs test paired: t = -44.2, p = 0.0010

(a) subsample neurons, edge truncated: median speed per period {'fixation': 35.3, 'encoding': 18.3, 'maintenance': 12.4, 'test': 26.6}; encoding highest in 0% of runs
     maintenance vs encoding unpaired: t = -36.7, p = 0.0010
     maintenance vs encoding paired: t = -58.7, p = 0.0010
     maintenance vs test unpaired: t = -60.6, p = 0.0010
     maintenance vs test paired: t = -89.0, p = 0.0010

(b) subsample trials, edge corrected: median speed per period {'fixation': 33.5, 'encoding': 49.8, 'maintenance': 40.0, 'test': 45.6}; encoding highest in 85% of runs
     maintenance vs encoding unpaired: t = -55.4, p = 0.0010
     maintenance vs encoding paired: t = -61.9, p = 0.0010
     maintenance vs test unpaired: t = -36.6, p = 0.0010
     maintenance vs test paired: t = -36.2, p = 0.0010
392 s

==== cell 58 ['claim:fig4b-speed-lowest-in-maintenance']
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/boran-2022/reproduce_boran_2022.ipynb'))
for i in (15,17,41,50,66,67,73):
    c=nb['cells'][i]
    out=''.join(''.join(o.get('text','')) for o in c['outputs'])
    lines=[l for l in out.splitlines() if any(k in l for k in ('variant','unsigned','first 10','summed','all trials:','null of medians','reading (d)','seed +','region variants'))]
    print(i, '\n'.join(lines)[:3000])
EOF
```

```
15 unsigned modulation around memory array onset, SD above the pre-memory baseline, 10 ms bins from -0.1 s (one row per 100 ms):
   first 10 ms bin after memory array onset that starts 5 bins in a row above 3 SD: 360 ms
unsigned modulation around test array onset, SD above the pre-memory baseline, 10 ms bins from -0.1 s (one row per 100 ms):
   first 10 ms bin after test array onset that starts 5 bins in a row above 3 SD: 90 ms
summed population rate, % change from 0.3 to 0.9 s, 50 ms bins from 0.75 to 1.5 s: [ 2.  1.  0.  1. -0.  2.  2.  0. -1. -1. -1. -3. -4. -3. -4.]
fixation     all trials: true labels 43 units; shifted 1 to 173: median 37, 5th to 95th 28 to 47, max 52 (at shift 152); share of shifts at or above the true labels 0.18
encoding     all trials: true labels 26 units; shifted 1 to 173: median 36, 5th to 95th 28 to 47, max 53 (at shift 166); share of shifts at or above the true labels 0.98
maintenance  all trials: true labels 35 units; shifted 1 to 173: median 36, 5th to 95th 27 to 50, max 58 (at shift 69); share of shifts at or above the true labels 0.58
test         all trials: true labels 36 units; shifted 1 to 173: median 37, 5th to 95th 26 to 51, max 65 (at shift 92); share of shifts at or above the true labels 0.55
17 variant (c), name with participant 8's A shafts as hippocampus: {np.str_('Hipp'): 439, np.str_('Amg'): 151, np.str_('Ent'): 217, np.str_('other'): 2}
variant (d), name with the deepest contact's atlas label where it is Hipp or Amyg: {np.str_('Hipp'): 493, np.str_('Amg'): 146, np.str_('Ent'): 168, np.str_('other'): 2}
41 (a) paired seed +1000: all 92; regions by name (b) {'Hipp': 46, 'Ent': 27, 'Amg': 19} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 46, 'Ent': 20, 'Amg': 13} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
(a) paired seed +2000: all 92; regions by name (b) {'Hipp': 46, 'Ent': 28, 'Amg': 18} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 43, 'Ent': 20, 'Amg': 15} p {'Hipp': 0
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/boran-2022.yaml'))
for cl in c['claims']:
    if cl['id'] in ('fig2c-maintenance-neurons','fig3b-test-neurons','neurons-recorded','behavior-rt-set-size'):
        print(cl['id'], [(e['quantity'][:40],e['value'],e.get('tolerance')) for e in cl['expected']]); print(cl['criterion'][:900]); print()
EOF
```

```
behavior-rt-set-size [('number of correct trials', 2678, 267.8), ('increase in response time per item', 118, 11.8), ('F statistic of the set-size effect', 48.47, 4.85)]
Response time from test array onset (Figure 1c legend), correct trials. The ANOVA as in behavior-accuracy-by-set-size, on per-session values. Open, the per-session value; readings (a) mean RT (the text) and (b) median RT (Figure 1c). Open, how 118 ms/item is obtained; readings (i) the slope of a line fit of per-session values on set size, averaged over sessions, (ii) the slope of a line fit over all correct trials pooled, (iii) the slope of a line fit of the four set-size means. Reproduced when RT rises with set size, the ANOVA has p < .05, and under one reading the slope, the F value and the trial count are within tolerance.

neurons-recorded [('neurons, all', 809, 80.9), ('neurons, hippocampus', 454, 45.4), ('neurons, entorhinal cortex', 209, 20.9), ('neurons, amygdala', 146, 14.6), ('mean neurons per session', 50, 5), ('standard deviation of neurons per sessio', 25, 2.5), ('fewest neurons in a session, bound of th', 11, 1.1), ('most neurons in a session, bound of the ', 96, 9.6)]
The paper groups neurons by "anatomical region" (Methods 2.5) and shows the microwire tip locations colour-coded by region (Figure 1d legend), but does not say how a neuron's region is assigned. Readings (a) by the anatomical location of the microwire tips, as Figure 1d shows them, and (b) by electrode name, hippocampus the head and body electrodes (AH and PH, Table 1 legend), entorhinal cortex EC and amygdala A. The per-region claims (fig2c, fig2d, fig3b, fig4d) use the reading under which this claim is judged. Reproduced when, under one reading, all values are within tolerance.

fig2c-maintenance-neurons [('maintenance neurons, hippocampus', 55, 5.5), ('maintenance neurons, entorhinal cortex', 21, 2.1), ('maintenance neurons, amygdala', 16, 1.6)]
Correct trials. Per neuron, the firing rate in the maintenance period (0.9
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python - <<'EOF'
import json
nb=json.load(open('reproduce_boran_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and (s.startswith('**Result') or s.startswith('### fig4b') or s.startswith('### fig4c') or s.startswith('### spike')):
        print(i, s[:120].replace('\n',' '))
EOF
python $TMPDIR/show.py reproduce_boran_2022.ipynb 41 51 64 65 | head -80
```

```
21 **Result: reproduced.** Pooled over trials (reading a) the percentages are 97.8, 97.9, 84.3 and 72.6 at set sizes 1, 2, 
24 **Result: reproduced.** Under reading (a), per participant, the median Pashler Kmax is 3.23 (range 2.25 to 5.00) and the
27 **Result: reproduced.** All 13 neuron counts equal Table 1 (33, 36, 106, 85, 29, 96, 48, 150, 23, 62, 11, 57, 73), and a
30 **Result: partially reproduced.** The count of correct trials is 2678, as printed. Response time rises with set size and
33 **Result: partially reproduced.** The files hold 809 neurons, 50.6 plus or minus 25.4 per session (range 11 to 96), all 
34 ### spike-sorting-quality  > Over all neurons, 0.79 plus or minus 1.54% of inter-spike intervals were shorter than 3 ms,
36 **Result: not reproduced.** Within trials (reading ii; the whole recording, reading i, is not in the files) the share of
39 **Result: reproduced.** On correct trials (a), the medians are 1.08 Hz over the trial (IQR 0.53 to 2.45), 1.11 in fixati
42 **Result: partially reproduced.** Maintenance neurons are found in all three regions, each count far above its null (p =
45 **Result: not reproduced.** Among the 94 maintenance neurons, reading (a) finds 2 hippocampal and 1 entorhinal neurons t
48 **Result: not reproduced.** On all correct and all incorrect trials (a), the paired selection finds 48 and 12 hippocampa
51 **Result: partially reproduced.** Test neurons are found in all three regions above their nulls under every reading. The
55 **Result: not reproduced.** dPCs 2 to 4 explain 33.1% of the variance and the first 15 dPCs 82.1% under the main reading
56 ### fig4b-speed-lowest-in-maintenance  > Multidimensional speed in the 15-dPC space was highest during encoding and lowe
60 **Result: reproduced.** With the edge-corrected rates, speed in the 15-dPC space is lower in maintenance than in encodin
61 ### fig4c-distance-largest-in-maintenance  > The pairwise distance between set-size trajectories was larger during maint
64 **Result: par
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python $TMPDIR/show.py reproduce_boran_2022.ipynb 4 16 30 33 36 42 55 60 68 74 | grep -v "^===="
```

```
The checks: 18 files hold 16 distinct sessions of 13 participants (two pairs of files repeat a
session, below). Each trial row lasts 4.6 s, from fixation onset to test array offset, and its
epochs have the described durations. Spikes are stored only inside the trial rows, so nothing
between trials can be read. The units count 809 in total, as the paper says. Every session holds
fewer than or exactly 192 trials, and the response timestamps are not response times from test
onset (below).

### Problems in the data
## Claims

Regions. The paper does not say how a neuron's region is assigned (claim `neurons-recorded`).
Reading (a) takes the atlas label of the deepest contact of the neuron's shaft (the contact nearest
the microwire tips, which protrude 4 mm beyond it; paper 2.3): Hipp, Amyg, and PhG (the
parahippocampal gyrus, which holds the entorhinal area) map to the three regions. Reading (b)
takes the shaft name (Table 1 legend: AH and PH hippocampus, EC entorhinal cortex, A amygdala).
**Result: partially reproduced.** The count of correct trials is 2678, as printed. Response time rises with
set size and the ANOVA is significant (p = 0.0002 under all seeds); with per-session median times
(reading b) F(3, 45) = 48.47, equal to the paper's, and with means (a) 61.36. The slope is out of
tolerance under all three readings: 75.8 ms/item (i and iii, means), 68.8 (medians) and 76.2 pooled
(ii), against 118 plus or minus 11.8. A variant that is not among the criterion's readings, the
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2022; cat > $TMPDIR/md.py <<'PYEOF'
import json, uuid
P='reproduce_boran_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def src(i): return ''.join(C[i]['source'])
def find(prefix):
    r=[i for i,c in enumerate(C) if ''.join(c['source']).startswith(prefix)]
    assert len(r)==1,(prefix,r); return r[0]
def after_code(prefix):
    i=find(prefix)
    return i
# alignment conclusion: insert markdown after the alignment code cell
i=find('# 10 ms modulation around memory array onset')
C.insert(i+1, dict(cell_type='markdown',id=uuid.uuid4().hex[:8],metadata={},source='''Units are modulated after the memory array: the unsigned modulation stays above 3 SD of its
baseline from 360 ms after memory array onset, a latency usual for the MTL, so the trial rows are
aligned with the spikes they hold to within the resolution of this check. The summed population rate
shows no evoked rise (within -4 to +2% from 0.75 to 1.5 s), so the responses are mixed in sign. The
circular label shifts show no offset at which set size becomes visible: the true labels give 26 to 43
units per period, inside or below the 5th to 95th percentile of the shifted labels (26 to 51), and in
encoding fewer than 98% of the shifts. This rules out a whole-session shift of the labels; it cannot
rule out a reordering of the labels that is not a shift, which only the original files could settle.
'''.splitlines(keepends=True)))
# regions markdown
i=find('## Claims\n\nRegions.')
setsrc(i, src(i).rstrip('\n')+'''
Two variants the verifier asked for are printed and not adopted: (c) by name, with participant 8's
amygdala-named units counted as hippocampus, and (d) by name, with the deepest contact's atlas label
winning where it is hippocampus or amygdala. The table below shows why (c) is not a rule: participants
1 and 3 have amygdala-named shafts whose deepest contact is also labelled hippocampus (3 and 46 units),
at coordinates like participant 8's, and nothing in the paper or the files singles out participant 8.
''')
i=find('**Result: partially reproduced.** The count of correct trials is 2678')
setsrc(i,'''**Result: partially reproduced.** The count of correct trials is 2678, as printed. Response time rises with
set size and the ANOVA is significant (p = 0.0002 under all seeds); with per-session median times
(reading b) F(3, 45) = 48.47, equal to the paper's, and with means (a) 61.36. The slope is out of
tolerance under all three readings: 75.8 ms/item (i and iii, means), 68.8 (medians) and 76.2 pooled
(ii), against 118 plus or minus 11.8. Two variants that are not among the criterion's readings land
near 118: the least-squares slope on the set-size step (1, 2, 3, 4) gives 118.1 ms with medians and
129.9 with means, and (RT6 minus RT1) / 3 gives 116.8 and 124.9. The claims file's readings are
asked about (questions/boran-2022.yaml). The stored response timestamps precede the test array onset
in 45.6% of trials, so the absolute times are not response times from test onset; the slopes and the
ANOVA do not depend on a constant offset per session.
''')
i=find('**Result: partially reproduced.** The files hold 809 neurons')
setsrc(i,'''**Result: partially reproduced.** The files hold 809 neurons, 50.6 plus or minus 25.4 per session
(range 11 to 96), all as printed. The regional split matches under neither reading: by the atlas
label of the shaft's deepest contact (a) hippocampus 362, entorhinal 168, amygdala 146 (equal to the
paper) and 133 neurons on shafts whose deepest contact has no MTL label; by shaft name (b) 364, 217
and 226. Hippocampus is outside 454 plus or minus 45.4 under both, and amygdala under (b). Variant
(c) gives 439, 217 and 151, all within tolerance, but treats participant 8 unlike participants 1 and 3
(see the regions table) and is not adopted; variant (d), one rule for all, gives 493, 168 and 146,
with entorhinal outside.
''')
i=find('**Result: not reproduced.** Within trials (reading ii')
setsrc(i, src(i).rstrip('\n')+''' Reading (a)
divides by the spread of single spikes around their mean, which the claims file defines but which is
not the noise of the recording that the paper names; that half of the claim is asked about
(questions/boran-2022.yaml). The outcome is decided by the ISI SD alone, which is outside tolerance.
''')
i=find('**Result: partially reproduced.** Maintenance neurons are found')
setsrc(i, src(i).rstrip('\n')+''' The region
variants give, paired, (c) 53, 27 and 14 and (d) 59, 20 and 15; (d) has all three counts within
tolerance, but it is not a reading of the claims file and fails the entorhinal count of
neurons-recorded, whose reading the per-region claims use, so it does not change the outcome.
''')
i=find('**Result: partially reproduced.** Test neurons are found')
setsrc(i, src(i).rstrip('\n')+''' The region
variants do not bring the counts within tolerance: under (b) paired, (c) gives 22, 20 and 2 and (d)
22, 12 and 10.
''')
i=find('**Result: not reproduced.** dPCs 2 to 4 explain')
setsrc(i, src(i).rstrip('\n')+''' In this fit
the components are ordered by variance and the first four are time components, so the test of dPCs 2
to 4 that the claims file names tests time components here; the test of the set-size components is
the one that bears on set size, and it is not significant either.
''')
i=find('**Result: reproduced.** With the edge-corrected rates, speed')
setsrc(i,'''**Result: reproduced.** Maintenance speed is lower than encoding and test speed in every combination
run, p = 0.001 (the minimum for 1000 permutations), including the edge-free time points (at least 3
kernel SD from the trial edges), where the edge treatment cannot matter. Whether encoding is the
highest depends on the reading. With edge-corrected rates over the whole trial, encoding is highest
(neurons: 18.2 against 15.7 in test; trials: 49.8 against 45.6; 77% and 85% of runs). With truncated
rates, fixation is highest (35.3). On the edge-free time points, with neurons subsampled and the 167
ms kernel (fig4a reading b), encoding is highest under both edge treatments (22.8 against 21.0 in
test, p = 0.031, corrected; 22.5 against 20.3, p = 0.002, truncated); with the 200 ms kernel, test
is slightly higher (18.5 against 18.2), and with trials subsampled, test is higher or equal (51.9
against 49.8; 60.0 against 59.9). So the claim holds under one reading on edge-free time points
(neurons, 167 ms kernel), and over the whole trial only with the edge correction. The seed checks
were run for the 200 ms kernel (all p = 0.001; encoding and test within 0.4 of each other on the
edge-free points).
''')
i=find('**Result: partially reproduced.** The distance between set-size trajectories')
setsrc(i,'''**Result: reproduced.** On the edge-free time points (at least 3 kernel SD from the trial edges), where
the treatment of the edges cannot matter, with neurons subsampled and the 200 ms kernel, maintenance
distance is larger than encoding distance (5.39 against 5.00, p = 0.001) and the largest of the four
periods (fixation 5.26, p = 0.003; test 5.05), with edge-corrected and with truncated rates alike
(5.40 against 5.32, p = 0.008). Over the whole trial the result depends on the edge treatment:
edge-corrected rates make fixation the largest (5.78), truncated rates maintenance (5.40). Maintenance
is larger than encoding under every reading and seed (p 0.001 to 0.003). The largest-period part is
fragile: maintenance is the largest in under half of the runs (47%); on the edge-free points with
the claim's seed plus 3000 fixation is larger (5.46 against 5.34), and with trials subsampled fixation
is larger under every kernel (29.01 against 27.94 at 200 ms). With the 167 ms kernel on edge-free
points maintenance is the largest with corrected rates (5.62 against 5.53) and equal to fixation with
truncated rates (5.57). As fig4a shows, set size carries no more variance than shuffled labels, so
these distances reflect trial-to-trial noise more than set size.
''')
i=find('**Result: not reproduced.** Workload is not decoded')
setsrc(i,'''**Result: not reproduced.** Workload is not decoded during maintenance: the main combination gives a
median accuracy of 44.2% (IQR 41.7 to 47.5), against a null median of 50.0% (p = 0.85; against a
null of medians over 20 runs, 5th to 95th percentile 43.3 to 55.5%, p = 0.94), and the other
combinations of window, trial count and features give 44.2 to 49.2%, with no window inside the
maintenance period above 51.2%. Leaving out each participant gives an IQR of 44.2 to 45.0%, and
single sessions give 44.6 to 55.4%. Reading (d) run as the paper's trial counts suggest, each
session's own correct trials unbalanced with 20 folds (145 to 169 training trials), gives 44.6 to
57.9% per session (median 49.1%), each below its majority-class rate but one, and no session has p
< .05. The seeds give 44.2 to 45.0%.
''')
i=find('**Result: reproduced.** No group decodes correct against incorrect')
setsrc(i, src(i).rstrip('\n')+''' The null of
medians over 20 runs has a 95th percentile of 57.8%, so this decoder would not have detected the
paper's 55% either: the absence of decoding here is weak evidence.
''')
# summary
i=find('## Summary')
s=src(i)
s=s.replace('| fig4b-speed-lowest-in-maintenance | reproduced (rests on the edge-correction assumption) |','| fig4b-speed-lowest-in-maintenance | reproduced (rests on the edge treatment and the 167 ms kernel; see notes) |')
s=s.replace('| fig4c-distance-largest-in-maintenance | partially reproduced (rests on the edge-correction assumption) |','| fig4c-distance-largest-in-maintenance | reproduced (on edge-free time points; seed sensitive) |')
s=s.replace('''kernel mass inside the trial (an assumption; truncated rates are shown).''','''kernel mass inside the trial (an assumption; truncated rates are shown, and speed and distance are
also measured on time points at least 3 kernel SD from the trial edges, where the edge treatment
cannot matter).''')
s=s.replace('''the decoder is at chance, and dPCA set-size variance equals that of shuffled labels.''','''the decoder is at chance, and dPCA set-size variance equals that of shuffled labels. Units respond to
the memory array from 360 ms after its onset and no circular shift of the labels reveals set size, so
the trial rows are aligned with the spikes; a reordering of the labels that is not a shift could not
be ruled out.''')
setsrc(i,s)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
print('ok')
PYEOF
python $TMPDIR/md.py; grep -c "fig4c-distance-largest-in-maintenance | reproduced" reproduce_boran_2022.ipynb
```

```
ok
1
```

**Agent calls Bash**

```bash
cd entries/boran-2022; python - <<'EOF'
import json
P='reproduce_boran_2022.ipynb'
nb=json.load(open(P))
n=0
for c in nb['cells']:
    s=''.join(c['source'])
    if 'encoding fewer than 98% of the shifts' in s:
        s=s.replace('units per period, inside or below the 5th to 95th percentile of the shifted labels (26 to 51), and in\nencoding fewer than 98% of the shifts.','units per period, inside or below the 5th to 95th percentile of the shifted labels (26 to 51); in\nencoding 98% of the shifts give as many units or more.')
        c['source']=s.splitlines(keepends=True); n+=1
print(n)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
EOF
grep -c "98% of the shifts give" reproduce_boran_2022.ipynb; date -u
```

```
1
1
Sat Dec 12 06:33:27 UTC 2026
```

**Agent calls Bash**

```bash
cd  timeout 7000 python tools/entry.py all entries/boran-2022 > $TMPDIR/run3.log 2>&1; echo exit $?; date -u; tail -5 $TMPDIR/run3.log
```

```
exit 0
Sat Dec 12 07:25:21 UTC 2026
Installed kernelspec registry-boran-2022 in executed/boran-2022/.venv/share/jupyter/kernels/registry-boran-2022
0 error(s)
pass  reproduce_boran_2022.ipynb  (3101 s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/boran-2022/reproduce_boran_2022.ipynb'))
txt='\n'.join(''.join(o.get('text','')) for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs'])
for k in ("edge corrected, edge-free (500 runs): median", "kernel SD 167 ms, edge corrected, edge-free (200 runs): median", "null of medians", "reading (d), per session", "variant (c), P8", "first 10 ms bin after memory","encoding     all trials", "least-squares slope", "total time so far"):
    for l in txt.splitlines():
        if k in l: print(l[:260])
EOF
sed -n 1,40p entries/boran-2022/README.md
```

```
(a) neurons, kernel SD 200 ms, edge corrected, edge-free (500 runs): median speed {'fixation': 11.8, 'encoding': 18.2, 'maintenance': 12.4, 'test': 18.5}; encoding highest in 49% of runs
(b) trials, kernel SD 200 ms, edge corrected, edge-free (500 runs): median speed {'fixation': 41.4, 'encoding': 49.8, 'maintenance': 40.0, 'test': 51.9}; encoding highest in 29% of runs
(a) neurons, kernel SD 200 ms, edge corrected, edge-free (500 runs): median distance {'fixation': 5.26, 'encoding': 5.0, 'maintenance': 5.39, 'test': 5.05}; maintenance largest in 47% of runs
(b) trials, kernel SD 200 ms, edge corrected, edge-free (500 runs): median distance {'fixation': 29.01, 'encoding': 26.32, 'maintenance': 27.94, 'test': 25.47}; maintenance largest in 31% of runs
(a) neurons, kernel SD 167 ms, edge corrected, edge-free (200 runs): median speed {'fixation': 13.8, 'encoding': 22.8, 'maintenance': 14.6, 'test': 21.0}; encoding highest in 60% of runs
(b) trials, kernel SD 167 ms, edge corrected, edge-free (200 runs): median speed {'fixation': 46.1, 'encoding': 59.9, 'maintenance': 46.1, 'test': 60.0}; encoding highest in 48% of runs
(a) neurons, kernel SD 167 ms, edge corrected, edge-free (200 runs): median distance {'fixation': 5.53, 'encoding': 5.24, 'maintenance': 5.62, 'test': 5.28}; maintenance largest in 38% of runs
(b) trials, kernel SD 167 ms, edge corrected, edge-free (200 runs): median distance {'fixation': 29.58, 'encoding': 26.8, 'maintenance': 28.61, 'test': 26.07}; maintenance largest in 36% of runs
null of medians (100 shuffles x 20 runs): median 50.0%, 5th to 95th 43.3 to 55.5%; p of the observed median 0.941
all, null of medians (100 shuffles x 20 runs): median 50.0%, 95th 57.8%, max 69.2%
reading (d), per session: median accuracy over sessions 49.1% (range 44.6 to 57.9); sessions with p < .05: 0 of 16
variant (c), P8 A as Hipp   : Hipp 439, Ent 217, Amg 151, unassigned 2
   first 10 ms bin after memory array onset that starts 5 bins in a row above 3 SD: 360 ms
enco
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 595,625p tools/entry.py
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
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls questions/boran* 2>/dev/null; cat questions/adams-2017.yaml | sed -n 1,8p; grep -n "^\(dataset\|paper\|questions\)" questions/*.yaml | head -5; grep -n "dataset:" claims/boran-2022.yaml | head -3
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
questions/adams-2017.yaml:4:dataset: physionet:tappy
questions/adams-2017.yaml:5:paper: doi:10.1371/journal.pone.0188226
questions/adams-2017.yaml:6:questions:
questions/allen-2026.yaml:4:dataset: DRYAD:rjdfn2zqz
questions/allen-2026.yaml:5:paper: doi:10.1038/s42003-025-09506-6
62:dataset:
```

**Agent calls Bash**

```bash
cd  head -12 claims/boran-2022.yaml; ls questions/*.yaml | head -3; tail -15 questions/zhu-2022.yaml
```

```
# Claims for Boran, Hilfiker, Stieglitz, Sarnthein & Klaver (2022), NeuroImage 254, 119123, on
# dandiset 000575.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record (paper/10.1016-j.neuroimage.2022.119123.txt, extracted from the
# publisher PDF), with its Methods, Results, figure legends and Table 1. The paper has no
# supplement and cites none. Figures 2c, 2d, 3b and 4d were read from the PDF for the per-region
# counts and accuracies that the text does not print.
#
# Code read: the paper's Data and code availability names one repository,
# https://gin.g-node.org/USZ_NCH/Human_MTL_units_visual_WM. GIN did not answer from this run;
questions/adams-2017.yaml
questions/allen-2026.yaml
questions/alvarez-estevez-2022.yaml
    lingua.mtsu.edu/chinese-computing. The paper gives only the site's address, and the site has no
    word frequency list; its Modern Chinese frequency list counts single characters, and its only
    counts of two-character words are the bigram counts of two sub-corpora (news and general
    fiction). Should the criterion name the site's bigram counts, and say which sub-corpus and which
    total the frequencies per million divide by, or leave these open?
[... 10 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "questions/boran-2022.yaml",
 "content": "# Questions from attempt boran-2022-02 (author revision after verifier round 1, 2026-12-12) about\n# the claims file claims/boran-2022.yaml. Each is asked under docs/protocol.md, \"Hand over for\n# verification\", on a point the verifier reported. The attempt applied the criteria as written.\ndataset: \"000575\"\npaper: doi:10.1016/j.neuroimage.2022.119123\nquestions:\n- claim: behavior-rt-set-size\n  asked: 2026-12-12\n  question: The criterion's three readings of \"118 ms/item\" all fit response time against the\n    number of squares (1, 2, 4, 6). Should it also list a fit against the set-size step (1, 2, 3, 4),\n    that is, the increase per condition? The verifier found that a line through the mean over\n    sessions of the per-session median response times (-116, -25, 105 and 234 ms) on the steps 1 to\n    4 has a slope of 590 / 5 = 118.0 ms, the paper's value to the millisecond.\n  passage: The mean response time (RT) for the correct trials (2678 trials) increased with set size\n    (Fig. 1 c, 118 ms/item, permuted repeated-measures ANOVA, F 3,45 = 48.47; p = .0002, 16\n    sessions). (Results 3.1); Figure 1c, \"Median response time (relative to onset of the test\n    array) as a function of workload\", plots the four set sizes at equal spacing.\n  why: Under the three listed readings the slope is 68.8 to 76.2 ms/item, outside 106.2 to 129.8,\n    so the claim is partially reproduced although the trial count (2678) and F (48.47 with\n    medians) are exact. A fit on the set-size step gives 118.1 ms with per-session medians (129.9\n    with means), which would make the claim reproduced. The same medians give the paper's F, and\n    Figure 1c plots medians at equal spacing.\n- claim: spike-sorting-quality\n  asked: 2026-12-12\n  question: Reading (a) of the SNR divides the peak of the mean waveform by the standard deviation of\n    the single-spike waveforms around their mean. The paper names \"the standard deviation of the\n    noise\", which in the usual definition is the noise of the recording (for example the SD of the\n    band-passed signal, or the threshold estimate of the sorter), not the spread of the detected\n    spikes. Is reading (a) a reading of the paper's quantity, or should the SNR be left untestable\n    when the files hold no noise level (reading b)?\n  passage: For the mean waveforms, we computed the waveform peak signal-to-noise ratio (SNR\n    waveform peak) as the ratio of the peak amplitude to the standard deviation of the noise. SNR\n    waveform peak over all neurons was 3.81 +/- 0.82. (Results 3.2)\n  why: Reading (a) gives 5.93 +/- 2.31 against 3.81 +/- 0.82. If (a) is not the paper's quantity,\n    the SNR half of the claim is untestable on these files (they hold spikes only inside trials\n    and no noise level), not refuted. The outcome does not change here, as the ISI SD (1.77 against\n    1.54 +/- 0.154) already fails the criterion, but the record's reason would.\n"
}
```

```
File created successfully at: questions/boran-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -h "^dataset:" questions/*.yaml | sort | uniq -c | sort -rn | head -8
```

```
1 dataset: zenodo:3924718
      1 dataset: physionet:tappy
      1 dataset: physionet:culm
      1 dataset: dandi:000296
      1 dataset: crcns:pvc-9
      1 dataset: crcns:pvc-12
      1 dataset: crcns:pag-1
      1 dataset: crcns:ofc-3
```

**Agent calls Bash**

```bash
cd  grep -h "^dataset:" questions/*.yaml | grep -c '"0'; sed -i 's/^dataset: "000575"$/dataset: dandi:000575/' questions/boran-2022.yaml; python -c "import yaml;print(yaml.safe_load(open('questions/boran-2022.yaml'))['dataset'])"; date -u
```

```
3
dandi:000575
Sat Dec 12 07:25:59 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/boran-2022-02.yaml'))
s=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
open('/tmp/claude-1001/rt.yaml','w').write(s)
EOF
diff <(sed 's/  */ /g' attempts/boran-2022-02.yaml) <(sed 's/  */ /g' $TMPDIR/rt.yaml) | head -20
```

```
5c5
<  id: "000575"
---
>  id: '000575'
28c28,34
<  measured: [97.8, 97.9, 84.3, 72.6, 88.2, 89.78]
---
>  measured:
>  - 97.8
>  - 97.9
>  - 84.3
>  - 72.6
>  - 88.2
>  - 89.78
30,32c36,38
<  1, 2, 4 and 6 and 88.2% overall; reading (b), the mean of session percentages, gives 97.7, 97.9,
<  84.4, 72.5 and 88.1%. The repeated-measures F(3, 45) is 89.78 against the paper's 89.79, with
<  permutation p = 0.0002 (4999 within-session shuffles) under all five seeds.
---
>  1, 2, 4 and 6 and 88.2% overall; reading (b), the mean of session percentages, gives 97.7, 97.9, 84.4,
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'PYEOF'
import re, textwrap, yaml
P='attempts/boran-2022-02.yaml'
T=open(P).read()
def wrap(key, text, ind=2):
    assert ': ' not in text and ' #' not in text, (key, text[:60])
    first=' '*ind+key+': '
    lines=textwrap.wrap(text, width=100-ind-2, break_long_words=False, break_on_hyphens=False)
    out=first+lines[0]
    # rewrap using full width for continuation
    words=text.split(' ')
    res=[]; cur=first
    for w in words:
        if len(cur)+len(w)+(0 if cur.endswith(' ') else 1)>100 and cur.strip()!=first.strip():
            res.append(cur.rstrip()); cur=' '*(ind+2)+w
        else:
            cur+=('' if cur.endswith(' ') else ' ')+w
    res.append(cur.rstrip())
    return '\n'.join(res)+'\n'
def block(claim):
    m=re.search(r'^- claim: '+re.escape(claim)+r'\n(?:  .*\n)*', T, re.M)
    return m
def set_field(claim, key, text, after=None):
    global T
    m=block(claim); b=m.group(0)
    fm=re.search(r'^  '+key+r':.*\n(?:    .*\n)*', b, re.M)
    new=wrap(key,text)
    if fm:
        b2=b[:fm.start()]+new+b[fm.end():]
    else:
        am=re.search(r'^  '+after+r':.*\n(?:    .*\n)*', b, re.M)
        b2=b[:am.end()]+new+b[am.end():]
    T=T[:m.start()]+b2+T[m.end():]
def set_line(claim, key, value, after):
    global T
    m=block(claim); b=m.group(0)
    fm=re.search(r'^  '+key+r':.*\n', b, re.M)
    line=f'  {key}: {value}\n'
    if fm: b2=b[:fm.start()]+line+b[fm.end():]
    else:
        am=re.search(r'^  '+after+r':.*\n', b, re.M); b2=b[:am.end()]+line+b[am.end():]
    T=T[:m.start()]+b2+T[m.end():]
def add_deviation(claim, text):
    global T
    m=block(claim); b=m.group(0)
    dm=re.search(r'^  deviations:\n(?:  - .*\n(?:    .*\n)*)*', b, re.M)
    item=wrap('X',text,ind=2).replace('  X: ','  - ',1)
    if dm: b2=b[:dm.end()]+item+b[dm.end():]
    else: b2=b+'  deviations:\n'+item
    T=T[:m.start()]+b2+T[m.end():]
exec(open('/tmp/claude-1001/recedits.py').read())
open(P,'w').write(T)
yaml.safe_load(open(P))
print('ok')
PYEOF
echo ready
```

```
ready
```

**Agent calls Bash**

```bash
cat > $TMPDIR/recedits.py <<'PYEOF'
set_field('behavior-rt-set-size','notes',"The data hold 2678 correct trials. Response time rises with set size and the ANOVA has p = 0.0002 under all seeds. Measured values are for reading (a), mean RT, slope (i). With median RT (b) F(3, 45) = 48.47, equal to the paper's value; with means 61.36. The slope is out of tolerance (106.2 to 129.8) under every reading the criterion lists, 75.8 ms/item for (i) and (iii) with means, 68.8 with medians, and 76.2 pooled over trials (ii). Two variants that are not readings of the criterion land near 118 ms, the least-squares slope on the set-size step (1, 2, 3, 4), 118.1 ms with per-session medians and 129.9 with means, and (RT6 minus RT1) / 3, 116.8 and 124.9 ms. Whether the criterion should list a fit on the set-size step is asked of a reader (questions/boran-2022.yaml); the outcome is tested on the claims file as it stands. The stored response timestamps precede the test array onset in 45.6% of trials, so absolute response times cannot be read; slopes and the within-session ANOVA do not depend on a constant offset per session. Per-session percentiles of the timestamps (finding-response-times) show spreads of 0.56 to 1.32 s between the 5th and 95th percentile; whether the offset is constant within a session cannot be told from the files.")
set_field('neurons-recorded','notes',"The files hold 809 neurons in 16 sessions, 50.6 plus or minus 25.4 per session (SD with n minus 1; 24.6 with n), range 11 to 96, all as printed. Neither reading of the regions gives the paper's split. By the atlas label of the deepest contact of the unit's shaft (a) the counts are hippocampus 362, entorhinal 168 and amygdala 146 (equal to the paper), with 133 units on shafts whose deepest contact has no MTL label (participants 5, 6, 7, 8 and 13). By shaft name (b) they are 364, 217 and 226, with 2 units on a shaft named PCL. Hippocampus is outside 454 plus or minus 45.4 under both. The measured values are reading (a). Two variants the verifier asked for are printed (cell regions and this claim's cell). Variant (c), by name with participant 8's amygdala-named units counted as hippocampus, gives 439, 217 and 151, all within tolerance; it is not adopted, because participants 1 and 3 have amygdala-named shafts whose deepest contact is also labelled rostral hippocampus (3 and 46 units, at coordinates like participant 8's), and nothing in the paper or the files singles out participant 8. Variant (d), one rule for all participants (by name, with the deepest contact's atlas label where it is hippocampus or amygdala), gives 493, 168 and 146, with entorhinal outside.")
set_field('spike-sorting-quality','notes',"Within trials (reading ii) the share of inter-spike intervals under 3 ms is 0.79 plus or minus 1.77% (the mean equal to the paper's, the SD outside 1.54 plus or minus 0.154); 62.5% of neurons are below 0.5%, so the majority holds. The SNR under reading (a), peak of the absolute mean waveform over the mean of `waveform_sd` across the 64 samples, is 5.93 plus or minus 2.31, against 3.81 plus or minus 0.82; with the SD of the first five samples as noise, 5.92 plus or minus 2.78. Reading (a) is the spread of the detected spikes around their mean, as the claims file defines it, not the noise of the recording the paper names; whether it reads the paper's quantity is asked of a reader (questions/boran-2022.yaml). If it does not, the SNR half is untestable here, as reading (b), a sorter noise level, is not in the files. Reading (i), the whole recording, cannot be run because the files hold spikes only inside trials. The outcome rests on the ISI SD alone, which is outside tolerance, so the criterion's partial outcome (ISI values hold) is not met either way.")
set_field('fig2c-maintenance-neurons','notes',"The paired test (a) selects 94 maintenance neurons (the paper's counts sum to 92), 91 to 94 over the five seeds. Each region's count is far above its null (p = 0.002 for every region, reading and seed but one at 0.004; null medians 4 to 8). The hippocampal count is lower than the paper's under every reading, 46 by atlas and 47 by name (paired), 45 and 43 (unpaired), against 55 plus or minus 5.5. By atlas the paired entorhinal and amygdala counts, 20 and 15, are within tolerance; by name they are 27 and 20. Measured values are the paired test with regions by atlas. The effect, maintenance neurons in all three regions in significant numbers, holds; the counts hold in part. Of the region variants asked for by the verifier (see neurons-recorded), (c) gives 53, 27 and 14 (paired) and (d) gives 59, 20 and 15 (paired; 56, 18 and 14 unpaired). Variant (d) paired puts all three counts within tolerance (its nulls were not run), but it is not a reading of the claims file, and the criterion of neurons-recorded, whose reading the per-region claims use, fails under it (entorhinal 168), so the outcome stays partial.")
set_field('fig3b-test-neurons','notes',"Under the Methods' reading (a), test above maintenance, the paired test finds 88 test neurons (by atlas 30, 30 and 18; the measured values), about twice the paper's 46; reading (c) gives 91. Under the Results' reading (b), test above both encoding and maintenance, the paired test finds 44 (paper 46), about half of the 94 maintenance neurons as the paper says, with hippocampus 20, entorhinal 20 and amygdala 4 by name (17, 12 and 10 by atlas), so that only some regional counts are within tolerance under either region reading. The region variants do not change this (under (b) paired, variant (c) 22, 20 and 2, variant (d) 22, 12 and 10). The unpaired (b) gives 35. Every region's count is above its null (p 0.002 to 0.018 with the claim's seed); the amygdala by name under (b) has p 0.01 to 0.09 over the other seeds (99 repetitions each), so its significance depends on the seed.")
set_field('fig4a-dpca-separates-set-sizes','notes',"Under the main reading (200 ms kernel SD, edge corrected, no lambda; the cross-validated lambda, 0.0025, gives the same) dPCs 2 to 4 explain 33.1% and the first 15 dPCs 82.1%, both within tolerance; the other kernel and edge readings give 30.9 to 32.8% and 78.4 to 88.8%. But in this fit the first four components, ordered by variance, are time components, so the claims file's test of dPCs 2 to 4 tests time components here (null median 32.9%, p = 0.278); the test that bears on set size is that of the set-size components, 20.1% observed against a null median of 20.0% with shuffled labels, p = 0.408 (0.26 to 0.44 over seeds). The distances between set sizes in the set-size dPCs are as large during fixation (8.9 to 14.3), before the array appears, as during maintenance (10.1 to 13.4), so the trajectories do not separate the set sizes beyond noise. The null was run for the main reading only.")
set_field('fig4b-speed-lowest-in-maintenance','notes',"Maintenance speed in the 15-dPC space is lower than encoding and test speed in every combination run, p = 0.001 (the minimum for 1000 permutations), paired and unpaired, under all five seeds of the 200 ms readings, and on the edge-free time points (at least 3 kernel SD from the trial edges), where the treatment of the edges cannot matter. Whether encoding is the highest period depends on the reading. Over the whole trial with edge-corrected rates it is (neurons 18.2 against 15.7 in test, trials 49.8 against 45.6; 77% and 85% of runs); with truncated rates fixation is highest (35.3), from the missing spikes before the trial start. On the edge-free points with neurons subsampled and the 167 ms kernel (fig4a reading b) encoding is highest with corrected (22.8 against 21.0 in test, p = 0.031) and with truncated rates (22.5 against 20.3, p = 0.002); with the 200 ms kernel test is slightly higher (18.5 against 18.2), and with trials subsampled test is higher or equal (51.9 against 49.8 at 200 ms; 60.0 against 59.9 at 167 ms). The claim holds under one reading on the edge-free points (neurons, 167 ms kernel), and over the whole trial only with the edge correction. The 167 ms combinations use 200 runs and were not repeated over seeds; on the edge-free points with the 200 ms kernel, encoding and test are within 0.2 of each other under all five seeds.")
add_deviation('fig4b-speed-lowest-in-maintenance',"Speed and distance are also averaged over edge-free time points only, at least 3 kernel SD from the trial edges (0.6 s for the 200 ms kernel, 0.5 s for 167 ms), so that fixation is read from 0.6 or 0.5 to 0.9 s and test from 2.6 to 4.0 or 4.1 s. This is an assumption forced by the files, which hold no spikes outside trials (verifier round 1, problem 5); it does not depend on how the kernel is treated at the edges.")
set_line('fig4c-distance-largest-in-maintenance','outcome','reproduced','claim')
set_line('fig4c-distance-largest-in-maintenance','seed_sensitive','true','assumed')
set_field('fig4c-distance-largest-in-maintenance','notes',"On the edge-free time points (at least 3 kernel SD from the trial edges), where the treatment of the edges cannot matter, with neurons subsampled (a) and the 200 ms kernel, maintenance distance exceeds encoding distance (5.39 against 5.00, p = 0.001) and is the largest of the four periods (fixation 5.26, maintenance above it with p = 0.003; test 5.05), with edge-corrected and with truncated rates alike (5.40 against 5.32, p = 0.008). This is the outcome under the claim's seed. It is seed sensitive, as with the seed plus 3000 fixation is larger on the edge-free points (5.46 against 5.34; the other seeds 5.35 against 5.33, 5.43 against 5.41, 5.52 against 5.43), and maintenance is the largest in only 47% of runs. Over the whole trial the result depends on the edge treatment, with fixation largest under edge-corrected rates (5.78; maintenance largest in 21% of runs) and maintenance under truncated rates (5.40 against 5.0, 5.02 and 4.96). With trials subsampled (b) fixation is larger under every kernel and span (29.01 against 27.94 at 200 ms, edge-free). With the 167 ms kernel on edge-free points maintenance is the largest with corrected rates (5.62 against 5.53) and equal to fixation with truncated rates (5.57). Maintenance exceeds encoding under every reading and seed (p 0.001 to 0.003). As set size carries no more variance than shuffled labels (fig4a), these distances mostly reflect trial-to-trial noise.")
add_deviation('fig4c-distance-largest-in-maintenance',"Edge-free time points as in fig4b-speed-lowest-in-maintenance (assumption); the outcome is read on them, as they do not depend on the edge treatment that decides the whole-trial result.")
set_field('fig4d-decode-workload-all','notes',"The main combination (window centred 1.2 s after memory onset, 60 trials per label in every session, z-scored counts) gives a median accuracy of 44.2% (IQR 41.7 to 47.5) against a null median of 50.0% (95th percentile 59.2%), p = 0.85; against a null of the same statistic, the median over 20 runs under each of 100 label shuffles (5th to 95th percentile 43.3 to 55.5%), p = 0.94. The other combinations give 44.2 to 49.2% at 1.2 and 1.3 s, and no window centred in the maintenance period exceeds 51.2%. Leaving out each participant gives an IQR of 44.2 to 45.0%; single sessions 44.6 to 55.4%; seeds 44.2 to 45.0%. Reading (d) as the paper's trial counts suggest, each session's own correct trials, unbalanced, in 20 stratified folds (145 to 169 training trials, 95% of each session's), decoded per session, gives 44.6 to 57.9% (median 49.1%), below the majority-class rate in 15 of 16 sessions, and no session has p < .05 against 25 shuffles.")
T=T.replace("""  - The paper's 145 to 169 training trials equal 95% of the sessions' 153 to 178 correct trials,
    which points to reading (d); both are run and both give chance accuracy.
""","""  - The variant labelled (d) own in the table resamples each session's trials to 60 per label (3 per
    split), so it is not the session's own trial count. The paper's 145 to 169 training trials equal
    95% of the sessions' 153 to 178 correct trials, which points to all correct trials, unbalanced,
    with 20 folds; as a pseudo-population cannot combine sessions with different trial counts, that
    reading is run per session (`mtlwm.decode_session`, 5 runs and 25 shuffles per session).
""")
set_field('decode-performance-not-significant','notes',"No group decodes correct against incorrect trials; all 46.2% (p = 0.665), hippocampus 46.2% (p = 0.673), entorhinal 50.0% (p = 0.555), amygdala 46.2% (p = 0.707), none below the corrected .0125. Regions by name. The seeds give 46.2 to 48.1% for all neurons. The null of medians over 20 runs under each of 100 shuffles has a 95th percentile of 57.8%, so this decoder would not have detected the paper's 55% either; the absence of decoding is weak evidence, and the decoder finds nothing in any comparison in this dataset (fig4d).")
PYEOF
cd  cp attempts/boran-2022-02.yaml $TMPDIR/att_backup.yaml; python $TMPDIR/rec.py
```

```
ok
```

**Agent calls Bash**

```bash
cd  diff $TMPDIR/att_backup.yaml attempts/boran-2022-02.yaml | head -80; grep -n "seed_sensitive\|outcome: reproduced" attempts/boran-2022-02.yaml
```

```
64,71c64,75
<     (b) F(3, 45) = 48.47, equal to the paper's value; with means 61.36. The slope is out of tolerance
<     (106.2 to 129.8) under every reading the criterion lists, 75.8 ms/item for (i) and (iii) with
<     means, 68.8 with medians, and 76.2 pooled over trials (ii). A variant that is not one of the
<     criterion's readings, the increase per set-size step ((RT6 minus RT1) / 3), gives 124.9 ms (means)
<     and 116.8 ms (medians), both within tolerance; the paper's "ms/item" may be per step of set size,
<     which is asked of the authors (findings). The stored response timestamps precede the test array
<     onset in 45.6% of trials, so absolute response times cannot be read; slopes and the
<     within-session ANOVA do not depend on a constant offset per session.
---
>     (b) F(3, 45) = 48.47, equal to the paper's value; with means 61.36. The slope is out of
>     tolerance (106.2 to 129.8) under every reading the criterion lists, 75.8 ms/item for (i) and
>     (iii) with means, 68.8 with medians, and 76.2 pooled over trials (ii). Two variants that are not
>     readings of the criterion land near 118 ms, the least-squares slope on the set-size step (1, 2,
>     3, 4), 118.1 ms with per-session medians and 129.9 with means, and (RT6 minus RT1) / 3, 116.8
>     and 124.9 ms. Whether the criterion should list a fit on the set-size step is asked of a reader
>     (questions/boran-2022.yaml); the outcome is tested on the claims file as it stands. The stored
>     response timestamps precede the test array onset in 45.6% of trials, so absolute response times
>     cannot be read; slopes and the within-session ANOVA do not depend on a constant offset per
>     session. Per-session percentiles of the timestamps (finding-response-times) show spreads of 0.56
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
P='attempts/boran-2022-02.yaml'
T=open(P).read()
old="""    does not change this. Whether the set-size labels are misaligned with the spike trains, or the paper's
    effect is absent, could not be settled from the files; the behaviour fits the labels exactly."""
assert old in T
T=T.replace(old,"""    does not change this, nor does any circular shift of the labels by 1 to 173 trials (cell
    alignment); units are modulated from 360 ms after the memory array onset, so the trial rows are
    aligned with their spikes. Whether the set-size labels are reordered against the spike trains in
    some way that is not a shift, or the paper's effect is absent, could not be settled from the
    files; the behaviour fits the labels exactly.""")
old="""    against the number of squares is 69 to 76 ms here, the increase per step 117 to 125 ms; the ANOVA"""
assert old in T
T=T.replace(old,"""    against the number of squares is 69 to 76 ms here, the increase per step 117 to 130 ms (118.1 ms
    as the least-squares slope of per-session medians on the step); the ANOVA""")
open(P,'w').write(T)
import yaml; yaml.safe_load(open(P)); print('ok')
EOF
grep -n "no-set-size" -B3 attempts/boran-2022-02.yaml | head; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
AssertionError
363-    not change this. Whether the set-size labels are misaligned with the spike trains, or the paper's
364-    effect is absent, could not be settled from the files; the behaviour fits the labels exactly.
365-  notebook: reproduce_boran_2022.ipynb
366:  output: finding-no-set-size-signal
Sat Dec 12 07:27:09 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
P='attempts/boran-2022-02.yaml'
T=open(P).read()
old="""    not change this. Whether the set-size labels are misaligned with the spike trains, or the paper's
    effect is absent, could not be settled from the files; the behaviour fits the labels exactly."""
assert old in T
T=T.replace(old,"""    not change this, nor does any circular shift of the labels by 1 to 173 trials (cell
    alignment); units are modulated from 360 ms after the memory array onset, so the trial rows are
    aligned with their spikes. Whether the set-size labels are reordered against the spike trains in
    some way that is not a shift, or the paper's effect is absent, could not be settled from the
    files; the behaviour fits the labels exactly.""")
i=T.index('against the number of squares is 69 to 76 ms here'); print(T[i-200:i+300])
open(P,'w').write(T)
EOF
```

```
tement: Question for the authors. Is the 118 ms/item of Results 3.1 the slope of response time
    against the number of squares, or the mean increase per step of set size (1, 2, 4, 6)? The slope
    against the number of squares is 69 to 76 ms here, the increase per step 117 to 125 ms; the ANOVA
    on per-session medians gives the paper's F = 48.47 exactly. The assumption here is the slope (the
    criterion's readings).
- kind: methods_unavailable
  statement: Question for the authors. How wa
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
P='attempts/boran-2022-02.yaml'
T=open(P).read()
old="""    against the number of squares is 69 to 76 ms here, the increase per step 117 to 125 ms; the ANOVA
    on per-session medians gives the paper's F = 48.47 exactly. The assumption here is the slope (the
    criterion's readings)."""
assert old in T
T=T.replace(old,"""    against the number of squares is 69 to 76 ms here, the increase per step 117 to 130 ms (118.1 ms
    as the least-squares slope of per-session medians on the step); the ANOVA on per-session medians
    gives the paper's F = 48.47 exactly. The outcome uses the slope (the criterion's readings); a
    reader is asked whether the claims file should list the step (questions/boran-2022.yaml).""")
open(P,'w').write(T)
import yaml; yaml.safe_load(open(P)); print('ok')
EOF
```

```
ok
```

**Agent calls Bash**

```bash
cd  grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "^verifications:" attempts/*.yaml | tail -1); awk '/^verifications:/,0' $f | head -30
```

```
attempts/adams-2017-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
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
      DMS is 52.4% but DLS is 60.5% and DMS vs VS gives p = 0.052. Cell 43 has 45 parkinsonian mice where the
      paper has 44, and cohorts 3 and 4 have a single control each for the per-cohort normalisation (does not
      affect a conclusion).
    response: No change of outcome. The notebook now prints the cohorts with one control and the result without
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ver.py <<'PYEOF'
import yaml
P='attempts/boran-2022-02.yaml'
R=[
("behavior-accuracy-by-set-size","reproduced","Cell 17, reading (a), 97.8 / 97.9 / 84.3 / 72.6 %, overall 88.2 %. The order holds, F(3,45) = 89.78 (paper 89.79) and p = .0002 at all 5 seeds.","No change."),
("behavior-capacity","reproduced","Cell 19, reading (a), median KP 3.23, range 2.25 to 5.00. Median KC (max) 3.00, range 2.11 to 4.50. Both ranges fall inside the reported ranges widened by 10 %.","No change."),
("table1-capacity-and-neurons","reproduced","Cell 21, all 13 neuron counts and all 13 Kmax values equal Table 1 exactly, including the per-session values.","No change."),
("behavior-rt-set-size","partially_reproduced","Cell 23, 2678 correct trials (exact). Median-RT ANOVA gives F = 48.47 (exact), p = .0002, and RT rises with set size. But the slope under readings (i) to (iii) is 68.8 to 76.2 ms/item, outside 106 to 130, so the full criterion fails. The paper's 118 ms/item fits a line of the mean-over-sessions median RTs on the set-size step (1, 2, 3, 4), not on the number of items, 590 / 5 = 118.0; the claims file lists no such reading, a claims-file misreading (problem 1).","No change of outcome, as the claims file decides it. The question is added to questions/boran-2022.yaml for a reader. The notebook now prints the least-squares slope on the set-size step as a variant (118.1 ms with medians, 129.9 with means), and the notes say the question is asked. The per-session percentiles of the response timestamps are printed in finding-response-times (problem C)."),
("neurons-recorded","partially_reproduced","Cell 25, 809 neurons, 50.6 +/- 25.4 per session, range 11 to 96, all within tolerance. Region counts are out under both readings, (a) Hipp 362 and Ent 168, (b) Hipp 364 and Amg 226. An untested mixed reading looks promising, by name but with participant 8's A-named units counted as hippocampus, giving 439 / 217 / 151, all within tolerance (problem 2).","No change of outcome. A new cell (regions) prints, per session, each shaft with units, its name, the atlas label and coordinates of its deepest contact and the unit count. The verifier's mixed reading is printed as variant (c) and gives 439, 217 and 151 as it said, but it is not adopted, as participants 1 and 3 also have amygdala-named shafts whose deepest contact is labelled rostral hippocampus (3 and 46 units) and nothing singles out participant 8. A rule for all participants, variant (d), gives 493, 168 and 146. The variants are also printed for fig2c and fig3b."),
("spike-sorting-quality","not_reproduced","Cell 27, ISI 0.79 +/- 1.77 %; the SD is outside 1.39 to 1.69. 62.5 % of neurons are below 0.5 %. SNR is 5.93 +/- 2.31 against 3.81 +/- 0.82. The ISI values only partial condition also fails because of the SD. SNR reading (a) divides by the spread of spikes around their mean, not by the noise SD the paper describes, so 5.93 is not the paper's quantity; the SNR half is effectively blocked (metadata_insufficient), not refuted (problem 4).","No change of outcome, which rests on the ISI SD. Reading (a) is the claims file's own definition, so whether it reads the paper is asked of a reader (questions/boran-2022.yaml); the notes and the conclusion now say that the SNR half is untestable on these files if it does not."),
("firing-rates-by-period","reproduced","Cell 29, under both trial readings all five medians are within tolerance (for example correct trials 1.08, 1.11, 1.09, 1.09, 1.03), and every quartile is within 10 %.","No change."),
("fig2c-maintenance-neurons","partially_reproduced","Cell 31, total 94 (paired) against the paper's 92, and every region's count has p = .002. Per-region counts are outside tolerance under every reading (by name 47/27/20; by atlas 46/20/15; unpaired by atlas 45/18/14).","No change of outcome. The region variants are printed; variant (d) paired gives 59, 20 and 15, within tolerance, but it is not a reading of the claims file and fails neurons-recorded, whose reading the per-region claims use; the notes say so."),
("fig2d-workload-modulated-maintenance-neurons","not_reproduced","Cell 33, Hipp+ 2, Ent+ 1, Hipp- 2 (paper 10/5/6). None is significant (p >= .26) under either reading or any seed.","No change."),
("maintenance-neurons-correct-vs-incorrect","not_reproduced","Cell 35, 48 against 12; the difference has p = .21 to .50 (the null median difference is 32). Subsampled reading 12.5 against 12. Both counts are out of tolerance.","No change."),
("fig3b-test-neurons","partially_reproduced","Cell 37, reading (b), paired, gives total 44 (within 41.4 to 50.6), significant in every region. Region counts are never all within tolerance (by name 20/20/4; by atlas 17/12/10). Reading (a), the Methods reading, gives 88.","No change; the region variants are printed and do not bring the counts within tolerance."),
("fig4a-dpca-separates-set-sizes","not_reproduced","Cells 39 and 40, 33.1 % and 82.1 % are within tolerance, but set-size variance is at chance (dPCs 2 to 4 p = .28; set-size components 20.1 % against a null median of 20.0 %, p = .41). In this fit dPCs 2 to 4 are time components (margins TTTTS...). The test on dPCs 2 to 4 tests time components; the set-size-components test is the meaningful one (problem 8).","No change of outcome. The conclusion and notes now say that the claims file's test of dPCs 2 to 4 tests time components in this fit and that the set-size-components test is the one that bears on set size."),
("fig4b-speed-lowest-in-maintenance","reproduced","Cell 42, readings (a) and (b) with edge correction, maintenance speed is below encoding and below test (p = .001). Encoding is highest by median (18.2 against 15.7). This depends on the edge correction (problem 5); under truncation fixation becomes the fastest period, and the 167 ms kernel reading was never run for fig4b/fig4c.","No change of outcome. Speed is now also measured on edge-free time points (at least 3 kernel SD from the trial edges), under both edge treatments, and the 167 ms kernel is run (new cell). Maintenance is the slowest against encoding and test in every combination (p = .001). Encoding is highest on the edge-free points with neurons and the 167 ms kernel under both edge treatments (22.8 against 21.0, p = .031; 22.5 against 20.3), not with the 200 ms kernel (18.2 against 18.5 in test) or with trials, so the claim holds under one reading without resting on the edge correction; the notes give every combination."),
("fig4c-distance-largest-in-maintenance","partially_reproduced","Cell 45, maintenance is larger than encoding (p <= .003 at all seeds). It is not the largest period, as fixation is 5.78 against 5.39 (maintenance largest in 21 % of runs). Only the uncorrected-edge variant meets the full criterion. Neither edge treatment is neutral at the 0 s and 4.6 s edges (problem 5).","Outcome changed to reproduced, assumed and seed sensitive. On the edge-free time points, where the edge treatment cannot matter, with neurons subsampled and the 200 ms kernel, maintenance distance is the largest of the four periods under both edge treatments (5.39 against fixation 5.26, p = .003; truncated 5.40 against 5.32, p = .008) and exceeds encoding (p = .001), under the claim's seed. The whole-trial edge-corrected result, where fixation is largest, comes from the edge correction, which the verifier found not neutral. With the seed plus 3000 fixation is larger on the edge-free points (5.46 against 5.34), and with trials subsampled fixation is larger, so the record sets seed_sensitive and states how fragile the largest-period part is."),
("fig4d-decode-workload-all","not_reproduced","Cells 47 and 48, median 44.2 %, p = .85. Every reading combination gives 44 to 49 %. Leave-one-participant-out IQR is 44.2 to 45.0 %. Chance (null median 50 %) matches the paper's chance level. Reading (d) still resamples to 60 trials per label, so it is not the session's own trial count; the paper probably used all correct trials, unbalanced (problem 6). The null of single runs is too wide for a median over runs (problem 7).","No change of outcome. The helper's description of the own mode is corrected. Reading (d) is now run as the paper's trial counts suggest, all of each session's correct trials, unbalanced, 20 folds (145 to 169 training trials), per session, giving 44.6 to 57.9% and no session with p < .05. A null of medians over 20 runs (100 shuffles) is added, 5th to 95th percentile 43.3 to 55.5%, p = .94."),
("fig4d-decode-workload-regions","not_reproduced","Cell 50, Hipp 48.3 %, Ent 45.4 %, Amg 46.7 % (by name), all p > .64; the atlas reading gives the same. Only the amygdala non-significance matches, so the partial condition (two of three regions) fails.","No change."),
("decode-performance-not-significant","reproduced","Cell 52, no group reaches p < .0125 (p = .56 to .71). Accuracies are 46 to 50 %. This decoder detects nothing anywhere (problem 7), so the absence result is weak evidence. Only 13 splits are used instead of 20 (problem 9).","No change of outcome. A null of medians over 20 runs is added for all neurons (95th percentile 57.8%), and the notes and conclusion now say that this decoder would not have detected the paper's 55% either, so the absence is weak evidence."),
]
d=yaml.safe_load(open(P))
claims=[o['claim'] for o in d['outcomes']]
assert [r[0] for r in R]==claims, (claims)
lines=["verifications:","- date: '2026-12-12'","  kind: agent","  by: Independent agent run by CatalystNeuro (verifier-1 role, separate context, did not write the notebook)"]
def w(key,text,ind):
    import textwrap
    first=' '*ind+key+': '
    out=textwrap.wrap(text,width=100,initial_indent=first,subsequent_indent=' '*(ind+2),break_long_words=False,break_on_hyphens=False)
    return out
lines+=w('reviewed',"The handover of the first run, the executed notebook with the conclusions and summary removed, the helper module and the claims file, with the paper under paper/ (transcripts/boran-2022/verifier-1-report.md).",2)
lines.append("  results:")
for c,o,reason,resp in R:
    lines.append(f"  - claim: {c}"); lines.append("    agrees: true"); lines.append(f"    outcome: {o}")
    for k,t in (("reason",reason),("response",resp)):
        q=t.replace('"','\\"')
        out=__import__('textwrap').wrap(q,width=100,initial_indent=f'    {k}: "',subsequent_indent='      ',break_long_words=False,break_on_hyphens=False)
        out[-1]+='"'
        lines+=out
T=open(P).read().rstrip('\n')+'\n'+'\n'.join(lines)+'\n'
open(P,'w').write(T)
d=yaml.safe_load(open(P)); print(len(d['verifications'][0]['results']))
print(d['verifications'][0]['results'][3]['reason'][:200])
PYEOF
python $TMPDIR/ver.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "the outcome differs" -A2 attempts/boran-2022-02.yaml; python - <<'EOF'
P='attempts/boran-2022-02.yaml'
T=open(P).read()
old="""  - Edge-corrected smoothing as in fig4a-dpca-separates-set-sizes (assumption); the outcome differs
    with truncated rates.
"""
assert old in T
T=T.replace(old,"""  - Edge-corrected and truncated smoothing as in fig4a-dpca-separates-set-sizes (assumption); over the
    whole trial the largest period differs between them, on the edge-free time points it does not.
""")
open(P,'w').write(T)
EOF
python - <<'EOF'
p='entries/boran-2022/README.md'; s=open(p).read()
s=s.replace("| Distance largest in maintenance (Figure 4c) | Partially reproduced |","| Distance largest in maintenance (Figure 4c) | Reproduced |")
s=s.replace("""waveform units; the response timestamps; repeated files; and the clock of spikes against the trial
events (units responding at the array onsets).""","""waveform units; the response timestamps; repeated files; the clock of spikes against the trial
events (units responding at the array onsets); and the alignment of the set-size labels with the
spikes (modulation latency at 10 ms resolution, and every circular shift of the labels).""")
open(p,'w').write(s)
p='entries/boran-2022/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 38","runtime_minutes: 52"); open(p,'w').write(s)
EOF
grep -n "Reproduced\|alignment" entries/boran-2022/README.md | head; grep runtime entries/boran-2022/entry.yaml; sed -n 40,80p entries/boran-2022/README.md
```

```
273:  - Edge-corrected smoothing as in fig4a-dpca-separates-set-sizes (assumption); the outcome differs
274-    with truncated rates.
275-  - Edge-free time points as in fig4b-speed-lowest-in-maintenance (assumption); the outcome is read
10:| Accuracy by set size (98, 99, 88, 73%) | Reproduced |
11:| Median capacity, Pashler 3.2 and Cowan 3 | Reproduced |
12:| Table 1: Kmax and neurons per participant | Reproduced |
16:| Firing rates by period | Reproduced |
22:| Speed lowest in maintenance (Figure 4b) | Reproduced |
23:| Distance largest in maintenance (Figure 4c) | Reproduced |
26:| Performance not decoded | Reproduced |
39:events (units responding at the array onsets); and the alignment of the set-size labels with the
  runtime_minutes: 52
spikes (modulation latency at 10 ms resolution, and every circular shift of the labels).

- `reproduce_boran_2022.ipynb`: the analysis. It takes about 38 minutes, most of it permutation
  nulls, dPCA refits and decoder runs.
- `mtlwm.py`: loading the files, the periods, regions, permutation t-tests, capacity, dPCA and the
  pseudo-population decoder. Other notebooks on this dandiset can import it.
```

**Agent calls Bash**

```bash
cd  sed -i 's/It takes about 38 minutes/It takes about 52 minutes/' entries/boran-2022/README.md; python tools/entry.py check entries/boran-2022 2>&1 | tail -15; date -u
```

```
0 error(s)
Sat Dec 12 07:28:10 UTC 2026
```

**Agent calls Bash**

```bash
cd  sed -n 1,24p tools/entry.py; grep -n "attempts/" tools/entry.py | head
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
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  timeout 6600 python tools/entry.py all entries/boran-2022 > $TMPDIR/run4.log 2>&1; echo exit $?; date -u; tail -4 $TMPDIR/run4.log
```

```
exit 0
Sat Dec 12 08:20:29 UTC 2026
Installed kernelspec registry-boran-2022 in executed/boran-2022/.venv/share/jupyter/kernels/registry-boran-2022
0 error(s)
pass  reproduce_boran_2022.ipynb  (3116 s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/boran-2022/reproduce_boran_2022.ipynb'))
txt='\n'.join(''.join(o.get('text','')) for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs'])
for k in ("200 ms, edge corrected, edge-free (500 runs): median distance","167 ms, edge corrected, edge-free (200 runs): median speed","p of the observed median","reading (d), per session","total time so far"):
    for l in txt.splitlines():
        if k in l: print(l[:220])
EOF
python tools/entry.py check entries/boran-2022 | tail -2; date -u
```

```
(a) neurons, kernel SD 200 ms, edge corrected, edge-free (500 runs): median distance {'fixation': 5.26, 'encoding': 5.0, 'maintenance': 5.39, 'test': 5.05}; maintenance largest in 47% of runs
(b) trials, kernel SD 200 ms, edge corrected, edge-free (500 runs): median distance {'fixation': 29.01, 'encoding': 26.32, 'maintenance': 27.94, 'test': 25.47}; maintenance largest in 31% of runs
(a) neurons, kernel SD 167 ms, edge corrected, edge-free (200 runs): median speed {'fixation': 13.8, 'encoding': 22.8, 'maintenance': 14.6, 'test': 21.0}; encoding highest in 60% of runs
(b) trials, kernel SD 167 ms, edge corrected, edge-free (200 runs): median speed {'fixation': 46.1, 'encoding': 59.9, 'maintenance': 46.1, 'test': 60.0}; encoding highest in 48% of runs
null of medians (100 shuffles x 20 runs): median 50.0%, 5th to 95th 43.3 to 55.5%; p of the observed median 0.941
reading (d), per session: median accuracy over sessions 49.1% (range 44.6 to 57.9); sessions with p < .05: 0 of 16
total time so far 51.8 min; peak memory 1.98 GB
0 error(s)
Sat Dec 12 08:20:41 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n -i "—\|\brather\b" attempts/boran-2022-02.yaml questions/boran-2022.yaml entries/boran-2022/README.md entries/boran-2022/mtlwm.py; grep -c -i "—\|\brather\b" entries/boran-2022/reproduce_boran_2022.ipynb
```

```
0
```

**Agent**

I answered every point in the round-1 report and changed one outcome: fig4c (distance largest in maintenance) goes from partially reproduced to reproduced, marked as resting on an assumption and as seed sensitive. The final `python tools/entry.py all entries/boran-2022` run passed in 52 minutes with 0 check errors. Its numbers match the conclusions, the summary, the README and `attempts/boran-2022-02.yaml`. Nothing was committed.

**Outcome change: fig4c-distance-largest-in-maintenance**
- The verifier said each way of handling the trial edges biased the result (problem 5). So I now also measure speed and distance only at time points at least 3 kernel SD from the trial edges, where the edge handling cannot matter.
- On those points, with neurons subsampled and the 200 ms kernel, maintenance is the largest period under both edge treatments (5.39 against fixation 5.26, p = 0.003; truncated 5.40 against 5.32). It also exceeds encoding, p = 0.001.
- It is fragile:
  - Maintenance is the largest in only 47% of runs.
  - With the claim's seed plus 3000, fixation is larger.
  - With trials subsampled, fixation is larger.
- The record says all of this.

**Outcomes kept, with what changed behind them**
- **fig4b (speed lowest in maintenance), still reproduced:** maintenance is slowest in every combination (p = 0.001). Encoding is highest on the edge-free points only with the 167 ms kernel, which I now also run (22.8 against 21.0, p = 0.031). So the result no longer depends on my edge correction alone.
- **Region assignment (problem 2):** I added a per-session table of shafts, their atlas labels and coordinates, and unit counts.
  - The verifier's mixed reading (participant 8's amygdala-named units counted as hippocampus) does give 439 / 217 / 151, all within tolerance.
  - I did not adopt it. Participants 1 and 3 have the same pattern (3 and 46 units), and nothing in the paper or files singles out participant 8.
  - A version of that rule applied to all participants gives 493 / 168 / 146, with entorhinal outside tolerance.
  - In fig2c that all-participant rule puts all three counts within tolerance. It fails neurons-recorded, whose region reading the per-region claims must use, so fig2c stays partial.
- **Trial alignment (problem 3):**
  - Units are modulated from 360 ms after the memory array, at 10 ms resolution.
  - No circular shift of the set-size labels (1 to 173 trials) makes set size visible.
  - This rules out a whole-session shift of the labels, but not some other reordering. The "no set-size signal" finding now says so.
- **Decoding (problems 6 and 7):**
  - I corrected the description of the "own" trial-count variant.
  - The paper's reading (all correct trials per session, unbalanced, 20 folds) gives 44.6 to 57.9%, with no session significant.
  - A properly matched null (medians over runs) gives p = 0.94 for workload.
  - The performance decoder's null has a 95th percentile of 57.8%, so the "not decoded" result is weak evidence. The notes say so.
- **Response-time slope:** I added the slope on the set-size step as a variant (118.1 ms with medians) and per-session percentiles of the response timestamps.

**Questions for a reader:** `questions/boran-2022.yaml` asks two:
- whether "118 ms/item" is a slope per set-size step (problem 1);
- whether the claims file's SNR reading (a) is the paper's "noise" (problem 4).

These two claims stay as tested, partially reproduced and not reproduced.

The record now has a round-1 `verifications` block: the verifier agreed with all 17 outcomes, and each entry has its reason and my response. I also updated the dPCA notes: in this fit dPCs 2 to 4 are time components (problem 8).

**Not done**
- I did not compare with the original files on G-Node GIN. GIN is not an archive the registry reads, and the claims file does not name those files as an input.
- I did not repeat the 167 ms kernel runs over the other seeds; they use 200 runs each. The 200 ms edge-free reading was checked over all five seeds.

## End of run

80 turns, 240 minutes, $7.91 at API prices, result: success.
