# uhlmann-2020 · author-revise-1 · run 52038103508

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/uhlmann-2020 transcripts/uhlmann-2020 paper questions | head -80; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat transcripts/uhlmann-2020/verifier-1-report.md
```

```
**Verification report, round 1: Uhlmann et al. 2020 (doi:10.1002/hbm.24958), Zenodo 2621302**

The claims file has 25 claims. I judge 23 reproduced and 2 blocked.

The map and eigenvariate claims rest on the authors' own processed outputs. For those, "reproduced" means the deposit agrees with the paper, not that the images were reanalysed.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3b-threshold-agency | reproduced | Cell 20: active 228.8 ms, passive 183.1 ms, F = 20.7625, p = .0002, all within tolerance. The direction and p < .05 also hold in both refits (cell 21). |
| fig3b-threshold-agency-self | reproduced | Cell 20: 222.9 and 184.6 ms, F = 7.524, p = .0119. Both refits stay within tolerance (F = 7.10 and 8.25). |
| fig3b-threshold-agency-other | reproduced | Cell 20: 234.7 and 181.6 ms, F = 23.599, p = .0001. |
| threshold-no-hand-identity-effect | reproduced | Cell 20: F = 0.185, p = .671. The refits give p = .62 and .60. |
| threshold-no-interaction | reproduced | Cell 20: F = 0.986, p = .332, interaction −14.9 ms. The refits give p = .32 and .21. |
| slope-no-effects | reproduced, with a caveat | Cell 29, deposited slopes: p = .398, .125 and .320, matching the paper. One refit check, the standard deviation under reading (b), gives hand identity p = .048 (problem 1). |
| movement-duration-no-difference | reproduced | Cell 31, all logged durations: 1,228 and 1,239 ms, \|t\| = 0.214, p = .833. Valid trials only give p = .820. Only the fMRI session has durations. |
| ownership-rating-self-higher | reproduced | Cell 34: 7.61 and 4.83, t(22) = 3.959, p = .0007, d = 0.83. |
| tables1-hands-distinguishable | reproduced | Cell 34: 2.739 and 1.696, within tolerance. |
| prep-threshold-no-effects | reproduced | Cell 37: p = .201, .390 and .177. Both refits are also nonsignificant. |
[... 82 more lines not kept]
```

```
<persisted-output>
Output too large (53.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b651a13c-f81c-4092-9127-a332d83263f3/tool-results/bqwzrqr6y.txt

Preview (first 2KB):
Sun Dec 27 01:34:15 UTC 2026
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
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/uhlmann-2020; cat README.md entry.yaml requirements.in uhlmann.py; ls ../../attempts | grep uhl; ls -R ../../attempts/uhlmann* ../../claims/uhlmann* ../../questions/uhl* ../../transcripts/uhlmann* ../../executed/uhl* 2>&1
```

```
Exit code 2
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
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n 400,760p
```

```
400:An entry is a directory `entries/<paper>/` holding
401:`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
402:module.
403:
404:- **Stream the data** from the archive, at a pinned version of the dataset
405:  ([archives.md](archives.md)). Do not download files to disk or read local
406:  paths.
407:- **Compute every result from the data.** No embedded numbers, arrays or
408:  images, and no figures read from files.
409:- **Take every random seed from the claim.** Do not choose one. The seed of a
410:  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
411:  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
412:  second generator for the same claim adds 1 to the seed, a third adds 2. Two
413:  attempts on a claim then start from the same seed, and each claim's section
414:  has its own generator, so that adding a cell earlier does not change its
415:  numbers. Never make a generator without a seed.
416:- **Say how much the seed matters.** A result that depends on random draws (a
417:  shuffle or permutation test, a bootstrap, a random split, a random start)
418:  is computed under the claim's seed and under four more: the seed plus 1000,
419:  2000, 3000 and 4000. Give the range of the measured value over the five in
[... 341 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/uhlmann-2020/uhlmann.py",
 "limit": 215
}
```

```
1	"""Loading and measures for Zenodo record 2621302 (Uhlmann et al. 2020, doi:10.1002/hbm.24958).
2	
3	Where the parameters come from:
4	
5	- Column codes: the record's readme.pdf (agency 0 active, 1 passive; hand identity 0 own, 1 other).
6	- Psychometric fit, ANOVA, voxel threshold (u = 3.185 in the files, 3.19 in the paper), 83 voxels,
7	  18-neighbour clusters, the 8 mm rule for finding a reported cluster: the claims file
8	  (claims/uhlmann-2020.yaml, opening comment), which cites the paper's Methods.
9	- Local maxima: a voxel at least as high as its 18 neighbours. `spaced_maxima` keeps the highest
10	  three more than 8 mm apart, SPM's default table, which is the layout of the paper's tables
11	  (standard choice).
12	- AAL atlas: Tzourio-Mazoyer et al. 2002, as the paper cites, in the "AAL for SPM12" release
13	  (ROI_MNI_V4). The paper does not state the release. AAL2 (ROI_MNI_V5) is run as a variant
14	  where the outcome could depend on it, and gives the same counts.
15	"""
16	
17	import gzip
18	import hashlib
19	import io
20	import os
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/uhlmann-2020-01.yaml; sed -n 1,300p attempts/uhlmann-2020-01.yaml
```

```
416  3023 20659 attempts/uhlmann-2020-01.yaml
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
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 300,900p attempts/uhlmann-2020-01.yaml
```

**Agent calls Bash**

```bash
sed -n 1,130p claims/uhlmann-2020.yaml
```

```
# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
# its title and description on the archive ("Data supporting the findings of the publication", with
# details said to be in a readme file).
#
# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
# seen. No claim rests on a value read from a plot.
#
# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
# below refers to the defaults of Psignifit4, they were read in that toolbox's own repository
# (https://github.com/wichmann-lab/psignifit, commit 5f7241f6288c7dd3e1b34353118ca919ad28e51b,
# psignifit.m and getThreshold.m). That is third-party software, not the paper's code, and the
# paper does not state its version or options.
[... 110 more lines not kept]
```

```
of one cluster reach into the right middle occipital region, with a largest T of 3.298. The largest
    T elsewhere in the sensory regions is below 3.185 and not in the file. One local maximum is in the
    right superior temporal gyrus (64, -4, -10, T = 3.34), as Table 2 lists.
  deviations:
  - The deposited T map, thresholded by the authors, is compared with the paper's table. The group model
    is not rerun, because the record holds no image of any participant.
  - Reading (b), a group model with a subject factor, cannot be run without the participants' images.
    The map headers give a threshold of T = 3.185, which is p = .001 for 88 degrees of freedom, reading
    (a).
  - AAL labels come from the "AAL for SPM12" release (ROI_MNI_V4). The paper cites Tzourio-Mazoyer et
    al. (2002) and does not state the release (Methods, Functional and anatomical data preprocessing and
    analysis, last paragraph).
- claim: fig5b-interaction-pattern
  outcome: reproduced
  notebook: reproduce_uhlmann_2020.ipynb
  output: claim:fig5b-interaction-pattern
  notes: Passive minus active for the own hand is 0.46 to 1.41 across the eight clusters (p = .010 or
    lower in each), and for the other hand -0.29 to 0.12. In the right middle temporal cluster the other
    hand shows the reverse, more signal for active movements (p = .026).
  deviations:
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
for i,c in enumerate(n['cells'][:30]):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags')} {c.get('id')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('>>',''.join(t)[:1800])
E
```

```
#### 0 markdown None c00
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

[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
for i,c in enumerate(n['cells']):
    if i<30: continue
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags')} {c.get('id')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('>>',''.join(t)[:1800])
E
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b651a13c-f81c-4092-9127-a332d83263f3/tool-results/b5zyim63m.txt

Preview (first 2KB):
#### 30 markdown None c30
**Result: reproduced.** The main effect of hand identity is not significant: F(1, 22) = 0.185, p = .671. The refits agree (p = .618 and .599).

#### 31 markdown None c31
### threshold-no-interaction

> The effect of agency on thresholds does not depend significantly on whose hand is seen.

Source: Results, Behavioral results, paragraph 1.

#### 32 markdown None c32
**Result: reproduced.** The interaction is not significant: F(1, 22) = 0.986, p = .332, and the effect of agency is 14.9 ms smaller for the own
hand than for the other hand. The refits agree (p = .319 and .205).

#### 33 markdown None c33
### slope-no-effects
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b651a13c-f81c-4092-9127-a332d83263f3/tool-results/b5zyim63m.txt
```

```
agency                  0.1279  0.7240         -0.0377           2.1343
hand identity           2.4254  0.1337          0.0561         -12.1571
agency x hand identity  1.6192  0.2165          0.0252           5.4220 

refit, reading (a), standard deviation, ms
  means: {'actSelf': 64.3, 'pasSelf': 59.21, 'actOther': 77.32, 'pasOther': 78.46}
                             F       p  partial omega2  mean difference
agency                  0.1482  0.7040         -0.0368           1.9730
hand identity           3.2329  0.0859          0.0851         -16.1323
agency x hand identity  0.5429  0.4690         -0.0194           3.1118 

refit, reading (a), derivative at the threshold, per ms
  means: {'actSelf': 0.006818, 'pasSelf': 0.00746, 'actOther': 0.006157, 'pasOther': 0.00624}
                             F       p  partial omega2  mean difference
agency                  0.9393  0.3430         -0.0025          -0.0004
hand identity           3.9148  0.0605          0.1083           0.0009
agency x hand identity  0.7937  0.3826         -0.0087          -0.0003 

refit, reading (b), st

[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b651a13c-f81c-4092-9127-a332d83263f3/tool-results/b5zyim63m.txt
```

```
Temporal_Mid_R: x 38 to 66, y -70 to -32, z -4 to 22


#### 54 markdown None c54
**Result: reproduced.** The cluster has voxels in all 14 regions. The coverage is thin in some: 1 voxel in the left cuneus, 7 in the left superior occipital and 9 in the left inferior
occipital region. The later AAL2 release gives the same counts, so the outcome does not depend on which of the two the authors used.

#### 55 markdown None c55
### table1-active-over-passive-none

> No cluster is significantly more activated during active than during passive movements.

Source: Results, Main effects of agency and hand identity, paragraph 1; Table 1, Active > Passive.

### table1-self-over-other

> Seeing the own hand gives more activation than seeing someone else's hand in a cluster in the calcarine region of both hemispheres that extends to the left lingual gyrus.

Source: Results, Main effects of agency and hand identity, paragraph 2; Table 1, Self > Other.

[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A45 "id: slope-no-effects\|id: passive-over-active-visual\|id: table1-active-over\|id: table1-self-over\|id: fig5b\|id: movement-duration\|id: tables1-hands" claims/uhlmann-2020.yaml | cut -c1-170; python tools/entry.py --help | head -30; ls executed/uhlmann-2020; grep -ln "verifications" attempts/*.yaml | head -3
```

```
209:- id: slope-no-effects
210-  statement: The slopes of the psychometric functions show no significant effect of agency, of hand
211-    identity, or of their interaction.
212-  source: Results, Behavioral results, paragraph 1
213-  quote: The analysis of slopes revealed no significant effects, agency, F (1, 22) = 0.744, p =
214-    .398, ω p 2 = −0.011; hand identity, F (1, 22) = 2.541, p = .125, ω p 2 = 0.060; agency × hand
215-    identity, F (1, 22) = 1.036, p = .320, ω p 2 = 0.001.
216-  statistics:
217-  - about: agency
218-    test: repeated-measures ANOVA
219-    statistic: F(1, 22) = 0.744, partial omega squared = -0.011
220-    p: 0.398
221-    n: 23 participants
222-  - about: hand identity
223-    test: repeated-measures ANOVA
224-    statistic: F(1, 22) = 2.541, partial omega squared = 0.060
225-    p: 0.125
226-    n: 23 participants
227-  - about: interaction of agency and hand identity
228-    test: repeated-measures ANOVA
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 1,400p tools/entry.py | grep -n "def \|uv\|venv" | head -40; ls -a ~ | head -30; which uv python; python - <<'E'
import json
n=json.load(open('entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'));print(n['metadata'],len(n['cells']),n['cells'][3].keys())
E
mkdir -p $TMPDIR/pdf && curl -sL https://zenodo.org/api/records/2621302/files/readme.pdf/content -o $TMPDIR/pdf/readme.pdf; md5sum $TMPDIR/pdf/readme.pdf; which pdftotext && pdftotext -layout $TMPDIR/pdf/readme.pdf - ; python -c "import nibabel,scipy,psignifit" ; python -c "import pypdf"
python - <<'E'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.safe_load(open(f))
    if 'verifications' in d and d['provenance']['agent'].get('protocol')=='pilot-20':
        print(f); print(yaml.safe_dump(d['verifications'][0],sort_keys=False,width=110)[:3500]);break
E
```

**Agent calls Bash**

```bash
ls schemas; python - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f)); 
    def find(o,k):
        if isinstance(o,dict):
            if k in o: return o[k]
            for v in o.values():
                r=find(v,k)
                if r: return r
    print(f,json.dumps(find(s,'verifications'),indent=1)[:5000])
E
```

Result: the fetched text is not kept.

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json {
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
    "format": "date"
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v 2>&1 | tail -2; uv pip install -q --python v/bin/python -r ~/work/encore-registry/encore-registry/entries/uhlmann-2020/requirements.lock.txt pypdf 2>&1 | tail -5
cat > proto.py <<'E'
import sys; sys.path.insert(0,'entries/uhlmann-2020')
import uhlmann as u, numpy as np, io, pypdf, zipfile, fsspec, inspect
d=u.load(); print(*d['files'],sep='\n')
b=u.read_bytes(u.URL.format('readme.pdf'))
for i,p in enumerate(pypdf.PdfReader(io.BytesIO(b)).pages): print('--- page',i+1); print(p.extract_text())
try:
    with fsspec.open(u.URL.format('4_video_demonstration.zip'),block_size=2**16) as f: print(zipfile.ZipFile(f).namelist())
except Exception as e: print('VIDEO',repr(e))
M=d['maps'];A=M['act-baseline']['t'];P=M['pas-baseline']['t'];X=M['passive-active']['t']
both=~np.isnan(A)&~np.isnan(P); r=(P-A)/np.sqrt(2)
c=both&~np.isnan(X)
print('both',both.sum(),'A only',(~np.isnan(A)&np.isnan(P)).sum(),'P only',(~np.isnan(P)&np.isnan(A)).sum())
q=r[c]-X[c]; print('calib n',c.sum(),'r',np.corrcoef(r[c],X[c])[0,1],'slope0',(r[c]*X[c]).sum()/(X[c]**2).sum(),'diff mean sd',q.mean(),q.std(),np.percentile(q,[0,1,5,50,95,99,100]))
bl=both&np.isnan(X); print('both, X blank',bl.sum(),'of these recon>3.185',(r[bl]>3.185).sum(), 'X present but recon<=3.185',(r[c]<=3.185).sum())
v=np.where(both,-r,np.nan); i=np.unravel_index(np.nanargmax(v),v.shape); print('max A>P',v[i],u.mni(M['act-baseline'],i),A[i],P[i],np.nansum(v>3.185))
s={'t':np.where(v>3.185,v,np.nan)}
print([k['size'] for k in [dict(size=int(n)) for n in np.bincount(u.ndimage.label(np.nan_to_num(v)>3.185,u.NEIGHBOURS)[0].ravel())[1:]]])
ao=~np.isnan(A)&np.isnan(P); w=np.where(ao,(A-3.185)/np.sqrt(2),np.nan)
i=np.unravel_index(np.nanargmax(w),w.shape); print('A only: floor of A>P max',w[i],u.mni(M['act-baseline'],i),A[i]); print('A only: A max',np.nanmax(np.where(ao,A,np.nan)))
label,_=u.load_aal(M['act-baseline']); l2,_=u.load_aal(M['act-baseline'],'V5')
for n in ['Hippocampus_L','Amygdala_L','ParaHippocampal_L','Precentral_L','Postcentral_L','Postcentral_R','Lingual_L','Occipital_Mid_R']: print(n,(label==n).sum(),(l2==n).sum(),((label==n)!=(l2==n)).sum())
E
v/bin/python proto.py
```

```
behavioral_data/behavioral_raw_data_fMRI_session.txt
behavioral_data/PF_thresholds_slopes_fMRI_session.txt
fMRI_data/baseline_contrasts/
fMRI_data/baseline_contrasts/2nd_level_images/
fMRI_data/baseline_contrasts/2nd_level_images/act-baseline.nii
fMRI_data/baseline_contrasts/2nd_level_images/pas-baseline.nii
fMRI_data/interaction_agency_hand_identity/
fMRI_data/interaction_agency_hand_identity/2nd_level_images/
fMRI_data/interaction_agency_hand_identity/2nd_level_images/interaction_agency_x_hand_identity.nii
fMRI_data/interaction_agency_hand_identity/eigenvariates/
fMRI_data/interaction_agency_hand_identity/eigenvariates/AG_left.txt
fMRI_data/interaction_agency_hand_identity/eigenvariates/AG_right.txt
fMRI_data/interaction_agency_hand_identity/eigenvariates/MedFG_left.txt
fMRI_data/interaction_agency_hand_identity/eigenvariates/MFG_left.txt
fMRI_data/interaction_agency_hand_identity/eigenvariates/MTG_right.txt
fMRI_data/interaction_agency_hand_identity/eigenvariates/Precuneus_left.txt
fMRI_data/interaction_agency_hand_identity/eigenvariates/SFG_left.txt
fMRI_data/interaction_agency_hand_identity/eigenvariates/SFG_right.txt
fMRI_data/main_effects/
fMRI_data/main_effects/2nd_level_images/
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > p2.py <<'E'
import sys; sys.path.insert(0,'entries/uhlmann-2020')
import uhlmann as u, numpy as np
M=u.load()['maps'];A=M['act-baseline']['t'];P=M['pas-baseline']['t'];X=M['passive-active']['t']
a,p,x=[~np.isnan(v) for v in(A,P,X)]
c=a&p&x
D=np.c_[P[c],-A[c]]
(al,be),*_=np.linalg.lstsq(D,X[c],rcond=None); res=D@[al,be]-X[c]
print('coef',al,be,'res max',abs(res).max(),'rms',res.std(), 'X range',X[c].min(),X[c].max(),'P',P[c].min(),P[c].max(),'A',A[c].min(),A[c].max())
D3=np.c_[D,np.ones(c.sum())]; k,*_=np.linalg.lstsq(D3,X[c],rcond=None); print('with intercept',k,abs(D3@k-X[c]).max())
# halves by hemisphere / z
z=np.indices(A.shape)[2][c]
for h in (z<np.median(z),z>=np.median(z)):
    k2,*_=np.linalg.lstsq(D[h],X[c][h],rcond=None); print('fit half',k2,'max err other half',abs(D[~h]@k2-X[c][~h]).max())
R=np.where(a&p,be*A-al*P,np.nan)
print('both',(a&p).sum(),'P>A recon >3.185 but X blank',((-R>3.185)&~x).sum())
bb=(-R>3.1854)&~x; print([int(n) for n in np.bincount(u.ndimage.label(bb,u.NEIGHBOURS)[0].ravel())[1:]])
i=np.unravel_index(np.nanargmax(R),R.shape); print('max A>P',R[i],u.mni(M['act-baseline'],i),A[i],P[i],'n>3.185',np.nansum(R>3.185))
lab,_=u.ndimage.label(np.nan_to_num(R)>3.1854,u.NEIGHBOURS); print(np.bincount(lab.ravel())[1:])
ao=a&~p; W=np.where(ao,be*A-al*3.1854,np.nan); print('A only',ao.sum(),'floor>3.185',np.nansum(W>3.1854),'max floor',np.nanmax(W),u.mni(M['act-baseline'],np.unravel_index(np.nanargmax(W),W.shape)))
print('X present, not both',(x&~(a&p)).sum(), 'none known',(~a&~p&~x).sum(),'p only',(p&~a).sum())
# upper bound of A>P where only P is present: A<=3.1854
po=p&~a; U=np.where(po,be*3.1854-al*P,np.nan); print('P only: upper',np.nanmax(U))
E
v/bin/python p2.py
```

```
coef 1.0853969541772526 1.1003498682826962 res max 1.6935291764497151e-06 rms 4.664846850407733e-07 X range 3.1854782104492188 5.920348644256592 P 6.175853252410889 15.290975570678711 A 3.1865081787109375 12.002079010009766
with intercept [ 1.08539699e+00  1.10034990e+00 -1.33153583e-07] 1.7009599551087717e-06
fit half [1.08539695 1.10034986] max err other half 1.7262173104271028e-06
fit half [1.08539695 1.10034986] max err other half 1.477155171514255e-06
both 26595 P>A recon >3.185 but X blank 4
[4]
max A>P 2.8054759698756806 (-6, 0, 78) 6.587147235870361 4.093148231506348 n>3.185 0
[]
A only 1629 floor>3.185 0 max floor 2.3592744002253165 (-2, 0, 76)
X present, not both 28433 none known 525992 p only 14597
P only: upper 0.047408452886739116
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > p3.py <<'E'
import sys; sys.path.insert(0,'entries/uhlmann-2020')
import uhlmann as u, numpy as np
M=u.load()['maps'];A=M['act-baseline']['t'];P=M['pas-baseline']['t'];X=M['passive-active']['t']
a,p,x=[~np.isnan(v) for v in(A,P,X)]
l,_=u.load_aal(M['act-baseline']); g=l!='unlabelled'
print('AAL',g.sum(),'exact',(g&a&p).sum(),'x elsewhere',(g&x&~(a&p)).sum(),'p only not x',(g&p&~a&~x).sum(),'p or x',(g&(p|x)).sum(),'rest',(g&~(p|x)).sum(),'rest with a',(g&a&~p&~x).sum(), 'all a only not x',(a&~p&~x).sum())
rest=~(p|x)
import collections; print(collections.Counter(l[g&rest]).most_common(12))
E
v/bin/python p3.py
cd ~/work/encore-registry/encore-registry; python - <<'E'
import json
n=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
print(''.join(n['cells'][34]['outputs'][0]['text'])[-900:])
c=json.load(open('entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
print([i for i,(x,y) in enumerate(zip(n['cells'],c['cells'])) if x['source']!=y['source']])
E
grep -n "def lock" -A45 tools/entry.py; grep -n "^    pypdf\|^[a-z].*==" entries/uhlmann-2020/requirements.lock.txt | wc -l; grep -ln pypdf entries/*/requirements.in | head -3; head -5 entries/uhlmann-2020/requirements.lock.txt; git status --short | head
```

```
AAL 185405 exact 25484 x elsewhere 23235 p only not x 9437 p or x 58156 rest 127249 rest with a 1061 all a only not x 1629
[('Frontal_Mid_R', 4545), ('Frontal_Mid_L', 4113), ('Temporal_Mid_L', 3677), ('Frontal_Sup_R', 3127), ('Temporal_Inf_L', 3047), ('Temporal_Inf_R', 2984), ('Temporal_Mid_R', 2845), ('Precuneus_L', 2436), ('Frontal_Inf_Tri_L', 2268), ('Precentral_R', 2139), ('Temporal_Sup_R', 2117), ('Cerebelum_Crus1_R', 2083)]
  0.3826         -0.0087          -0.0003 

refit, reading (b), standard deviation, ms
  means: {'actSelf': 71.31, 'pasSelf': 69.39, 'actOther': 88.8, 'pasOther': 87.12}
                             F       p  partial omega2  mean difference
agency                  0.0961  0.7595         -0.0391           1.8025
hand identity           4.3910  0.0479          0.1238         -17.6110
agency x hand identity  0.0007  0.9786         -0.0434           0.1232 

refit, reading (b), derivative at the threshold, per ms
  means: {'actSelf': 0.006443, 'pasSelf': 0.00673, 'actOther': 0.005683, 'pasOther': 0.00593}
                             F       p  partial omega2  mean difference
agency                  0.5037  0.4854         -0.0211          -0.0003
hand identity           4.0117  0.0577          0.1115           0.0008
agency x hand identity  0.0041  0.9497         -0.0433          -0.0000 


[]
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json, re
P='entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'
raw=open(P).read(); n=json.loads(raw); C={c['id']:c for c in n['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def sub(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def cell(kind,i,s,tags=None):
    c={'cell_type':kind,'id':i,'metadata':{'tags':tags} if tags else {},'source':s.strip('\n').splitlines(keepends=True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
def after(i,*new):
    k=[c['id'] for c in n['cells']].index(i); n['cells'][k+1:k+1]=new
    C.update({c['id']:c for c in new})

sub('c00','| table1-active-over-passive-none | blocked: data missing |','| table1-active-over-passive-none | blocked: data missing (tested in part) |')
sub('c01','import time\n','import time\nfrom importlib.metadata import version\n')
put('c01',src('c01').rstrip('\n')+'\nprint({p: version(p) for p in ("psignifit", "scipy", "numpy", "pandas", "nibabel")})')
after('c02',
 cell('markdown','c02a','''The column codes and the definition of the deposited slopes come from the record's `readme.pdf`. These are the lines used.'''),
 cell('code','c02b','''readme = u.readme_lines()
for words in ("actively generated", "own hand", "trial was", "th:", "sl:", "movement durations", "were not logged", "eigenvariates contains"):
    print(f"{words!r}:", *dict.fromkeys(l for l in readme if words in l), sep="\\n    ")''',['sanity']))
after('c07',
 cell('markdown','c07a','''The paper does not say which release of the AAL atlas it used. This compares the two releases on the grid of the maps, region by region.'''),
 cell('code','c07b','''label2, _ = u.load_aal(data["maps"]["passive-active"], "V5")
names = sorted(set(label.ravel()) - {"unlabelled"})
differ = {r: int(((label == r) != (label2 == r)).sum()) for r in names}
print("regions in the SPM12 release:", len(names), "; with the same voxels in AAL2:", sum(v == 0 for v in differ.values()))
print("regions that differ:", [r for r, v in differ.items() if v])
used = [f"{a}_{h}" for a in ("Lingual", "Occipital_Mid", "Calcarine", "Fusiform", "Occipital_Sup", "Cuneus", "Occipital_Inf", "Postcentral") for h in "LR"]
used += ["Hippocampus_L", "Amygdala_L", "ParaHippocampal_L", "Precentral_L", "Temporal_Sup_R"]
print("voxels that differ in the regions an outcome or its notes use:", {r: differ[r] for r in used})''',['sanity']))
put('c09','''### The maps are thresholded, and those of two reported contrasts are missing

All values below the threshold are blank, no map of a reverse contrast (active over passive, self over other) is
deposited, and no participant's contrast image is in the record. The cell lists every file of the three zips that are read.''')
sub('c10','images = [','print("all files:", *[f for f in data["files"] if not f.endswith("/")], sep="\\n  ")\nimages = [')
sub('c35','''The result is not stable to the fit for hand
identity: the standard deviations of the refits give p = .086 under reading (a) and p = .048 under reading (b).''',
'''The deposited slopes decide the outcome, as the claims file directs, but they
are derivatives at the threshold, and the paper defines the slope as a standard deviation. The refits give the paper's own quantity directly, and there
the result for hand identity depends on the fit: F = 3.23, p = .086 with both asymptotes free (a), and F = 4.39, p = .048 with both fixed at 0 (b),
where the function is 17.6 ms wider for the other hand. The absence of an effect of hand identity on slopes is therefore not a stable result. Agency and the interaction are not significant in any variant.''')
sub('c37','for name, x in (("valid','print("trials of the 23, excluded or not, with and without a logged duration:")\nprint(pd.crosstab(final.excludedTrials, final.movementDuration.isna().rename("no duration")).to_string())\nfor name, x in (("valid')
sub('c38','the values are the printed ones: 1,228 and 1,239 ms, t = -0.214, p = .833.','''the values are the printed ones: 1,228 and 1,239 ms, t = -0.214, p = .833.
The paper gives these durations where it describes the preparatory session, but the readme and this match place them in the fMRI session. 120 of the 2,208 trials have no logged duration.''')
sub('c42','telling the hands apart 1.70.','telling the hands apart 1.70. The claims file gives no criterion for these two means, so their expected values and tolerances decide.')
sub('c53','label2, _ = u.load_aal(data["maps"]["passive-active"], "V5")\n','')
put('c54','''**Result: reproduced, at the margin.** The cluster has voxels in all 14 regions, and the criterion counts any voxel. The outcome rests on one voxel in the left cuneus (0.1% of the region).
The left superior occipital region has 7 voxels and the left inferior occipital 9. With a minimum of 5 voxels 13 of 14 regions would count, and with 10 voxels 11, either of which would be a partial
reproduction. The later AAL2 release gives the same counts.''')
# blocked section
s=src('c55'); k=s.index('### table1-self-over-other'); put('c55',s[:k].rstrip())
put('c56',s[k:].rstrip())
so=cell('markdown','c56z','''**Result: blocked, data missing.** The record has a map for other over self only, with every value under the threshold left blank. The baseline maps average over the two hands,
so they say nothing about this contrast, and the reconstruction above has no counterpart here.''')
after('c55',
 cell('markdown','c55a','''The two baseline maps allow a partial test. In one group model with a single error covariance for all voxels, the T of passive over active is
a fixed combination of the T of passive and the T of active over baseline, a x T(passive) - b x T(active). With equal and independent errors both a and b would be 1/sqrt(2).
SPM estimates the covariance, so a and b are fitted here on the voxels where all three maps have a value, and checked by fitting them on one half of those voxels
and predicting the other. The T of active over passive is the negative of this combination.'''),
 cell('code','c55b','''maps = {k: data["maps"][k]["t"] for k in ("act-baseline", "pas-baseline", "passive-active")}
has = {k: ~np.isnan(t) for k, t in maps.items()}
act, pas, pa = (has[k] for k in maps)
three = act & pas & pa
simple = (maps["pas-baseline"] - maps["act-baseline"]) / np.sqrt(2)
print(f"voxels with a value in both baseline maps {int((act & pas).sum())}, in all three maps {int(three.sum())}")
print(f"equal and independent errors, (T passive - T active) / sqrt(2): correlation with the deposited map {np.corrcoef(simple[three], maps['passive-active'][three])[0, 1]:.4f}, "
      f"slope through 0 {(simple[three] * maps['passive-active'][three]).sum() / (maps['passive-active'][three] ** 2).sum():.3f}, "
      f"largest T active over passive {np.nanmax(-simple):.3f}")
a, b, error = u.agency_from_baselines(maps, three)
print(f"fitted: T(passive over active) = {a:.4f} x T(passive) - {b:.4f} x T(active), largest error {error:.1e}")
lower = np.indices(three.shape)[2] < np.median(np.argwhere(three)[:, 2])
for name, fit_on in (("lower", lower), ("upper", ~lower)):
    a2, b2, _ = u.agency_from_baselines(maps, three & fit_on)
    rest = three & ~fit_on
    print(f"  fitted on the {name} half ({int((three & fit_on).sum())} voxels): {a2:.4f}, {b2:.4f}; largest error in the other half "
          f"{np.abs(a2 * maps['pas-baseline'] - b2 * maps['act-baseline'] - maps['passive-active'])[rest].max():.1e}")

U_T, K = 3.185, 83
active_over_passive = b * maps["act-baseline"] - a * maps["pas-baseline"]
top = np.unravel_index(np.nanargmax(active_over_passive), pas.shape)
sizes = np.bincount(u.ndimage.label(np.nan_to_num(active_over_passive) > U_T, u.NEIGHBOURS)[0].ravel())[1:]
print(f"\\nactive over passive, both baseline maps: largest T {active_over_passive[top]:.3f} at {u.mni(data['maps']['act-baseline'], top)} "
      f"(T active {maps['act-baseline'][top]:.2f}, passive {maps['pas-baseline'][top]:.2f}); voxels above {U_T}: {int(sizes.sum())}; largest cluster {int(sizes.max(initial=0))} (a finding needs {K})")
print(f"passive over active map has a value, so the reverse is negative, outside those voxels: {int((pa & ~(act & pas)).sum())}")
only_pas, only_act = pas & ~act & ~pa, act & ~pas & ~pa
print(f"passive map only: {int(only_pas.sum())} voxels; largest T possible if the active T is at most {U_T}: {(b * U_T - a * maps['pas-baseline'][only_pas]).max():.3f}")
print(f"active map only: {int(only_act.sum())} voxels; T if the passive T is {U_T}: at most {(b * maps['act-baseline'][only_act] - a * U_T).max():.3f}, and higher where the passive T is lower")
atlas = label != "unlabelled"
settled = pas | pa
print(f"voxels in an AAL region: {int(atlas.sum())}; with a value in the passive or the passive over active map {int((atlas & settled).sum())} "
      f"({100 * (atlas & settled).sum() / atlas.sum():.1f}%); nothing can be said of the other {int((atlas & ~settled).sum())}")''',['claim:table1-active-over-passive-none']),
 cell('markdown','c55c','''**Result: blocked, data missing. A partial test does not contradict the claim.** The combination gives the deposited passive over active map to within 0.000002, so it is the authors' own
contrast and no approximation. Where both baseline maps have a value (26,595 voxels) the largest T of active over passive is 2.806, no voxel passes 3.185, and the largest cluster has 0 voxels.
The passive map or the passive over active map has a value in 31.4% of the voxels of the AAL regions. In the other 68.6% the contrast is unknown, for example where both conditions are below
baseline, so the absence of a cluster across the brain cannot be confirmed.'''))
after('c56',so)
sub('c66','(64, -4, -10, T = 3.34).','(64, -4, -10, T = 3.34).')
after('c67',cell('markdown','c67a','''The claims file asks for two assumptions to be stated: that the eigenvariates come from the contrast images that enter the group model, one per participant and condition, and that they
are not adjusted for effects of no interest. They would be needed to extract eigenvariates from images. Here the authors' own extracted values are used. The readme says only that they were
"extracted from the clusters specified in the file name", so whether the authors did it in this way is not known.'''))
sub('c68','print("clusters where the pattern holds:"','print("clusters where passive minus active is negative for the other hand:", int((pattern.other < 0).sum()))\nprint("clusters where the pattern holds:"')
sub('c70','For the other hand the mean difference lies between -0.29 and 0.12.','''For the other hand the mean difference lies between -0.29 and 0.12
and is negative in five of the eight clusters, so the signal is not suppressed for active movements there. In the right middle temporal cluster this reversal has p = .026, not corrected for the eight clusters.''')
sub('c83','| table1-active-over-passive-none | blocked: data missing |','| table1-active-over-passive-none | blocked: data missing (tested in part) |')
sub('c83','23 claims are reproduced and 2 are blocked.','''23 claims are reproduced and 2 are blocked. Two of the reproduced ones need a caveat. The absence of a hand identity effect on slopes holds for the deposited slopes, but one of the two
refits finds p = .048 on the standard deviation, the paper's definition. The cover of 14 visual regions rests on a single voxel in the left cuneus. Active over passive has no voxel above the
threshold in the part of the brain where it can be computed from the baseline maps.''')
sub('c83','The eigenvariates are\nthe deposited ones.','The eigenvariates are\nthe deposited ones. The refits use the Python version of Psignifit 4, not the MATLAB toolbox.')
json.dump(n,open(P,'w'),indent=1,ensure_ascii='\\u' in raw); open(P,'a').write('\n' if raw.endswith('\n') else '')

H='entries/uhlmann-2020/uhlmann.py'; s=open(H).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('''AAL2 (ROI_MNI_V5) is run as a variant
  where the outcome could depend on it, and gives the same counts.
''','''AAL2 (ROI_MNI_V5) is compared with it
  region by region in the notebook, and every region an outcome uses has the same voxels in both.
- `agency_from_baselines`: not a method of the paper. In one general linear model with one error covariance
  for all voxels, the T of a difference of two contrasts is a fixed linear combination of their Ts. Its two
  coefficients are fitted to the deposited maps, and the fit's error shows whether the relation holds.
''')
r('''def load():
''','''def readme_lines():
    """The text of the record's readme.pdf, which defines the columns, line by line."""
    import pypdf
    pages = pypdf.PdfReader(io.BytesIO(read_bytes(URL.format("readme.pdf")))).pages
    return [line.strip() for page in pages for line in page.extract_text().splitlines()]


def load():
''')
r('''def spaced_maxima(''','''def agency_from_baselines(maps, where):
    """a, b and the largest error of T(passive over active) = a T(passive) - b T(active), least squares over `where`."""
    x = np.column_stack([maps["pas-baseline"][where], -maps["act-baseline"][where]])
    y = maps["passive-active"][where]
    (a, b), *_ = np.linalg.lstsq(x, y, rcond=None)
    return a, b, np.abs(x @ [a, b] - y).max()


def spaced_maxima(''')
open(H,'w').write(s)
E
python $TMPDIR/edit.py && git diff --stat
sed -i 's/^psignifit$/psignifit\npypdf/' entries/uhlmann-2020/requirements.in
python tools/entry.py lock entries/uhlmann-2020 && git diff entries/uhlmann-2020/requirements.lock.txt entries/uhlmann-2020/entry.yaml
date -u; (time python tools/entry.py all entries/uhlmann-2020) 2>&1 | tail -30
```

```
entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb | 188 +++++++++++++++++++---
 entries/uhlmann-2020/uhlmann.py                   |  22 ++-
 2 files changed, 188 insertions(+), 22 deletions(-)
wrote uhlmann-2020/requirements.lock.txt (Python 3.13, with hashes)
diff --git a/entries/uhlmann-2020/requirements.lock.txt b/entries/uhlmann-2020/requirements.lock.txt
index 40d67b8f..6e5c00cf 100644
--- a/entries/uhlmann-2020/requirements.lock.txt
+++ b/entries/uhlmann-2020/requirements.lock.txt
@@ -1382,6 +1382,10 @@ pyparsing==3.3.4 \
     --hash=sha256:908d480b884e4c8418067f47abf4c4a90ac920b2b4e9436d6ca18080337b2dac \
     --hash=sha256:dc235457bb2f8ec8dd7c902195634c4287a65c7a8cd616570a530538299fc260
     # via matplotlib
+pypdf==7.4.2 \
+    --hash=sha256:50c057d2928b337757944aff50d9da4f72666381f9f94f3684f490f1380bd3f7 \
+    --hash=sha256:f1051628b0743fbbb547b7d2a2cfac8a66dafd038605502b8a0f5fd815ce9f59
+    # via -r requirements.in
 python-dateutil==4.0.0 \
     --hash=sha256:a5e246f79eb80475e691bf93862cead98decd8a498cf53ba0516fcdc0f50dc1c \
     --hash=sha256:d7295ff14fdc0f92f662100bfb6c551d160ca090f2939f1ec5b9794265c03f06
Sun Dec 27 01:36:54 UTC 2026
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
for c in n['cells']:
    if c['id'] in('c01','c02b','c07b','c10','c37','c53','c55b','c68'):
        print('\n####',c['id'])
        for o in c['outputs']: print(''.join(o.get('text','') or o.get('data',{}).get('text/plain','')) if o['output_type']!='error' else o)
E
git status --short | grep -v '^??'; git status --short executed
```

```
#### c01
read record 2621302 in 2 s; MD5 of each zip matches the record's
{'psignifit': '4.3', 'scipy': '1.18.1', 'numpy': '2.5.5', 'pandas': '3.1.2', 'nibabel': '5.5.0'}


#### c02b
'actively generated':
    4 agency 0 = movement was actively generated
     act: actively generated movements
    5 agency 0 = movement was actively generated
'own hand':
    5 hand identity 0 = participants saw their own hand
     self: participants saw their own hand
    6 hand identity 0 = participants saw their own hand
     ownHandSelf: How much did you feel that you were seeing your own hand during trials with your own hand? 1 (very weak) – 10
     otherHandSelf: How much did you feel that you were seeing your own hand during trials with the other hand? 1 (very weak) – 10
     handsDistinguish: How difficult was it to distinguish your own hand from the other hand? 1 (very easy) – 10 (very difficult)
'trial was':
    7 excluded trials 0 = trial was valid
    1 = trial was excluded from further analyses
[... 126 more lines not kept]
```

**Agent**

The re-run passes and the numbers match, apart from one rounding (2.805, where I had written 2.806). I'll make the remaining text and record edits together, so only one more full run is needed.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import re, yaml, textwrap, json
P='entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'
t=open(P).read()
def r(a,b):
    global t; assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
r('is 2.806, no voxel','is 2.805, no voxel')
r("so it is the authors' own\\n","so the reverse\\n")
r("contrast and no approximation. Where","contrast follows from it without approximation. Where")
r("The passive map or the passive over active map has a value in 31.4% of the voxels of the AAL regions. In the other","The passive map or the passive over active map has a value in 31.4% of the voxels of the AAL regions, and there a cluster is ruled out if the active T is\\\\u2264".replace("\\\\u2264"," at most 3.185 where its map is blank")+". In the other")
json.loads(t); open(P,'w').write(t)

P='entries/uhlmann-2020/README.md'; t=open(P).read()
r('| table1-active-over-passive-none | Blocked: data missing |','| table1-active-over-passive-none | Blocked: data missing, tested in part |')
r('Checks made on the files,','''Two of the reproduced claims need a caveat. The absence of a hand identity effect on slopes holds for the deposited
slopes, but one of two refits finds an effect (p = .048) on the standard deviation, which is how the paper defines the
slope. The cover of 14 visual regions rests on one voxel in the left cuneus. For active over passive, the T map can be
computed exactly from the two baseline maps where both have values, and no voxel there passes the threshold; the other
parts of the brain cannot be tested.

Checks made on the files,''')
r('and every row of Tables 1, 2 and S2 against the maps and the AAL atlas.','every row of Tables 1, 2 and S2 against the maps and the AAL atlas,\nand two releases of that atlas against each other.')
open(P,'w').write(t)

P='attempts/uhlmann-2020-01.yaml'; t=open(P).read(); before=yaml.safe_load(t)
d=yaml.safe_load(t); O={o['claim']:o for o in d['outcomes']}
def s(c,k,a,b):
    assert O[c][k].count(a)==1,(c,a,O[c][k]); O[c][k]=O[c][k].replace(a,b)
s('slope-no-effects','notes','For hand identity the standard deviations of the refits give p = .086 under reading (a) and F = 4.39, p = .048 under reading (b), so with both asymptotes fixed at 0 the refit would find an effect. The deposited fits decide the outcome, as the claims file directs.',
 "The paper defines the slope as a standard deviation. On the standard deviations of the refits, hand identity gives F = 3.23, p = .086 under reading (a) and F = 4.39, p = .048 under reading (b) (17.6 ms wider for the other hand), so with both asymptotes fixed at 0 the refit finds an effect, and its absence is not stable to the fit. Agency and the interaction are not significant in any variant. The deposited fits decide the outcome, as the claims file directs.")
s('movement-duration-no-difference','notes','120 of 2,208 trials have no logged duration.','120 of 2,208 trials have no logged duration, 109 of them not marked as excluded; the readme says such trials were kept.')
s('tables1-hands-distinguishable','notes','medians 2 and 1.','medians 2 and 1. The claims file gives no criterion for this claim, so its expected values and tolerances decide.')
s('passive-over-active-visual-areas','notes','11 regions have at least 10.','The outcome rests on the one voxel in the left cuneus (0.1% of the region), as the criterion counts any voxel. 13 regions have at least 5 voxels and 11 at least 10, and with either as the minimum the claim would be partially reproduced.')
o=O['table1-active-over-passive-none']; o['output']='claim:table1-active-over-passive-none'
o['notes']=("No map of this contrast is deposited, and all values below T = 3.185 are blank in the passive over active map. A partial test uses the two baseline maps. "
 "On the 1,742 voxels where all three maps have a value, T(passive over active) = 1.0854 x T(passive) - 1.1003 x T(active) with a largest error of 0.000002, also when fitted on one half of the voxels and checked on the other. "
 "With this relation, the largest T of active over passive in the 26,595 voxels with both baseline values is 2.805, at (-6, 0, 78), no voxel passes 3.185 and the largest cluster has 0 voxels, which does not contradict the claim. "
 "It cannot confirm it, because the passive or the passive over active map has a value in only 31.4% of the voxels of the AAL regions, and the contrast is unknown in the rest. The images needed to compute it are not deposited.")
o['deviations']=['The partial test is not a method of the paper. It rests on one group model with a single error covariance for all voxels, for which the T of a difference is a fixed combination of the two Ts. The fit to the deposited map shows that this holds.']
o=O['table1-self-over-other']; o['notes']+=' The baseline maps average over the two hands, so they give no partial test.'
s('fig5b-interaction-pattern','notes','and for the other hand -0.29 to 0.12.','and for the other hand -0.29 to 0.12, negative in five of the eight, so the signal is not suppressed for active movements there.')
s('fig5b-interaction-pattern','notes','(p = .026)','(p = .026, not corrected for eight clusters)')
O['fig5b-interaction-pattern']['deviations']=["The eigenvariates are the authors' own, as deposited. The claims file asks for two assumptions, that they come from the contrast images that enter the group model and that they are unadjusted. Both would be needed only to extract eigenvariates from images, so the outcome does not rest on them. The readme does not say whether they describe what the authors did."]
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        o['deviations'][i]=x.replace('use the Python version of Psignifit 4,','use the Python version of Psignifit 4 (package psignifit 4.3),')
        if 'does not state the release' in x: o['deviations'][i]+=' The later AAL2 release has the same voxels in every region this outcome uses.'
f=d['findings'][0]; a='and two of the paper\'s findings cannot be tested.'
assert a in f['statement']; f['statement']=f['statement'].replace(a,"one of the paper's findings (self over other) cannot be tested, and another (nothing for active over passive) only in part of the brain.")

V={ # reason (from the report), response
'fig3b-threshold-agency':("Cell 20: active 228.8 ms, passive 183.1 ms, F = 20.7625, p = .0002, all within tolerance. The direction and p < .05 also hold in both refits (cell 21). (Problem 4, does not affect a conclusion) Under refit (b), F for agency (24.06) falls outside the 10% tolerance. No single reading matches all the deposited fits, so the authors' fitting options remain unknown. (Problem 11) The refits use the Python port of Psignifit 4, not the MATLAB toolbox, and no package version is printed.","The result text and notes already gave the F of 24.06 as outside the tolerance, and a finding asks the authors for their options. The notebook now prints the package versions (psignifit 4.3)."),
'fig3b-threshold-agency-self':("Cell 20: 222.9 and 184.6 ms, F = 7.524, p = .0119. Both refits stay within tolerance (F = 7.10 and 8.25).","No change."),
'fig3b-threshold-agency-other':("Cell 20: 234.7 and 181.6 ms, F = 23.599, p = .0001. (Problem 4, does not affect a conclusion) Under refit (b), F for agency in other trials (28.17) falls outside the 10% tolerance.","No change; the result text and notes already said so."),
'threshold-no-hand-identity-effect':("Cell 20: F = 0.185, p = .671. The refits give p = .62 and .60.","No change."),
'threshold-no-interaction':("Cell 20: F = 0.986, p = .332, interaction -14.9 ms. The refits give p = .32 and .21.","No change."),
'slope-no-effects':("Reproduced, with a caveat. Cell 29, deposited slopes: p = .398, .125 and .320, matching the paper. One refit check, the standard deviation under reading (b), gives hand identity p = .048. (Problem 1) The paper defines the slope as a standard deviation; the deposited slopes, which reproduce its F values, are derivatives at the threshold. Under reading (b) the standard deviation gives F = 4.391, p = .048, under reading (a) p = .086. The claims file makes the deposited fits decisive and refits a check, so \"reproduced\" stands. The conclusion must report the p = .048 result and the mismatch in definition.","The conclusion gave both p-values; it now also gives the F values, the size of the difference and the mismatch in definition, and says that the absence of the effect is not stable to the fit. The caveat is repeated in the summary, the README and the notes. The notebook prints the readme's definition of the slope."),
'movement-duration-no-difference':("Cell 31, all logged durations: 1,228 and 1,239 ms, |t| = 0.214, p = .833. Valid trials only give p = .820. Only the fMRI session has durations. (Problem 7, does not affect a conclusion) Of 2,208 trials, 120 have no logged duration, although only 18 are marked as excluded. The paper describes the durations within the preparatory session, but the exact match comes from the fMRI session.","The notebook now prints excluded trials against missing durations (109 of the 120 are not excluded, which the readme says was intended), and the conclusion names the session."),
'ownership-rating-self-higher':("Cell 34: 7.61 and 4.83, t(22) = 3.959, p = .0007, d = 0.83.","No change."),
'tables1-hands-distinguishable':("Cell 34: 2.739 and 1.696, within tolerance. (Problem 12) The claim has no criterion, so I applied its expected values and tolerances.","The conclusion and notes now say that the expected values and tolerances decide."),
'prep-threshold-no-effects':("Cell 37: p = .201, .390 and .177. Both refits are also nonsignificant. (Problem 8, does not affect a conclusion) One deposited preparatory fit (participant 4, passive other) includes a trial marked as excluded. The refits without it give the same outcomes.","No change; it is already in the notes and is a finding."),
'prep-slope-no-effects':("Cell 38: p = .362, .157 and .184. All variants are nonsignificant.","No change."),
'figs1-prep-threshold-direction':("Cell 37: 201.3 and 184.1 ms, active higher, both within tolerance. (Problem 9, does not affect a conclusion) The deposited preparatory active mean is 201.3 ms, while the supplement prints 200 ms. This is within tolerance but is not a rounding match.","No change; the conclusion and notes already give both values."),
'table1-passive-over-active':("Cell 40: all four clusters and both extra maxima are at 0 mm distance, with identical T and size.","No change to the test. The fit made for table1-active-over-passive-none also shows that this map is a fixed combination of the two baseline maps."),
'passive-over-active-visual-areas':("Reproduced, at the margin. Cell 43: 14 of 14 regions have voxels, but left cuneus has 1. (Problem 3) The outcome depends on one voxel in left cuneus (0.1% of the region). Left superior occipital has 7 voxels and left inferior occipital has 9. With a minimum of 5 voxels the count is 13 of 14, which would be partial. The criterion allows any voxel, so the outcome holds, but the counts should be stated with it.","The conclusion, summary, README and notes now say that the outcome rests on one voxel, and give the counts and the outcome under a minimum of 5 or 10 voxels."),
'table1-active-over-passive-none':("The only agency map is one-sided and thresholded (cell 10). A partial test is possible. (Problem 2) The notebook does not try the two baseline maps. With equal and independent errors, active over passive is about (T_active - T_passive)/sqrt(2) wherever both maps have values, and this can be calibrated on the passive over active map. It could contradict the claim, but it could not confirm absence across the brain, so the claim stays blocked.","Added the partial test, with the voxel count, the calibration, the largest T and the largest cluster. The approximation with sqrt(2) correlates with the deposited map (r = 0.997) but gives T values a third too small, so the two coefficients were fitted; the fit is exact to 0.000002. No voxel of the 26,595 passes the threshold (largest T 2.805). The claim stays blocked, and the text that said the contrast could not be examined at all is corrected."),
'table1-other-over-self':("Cell 46: three clusters with exact T and size. The first has 52 hippocampal, 12 amygdala and 7 parahippocampal voxels. (Problem 10, does not affect a conclusion) The docstring of uhlmann.py says AAL2 is run wherever the outcome could depend on it, but the notebook shows it only for the visual areas, not for the hippocampal, sensory or precentral checks.","The notebook now compares the two releases region by region. The hippocampal, amygdala and parahippocampal regions have the same voxels in both. The docstring is corrected."),
'table1-self-over-other':("No self over other map is deposited. The other over self map is blank below threshold.","The notebook now lists every file of the three zips, and says that the baseline maps give no partial test for this contrast."),
'table2-interaction-parietal':("Cell 49: three clusters, exact T and size.","No change."),
'table2-interaction-frontal':("Cell 49: four clusters, exact T and size.","No change."),
'table2-interaction-temporal':("Cell 49: T = 4.17, 89 voxels, exact.","No change."),
'interaction-not-in-sensory-areas':("Cell 51: none of 39 local maxima lies in a listed region. Two voxels reach the right middle occipital region (T up to 3.298). The right superior temporal maximum (T = 3.34) is shown, as the criterion asks. (Problem 10) AAL2 is not shown for the sensory checks.","The new comparison shows that the 16 sensory regions have the same voxels in both releases."),
'fig5b-interaction-pattern':("Cell 53: passive minus active is positive for self and larger than for other in 8 of 8 clusters. (Problem 5, does not affect a conclusion) In five of eight clusters passive minus active is negative for the other hand, and in the right middle temporal cluster this reversal has p = .026. \"Suppression\" is therefore not present for the other hand there. (Problem 6, does not affect a conclusion) The claims file requires two stated assumptions, which images the eigenvariates came from and that they are unadjusted. Neither appears in the cells I was given. The deposited eigenvariates are the authors' own, so the notebook did not make these choices.","The conclusion now gives the five negative clusters and the reversal. The two assumptions are stated in the notebook, which says that the outcome does not rest on them."),
'figs2-overlap-with-agency':("Cell 56: 89.96, 86.45, 66.76, 35.71, 28.90, 8.64 and 2.83%, all seven within tolerance.","No change."),
'figs2-no-overlap-with-other-over-self':("Cell 58: 0 shared voxels.","No change."),
'tables2-precentral-over-baseline':("Cell 61: left precentral maxima at the printed coordinates, T = 12.77 and 12.95. (Problem 10) AAL2 is not shown for the precentral check.","The new comparison shows that the left precentral region has the same voxels in both releases."),
}
assert list(V)==[o['claim'] for o in d['outcomes']]
d['verifications']=[{'date':'2026-12-27','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module uhlmann.py and the claims file, with the paper's text. The verifier checked parts of the helper on synthetic data and every row of the reported tables against the paper. It did not see the author's outcomes. Cell numbers are those of the notebook it was given. Its report is transcripts/uhlmann-2020/verifier-1-report.md.",
 'results':[{'claim':c,'agrees':True,'outcome':O[c]['outcome'],'reason':a,'response':b} for c,(a,b) in V.items()]}]
out=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
assert yaml.safe_load(out)==d
assert [o['outcome'] for o in before['outcomes']]==[o['outcome'] for o in d['outcomes']]
open(P,'w').write(out)
E
python $TMPDIR/rec.py && grep -rnE "—|\brather\b" entries/uhlmann-2020/{README.md,uhlmann.py,reproduce_uhlmann_2020.ipynb} attempts/uhlmann-2020-01.yaml
git diff --stat; python - <<'E'
import json
for c in json.load(open('entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))['cells']:
    if c['id'] in('c55c','c56','c56z'): print(''.join(c['source']),'\n')
E
python tools/entry.py check entries/uhlmann-2020 && (time python tools/entry.py all entries/uhlmann-2020) 2>&1 | tail -8; date -u
```

```
attempts/uhlmann-2020-01.yaml                     | 291 +++++++++++++++++++---
 entries/uhlmann-2020/README.md                    |  11 +-
 entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb | 188 ++++++++++++--
 entries/uhlmann-2020/requirements.in              |   1 +
 entries/uhlmann-2020/requirements.lock.txt        |   4 +
 entries/uhlmann-2020/uhlmann.py                   |  22 +-
 6 files changed, 458 insertions(+), 59 deletions(-)
**Result: blocked, data missing. A partial test does not contradict the claim.** The combination gives the deposited passive over active map to within 0.000002, so the reverse
contrast follows from it without approximation. Where both baseline maps have a value (26,595 voxels) the largest T of active over passive is 2.805, no voxel passes 3.185, and the largest cluster has 0 voxels.
The passive map or the passive over active map has a value in 31.4% of the voxels of the AAL regions, and there a cluster is ruled out if the active T is at most 3.185 where its map is blank. In the other 68.6% the contrast is unknown, for example where both conditions are below
baseline, so the absence of a cluster across the brain cannot be confirmed. 

### table1-self-over-other

> Seeing the own hand gives more activation than seeing someone else's hand in a cluster in the calcarine region of both hemispheres that extends to the left lingual gyrus.

Source: Results, Main effects of agency and hand identity, paragraph 2; Table 1, Self > Other. 

**Result: blocked, data missing.** The record has a map for other over self only, with every value under the threshold left blank. The baseline maps average over the two hands,
so they say nothing about this contrast, and the reconstruction above has no counterpart here. 
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,re
n=json.load(open('executed/uhlmann-2020/reproduce_uhlmann_2020.ipynb'))
T={c['id']:''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in n['cells']}
print('errors',[c['id'] for c in n['cells'] for o in c.get('outputs',[]) if o['output_type']=='error'])
want={'c20':['20.7625','228.80','183.10','7.5240','23.5991','0.6712','0.3316'],'c21':['19.9791','24.0586','7.0966','22.3651','0.6185','0.5993','0.2053'],
'c34':['0.3978','0.1252','3.2329','0.0859','4.3910','0.0479','-17.6110'],'c37':['0.820','0.833','109','1228','1239'],'c41':['3.959','0.0007','2.739','1.696'],
'c45':['0.2011','0.3900','0.1774','201.3','184.1'],'c46':['0.3616','0.1574','0.1842'],'c53':['[14, 13, 11, 8]'],'c55b':['2.805','26595','31.4%','1742','0.9974','0.665','1.0854','1.1003'],
'c65':['all: 39','3.298','3.34'],'c68':['other hand: 5','8 of 8','0.0260'],'c72':['89.96','86.45','66.76','35.71','28.90','8.64','2.83'],'c75':['in both 0'],'c79':['12.77','12.95','978','1868'],'c58':['52','12','69 of 140']}
print({k:[w for w in v if w not in T[k]] for k,v in want.items() if any(w not in T[k] for w in v)} or 'all found')
E
git diff --name-only; git diff --quiet claims && echo claims unchanged
```

```
errors []
all found
attempts/uhlmann-2020-01.yaml
entries/uhlmann-2020/README.md
entries/uhlmann-2020/reproduce_uhlmann_2020.ipynb
entries/uhlmann-2020/requirements.in
entries/uhlmann-2020/requirements.lock.txt
entries/uhlmann-2020/uhlmann.py
claims unchanged
```

**Agent**

Round 1 is answered and recorded for `uhlmann-2020-01`. No outcome changed: 23 claims stay reproduced and 2 stay blocked, and the verifier agreed with all 25. `entry.py all` finished with 0 errors, and I checked the main numbers behind the conclusions against the new run. Nothing is committed.

**Added**
- **Partial test of `table1-active-over-passive-none` (problem 2).**
  - The verifier's √2 approximation tracks the deposited map (r = 0.997) but gives T values a third too small.
  - I fitted the two coefficients to the maps instead, and the fit matches the deposited passive over active map to 0.000002.
  - In the 26,595 voxels where both baseline maps have a value, the largest T for active over passive is 2.805, below the 3.185 threshold.
  - This does not contradict the claim. It stays blocked because the contrast is unknown in 68.6% of the atlas voxels.
- **AAL atlas releases (problem 10).** Every region an outcome uses has the same voxels in both releases.
- **Requested printouts.** The notebook now shows all files in the three zips, the readme's column and slope definitions, the package versions, and excluded trials against missing durations. Reading the readme added `pypdf` to the locked requirements.

**Corrected**
- **`slope-no-effects` (problem 1).** The text now says the absence of a hand identity effect is not stable to the fit. On the standard deviation, the paper's own definition of slope, one of the two refits gives F = 4.39, p = .048.
- **`passive-over-active-visual-areas` (problem 3).** The text now says the outcome rests on one voxel in the left cuneus, and that a minimum of 5 or 10 voxels would make it partial.
- **`fig5b-interaction-pattern` (problems 5 and 6).** The text now gives the five clusters where the other hand shows no suppression, and states the two assumptions the claims file asks for.
- **Smaller fixes.** I corrected the helper's docstring, the statement that active over passive could not be examined at all, and finding 1. The summary, README and notes match.

**Not done**
- **Problems 4, 8 and 9** needed no change, because the notebook and notes already reported them.
- **`table1-self-over-other`** has no partial test, because the baseline maps average over the two hands.
- **The group model** cannot be rerun without participants' images.
- **Reader questions:** none added, as the verifier found no misreading of the paper.
- **Critical findings:** none in the record, so round 2 has none to review.

## End of run

24 turns, 12 minutes, $1.78 at API prices, result: success.
