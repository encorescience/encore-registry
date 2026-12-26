# widge-2019 · verifier-2 · run 51990428763

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat round-1-report.md; cat README.md
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.github
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 26 18:32 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 26 18:57 ./.yarnrc
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 50000 widge-2019-01.yaml
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/95cd6485-e0ec-424c-afdf-a026e2c27c73/tool-results/bzmlepq4q.txt

Preview (first 2KB):
schema_version: 3
id: widge-2019-01
datasets:
- archive: openneuro
  id: ds001784
  version: 1.1.2
  doi: 10.18112/openneuro.ds001784.v1.1.2
  relation: primary
paper: doi:10.1038/s41467-019-09557-4
date: '2026-12-26'
entry: widge-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +50001 widge-2019-01.yaml
```

```
<persisted-output>
Output too large (47.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/95cd6485-e0ec-424c-afdf-a026e2c27c73/tool-results/bequf00xc.txt

Preview (first 2KB):
he paper. Three of the five
    seeds, the first among them, give a DBS cluster in left dACC, from 1237 to 1415 ms.
  deviations:
  - The head models and electrode coregistration of the paper are not in the dataset (README of derivatives/freesurfer).
    They are replaced by three-shell models made from the deposited brain.mgz and defaced T1w image, with an
    assumed skull 2 to 8 mm outside the brain mask, and by a fit of the digitized points to the scalp. The
    template surface (fsaverage) is not in the dataset either and is built from the subjects' registration
    spheres and mean normals. The software is MNE-Python 1.13 where the paper's code pins 0.12.
  - While the source analysis was being prepared, three steps were corrected after results of earlier versions
    had been seen (the mapping to the template, the patch statistics, and one common sign flip per label).
    They follow the paper's code and its MNE version, and nothing else was changed before round 1 of verification.
    Only the version without the mapping is shown, as a variant.
  - The fiducials of sub-01 are unusable, and a fit of its points to the scalp turns its cap to the back by
    20 degrees against the other seven caps. Its rotation is therefore taken from the median electrode positions
    of the other caps on a common brain, and only its position is fitted to the scalp. This assumes a cap worn
    in the usual place.
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,os
nb=json.load(open('reproduce_widge_2019.ipynb'))
o=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### CELL {i} {c['cell_type']}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        t=''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))
        if x['output_type']=='error': t='ERROR '+str(x)
        o.write('--- OUT '+x['output_type']+(' [img]' if 'image/png' in x.get('data',{}) else '')+'\n'+t+'\n')
print(o.name); o.close()
E
wc $TMPDIR/nb.txt
```

```
/tmp/claude-1001/nb.txt
  2269  28582 206887 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "widge-2019-01.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "widge-2019.yaml",
 "allow_large": true
}
```

```
1	# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
2	# Nature Communications (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
3	# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
4	# dataset ds001784.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
9	# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
10	# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
11	# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
12	# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
13	# 5h are printed only there. The quote checker therefore reports 0.86, 0.51 and 0.88 of
14	# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.
15	# The peer review file was not read. The dataset was not looked at.
16	#
17	# Code read: https://github.com/mghneurotherapeutics/EMOTE-afMSIT at commit
18	# 16347125634f584175dcb16427db6a99740319fd. It holds notebooks for preprocessing
19	# (afMSIT_Preprocessing.ipynb), the EEG analyses (afMSIT_Primary.ipynb) and the figures
20	# (figures_01 original submission, figures_02 revision, figures_03 accepted version), and command
[... 939 more lines not kept]
```

```
1	schema_version: 3
2	id: widge-2019-01
3	datasets:
4	- archive: openneuro
5	  id: ds001784
6	  version: 1.1.2
7	  doi: 10.18112/openneuro.ds001784.v1.1.2
8	  relation: primary
9	paper: doi:10.1038/s41467-019-09557-4
10	date: '2026-12-26'
11	entry: widge-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	##### CELL 0 markdown
3	# Reproducing Widge et al. (2019) from OpenNeuro ds001784
4	
5	Paper: Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019), *Deep brain stimulation of the internal capsule enhances human cognitive control and prefrontal cortex function*, Nature Communications ([doi:10.1038/s41467-019-09557-4](https://doi.org/10.1038/s41467-019-09557-4)).
6	
7	Dataset: [OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2 ([doi:10.18112/openneuro.ds001784.v1.1.2](https://doi.org/10.18112/openneuro.ds001784.v1.1.2)). The paper cites the dataset without a version. 1.1.2 is the most recent published snapshot, so it is pinned. The files are read from their versioned addresses into memory.
8	
9	The claims are those of `claims/widge-2019.yaml`, written from the version of record as served by Europe PMC (PMC6449385), its supplement, and the paper's code at [github.com/mghneurotherapeutics/EMOTE-afMSIT](https://github.com/mghneurotherapeutics/EMOTE-afMSIT), commit 1634712.
10	
11	Fourteen people with deep brain stimulation (DBS) of the ventral internal capsule did the Multi-Source Interference Task (MSIT) with DBS ON and OFF. The dataset holds the behavior of all 14, the task EEG and MRI of eight and resting EEG of five. The head models of the paper are not deposited, so every claim on the cortical labels rests on substitutes made here from the deposited MRI.
12	
13	| Claim | Status |
14	|---|---|
15	| `fig1c-interference-slows-rt` | tested |
16	| `fig1d-dbs-speeds-rt` | tested |
17	| `figs1d-no-dbs-interference-interaction` | tested |
18	| `results-error-rate-unchanged` | tested |
19	| `figs1a-valence-effect` | blocked, data missing |
20	| `figs1b-arousal-effect` | blocked, data missing |
[... 2250 more lines not kept]
```

**Agent calls Bash**

```bash
cat afmsit.py
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/95cd6485-e0ec-424c-afdf-a026e2c27c73/tool-results/b0s6x9h2e.txt

Preview (first 2KB):
"""Loading and measures for OpenNeuro ds001784, snapshot 1.1.2 (Widge et al. 2019, doi:10.1038/s41467-019-09557-4).

Where the parameters come from. "Criterion" is the claims file, which cites the paper; "code" is
github.com/mghneurotherapeutics/EMOTE-afMSIT at 16347125634f584175dcb16427db6a99740319fd.
- behavior: exclusions as in the criterion of fig1c-interference-slows-rt (code, Preprocessing, cell 1).
- gamma_glmm: maximum likelihood with a random intercept (Methods, Statistical analysis, behavior). The software of the
  paper is not named; adaptive quadrature with 11 nodes is a standard choice.
- stimulus_epochs, response_epochs: filter, projections, rejection, baseline and windows of code, Preprocessing, cell 15.
  The picture-to-MSIT interval is taken as 0.4 s, as there; the triggers give 0.416 s.
- head_surfaces, coregister, forward: SUBSTITUTES. The paper's head models and coregistration are not deposited (README of
  derivatives/freesurfer). The three shells are made here from the deposited brain.mgz and defaced T1w image, and the digitized
  points are fitted to the scalp. Skull at 2 to 8 mm outside the brain mask is an assumption; subject() makes variants of it. Source space (oct-6, patch
  statistics) and mesh (ico-4) follow that README; loose 0.2, depth 0.8 and the shrunk covariance follow the Methods.
- register_to_caps, cap_deviation: SUBSTITUTE, for sub-01 only, whose fiducials are unusable and whose cap a fit to the scalp turns by 20 degrees.
  The rotation comes from the other subjects' caps on a common brain (common_brain). Assumes a cap worn in the usual place.
- shrunk_covariance: the "shrunk" method (Methods, EEG source localization) as MNE-Python 0.12, the version the code pins, computes it (mne/cov.py).
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,os,base64,collections,re
nb=json.load(open('reproduce_widge_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    m=c.get('metadata',{})
    if c['cell_type']=='code': print(i,c.get('id'),m.get('tags'),{k:v for k,v in m.items() if k!='tags' and k!='execution'}, c.get('execution_count'))
    if i==18:
        for x in c['outputs']:
            d=x.get('data',{}).get('image/png')
            if d: open(os.environ['TMPDIR']+'/caps.png','wb').write(base64.b64decode(d))
y=open('widge-2019-01.yaml').read()
o=re.findall(r"^- claim: (\S+)\n  outcome: (\S+)",y,re.M); print(len(o),collections.Counter(b for a,b in o))
cl=re.findall(r"^- id: (\S+)",open('widge-2019.yaml').read(),re.M); print(len(cl), set(cl)==set(a for a,b in o))
rd=dict(re.findall(r"^\| `(\S+)` \| ([^|]+?) \|$",open('README.md').read(),re.M))
for a,b in o: print(a,b,'|',rd.get(a))
# notes vs result cells
norm=lambda s: re.sub(r'\s+',' ',s).strip()
res={}
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if s.startswith('**Result'): res[i]=norm(s.split('**',2)[2])
notes=[norm(x) for x in re.findall(r"\n  notes: (.*?)(?=\n  [a-z_]+:|\n- claim|\nfindings)",y,re.S)]
for i,s in res.items():
    if not any(n.startswith(s) for n in notes): print('cell',i,'differs from every note')
E
```

```
2 cell-002 None {} 1
3 cell-003 None {} 2
5 cell-005 ['sanity'] {} 3
6 cell-005a ['exclusions'] {} 4
9 cell-008 ['finding-ratings'] {} 5
10 cell-009 ['finding-missing-parts'] {} 6
11 cell-010 ['finding-fiducials'] {} 7
12 cell-011 ['finding-dig-kind'] {} 8
13 cell-012 ['finding-picture-duration'] {} 9
14 cell-013 ['finding-missing-codes'] {} 10
15 cell-014 ['finding-blanked'] {} 11
16 cell-015 ['finding-label-coordinates'] {} 12
18 cell-015b ['registration'] {} 13
21 cell-017 None {} 14
23 cell-019 ['claim:fig1c-interference-slows-rt'] {} 15
26 cell-022 ['claim:fig1d-dbs-speeds-rt'] {} 16
29 cell-025 ['claim:figs1d-no-dbs-interference-interaction'] {} 17
32 cell-028 ['claim:results-error-rate-unchanged'] {} 18
35 cell-031 ['ratings-with-norms'] {} 19
38 cell-034 None {} 20
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "resting|data availab|deposited|openneuro|theta change|four subjects|five subjects|fiducial|coregist|digitiz|at least 2|1\.5|1500 ms|likelihood|IPAS|individualized" *.txt | cut -c1-700; pdftotext -layout *.pdf - 2>/dev/null | grep -n -i -E "OFF in 2/5|individualized|no effects were|half|marginal|occur around"
```

```
25:Fourteen subjects (12 MDD and 2 OCD; Table 1 ) with VCVS DBS implants performed a variant of the Multi-Source Interference Task (MSIT, Fig. 1a ) that included emotional distractors to increase overall cognitive load. We recorded EEG as subjects performed MSIT with their usual clinical stimulation either ON or OFF (Fig. 1b ). We analyzed task response times (RTs) in a mixed effects generalized linear model (GLM). Cognitive conflict (interference), emotional distraction, and DBS all influenced RT (Fig. 1c, d , Supplementary Fig. 1 ). As in prior studies 25 , 26 , interference slowed RTs by 224 ms on average ( t = 53.2 for Wald test of GLM coefficient, p < 1e–20, Fig. 1c ). DBS enhanced perf
331:Ages have been rounded to the nearest decade to mask identities. “Diagnosis” refers to the primary indication for receiving VCVS DBS. YBOCS scores were not collected for subjects whose primary clinical complaint was not OCD. The “Responder” column indicates whether the subject achieved clinical response at any point during his/her clinical trial; the criterion was a 50% drop in MADRS or a 35% drop in YBOCS. This may not have corresponded to the score at the time of study data collection. Response prediction analyses were based on the score at the time of recording for this study, as this was more likely to correlate to the measured biomarkers. The “Task EEG” and “Rest EEG” columns indica
335:Experiment design and behavior. a Affective multi-source interference task (MSIT). Subjects chose the number that differed from its neighbors while ignoring an emotionally arousing image. On interference trials (top), a non-intuitive motor mapping and flanking distractors increased cognitive load. b Subjects performed task and resting recordings with deep brain stimulation (DBS) ON and again after 60 + minutes with DBS OFF. c Interference increased response times (RTs) ( n = 3785 trials from 14 subjects, t = 53.3, p < 1e–20, Wald test of generalized linear model (GLM) coefficient). d DBS
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^def \|^HEADS\|^[A-Z_]* =" afmsit.py; sed -n 20,60p afmsit.py; sed -n '/^def head_surfaces/,/^def rest_epochs/p' afmsit.py | head -c 27000
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/caps.png"
}
```

```
32:EEG = ["sub-01","sub-02","sub-03","sub-04","sub-05","sub-11","sub-13","sub-14"]
33:SF = 1450.0
35:def files():
39:def read(name):
43:def tsv(name): return pd.read_csv(io.BytesIO(read(name)), sep="\t")
45:def _beh():
51:def behavior():
59:def _tmp(b,name):
61:def stimulus_epochs(sub, beh):
82:def unit(x): return (x-x.min())/(x.max()-x.min())
83:def gamma_glmm(y, X, group, link="identity", nodes=11):
121:def design(q,ratings=True):
125:def mris(sub):
130:def _sphere(grade): 
132:def _relax(r,tris,n):
137:def head_surfaces(m,grade=4,skull=(2.,8.),scalp=.2):
152:def coregister(info,S,rotation=None):
171:def electrodes(sub):
175:def register(sub):
177:def on_mri(info,M): return {c["ch_name"]:(M[:3,:3]@c["loc"][:3]+M[:3,3])*1e3 for c in info["chs"]}
[... 281 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
sed -n '403p;477,480p' paper/*.txt; python3 -I - <<'E'
import re
# share of response-locked mass before the response under the fig3c seed, from the clusters printed in cell 39
m=[94.9,111.1,152.0,79.6]; print('resp total',sum(m),'after response if one sample |t| 2-2.5:',[round(100*(1-t/sum(m)),1) for t in (2,2.5)])
L=(519-123)+(210+166)+(770-490)+(703-336)+(749-305); R=(809-152)+(780-539)+(488-218)+(392+4)+(450-189); print('left share main under fig3c seed',round(L/(L+R),3))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 2: Widge et al. 2019, ds001784 v1.1.2**

Cell numbers count all cells from 0. The claims file has 39 claims and the attempt record covers the same 39: 17 reproduced, 7 partially reproduced, 8 not reproduced, 7 blocked. The Summary (cell 134) and README agree with these counts. I did not re-run the notebook.

## 1. Outcomes

**I agree with all 39 stated outcomes.** Each follows from its criterion and the printed output. These need a comment:

| Claim | Comment |
|---|---|
| `fig3d-dbs-theta-aifg-resp` (reproduced) | It passes in 3 of 5 seeds, and corrected p is 0.039 with 10,000 permutations (cell 51). It is correctly marked seed sensitive. |
| `figs1-no-eeg-dbs-interference-interaction` (reproduced) | It fails in 3 of 5 seeds. The claim's first seed (0.060) and 10,000 permutations (0.068) support the outcome (cell 109). |
| `fig4g-interference-arousal-only` (partial) | This is right under the protocol's seed rule, but it is the weakest outcome. The 10,000-permutation run gives not reproduced (cell 97), and the notes say so. |
| `figs3-dbs-theta-left-favored` (reproduced; round 1: not reproduced) | It holds under all five seeds, with a lowest left share of 50.1% (cell 57). See 2b for the stated reason for the change. |
| `figs7-interference-alpha-beta-timing` (partial) | The outcome rests on a rule this attempt added. The rule is now stated, and so is the strict reading (not reproduced). |

**Assumptions (`assumed: true`).** All three are stated and reasonable.
- **`fig3cd-task-theta-aifg`:** the sentence is taken to mean all trials together. The paper's own OFF curve dips below zero, which supports this.
- **`results-aifg-largest-theta-effects`:** the task effect is measured from 0 to 400 ms. The outcome is the same in every variant.
- **`figs4c-resting-theta-per-subject`:** a change means p < 0.05 over a subject's epochs. This decides the outcome, because the 1 dB reading gives the paper's counts. The notes say so.

**Claims file.** I found no misreading of the paper that bears on an outcome.

## 2. Sentences against the outputs

The number quoted in each "**Result:" conclusion matches its cell. The record's notes repeat the conclusions word for word, with open questions added to three. The exceptions are below.

**a. Effects of the seed are reported as effects of a variant.** The variants of the band-power tests use the first seed of `fig3c-dbs-theta-aifg-stim`. The main results of `fig3d`, `fig3ef`, `figs3` and `fig3g-theta-cluster-timing` use other seeds. Cell 37 says this, but the comparisons ignore it.
- **Cell 52 and the `fig3d` notes:** "it is not significant ... without the ratings either". The main analysis also fails under that seed (corrected p 0.056, cell 51), so this shows no effect of the ratings.
- **Cell 67 and the `fig3g-theta-cluster-timing` notes:** "leaving out the ratings does so for the second (99.5%)". Under the same seed, the main analysis has response-locked theta clusters in right dACC, right mCC, left pMFG 1 and right pIFG, and none in left aIFG (cell 39). Their masses imply about 99.5% as well. The shift comes from the seed.
- **Cell 132:** "Leaving the norms out changes `fig3d-dbs-theta-aifg-resp` and `fig3g-theta-cluster-timing`". This is unsupported for the same reasons. The outputs show no effect of the ratings on any outcome.
- **Cell 58 and the `figs3` notes:** 57.4% is set against variants of 44.0 to 50.0%. Under the variants' seed, the main clusters in cell 39 give 50.5%, so most of the gap to the 50.0% and 48.5% variants is the seed.
- **Cell 130:** "with the first seed of its test" should say the first seed of one claim per family.

**b. Two outcome changes are credited to the sub-01 registration without support.** The noise covariance changed in the same round. The first registration was run only on the coarse mesh, so `coarse` is its proper comparison.
- **`fig4g` response:** "With the registration of sub-01 corrected, interference has clusters in mCC and left SFG". On the coarse mesh, the first registration has clusters in left and right mCC (partial), and the corrected one has none (not reproduced) (cell 97).
- **`fig3g-dbs-separate-from-interference` response:** "With the corrected registration interference has midline clusters". Cell 106 shows the opposite on the coarse mesh: 2 labels with the first registration and 0 with the corrected one.
- **`figs3` response:** "With it corrected the left share is 57.4%". On the coarse mesh the correction moves the share from 48.5% to 50.0%, and both are not reproduced (cell 57).
- **Cell 58:** "as in the first version of this analysis, it is 48.5%". The first version gave 45.4%. The 48.5% comes from the coarse mesh with the new covariance.

**c. Smaller points**
- **Cell 98 and the `fig4g` notes:** "Four of the five seeds give them". Only left mCC and left SFG recur in four seeds. Right mCC appears under the first seed only (cell 97).
- **Cell 73 and the `figs2cd` notes:** "The non-phase-locked part is the larger in 7 of the 8 subjects". This holds for absolute size only. By the criterion's comparison, an increase, it is 6 of 8, because sub-02 shows a decrease of 0.65 dB (cell 72).
- **README and cell 0:** "the task EEG and MRI of eight". The snapshot has T1w images of ten subjects, sub-09 and sub-12 included (cell 2). Eight have task EEG and FreeSurfer files.
- **README:** "It takes about 40 minutes". The run printed 18.0 minutes (cell 135).
- **Finding 8:** "Most FreeSurfer label files" have zero coordinates. Cell 16 reads three labels per subject, and 22 of those 24 files are zero. The finding should say it is a sample.
- **Finding 9:** it cites only the paper's "at least 2 min". The Methods also say "1 min each of eyes-open and eyes-closed", which fits recordings of 61 to 106 s. This is an inconsistency in the paper, and `data_missing` is doubtful as the kind.
- **Finding 10:** it lists only outcomes that move toward the paper under the code's normalization. `discussion-dbs-theta-medial-lateral` moves away, to partial (cells 60 and 131).

**Not checkable from the outputs:**
- that the round-2 changes were decided before their effect on the claims was seen;
- that MNE-Python 1.13 gives results that differ between processors (cell 37 says this is not shown);
- finding 7's statement about the paper's preprocessing code.

**Round-1 reasons in the record.** They are condensed but faithful, and all 39 outcomes are mine. There are two omissions:
- Problem 6 (norms in place of ratings) is attached only to `figs1d`. I raised it for the EEG regressions too.
- The "reviewed" line leaves out that I read the behavior and participants tables and tested the helper on synthetic data.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 normalization | Resolved. Both versions are given in the conclusions and in section 9. |
| B2 head models | Resolved as far as the data allow. Skull, scalp threshold, registration and covariance are varied. |
| B3 sub-01 registration | Resolved. The 20-degree turn is shown (cell 18), a correction is made, and results without the subject are given. The correction assumes a usual cap position, which is stated. |
| B4 seeds | Resolved by the 10,000-permutation runs. `fig4g` does not survive its run. |
| B5 `figs7` rule | Resolved. |
| B6 ratings | Stated, and variants were added. The conclusion drawn from them is wrong (2a). |
| B7 resting state | Resolved. |
| B8 p-values | Resolved. |
| B9 trial counts | Mostly resolved. Also leaving out trials after a miss gives 243 excluded, against 247 in the paper. |
| B10 post-error flag, B11 weak criteria | Resolved. |

**What remains and bears on a conclusion**
1. Compare variants with the main analysis under the same seed, and correct cells 52, 58, 67, 130 and 132 and the matching notes.
2. Correct the reasons given for the changes in `fig4g`, `figs3` and `fig3g-dbs-separate-from-interference`. Crediting the registration would need a run on the main mesh that changes it alone.
3. The DBS theta result in left aIFG depends on sub-01. Without this subject there is no stimulus-locked cluster (cell 48). The notebook says this.
4. Failures on source evoked potentials still cannot be assigned to the paper. The notebook says this in its Summary and for `fig4c` and `fig3g-dbs-separate-from-interference`.

## 4. Critical findings

No finding in the attempt record is rated `critical`, and none gives `versions` or `fixed_in`. I would not raise any to `critical`: the outputs show no duplicated, mislabeled or misaligned recordings (cell 5).

Finding 3 (sub-01 fiducials) is correctly `major`. Its named cell (11) shows the 25 mm nasion and the points on the forehead. The 20-degree turn it also states is shown in cell 18, which the finding does not name.

## End of run

14 turns, 3 minutes, $2.20 at API prices, result: success.
