# eichert-2020 · author-revise-2 · run 53069779190

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/eichert-2020/verifier-2-report.md; ls -R entries/eichert-2020 | head -80; ls paper questions transcripts/eichert-2020; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/079b91cf-ec8c-45bb-ae4e-0c8390585219/tool-results/bsrl7zddb.txt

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
Fri Jan  1 01:50:23 UTC 2027
# Verifier report, round 2: Eichert et al. 2020, `eichert-2020-01`

Cell numbers are 0-based indices in the notebook as handed over this round. I did not download the data or re-run the notebook.

The claims file has 41 claims, and the attempt record has one outcome for each, in the same order:

| Outcome | Claims |
|---|---|
| reproduced | 28 |
| partially reproduced | 7 |
| not reproduced | 4 |
| blocked | 2 |

The README table and the notebook summary agree with the record on all 41.

## 1. Outcomes and assumptions

**I agree with all 41 outcomes.** None has changed since round 1. These depend most on a choice or a narrow margin:

[... 518 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 150,
 "limit": 350
}
```

```
150	     4). Whether the dataset holds those data is the author's to find.
151	   - `depends_on`: the claims whose result this one uses, such as the cells
152	     another claim selects.
153	   - `datasets`: only when the paper is tested on more than one dataset (its
154	     `papers/datasets/<paper>.yaml` lists several): the folder names of the
155	     ones the claim rests on. With one dataset, leave it out; every claim
156	     rests on it. A claim on data in none of them is `data: elsewhere`, or
157	     rests on a dataset listed as not available.
158	   - A paper that reuses its datasets (`relation: reuses` in
159	     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
160	     its own findings, from its analysis of those data. Its findings on
161	     recordings of its own, or on other data, are `data: elsewhere` when they
162	     are public and blocked as `data_missing` when not; the claims the
163	     reused dataset can test are the ones the attempt is about.
164	
165	### 4. Data from outside the paper's own recordings
166	
167	Say, for each claim, what data the paper's test uses (`data`, above). When the
168	paper relies on outside data (a model, a reference dataset, measurements of
169	the same cells made by another method), or deposited part of its data in
[... 330 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 500,
 "limit": 320
}
```

```
500	was kept, so a session that changes nothing in the entry need not run it
501	again. Any edit to the entry makes the next `run` a real one.
502	
503	### 5. Record the attempt
504	
505	Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.
506	
507	- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
508	  the pinned `version`, its `doi` where the archive gives one, and
509	  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
510	  `reuses`). Use as many of the paper's datasets as can be loaded.
511	- **`missing_datasets`**: each dataset the paper's claims rest on that this
512	  attempt could not use, with `archive` and `id` where it has them, and
513	  `why` (not in any open archive, not yet converted, unreadable). A missing
514	  dataset does not stop the attempt: test what the others allow, and block
515	  each claim that needs a missing one with `dataset_missing`. The site flags
516	  the attempt, so that a later one can add the dataset.
517	
518	- **One outcome per claim**, including blocked ones. The outcome describes the
519	  result, not the method:
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/eichert-2020/README.md entries/eichert-2020/entry.yaml; git grep -l "eichert-2020-01"; find . -path ./.git -prune -o -name "*eichert*" -print; wc entries/eichert-2020/*; cat questions/README.md; df -h .; free -g; nproc; ls -la
```

```
# Eichert, Papp, Mars & Watkins (2020) from OpenNeuro ds002634

Tests the findings of [Eichert et al. (2020)](https://doi.org/10.1093/cercor/bhaa182) on [OpenNeuro
ds002634](https://openneuro.org/datasets/ds002634/versions/3.0.0), snapshot 3.0.0. The dataset holds
the BOLD runs of 20 subjects in two vocal tasks and the group maps, individual peaks and
microstructure maps the authors made from them.

| Claim | What it states | Outcome |
|---|---|---|
| audio-compliance | All subjects vocalized in the conditions that called for it and were silent in the others, in both vocal tasks. | Blocked: data missing |
| fig1c-four-breathing-cycles | In every condition of both tasks, four breathing cycles are visible in the 22 s of instructed breathing. | Reproduced |
| fig1c-breathing-shape | Breathing traces were similar in shape and variability across conditions, with some differences. Exhalation was more gradual in vowel production than in the other conditions of the basic localizer, and more gradual in the syllable task than in the basic localizer. | Not reproduced |
| fig2a-vocalization-two-regions | Vocalization, with breathing and articulation controlled, activates two separate regions of the somatomotor strip in both hemispheres, one dorsal in the central sulcus and one more anterior and ventral. | Reproduced |
| tables1-vocalization-peaks | The group maxima for vocalization are at MNI (-40, -16, 36) and (43, -13, 38) dorsally and at (-58, -2, 18) and (60, -2, 16) ventrally. | Reproduced |
| fig2a-vocalization-auditory | Vocalization also activates parts of the superior temporal gyrus, presumed to reflect hearing one's own voice. | Reproduced |
| fig2a-articulation-midportion | Supralaryngeal articulation activates the midportion of the central gyrus, with maxima at MNI (-50, -12, 32) and (54, -2, 32). | Reproduced |
| fig2b-articulation-overlap | Vertices in the midportion of the central sulcus are activated during articulation in 19 of 20 subjects. | Reproduced |
| fig
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/eichert-2020-01.yaml; head -c 48000 attempts/eichert-2020-01.yaml
```

**Agent calls Bash**

```bash
tail -c +48001 attempts/eichert-2020-01.yaml
```

```
(55,
    0, 43), 10 of 20 subjects).
  notebook: reproduce_eichert_2020.ipynb
  output: claim:figs1-vowel-gyral-is-breathing
- kind: paper_inconsistency
  about: paper
  statement: The Results call the effects of ROI and hemisphere stronger after the exclusion of thin maxima.
    The F value of hemisphere falls, from 43.54 to 20.81 in the paper and from 37.9 to 17.1 here.
  notebook: reproduce_eichert_2020.ipynb
  output: claim:clean-right-hemisphere-higher
- kind: paper_inconsistency
  about: paper
  statement: The Methods say that values were z-scored in each map and each ROI, which would set every
    ROI mean to zero and leave no ROI effect. The code z-scores within each map over all ROIs, and only
    that gives the published results.
- kind: code_mismatch
  about: paper
  statement: beh_breathing.py applies one block order of the syllable task to every subject. sub-06 has
    its own order (six blocks differ, and its BOLD fits its own events file better), so six of its breathing
    traces are averaged under the wrong condition. The effect on the group mean is small.
[... 346 more lines not kept]
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/079b91cf-ec8c-45bb-ae4e-0c8390585219/tool-results/bqelm6okk.txt

Preview (first 2KB):
 1150 10541 68562 attempts/eichert-2020-01.yaml
schema_version: 3
id: eichert-2020-01
datasets:
- archive: openneuro
  id: ds002634
  version: 3.0.0
  doi: 10.18112/openneuro.ds002634.v3.0.0
  relation: primary
paper: doi:10.1093/cercor/bhaa182
date: 2026-12-31
entry: eichert-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));want=set(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else None
for i,c in enumerate(nb['cells']):
    if want and i not in want: continue
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('--- OUT\n'+''.join(t))
E
python3 $TMPDIR/dump.py executed/eichert-2020/reproduce_eichert_2020.ipynb 0,1,2,7,8,12,23,24,59,60,61,62,84,85,86,87,88,89,90,91 > $TMPDIR/a.txt
python3 $TMPDIR/dump.py executed/eichert-2020/reproduce_eichert_2020.ipynb 97,98,99,103,104,105,106,107,133,134,135,136,137,138,139,140,141,142 > $TMPDIR/b.txt
python3 $TMPDIR/dump.py executed/eichert-2020/reproduce_eichert_2020.ipynb 29,95,96,142,143,144,145,146,147,148,149,150 > $TMPDIR/c.txt
wc $TMPDIR/*.txt; ls -la executed/eichert-2020; git status --short; python3 -c "
import json
for i,(a,b) in enumerate(zip(json.load(open('executed/eichert-2020/reproduce_eichert_2020.ipynb'))['cells'],json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb'))['cells'])):
  if a['source']!=b['source']: print('diff',i)"
```

```
428  4506 34286 /tmp/claude-1001/a.txt
  384  4687 33195 /tmp/claude-1001/b.txt
  336  4227 29213 /tmp/claude-1001/c.txt
 1148 13420 96694 total
total 3260
drwxr-xr-x 3 runner runner    4096 Jan  1 01:20 .
drwxr-xr-x 3 runner runner    4096 Jan  1 01:50 ..
-rw-r--r-- 1 runner runner     319 Jan  1 01:20 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 00:52 .venv
-rw-r--r-- 1 runner runner 3315074 Jan  1 01:20 reproduce_eichert_2020.ipynb
-rw-r--r-- 1 runner runner     173 Jan  1 01:20 result.json
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/a.txt
```

```
##### 0 markdown None
# Reproducing Eichert et al. (2020) from OpenNeuro ds002634

**Paper.** Eichert N, Papp D, Mars RB, Watkins KE (2020). Mapping Human Laryngeal Motor Cortex during Vocalization.
*Cerebral Cortex*. [doi:10.1093/cercor/bhaa182](https://doi.org/10.1093/cercor/bhaa182). The claims file was written from the full
text in PubMed Central (PMC7610685) and the supplement; the same text was used here.

**Dataset.** [OpenNeuro ds002634](https://openneuro.org/datasets/ds002634/versions/3.0.0), snapshot 3.0.0
(doi:10.18112/openneuro.ds002634.v3.0.0). The text of the paper names no snapshot. 3.0.0 is the newest of the six published, and
the only one that holds the individual activation peaks, the ventral ROIs and the individual sulcal labels that several claims need. Files are read
into memory from the address OpenNeuro pins to the snapshot, never from the bucket's unversioned keys.

**What the dataset holds.** 20 subjects with T1w, T2w, diffusion and field map images, BOLD for the two vocal tasks and Biopac recordings (breathing
belt, scanner pulses). The authors also deposited their group maps, surface count maps, individual peak patches, native surfaces and
microstructure maps, and the value tables behind Figure 5. The hand localizer, the audio recordings and the raw multi-parameter mapping images are not in it.

**How claims are judged.** Where the authors deposited the map a criterion names, that map decides, since it is the output of the paper's own
method. The same claim is then tested on group maps made here from the raw BOLD, under both response functions of reading O1. Where nothing is
deposited, the raw data decide. FSL cannot be installed from PyPI, so the re-analysis uses Python and ANTs; `larynx.py` says where each parameter comes from.
Agreement with a deposited map shows that the paper matches its own files, not that the raw data lead to the finding by themselves. Each conclusion
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/a.txt;
```

```
aper. With the double gamma the counts are
8, 5, 6 and 3, also within tolerance. These use the authors' own sulcal labels. With the Destrieux central
sulcus the Methods name the counts are 7, 4, 5 and 3, and 8, 5, 6 and 3, which gives the same outcome. No lip
or tongue maximum is below threshold with the gamma response; with the double gamma 2 right lip and 1 right
tongue maxima are. The hand is not tested, as its task is not deposited.


##### 89 markdown None
### reliability-across-tasks

> "Reliability was high with a median distance across subjects of < 10 mm for the three ROIs in both hemispheres."

The central sulcus ROI is the authors' own sulcal label, or the Destrieux label carried over from the average surface. A variant starts from the deposited task 1 maximum.

##### 90 code ['claim:reliability-across-tasks']
w = REL.groupby(["sulcus", "hrf", "roi", "h"], sort=False).d.median().unstack([2, 3]).round(1); w["medians below 10 mm"] = (w < 10).sum(1).astype(str) + " of " + w.notna().sum(1).astype(str); print("Median geodesic distance between the tasks' maxima, mm:"); print(w.to_string())
m = REL[(REL.sulcus == "authors' sulcal labels") & (REL.hrf == "gamma")]; print("\nSubjects below 10 mm (gamma, authors' labels):", (m.d < 10).groupby([m.roi, m.h]).sum().to_dict()); print("Range:", m.groupby(["roi", "h"]).d.agg(["min", "max"]).round(1).to_dict("index"))
D = MAX[(MAX.sulcus == "authors' sulcal labels") & (MAX.hrf == "gamma") & MAX.dist.notna()].assign(roi=lambda d: d.roi.str.replace("_", " ")); j = m.merge(D[["s", "h", "roi", "dist", "z", "thr"]], on=["s", "h", "roi"])
print("\nMedian without the subjects whose task 1 larynx maximum (task 2 for the tongue) lies more than 10 mm from the authors':"); print(j[j.dist <= 10].groupby(["roi", "h"]).d.agg(["median", "size"]).round(1).to_string()); print("and only with maxima above the corrected threshold:"); print(j[j.z > j.thr].groupby(["roi", "h"]).d.agg(["median", "size"]).round(1).to_string())
--- OUT
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/b.txt
```

```
##### 97 markdown None
**Result: partially reproduced.** By the steepest gradient the right boundary is lower in 4 of 5 maps (MT 23
against 25 mm, R1 21 against 27, R2* 9 against 17, thickness 21 against 29) and higher in T1w/T2w (17 against
7 mm). By the half-way value it is lower in 2 of 5. The outcome depends on settings chosen here. Of 144
combinations of window width, labels, step, smoothing and upper limit, 99 give partially reproduced and 45 not
reproduced, and none reproduced. With the window widened from the central 95% of the subcentral label to 97.5%
or all of it, and nothing else changed, only 2 of 5 maps agree under each reading. Only R1 has the right
boundary lower under (a) in every combination. The outcome rests on an assumption: that the boundary is read
from a profile over the central 95% of the subcentral region's extent, with the opercular cortex below it and,
for thickness, without the precentral gyrus, because the paper places it by eye.


##### 98 markdown None
### fig4b-thickness-pattern

> "a prominent strip of low values (i.e., thinner cortex) can be observed at the posterior bank of the central sulcus ... Cortical thickness values are high ... in the anterior bank of the central sulcus and in the precentral gyrus"

##### 99 code ['claim:fig4b-thickness-pattern']
for h in "LR":
    ar = L.areas(h); t = GM["thickness"][h]; pre = A[h]["lab164"] == "G-precentral"; print(h, dict(posterior_3a_3b=round(float(t[np.isin(ar, [0, 1])].mean()), 2), anterior_4a_4p=round(float(t[np.isin(ar, [2, 3])].mean()), 2), precentral_gyrus=round(float(t[pre].mean()), 2)), "mm | by area", {n: round(float(t[ar == i].mean()), 2) for i, n in enumerate(("3a", "3b", "4a", "4p"))})
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/b.txt;
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/c.txt
```

```
0.184
ventral_larynx          0.194  0.174   0.184             NaN
  (a) mean distance to the others: {'dorsal_larynx': 0.135, 'lip': 0.118, 'tongue': 0.124, 'ventral_larynx': 0.184} | (b) most distant from each other ROI: {'dorsal_larynx': 'ventral_larynx', 'lip': 'ventral_larynx', 'tongue': 'ventral_larynx'}
Share of the distance that comes from each map: {'T1vsT2': 0.02, 'MT': 0.053, 'R1': 0.025, 'R2': 0.902}


##### 139 markdown None
**Result: reproduced.** The ventral larynx has the largest mean distance to the other ROIs (1.87 with the
hand, others 1.11 to 1.25; 1.84 without it, others 1.16 to 1.26) and is the most distant from each of them.
R2* makes up 90% of the distance between the two larynx regions, as the maps are not on one scale; without R2*
the order is the same.

##### 140 markdown None
### lda-larynx-accuracy

> "The mean performance accuracy of the classifier is 0.94 (while 0.5 indicates chance level performance)."

##### 141 code ['claim:lda-larynx-accuracy']
import zlib
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
[... 26 more lines not kept]
```

```
##### 29 markdown None
**Result: reproduced.** In the authors' map both hemispheres have a suprathreshold dorsal peak (z 4.14 left,
3.89 right) and a more anterior ventral peak (4.86 and 4.58) in different clusters, with the peaks nearest the
printed coordinates (reading b). With the highest voxel of the strip (reading a) the claim would be partially
reproduced, as the right dorsal maximum is on the precentral gyrus at (54, 8, 48) and the ventral one is not
anterior to it. From the raw BOLD alone, the gamma response gives the same two outcomes, and the double gamma
gives partially reproduced under both readings, because the left peaks join. The outcome rests on an
assumption: that a printed maximum is the local maximum nearest the printed coordinate (reading O2 b), because
the paper reports a dorsal and a ventral peak within one strip and does not say how it bounded the search.
This reading starts from the printed value and so favours a match.


##### 95 markdown None
### fig4c-boundary-more-ventral-right

> "this boundary is consistently more ventrally located in the right compared with the left hemisphere. ... The same hemispheric difference can be observed with the somatomotor boundary being located further ventrally in the right hemisphere."

The profile of each map runs along MNI z in 2 mm steps, over the strip and the opercular cortex below it, between the anterior and posterior
limits of the subcentral region. (a) is the steepest gradient between z = 0 and 32; (b) the lowest step of the strip still above the value halfway
between its interior (z above 30) and the cortex below (z 0 to 6). For thickness the strip is thinner than the cortex below, so the signs reverse, and the precentral gyrus is
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p attempts/eichert-2020-01.yaml
```

```
13 and 18.5 s. By subject, 15 to 20 of 20 traces per condition have exactly four peaks.
  deviations:
  - A peak needs a prominence of a tenth of the trace's range, a standard choice; the paper counts by
    eye.
- claim: fig1c-breathing-shape
  outcome: not_reproduced
  notebook: reproduce_eichert_2020.ipynb
  output: claim:fig1c-breathing-shape
  notes: Vowel production is not the most gradual condition of the localizer under either reading. Its
    steepest fall is 0.567 per s, against 0.502 (tongue), 0.549 (lip) and 0.665 (breathing only), and
    its fall lasts 3.67 s against 3.73 s for the tongue. The second difference holds under (a) only. All
    four syllable conditions fall less steeply than the localizer mean (0.474 to 0.536 against 0.571),
    but under (b) covert speech falls faster (3.43 s against 3.52 s). When each fall is divided by its
    own height, both differences hold (vowel 0.595, others 0.605 to 0.692), so what the paper saw may
    be the shape relative to its amplitude. Giving sub-06 the common block order, as the authors' code
    does, changes no comparison with the localizer mean. Neither difference holds under both readings,
    which the criterion asks for, so the claim is not partially reproduced either.
  deviations:
  - The paper judged the traces by eye. The two measures are those of the criterion; the amplitude-relative
    one is a variant chosen here.
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,800p attempts/eichert-2020-01.yaml
```

```
- -24
  notes: In the authors' maps both contrasts have local maxima exactly at the four printed places, all
    in left lobule VI, and the lip and tongue maxima (z -20) lie between them. The two maxima are in one
    cluster in every case, so the claim holds under reading (b) and not (a). The raw BOLD alone gives
    partially reproduced with either response function. All four maxima are within tolerance, but the
    tongue maximum, and with the double gamma the lip maximum too, is level with the dorsal larynx maximum
    (z -18) and not below it. The question is put to the authors in the findings.
  deviations:
  - The outcome is read from the group map the authors deposited (their FEAT and FLAME output); this entry's
    re-analysis from the raw BOLD replaces FSL by Python code and ANTs and is shown beside it.
  - Assumed that two representations means two local maxima in one cluster (reading b), because the authors'
    own maps have one cluster at the paper's threshold, so separate clusters cannot be what was meant.
  - The left cerebellum is taken from the Diedrichsen atlas.
  assumed: true
- claim: fig4a-ventral-larynx-variable
  outcome: partially_reproduced
  notebook: reproduce_eichert_2020.ipynb
  output: claim:fig4a-ventral-larynx-variable
  notes: By geodesic distance to the most central subject the left ventral larynx has the largest spread,
    14.1 mm, before the left lip at 13.0 mm. This uses the authors' distances in the FreeSurfer registration.
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/eichert-2020/reproduce_eichert_2020.ipynb 18,100,101,102,108,109,111,112,114,115,117,118,120,121,123,124,126,127,129,130,132 | cut -c1-1800; grep -n "GB\|maxrss\|def rss\|def pool_all\|Pool(" -n entries/eichert-2020/larynx.py
```

```
##### 18 code ['finding-mpm-subject']
from scipy.optimize import linear_sum_assignment
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(6) as ex: V = pd.DataFrame([r for o in ex.map(L.patches, SUBS) for r in o])
LAR = ["dorsal_larynx", "lip", "tongue", "ventral_larynx"]; MPM = ["T1vsT2", "MT", "R1", "R2"]
csv = L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals.csv"); print("Columns of mpm_ROIs_zvals.csv:", L.csv("derivatives/group/mpm/mpm_ROIs_zvals.csv").columns.tolist(), "| ROIs:", csv.roi.unique().tolist(), "| subjects:", csv.pos.nunique())
a = csv[csv.roi.isin(LAR)].pivot_table(index="pos", columns=["map", "roi", "h"], values="value"); v = V.pivot_table(index="s", columns=["map", "roi", "h"], values="value")[a.columns]
for m in MPM: v[m] = ((v[m] - v[m].values.mean())/v[m].values.std()).values
cost = ((a.fillna(0).values[:, None] - v.values[None])**2).mean(2); i, j = linear_sum_assignment(cost); ORDER = [int(v.index[x]) for x in j]
print("Subject of each block of rows:", ORDER); print("Subject with no rows:", sorted(set(SUBS) - set(ORDER)))
q = a.values.ravel(); w = v.values[j].ravel(); k = np.isfinite(q); print(f"Correlation of the table with the matched values {np.corrcoef(q[k], w[k])[0,1]:.3f}; in the order sub-01, sub-02, ... {np.corrcoef(q[k], v.values[:19].ravel()[k])[0,1]:.3f}")
second = np.sort(np.sqrt(cost), 1)[:, :2]; print("RMS difference, matched subject", second[:, 0].max().round(2), "at most; next best subject", second[:, 1].min().round(2), "at least")
OUT = sorted(set(SUBS) - set(ORDER)); csv["s"] = [ORDER[p] for p in csv.pos]
print("Microstructure maps deposited for the subject with no rows:", [n.split("/")[-1] for n in files if f"sub-{OUT[0]:02d}" in n and any(k in n for k in (".MT.", ".R1.", ".R2."))], "| README lines that mention an exclusion:", [l for l in L.get("README").decode().splitlines() if "exclu" in l.lower()])
full = {(m, r, h) for m in MPM for r in LAR for h in "LR"}; have = csv.groupby("s")[["map", "roi", 
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/eichert-2020.yaml'))
for c in d['claims']:
    if c['id'].startswith(('fig5','clean','lda','relia','figs1-vow')): print(c['id'],'|',c.get('criterion'),'\n')
E
grep -n "findings\|output\|tag" tools/entry.py | head -60; grep -rn "findings:" attempts/*.yaml -l | tail -3; grep -n "Round 2" attempts/*.yaml | head -3; cat schemas/attempt* | python3 -c "
import json,sys; s=json.load(sys.stdin); print(json.dumps(s,indent=0)[:200])"; ls schemas; cat executed/eichert-2020/.clean-run.json; git log -3 --format='%ad %s'
```

```
figs1-vowel-gyral-is-breathing | Vowel against rest and vowel against breathing only (task 2), judged in the right dorsal region under the two readings of figs1-breathing-dorsal-gyral. Reproduced when, under one of them, the precentral gyrus near (55, 0, 43) is active against rest and not against breathing only, and a sulcal peak within tolerance (O3) is active against breathing only. Partially reproduced when the gyral activity is weaker against breathing only but still above threshold. The paper contradicts itself here. The Results report gyral activity for this contrast in both the group map and the count map, and Table S1 puts its right dorsal maximum at (50, -6, 40). 

reliability-across-tasks | Geodesic distance on the native midthickness surface between the maxima of vocalization and vowel production (dorsal and ventral ROI) and of articulation and tongue movement (central sulcus ROI), maxima as in M5 (O4, O5). As in func_dist_reliability.py, it runs from the vertex of the task 1 maximum and is averaged over the patch of the task 2 maximum; the tongue sphere is masked out for the vocalization contrast only (func_ROIs.sh). Reproduced when all six medians are below 10 mm; partially reproduced when three to five are. 

fig5a-ventral-larynx-lower-myelin | Values at maxima (M5 to M7, O4 to O6), model of M8. Reproduced when the ROI effect has p < 0.001 and the ventral larynx is lower than each of the other three with Tukey-adjusted p < 0.001; partially reproduced when these hold at p < 0.05, or for two of the three. F is reported beside the paper's. 

fig5a-dorsal-larynx-like-articulators | A claim of absence, judged on the paper's test, the Tukey-adjusted pairs of the model in fig5a-ventral-larynx-lower-myelin (M8). The threshold is not printed; 0.05 is used, as the paper calls P = 0.08 not significant and P = 0.009 significant. Reproduced when none of the three pairs among dorsal larynx, lip and tongue has adjusted p < 0.05; not reproduced when any does. Estimate
[... 112 more lines not kept]
```

**Agent**

The report agrees with all 41 outcomes. What's left is wording fixes, plus a few outputs to add so the corrected statements have numbers behind them. I'm checking the helper code before I edit.

**Agent calls Bash**

```bash
sed -n 222,234p entries/eichert-2020/larynx.py; sed -n 325,420p entries/eichert-2020/larynx.py; python3 $TMPDIR/dump.py executed/eichert-2020/reproduce_eichert_2020.ipynb 3,10 | cut -c1-1500; grep -n "9 GB\|2.2 GB" -r entries/eichert-2020 | cut -c1-200; python3 - <<'E'
import json
for n in ('verifications',): pass
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['verifications'],indent=1))
E
grep -n "^- date" -A12 attempts/abramson-2023-01.yaml | sed -n 1,60p; grep -n "severity: critical" attempts/eichert-2020-01.yaml
```

```
for ax in range(3): good&=np.roll(mask,-1,ax)
    i0=vol[good]
    for ax in range(3):
        j=np.roll(vol,-1,ax)[good]; rho=np.einsum("ij,ij->j",W[:,i0],W[:,j]).mean(); ss.append(-1/(4*np.log(rho)))
    fw=np.sqrt(8*np.log(2)*np.array(ss)); return mask.sum()/np.prod(fw),fw
def zthr(R,p=.05):
    f=lambda z:R*(4*np.log(2))**1.5*(2*np.pi)**-2*(z*z-1)*np.exp(-z*z/2)-p
    return op.brentq(f,2.5,9)
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2)
def fieldmap(S,A_epi,shape):
    ph=nii(f"{S}/fmap/{S}_phasediff.nii.gz"); mg=nii(f"{S}/fmap/{S}_magnitude1.nii.gz")
    j=json.loads(get(f"{S}/fmap/{S}_phasediff.json")); dte=float(j["EchoTime2"])-float(j["EchoTime1"])
    p=np.squeeze(ph.get_fdata()); m=np.squeeze(mg.get_fdata()); m=m[...,0] if m.ndim==4 else m
def template():
    """MNI152NLin6Asym (FSL's MNI152) at 2 mm from TemplateFlow, by S3 object version"""
    m=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk")
    b=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL")
    return m,b
def _init(m,b,fl): _G.update(m=m,b=b); _F.update(fl)
def _anat(s):
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd $PWD; python3 - <<'E'
import yaml,difflib
t=open('attempts/eichert-2020-01.yaml').read(); d=yaml.safe_load(t)
for w in (100,105,108,110,115,120):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,sum(1 for l in difflib.unified_diff(t.splitlines(),o.splitlines(),lineterm='',n=0)))
E
grep -n "def pool_individual" -A45 entries/eichert-2020/larynx.py | cut -c1-260
sed -n 205,222p /dev/null; python3 $TMPDIR/dump.py entries/eichert-2020/reproduce_eichert_2020.ipynb 62,105,148 | head -40; cat transcripts/eichert-2020/author-revise-1-report.md
```

```
100 0
105 1043
108 1273
110 1269
115 1266
120 1244
551:def pool_individual(AN,R,At,workers=4):
552-    """returns three tables and the count maps on the 32k fs_LR mesh (native vertex nearest in MNI space; the registration
553-    spheres are not in the dataset)"""
554-    from concurrent.futures import ProcessPoolExecutor
555-    import multiprocessing as mp
556-    dm={h:nii(f"derivatives/group/anat/dorsal_mask_{h}.nii.gz") for h in "LR"}; b=nib.Nifti1Image(np.zeros((2,2,2),np.uint8),np.eye(4))
557-    with ProcessPoolExecutor(workers,mp_context=mp.get_context("spawn"),initializer=_init,initargs=(b,b,dict(_F))) as ex: O=list(ex.map(_ind,[(s,AN[s],R[s,"Factorial"],R[s,"ArtVoc"],At,dm) for s in sorted(AN)]))
558-    return [pd.DataFrame([r for o in O for r in o[i]]) for i in range(3)]+[{k:sum(o[3][k].astype(int) for o in O) for k in O[0][3]}]
559-
560-# ---------- breathing, microstructure, area labels
561-import pickle
562-import pandas.compat.pickle_compat as _pc
563-class _Safe(_pc.Unpickler):
564-    """a pickle can run code: only pandas and numpy classes are allowed"""
[... 99 more lines not kept]
```

**Agent**

The record round-trips through YAML cleanly, so I can edit it by script. First I'm making the code-cell changes and testing the ones that don't need the BOLD runs.

**Agent calls Bash**

```bash
cat > $TMPDIR/code_edits.py <<'E'
import json
P='entries/eichert-2020/reproduce_eichert_2020.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def sub(i,a,b,tag=None):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a)); C[i]['source']=s.replace(a,b).splitlines(True)
    if tag: C[i]['metadata']['tags']=C[i]['metadata'].get('tags',[])+[tag]
# memory of the workers
sub(1,'import time, warnings\n','import resource, time, warnings\n')
sub(1,'print(f"memory of this process {L.rss()} GB, {time.time()-started:.0f} s")',
 'w = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6; print(f"peak memory: this process {L.rss()} GB, the largest of the four workers {w:.2f} GB, so at most {L.rss() + 4*w:.1f} GB together; {time.time()-started:.0f} s")')
C[12]['metadata']['tags']=C[12]['metadata'].get('tags',[])+['finding-sub06-order']
# figs1: what each reading gives
sub(61,'''for c, what in (("vowel_rest", "against rest")''','''HT = {}
for c, what in (("vowel_rest", "against rest")''')
sub(61,'''    for k in (("deposited",) if c == "vowel" else ()) + ("gamma", "dgamma"):
        z = Z[c, k];''','''    for k in (("deposited",) if c == "vowel" else ()) + ("gamma", "dgamma"):
        z = Z[c, k]; HT["a", k, c] = z[inb][nearv].max()''' + ";")
sub(61,'''n = COUNT["R", k, c]; i =''','''n = COUNT["R", k, c]; HT["b", k, c] = n[near].max(); i =''')
sub(61,'''y = L.gii("derivatives/group/func/task/group_task-ArtVoc_vowel_count_R''','''print("Height on the gyrus, against rest then against breathing only, by reading and response:")
for r, lim in (("a", 3.5), ("b", 4)):
    for k in ("gamma", "dgamma"): u, w = float(HT[r, k, "vowel_rest"]), float(HT[r, k, "vowel"]); print(f"  ({r}) {k:7s} {u:.2f} then {w:.2f}: {'weaker' if w < u else 'not weaker'} against breathing only, {'still' if w > lim else 'not'} above threshold")
y = L.gii("derivatives/group/func/task/group_task-ArtVoc_vowel_count_R''')
# reliability: the variant that starts from the deposited maximum
C[90]['source']=(''.join(C[90]['source'])+'''
q = REL[(REL.sulcus == "deposited task 1 maximum") & (REL.hrf == "gamma")].merge(D[["s", "h", "roi", "dist"]], on=["s", "h", "roi"]).merge(m[["s", "h", "roi", "d"]], on=["s", "h", "roi"], suffixes=("", "_own")); q["start"] = np.where(q.dist > 10, "own maximum > 10 mm away", "own maximum within 10 mm")
print("\\nStarting from the authors' task 1 maximum in place of this entry's (gamma): median distance to the task 2 maximum found here, with the median from this entry's own task 1 maximum"); print(q.groupby(["roi", "h"])[["d", "d_own"]].median().round(1).to_string()); print("the same, split by how far this entry's own task 1 maximum is from the authors':"); print(q.groupby(["roi", "h", "start"]).agg(d=("d", "median"), d_own=("d_own", "median"), n=("d", "size")).round(1).to_string())''').splitlines(True)
# z-scores: do the maps move together
sub(104,'''def match(col):''','''e = j.pivot_table(index=["s", "h", "roi"], columns="map", values="diff"); print("Correlation between maps of the difference (table minus here), over maxima:"); print(e.corr().round(2).to_string())
def match(col):''')
# z-scoring per map and ROI, as the Methods say
C[106]['source']=(''.join(C[106]['source'])+'''
x = mpm(values()); x = x.assign(zs=x.groupby(["map", "roi"]).v.transform(lambda q: (q - q.mean())/q.std(ddof=0))); r = fit(x).anova(); print("z-scored within each map and each ROI, as the Methods say: F of ROI", f"{r.F['roi']:.2g}", "| ROI means", x.groupby("roi").zs.mean().abs().round(6).to_dict(), "| F of hemisphere", round(float(r.F["h"]), 2), "| of the interaction", round(float(r.F["roi:h"]), 2))''').splitlines(True)
C[106]['metadata']['tags']=C[106]['metadata'].get('tags',[])+['finding-zscore-scope']
# sub-19 dropped instead, for the two claims that had no such variant
C[120]['source']=(''.join(C[120]['source'])+'''
u = values([19]); u = u[(u["map"] == "thickness") & u.roi.isin(LAR[:3])]; print("Variant, sub-19 dropped instead: SD by ROI", u.groupby(["roi", "h"]).v.std().unstack().round(2).to_dict("index"), "| together", u.groupby("h").v.std().round(3).to_dict())''').splitlines(True)
C[138]['source']=(''.join(C[138]['source'])+'''
def order(D): return " > ".join(D.mean().sort_values(ascending=False).index)
print("Order of the mean distances, with R2*:", order(rdm(MPM, LAR)), "| without R2*:", order(rdm(MPM[:3], LAR)))
w = values([19], clean=True); w = w[w["map"].isin(MPM)].pivot_table(index=["s", "h", "roi"], columns="map", values="value")[MPM]; D = rdm(MPM, LAR); print("Variant, sub-19 dropped instead: (a)", D.mean().round(3).to_dict(), "| (b)", {r: D[r].idxmax() for r in LAR[:3]})''').splitlines(True)
ind=1 if raw.startswith('{\n "') else 2
open(P,'w').write(json.dumps(nb,indent=ind,ensure_ascii='\\u' in raw)+('\n' if raw.endswith('\n') else ''))
E
python3 $TMPDIR/code_edits.py && git diff --stat
cat > $TMPDIR/t.py <<'E'
import json,sys
sys.path.insert(0,'entries/eichert-2020')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb'))['cells']
import numpy as np,pandas as pd,larynx as L,warnings; warnings.filterwarnings('ignore')
pd.set_option("display.width",220)
SUBS=range(1,21); files=L.files()
g=globals()
import matplotlib.pyplot as plt
for i in (18,102,104,106,117,120,138,141): print('#####',i); exec(''.join(nb[i]['source']),g)
E
time PYTHONDONTWRITEBYTECODE=1 executed/eichert-2020/.venv/bin/python $TMPDIR/t.py > $TMPDIR/t.out 2>&1; grep -v "^ *[0-9]* [LR] \|^   *[LR]" $TMPDIR/t.out | cut -c1-400 | tail -130; date -u
```

```
entries/eichert-2020/reproduce_eichert_2020.ipynb | 37 +++++++++++++++++------
 1 file changed, 27 insertions(+), 10 deletions(-)

real	0m49.870s
user	0m50.660s
sys	0m1.834s
8  L lip            64     0.92 -2.12  1.03  -0.40     1.04 -2.06  1.15  -0.18  0.14
7  L ventral_larynx 34     0.47  0.64 -0.68   0.65     0.63  0.42 -0.73   0.70  0.14
3  L lip            78     1.35  0.50 -0.59   0.57     1.41  0.50 -0.33   0.66  0.14
6  L ventral_larynx 29    -0.58 -0.17 -1.01   1.15    -0.72 -0.21 -0.78   1.23  0.14
2  R lip            53    -1.13  0.58  0.33  -0.54    -0.97  0.63  0.46  -0.36  0.14
4  R dorsal_larynx  47     0.45  0.03 -0.61  -0.63     0.53  0.15 -0.46  -0.46  0.14
9  R lip            69    -0.59 -0.29 -1.19  -1.79    -0.54 -0.18 -1.13  -1.56  0.13
9  L tongue         47    -1.11 -0.42 -0.85  -1.18    -1.11 -0.33 -0.80  -0.94  0.13
     dorsal_larynx  63    -0.08  0.37 -0.70  -0.54     0.04  0.45 -0.59  -0.35  0.13
1  R lip            29    -0.20  0.41  1.19   0.42    -0.22  0.49  1.40   0.54  0.13
5  L lip            48    -2.13 -3.33  0.09  -0.01    -2.15 -3.21  0.09   0.20  0.12
7  L dorsal_larynx  32    -0.17  0.21  0.58   0.25    -0.05  0.28  0.39   0.33  0.12
1  R ventral_larynx 23    -0.65  0.60  0.28  -0.51    -0.80  0.60  0.40  -0.37  0.12
3  L dorsal_larynx  38     0.80  0.67 -0.29   0.11     0.89  0.73 -0.14   0.26  0.12
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mock.py <<'E'
import json,itertools,numpy as np,pandas as pd
nb=json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb'))['cells']
for i,c in enumerate(nb):
    if c['cell_type']=='code': compile(''.join(c['source']),f'cell{i}','exec')
r=np.random.default_rng(0); S=range(1,21)
REL=pd.DataFrame([dict(s=s,h=h,roi=o,sulcus=su,hrf=k,d=r.gamma(2,5)) for s in S for h in "LR" for su in ("authors' sulcal labels","deposited task 1 maximum","Destrieux") for k in ("gamma","dgamma") for o in ("dorsal larynx","ventral larynx","tongue") if not (su[0]=='d' and o=='tongue')])
MAX=pd.DataFrame([dict(s=s,h=h,roi=o,sulcus="authors' sulcal labels",hrf=k,dist=r.gamma(2,4),z=r.normal(7,2),thr=5.) for s in S for h in "LR" for k in ("gamma","dgamma") for o in ("dorsal_larynx","ventral_larynx","tongue","lip")])
exec(''.join(nb[90]['source']))
# the added height table of cell 61
s=''.join(nb[61]['source']); a=s.index('print("Height on'); b=s.index('y = L.gii'); HT={(x,k,c):v for (x,k,c),v in zip(itertools.product("ab",("gamma","dgamma"),("vowel_rest","vowel")),[3.82,4.49,3.81,4.33,7,7,7,5])}; exec(s[a:b]); print(s[:a])
E
executed/eichert-2020/.venv/bin/python $TMPDIR/mock.py | tail -50
sed -n 585,660p tools/entry.py; grep -n "def source_hash\|def entry_hash\|def .*hash" -A14 tools/entry.py | head -60
```

```
<string>:1: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
<string>:1: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
<string>:1: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. Use a full-length tuple key instead.
                  median  size
roi            h              
dorsal larynx  L     5.3    14
               R     7.2    19
tongue         L    13.9    14
               R     7.6    14
ventral larynx L    10.6    10
               R    10.5    13
and only with maxima above the corrected threshold:
                  median  size
roi            h              
dorsal larynx  L     5.3    20
               R     7.3    18
tongue         L    10.7    15
               R     8.1    18
ventral larynx L    12.0    16
               R    10.1    16
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "95%\|142\|fig4c" $TMPDIR/c.txt | head -5; python3 $TMPDIR/dump.py entries/eichert-2020/reproduce_eichert_2020.ipynb 142,97; sed -n 318,345p tools/entry.py; grep -n "proposed\|round" tools/entry.py | head -40
```

```
15:### fig4c-boundary-more-ventral-right
22:left out. These settings (the 95% window, the opercular labels, the limits on z and leaving out the precentral gyrus)
26:##### 96 code ['claim:fig4c-boundary-more-ventral-right']
90:##### 142 markdown None
222:| fig4c-myelin-maps | deposited average maps | reproduced |

##### 97 markdown None
**Result: partially reproduced.** By the steepest gradient the right boundary is lower in 4 of 5 maps (MT 23
against 25 mm, R1 21 against 27, R2* 9 against 17, thickness 21 against 29) and higher in T1w/T2w (17 against
7 mm). By the half-way value it is lower in 2 of 5. The outcome depends on settings chosen here. Of 144
combinations of window width, labels, step, smoothing and upper limit, 99 give partially reproduced and 45 not
reproduced, and none reproduced. With the window widened from the central 95% of the subcentral label to 97.5%
or all of it, and nothing else changed, only 2 of 5 maps agree under each reading. Only R1 has the right
boundary lower under (a) in every combination. The outcome rests on an assumption: that the boundary is read
from a profile over the central 95% of the subcentral region's extent, with the opercular cortex below it and,
for thickness, without the precentral gyrus, because the paper places it by eye.


##### 142 markdown None
**Result: reproduced.** On the data it was fitted to, the classifier is right for 57 of 67 maxima, 0.851, just
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
for c in yaml.safe_load(open('claims/eichert-2020.yaml'))['claims']:
    if c['id'] in('maxima-below-threshold','fig4a-ventral-larynx-variable'): print(c['id'],c['criterion'],'\n')
E
python3 $TMPDIR/dump.py entries/eichert-2020/reproduce_eichert_2020.ipynb 32,47,48,91 | head -40
python3 - <<'E'
import json
P='entries/eichert-2020/reproduce_eichert_2020.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def add(i,t): C[i]['source']=(''.join(C[i]['source'])+'\n'+t).splitlines(True)
add(123,'''print("Variant, sub-19 dropped instead, estimated means, mm:", {r: round(TH["variant: sub-19 dropped instead"].emm(roi=r), 3) for r in LAR})''')
add(129,'''print("Variant, sub-19 dropped instead: largest adjusted p of the three pairs with the ventral larynx", f"{CLEAN['variant: sub-19 dropped instead'].pairs('roi').query('b == \\'ventral_larynx\\'')['p (Tukey)'].max():.2g}", "| other ROI minus ventral larynx", CLEAN["variant: sub-19 dropped instead"].pairs("roi").query("b == 'ventral_larynx'")["a - b"].round(2).tolist())''')
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
E
git diff --stat
sed -i 's/for i in (18.*/for i in (18,102):  exec("".join(nb[i]["source"]),g)\nFULL=CLEAN={"this entry": fit(mpm(values(clean=True))), "authors'"'"' z-scores": fit(csv_clean), "variant: sub-19 dropped instead": fit(mpm(values([19], clean=True)))}\ndef term(M,t): pass\nfor i in (123,129): print("##",i); exec("".join(nb[i]["source"]),g)/' $TMPDIR/t.py
time PYTHONDONTWRITEBYTECODE=1 executed/eichert-2020/.venv/bin/python $TMPDIR/t.py 2>&1 | grep -A3 "##\|sub-19\|Error"; git status --short entries
```

```
fig4a-ventral-larynx-variable Maxima as in M5 (O4, O5), on the 32k fs_LR surface. The paper judged the spread by eye. Readings of spread are (a) the mean geodesic distance of the maxima to their central vertex on an average midthickness surface and (b) the mean distance to their centroid in MNI space. Reproduced when, under both, the left ventral larynx has the largest spread of all ROIs and hemispheres; partially reproduced when the ventral larynx has the largest spread in one hemisphere only or under one reading. The ventral ROI is wider than the dorsal one, which can itself widen the spread. 

maxima-below-threshold Maxima as in M5 (O4, O5), each compared with the subject's corrected threshold (M4). The tolerance is 10% of the 20 subjects counted. Reproduced when all counts are within tolerance; partially reproduced when at least three are. If the hand task is not in the dataset, the four larynx counts are judged and the hand is reported as not tested. No lip or tongue maximum is listed as below threshold, which is checked and reported. 


##### 32 markdown None
**Result: reproduced.** Under reading (b) the maxima are at (-40, -14, 38), (42, -12, 38), (-58, -2, 18) and
(58, -4, 16), all within 5 mm on every axis, and all four are within tolerance in both re-analyses from the
raw BOLD too. Under reading (a), the highest voxel of the strip, 3 of 4 match in the authors' map and 2 of 4
in each re-analysis, which would be partially reproduced. Limiting the dorsal search to the central sulcus,
where the Results place the region, gives 4 of 4 in the authors' map, but in the re-analyses the right dorsal
maximum is then 7 mm off. The outcome rests on an assumption: that a printed maximum is the local maximum
nearest the printed coordinate (reading O2 b), because the paper reports a dorsal and a ventral peak within
one strip and does not say how it bounded the search. This reading starts from the printed value and so
favours a match.


##### 47 markdown None
**Result: repr
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import json,re,textwrap,yaml
P='entries/eichert-2020/reproduce_eichert_2020.ipynb'; Y='attempts/eichert-2020-01.yaml'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']; d=yaml.safe_load(open(Y).read())
O={o['claim']:o for o in d['outcomes']}; F=d['findings']; R1={r['claim']:r for r in d['verifications'][0]['results']}
def flat(s): return re.sub(r'\s+',' ',s).strip()
def once(s,a,b): assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
def wrap(s,**k): return textwrap.fill(s,110,break_long_words=False,break_on_hyphens=False,**k)
def cell(i,pairs):
    s=flat(''.join(C[i]['source']))
    for a,b in pairs: s=once(s,a,b)
    C[i]['source']=wrap(s).splitlines(True)
def both(i,claim,pairs):
    cell(i,pairs)
    for a,b in pairs: O[claim]['notes']=once(O[claim]['notes'],a,b)
def bullet(start,new=None,pairs=()):
    """replace one bullet of the summary"""
    parts=re.split(r'(?m)^(?=- |\*\*|\|)',''.join(C[148]['source'])); hit=[k for k,p in enumerate(parts) if flat(p).startswith('- '+start)]; assert len(hit)==1,(start,len(hit))
    k=hit[0]; s=flat(parts[k])
    for a,b in pairs: s=once(s,a,b)
    tail='\n\n' if parts[k].endswith('\n\n') else '\n' if parts[k].endswith('\n') else ''
    parts[k]=wrap(new or s,subsequent_indent='  ')+tail; C[148]['source']=''.join(parts).splitlines(True)

# 1, 2 and the excluded subject: clean-no-interaction
both(136,'clean-no-interaction',[
 ("gives p = 0.063. The cause of the difference was traced. The same maxima","gives p = 0.063. Dropping sub-19, the number the authors' code gives, in place of sub-16 gives p = 0.064, so the choice of the excluded subject decides the outcome as well. A likely cause of the difference from the authors' values was found, but how they made them is not shown. The same maxima"),
 ("So the printed result was probably made with weighted values and not with the plain mean in the patch. The width","This suggests weighted values in place of the plain mean in the patch, and part of the gap remains. The width"),
 ("No few maxima drive the result: leaving out one at a time gives p 0.0085 to 0.0635, 0.05 or more in 2 of 128, and giving the 10 maxima that differ most the authors' values gives p = 0.067.","A few maxima are enough to change the result. Leaving out one at a time gives p 0.0085 to 0.0635, and 0.05 or more in 2 of 128 (the left lip of sub-01, p = 0.063, and the left dorsal larynx of sub-15, p = 0.050). Giving 10 of the 128 maxima, those that differ most, the authors' values moves p from 0.024 to 0.067."),
])
r=R1['clean-no-interaction']; r['response']=once(once(r['response'],"and the mismatch is traced.","and a likely cause of the mismatch was found."),"No few maxima drive the interaction.","A few maxima are enough to change the result.")
# 3: figs1-vowel-gyral-is-breathing
both(62,'figs1-vowel-gyral-is-breathing',[("which would make the claim partially reproduced by the counts.","which would make the claim partially reproduced by the counts. In the group map the gyral activity is not weaker with either response function.")])
o=O['figs1-vowel-gyral-is-breathing']
o['notes']=once(o['notes'],"The question is put to the authors in the findings.","The findings ask the authors about the response function (finding 15) and record the contradiction between the Results and the Discussion as an inconsistency of the paper (finding 10).")
o['deviations'][0]=once(o['deviations'][0],"With the double gamma the outcome would be partially reproduced.","With the double gamma the outcome would be partially reproduced by the subject counts only (7 to 5); in the group map the activity is higher against breathing only with the double gamma too (4.33 against 3.81).")
q=("The choice changes the outcome of figs1-vowel-gyral-is-breathing only.","Of the outcomes as decided here, the choice can change only figs1-vowel-gyral-is-breathing, and only by the subject counts, which would give partially reproduced with the double gamma. In the group map both response functions give not reproduced.")
F[14]['statement']=once(F[14]['statement'],*q); bullet("Question to the authors. Which haemodynamic",pairs=[q])
# 4: reliability
new=("Displaced maxima explain the left ventral median and perhaps the right one.","Without the subjects whose maximum here is more than 10 mm from the authors', the ventral medians fall to 7.7 (left) and 5.5 mm (right), and with only the maxima above the corrected threshold to 8.7 and 7.2 mm. Starting from the authors' own task 1 maximum lowers the left one to 6.1 mm but raises the right one to 14.1 mm (7.8 and 15.1 mm with the double gamma).")
both(91,'reliability-across-tasks',[
 ("Displaced maxima drive the two ventral medians. They fall to 7.7 and 5.5 mm without the subjects whose maximum here is more than 10 mm from the authors', and to 8.7 and 7.2 mm with only the maxima above the corrected threshold.",
  new[1]+" So displaced maxima account for the left ventral median, and for the right one the checks disagree."),
 ("The left dorsal larynx stays above 10 mm in both checks (17.7 and 14.7 mm), so the outcome would be partially reproduced in each.","The left dorsal larynx stays above 10 mm in all three checks (17.7, 14.7 and 18.4 mm), so the outcome would be partially reproduced in each.")])
r=R1['reliability-across-tasks']; r['response']=once(r['response'],"They do drive the ventral larynx medians, which fall from 12.0 and 10.2 mm to 7.7 and 5.5 mm without them.","Without them the ventral larynx medians fall from 12.0 and 10.2 mm to 7.7 and 5.5 mm.")
# 5: fig4a rank
both(85,'fig4a-ventral-larynx-variable',[("and then the left hand is largest (11.2 mm) and the left ventral larynx third (9.6 mm).","and then the left hand is largest (11.2 mm), before the left lip (11.1 mm) and the right lip (9.7 mm), and the left ventral larynx is fourth (9.6 mm).")])
# 6: lip and tongue below threshold
both(88,'maxima-below-threshold',[("No lip or tongue maximum is below threshold with the gamma response; with the double gamma 2 right lip and 1 right tongue maxima are.","With the authors' labels no lip or tongue maximum is below threshold with the gamma response, and 2 right lip and 1 right tongue maxima are with the double gamma. With the Destrieux sulcus 1 left lip, 1 right lip and 1 right tongue maxima are with the gamma response, and 1 left lip, 2 right lip and 1 tongue maximum on each side with the double gamma.")])
# 7: fig5c
both(139,'fig5c-ventral-larynx-most-dissimilar',[("without R2* the order is the same.","without R2* the ventral larynx is still first and the dorsal larynx second, and the lip and tongue swap places.")])
# 8: the four maps
C[105]['source']=wrap("The difference does not follow the size of the patch (r = -0.15). Over the maxima it moves together in MT, R1 and T1w/T2w (r 0.52 to 0.60), while R2* hardly follows them (r 0.11 to 0.38). A Gaussian with a sigma of 2.2 mm matches the authors' table best (mean r 0.998, against 0.993 for the plain mean). That makes weighted values a likely cause, but it does not show how the authors made theirs. The table does not say where they centred the values, so the rest of the gap may be the place of the maximum inside the patch.").splitlines(True)
# 11: reading (b) favours a match, in the notes too
for c in ('fig2a-vocalization-two-regions','tables1-vocalization-peaks','tables1-vowel-peaks'):
    O[c]['notes']=once(O[c]['notes'],"The question is put to the authors in the findings.","Reading (b) starts from the printed value and so favours a match. The question is put to the authors in the findings.")
# the boundary: how often the adopted width gives the outcome
both(97,'fig4c-boundary-more-ventral-right',[("99 give partially reproduced and 45 not reproduced, and none reproduced.","99 give partially reproduced and 45 not reproduced, and none reproduced. The 95% width adopted here gives partially reproduced in 22 of its 24, more often than any other width.")])
# lda: the excluded subject
both(142,'lda-larynx-accuracy',[("No reading reaches 0.94,","The choice of the excluded subject matters. With sub-19, the number the authors' code gives, dropped in place of sub-16, the three readings give 0.824, 0.794 and 0.809, all below the tolerance. So do the values at the central vertex (0.836, 0.821 and 0.791). No reading reaches 0.94,")])
# summary
s=''.join(C[148]['source']); a="- The boundary, spread and breathing measures follow the criteria"; assert s.count(a)==1
b=wrap("- The excluded subject is taken to be sub-16, where the authors' code says 19. Dropping sub-19 instead would change two outcomes: `clean-no-interaction` would be reproduced (p = 0.064), and `lda-larynx-accuracy` would miss its tolerance under all three readings (0.824, 0.794 and 0.809).",subsequent_indent='  ')+'\n'
b+=wrap("- `clean-no-interaction` also changes with the way each patch is averaged. The plain mean of the Methods gives p = 0.023; the authors' own table, the central vertex and Gaussian weights give p above 0.06.",subsequent_indent='  ')+'\n'
C[148]['source']=s.replace(a,b+a).splitlines(True)
bullet("The event onsets of all 40",pairs=[("than as BIDS defines them.","than as BIDS defines them, and in all 40 when only the differences between conditions are used.")])
q=("and only that gives the published results.","and only that gives an effect of ROI (F = 53.4 here against 0 with the Methods' wording; the paper prints 60.69).")
F[11]['statement']=once(F[11]['statement'],*q); bullet("The Methods say that values were z-scored",pairs=[q])
for n,t in ((11,'finding-zscore-scope'),(12,'finding-sub06-order')): F[n]['notebook']='reproduce_eichert_2020.ipynb'; F[n]['output']=t
# README
p='entries/eichert-2020/README.md'; t=open(p).read()
t=once(t,"it is weaker for\nthe two cerebellar larynx representations and for the vowel count map. The attempt record, with the reasons and the\ndifferences from the paper's method, is\n","under the\nreadings adopted, it is weaker for the two cerebellar larynx representations and for the vowel count map, and with\nthe double gamma response also for the two vocalization regions (`fig2a-vocalization-two-regions`). The attempt\nrecord, with the reasons and the differences from the paper's method, is\n")
t=once(t,"with four processes (about 9 GB of memory)","with four processes (its first code cell prints their peak memory)")
t=once(t,"Checks made on the data:","Two outcomes depend on which subject is left out of the microstructure analysis. The files point to sub-16; the\nauthors' code says 19. With sub-19 left out, `clean-no-interaction` would be reproduced and `lda-larynx-accuracy`\nwould miss its tolerance.\n\nChecks made on the data:")
open(p,'w').write(t)
p='entries/eichert-2020/larynx.py'; t=open(p).read(); open(p,'w').write(once(t,"four processes of about 2.2 GB each.","in four processes, whose peak memory the notebook prints."))
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
open(Y,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
cp entries/eichert-2020/{reproduce_eichert_2020.ipynb,README.md,larynx.py} attempts/eichert-2020-01.yaml $TMPDIR/ && python3 $TMPDIR/text.py && git diff --stat && git diff attempts entries/eichert-2020/README.md | grep '^[+]' ; python tools/entry.py check entries/eichert-2020 2>&1 | tail -5; date -u
```

```
attempts/eichert-2020-01.yaml                     | 121 +++++++++++-------
 entries/eichert-2020/README.md                    |  13 +-
 entries/eichert-2020/larynx.py                    |   2 +-
 entries/eichert-2020/reproduce_eichert_2020.ipynb | 145 ++++++++++++++--------
 4 files changed, 175 insertions(+), 106 deletions(-)
+++ b/attempts/eichert-2020-01.yaml
+    join. Reading (b) starts from the printed value and so favours a match. The question is put to the
+    authors in the findings.
+    re-analyses the right dorsal maximum is then 7 mm off. Reading (b) starts from the printed value and
+    so favours a match. The question is put to the authors in the findings.
+    (a) 1 of 4 with each. Reading (b) starts from the printed value and so favours a match. The question
+    is put to the authors in the findings.
+    threshold, which would make the claim partially reproduced by the counts. In the group map the gyral
+    activity is not weaker with either response function. The criterion does not say how to combine the
+    two readings or whether weaker means height or extent. A sulcal count maximum within tolerance is
+    there, at (45, -11, 40). This agrees with the paper's own Results and Table S1, which report the gyral
+    peak for this contrast, and not with its Discussion. The findings ask the authors about the response
+    function (finding 15) and record the contradiction between the Results and the Discussion as an inconsistency
+    of the paper (finding 10).
+    With the double gamma the outcome would be partially reproduced by the subject counts only (7 to 5);
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/eichert-2020 > $TMPDIR/run.log 2>&1; echo exit $?; tail -15 $TMPDIR/run.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/round2.py <<'E'
import yaml
Y='attempts/eichert-2020-01.yaml'; d=yaml.safe_load(open(Y).read()); assert len(d['verifications'])==1
G="I agree with all 41 outcomes. None has changed since round 1."
N="No change."
S={
'fig1c-breathing-shape':("Cell 23. This relies on reading the criterion's partial rule as needing one difference to hold under both readings. That is the natural reading, and the notes now say so. The criterion leaves its partial rule implicit.",N),
'fig2a-vocalization-two-regions':("Assumption (nearest local maximum, O2 (b)) reasonable. It favours a match, and the (a) result is given. The round-1 response says that the conclusion and notes say that reading (b) favours a match. The conclusion (cell 29) says it. The notes do not. The README's sentence on the raw BOLD leaves out this claim, which is partial with the double gamma under the adopted reading (cell 147).","No change of outcome. The notes now say that reading (b) favours a match, and the README names this claim among those that are weaker on the raw BOLD."),
'tables1-vocalization-peaks':("Same assumption as fig2a-vocalization-two-regions. Reasonable, same caveat.","No change of outcome. The caveat that reading (b) favours a match is now in the notes too."),
'tables1-vowel-peaks':("Same assumption as fig2a-vocalization-two-regions. Reasonable. Reading (a) would be not reproduced, and this is stated.","No change of outcome. The caveat that reading (b) favours a match is now in the notes too."),
'figs1-vowel-gyral-is-breathing':("Assumption (gamma response; \"weaker\" means lower height) reasonable, but the record overstates the effect of the double gamma. In cell 61 a partial outcome holds only for the counts (7 to 5). In the group map the double gamma is still higher against breathing only (4.33 against 3.81). The same limit applies to cell 148 and finding 15. The notes say that the question is put to the authors in the findings, but the findings ask about the response function (15), and the contradiction between Results and Discussion is recorded as an inconsistency (10), not put as a question. The criterion does not say how to combine its readings or what \"weaker\" means.","No change of outcome. The deviation, finding 15, the conclusion and the summary now limit the effect of the double gamma to the subject counts, and the notebook prints the height against rest and against breathing only for each reading and response. The notes now say what findings 10 and 15 each hold."),
'figs2-sma-larynx':("The round-1 points on the mask and the hemisphere are resolved. The single voxel is its own cluster in the unmasked map (cell 64), and the left and midline maxima are added.",N),
'figs2-cerebellum-larynx':("Assumption (two local maxima in one cluster count as two representations) reasonable.",N),
'fig3b-vowel-count-map':("The round-1 point on the output of regions_of is resolved. Cell 81 now prints size 0 and \"separate: None\".",N),
'fig4a-ventral-larynx-variable':("Cell 85 and the notes call the left ventral larynx third (9.6 mm) on the average surface. It is third within the left hemisphere only. Over all ROIs and hemispheres, which the criterion uses, it is fourth, behind the right lip at 9.7 mm (cell 84).","No change of outcome. Corrected to fourth, with the values of the three before it."),
'maxima-below-threshold':("\"No lip or tongue maximum is below threshold with the gamma response\" is true for the authors' sulcal labels. With Destrieux, the version named in the sentence before, one right lip and one right tongue maximum are below (cell 87).","No change of outcome. The sentence now names the labels it is about and gives the counts with the Destrieux sulcus. Cell 87 shows one left lip maximum below threshold there as well, so three in all with the gamma response."),
'reliability-across-tasks':("\"Displaced maxima drive the two ventral medians\" is supported on the left and doubtful on the right. Removing those subjects does lower both medians (cell 90). Starting from the authors' own task 1 maximum, however, raises the right ventral median to 14.1 mm (15.1 with the double gamma), while the left falls to 6.1 mm. This variant is printed but not mentioned. The outcome does not change.","No change of outcome. The conclusion and notes now report this variant, and say that displaced maxima account for the left median while the checks disagree for the right one. The round-1 response is corrected in the same way. The notebook now splits the variant by how far each subject's own maximum is from the authors'."),
'fig4c-boundary-more-ventral-right':("Cell 96. Of the 144 combinations, 45 give not reproduced. The assumption (profile settings) is reasonable as a stated choice. The 95% width gives a partial outcome most often (22 of 24). This corrects my round-1 view that the outcome was stable, and my remark that T1w/T2w goes the other way \"throughout\".","No change of outcome. The conclusion and notes now say that the 95% width gives a partial outcome in 22 of its 24 combinations."),
'clean-no-interaction':("Cell 135. The plain patch mean that the Methods and criterion name gives p = 0.023. The authors' table, the central vertex, the Gaussian weights and dropping sub-19 instead of sub-16 all give p > 0.06. The outcome follows the criterion but is fragile. \"No few maxima drive the result\" is contradicted by the numbers beside it. Giving 10 of 128 maxima the authors' values moves p from 0.024 to 0.067, and leaving out one maximum (sub-01, left lip) gives p = 0.063. \"The cause of the difference was traced\" goes too far. Cell 104 shows that a fitted Gaussian matches better, not how the authors made their values, and part of the gap remains. \"A likely cause was found\" is what the output supports. No conclusion says that dropping sub-19 would give p = 0.064.","No change of outcome. The conclusion, the notes and the round-1 response now say that a few maxima are enough to change the result and that a likely cause was found. The conclusion, the summary and the README say that the excluded subject decides the outcome as well."),
'fig5c-ventral-larynx-most-dissimilar':("\"Without R2* the order is the same\" is not exact. The ventral larynx stays first, but lip and tongue swap places (cell 138: 1.159 and 1.155 with R2*, 0.118 and 0.124 without).","No change of outcome. The sentence is corrected, and the notebook prints both orders."),
'lda-larynx-accuracy':("Cell 141. It passes by one maximum, and only on the fitted data. If sub-19 were dropped instead of sub-16 it would be 0.824, 0.794 and 0.809 under the three readings, all below 0.846, and no conclusion says so.","No change of outcome. The conclusion, the notes, the summary and the README now say so. The conclusion also says that the values at the central vertex miss the tolerance."),
}
rep={o['claim']:o['outcome'] for o in d['outcomes']}; assert set(S)<=set(rep)
d['verifications'].append(dict(date='2027-01-01',kind='agent',by=d['verifications'][0]['by'],
 reviewed="Round 2. The full executed notebook after the round-1 revision, with its conclusions and summary, the helper module, the README, the claims file, the attempt record and the paper. The verifier did not download the data or re-run the notebook. It agreed with all 41 outcomes, found the six assumptions stated and reasonable, and found no misreading of the paper in the claims file that changes an outcome, so no question is put to a reader. Cell numbers in the reasons are 0-based indices in the notebook handed over in this round. Where it gave no reason of its own for a claim, its general statement is recorded. No finding is rated critical, and it would not raise any to it; it found the major rating of findings 1, 3 and 4 right. Its points that belong to no single claim are answered here. Cell 105 said that the difference from the authors' values is spread over all four maps at once. The notebook now prints the correlations between maps, and the text says that R2* hardly follows the others. The README gave about 9 GB of memory from a comment in the helper; the notebook now prints the peak memory of its processes, and the README and the helper point to it. Findings 12 and 13 named no cell. Each now has one, and the cell for finding 12 fits the model on values z-scored as the Methods say. Finding 14, on the authors' script, still names none, as the notebook does not read that script. To show which outcomes depend on the excluded subject, the variant with sub-19 dropped was added to the claims that lacked it; only clean-no-interaction and lda-larynx-accuracy change. lmerTest and emmeans were still not run, as R is not available. The verifier found the match with the printed F values adequate support.",
 results=[dict(claim=c,agrees=True,outcome=o,reason=S.get(c,(G,N))[0],response=S.get(c,(G,N))[1]) for c,o in rep.items()]))
open(Y,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/round2.py && grep -n "—\|–\|\brather\b" attempts/eichert-2020-01.yaml entries/eichert-2020/README.md; grep -c "agrees: true" attempts/eichert-2020-01.yaml
```

```
Fri Jan  1 01:54:57 UTC 2027
exit 0
Installed kernelspec registry-eichert-2020 in executed/eichert-2020/.venv/share/jupyter/kernels/registry-eichert-2020
0 error(s)
pass  reproduce_eichert_2020.ipynb  (1351 s)
Fri Jan  1 02:17:46 UTC 2027
```

```
82
```

**Agent**

The full run passed in 23 minutes. Next I'm comparing every output with the previous run and reading the new ones.

**Agent calls Bash**

```bash
git stash list; python3 $TMPDIR/dump.py executed/eichert-2020/reproduce_eichert_2020.ipynb > $TMPDIR/new.txt
cat $TMPDIR/a.txt $TMPDIR/b.txt $TMPDIR/c.txt > /dev/null
python3 - <<'E'
import json
nb=json.load(open('executed/eichert-2020/reproduce_eichert_2020.ipynb'))['cells']
for i in (1,61,90,104,106,120,123,129,138):
    t=''.join(''.join(o.get('text','')) for o in nb[i]['outputs']); print('##',i); print(t if i in (1,61,90,106) else t[-900:])
print([ (i,o) for i,c in enumerate(nb) for o in c.get('outputs',[]) if o['output_type']=='error'])
E
# every output line seen in the previous run (dumped above) that is no longer printed
cat $TMPDIR/a.txt $TMPDIR/b.txt $TMPDIR/c.txt | awk '/^--- OUT/{o=1;next} /^#####/{o=0} o&&NF' | sort -u > $TMPDIR/oldl; sort -u $TMPDIR/new.txt > $TMPDIR/newl; echo "## old output lines missing now"; comm -23 $TMPDIR/oldl $TMPDIR/newl | cut -c1-300
```

```
## 1
ds002634 snapshot 3.0.0: 984 files, 30.8 GB
anatomy of 20 subjects: 437 s
40 runs: 1077 s
peak memory: this process 2.91 GB, the largest of the four workers 2.61 GB, so at most 13.4 GB together; 1084 s

## 61
against rest           gamma      (a) gyrus within 10 mm of (55, 0, 43): max z 3.82; local maximum nearest (43, -13, 38): [52, -2, 46] z 3.82, within tolerance False | (b) gyrus max count 7, vertices with n > 4 42; sulcus max 6 at [50, -7, 40], within tolerance False
against rest           dgamma     (a) gyrus within 10 mm of (55, 0, 43): max z 3.81; local maximum nearest (43, -13, 38): [42, -24, 30] z 0.14, within tolerance False | (b) gyrus max count 7, vertices with n > 4 24; sulcus max 5 at [43, -11, 37], within tolerance True
against breathing only deposited  (a) gyrus within 10 mm of (55, 0, 43): max z 4.60; local maximum nearest (43, -13, 38): [50, -6, 40] z 4.43, within tolerance False
against breathing only gamma      (a) gyrus within 10 mm of (55, 0, 43): max z 4.49; local maximum nearest (43, -13, 38): [52, -6, 40] z 4.49, within tolerance False | (b) gyrus max count 7, vertices with n > 4 31; sulcus max 7 at [45, -11, 40], within tolerance True
against breathing only dgamma     (a) gyrus within 10 mm of (55, 0, 43): max z 4.33; local maximum nearest (43, -13, 38): [52, -6, 40] z 4.33, within tolerance False | (b) gyrus max count 5, vertices with n > 4 5; sulcus max 6 at [43, -11, 37], within tolerance True
Height on the gyrus, against rest then against breathing only, by reading and response:
  (a) gamma   3.82 then 4.49: not weaker against breathing only, still above threshold
  (a) dgamma  3.81 then 4.33: not weaker against breathing only, still above threshold
  (b) gamma   7.00 then 7.00: not weaker against breathing only, still above threshold
  (b) dgamma  7.00 then 5.00: weaker against breathing only, still above threshold
deposited count map, against breathing only: gyrus max 10 | sulcus max 9 at [41, -14, 34]

## 90
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/eichert-2020; python tools/entry.py run entries/eichert-2020 | tail -3; git status --short; python3 - <<'E'
import yaml,subprocess,json,re
a=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/eichert-2020-01.yaml'])); b=yaml.safe_load(open('attempts/eichert-2020-01.yaml'))
f=lambda d:[(o['claim'],o['outcome'],o.get('measured'),o.get('assumed')) for o in d['outcomes']]
print('outcomes same',f(a)==f(b),'proposed',[o['claim'] for o in b['outcomes'] if 'proposed' in o], 'findings',len(a['findings']),len(b['findings']))
C=json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb'))['cells']
t=''.join(''.join(c['source']) for c in C)+open('entries/eichert-2020/README.md').read()+open('attempts/eichert-2020-01.yaml').read()
print('dashes',re.findall(r'.{20}[—–].{10}|.{20}\brather\b.{10}',t))
E
```

```
0 error(s)
pass  reproduce_eichert_2020.ipynb  (1351 s, reused)
reused the executed copies of 2027-01-01 02:17 UTC: nothing the run reads has changed since (hash 929b711c80ac). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/eichert-2020-01.yaml
 M entries/eichert-2020/README.md
 M entries/eichert-2020/larynx.py
 M entries/eichert-2020/reproduce_eichert_2020.ipynb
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
?? scripts
outcomes same True proposed [] findings 21 21
dashes []
```

**Agent**

No outcome, count or finding order changed. The dumps I saved earlier only covered part of the notebook, so I'm also checking the number in every conclusion against the new outputs.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re,yaml
Y='attempts/eichert-2020-01.yaml'; t=open(Y).read(); d=yaml.safe_load(t)
v=d['verifications'][1]; a="the notebook now prints the peak memory of its processes,"; assert v['reviewed'].count(a)==1
v['reviewed']=v['reviewed'].replace(a,"the notebook now prints the peak memory of its processes (2.9 GB for the main one and at most 2.6 GB for each of the four workers, so at most 13.4 GB together),")
open(Y,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
nb=json.load(open('executed/eichert-2020/reproduce_eichert_2020.ipynb'))['cells']
num=r'(?<![\w.])-?\d+(?:\.\d+)?(?:e-?\d+)?'
out='' ; section=''
for i,c in enumerate(nb):
    s=''.join(c['source'])
    if c['cell_type']=='code':
        section+=''.join(''.join(o.get('text','')) for o in c['outputs'])+s
    elif s.startswith('**Result'):
        pool=[float(x) for x in re.findall(num.replace('(?<![\\w.])',''),section+allq)]
        miss=[]
        for x in re.findall(num,s):
            f=float(x); dp=len(x.split('.')[1]) if '.' in x and 'e' not in x else 0
            tol=abs(f)*.06 if 'e' in x else .5*10**-dp+1e-6
            if not any(abs(abs(p)-abs(f))<=tol for p in pool): miss.append(x)
        print(i,miss) if miss else None
    else: allq=s; section='' if s.startswith('###') else section
E
python tools/entry.py check entries/eichert-2020; date -u
```

```
32 ['-14', '-58', '18', '58']
35 ['620', '750', '690']
38 ['5']
56 ['-52', '26', '9.4']
62 ['0.89', '0.94']
76 ['4', '20']
97 ['24']
109 ['2e-30', '1e-8']
124 ['16', '16']
130 ['60.69', '0.0001']
136 ['16', '0.993', '0.998']
139 ['90']
142 ['57', '16']
0 error(s)
Fri Jan  1 02:18:26 UTC 2027
```

**Agent**

Most of the flagged numbers are parsing misses by my script, quoted from other cells, or simple conversions. I'm checking the few that could have moved.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/eichert-2020/reproduce_eichert_2020.ipynb 31,34,35,37,38,55,56,75,76 | grep -v "^def\|^for\|^    " | cut -c1-420
```

```
##### 31 code ['claim:tables1-vocalization-peaks']
tally(VOC)
--- OUT
map       reading                                    
deposited a                       3   4             3
gamma     a                       2   4             2
dgamma    a                       2   4             3
central sulcus only, deposited  L: [-38, -16, 32] z 4.22, largest axis difference 4 mm
central sulcus only, deposited  R: [42, -12, 38] z 3.89, largest axis difference 1 mm
central sulcus only, gamma      L: [-38, -16, 34] z 4.15, largest axis difference 2 mm
central sulcus only, gamma      R: [50, -6, 40] z 4.36, largest axis difference 7 mm
central sulcus only, dgamma     L: [-40, -16, 34] z 4.44, largest axis difference 2 mm
central sulcus only, dgamma     R: [50, -6, 40] z 4.59, largest axis difference 7 mm


##### 34 code ['claim:fig2a-vocalization-auditory']
--- OUT
deposited  voxels above z 3.5 in the superior temporal gyrus: {'L': 589, 'R': 958} | highest {'L': 5.68, 'R': 6.81}
gamma      voxels above z 3.5 in the superior temporal gyrus: {'L': 621, 'R': 749} | highest {'L': 6.35, 'R': 5.63}

[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "r 0\.\|correlat" $TMPDIR/new.txt | cut -c1-240 | head; python3 - <<'E'
import json
nb=json.load(open('executed/eichert-2020/reproduce_eichert_2020.ipynb'))['cells']
for i in (5,6,13,14,15):
  t=''.join(''.join(o.get('text','')) for o in nb[i].get('outputs',[])); print('##',i,t[:900])
E
```

```
332:print("Registration: correlation of each T1w with the template in the brain:", {s: round(AN[s]["corr"], 2) for s in SUBS})
344:Registration: correlation of each T1w with the template in the brain: {1: 0.82, 2: 0.82, 3: 0.8, 4: 0.77, 5: 0.81, 6: 0.78, 7: 0.75, 8: 0.79, 9: 0.79, 10: 0.81, 11: 0.74, 12: 0.81, 13: 0.78, 14: 0.81, 15: 0.79, 16: 0.81, 17: 0.8, 18: 0.
1211:the authors' deposited maps equally well (r 0.89 to 0.94 for both).
1321:for h in "LR": print(h, "correlation of the counts from the raw BOLD with the deposited ones:", {c: [round(float(np.corrcoef(DEP[h, c], COUNT[h, k, c])[0, 1]), 2) for k in ("gamma", "dgamma")] for _, c in CONTRASTS})
1327:L correlation of the counts from the raw BOLD with the deposited ones: {'vocalization': [0.85, 0.86], 'articulation': [0.9, 0.91], 'vowel': [0.75, 0.71], 'lip': [0.87, 0.88], 'tongue': [0.85, 0.87]}
1328:R correlation of the counts from the raw BOLD with the deposited ones: {'vocalization': [0.87, 0.86], 'articulation': [0.88, 0.9], 'vowel': [0.82, 0.8], 'lip': [0.89, 0.9], 'tongue': [0.84, 0.87]}
1637:    print(h, "correlations between the maps over cortex:"); print(pd.DataFrame({m: GM[m][h][ctx] for m in GM}).corr().round(2).to_string())
1640:L correlations between the maps over cortex:
1647:R correlations between the maps over cortex:
1798:The values read here correlate at 0.99 with the authors' z-scores but do not equal them. The table lists every maximum. The Methods take the
## 5 Registration: correlation of each T1w with the template in the brain: {1: 0.82, 2: 0.82, 3: 0.8, 4: 0.77, 5: 0.81, 6: 0.78, 7: 0.75, 8: 0.79, 9: 0.79, 10: 0.81, 11: 0.74, 12: 0.81, 13: 0.78, 14: 0.81, 15: 0.79, 16: 0.81, 17: 0.8, 18: 0.8, 19: 0.78, 20: 0.82}
Fieldmap direction: mean boundary contrast 0.221 with the sign used, 0.154 with the other; better in 20 of 20 subjects

Group z maps from the raw BOLD against the authors' deposited maps:
    contrast    hrf     r  max_deposited  max_here  n_deposited  n_here  dice
vocalizati
[... 25 more lines not kept]
```

**Agent**

The round-2 revision of `eichert-2020-01` is finished. I have not committed or pushed anything.

The full run passed from a clean environment in 23 minutes, and the entry check gives 0 errors. I compared the conclusions with the new outputs, and the numbers they quote still hold.

## Outcomes
**No outcome changed, and none is proposed for change.** The verifier agreed with all 41:

| Outcome | Claims |
|---|---|
| reproduced | 28 |
| partially reproduced | 7 |
| not reproduced | 4 |
| blocked | 2 |

## What I corrected
- **`clean-no-interaction`:** the text now says a few maxima are enough to change the result, and that a likely cause of the mismatch was found, not "traced".
- **Excluded subject:** dropping sub-19 instead of sub-16 would make `clean-no-interaction` reproduced (p = 0.064). `lda-larynx-accuracy` would then miss its tolerance under all three readings. The conclusions, summary and README now say so.
- **`figs1-vowel-gyral-is-breathing`:** the double gamma response would change this outcome only by the subject counts, not in the group map.
- **`reliability-across-tasks`:** displaced maxima account for the left ventral median. For the right one the checks disagree, because starting from the authors' own maximum raises it to 14.1 mm.
- **Smaller points:** I fixed all the minor wording items in the report. On `maxima-below-threshold`, the output shows one left lip maximum below threshold with the Destrieux labels, besides the two the verifier listed.

## What I added
- **Peak memory:** at most 13.4 GB in total, not the 9 GB the README gave.
- **Sub-19 variant:** I ran it for the microstructure claims that lacked it. Only the two outcomes above change.
- **Other outputs:**
  - how the differences from the authors' values correlate between maps
  - the model with values z-scored as the Methods describe, which leaves no ROI effect
  - a split of the reliability variant by subject
- **Findings 12 and 13:** each now names the cell that shows it.
- **Round 2 in the record:** every claim has the verifier's view and my reply. I also corrected two of my round-1 replies that overstated results.

## What I did not do
- **R check:** lmerTest and emmeans are still not run, because R is not available. The verifier called the match with the printed F values adequate support.
- **FSL and count-map resampling:** these substitutions remain as stated limits.
- **Finding 14:** it still names no cell, because the notebook does not read that script.
- **Critical findings and reader questions:** there were none to record. No finding is rated critical, and the verifier found no misreading that changes an outcome.

## End of run

32 turns, 28 minutes, $2.48 at API prices, result: success.
