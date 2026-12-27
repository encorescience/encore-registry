# uhlmann-2020 · verifier-2 · run 52040160689

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.github
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 27 01:45 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 27 02:01 ./.yarnrc
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md uhlmann-2020-01.yaml; pip list 2>/dev/null | grep -i -E "yaml|scipy|numpy"
```

**Agent calls Bash**

```bash
cat uhlmann-2020.yaml
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/44570e9b-faa6-4cba-8697-3971782657b8/tool-results/b23fk0rvd.txt

Preview (first 2KB):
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
[... 25 more lines not kept]
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/44570e9b-faa6-4cba-8697-3971782657b8/tool-results/bkph2tz78.txt

Preview (first 2KB):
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_uhlmann_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT', o['output_type']); print(t[:9000])
E
python3 -I $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/44570e9b-faa6-4cba-8697-3971782657b8/tool-results/bcgbmkwoy.txt

Preview (first 2KB):
 1454 12015 94306 /tmp/claude-1001/nb.txt

##### [0] markdown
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
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 $TMPDIR/nb.txt | head -c 60000
```

```
<persisted-output>
Output too large (45.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/44570e9b-faa6-4cba-8697-3971782657b8/tool-results/bhraraf0q.txt

Preview (first 2KB):
tity  0.0007  0.9786         -0.0434           0.1232 


--- OUT stream
refit, reading (b), derivative at the threshold, per ms
  means: {'actSelf': 0.006443, 'pasSelf': 0.00673, 'actOther': 0.005683, 'pasOther': 0.00593}
                             F       p  partial omega2  mean difference
agency                  0.5037  0.4854         -0.0211          -0.0003
hand identity           4.0117  0.0577          0.1115           0.0008
agency x hand identity  0.0041  0.9497         -0.0433          -0.0000 



##### [39] markdown
**Result: reproduced.** On the deposited slopes, F(1, 22) = 0.744 for agency, 2.541 for hand identity and 1.036 for the interaction (p = .398, .125 and .320),
as printed. Converted to standard deviations they give p = .724, .134 and .217. The deposited slopes decide the outcome, as the claims file directs, but they
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat uhlmann.py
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
[... 330 more lines not kept]
```

**Agent**

Outputs are truncated; I'll read them in chunks with Read.

**Agent calls Bash**

```bash
cat README.md | tail -n +38; echo ======; head -c 27000 uhlmann-2020-01.yaml
```

```
Two of the reproduced claims need a caveat. The absence of a hand identity effect on slopes holds for the deposited
slopes, but one of two refits finds an effect (p = .048) on the standard deviation, which is how the paper defines the
slope. The cover of 14 visual regions rests on one voxel in the left cuneus. For active over passive, the T map can be
computed exactly from the two baseline maps where both have values, and no voxel there passes the threshold; the other
parts of the brain cannot be tested.

Checks made on the files, in the notebook's data check: the design and trial counts against the paper, the share of
excluded trials, participants deposited twice, the ranges of all variables, the threshold in the map headers
against the degrees of freedom, every row of Tables 1, 2 and S2 against the maps and the AAL atlas,
and two releases of that atlas against each other.

The attempt record, with the numbers, the differences from the paper's method and the problems found, is
[`attempts/uhlmann-2020-01.yaml`](../../attempts/uhlmann-2020-01.yaml).

- `reproduce_uhlmann_2020.ipynb`: the analysis. It takes about five minutes, nearly all of it the 188 refits.
- `uhlmann.py`: loading the record, the ANOVAs, the psychometric fits, and the clusters and atlas labels of the maps.
======
schema_version: 3
id: uhlmann-2020-01
datasets:
[... 506 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 uhlmann-2020-01.yaml
```

```
logged duration, although only 18 are marked as excluded. The paper describes
      the durations within the preparatory session, but the exact match comes from the fMRI session.'
    response: The notebook now prints excluded trials against missing durations (109 of the 120 are not
      excluded, which the readme says was intended), and the conclusion names the session.
  - claim: ownership-rating-self-higher
    agrees: true
    outcome: reproduced
    reason: 'Cell 34: 7.61 and 4.83, t(22) = 3.959, p = .0007, d = 0.83.'
    response: No change.
  - claim: tables1-hands-distinguishable
    agrees: true
    outcome: reproduced
    reason: 'Cell 34: 2.739 and 1.696, within tolerance. (Problem 12) The claim has no criterion, so I
      applied its expected values and tolerances.'
    response: The conclusion and notes now say that the expected values and tolerances decide.
  - claim: prep-threshold-no-effects
    agrees: true
    outcome: reproduced
    reason: 'Cell 37: p = .201, .390 and .177. Both refits are also nonsignificant. (Problem 8, does not
      affect a conclusion) One deposited preparatory fit (participant 4, passive other) includes a trial
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 26000 $TMPDIR/nb.txt
```

```
##### [0] markdown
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

[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26001 $TMPDIR/nb.txt | head -c 26000
```

```
f for f in data["files"] if f.endswith(".nii")]
print("images in the record:", *images, sep="\n  ")
for name, m in data["maps"].items():
    t = m["t"]
    print(f"{name}: smallest value {np.nanmin(t):.3f}, negative values {int((t < 0).sum())}, blank voxels {int(np.isnan(t).sum())} of {t.size}")
--- OUT stream
all files:
  behavioral_data/behavioral_raw_data_fMRI_session.txt
  behavioral_data/PF_thresholds_slopes_fMRI_session.txt
  fMRI_data/baseline_contrasts/2nd_level_images/act-baseline.nii
  fMRI_data/baseline_contrasts/2nd_level_images/pas-baseline.nii
  fMRI_data/interaction_agency_hand_identity/2nd_level_images/interaction_agency_x_hand_identity.nii
  fMRI_data/interaction_agency_hand_identity/eigenvariates/AG_left.txt
  fMRI_data/interaction_agency_hand_identity/eigenvariates/AG_right.txt
  fMRI_data/interaction_agency_hand_identity/eigenvariates/MedFG_left.txt
  fMRI_data/interaction_agency_hand_identity/eigenvariates/MFG_left.txt
  fMRI_data/interaction_agency_hand_identity/eigenvariates/MTG_right.txt
  fMRI_data/interaction_agency_hand_identity/eigenvariates/Precuneus_left.txt
  fMRI_data/interaction_agency_hand_identity/eigenvariates/SFG_left.txt
  fMRI_data/interaction_agency_hand_identity/eigenvariates/SFG_right.txt
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +52001 $TMPDIR/nb.txt | head -c 22000
```

```
nning, participants rate the displayed hand as feeling more like their own in self trials (7.61 of 10) than in other trials (4.83 of 10).

Source: Methods, Procedure, paragraph 3; Supplementary Table 1, Q1a and Q1b.

### tables1-hands-distinguishable

> Participants rate the two hands as dissimilar (2.74 on a scale from 1, very dissimilar, to 10) and as easy to tell apart (1.70 on a scale from 1, very easy, to 10).

Source: Supplement, section 1, Supplementary Table 1, Q2 and Q3.

##### [45] code
q = data["questionnaire"]
print(pd.DataFrame({"mean": q.mean(), "SEM": u.sem(q), "median": q.median()}).round(3).to_string())
d = q.ownHandSelf - q.otherHandSelf
t = stats.ttest_rel(q.ownHandSelf, q.otherHandSelf)
print(f"own against other: t({len(q) - 1}) = {t.statistic:.3f}, p = {t.pvalue:.4f}, d = {d.mean() / d.std(ddof=1):.3f}; "
      f"higher for own in {int((d > 0).sum())}, equal in {int((d == 0).sum())}, lower in {int((d < 0).sum())}")
--- OUT stream
                   mean    SEM  median
ownHandSelf       7.609  0.521     9.0
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +74001 $TMPDIR/nb.txt
```

```
.0     140     True
Middle temporal gyrus R   (64, -42, -2)   (64, -42, -2)          0.0        0       3.98 3.98  True           179.0     179     True
Middle temporal gyrus L (-56, -46, -10) (-56, -46, -10)          0.0        2       3.73 3.73  True            87.0      87     True
           region  voxels  of  % of region
    Hippocampus_L      52 932          5.6
       Amygdala_L      12 220          5.5
ParaHippocampal_L       7 978          0.7
voxels of the cluster without an AAL label: 69 of 140


##### [67] markdown
**Result: reproduced in the deposited map.** The three clusters have the printed peaks, T values and sizes, and the first has voxels in the left hippocampus (52), amygdala (12) and parahippocampal region (7).

##### [68] markdown
## Maps: interaction

##### [69] markdown
### table2-interaction-parietal

> The reduction of activation for active against passive movements is stronger for the own than for someone else's hand in the angular gyrus of both hemispheres and the precuneus.
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2000 uhlmann-2020.yaml | head -c 24000
```

```
tup delay), then a yes or no answer to "Delay?". fMRI session, two runs
# of 48 trials (96 trials, 24 per condition, each delay 4 times per condition). Preparatory session
# 5 to 19 days earlier, one run of 48 trials (12 per condition). Measured variables are the yes or no
# answers, movement durations, ratings after the experiment (10-point scales) and BOLD images (3 T,
# TR 1,650 ms, 330 volumes per run, 34 slices, 3 x 3 x 4.6 mm).
#
# METHODS SHARED BY SEVERAL CRITERIA, named in them.
#
# PSYCHOMETRIC FIT (Methods, Behavioral data analysis). Trials with no movement or no response are
# excluded (0.8% of all trials). For each participant and condition the proportion of "yes" answers
# at each delay is fitted with a cumulative normal function in Psignifit4. The threshold is the delay
# at which the fitted function gives a "yes" probability of .50. The slope is the standard deviation
# of the fitted function. Delays are the nominal 0 to 417 ms, because the Results say that the 43 ms
# of setup delay must still be added to the threshold means. The 23 participants of the final sample
# are used.
#   Open in the paper, whether the asymptotes of the function (guess and lapse rates) were fitted or
#   fixed. Two readings are run.
#     (a) Psignifit4's defaults (experiment type YesNo, both asymptotes free, default priors, MAP
#         estimate), as the paper names the toolbox and no option.
#     (b) both asymptotes fixed at 0, as the paper says only that "cumulative normal functions" were
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26000 uhlmann-2020.yaml
```

```
APS as in the opening comment, contrast (active self +
    active other) > (passive self + passive other). Reproduced when no cluster of at least 83 voxels
    passes the voxel threshold; not reproduced when any does. The largest T and the largest cluster
    are given either way.
- id: table1-other-over-self
  statement: Seeing someone else's hand gives more activation than seeing the own hand in a cluster
    covering the left hippocampus, amygdala and parahippocampus, and in clusters in the middle
    temporal gyrus of both hemispheres.
  source: Results, Main effects of agency and hand identity, paragraph 2; Table 1, Other > Self;
    Figure 4, bottom row
  quote: This contrast revealed a cluster encompassing the left hippocampus, the left amygdala, and
    the left parahippocampus. Further clusters were found in the bilateral middle temporal gyrus
  statistics:
  - test: t contrast in a flexible factorial model, other over self
    statistic: peak T = 4.40 (left hippocampus), 3.98 (right middle temporal gyrus), 3.73 (left
      middle temporal gyrus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import json,re
nb=json.load(open('reproduce_uhlmann_2020.ipynb'))
print(nb['metadata'])
for i,c in enumerate(nb['cells']):
    print(i,c['cell_type'],c.get('id'),{k:v for k,v in c['metadata'].items()}, [o['output_type'] for o in c.get('outputs',[])])
def out(i): return ''.join(''.join(o.get('text',[])) for o in nb['cells'][i]['outputs'])
print(out(8)[-5200:])
y=open('uhlmann-2020-01.yaml').read()
print(sorted(set(re.findall(r'output: (\S+)',y))))
print('assumed' in y, len(re.findall(r'^- claim:',y,re.M)), len(re.findall(r'^  outcome: reproduced',y,re.M)),len(re.findall(r'^  outcome: blocked',y,re.M)), len(re.findall(r'^- id:',open('uhlmann-2020.yaml').read(),re.M)))
E
python3 -I $TMPDIR/e.py
grep -n -i -E "movement duration|standard deviation|slopes|flexible factorial|3\.19" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verification report, round 2: Uhlmann et al. 2020 (doi:10.1002/hbm.24958), Zenodo 2621302**

The claims file and the attempt record each hold 25 claims: 23 stated as reproduced and 2 as blocked. I checked printed outputs only and did not re-run the notebook. Cell indices start at 0 and refer to the current notebook.

## 1. Outcomes

I agree with all 25 stated outcomes.

| Claim | Stated | Agree | Basis |
|---|---|---|---|
| fig3b-threshold-agency | reproduced | yes | Cell 24: 228.80 and 183.10 ms, F = 20.7625, p = .0002 |
| fig3b-threshold-agency-self | reproduced | yes | Cell 24: 222.88 and 184.63 ms, F = 7.524, p = .0119 |
| fig3b-threshold-agency-other | reproduced | yes | Cell 24: 234.72 and 181.56 ms, F = 23.599, p = .0001 |
| threshold-no-hand-identity-effect | reproduced | yes | Cell 24: p = .671 |
| threshold-no-interaction | reproduced | yes | Cell 24: p = .332, −14.92 ms |
| slope-no-effects | reproduced | yes, with the stated caveat | Cell 38: deposited p = .398, .125, .320; refit (b) standard deviation, hand identity p = .048 |
| movement-duration-no-difference | reproduced | yes | Cell 41: p = .820 on valid trials, .833 on all logged durations |
| ownership-rating-self-higher | reproduced | yes | Cell 45: 7.609 and 4.826, t = 3.959, p = .0007 |
| tables1-hands-distinguishable | reproduced | yes | Cell 45: 2.739 and 1.696 |
| prep-threshold-no-effects | reproduced | yes | Cell 49: p = .201, .390, .177 |
| prep-slope-no-effects | reproduced | yes | Cell 50: p = .362, .157, .184 |
| figs1-prep-threshold-direction | reproduced | yes | Cell 49: 201.3 and 184.1 ms |
| table1-passive-over-active | reproduced | yes | Cell 53: four clusters and both extra maxima, all exact |
| passive-over-active-visual-areas | reproduced | yes, at the margin as stated | Cell 57: 14 of 14 regions, left cuneus 1 voxel |
| table1-active-over-passive-none | blocked: data_missing | yes | Cell 61: largest computable T is 2.805; most of the brain is undetermined |
| table1-other-over-self | reproduced | yes | Cell 66: three clusters exact; 52, 12 and 7 voxels in the named regions |
| table1-self-over-other | blocked: data_missing | yes | Cell 14: no such map, and no negative values in the reverse map |
| table2-interaction-parietal | reproduced | yes | Cell 70: three clusters exact |
| table2-interaction-frontal | reproduced | yes | Cell 70: four clusters exact |
| table2-interaction-temporal | reproduced | yes | Cell 70: T = 4.17, 89 voxels |
| interaction-not-in-sensory-areas | reproduced | yes | Cell 73: 0 of 39 maxima in a sensory region |
| fig5b-interaction-pattern | reproduced | yes | Cell 77: 8 of 8 clusters |
| figs2-overlap-with-agency | reproduced | yes | Cell 81: seven of seven within tolerance |
| figs2-no-overlap-with-other-over-self | reproduced | yes | Cell 84: 0 shared voxels |
| tables2-precentral-over-baseline | reproduced | yes | Cell 88: T = 12.77 and 12.95 at the printed voxels |

**Assumptions.** No outcome is marked `assumed: true`, and I think that is correct.
- Behavioural outcomes rest on the authors' deposited fits, as the claims file directs.
- Map outcomes use the authors' maps. Their headers give T = 3.185, which matches 88 degrees of freedom (cell 6), the reading the claims file makes decisive.
- The two eigenvariate assumptions the claims file asks for are stated in cell 76 and in the record. The outcome does not depend on them, because the authors' own extracted values are used.

**The new partial test (cells 60 to 62) is sound.**
- The fit error is 1.7e-06 across 1,742 voxels, and it holds when fitted on one half and checked on the other.
- The coefficients 1.0854 and 1.1003 imply a correlation of about 0.58 between the two condition estimates. This is a possible value and explains why the 1/√2 approximation I suggested gave T values that were too small.
- Blocked remains the right outcome.

**Claims file.** I found no misreading of the paper in the passages I checked. Its GROUP MAPS note says reading (b) "is run and shown". The deposit does not allow that, and cell 7 and the record say so.

## 2. Sentences against outputs

The numbers in the result conclusions, the Summary, the README and the notes match the outputs, except for the items below. None affects an outcome.

1. **README: "every row of Tables 1, 2 and S2 against the maps and the AAL atlas".** Not supported. Cell 8 checks 73 rows and leaves out the Self > Other row of Table 1, which has no map. Cell 9 states this correctly ("for which a map is deposited").

2. **README: "It takes about five minutes, nearly all of it the 188 refits."** Not supported. Cell 19 prints 150 s for the refits, and the execution timestamps span about 2 min 50 s for the whole notebook.

3. **Record, movement-duration notes: "the readme says such trials were kept".** The same point is in the round-1 response ("which the readme says was intended"). Cell 4 prints only the start of that sentence, "These trials were", and cuts off the rest. The claim may be true, but no output shows it.

4. **Cell 42: "the readme and this match place them in the fMRI session".** The same point is in the record's deviation ("The readme says the fMRI file is the one behind the durations"). The readme lines in cell 4 name sections 2.4, 2.6 and 3.1 but no file or session. The exact match and the missing duration column in the preparatory file (cell 41) do support the conclusion.

5. **Record, finding 5: "in 1/ms, as the record's readme says".** The printed readme line gives the definition but no unit. The unit is supported by the refits in cell 19.

6. **Cell 74 and record: "Two voxels of one cluster".** Cell 73 prints the two voxels but not which cluster or clusters they belong to.

7. **Cell 42 and record: the all-durations values are "the printed ones".** The notebook has t = −0.214 and the paper prints 0.214. Only the order of subtraction differs.

**My round-1 reasons in the record.** They are given in my words, condensed, with the correct agreement and outcome for all 25 claims. The `reviewed` text describes what I did accurately. Three things are left out, none of which changes a reason:
- the 1.4 ms detail from problem 4
- the GROUP MAPS remark from problem 12
- the list of what I could not check

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Slope definition and p = .048 | Resolved. Stated in cell 39, the Summary, the README, the notes and two findings. |
| 2. Partial test from the baseline maps | Resolved (cells 60 to 62). |
| 3. One voxel in left cuneus | Resolved. Counts and the alternative minimums are given (cells 57 and 58). |
| 4. Refit (b) F values outside tolerance | Resolved as disclosure (cells 28 and 32). The authors' fitting options remain unknown. |
| 5. Other-hand reversal | Resolved (cell 79). |
| 6. Eigenvariate assumptions | Resolved (cell 76). |
| 7. Missing durations | Resolved on the counts (cell 41: 109 of 120 not excluded). The readme's reason is not printed (section 2, item 3). |
| 8. Excluded trial in one preparatory fit | Resolved (cell 22 and finding 3). |
| 9. 201.3 against 200 ms | Resolved (cell 51). |
| 10. AAL2 coverage | Resolved. Cell 11 shows no differing voxels in the listed regions, and the docstring is corrected. |
| 11. Psignifit port and version | Resolved. Cell 1 prints 4.3, and the port is listed as a deviation. |
| 12. Claims file remarks | Resolved for the missing criterion. The GROUP MAPS wording is unchanged and harmless. |
| Listing of zip contents | Resolved. Cell 14 lists every file, and no participant image is present. |

**What remains that bears on a conclusion**
- **slope-no-effects:** the result for hand identity depends on how the asymptotes are treated. Only the authors can settle this, and the record asks them.
- **passive-over-active-visual-areas:** the outcome rests on one voxel and on the criterion counting any voxel.
- **Map claims:** they show that the deposited maps match the tables. They do not test the group analysis. The notebook, README and record all say so.

All three are disclosed, so no change to an outcome is needed. The README and readme-quotation points in section 2 are text corrections.

## 4. Critical findings

No finding is rated `critical`, and I would not rate any of them so.

The three findings with a severity are rated correctly, and their named cells show them:
- **Finding 1, `major` (cell 14):** thresholded maps only, no participant images and no reverse contrasts. This visibly blocks the group analysis. The 83-voxel extent is printed in cell 6, not cell 14.
- **Finding 2, `minor` (cell 16):** `MedFG_left.txt` belongs to a cluster peaking at (4, 54, −14), with 82 voxels right of the midline, 3 left and 13 on it. The map and Table 2 both reveal the wrong side.
- **Finding 3, `minor` (cell 22):** the deposited threshold is 255.24 ms. Refits give 255.14 with the excluded trial and 246.52 without it.

Findings 4 to 7 have no severity. Cells 38, 50 and 91 show what findings 5, 6 and 7 state, apart from the readme unit in section 2, item 5. Finding 4 names the refits cell (19), which shows the threshold counts, but its p = .086 and .048 are printed in cell 38. No finding gives `versions` or `fixed_in`.

## End of run

16 turns, 1 minutes, $1.15 at API prices, result: success.
