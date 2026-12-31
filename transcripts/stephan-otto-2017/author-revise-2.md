# stephan-otto-2017 · author-revise-2 · run 52887438186

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; cat transcripts/stephan-otto-2017/verifier-2-report.md; ls -la entries/stephan-otto-2017 entries/stephan-otto-2017/* transcripts/stephan-otto-2017 paper questions | head -120
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Thu Dec 31 02:52:13 UTC 2026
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
**Verifier report, round 2: doi:10.1371/journal.pone.0169551, ds000203 v00001**

Cell numbers are those of the round-2 notebook, counted from 0. I read the saved outputs. I did not download data or re-run anything.

## 1. Outcomes and assumptions

**I agree with all 30 stated outcomes** under the claims file's rule. The attempt record has 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. I found no place where the claims file misreads the paper. Leaving O1 and O5 open is faithful to the text.

| Outcome | Claims |
[... 217 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef676d7b-1ae7-423b-950b-468f96911777/tool-results/bt61thjxx.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef676d7b-1ae7-423b-950b-468f96911777/tool-results/bt61thjxx.txt"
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
cat entries/stephan-otto-2017/README.md entries/stephan-otto-2017/entry.yaml questions/stephan-otto-2017.yaml; ls registry; find . -path ./.git -prune -o -name '*stephan-otto*' -print; ls transcripts/stephan-otto-2017; nproc; free -g; df -h .
```

```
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
| table1-encoding-pictures-loc | Partially reproduced |
| table1-encoding-words-none | Reproduced |
| table1-encoding-words-over-pictures | Partially reproduced |
| table1-false-memory-none-over-ww | Reproduced |
[... 156 more lines not kept]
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
[... 1323 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/stephan-otto-2017; f=$(ls executed/stephan-otto-2017/*.ipynb); python3 - "$f" > $TMPDIR/nb.txt <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- out'); print(''.join(t))
E
wc $TMPDIR/nb.txt; echo $TMPDIR; git log --oneline | head
```

```
total 764
drwxr-xr-x 3 runner runner   4096 Dec 31 02:23 .
drwxr-xr-x 3 runner runner   4096 Dec 31 02:52 ..
-rw-r--r-- 1 runner runner    328 Dec 31 02:23 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 02:09 .venv
-rw-r--r-- 1 runner runner 760757 Dec 31 02:23 reproduce_stephan_otto_2017.ipynb
-rw-r--r-- 1 runner runner    182 Dec 31 02:23 result.json
  3094  29148 216425 /tmp/claude-1001/nb.txt
/tmp/claude-1001
bf83b245 Agent run on stephan-otto-2017: verifier-2 (success)
```

**Agent calls Bash**

```bash
f=executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb; python3 - "$f" > $TMPDIR/nb2.txt <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells'][:34]):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- out'); print(''.join(t)[:9000])
E
wc $TMPDIR/nb2.txt
```

```
1047 10824 83283 /tmp/claude-1001/nb2.txt
```

**Agent calls Bash**

```bash
f=executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb; python3 - "$f" > $TMPDIR/nb3.txt <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    if i<34: continue
    if i in (58,81,85,114,119,77,91,116,120,82,86) or c['cell_type']=='markdown':
        print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}")
        print(''.join(c['source']))
    if i in (58,81,85,114,119,130,133):
      for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- out'); print(''.join(t)[:6000])
E
wc $TMPDIR/nb3.txt
```

```
791  7106 45971 /tmp/claude-1001/nb3.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb2.txt",
 "allow_large": true
}
```

```
1	
2	##### 0 markdown 
3	# Reproducing Stephan-Otto et al. (2017) from OpenNeuro ds000203
4	
5	Paper. Stephan-Otto C, Siddi S, Senior C, Muñoz-Samons D, Ochoa S, Sánchez-Laforga AM, Brébion G
6	(2017). Visual imagery and false memory for pictures: a functional magnetic resonance imaging study
7	in healthy participants. PLoS ONE 12(1): e0169551.
8	[doi:10.1371/journal.pone.0169551](https://doi.org/10.1371/journal.pone.0169551). The claims file
9	was written from the full text, which is open access. This attempt used the same text.
10	
11	Dataset. [OpenNeuro ds000203](https://openneuro.org/datasets/ds000203/versions/00001), snapshot
12	00001 (doi:10.18112/openneuro.ds000203.v00001). It is the only published snapshot, so there was no
13	other to choose. It holds the questionnaire and recall scores, the events, and the fMRI of 26
14	participants for the encoding run (run-01) and the recall run (run-02). Files are listed with the
15	archive's anonymous API at the pinned snapshot and read into memory.
16	
17	Outside inputs. SPM8's EPI template and grey matter prior (GitHub `spm/spm8`), the SRI24 atlas
18	images and SRI24/TZO labels (GitHub `muschellij2/sri24`), and the AAL labels in MNI space (GIN,
19	`aal_for_SPM12`). `falsememory.py` gives commits and addresses.
20	
[... 1028 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb3.txt",
 "allow_large": true
}
```

```
1	
2	##### 34 markdown 
3	## Scores and response times
4	
5	##### 35 markdown 
6	### recall-scores
7	
8	> Of 45 presented pictures, participants correctly remembered 25.4 as pictures on average (sd 7.4),
9	> and of 45 presented words they falsely remembered 9.5 as pictures (sd 6.7).
10	
11	##### 37 markdown 
12	**Result: reproduced.** Participants remembered 25.38 of 45 pictures as pictures (sd 7.4) and 9.54
13	of 45 words as pictures (sd 6.7), as the paper says. In the 24 participants assumed to have usable
14	recall images the means are 25.08 and 9.50.
15	
16	##### 38 markdown 
17	### rt-false-memories-longer
18	
19	> Response times at recall were longer for false memories of pictures (1860 ms) than for correct
20	> memories of presented pictures (1576 ms).
[... 772 more lines not kept]
```

**Agent**

The round-2 report disagrees with no outcome, so this is mainly correcting text and adding outputs. First I'm checking the helper code and the outputs the disputed sentences rest on.

**Agent calls Bash**

```bash
cd entries/stephan-otto-2017; grep -n "^def\|^class\|    def " grouptests.py; grep -n "def outcomes" -A60 grouptests.py; grep -n "bilateral" -B3 -A12 grouptests.py | head -80; grep -n "EVENT_SHIFT\|DESIGNS" -B4 -A10 falsememory.py | head -150; grep -n "4 s\|263\|-3" *.py | head -60
```

```
124:class Study:
127:    def __init__(self, participants, runs, templates):
131:    def sample(self, run, excluded="assumed"):
134:    def groups(self, subjects, kind):
142:    def covariates(self, subjects, kind, auditory):
154:    def contrast_image(self, subject, run, space, design, weights, by_trials=False):
171:    def test(self, run, contrast, kind=None, design="impulse", space="SRI24", variance="unequal",
196:    def spheres(self, claim, design="impulse", space="SRI24", auditory="sum", radius=8.0):
226:    def similarity(self, run, weights, design="3.5 s", space="SRI24"):
234:    def label(self, space, mm):
239:    def cluster_table(self, result, threshold, space, sign=1):
247:def match_regions(study, result, threshold, space, regions):
260:def verdict(claim, found, how):
272:def loc_sides(found):
283:def _presence_job(job):
307:def _absence_job(job):
323:def _readings(kind, auditory=True):
333:def run_all(study, processes=4):
345:def by_threshold(study, claim, design, auditory, thresholds=(3.0, 3.5, 4.0), space="SRI24"):
358:def outcome(study, claim, design="impulse", excluded="assumed"):
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb; python3 - "$f" <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in (49,62,66,54,77,91,95,103,106,128,84,118,132,135,138):
    c=nb['cells'][i]
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t)[-3800:] if i not in(77,91,128) else ''.join(t))
E
cat executed/stephan-otto-2017/result.json executed/stephan-otto-2017/.clean-run.json; ls attempts | head -3; grep -ln "round: 2\|Round 2" attempts/*.yaml | head -5
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'
cat: executed/stephan-otto-2017/result.json: No such file or directory
cat: executed/stephan-otto-2017/.clean-run.json: No such file or directory
ls: cannot access 'attempts': No such file or directory
grep: attempts/*.yaml: No such file or directory
```

**Agent calls Bash**

```bash
grep -n "severity: critical" -l attempts/*.yaml | xargs grep -ln "Round 2" | head -2; f=$(grep -ln "Round 2" attempts/*.yaml | head -1); echo $f; grep -n "Round 2" -B4 -A25 $f; grep -n "findings:" -A14 $f | tail -30; cat transcripts/stephan-otto-2017/author-revise-1-report.md; grep -n "O5\|O6\|O1\b" claims/stephan-otto-2017.yaml | head -40
```

```
grep: attempts/*.yaml: No such file or directory
grep: attempts/*.yaml: No such file or directory

cat: transcripts/stephan-otto-2017/author-revise-1-report.md: No such file or directory
grep: claims/stephan-otto-2017.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  date -u; f=executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb; python3 - "$f" <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in (49,62,66,54,77,91,95,103,106,128,84,118,132,135,138):
    c=nb['cells'][i]
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t)[-3000:] if i not in(77,91,128) else ''.join(t))
E
sed -n 345,392p entries/stephan-otto-2017/grouptests.py; sed -n 258,272p entries/stephan-otto-2017/grouptests.py; cat executed/stephan-otto-2017/result.json
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef676d7b-1ae7-423b-950b-468f96911777/tool-results/b9zw7rgje.txt

Preview (first 2KB):
Thu Dec 31 02:53:08 UTC 2026

##### 49 code ['claim:table1-pictures-over-words']
show_presence("table1-pictures-over-words")
P > W, encoding; n = 25, 22 degrees of freedom

The (a) readings of O1, O2, O3 and O5:
O4 matching    T found    outcome                                               regions
          a 6.14   4/4 reproduced Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
          b 6.14   4/4 reproduced Fusiform L, Fusiform R, Lingual R/L, Mid. occipital L
lowest cluster FWE p within 8 mm of each printed peak: {'Fusiform L': '6.12e-18', 'Fusiform R': '1.51e-25', 'Lingual R/L': '2.17e-11', 'Mid. occipital L': '3.39e-06'}

Clusters in SRI24 space at T = 6.14, the (a) readings (smoothness 14.8, 15.1, 13.7 mm; 5 clusters; at most six shown):
 voxels    p_FWE peak_T                                                                               peaks
    521 1.51e-25   15.6 (24, -67, -13) Fusiform_R; (30, -79, -22) Occipital_Inf_R; (24, -49, -10) Lingual_R
    290 6.12e-18   14.5   (-21, -70, -16) Fusiform_L; (-30, -55, -16) Fusiform_L; (-21, -82, -22) Lingual_L
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "Round 2" attempts/*.yaml | head -3; f=$(grep -l "Round 2" attempts/*.yaml | xargs grep -l "severity: critical"| tail -1); echo $f; python3 - $f <<'E'
import yaml,sys
d=yaml.safe_load(open(sys.argv[1]))
v=d['verifications'][1]; print({k:x for k,x in v.items() if k!='results'}); print(v['results'][:2])
E
cat transcripts/stephan-otto-2017/author-revise-1-report.md; grep -n "O1\b\|O5\|O6" claims/stephan-otto-2017.yaml | head -30
```

```
attempts/abramson-2023-01.yaml
attempts/adams-2017-01.yaml
attempts/aksenov-2026-01.yaml
attempts/zheng-2022-01.yaml
{'date': datetime.date(2026, 10, 13), 'kind': 'agent', 'by': 'The same independent agent as round 1', 'reviewed': 'Round 2, the notebook executed after the round-1 changes, with the conclusions and summary, the helper module, the entry README and this record. Its other findings were a header that still counted the outcomes from before verification, a summary sentence on chance levels that covered only four readings, and round-1 reasons recorded in words it had not used. All were corrected.'}
[{'claim': 'fig2a-order-accuracy', 'agrees': True, 'outcome': 'reproduced'}, {'claim': 'fig2b-order-reaction-time', 'agrees': True, 'outcome': 'reproduced'}]
Round 1 is recorded. The verifier gave the same outcome as the attempt on all 30 claims, and I changed none: 16 reproduced, 4 partially reproduced, 9 not reproduced, 1 blocked. The entry re-ran cleanly in about 15 minutes with 0 check errors. The numbers behind the claims are the same as before.

## Corrected
- **Event clock:** the notebook said the clock check fitted impulses, but it fitted events of 3.5 s; the verifier did not report this.
    - With 3.5 s events, the images fit best with event times 4 s earlier. With impulses the best shift is 1 to 3 s earlier, and the fit is about as good.
    - The files' times are wrong either way, but the size of the offset is now stated as an assumption. I kept 4 s, because switching after seeing the outcomes would be choosing by result.
- **Assumptions:** `table3-recall-pp-ww` and `table3-recall-false-none` are now marked as resting on one.
- **Auditory score:** four outcomes now open by saying they rest on the summed score, which is very probably not the one the paper used. They are `table2-imagery-correct-none`, `table2-imagery-wp-pp`, `encoding-delusion-none` and `table4-imagery-wp-ww`. The dataset's own item descriptions are now cited.
- **Smaller points:** I als
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 82,96p claims/stephan-otto-2017.yaml; sed -n 40,460p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef676d7b-1ae7-423b-950b-468f96911777/tool-results/b9zw7rgje.txt | cut -c1-230 | grep -v "^ *[0-9]* .*(.*).*_" | head -420
```

```
# O6 Whether the 270 volumes include the seven discarded ones, and whether event times count from the
#    first volume collected or the first kept. This is a fact about the files, to be settled from
#    their volume counts and event times. 90 trials at a mean 6.68 s take about 600 s and 270 volumes
#    take 540 s, so the paper's numbers for the run do not agree with each other.
# O7 How a participant's response times of one type are summarized. Readings (a) mean, (b) median.
# How the readings decide. For the fMRI findings of presence every combination is run and shown, and the
# outcome is the one they all give. Where they differ, the (a) readings of O1 to O5 decide, as an
# assumption ((b) of O4 for the lateral occipital complex). The Methods support (a) for O2 (SRI24
# space), O3 (SPM8) and O4 (peaks labeled by the parcellation); O1 and O5 are less certain.
# Claims on scores and response times match printed numbers, and hold if they hold under one
# of the readings their criterion names. Absence is judged once, on the paper's test with the (a)
# reading of O1, O2, O3 and O5, and the others are shown as variants.
# Covariates are centered at the mean of the participants in the test. The paper does not say so; it is
# the standard choice, SPM's default, and makes the one-sample test one of the mean effect.
# A participant with no trial of a type a contrast needs cannot enter it; the paper mentions none, so

##### 62 code ['claim:table1-encoding-words-over-pictures']
show_presence("table1-encoding-words-over-pictures")
WW > PP, encoding; n = 25, 22 degrees of freedom

[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 171,200p entries/stephan-otto-2017/grouptests.py; sed -n 239,272p entries/stephan-otto-2017/grouptests.py; sed -n 345,392p entries/stephan-otto-2017/grouptests.py; python3 - <<'E'
import json
nb=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
for i in (80,100,122,111,115,63):
    for o in nb['cells'][i].get('outputs',[]): print(i,''.join(o.get('text',''))[-2600:])
s=json.load(open('entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
print(len(s['cells']),len(nb['cells']),all(a['source']==b['source'] for a,b in zip(s['cells'],nb['cells'])), s['nbformat_minor'], s['cells'][33]['id'], type(s['cells'][33]['source']))
print(open('entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb').read()[:300])
E
```

```
def test(self, run, contrast, kind=None, design="impulse", space="SRI24", variance="unequal",
             auditory="sum", excluded="assumed", by_trials=False):
        """The one-sample test (kind None) or the high > low test of one subgroup pair."""
        subjects = self.sample(run, excluded)
        if kind:
            g = self.groups(subjects, kind)
            subjects = list(g[g.notna()].index)
        images = {s: self.contrast_image(s, run, space, design, CONTRASTS[contrast], by_trials) for s in subjects}
        subjects = [s for s in subjects if images[s] is not None]
        y = np.stack([images[s] for s in subjects])
        mask = np.isfinite(y).all(0)
        y = y[:, mask].astype(float)
        covariates = self.covariates(subjects, kind, auditory)
        if kind:
            g = self.groups(subjects, kind).values
            x = np.hstack([np.stack([g == 1, g == 0], 1).astype(float), covariates])
            c = np.array([1.0, -1.0] + [0.0] * covariates.shape[1])
            result = spm.group_test(y, x, c, mask.reshape(fm.GRID_SHAPE), g if variance == "unequal" else None)
            result["n_groups"] = (int((g == 1).sum()), int((g == 0).sum()))
        else:
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json,re
p='entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'
raw=open(p).read(); nb=json.loads(raw)
assert json.dumps(nb,indent=1,ensure_ascii=False)+"\n"==raw, "format"
C=nb['cells']
def get(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
s=get(6)
s+='''
    given = (c[-4.0] > c[0.0]).groupby(lambda s: volumes_of[s, run_of_curve(name)]).agg(["sum", "size"])
    print(f"  T at -4 s higher than as given in {int((c[-4.0] > c[0.0]).sum())} of {len(c)}, by stored volumes:", {int(n): f"{int(k)} of {int(m)}" for n, (k, m) in given.iterrows()},
          f"; higher at -3 s than at -4 s in {int((c[-3.0] > c[-4.0]).sum())} of {len(c)}")
print("\\nBest shift of the mean curve, by stored volumes:")
for name, c in curves.items():
    print(f"  {name}:", {int(n): f"{int(d.mean().idxmax()):+d} s ({len(d)} runs)" for n, d in c.groupby(lambda s: volumes_of[s, run_of_curve(name)])})'''
s=s.replace('print("Events of 3.5 s, the time','volumes_of = {k: h.get_data_shape()[3] for k, h in headers.items()}\n\n\ndef run_of_curve(name):\n    return "01" if name.startswith("encoding") else "02"\n\n\nprint("Events of 3.5 s, the time',1)
put(6,s)
new='''# What the shift decides: outcomes that differ from those at -4 s, and the auditory score at other shifts.
word = by_shift.map(lambda v: v.split()[0])
for column in by_shift.columns.drop("-4 s"):
    changed = by_shift[word[column] != word["-4 s"]]
    print(f"{column}: {len(changed)} of {len(by_shift)} outcomes differ from -4 s:", "; ".join(f"{c} {r['-4 s']} -> {r[column]}" for c, r in changed.iterrows()))
scored = [c for c in claims if (gt.PRESENCE[c][3] if c in gt.PRESENCE else gt.ABSENCE[c][2]) in ("imagery", "delusion")]
print("\\nThe claims that use the auditory score, by score and shift, with impulses and the other (a) readings:")
settings = {f"{a}, {name}": (*shifts[name], a) for a in gt.AUDITORY for name in ("-4 s", "-3 s", "-2 s", "+0 s")}
print(gt.outcomes(study, scored, settings).T.to_string())
print("\\nRegions found with the sum: ", end="")
for claim, name in (("table4-imagery-wp-ww", "-3 s"), ("table2-imagery-wp-pp", "+0 s")):
    run, contrast, u, kind, regions = gt.PRESENCE[claim]
    result = study.test(run, contrast, kind, shifts[name][0], "SRI24")
    found = gt.match_regions(study, result, u, "SRI24", regions)
    print(f"{claim} at {name}:", {h: [k for k, v in found.items() if v[h]] for h in ("a", "b")}, end="; ")
print("\\nSides of the lateral occipital complex that count, with impulses:")
run, contrast, u, kind, regions = gt.PRESENCE["table1-encoding-pictures-loc"]
for name, (design, _) in shifts.items():
    found = gt.match_regions(study, study.test(run, contrast, kind, design, "SRI24"), u, "SRI24", regions)
    print(f"  {name}:", gt.loc_sides(found) or "none", {k: round(float(v["near_p"]), 3) for k, v in found.items()})
print("\\nrecall-delusion-none, lowest FWE p of each contrast (impulse, sum):")
for name, setting in {**{n: shifts[n] for n in ("-6 s", "-5 s", "-4 s")}, "-4 s, sub-02 and sub-24 left out": ("impulse", "other candidate")}.items():
    run, contrasts, kind = gt.ABSENCE["recall-delusion-none"]
    print(f"  {name}:", {c: round(float(study.cluster_table(study.test(run, c, kind, setting[0], "SRI24", excluded=setting[1]), 3.0, "SRI24").p_FWE.min()), 4) for c in contrasts})'''
C.insert(33,{"cell_type":"code","execution_count":None,"id":"b7e2c4d1","metadata":{"tags":["sanity"]},"outputs":[],"source":new.splitlines(True)})
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
q='entries/stephan-otto-2017/grouptests.py'; t=open(q).read()
a='''def outcome(study, claim, design="impulse", excluded="assumed"):
    """A claim's outcome under the (a) readings of O1 to O5, for another first-level design (such as
    another event shift) or another choice of left-out runs, with the numbers behind it."""'''
b='''def outcome(study, claim, design="impulse", excluded="assumed", auditory="sum"):
    """A claim's outcome under the (a) readings of O1 to O5, for another first-level design (such as
    another event shift), another choice of left-out runs or another auditory score, with the numbers
    behind it."""'''
assert a in t; t=t.replace(a,b)
a1='kind, design, "SRI24", excluded=excluded)\n        if u == FWE'
assert a1 in t; t=t.replace(a1,'kind, design, "SRI24", auditory=auditory, excluded=excluded)\n        if u == FWE')
a2='study.test(run, contrast, kind, design, "SRI24", excluded=excluded), 3.0'
assert a2 in t; t=t.replace(a2,'study.test(run, contrast, kind, design, "SRI24", auditory=auditory, excluded=excluded), 3.0')
a3='a dict name -> (design, excluded) (columns)."""'
assert a3 in t; t=t.replace(a3,'a dict name -> (design, excluded) or\n    (design, excluded, auditory) (columns)."""')
open(q,'w').write(t)
E
python3 $TMPDIR/edit1.py && grep -n "EXCLUDED =" -A6 entries/stephan-otto-2017/grouptests.py; grep -n "def by_trials\|^AUDITORY" -A5 entries/stephan-otto-2017/grouptests.py
(time python tools/entry.py all entries/stephan-otto-2017) 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
raw=open('attempts/stephan-otto-2017-01.yaml').read()
d=yaml.safe_load(raw)
for w in (98,99,100,101,102):
    out=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
    print(w,out==raw)
E
python3 - <<'E'
import json
nb=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
for i in (6,32,33):
    print('####',i)
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text','') or o.get('traceback','')))
E
```

```
34:EXCLUDED = {"01": {"assumed": ["sub-23"], "other candidate": ["sub-20"]},
35-            "02": {"assumed": ["sub-02", "sub-21"], "other candidate": ["sub-02", "sub-24"],
36-                   # the four pairs that fit the subgroup sizes and keep sub-02's short run
37-                   **{f"{a}, {b}": [a, b] for a in ("sub-21", "sub-24") for b in ("sub-25", "sub-26")}}}
38-AUDITORY = {"sum": ["LSHSvoice_items4910", "LSHSaudit_items57"], "verbal": ["LSHSvoice_items4910"],
39-            "non-verbal": ["LSHSaudit_items57"]}
40-CONTRASTS = {
38:AUDITORY = {"sum": ["LSHSvoice_items4910", "LSHSaudit_items57"], "verbal": ["LSHSvoice_items4910"],
39-            "non-verbal": ["LSHSaudit_items57"]}
40-CONTRASTS = {
41-    "P > W": {"PP": 1, "PW": 1, "WW": -1, "WP": -1}, "W > P": {"PP": -1, "PW": -1, "WW": 1, "WP": 1},
42-    "PP > PW": {"PP": 1, "PW": -1}, "WW > WP": {"WW": 1, "WP": -1}, "WW > PP": {"WW": 1, "PP": -1},
43-    "WP > WW": {"WP": 1, "WW": -1}, "WP > PP": {"WP": 1, "PP": -1}, "PP > WW": {"PP": 1, "WW": -1}}
Installed kernelspec registry-stephan-otto-2017 in executed/stephan-otto-2017/.venv/share/jupyter/kernels/registry-stephan-otto-2017
0 error(s)
pass  reproduce_stephan_otto_2017.ipynb  (897 s)

real	15m13.082s
user	48m58.297s
sys	3m41.963s
[... 1 more lines not kept]
```

```
98 True
99 False
100 False
101 False
102 False
#### 6
Events of 3.5 s, the time an item was shown, unless the name says impulse.

encoding, picture > word: mean T over participants by shift of the event times (s)
  -10:2.84  -9:2.82  -8:2.98  -7:3.80  -6:5.16  -5:6.30  -4:6.52  -3:5.74  -2:4.56  -1:3.71  +0:3.32  +1:3.07  +2:2.86  +3:2.70  +4:2.55  +5:2.39  +6:2.28
  own best shift outside -5 to -3 s: {'14': 12, '21': -14}
  best shift of the mean curve -4 s (T 6.52; as given 3.32); participants whose own best shift is -5 to -3 s: 24 of 26; -3 or -2 s: 1; within 1 s of 0: 0
  T at -4 s higher than as given in 26 of 26, by stored volumes: {265: '2 of 2', 267: '24 of 24'} ; higher at -3 s than at -4 s in 1 of 26
recall, 'with' > 'without' picture: mean T over participants by shift of the event times (s)
  -10:2.58  -9:2.64  -8:2.74  -7:2.88  -6:3.07  -5:3.24  -4:3.39  -3:3.48  -2:3.45  -1:3.33  +0:3.16  +1:2.98  +2:2.81  +3:2.68  +4:2.63  +5:2.65  +6:2.69
  own best shift outside -5 to -3 s: {'04': 12, '05': -2, '06': -16, '07': -6, '08': -11, '09': 0, '10': 14, '14': 15, '15': 2, '16': 0, '17': 9, '18': -1, '19': -7, '20': -2, '21': -16, '22': 16, '25': -1, '26': -16}
  best shift of the mean curve -3 s (T 3.48; as given 3.16); participants whose own best shift is -5 to -3 s: 8 of 26; -3 or -2 s: 5; within 1 s of 0: 4
  T at -4 s higher than as given in 16 of 26, by stored volumes: {242: '1 of 1', 265: '7 of 11', 267: '8 of 14'} ; higher at -3 s than at -4 s in 13 of 26
encoding, all trials: mean T over participants by shift of the event times (s)
  -10:3.92  -9:3.95  -8:3.63  -7:3.43  -6:3.73  -5:4.52  -4:4.85  -3:4.32  -2:3.43  -1:2.92  +0:2.71  +1:2.81  +2:3.02  +3:3.04  +4:2.94  +5:2.90  +6:2.90
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,re,textwrap,yaml
P='entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'; R='attempts/stephan-otto-2017-01.yaml'
nb=json.load(open(P)); C=nb['cells']; rec=yaml.safe_load(open(R))
src=lambda c:''.join(c['source'])
norm=lambda s:' '.join(s.split())
def setsrc(c,s): c['source']=s.splitlines(True)
def edit(c,pairs):
    """Replace in the paragraph that holds the text, and rewrap that paragraph."""
    ps=src(c).split('\n\n')
    for a,b in pairs:
        k=[i for i,p in enumerate(ps) if a in norm(p)]
        assert len(k)==1,(len(k),a)
        ps[k[0]]=textwrap.fill(norm(ps[k[0]]).replace(a,b),100,break_long_words=False,break_on_hyphens=False)
    setsrc(c,'\n\n'.join(ps))
def result_cell(claim):
    i=[i for i,c in enumerate(C) if c['cell_type']=='markdown' and src(c).startswith('### '+claim+'\n')][0]
    return next(c for c in C[i+1:] if src(c).startswith('**Result'))
out={o['claim']:o for o in rec['outcomes']}
def both(claim,pairs):
    edit(result_cell(claim),pairs)
    for a,b in pairs:
        assert out[claim]['notes'].count(a)==1,(claim,a)
        out[claim]['notes']=out[claim]['notes'].replace(a,b)
A="under any reading, clock or choice of left-out run ("
B="under any reading, with the event times 4 s earlier or as given and either choice of left-out runs ("
for claim in ("table1-encoding-words-none","table1-false-memory-none-over-ww","encoding-hallucination-none","table3-recall-ww-none","table3-recall-false-none","table4-imagery-correct-none","recall-hallucination-none"):
    both(claim,[(A,B)])
both("table1-encoding-pictures-loc",[("It would also be reproduced with impulses at -3 or -2 s in place of -4 s.",
  "It would also be reproduced under (a), and not under (b), with impulses at -3 or -2 s in place of -4 s, where the right cluster has p = 0.135 and 0.561.")])
both("table2-imagery-wp-ww",[("The regional means at the three printed peaks go in the paper's direction under every setting shown.",
  "At the three printed peaks the group difference adjusted for the covariates goes in the paper's direction under every setting shown (T of 1.72 or more). The unadjusted means do so too, except at the left inferior occipital peak with events of 3.5 s (high -0.09, low 0.00).")])
both("table2-imagery-wp-pp",[("and with the sum or the verbal score none is found.",
  "and with the sum or the verbal score none is found at the 4 s shift. With impulses and the event times as given, the sum finds one of four, the precuneus."),
 ("The regional means at the four printed peaks go in the paper's direction under events of 3.5 s (T of 2.50 or more), and less clearly under the deciding readings (T from 1.07 to 3.33).",
  "At the four printed peaks the group difference adjusted for the covariates goes in the paper's direction with events of 3.5 s (T of 2.50 or more), and less clearly under the deciding readings (T from 1.07 to 3.33). The unadjusted means do so too, except in the precuneus with impulses (high -0.33, low -0.23).")])
both("table3-recall-pp-pw",[("With 263 volumes kept in place of 262 none is found.","With 263 volumes kept in place of 262 or 260 none is found.")])
both("table4-imagery-pp-ww",[("and the claim would be not reproduced as well.",
  "and the claim would be not reproduced as well. With the non-verbal score and impulses at -2 s in place of -4 s both gyri are found, and with the event times as given one is. With the sum none is found at any shift.")])
both("table4-imagery-wp-ww",[("With the sum or the verbal score no reading finds any.",
  "With the sum or the verbal score no reading finds any at the 4 s shift. With impulses at -3 s in place of -4 s the sum finds one of five, the left superior parietal lobe, and the claim would be partially reproduced; the non-verbal score finds four of five there.")])
both("table4-imagery-wp-pp",[("with either clock or choice of left-out run.","with the event times 4 s earlier or as given and either choice of left-out runs."),
 ("The mean contrast at the two printed peaks is positive and small under the deciding readings (T = 1.01 and 1.04), and larger with events of 3.5 s and the non-verbal score (T = 2.99 and 2.33).",
  "At the two printed peaks the group difference adjusted for the covariates is positive and small under the deciding readings (T = 1.01 and 1.04), and larger with events of 3.5 s and the non-verbal score (T = 2.99 and 2.33). With impulses the unadjusted means are lower in the high imagery group (-0.13 against -0.00, and -0.06 against -0.05).")])
both("recall-delusion-none",[("Nor does any pass with the other clock or left-out run (96 of 96).",
  "Nor does any pass with the event times as given or the other choice of left-out runs (96 of 96). This depends on the shift of the event times. With impulses at -6 s in place of -4 s a cluster passes (WP > WW, p = 0.0105) and the claim would fail. It comes close at -5 s (p = 0.0563), and at -4 s with sub-02 and sub-24 left out (WP > PP, p = 0.0501).")])
by=lambda t:[c for c in C if c['cell_type']=='markdown' and t in norm(src(c))]
clock,=by("The files' event times are too late for the images. With events"); 
edit(clock,[("It was set in the first version of this attempt and is kept, as the images do not favour the other choice. The same 4 s is used with the impulse model of O1 (a), which fits better at -3 to -2 s. The section \"Group tests\" shows every image claim at shifts from -6 to 0 s.",
 "It was set in the first version of this attempt. The images do not say which of the two models is right, but -4 s is not the best fit for the impulse model, and that model decides the claims (O1 (a)). With impulses the encoding contrast is higher at -3 s than at -4 s in all 26 participants (p = 1e-07). The 4 s is kept for impulses too, because an offset belongs to the files and is the same whatever model is fitted, and because choosing another now would be choosing after seeing the outcomes. The section \"Group tests\" shows every image claim at shifts from -6 to 0 s. Eight of the 22 outcomes differ at -3 s.")])
what,=by("What this shows. The outcomes that hold at every shift")
setsrc(what,'''What this shows. These are the outcomes with the sum as the auditory score. The ones that hold at every
shift from -5 to -2 s, with 263 volumes, and with every choice of left-out runs are the failures
table2-imagery-wp-ww, table2-imagery-wp-pp, table4-imagery-pp-ww and table4-imagery-wp-pp, and the
findings of absence table1-encoding-words-none, table1-false-memory-none-over-ww,
encoding-hallucination-none, table3-recall-ww-none, table4-imagery-correct-none,
recall-hallucination-none and recall-delusion-none. The last is close to failing at -5 s (p = 0.0563) and
with sub-02 and sub-24 left out (p = 0.0501), and fails at -6 s (p = 0.0105).

The others depend on the shift. At -3 s, where impulses fit the encoding contrast best, eight of the 22
outcomes differ from those at -4 s. WW > PP is found in full, and so is the lateral occipital complex
under reading (a) of "bilateral" (the right cluster has p = 0.135). W > P is found in part, and
table4-imagery-wp-ww gives one region of five. table2-imagery-correct-none and encoding-delusion-none
hold. But P > W gives three of four regions, and table3-recall-false-none fails (p = 0.014). At -2 s,
where impulses fit the response to all trials best, W > P gives one region of two, WP > PP both, WW > PP
three of four, and the lateral occipital complex (again under (a)) and all findings of absence hold. At
-5 s several findings of Tables 1 and 3 are lost.

table3-recall-pp-pw is the least stable. It gives 0 of 5 at -5 and -2 s, 1 of 5 at -4 s and 3 of 5
at -3 s. It gives 0 of 5 when 263 volumes are kept. Of the six pairs of left-out runs, one gives 3
of 5, two give 1 of 5 and three give none. table3-recall-pp-ww is partial under all six pairs.

The shift and the auditory score act together. With the non-verbal score, table4-imagery-wp-ww gives two
of five regions at -4 and -2 s and four at -3 s. table4-imagery-pp-ww, which fails with the sum at every
shift, gives both gyri with the non-verbal score at -2 s. table2-imagery-wp-ww gives one of three there.
''' .rstrip('\n'))
summ,=by("## Summary A failure to reproduce")
edit(summ,[("more of the encoding findings of Table 1 are found, WW > PP and the lateral occipital complex under every reading.",
 "more of the encoding findings of Table 1 are found. WW > PP is found under every reading, and the lateral occipital complex under reading (a) of \"bilateral\" only, as its right cluster does not pass (p = 0.209)."),
 ("With impulses at -2 s, three encoding claims that fail here would be reproduced (table1-false-memory-over-pp, table2-imagery-correct-none and encoding-delusion-none), and table3-recall-pp-pw would fail. The table after \"Group tests\" gives every image claim at each shift, for 263 volumes, and for each choice of left-out runs.",
 "So -4 s is not the best fit for the impulse model, which decides the claims. With impulses the encoding contrast is higher at -3 s than at -4 s in all 26 participants. At -3 s eight of the 22 image outcomes would differ.\n\nTABLE\n\nWith impulses at -2 s, three encoding claims that fail here would be reproduced (table1-false-memory-over-pp, table2-imagery-correct-none and encoding-delusion-none), and table3-recall-pp-pw would fail. The tables after \"Group tests\" give every image claim at each shift, for 263 volumes, and for each choice of left-out runs.")])
s=src(summ); a,b=s.split("At -3 s eight of the 22",1)[0],s
# split the merged paragraph and set the table
m=norm(re.search(r"The shift of the event times matters as much\..*?left-out runs\.",s,re.S).group(0))
first,last=[x.strip() for x in m.split("TABLE")]
rows=[("table1-pictures-over-words","reproduced (4 of 4)","partially reproduced (3 of 4)"),("table1-words-over-pictures","not reproduced (0 of 2)","partially reproduced (1 of 2)"),
("table1-encoding-pictures-loc","partially reproduced (1 of 2)","reproduced (2 of 2)"),("table1-encoding-words-over-pictures","partially reproduced (2 of 4)","reproduced (4 of 4)"),
("table2-imagery-correct-none","not reproduced (p = 0.0058)","reproduced (p = 0.073)"),("encoding-delusion-none","not reproduced (p = 0.03)","reproduced (p = 0.079)"),
("table3-recall-false-none","reproduced (p = 0.31)","not reproduced (p = 0.014)"),("table4-imagery-wp-ww","not reproduced (0 of 5)","partially reproduced (1 of 5)")]
tab="| Claim | Impulses at -4 s (decides) | Impulses at -3 s |\n|---|---|---|\n"+"\n".join("| "+" | ".join(r)+" |" for r in rows)
fill=lambda t:textwrap.fill(t,100,break_long_words=False,break_on_hyphens=False)
s=re.sub(r"The shift of the event times matters as much\..*?left-out runs\.",lambda _:fill(first)+"\n\n"+tab+"\n\n"+fill(last),s,flags=re.S)
assert "TABLE" not in s
setsrc(summ,s)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")

# ---- record
old=next(d for o in rec['outcomes'] for d in o.get('deviations',[]) if d.startswith('Assumption (O6)'))
new=("Assumption (O6): event times are used 4 s earlier than the files give them, and five more volumes are dropped. "
"With events of 3.5 s, the time an item was shown, the images fit best at that shift at encoding, and at recall for the response to all trials. "
"The recall contrast peaks at -3 s and is nearly flat, so it settles nothing (finding-event-clock). -4 s is not the best fit for impulses, the model that decides. "
"They fit best 1 to 3 s earlier than the files' times, and the encoding contrast is higher at -3 s than at -4 s in all 26 participants. "
"The size of the shift is not settled. Eight of the 22 image outcomes differ at -3 s. Outcomes at shifts of -6 to 0 s, and with the paper's 263 volumes kept, are in the notebook.")
n=0
for o in rec['outcomes']:
    for i,d in enumerate(o.get('deviations',[])):
        if d==old: o['deviations'][i]=new; n+=1
assert n==20 or print('O6 count',n) is None
F=rec['findings']
F[0]['statement']=("The event times and the images do not share a clock. The contrast of pictures against words in the back of the brain is strongest with the event times 4 s earlier than events.tsv gives them "
"(mean T 6.52, against 3.32 as given; higher in 26 of 26 participants). At recall the response to all trials is also strongest at 4 s earlier, in runs of 265 and of 267 volumes (mean T 4.31, against 2.69; higher in 24 of 26). "
"These use events of 3.5 s, the time an item was shown. With impulses the best shift is 1 to 3 s earlier than the files, and the encoding contrast is higher at 3 s earlier than at 4 s in all 26 participants. So the times are too late, and the size of the offset, 1 to 4 s, is not settled. "
"The contrast between answers at recall is weak and does not settle it. Nothing in the files mentions an offset, and the stored volumes (three or five fewer than the 270 collected, see finding-stored-volumes) do not explain it.")
f=next(f for f in F if f['statement'].startswith('The Methods call the first-level model'))
f['statement']=("The Methods call the first-level model event-related and give no event duration. With the sum as the auditory score, impulses and events of 3.5 s give different outcomes for four encoding findings of Table 1 (W > P, WW > PP, WP > PP and the lateral occipital complex) and for table2-imagery-correct-none and encoding-delusion-none. "
"With the non-verbal score they also differ for table4-imagery-wp-ww, which has two of five regions with impulses and, by distance to the printed peaks, all five with events of 3.5 s. The event files give every event 3.5 s, the time an item was shown. Which was used?")

base="I agree with all 30 stated outcomes under the claims file's rule."
same="No change."
shift3="No change of outcome. The Summary now has a table of the eight outcomes that change at -3 s, this one among them, and says that -4 s is not the best fit for the impulse model."
dur="Several Table 1 outcomes depend on the event duration. This is disclosed for each claim."
S={
"table1-pictures-over-words":("The Summary never gives the -3 s result, where impulses fit the encoding contrast best. This claim is reproduced at -4 s and partial (3/4) at -3 s. Taking the event times as given, it falls from 4/4 to 1/4.",shift3),
"table1-words-over-pictures":("Not reproduced at -4 s and partial (1/2) at -3 s, which the Summary does not say. "+dur,shift3),
"table1-encoding-pictures-loc":("Partial at -4 s and reproduced at -3 s, which the Summary does not say. The Summary's \"the lateral occipital complex under every reading\" is true only under reading (a) of \"bilateral\". The right cluster has p = 0.209 with 3.5 s events, so reading (b) fails. "+dur,
  shift3+" The sentence on the lateral occipital complex now names reading (a) and gives the p of the right cluster. The notebook prints which side counts at each shift, and the result says that -3 and -2 s also meet (a) only."),
"table1-encoding-words-over-pictures":("Partial at -4 s and reproduced at -3 s, which the Summary does not say. "+dur,shift3),
"table1-false-memory-over-pp":(dur,same),
"table2-imagery-correct-none":("Not reproduced at -4 s and reproduced at -3 s, which the Summary does not say. It depends on the event duration too. This is one of four outcomes that depend on the sum, which is disclosed, and only the authors can settle it.",
  shift3+" The finding on the event duration now names this claim."),
"table2-imagery-wp-ww":("\"The regional means at the three printed peaks go in the paper's direction under every setting shown.\" The covariate-adjusted T values do, but not all the printed means. The left inferior occipital means with 3.5 s events are high -0.09 and low 0.00.",
  "No change of outcome. The result and the notes now speak of the group difference adjusted for the covariates, and give the peak where the unadjusted means go the other way."),
"table2-imagery-wp-pp":("The sentence on the regional means has the same problem as in table2-imagery-wp-ww. Precuneus with impulses is high -0.33, low -0.23. This is one of four outcomes that depend on the sum, which is disclosed, and only the authors can settle it.",
  "No change of outcome. The result and the notes now speak of the adjusted group difference and give the precuneus means. A sentence the verifier did not list was also too broad. With the sum no region is found at -4 s, but one of four is with impulses and the event times as given, and this is now said."),
"encoding-delusion-none":("Not reproduced at -4 s and reproduced at -3 s, which the Summary does not say. It depends on the event duration too. This is one of four outcomes that depend on the sum, which is disclosed, and only the authors can settle it.",
  shift3+" The finding on the event duration now names this claim."),
"table3-recall-pp-pw":("p = 0.0495, and it ranges from 0/5 to 3/5 across small choices. This is well stated. \"With 263 volumes kept in place of 262\" leaves out that the 265-volume runs keep 260, and those are 11 of the 24 recall runs used.",
  "No change of outcome. The result and the notes now say 262 or 260."),
"table3-recall-false-none":("Reproduced at -4 s and not reproduced at -3 s, which the Summary does not say.",
  shift3+" The result said that no cluster passes under any \"clock\", which could be read as any shift. It and the similar results now say the event times 4 s earlier or as given."),
"table4-imagery-pp-ww":(None,"No change of outcome. A table added in this round shows that with the non-verbal score and impulses at -2 s both gyri are found. The result and the notes say so."),
"table4-imagery-wp-ww":("\"With the sum or the verbal score no reading finds any.\" This is true at -4 s only. With the sum at -3 s, one of five regions is found. Neither the result nor the note says so. This is one of four outcomes that depend on the sum, which is disclosed, and only the authors can settle it.",
  shift3+" The result and the notes now limit the sentence to the 4 s shift, name the region found at -3 s (the left superior parietal lobe), and give the count for the non-verbal score there."),
"table4-imagery-wp-pp":("\"The mean contrast... is positive\" should read \"the adjusted group difference\". Both peaks with impulses are lower in the high group (-0.13 against -0.00, and -0.06 against -0.05).",
  "No change of outcome. Reworded as the verifier says, with the means given."),
"recall-delusion-none":("The note does not mention that the claim fails at -6 s (p = 0.011) or comes close at -5 s (p = 0.056) and with sub-02 and sub-24 left out (p = 0.05).",
  "No change of outcome. The result and the notes now give all three, and the notebook prints the p of each contrast with more digits (0.0105, 0.0563 and 0.0501)."),
"imagery-lower-than-norm":("Blocked, data missing (agree).",same),
}
results=[]
for o in rec['outcomes']:
    r,a=S.get(o['claim'],(None,same))
    results.append({"claim":o['claim'],"agrees":True,"outcome":o['outcome'],"reason":base+(" "+r if r else ""),"response":a})
rec['verifications'].append({"date":"2026-12-31","kind":"agent","by":rec['verifications'][0]['by'],
"reviewed":"Round 2. The full executed notebook with the conclusions and the summary, the helper modules, the README, this record, the claims file and the paper's text. The verifier read the saved outputs, and did not download data or re-run anything. It agreed with all 30 outcomes and with which 13 are marked as resting on an assumption, found no misreading in the claims file, and listed ten sentences that the outputs do not support or that leave something out. "
"It called the shift of 4 s stated, but only partly reasonable where impulses decide, since for impulses the encoding contrast fits better at -3 s than at -4 s in all 26 participants. It asked that the Summary say so and give the eight changes at -3 s, which needs no new analysis. All ten sentences are corrected. The shift is kept, with the reason in the notebook, as an offset belongs to the files and not to the model, and choosing another now would be choosing after seeing the outcomes. No outcome changed and none is proposed. "
"Its report is transcripts/stephan-otto-2017/verifier-2-report.md. The cell numbers in it are those of the notebook it was handed.",
"results":results,
"findings":[{"finding":1,"agrees":True,"reason":"I agree with critical. The signals are on different clocks and nothing in the files shows it. Taking the times as given gives wrong results: table1-pictures-over-words falls from 4/4 to 1/4, and both partial Table 3 results fall to none. What is settled is that the files' times are too late. The size, 1 to 4 s, is not settled, and the finding says so. The weakest evidence is the recall contrast. The counts of participants and the split by 265 and 267 volumes are not in the named cell, and the finding should also point to the cell that has them.",
"response":"The rating stays. The named cell now prints the counts of participants and the split by stored volumes itself, so one cell shows them. The finding names finding-stored-volumes for the volume counts, says that the size of the offset is not settled, and says that the contrast between answers at recall does not settle it."}]})
open(R,'w').write(yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=98))
# ---- README
p='entries/stephan-otto-2017/README.md'; t=open(p).read()
i=t.index("The files' event times are too late"); j=t.index("Checks made:")
t=t[:i]+'''The files' event times are too late for the images. They are used 4 s earlier, the shift that fits
events of 3.5 s best. Impulses, the model that decides, fit best 1 to 3 s earlier, and equally well, so
-4 s is not the best fit for them and the size of the shift is an assumption. With impulses at -3 s eight
of the 22 image outcomes would differ. The notebook's summary lists them. The files do not say which runs
the paper left out, so they are inferred. The notebook shows every image claim at six shifts, with the
paper's 263 volumes kept, and for every choice of left-out runs. table3-recall-pp-pw depends on these
choices most of all.

'''+t[j:]
open(p,'w').write(t)
p='entries/stephan-otto-2017/falsememory.py'; t=open(p).read()
a="  not settled. The analysis with other shifts, and with the times as given, is run as well."
assert a in t; t=t.replace(a,"  not settled, and it is not the best one for the impulse model that decides. The analysis with other\n  shifts, and with the times as given, is run as well.")
open(p,'w').write(t)
E
python3 $TMPDIR/edit2.py && git diff --stat && python tools/entry.py check entries/stephan-otto-2017 | tail; git diff -U0 | grep '^+' | grep -n "—\|–\|\brather\b" ; grep -n '"verifications"\|findings' schema/*.json 2>/dev/null | head; grep -rn "finding:" attempts/*.yaml | grep -v "^attempts/stephan" | head -3
```

```
O6 count 22
 attempts/stephan-otto-2017-01.yaml                 | 687 +++++++++++++++------
 entries/stephan-otto-2017/README.md                |  10 +-
 entries/stephan-otto-2017/falsememory.py           |   3 +-
 entries/stephan-otto-2017/grouptests.py            |  12 +-
 .../reproduce_stephan_otto_2017.ipynb              | 249 +++++---
 5 files changed, 694 insertions(+), 267 deletions(-)
0 error(s)
attempts/agarwal-2018-01.yaml:836:  - finding: 1
attempts/aksenov-2026-01.yaml:798:  - finding: 1
attempts/alatorre-cruz-2022-01.yaml:1037:  - finding: 1
```

**Agent calls Bash**

```bash
ls tools; python3 - <<'E'
import json
nb=json.load(open('entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'));C=nb['cells']
print(''.join(C[10]['source'])[-2300:]); s=''.join(C[-1]['source']); i=s.index('Two open details'); print(s[i:i+3600])
for c in C:
    t=''.join(c['source'])
    if t.startswith('**Result') and any(k in t for k in('left superior parietal lobe','postcentral','0.0501','adjusted')): print(t,'\n')
E
```

```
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
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cp executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb $TMPDIR/prev.ipynb
python3 - <<'E'
import json,textwrap
P='entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'
nb=json.load(open(P));c=nb['cells'][-1];ps=''.join(c['source']).split('\n\n')
k=[i for i,p in enumerate(ps) if p.startswith('Two open details')][0]
t=' '.join(ps[k].split()); a='as its right cluster does not pass (p = 0.209).'; assert a in t
ps[k]=textwrap.fill(t.replace(a,'as its right cluster does not pass (p = 0.209 in SRI24 space).'),100,break_on_hyphens=False)
c['source']='\n\n'.join(ps).splitlines(True)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
E
(time python tools/entry.py all entries/stephan-otto-2017) 2>&1 | tail -6; date -u
python3 - <<'E'
import json,os
f=lambda p:[''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in json.load(open(p))['cells']]
a=f(os.environ['TMPDIR']+'/prev.ipynb'); b=f('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb')
print(len(a),len(b)); print('cells whose output differs:',[(i,[ (x,y) for x,y in zip(p.split('\n'),q.split('\n')) if x!=y][:3]) for i,(p,q) in enumerate(zip(a,b)) if p.split()!=q.split()])
nb=json.load(open('executed/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb'))
print('errors:',sum(o['output_type']=='error' for c in nb['cells'] for o in c.get('outputs',[])))
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,subprocess,collections,re
new=yaml.safe_load(open('attempts/stephan-otto-2017-01.yaml'))
old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/stephan-otto-2017-01.yaml']))
k=lambda d:[(o['claim'],o['outcome'],o.get('assumed'),o.get('measured')) for o in d['outcomes']]
print('outcomes unchanged:',k(new)==k(old),collections.Counter(o['outcome'] for o in new['outcomes']))
print('findings order/severity:',[(f['kind'],f.get('severity')) for f in new['findings']]==[(f['kind'],f.get('severity')) for f in old['findings']])
print('round 1 untouched:',new['verifications'][0]==old['verifications'][0], len(new['verifications'][1]['results']))
t=subprocess.check_output(['git','diff','-U0','--','attempts','entries']).decode()
print('style:',[l[:120] for l in t.splitlines() if l.startswith('+') and re.search(r'[—–]|\brather\b',l)])
E
git diff --stat -- claims questions tools; git status --short | grep -v '^??'
```

```
0 error(s)
pass  reproduce_stephan_otto_2017.ipynb  (871 s)

real	14m45.207s
user	48m31.761s
sys	2m45.930s
Thu Dec 31 03:26:00 UTC 2026
143 143
cells whose output differs: [(24, [('52 runs in 7.5 min', '52 runs in 7.4 min'), ('second pass in 3.4 min; volumes dropped: {4: 38, 2: 13, 5: 1}', 'second pass in 3.3 min; volumes dropped: {4: 38, 2: 13, 5: 1}')]), (31, [('1168 readings of the 12 findings of presence and 2368 of the 10 of absence in 1.2 min', '1168 readings of the 12 findings of presence and 2368 of the 10 of absence in 1.1 min')])]
errors: 0
```

```
outcomes unchanged: True Counter({'reproduced': 16, 'not_reproduced': 9, 'partially_reproduced': 4, 'blocked': 1})
findings order/severity: True
round 1 untouched: True 30
style: []
 M attempts/stephan-otto-2017-01.yaml
 M entries/stephan-otto-2017/README.md
 M entries/stephan-otto-2017/falsememory.py
 M entries/stephan-otto-2017/grouptests.py
 M entries/stephan-otto-2017/reproduce_stephan_otto_2017.ipynb
```

**Agent**

No outcome changed in round 2, and I propose no change. The verifier agreed with all 30 outcomes: 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. The entry re-ran cleanly in about 15 minutes with 0 check errors, and all earlier results came out the same.

## Corrected
All ten sentences the verifier listed are fixed in the notebook and, where they also appear there, in the attempt record.
- **Shift of the event times:** the Summary and README now say that −4 s is not the best fit for the impulse model, which decides the claims. The Summary has a table of the eight outcomes that would differ at −3 s.
- **`table4-imagery-wp-ww`:** "no reading finds any" now applies only to the 4 s shift. At −3 s the summed auditory score finds one of five regions.
- **Table 2 and Table 4 peaks:** the text now refers to group differences adjusted for the covariates, and says where the raw means go the other way.
- **`recall-delusion-none`:** the notes now say that it fails at −6 s and comes close at −5 s and with sub-02 and sub-24 left out.
- **Smaller points:** I also corrected the lateral occipital wording, the 262 or 260 volumes, the event-duration finding and the shift assumption.

I also corrected two things the verifier did not list:
- **`table2-imagery-wp-pp`:** the summed score does find one of four regions when the event times are used as given.
- **"Any clock":** this wording could be read as covering every shift, so it now names the two that were run.

## Added
- **Shift and score table:** a new cell lists which outcomes change at each shift, and how the claims that use the auditory score come out under each score. With the non-verbal score at −2 s, `table4-imagery-pp-ww` would be reproduced, and its notes now say so.
- **Critical finding:** the verifier agreed with the `critical` rating for the event clock. The cell it points to now shows the participant counts and the split by run length.

## Not done
- **The 4 s shift is kept:** an offset belongs to the files, not to the model fitted. Changing it now would also mean choosing after seeing the outcomes.
- **No reader question added:** the verifier found no misreading in the claims file.
- **Only the authors can settle:** which auditory score they used, the event duration, and which runs were left out.

## End of run

24 turns, 34 minutes, $2.52 at API prices, result: success.
