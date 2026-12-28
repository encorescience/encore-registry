# uhlmann-2020 · author-revise-2 · run 52041861801

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -la . entries/uhlmann-2020 transcripts/uhlmann-2020 paper questions 2>&1 | head -80; cat transcripts/uhlmann-2020/verifier-2-report.md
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
Sun Dec 27 02:18:19 UTC 2026
.:
total 612
drwxr-xr-x  21 runner runner    4096 Dec 27 02:18 .
drwxr-xr-x   4 runner runner    4096 Dec 27 02:18 ..
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 27 02:03 .bash_profile
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 27 02:03 .bashrc
drwxr-xr-x   5 runner runner    4096 Dec 27 02:18 .claude
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env.development
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env.development.local
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env.local
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env.production
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env.production.local
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env.test
-rw-r--r--   1 runner runner       0 Dec 27 02:18 .env.test.local
drwxr-xr-x  14 runner runner    4096 Dec 27 02:18 .git
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 27 02:03 .gitconfig
drwxr-xr-x   4 runner runner    4096 Dec 27 02:04 .github
-rw-r--r--   1 runner runner    1147 Dec 27 02:04 .gitignore
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/uhlmann-2020-01.yaml; cat entries/uhlmann-2020/README.md entries/uhlmann-2020/entry.yaml; ls questions/uhlmann-2020.yaml executed/*
```

```
Exit code 2
schema_version: 3
id: uhlmann-2020-01
datasets:
- archive: zenodo
  id: '2621302'
  version: '2621302'
  doi: 10.5281/zenodo.2621302
  relation: primary
paper: doi:10.1002/hbm.24958
date: 2026-12-27
entry: uhlmann-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
f=glob.glob('executed/uhlmann-2020/*.ipynb')
print(f)
nb=json.load(open(f[0] if f else 'entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i in(3,4,5,14,19,22,39,41,42,43,72,73,74,75) or c['cell_type']=='markdown' and ('readme' in s or i>88):
        print('=====',i,c['cell_type'],c['metadata'].get('tags'));print(s)
        for o in c.get('outputs',[]): print('--out');print(''.join(o.get('text',o.get('data',{}).get('text/plain','')))[:5000])
E
```

```
['executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb']
===== 0 markdown None
# Reproducing Uhlmann et al. (2020) from Zenodo record 2621302

**Paper.** Uhlmann L, Pazen M, van Kemenade BM, Steinsträter O, Harris LR, Kircher T, Straube B (2020).
Seeing your own or someone else's hand moving in accordance with your action: The neural interaction of
agency and hand identity. *Human Brain Mapping*. [doi:10.1002/hbm.24958](https://doi.org/10.1002/hbm.24958).
The claims file was written from the published open-access article (PMC7268012) and its supplement.

**Dataset.** [Zenodo 2621302](https://zenodo.org/records/2621302), DOI 10.5281/zenodo.2621302. This is the
record the paper cites, and the only version of the deposit. Files read, with the MD5 the record gives:

| File | MD5 |
|---|---|
| 1_preparatory_session.zip | 0482fe6b41e7742b23eff8904ebf9874 |
| 2_fMRI_session.zip | 868822ab798fa0b04e87fa42b853f827 |
| 3_questionnaire_data.zip | f11f42bee37d29fd25fbeeb9bbb3adf3 |

`readme.pdf` (MD5 e8ce4d2e33df792ff3960dac701a51fe) was read for the column definitions. The video,
`4_video_demonstration.zip`, is not used.
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/uhlmann-2020/uhlmann.py; git status --short; python tools/entry.py --help | head -40
```

```
"""Loading and measures for Zenodo record 2621302 (Uhlmann et al. 2020, doi:10.1002/hbm.24958).

Where the parameters come from:

- Column codes: the record's readme.pdf (agency 0 active, 1 passive; hand identity 0 own, 1 other).
- Psychometric fit, ANOVA, voxel threshold (u = 3.185 in the files, 3.19 in the paper), 83 voxels,
  18-neighbour clusters, the 8 mm rule for finding a reported cluster: the claims file
  (claims/uhlmann-2020.yaml, opening comment), which cites the paper's Methods.
- Local maxima: a voxel at least as high as its 18 neighbours. `spaced_maxima` keeps the highest
  three more than 8 mm apart, SPM's default table, which is the layout of the paper's tables
  (standard choice).
- AAL atlas: Tzourio-Mazoyer et al. 2002, as the paper cites, in the "AAL for SPM12" release
  (ROI_MNI_V4). The paper does not state the release. AAL2 (ROI_MNI_V5) is compared with it
  region by region in the notebook, and every region an outcome uses has the same voxels in both.
- `agency_from_baselines`: not a method of the paper. In one general linear model with one error covariance
  for all voxels, the T of a difference of two contrasts is a fixed linear combination of their Ts. Its two
  coefficients are fitted to the deposited maps, and the fit's error shows whether the relation holds.
"""

import gzip
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/uhlmann-2020-01.yaml; sed -n '95,330p' attempts/uhlmann-2020-01.yaml
```

```
637 attempts/uhlmann-2020-01.yaml
  output: claim:slope-no-effects
  notes: Deposited slopes, agency F = 0.744, p = .398, partial omega squared -0.011; hand identity F =
    2.541, p = .125, 0.060; interaction F = 1.036, p = .320, 0.001. These slopes are derivatives at the
    threshold. Converted to standard deviations they give p = .724, .134 and .217. The paper defines the
    slope as a standard deviation. On the standard deviations of the refits, hand identity gives F = 3.23,
    p = .086 under reading (a) and F = 4.39, p = .048 under reading (b) (17.6 ms wider for the other hand),
    so with both asymptotes fixed at 0 the refit finds an effect, and its absence is not stable to the
    fit. Agency and the interaction are not significant in any variant. The deposited fits decide the
    outcome, as the claims file directs. Question for the authors, how were the asymptotes treated in
    Psignifit4, and with which options.
  deviations:
  - Run on the thresholds and slopes the authors deposited, as the claims file directs. The refits from
    the raw answers use the Python version of Psignifit 4 (package psignifit 4.3), where the paper used
    the MATLAB one.
  - The deposited slopes are the derivative of the function at the threshold (readme), and not the standard
    deviation the Methods name. The conversion, 1 / (slope x sqrt(2 pi)), is exact only when both asymptotes
    are 0. Both forms are tested and neither shows an effect.
- claim: movement-duration-no-difference
  outcome: reproduced
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '330,900p' attempts/uhlmann-2020-01.yaml
```

```
deviations:
  - The deposited T map, thresholded by the authors, is compared with the paper's table. The group model
    is not rerun, because the record holds no image of any participant.
  - Reading (b), a group model with a subject factor, cannot be run without the participants' images.
    The map headers give a threshold of T = 3.185, which is p = .001 for 88 degrees of freedom, reading
    (a).
  - AAL labels come from the "AAL for SPM12" release (ROI_MNI_V4). The paper cites Tzourio-Mazoyer et
    al. (2002) and does not state the release (Methods, Functional and anatomical data preprocessing and
    analysis, last paragraph). The later AAL2 release has the same voxels in every region this outcome
    uses.
- claim: fig5b-interaction-pattern
  outcome: reproduced
  notebook: reproduce_uhlmann_2020.ipynb
  output: claim:fig5b-interaction-pattern
  notes: Passive minus active for the own hand is 0.46 to 1.41 across the eight clusters (p = .010 or
    lower in each), and for the other hand -0.29 to 0.12, negative in five of the eight, so the signal
    is not suppressed for active movements there. In the right middle temporal cluster the other hand
    shows the reverse, more signal for active movements (p = .026, not corrected for eight clusters).
  deviations:
  - The eigenvariates are the authors' own, as deposited. The claims file asks for two assumptions, that
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/uhlmann-2020/README.md entries/uhlmann-2020/entry.yaml; ls -la questions/uhlmann-2020.yaml executed/uhlmann-2020; cat summaries/uhlmann-2020* | head -60; python3 - <<'E'
import json
nb=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
for i in (6,7,8,9,28,32,38,57,58,61,62,79,91):
    c=nb['cells'][i];print('=====',i,c['cell_type'],c['metadata'].get('tags'));print(''.join(c['source']))
    for o in c.get('outputs',[]): print('--out');print(''.join(o.get('text',o.get('data',{}).get('text/plain','')))[:2500])
t=[c['metadata']['execution'] for c in nb['cells'] if c['metadata'].get('execution')]
print(t[0],t[-1])
E
```

```
# Uhlmann et al. (2020) from Zenodo record 2621302

Tests the findings of [Uhlmann et al. (2020)](https://doi.org/10.1002/hbm.24958) on
[Zenodo 2621302](https://zenodo.org/records/2621302). The record holds the delay detection answers of 24
participants in two sessions, the psychometric thresholds and slopes of the 23 analysed, a questionnaire, five
thresholded group T maps and the eigenvariates of the eight interaction clusters.

The claims about brain maps compare the authors' own thresholded maps with the paper's tables. The images of the
participants are not in the record, so the group model could not be rerun, and these outcomes do not test it.

| Claim | Outcome |
|---|---|
| fig3b-threshold-agency | Reproduced |
| fig3b-threshold-agency-self | Reproduced |
| fig3b-threshold-agency-other | Reproduced |
| threshold-no-hand-identity-effect | Reproduced |
| threshold-no-interaction | Reproduced |
| slope-no-effects | Reproduced |
| movement-duration-no-difference | Reproduced |
| ownership-rating-self-higher | Reproduced |
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/uhlmann-2020/.venv/bin/python; $P -c "
import sys; sys.path.insert(0,'entries/uhlmann-2020')
import uhlmann as u
for i,l in enumerate(u.readme_lines()): print(i,l)"; git status --short entries; cat executed/uhlmann-2020/result.json; ls claims/uhlmann-2020.yaml; grep -n "is run and shown" -B6 -A3 claims/uhlmann-2020.yaml; grep -rn "findings:" schemas/attempt* | head; ls attempts | head -3; grep -ln "Round 2" attempts/*.yaml | head -3
```

```
0 1_preparatory_session
1 behavioral_raw_data_preparatory_session.txt contains raw data from the preparatory session that were used to fit the psychometric
2 functions, as reported in the Supplement:
3 column
4 index
5 description notes
6 1 subject ID
7 2 trial number
8 3 delay Length of feedback delay (in ms)
9 4 agency 0 = movement was actively generated
10 1 = movement was passively generated
11 5 hand identity 0 = participants saw their own hand
12 1 = participants saw the “other” hand
13 6 delay response 0 = participant responded “no delay”
14 1 = participant responded “delay”
15 7 excluded trials 0 = trial was valid
16 1 = trial was excluded from further analyses
17 All trials in which no movement or no response was registered were excluded from further analyses.
18 Participant #24 did not detect any delays in the “active self” condition during the fMRI session. Data for
19 this participant were therefore excluded from all analyses.
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat transcripts/uhlmann-2020/verifier-1-report.md | grep -n -i "1\.4\|GROUP MAPS\|could not\|not check" ; sed -n '/ould not/,$p' transcripts/uhlmann-2020/verifier-1-report.md | head -60; grep -n -i "0\.214\|movement duration" paper/*.txt | cut -c1-900
grep -n "readme" entries/uhlmann-2020/README.md; python3 - <<'E'
import json
raw=open('entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb').read();nb=json.loads(raw)
print(repr(raw[:120]),repr(raw[-60:]), raw==json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'readme' in s or 'covered' in s: print(i,c['cell_type'],[l for l in s.splitlines() if 'readme' in l or 'def covered' in l])
E
grep -n '"verifications"' -A75 schemas/attempt*.json | head -150; sed -n 1,30p attempts/adams-2017-01.yaml >/dev/null; grep -n "reviewed: Round 2" -A6 attempts/alonso-2020-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -o -i ".\{350\}\(0\.214\|= 1,228\|1\.228\|1,239\).\{200\}" paper/*.txt | head; grep -n "movement-duration-no-difference" -A32 claims/uhlmann-2020.yaml | head -60
P=executed/uhlmann-2020/.venv/bin/python; cat > $TMPDIR/e.py <<'E'
import json
f='entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'
nb=json.load(open(f));C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
sub(3,"These are the lines used.","These are the lines used, then three passages in full: which file the movement\ndurations are in, and what was done with trials without one.")
sub(4,'"sl:", "movement durations", "were not logged", "eigen','"sl:", "eigen')
C[4]['source'][-1]=C[4]['source'][-1].rstrip('\n')+'\n'
C[4]['source']+=['\n','def passage(first, last):\n',
 '    """The readme from the first line that holds `first` to the next that holds `last`."""\n',
 '    i = next(k for k, l in enumerate(readme) if first in l)\n',
 '    j = next(k for k in range(i, len(readme)) if last in readme[k])\n',
 '    print(*readme[i:j + 1], sep="\\n    ", end="\\n\\n")\n','\n',
 'print("\\nPassages in full:")\n',
 'passage("2_fMRI_session", "investigate movement durations")\n',
 'passage("8 movement", "no movement duration was logged")\n',
 'passage("In", "not excluded.") if False else passage("no movement duration was logged", "not excluded.")']
C[4]['source'][-1]='passage("9 excluded trials", "not excluded.")'
sub(14,'t = m["t"]\n','t = m["t"]\n    print(f"{name}: header \'{m[\'description\']}\'")\n')
sub(20,'(per ms), as the readme says\n("slope of the psychometric function at the 50% detection threshold"), and not','at the threshold'if 0 else 'as the readme says\n("slope of the psychometric function at the 50% detection threshold"). The readme gives no unit; the refits above show that it is per ms. They are not')
sub(20,', and not its','not its') if 0 else None
sub(73,'for n in reach[reach.voxels > 0].region:','for n in reach[reach.voxels > 0].region:\n    for k, c in enumerate(found[INTERACTION]):\n        shared = [u.mni(m, i) for i in np.argwhere(c["mask"] & (label == n))]\n        if shared:\n            print(f"{n}: {len(shared)} voxels {shared} in the cluster of {c[\'size\']} voxels that peaks at {c[\'maxima\'][0][0]}, {label[u.voxel(m, c[\'maxima\'][0][0])]}")')
json.dump(nb,open(f,'w'),indent=1,ensure_ascii=False);open(f,'a').write('\n')
print(''.join(C[4]['source']));print(''.join(C[14]['source']));print(''.join(C[20]['source']))
E
python3 $TMPDIR/e.py
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'entries/uhlmann-2020')
import json,numpy as np,pandas as pd, uhlmann as u
C=json.load(open('entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))['cells']
g={'u':u,'np':np,'pd':pd,'data':u.load()}
for i in (4,14,8,53,70,57,73):
    s=''.join(C[i]['source'])
    if i in(4,14,73): print('##',i); exec(s,g)
    else:
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            try: exec(s,g)
            except NameError as e: print(e,file=sys.stderr)
E
$P $TMPDIR/t.py
```

Result: not kept, because it reads the paper's text.

**Agent**

GitHub returned a temporary 503. I'll retry, and fix the wording in cell 20 at the same time.

**Agent calls Bash**

```bash
P=executed/uhlmann-2020/.venv/bin/python; cat > $TMPDIR/e2.py <<'E'
import json
f='entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'
nb=json.load(open(f));C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a),s)
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
sub(20,'at the threshold as the readme says','at the threshold, as the readme says')
sub(20,'They are not its standard deviation, as the\nMethods say ("slopes (standard deviations)").','The Methods call the slopes\nstandard deviations ("slopes (standard deviations)").')
sub(14,'''    print(f"{name}: header '{m['description']}'")\n    print(f"{name}: smallest''','''    print(f"{name}: header '{m['description']}', smallest''')
json.dump(nb,open(f,'w'),indent=1,ensure_ascii=False);open(f,'a').write('\n')
print(''.join(C[20]['source']))
E
python3 $TMPDIR/e2.py; for k in 1 2 3; do $P $TMPDIR/t.py > $TMPDIR/o.txt 2>$TMPDIR/err.txt && break; sleep 30; done; tail -3 $TMPDIR/err.txt; grep -n -A32 "Passages in full" $TMPDIR/o.txt; sed -n '/^## 73/,$p' $TMPDIR/o.txt
```

```
The deposited slopes are the derivative of the fitted function at the threshold, as the readme says
("slope of the psychometric function at the 50% detection threshold"). The readme gives no unit; the refits above show that it is per ms. The Methods call the slopes
standard deviations ("slopes (standard deviations)"). The slope claims are tested on both.

Neither reading alone gives all the deposited fits. In the fMRI session each of them agrees with one reading or the other,
and where the two part, the yes answers do not rise steadily from none at the shortest delay to all at the longest. The options the authors used cannot be told from this.
name 'label2' is not defined
24:Passages in full:
25-2_fMRI_session
26-    behavioral_data
27-    behavioral_raw_data_fMRI_session.txt contains raw data from the fMRI session that were used to fit the psychometric functions and to
28-    investigate movement durations, as reported in sections 2.4, 2.6, and 3.1:
29-
30-8 movement
31-    duration
32-    Duration between movement onset and movement offset (in s)
33-    NaN = no movement duration was logged
34-
35-9 excluded trials 0 = trial was valid
36-    1 = trial was excluded from further analyses
[... 44 more lines not kept]
```

**Agent**

The two voxels both belong to the 173-voxel right angular cluster. Next are the text corrections and the round-2 record.

**Agent calls Bash**

```bash
P=executed/uhlmann-2020/.venv/bin/python; cat > $TMPDIR/e3.py <<'E'
import json,re,yaml
f='entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'
nb=json.load(open(f));C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a),s)
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
sub(42,'the values are the printed ones: 1,228 and 1,239 ms, t = -0.214, p = .833.','the values are 1,228 and 1,239 ms, t = -0.214, p = .833.\nThe paper prints the same means and p, and t = 0.214 without the sign, which depends only on the order of subtraction.')
sub(42,'but the readme and this match place them in the fMRI session. 120 of the 2,208 trials have no logged duration.',
 'but the readme names the fMRI file as the one used for them (printed in the data check),\nthe preparatory file has no such column, and the values match. 120 of the 2,208 trials have no logged duration. 109 of these are not marked as excluded, and the readme says that trials with a\nregistered movement but no logged duration were not excluded.')
sub(74,'Two voxels of one cluster reach into the right middle occipital\nregion,','Two voxels of the right angular cluster (173 voxels, peak at 58, -62, 30) reach into the right middle occipital\nregion,')
json.dump(nb,open(f,'w'),indent=1,ensure_ascii=False);open(f,'a').write('\n')

f='entries/uhlmann-2020/README.md';s=open(f).read()
for a,b in [('against the degrees of freedom, every row of Tables 1, 2 and S2 against the maps and the AAL atlas,\n',
 'against the degrees of freedom, every row of Tables 1, 2 and S2 for which a map is deposited (73 rows, all but the\nself over other row of Table 1) against the maps and the AAL atlas,\n'),
 ('It takes about five minutes, nearly all of it the 188 refits.','It takes about three minutes, most of it the 188 refits.')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(f,'w').write(s)
f='entries/uhlmann-2020/entry.yaml';s=open(f).read();assert 'runtime_minutes: 6' in s
open(f,'w').write(s.replace('runtime_minutes: 6','runtime_minutes: 3'))

f='attempts/uhlmann-2020-01.yaml';raw=open(f).read();d=yaml.safe_load(raw)
dump=lambda d:yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('roundtrip identical:',dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}
def rep(o,k,a,b,i=None):
    v=o[k] if i is None else o[k][i]
    assert v.count(a)==1,(a,v); v=v.replace(a,b)
    if i is None:o[k]=v
    else:o[k][i]=v
m=O['movement-duration-no-difference']
rep(m,'notes','which are the printed values.','which are the printed values except for the sign of t (the paper prints 0.214), which depends only on the order of subtraction.')
rep(m,'notes','the readme says such trials were kept.','the readme says that trials with a registered movement and no logged duration were not excluded.')
rep(m,'deviations','The readme says the fMRI file is the one behind the durations of the paper\'s section 2.4.','The readme says that the raw file of the fMRI session was used to investigate movement durations, as reported in sections 2.4, 2.6 and 3.1 of the paper, and the preparatory file has no duration column.',0)
rep(O['interaction-not-in-sensory-areas'],'notes','Two voxels of one cluster reach','Two voxels of the right angular cluster (173 voxels, peak at 58, -62, 30) reach')
F=d['findings']
rep(F[3],'statement','gives p = .086 or .048 by this choice.','gives p = .086 or .048 by this choice (shown under the claim slope-no-effects).')
rep(F[4],'statement',"are the derivative of the function at the threshold, in 1/ms, as the record's readme says.","are the derivative of the function at the threshold. The record's readme defines them so, without a unit; the refits show that they are per ms.")
# round 1, what the first record left out
V=d['verifications'][0];R={r['claim']:r for r in V['results']}
rep(R['fig3b-threshold-agency'],'reason','No single reading matches all the deposited fits, so the','No single reading matches all the deposited fits. Each fMRI-session fit is within 1.4 ms of one reading or the other, so the')
R['table1-passive-over-active']['reason']+=' (Problem 12, does not affect a conclusion) In the claims file, GROUP MAPS says reading (b) "is run and shown", which the deposit does not allow. Cell 5 says so.'
R['table1-passive-over-active']['response']+=' The notebook and the deviations say that reading (b) cannot be run; the claims file is not changed.'
rep(V,'reviewed',' Its report is',' It could not check the preprocessing, the group model, the cluster-extent simulation and the eigenvariate extraction, which need participant-level images, nor the contents of the zips beyond the .nii names, the column codes and slope definition cited from readme.pdf, the partial test of active over passive, or the author\'s stated outcomes. Its report is')
fit='No change.'
res=[
('fig3b-threshold-agency','Cell 24: 228.80 and 183.10 ms, F = 20.7625, p = .0002. (Round-1 point 4) Refit (b) F values outside tolerance, resolved as disclosure (cells 28 and 32). The authors\' fitting options remain unknown. (Point 11) Resolved. Cell 1 prints 4.3, and the port is listed as a deviation.','No change. A finding asks the authors for their fitting options.'),
('fig3b-threshold-agency-self','Cell 24: 222.88 and 184.63 ms, F = 7.524, p = .0119.',fit),
('fig3b-threshold-agency-other','Cell 24: 234.72 and 181.56 ms, F = 23.599, p = .0001.',fit),
('threshold-no-hand-identity-effect','Cell 24: p = .671.',fit),
('threshold-no-interaction','Cell 24: p = .332, -14.92 ms.',fit),
('slope-no-effects','Yes, with the stated caveat. Cell 38: deposited p = .398, .125, .320; refit (b) standard deviation, hand identity p = .048. The result for hand identity depends on how the asymptotes are treated. Only the authors can settle this, and the record asks them. (Section 2, item 5) Finding 5 says "in 1/ms, as the record\'s readme says". The printed readme line gives the definition but no unit. The unit is supported by the refits in cell 19.','Outcome kept with its caveat. The finding and the notebook text after the refits now say that the readme gives the definition without a unit and that the refits show it is per ms.'),
('movement-duration-no-difference','Cell 41: p = .820 on valid trials, .833 on all logged durations. (Section 2, item 3) "The readme says such trials were kept": cell 4 prints only the start of that sentence, "These trials were", and cuts off the rest. The claim may be true, but no output shows it. (Item 4) The readme lines in cell 4 name sections 2.4, 2.6 and 3.1 but no file or session. The exact match and the missing duration column in the preparatory file (cell 41) do support the conclusion. (Item 7) The all-durations values are called "the printed ones". The notebook has t = -0.214 and the paper prints 0.214. Only the order of subtraction differs.','The data check now prints the readme passages in full. They name the raw file of the fMRI session as the one used to investigate movement durations, and say that trials with a registered movement but no logged duration were "not excluded". The conclusion and the notes use that wording and give the difference in the sign of t.'),
('ownership-rating-self-higher','Cell 45: 7.609 and 4.826, t = 3.959, p = .0007.',fit),
('tables1-hands-distinguishable','Cell 45: 2.739 and 1.696.',fit),
('prep-threshold-no-effects','Cell 49: p = .201, .390, .177.',fit),
('prep-slope-no-effects','Cell 50: p = .362, .157, .184.',fit),
('figs1-prep-threshold-direction','Cell 49: 201.3 and 184.1 ms.',fit),
('table1-passive-over-active','Cell 53: four clusters and both extra maxima, all exact. (Section 2, item 1) The README\'s "every row of Tables 1, 2 and S2 against the maps and the AAL atlas" is not supported. Cell 8 checks 73 rows and leaves out the Self > Other row of Table 1, which has no map. The map claims show that the deposited maps match the tables. They do not test the group analysis. The notebook, README and record all say so.','The README now says that the 73 rows with a deposited map were checked, all but the self over other row.'),
('passive-over-active-visual-areas','Yes, at the margin as stated. Cell 57: 14 of 14 regions, left cuneus 1 voxel. The outcome rests on one voxel and on the criterion counting any voxel.','No change; the conclusion, summary, README and notes say so.'),
('table1-active-over-passive-none','Cell 61: largest computable T is 2.805; most of the brain is undetermined. The new partial test (cells 60 to 62) is sound. The fit error is 1.7e-06 across 1,742 voxels, and it holds when fitted on one half and checked on the other. The coefficients 1.0854 and 1.1003 imply a correlation of about 0.58 between the two condition estimates. This is a possible value and explains why the 1/√2 approximation I suggested gave T values that were too small. Blocked remains the right outcome.',fit),
('table1-other-over-self','Cell 66: three clusters exact; 52, 12 and 7 voxels in the named regions.',fit),
('table1-self-over-other','Cell 14: no such map, and no negative values in the reverse map.',fit),
('table2-interaction-parietal','Cell 70: three clusters exact.',fit),
('table2-interaction-frontal','Cell 70: four clusters exact.',fit),
('table2-interaction-temporal','Cell 70: T = 4.17, 89 voxels.',fit),
('interaction-not-in-sensory-areas','Cell 73: 0 of 39 maxima in a sensory region. (Section 2, item 6) "Two voxels of one cluster": cell 73 prints the two voxels but not which cluster or clusters they belong to.','The cell now prints their positions and cluster. Both belong to the right angular cluster (173 voxels, peak at 58, -62, 30), and the conclusion and notes name it.'),
('fig5b-interaction-pattern','Cell 77: 8 of 8 clusters. The two eigenvariate assumptions the claims file asks for are stated in cell 76 and in the record. The outcome does not depend on them, because the authors\' own extracted values are used.',fit),
('figs2-overlap-with-agency','Cell 81: seven of seven within tolerance.',fit),
('figs2-no-overlap-with-other-over-self','Cell 84: 0 shared voxels.',fit),
('tables2-precentral-over-baseline','Cell 88: T = 12.77 and 12.95 at the printed voxels.',fit)]
assert [r[0] for r in res]==[o['claim'] for o in d['outcomes']]
d['verifications'].append({'date':'2026-12-27','kind':'agent','by':V['by'],
 'reviewed':"Round 2. The full executed notebook, with its conclusions and summary, the README, the attempt record, the claims file and the verifier's round-1 report. The verifier checked printed outputs only and did not re-run the notebook. It agreed with all 25 outcomes and found that no outcome is marked as assumed, correctly. It found seven sentences that the outputs did not support, none affecting an outcome, and no misreading of the paper in the claims file in the passages it checked. No finding is rated critical, and it would not rate any so; it found the three severities given correct. Two of its remarks belong to no claim. The README gave the run time as about five minutes, and it is about three (corrected there and in entry.yaml). The 83-voxel extent of finding 1 was printed in another cell than the one the finding names, and the p-values of finding 4 likewise (the first cell now prints the map headers, and finding 4 names the claim that shows its p-values). It also noted that the round-1 record left out the 1.4 ms detail, the remark on GROUP MAPS and the list of what it could not check, which are now added there. Cell numbers are those of the notebook it was given. Its report is transcripts/uhlmann-2020/verifier-2-report.md.",
 'results':[{'claim':c,'agrees':True,'outcome':O[c]['outcome'],'reason':r,'response':a} for c,r,a in res]})
open(f,'w').write(dump(d))
E
$P -c "import yaml" 2>/dev/null || P=python3; $P $TMPDIR/e3.py && git diff --stat && sed -n '/BY_NONE/p' /dev/null; date -u
time python tools/entry.py all entries/uhlmann-2020 2>&1 | tail -20
```

```
roundtrip identical: True
 attempts/uhlmann-2020-01.yaml                     | 216 ++++++++++++++++++++--
 entries/uhlmann-2020/README.md                    |   5 +-
 entries/uhlmann-2020/entry.yaml                   |   2 +-
 entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb |  39 +++-
 4 files changed, 232 insertions(+), 30 deletions(-)
Sun Dec 27 02:20:37 UTC 2026
[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/uhlmann-2020/.venv/lib/python3.13/site-packages/fsspec/asyn.py:59[39m, in [36m_runner[39m[34m(event, coro, result, timeout)[39m
[32m     57[39m     coro = asyncio.wait_for(coro, timeout=timeout)
[32m     58[39m [38;5;28;01mtry[39;00m:
[32m---> [39m[32m59[39m     result[[32m0[39m] = [38;5;28;01mawait[39;00m coro
[32m     60[39m [38;5;28;01mexcept[39;00m [38;5;167;01mException[39;00m [38;5;28;01mas[39;00m ex:
[32m     61[39m     result[[32m0[39m] = ex

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/uhlmann-2020/.venv/lib/python3.13/site-packages/fsspec/implementations/http.py:460[39m, in [36mHTTPFileSystem._info[39m[34m(self, url, **kwargs)[39m
[32m    457[39m     [38;5;28;01mexcept[39;00m [38;5;167;01mException[39;00m [38;5;28;01mas[39;00m exc:
[32m    458[39m         [38;5;28;01mif[39;00m policy == [33m"[39m[33mget[39m[33m"[39m:
[32m    459[39m             [38;5;66;03m# If get failed, then raise a FileNotFoundError[39;00m
[32m--> [39m[32m460[39m             [38;5;28;01mraise[39;00m [38;5;167;01mFileNotFoundError[39;00m(url) [38;5;28;01mfrom[39;00m[38;5;250m [39m[34;01mexc[39;00m
[32m    461[39m         logger.debug([33m"[39m[33m"[39m, exc_info=exc)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
f='entries/uhlmann-2020/uhlmann.py';s=open(f).read()
a='''def read_bytes(url):
    with fsspec.open(url, block_size=2**20) as f:
        return f.read()
'''
b='''def read_bytes(url, tries=5):
    """The whole file. A failed request is repeated, as the hosts refuse some when busy; the last failure is raised."""
    for left in reversed(range(tries)):
        try:
            with fsspec.open(url, block_size=2**20) as f:
                return f.read()
        except OSError:
            if not left:
                raise
            time.sleep(10)
'''
assert s.count(a)==1
s=s.replace(a,b).replace("import os\nimport zipfile","import os\nimport time\nimport zipfile")
open(f,'w').write(s)
E
(time python tools/entry.py all entries/uhlmann-2020) > $TMPDIR/all.txt 2>&1 &
git diff | grep '^+' | grep -n -i '—\|\brather\b' ; ls tests tools | head -60
wait; tail -15 $TMPDIR/all.txt; date -u
```

```
tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
[... 56 more lines not kept]
```

**Agent**

The metadata request raises `OSError`, but the download itself raises aiohttp's own error, which my retry didn't catch. I'll catch both.

**Agent calls Bash**

```bash
cat > $TMPDIR/e4.py <<'E'
f='entries/uhlmann-2020/uhlmann.py';s=open(f).read()
for a,b in (("        except OSError:\n","        except (OSError, aiohttp.ClientError):\n"),("import fsspec\n","import aiohttp\nimport fsspec\n")):
    assert s.count(a)==1; s=s.replace(a,b)
open(f,'w').write(s)
E
python3 $TMPDIR/e4.py; cat entries/uhlmann-2020/requirements.in; grep -n "^aiohttp==" entries/uhlmann-2020/requirements.lock.txt
(time python tools/entry.py all entries/uhlmann-2020) > $TMPDIR/all.txt 2>&1 ; tail -8 $TMPDIR/all.txt; date -u
```

```
aiohttp
fsspec
joblib
matplotlib
nibabel
numpy
pandas
psignifit
pypdf
requests
scipy
7:aiohttp==3.14.5 \
Installed kernelspec registry-uhlmann-2020 in executed/uhlmann-2020/.venv/share/jupyter/kernels/registry-uhlmann-2020
0 error(s)
pass  reproduce_uhlmann_2020.ipynb  (242 s)

real	4m17.476s
user	13m53.306s
sys	0m41.766s
Sun Dec 27 02:26:02 UTC 2026
```

**Agent**

The run passes in 242 s, so "about three minutes" is a little low. I'll compare every output with the previous run before correcting that wording.

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json
nb=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))['cells']
txt=lambda i:'\n'.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in nb[i].get('outputs',[]))
print(txt(4)[-1500:]);print(txt(14)[-900:]);print(txt(19)[:120]);print(txt(24)[:900]);print(txt(38)[1200:2900]);print(txt(41)[-420:]);print(txt(45)[:900]);print(txt(49)[:900]);print(txt(61)[:1500]);print(txt(73)[-330:]);print(txt(77)[:1200]);print(txt(81)[:900]);print(txt(84)[:300]);print(txt(88)[:500])
for i in(42,74): print(''.join(nb[i]['source']))
print('errors',[i for i,c in enumerate(nb) for o in c.get('outputs',[]) if o['output_type']=='error' or o.get('name')=='stderr'])
E
python3 $TMPDIR/show.py; grep -n "def .*hash\|README\|inputs_hash" tools/entry.py | head -20
H1=$(python tools/entry.py hash entries/uhlmann-2020)
sed -i 's/It takes about three minutes, most/It takes three to four minutes, most/' entries/uhlmann-2020/README.md
sed -i 's/runtime_minutes: 3$/runtime_minutes: 4/' entries/uhlmann-2020/entry.yaml
python3 - <<'E'
import yaml
f='attempts/uhlmann-2020-01.yaml';d=yaml.safe_load(open(f));v=d['verifications'][1]
a='and it is about three (corrected'
assert a in v['reviewed'];v['reviewed']=v['reviewed'].replace(a,'and it is three to four (corrected')
open(f,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
echo $H1; python tools/entry.py hash entries/uhlmann-2020; cat executed/uhlmann-2020/.clean-run.json
```

```
ur own hand? 1 (very weak) – 10
     otherHandSelf: How much did you feel that you were seeing your own hand during trials with the other hand? 1 (very weak) – 10
     handsDistinguish: How difficult was it to distinguish your own hand from the other hand? 1 (very easy) – 10 (very difficult)
'trial was':
    7 excluded trials 0 = trial was valid
    1 = trial was excluded from further analyses
    9 excluded trials 0 = trial was valid
'th:':
     th: 50% delay detection threshold
'sl:':
     sl: slope of the psychometric function at the 50% detection threshold
'eigenvariates contains':
    eigenvariates contains eigenvariates extracted from the clusters specified in the file name.

Passages in full:
2_fMRI_session
    behavioral_data
    behavioral_raw_data_fMRI_session.txt contains raw data from the fMRI session that were used to fit the psychometric functions and to
    investigate movement durations, as reported in sections 2.4, 2.6, and 3.1:

[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/uhlmann-2020 > $TMPDIR/all.txt 2>&1 &
git diff attempts entries/uhlmann-2020/README.md entries/uhlmann-2020/entry.yaml | grep '^[+-]' | head -110
git diff | grep '^+' | grep -c -i '—\|\brather\b'
python -m pytest -q tests/test_readme_row.py tests/test_replicates.py 2>&1 | tail -3
wait; tail -4 $TMPDIR/all.txt; python tools/entry.py hash entries/uhlmann-2020; grep '"hash"' executed/uhlmann-2020/.clean-run.json
python3 $TMPDIR/show.py | grep -n "fits (\|errors\|2.805\|173 voxels\|4.3910\|p = 0.833"
python tools/entry.py check entries/uhlmann-2020; git status --short | grep -v '^??'; date -u
```

```
--- a/attempts/uhlmann-2020-01.yaml
+++ b/attempts/uhlmann-2020-01.yaml
-    and passive 1,239 ms, t(22) = -0.214, p = .833, d = -0.045, which are the printed values. 120 of 2,208
-    trials have no logged duration, 109 of them not marked as excluded; the readme says such trials were
-    kept.
+    and passive 1,239 ms, t(22) = -0.214, p = .833, d = -0.045, which are the printed values except for
+    the sign of t (the paper prints 0.214), which depends only on the order of subtraction. 120 of 2,208
+    trials have no logged duration, 109 of them not marked as excluded; the readme says that trials with
+    a registered movement and no logged duration were not excluded.
-    session, cannot be. The readme says the fMRI file is the one behind the durations of the paper's section
-    2.4.
+    session, cannot be. The readme says that the raw file of the fMRI session was used to investigate
+    movement durations, as reported in sections 2.4, 2.6 and 3.1 of the paper, and the preparatory file
+    has no duration column.
-    of one cluster reach into the right middle occipital region, with a largest T of 3.298. The largest
-    T elsewhere in the sensory regions is below 3.185 and not in the file. One local maximum is in the
-    right superior temporal gyrus (64, -4, -10, T = 3.34), as Table 2 lists.
+    of the right angular cluster (173 voxels, peak at 58, -62, 30) reach into the right middle occipital
+    region, with a largest T of 3.298. The largest T elsewhere in the sensory regions is below 3.185 and
+    not in the file. One local maximum is in the right superior temporal gyrus (64, -4, -10, T = 3.34),
[... 112 more lines not kept]
```

**Agent**

## Round 2 revision of `uhlmann-2020-01`

**Outcomes:** nothing changed: 23 claims are reproduced and 2 are blocked (`data_missing`). The verifier agreed with all 25, so nothing is proposed for a third round. The full run passes with 0 errors, and the conclusions I changed match the new outputs.

**Corrected or added, following the report**
- **README, tables checked:** it now says 73 rows were compared with a deposited map. The Self > Other row of Table 1 is left out because it has no map.
- **README, run time:** it now says three to four minutes, not five. The last two runs took 242 s and 260 s, so a slow run can go slightly over.
- **Movement durations:** the notebook now prints the readme passages in full.
    - They name the fMRI session's raw file as the source of the durations. They also say trials with a movement but no logged duration were not excluded.
    - The notebook and notes also say that t differs from the paper's only in sign, because of the order of subtraction.
- **Slope unit (finding 5):** the finding and notebook now say the readme gives no unit, and that the refits show it is per ms.
- **Interaction in sensory areas:** the notebook now shows that the two voxels in the right middle occipital region belong to the 173-voxel right angular cluster.
- **Findings 1 and 4:** finding 1's cell now prints the map headers with the 83-voxel extent. Finding 4 now says where its p-values are shown.
- **Attempt record:** round 2 is recorded claim by claim. I also added the three round-1 details the verifier said were missing.

**One change the report did not ask for:** GitHub refused the brain atlas download several times with temporary 503 errors, which made two full runs fail. The loader in `uhlmann.py` now tries up to five times, then raises the error.

**Not done, and why**
- **Critical findings:** no `findings` review is recorded for the round, because no finding is rated critical.
- **Question for a reader:** none was added, because the verifier found no place where the claims file misreads the paper. Its remark that reading (b) of the group model "is run and shown" stays as written. The notebook and record say that reading cannot be run on this deposit.
- **Still open:** only the authors can say how they treated the asymptotes in the psychometric fits. That decides whether hand identity affects the slopes in the refits (p = .086 or .048), and the record asks them.
- **Repository unit tests:** I tried two of the test files, but `pytest` is not installed here, so they did not run. The entry's own checks did.

## End of run

18 turns, 13 minutes, $1.46 at API prices, result: success.
