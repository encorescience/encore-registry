# feng-2021 · author-revise-1 · run 53036812390

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/feng-2021/verifier-1-report.md; ls -R entries/feng-2021 paper transcripts/feng-2021 questions | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/br3296ul3.txt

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
Thu Dec 31 21:12:22 UTC 2026
**Round 1 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims, and all 39 have a section in the notebook. My outcomes are 18 reproduced, 11 partially reproduced, 10 not reproduced and 0 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-accuracy-increases | reproduced | With no response counted as wrong, the means are 0.314→0.460 (II) and 0.282→0.450 (RB). t(29) = 5.38 and 6.60, both p < 0.001 (cell 24). |
| accuracy-main-effect-block | reproduced | F(5,348) = 26.64, p = 8e-23. It is significant under every reading of O1 and O2 (cell 26). |
| accuracy-no-group-difference | reproduced | Group F = 1.434, p = 0.232; interaction F = 0.716, p = 0.612. Neither is significant under any reading (cell 28). |
| rt-increases-over-blocks | not_reproduced | RT falls under both O3 readings (1278→1238 and 1267→1214 ms). The paper's 1146→1201 ms appears only when non-responses are averaged in as RT 0, which is not a reading in the claims file (cell 30). |
| rt-rb-slower | reproduced | All answered trials: RB 1293 ms, II 1206 ms, both within tolerance, p = 0.007. Correct trials only also hold (cell 32). |
| rt-no-interaction | reproduced | p = 0.155, 0.42, 0.753 and 0.773, all above 0.1 (cell 34). |
| brsa-increases-over-blocks | reproduced | Block p < 1e-15 under all readings. The means rise in both groups, 0.087→0.249 and 0.067→0.193 (cell 37). |
| brsa-no-group-difference | reproduced | Log RDM: group p ≈ 0.12, interaction p ≥ 0.55. No reading is significant (cell 39). |
| rdm-ii-rb-correlation | reproduced | Log RDM r = 0.9965, within tolerance. The raw-frequency RDM gives 0.965, which matches the printed 0.97 (cell 41). |
| fig3a-ii-learners-use-ii-strategies | partially_reproduced | In normalized space II is most frequent (86 or 93 of 180, p < 0.001), but chi-square is 20.9 or 29.1, outside 25.73 ± 2.57. In log space RB is most frequent (cell 45). |
| fig3a-rb-learners-use-r
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/feng-2021/entry.yaml; ls registry* attempts* 2>/dev/null | head -30; grep -rl feng-2021 --include=* . 2>/dev/null | grep -v '^./.git/' | head -30; wc entries/feng-2021/*; nproc; free -g; df -h .
```

```
schema_version: 1
name: feng-2021
type: reproduction
title: Neural dynamics of learning rule-based and information-integration sound categories (Feng et al. 2021)
description: Tests the findings of Feng, Gan, Yi, Ell, Roark, Wang, Wong and Chandrasekaran (2021) on OpenNeuro
  ds003764, fMRI of 60 adults learning four sound categories over six training blocks, half with a rule-based and
  half with an information-integration structure. It tests accuracy, response time and learning strategies, feedback
  and sound activation, and the searchlight similarity analysis of perceptual distance, from the raw images.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_feng_2021.ipynb
  title: Reproducing Feng et al. (2021) from OpenNeuro ds003764
  runtime_minutes: 50
helpers:
- behaviour.py
- ds003764.py
- groupstats.py
- imaging.py
related:
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/feng-2021-01.yaml; cat executed/feng-2021/result.json; ls -la executed/feng-2021; ls transcripts/feng-2021 questions/feng* claims/feng* papers/author-notes 2>&1
```

**Agent calls Bash**

```bash
cat claims/feng-2021.yaml
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/brtggiwv1.txt

Preview (first 2KB):
# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
# underlying the acquisition of distinct auditory category structures", NeuroImage,
# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
# those of the main figures.
#
# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
[... 12 more lines not kept]
```

```
Exit code 2
schema_version: 3
id: feng-2021-01
datasets:
- archive: openneuro
  id: ds003764
  version: "1.0.5"
  doi: 10.18112/openneuro.ds003764.v1.0.5
  relation: primary
paper: doi:10.1016/j.neuroimage.2021.118565
date: 2026-12-31
entry: feng-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/feng-2021/groupstats.py entries/feng-2021/behaviour.py entries/feng-2021/ds003764.py
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/bn01s9qkl.txt

Preview (first 2KB):
"""Group statistics for ds003764: factorial models over participants x levels, cluster correction, and the region rule.

- Cluster FWER 0.05 by random-field theory as SPM12 computes it (spm_P_RF, spm_est_smoothness; Friston et al. 1994,
  Worsley et al. 1996). Methods: "cluster-level FWER ... as implemented in the SPM package".
- Factorial(subject=True) has a subject factor, so every effect is tested against the within-participant error with
  (n-2)(K-1) degrees of freedom. This is what the degrees of freedom in the headers of the deposited maps show
  (290 for six blocks, 232 for five windows; O6a). subject=False has group and block cells only (O6b).
- Both error models test the group effect on the same error as the block effect, which is not an error between
  participants. OneSample with g is the two-sample t-test on participants' means.
- The region rule (claims file, header) uses AAL2. The names map to AAL2 regions as REG lists. IFG is the opercular,
  triangular and orbital parts (IFG_Orb_2), MFG is Frontal_Mid_2, medial SFG/ACC is Frontal_Sup_Medial and
  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak."""
import math
import numpy as np
from scipy import ndimage as ndi, stats
from scipy.special import gammaln
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/feng-2021/imaging.py entries/feng-2021/README.md
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/b99tw66yz.txt

Preview (first 2KB):
"""Image processing for ds003764, compiled with numba so that 60 participants fit in one notebook.

The paper used SPM12 (MATLAB). Each step below follows the Methods, with an equivalent where SPM's own code cannot run:
- Realignment to the first volume, 6 mm FWHM smoothing (univariate only), canonical HRF without derivatives, 128 s
  high pass, AR(1), six movement parameters, run mean, a regressor per outlier scan (outside 3 SD of the run's global
  mean, or composite movement above 1 mm), gray-matter mask (Methods, Univariate activation analysis, paragraphs 1, 2).
- Coregistration maximizes normalized mutual information (SPM's cost). Normalization is an affine fit and a greedy
  diffeomorphic registration with local cross-correlation to the MNI152NLin2009cAsym template at 3 mm, in place of
  SPM's unified segmentation: a substituted method. Tissue classes come from a mixture model with template priors.
- Regressors: sound; correct feedback; incorrect feedback (Methods). Events have zero duration, as the events files
  give. Feedback after no response is open: a regressor of its own (main), or unmodelled (variant). Both are returned.
- Single trials: least-squares-single GLMs on realigned unsmoothed native images, t maps, with one regressor for the
  trial's sound and one for all other events (Methods, stRSA, paragraph 2, "LSS").
- Searchlight: the t maps of a sound averaged over the two blocks of a window, radius 3 voxels, 1 - Pearson, Spearman
  with the perceptual RDM, Fisher z. The averaging and the radius are those of the authors' code in the dataset,
  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a).
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/feng-2021/groupstats.py"
}
```

```
1	"""Group statistics for ds003764: factorial models over participants x levels, cluster correction, and the region rule.
2	
3	- Cluster FWER 0.05 by random-field theory as SPM12 computes it (spm_P_RF, spm_est_smoothness; Friston et al. 1994,
4	  Worsley et al. 1996). Methods: "cluster-level FWER ... as implemented in the SPM package".
5	- Factorial(subject=True) has a subject factor, so every effect is tested against the within-participant error with
6	  (n-2)(K-1) degrees of freedom. This is what the degrees of freedom in the headers of the deposited maps show
7	  (290 for six blocks, 232 for five windows; O6a). subject=False has group and block cells only (O6b).
8	- Both error models test the group effect on the same error as the block effect, which is not an error between
9	  participants. OneSample with g is the two-sample t-test on participants' means.
10	- The region rule (claims file, header) uses AAL2. The names map to AAL2 regions as REG lists. IFG is the opercular,
11	  triangular and orbital parts (IFG_Orb_2), MFG is Frontal_Mid_2, medial SFG/ACC is Frontal_Sup_Medial and
12	  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak."""
13	import math
14	import numpy as np
15	from scipy import ndimage as ndi, stats
16	from scipy.special import gammaln
17	from imaging import GA, GSH, GX3, ap
18	
19	G18 = ndi.generate_binary_structure(3, 2)
20	def ec(kind, z, df):
[... 132 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/feng-2021/behaviour.py"
}
```

```
1	"""Behaviour of ds003764: the mixed model, the perceptual RDMs and the decision-bound strategy models.
2	
3	Where the methods come from:
4	- lme: fixed effects group, block (factor of six levels) and interaction, F tests with 348 residual degrees of
5	  freedom (claims file, Behavioural LME). REML. The random effects are open (O2): an intercept, or an intercept and
6	  a block slope, per participant.
7	- perceptual_rdm: standardized Euclidean distance on the two modulation frequencies. log=True is the Methods'
8	  (Behavioral data modeling, paragraph 2); log=False is what the deposited RDM_II.mat and RDM_RB.mat hold.
9	- strategies: Methods, Model-Based Analyses. Each trial's percept is the stimulus plus isotropic Gaussian noise
10	  (one SD, the last parameter), and the response is the region of the decision bounds it falls in. Maximum
11	  likelihood by Nelder-Mead from several starts, BIC = r ln N - 2 ln L.
12	  Assumptions, for the paper does not give them (the diagrams are in Figure S3, not supplied): the unidimensional
13	  models put three criteria on one dimension. The response orders along a dimension are those of the category means,
14	  with the two categories that share a mean in either order (temporal 1234 or 2134, spectral 3142 or 3412). CC* puts
15	  two criteria on one dimension and one on the other. The optimal CC and LC have their bounds at the centre of the
16	  space. The MDC has four response units with one unit and one coordinate of a second fixed, which leaves five
17	  locations and the noise: the six parameters of the Methods.
18	  Space (O4): stretch=1 fits on the normalized 0 to 1 coordinates, stretch=log(1.33/0.25)/log(10/4) on the log
19	  modulation frequencies (the spectral axis is then that much longer in units of the temporal one).
20	No random numbers are used."""
[... 176 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/feng-2021/ds003764.py"
}
```

```
1	"""Streaming access to OpenNeuro ds003764, version 1.0.5 (doi:10.18112/openneuro.ds003764.v1.0.5).
2	
3	The archive's API lists this snapshot wrongly (many directories return the files of another one), so the
4	snapshot's files are taken from its git tag instead. The tag's tree holds the small files, and for every large
5	file a link that names its size and MD5. The S3 object version with that size and MD5 is then read by its
6	versionId, never by the unversioned key, and the MD5 of what was read is checked. Everything stays in memory.
7	
8	Outside resources, pinned by MD5 below: the AAL2 atlas (the paper's ROI atlas, "Rolls et al., 2015", Methods,
9	Univariate activation analysis, last paragraph) and the MNI152NLin2009cAsym template of TemplateFlow with its
10	tissue priors (a standard choice for the normalization; the paper used the MNI template of SPM12)."""
11	import collections, gzip, hashlib, io, re, tarfile, time, urllib.parse, urllib.request
12	import xml.etree.ElementTree as ET
13	import nibabel as nib
14	import numpy as np
15	import pandas as pd
16	
17	DATASET, VERSION = "ds003764", "1.0.5"
18	TAG = f"https://codeload.github.com/OpenNeuroDatasets/{DATASET}/tar.gz/refs/tags/{VERSION}"
19	BUCKET = "https://s3.amazonaws.com/openneuro.org"
20	AAL2 = ("https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz", "0a913bcc934dfa2d571b3f27e6bbf48d")
[... 82 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/feng-2021/imaging.py"
}
```

```
1	"""Image processing for ds003764, compiled with numba so that 60 participants fit in one notebook.
2	
3	The paper used SPM12 (MATLAB). Each step below follows the Methods, with an equivalent where SPM's own code cannot run:
4	- Realignment to the first volume, 6 mm FWHM smoothing (univariate only), canonical HRF without derivatives, 128 s
5	  high pass, AR(1), six movement parameters, run mean, a regressor per outlier scan (outside 3 SD of the run's global
6	  mean, or composite movement above 1 mm), gray-matter mask (Methods, Univariate activation analysis, paragraphs 1, 2).
7	- Coregistration maximizes normalized mutual information (SPM's cost). Normalization is an affine fit and a greedy
8	  diffeomorphic registration with local cross-correlation to the MNI152NLin2009cAsym template at 3 mm, in place of
9	  SPM's unified segmentation: a substituted method. Tissue classes come from a mixture model with template priors.
10	- Regressors: sound; correct feedback; incorrect feedback (Methods). Events have zero duration, as the events files
11	  give. Feedback after no response is open: a regressor of its own (main), or unmodelled (variant). Both are returned.
12	- Single trials: least-squares-single GLMs on realigned unsmoothed native images, t maps, with one regressor for the
13	  trial's sound and one for all other events (Methods, stRSA, paragraph 2, "LSS").
14	- Searchlight: the t maps of a sound averaged over the two blocks of a window, radius 3 voxels, 1 - Pearson, Spearman
15	  with the perceptual RDM, Fisher z. The averaging and the radius are those of the authors' code in the dataset,
16	  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a).
17	- Assumptions: the gray-matter mask is P(GM) > 0.2. The scan-to-scan composite movement is the largest displacement of
18	  six points on the head's box (as the ART toolbox does). Global mean and SD are taken per run.
19	- Standard choices that cannot change a result: 16 bins per TR, sampling at bin 8 (SPM defaults), op
[... 404 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/feng-2021/README.md"
}
```

```
1	# Feng et al. (2021) from OpenNeuro ds003764
2	
3	Tests the findings of [Feng et al. (2021)](https://doi.org/10.1016/j.neuroimage.2021.118565) on
4	[ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5: fMRI and behaviour of 60 adults who learned
5	four sound categories in six training blocks, 30 with an information-integration (II) and 30 with a rule-based (RB) structure.
6	
7	| Claim | Outcome |
8	|---|---|
9	| Categorization accuracy rises from the first to the last training block in both groups (II learners 0.31 to 0.46, RB learners 0.28 to 0.45) | Reproduced |
10	| Accuracy depends on the training block in a linear mixed-effects analysis of both groups | Reproduced |
11	| Accuracy does not differ between II and RB learners, and the change over blocks does not differ between the groups | Reproduced |
12	| Response time increases over training blocks in general (1146 ms in block 1, 1200 ms in block 6) | Not reproduced |
13	| RB learners respond more slowly than II learners (1219 ms against 1155 ms) | Reproduced |
14	| The change of response time over blocks does not differ between the groups | Reproduced |
15	| The learners' response confusion patterns become more similar to the perceptual distances between the sounds over training, in both groups | Reproduced |
16	| The behavioural similarity to the perceptual distances does not differ between the groups, nor does its change over blocks | Reproduced |
17	| The perceptual dissimilarity matrices of the II and RB structures are correlated almost at the ceiling (r = 0.97) | Reproduced |
18	| II learners use information-integration strategies more than rule-based or random strategies | Partially reproduced (assumption) |
19	| RB learners use rule-based strategies more than information-integration or random strategies | Partially reproduced (assumption) |
20	| The groups differ in the strategies they use. II learners use II strategies, relative to RB and to random strategies, more than RB
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
s=""
for i,c in enumerate(nb['cells']):
    s+=f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags',[])}\n"+"".join(c['source'])
import os
t=os.environ['TMPDIR'];open(t+'/nb.txt','w').write(s);print(t,len(s))
E
ls -la executed/feng-2021 transcripts/feng-2021; ls questions/feng* claims/feng* papers/author-notes
```

```
Exit code 2
/tmp/claude-1001 75034
executed/feng-2021:
total 340
drwxr-xr-x 3 runner runner   4096 Dec 31 20:34 .
drwxr-xr-x 3 runner runner   4096 Dec 31 21:12 ..
-rw-r--r-- 1 runner runner    312 Dec 31 20:34 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 20:26 .venv
-rw-r--r-- 1 runner runner 325137 Dec 31 20:34 reproduce_feng_2021.ipynb
-rw-r--r-- 1 runner runner    166 Dec 31 20:34 result.json

transcripts/feng-2021:
total 600
drwxr-xr-x   2 runner runner   4096 Dec 31 20:55 .
drwxr-xr-x 729 runner runner  24576 Dec 31 20:55 ..
-rw-r--r--   1 runner runner   6648 Dec 31 20:55 author-report.md
-rw-r--r--   1 runner runner 400152 Dec 31 20:55 author.md
-rw-r--r--   1 runner runner   2559 Dec 31 20:55 claims-check-report.md
-rw-r--r--   1 runner runner  14804 Dec 31 20:55 claims-check.md
-rw-r--r--   1 runner runner   3131 Dec 31 20:55 claims-report.md
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/feng-2021/result.json executed/feng-2021/.clean-run.json; python3 - <<'E'
import json,os
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb'))
s=""
for i,c in enumerate(nb['cells']):
    s+=f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags',[])}\n"+"".join(c['source'])
    ex=c['metadata'].get('execution',{})
    if c['cell_type']=='code':
        s+="\n--- OUT\n"
        for o in c['outputs']:
            if o['output_type']=='stream': s+="".join(o['text'])
            else: s+=f"<{o['output_type']} {list(o.get('data',{}).keys())}>"+("".join(o['data'].get('text/plain','')) if 'image/png' not in o.get('data',{}) else '')
t=os.environ['TMPDIR'];open(t+'/ex.txt','w').write(s);print(len(s), s.count('\n'))
import re
for i in range(0,len(s),29000): open(f"{t}/ex{i//29000}.txt",'w').write(s[i:i+29000])
E
ls $TMPDIR
```

```
{
 "entry": "feng-2021",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_feng_2021.ipynb",
   "ok": true,
   "seconds": 474,
   "error": null
  }
 ]
}
{
 "entry": "feng-2021",
 "hash": "8d2f0675f3b336bab33dfc95f130a6a41f46ce0d34d5d7fcb114f3b7c9d5cb41",
 "finished": 1798749243,
 "results": [
  {
   "notebook": "reproduce_feng_2021.ipynb",
   "ok": true,
[... 19 more lines not kept]
```

**Agent**

The full notebook runs in about 8 minutes, so there's room for added analyses. I'm reading the executed notebook next, then I'll work through the report point by point.

**Agent calls Bash**

```bash
cat $TMPDIR/ex0.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/ex1.txt
```

```
##### [0] markdown []
# Reproducing Feng et al. (2021) from OpenNeuro ds003764

Paper. Feng G, Gan Z, Yi HG, Ell SW, Roark CL, Wang S, Wong PCM, Chandrasekaran B (2021). Neural dynamics
underlying the acquisition of distinct auditory category structures. *NeuroImage* 244, 118565.
[doi:10.1016/j.neuroimage.2021.118565](https://doi.org/10.1016/j.neuroimage.2021.118565). The claims were written
from the author manuscript in PubMed Central (PMC8785192); the supplement was not available.

Dataset. [OpenNeuro ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5,
[doi:10.18112/openneuro.ds003764.v1.0.5](https://doi.org/10.18112/openneuro.ds003764.v1.0.5). The paper cites no
version. This is the newest published one, and the first versions lack the events files and the raw behaviour.

Files. The archive's API lists this snapshot wrongly, so the file list comes from the snapshot's git tag, and
each file is read from the archive by the S3 version whose size and MD5 the tag names (`ds003764.py`).

What was run. Everything starts from the raw images and events. The paper used SPM12; `imaging.py` does the
same steps with other software, and the normalization is a substitute. The authors' deposited maps, fits and code
(`derivatives/`, `codes/`) are used to settle open details, as the regions of Figures 4B and 4C, and as references
beside the results. They never supply an outcome. There are no random draws, so no seeds.

[... 310 more lines not kept]
```

```
he paper's own means, 1219 and 1155 ms, include trials without a response as 0.
##### [38] markdown []
### rt-no-interaction

The change of response time over blocks does not differ between the groups.

> The group-by-block interaction effect was not significant for RT ( P s > 0.1)

(Results, Behavioral response patterns and learning strategies, paragraph 1)
##### [39] code ['claim:rt-no-interaction']
for n, Y in rt.items(): print(n, "change of block 6 from block 1: II %.0f ms, RB %.0f ms" % tuple((Y[g==k,5]-Y[g==k,0]).mean() for k in (0, 1))); lme_row("", Y)
--- OUT
a, all answered trials change of block 6 from block 1: II -80 ms, RB 0 ms
                                     intercept        group F(1,348) = 7.441, p = 0.0067; block F(5,348) = 1.647, p = 0.147; inter F(5,348) = 1.615, p = 0.155
                                     intercept+slope  group F(1,348) = 7.441, p = 0.0067; block F(5,348) = 1.425, p = 0.214; inter F(5,348) = 0.997, p = 0.42
b, correct trials change of block 6 from block 1: II -74 ms, RB -32 ms
                                     intercept        group F(1,348) = 6.335, p = 0.0123; block F(5,348) = 2.898, p = 0.0141; inter F(5,348) = 0.531, p = 0.753
                                     intercept+slope  group F(1,348) = 6.335, p = 0.0123; block F(5,348) = 2.811, p = 0.0167; inter F(5,348) = 0.504, p = 0.773

##### [40] markdown []
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/ex2.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/ex3.txt
```

```
teral putamen and head of the caudate nucleus where they showed greater activations for positive than negative (i.e., correct > incorrect) feedback for both groups

(Results, Feedback-related corticostriatal activations, paragraph 1 (Figure S4B, not supplied))
##### [75] code ['claim:figs4b-feedback-valence-striatum']
per_group(valence, "figs4b")
--- OUT
  II p 0.005, complete mask, regressor for no response clusters  5, voxels [3118, 1012, 654, 362, 148]; 4/4 L.putamen R.putamen L.caudate R.caudate
  II p 0.001, complete mask, regressor for no response clusters  6, voxels [2434, 681, 517, 133, 82]; 4/4 L.putamen R.putamen L.caudate R.caudate
  RB p 0.005, complete mask, regressor for no response clusters  4, voxels [4879, 441, 318, 178]; 4/4 L.putamen R.putamen L.caudate R.caudate
  RB p 0.001, complete mask, regressor for no response clusters  6, voxels [2727, 911, 180, 124, 114]; 4/4 L.putamen R.putamen L.caudate R.caudate
  II p 0.005, complete mask, no response unmodelled clusters  4, voxels [3138, 1010, 671, 519]; 4/4 L.putamen R.putamen L.caudate R.caudate
  II p 0.001, complete mask, no response unmodelled clusters  6, voxels [2437, 696, 523, 138, 85]; 4/4 L.putamen R.putamen L.caudate R.caudate
  RB p 0.005, complete mask, no response unmodelled clusters  3, voxels [4899, 507, 455]; 4/4 L.putamen R.putamen L.caudate R.caudate
  RB p 0.001, complete mask, no response unmodelled clusters  6, voxels [2758, 917, 187, 130, 125]; 4/4 L.putamen R.putamen L.caudate R.caudate
  II p 0.005, 54+ mask, regressor for no response clusters  6, voxels [3886, 1156, 954, 495, 216]; 4/4 L.putamen R.putamen L.caudate R.caudate
  II p 0.001, 54+ mask, regressor for no response clusters  6, voxels [2919, 771, 731, 181, 123]; 4/4 L.putamen R.putamen L.caudate R.caudate
  RB p 0.005, 54+ mask, regressor for no response clusters  5, voxels [6094, 631, 570, 193, 146]; 4/4 L.putamen R.putamen L.caudate R.caudate
  RB p 0.001, 54+ mask, regressor for no response clusters  7, voxels [3
[... 273 more lines not kept]
```

```
ask, sound             clusters  1, voxels [8760]; 15/15 L.IFG R.IFG L.insula R.insula L.PreCG R.PreCG L.PostCG R.PostCG L.IPL R.IPL L.HG R.HG L.STG R.STG striatum
  II p 0.005, 54+ mask, sound                  clusters  1, voxels [13391]; 15/15 L.IFG R.IFG L.insula R.insula L.PreCG R.PreCG L.PostCG R.PostCG L.IPL R.IPL L.HG R.HG L.STG R.STG striatum
  II p 0.001, 54+ mask, sound                  clusters  2, voxels [11626, 63]; 15/15 L.IFG R.IFG L.insula R.insula L.PreCG R.PreCG L.PostCG R.PostCG L.IPL R.IPL L.HG R.HG L.STG R.STG striatum

##### [99] markdown []
**Result: reproduced.** All 15 regions are found under every reading, in one cluster of about 10,000 voxels.
##### [100] code []
def decrease(k, key):
    """Main effect of block on the sound estimates of group k; the overlap must fall from block 1 to block 6."""
    for m in MASKS:
        X, M = grp.maps(sound, m)
        for sf in (True, False):
            A = gs.OneGroup(X[g == k], M, sf); f = A.n*((A.M-A.M.mean(0))**2).sum(0)/5/A.ms; fall = gs.volume(A.M[0]-A.M[5], M); tl = -A.t(lin6)
            for p in P2:
                for nm, st, df in (("F(5)", f, 5), ("falling line F(1)", tl**2*(tl > 0), 1)):
                    c = A.clusters(st, "F", df, p); atlas.line(f"{m}, {'subject factor' if sf else 'no subject factor'}, {nm}, p {p}", c, key, fall)
                    if m == "complete" and sf and p == .005: atlas.table(c, 8)
--- OUT

##### [101] markdown []
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/ex4.txt
```

```
mplete, no subject, linear F(1), p 0.001 clusters  0, voxels []; 0/2 
    raw RDM, complete, F(1) at the deposited extent 80 clusters  3, voxels [146, 135, 88]; 1/2 L.STG
  log RDM, 54+, subject factor, F(4), p 0.005  clusters  0, voxels []; 0/2 
  log RDM, 54+, subject factor, linear F(1), p 0.005 clusters  1, voxels [312]; 0/2 
  log RDM, 54+, subject factor, F(4), p 0.001  clusters  0, voxels []; 0/2 
  log RDM, 54+, subject factor, linear F(1), p 0.001 clusters  1, voxels [138]; 0/2 
  log RDM, 54+, no subject, F(4), p 0.005      clusters  0, voxels []; 0/2 
  log RDM, 54+, no subject, linear F(1), p 0.005 clusters  0, voxels []; 0/2 
  log RDM, 54+, no subject, F(4), p 0.001      clusters  0, voxels []; 0/2 
  log RDM, 54+, no subject, linear F(1), p 0.001 clusters  0, voxels []; 0/2 
    log RDM, 54+, F(1) at the deposited extent 80 clusters  4, voxels [312, 160, 105, 90]; 1/2 L.STG
  raw RDM, 54+, subject factor, F(4), p 0.005  clusters  0, voxels []; 0/2 
  raw RDM, 54+, subject factor, linear F(1), p 0.005 clusters  1, voxels [219]; 0/2 
  raw RDM, 54+, subject factor, F(4), p 0.001  clusters  1, voxels [79]; 0/2 
  raw RDM, 54+, subject factor, linear F(1), p 0.001 clusters  0, voxels []; 0/2 
  raw RDM, 54+, no subject, F(4), p 0.005      clusters  0, voxels []; 0/2 
  raw RDM, 54+, no subject, linear F(1), p 0.005 clusters  0, voxels []; 0/2 
  raw RDM, 54+, no subject, F(4), p 0.001      clusters  0, voxels []; 0/2 
  raw RDM, 54+, no subject, linear F(1), p 0.001 clusters  0, voxels []; 0/2 
    raw RDM, 54+, F(1) at the deposited extent 80 clusters  3, voxels [219, 155, 108]; 1/2 L.STG
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/ex5.txt
```

```
, True)}
def pattern(k, w, key=None, extent=60, p_all=P2):
    for m, n in FA:
        for nm, A, st in (("one group", ONE[m, n, k, False], None), ("one group, subject factor", ONE[m, n, k, True], None), ("two groups", FA[m, n][2][False], k), ("two groups, subject factor", FA[m, n][2][True], k)):
            t = A.t(w) if st is None else A.one(k, w)
            for p in p_all: atlas.line(f"{n} RDM, {m}, {nm}, p {p}", A.clusters(t, "T", 0, p), key)
            if nm == "one group":
                c = A.clusters(t, "T", 0, .005, extent=extent); atlas.line(f"  same, at the deposited extent {extent}", c, key)
                if m == "complete" and n == "log": print(f"    extent needed for FWER 0.05: {A.kcrit('T', 0, .005)} voxels; largest t {t.max():.2f}"); atlas.table(c)
for f in ("Fig. 5A_stRSA_II_increasing_effect", "Fig. 6A_stRSA_RB_decreasing_effect", "Fig. 6B_stRSA_RB_Inverted-U_v1", "Fig. 6C_stRSA_RB_increasing_effect"):
    D, _, h = snap.brain_map(f); lab, n = ndi.label(D > 0, gs.G18); print(f"deposited {f}: {h}; clusters {sorted(np.bincount(lab.ravel())[1:].tolist())[::-1]}")
print(f"t(145) at p 0.005 is {stats.t.isf(.005, 145):.3f}")
--- OUT
deposited Fig. 5A_stRSA_II_increasing_effect: SPM{T}-filtered: u = 2.610, k = 80; clusters [512, 512, 313, 271, 123, 104, 96]
deposited Fig. 6A_stRSA_RB_decreasing_effect: SPM{T}-filtered: u = 2.610, k = 60; clusters [225, 140, 83]
deposited Fig. 6B_stRSA_RB_Inverted-U_v1: SPM{T}-filtered: u = 2.610, k = 60; clusters [362, 275, 184, 156, 134, 106]
deposited Fig. 6C_stRSA_RB_increasing_effect: SPM{T}-filtered: u = 2.610, k = 60; clusters [306, 205, 131]
t(145) at p 0.005 is 2.610

##### [140] markdown []
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/ex6.txt
```

```
t reproduced |
| fig4b-rsa-profiles | reproduced (assumption) |
| rsa-slope-ii-faster | not reproduced |
| fig4c-ii-brain-behaviour | not reproduced (assumption) |
| fig4c-ii-correlation-grows | partially reproduced (assumption) |
| fig4c-rb-no-brain-behaviour | reproduced (assumption) |
| fig5a-ii-increasing | not reproduced (assumption) |
| fig5a-ii-no-other-pattern | reproduced |
| fig6a-rb-decreasing | not reproduced |
| fig6b-rb-inverted-u | not reproduced |
| fig6c-rb-increasing | not reproduced |

How the analysis differs from the paper's. The images are processed with the code of this entry in place of SPM12, with
a different normalization and template, and the group mask needs data in all participants. The strategy models are rebuilt from the text.
Feedback after no response has a regressor of its own. Cluster correction is random-field theory, as in SPM. The extents of the
deposited stRSA maps (60 to 80 voxels) are far below what it asks for here (234 to 341 voxels), so part of the difference in the stRSA
claims is the correction and not the maps. With those extents more of the named regions appear, but at most half of them on the main reading.

What was found about the dataset. The behaviour is complete and gives the paper's accuracy statistics to the last digit.
Trials without a response carry a response time of 0, and the paper's response times include them. The deposited RDMs are on raw
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,330p claims/feng-2021.yaml
```

```
# file names, among them scripts named for the stRSA and folders for RDMs and bound modeling. They were
# not opened and nothing here rests on them. If they are the authors' code, they may settle O4 and O7 to
# O9, and the protocol then has the code followed where the Methods are silent.
#
# Data the paper used. 60 young adult native Mandarin speakers (mean age 21.2 years, 18 to 28, right
# handed), 30 per group, II (22 female) and RB (19 female), between subjects. One fMRI session of 6 runs
# ("training blocks"), each with 40 sound trials (every sound once, random order) and 10 null trials, 240
# sound trials in all. A trial lasts 3 TRs (7.5 s), with a 0.5 s sound in the 800 ms silent gap, a
# four-way button response within 2 s, and feedback for 750 ms (correct, wrong or no response) 2 to 4 s
# after the stimulus. Sounds are ripples varying in spectral (0.25 to 1.33 cyc/oct) and temporal (4 to 10
# Hz) modulation, 10 per category; the II set is the RB set rotated by 45 degrees. Siemens 3T, sparse
# EPI, TR 2.5 s, 31 slices, 3.5 x 3.5 mm in plane, 3.5 mm slices with a 1.1 mm gap; T1 at 1 mm.
# Measured per trial are the sound, its category, the response, accuracy and response time.
#
# Methods shared by the claims, all from the Methods unless noted.
# - Behavioural LME (Behavioral data modeling, paragraph 1): fixed effects group, block and their
#   interaction, one value per participant and block, then an ANOVA of the model. The Methods code the
#   block as 1 to 6 mean-centred, but the reported F(5,348) needs a factor of six levels, and 348 is 360
#   values minus 12 fixed-effect cells (residual degrees of freedom). The block is taken as a factor with
#   residual degrees of freedom, as in the results; the numeric block is a variant.
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/feng-2021.yaml'))
print(c.keys())
for x in c['claims'][17:]:
    print('\n==',x['id'],'\n S:',x['statement'],'\n E:',x.get('expected'),'\n C:',x.get('criterion'))
E
```

```
dict_keys(['schema_version', 'paper', 'claims', 'checks'])

== fig3b-feedback-group-by-block 
 S: The change of feedback activation over blocks differs between the groups in a corticostriatal network of frontal, parietal, occipital and striatal regions. 
 E: None 
 C: Flexible factorial ANOVA with group (between) and block 1 to 6 (within) on the per-block feedback contrast, interaction F test, cluster FWER 0.05 (Results, paragraph 2; Figure 3B legend), readings of O5 and O6. The text names two dependent variables, feedback against baseline and correct minus incorrect, and does not say which Figure 3B shows. The readings are (a) feedback against baseline, which Figure 3C states and with which the text calls Figure 3B consistent, and (b) correct minus incorrect. Judged by the region rule of the header over L.PreCG, right MFG, left and right IPL, medial SFG/ACC, occipital cortex, left and right putamen, and caudate.

== fig3c-roi-main-effect-block 
 S: Feedback activation in the bilateral STG, IPL and PreCG decreases over training blocks in both groups. 
 E: None 
 C: ROI analysis of the header (feedback against baseline, AAL regions, hemispheres combined). Per ROI a group-by-block ANOVA with 348 residual degrees of freedom, FDR over 18 tests (header note N2). Reproduced when the main effect of block has q < 0.05 in STG, IPL and PreCG and the pooled mean falls from block 1 to block 6 in each. Partially reproduced when that holds for one or two of them. The text says the trend holds in both groups, yet its last sentence says frontoparietal activation increased in RB learners, so the change is also reported per group and does not decide the outcome.

== fig3c-roi-interaction 
 S: The change of feedback activation over blocks differs between the groups in the caudate, putamen, IFG, IPL and PreCG. 
 E: None 
 C: Same ANOVAs and FDR as fig3c-roi-main-effect-block. The paper calls the putamen significant at q = 0.067, so its threshold is unclear. Reproduced when the interact
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 140,420p attempts/feng-2021-01.yaml
```

```
supports.
- claim: fig3a-ii-learners-use-ii-strategies
  outcome: partially_reproduced
  notebook: reproduce_feng_2021.ipynb
  output: claim:fig3a-ii-learners-use-ii-strategies
  measured: 20.933
  assumed: true
  notes: On the normalized space II strategies are the most frequent (86 of 180 against 58 RB and 36 random,
    chi-square 20.9, p = 2.8e-05), but the chi-square is below the tolerance of 23.2 to 28.3; with the
    legend's models it is 29.1, above it. On log frequencies RB strategies are the most frequent, so the
    outcome rests on the normalized space. The deposited fits give the paper's counts exactly. On log
    frequencies the counts are 58 II, 85 RB and 37 random with all models (65, 78 and 37 with the legend's),
    which would not reproduce the claim. Question for the authors, in which space were the models fitted,
    and what are the bounds of each model?
  deviations:
  - Assumed the form of the models, whose diagrams are in Figure S3 (not supplied). The unidimensional
    models take the response orders of the category means, and the minimum distance model fixes three
    of its eight coordinates so that it has the six parameters of the Methods.
  - Assumed the normalized 0 to 1 space for the fits, on which the authors' sound generator (codes/generate_sounds)
    defines the sounds. The log frequencies are shown.
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p attempts/feng-2021-01.yaml
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/bycgezvv5.txt

Preview (first 2KB):
    leaves out much of the pallidum, putamen and superior parietal cortex. A mask of voxels with at least
    54 participants is shown as a variant.
  - Assumed a subject factor in the one-group model, as the deposited two-group maps have one. Without
    it at most one of the two parts is found.
  - The voxel threshold is p 0.005, which the Figure 5 legend gives and the headers of the deposited maps
    show for Figures 3B to 6. p 0.001 is shown.
- claim: figs5cd-sound-activation-rb
  outcome: partially_reproduced
  notebook: reproduce_feng_2021.ipynb
  output: claim:figs5cd-sound-activation-rb
  assumed: true
  notes: 'The first part holds: all 15 regions are active in RB learners. The second does not hold in
    full: with the complete mask at most two of dorsal medial prefrontal cortex, SMG and middle temporal
    cortex show the decrease. With the 54+ mask and a falling line all three do, so the outcome rests
    on the mask. The decrease is not restricted to them; the largest clusters are in the precuneus, fusiform
    and parahippocampal gyrus. Question for the authors, which group mask and which model gave Figure
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,690p attempts/feng-2021-01.yaml
```

```
- Group tests use the voxels where all 60 participants have gray-matter data (30,116 of 68,870), which
    leaves out much of the pallidum, putamen and superior parietal cortex. A mask of voxels with at least
    54 participants is shown as a variant.
  - The searchlight follows the Methods (stRSA, paragraphs 2 and 3), with the log-transformed RDM. The
    radius of 3 voxels and the averaging of a sound's t maps over the two blocks are those of the authors'
    script derivatives/stRSA_codes/stRSA_sl_LSS.m. The raw RDM, which that script uses, is shown.
  - The main factorial model has a subject factor, as the degrees of freedom in the headers of the deposited
    maps show. The model without one is shown.
  - The voxel threshold is p 0.005, which the Figure 5 legend gives and the headers of the deposited maps
    show for Figures 3B to 6. p 0.001 is shown.
  - The deposited maps of these effects have 1 degree of freedom, with weights that are not given. A linear
    contrast over the five windows is shown beside the F test with 4 degrees of freedom.
- claim: fig4a-rsa-main-effect-group
  outcome: reproduced
  notebook: reproduce_feng_2021.ipynb
  output: claim:fig4a-rsa-main-effect-group
  notes: Clusters with a better fit in II learners lie in the left PreCG and left IPL under every reading
    (962 voxels at p 0.005 with a subject factor). The two-sample t-test on participants' means also finds
    the cluster (420 voxels, p = 0.023). The mean fit is 0.035 against 0.025 in the left PreCG and 0.034
    against 0.023 in the left IPL.
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 690,960p attempts/feng-2021-01.yaml; date -u
```

```
- The images were processed with this entry's own code in place of SPM12, with an affine and diffeomorphic
    normalization to the MNI152NLin2009cAsym template in place of SPM's unified segmentation. The other
    steps follow the Methods (Univariate activation analysis, paragraphs 1 and 2).
  - Group tests use the voxels where all 60 participants have gray-matter data (30,116 of 68,870), which
    leaves out much of the pallidum, putamen and superior parietal cortex. A mask of voxels with at least
    54 participants is shown as a variant.
  - The searchlight follows the Methods (stRSA, paragraphs 2 and 3), with the log-transformed RDM. The
    radius of 3 voxels and the averaging of a sound's t maps over the two blocks are those of the authors'
    script derivatives/stRSA_codes/stRSA_sl_LSS.m. The raw RDM, which that script uses, is shown.
  - Assumed the model of one group without a subject factor, whose t(145) the deposited maps' thresholds
    show. The two-group models and a subject factor are shown.
- claim: fig6a-rb-decreasing
  outcome: not_reproduced
  notebook: reproduce_feng_2021.ipynb
  output: claim:fig6a-rb-decreasing
  notes: No cluster survives under any reading. At the deposited extent of 60 voxels one cluster (124
    voxels, corrected p = 0.40) reaches the left STG, and none the left MOG or the right STG.
  deviations:
  - The images were processed with this entry's own code in place of SPM12, with an affine and diffeomorphic
    normalization to the MNI152NLin2009cAsym template in place of SPM's unified segmentation. The other
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "ANOVA\|348\|flexible\|factorial\|main effect\|interaction effect\|AAL\|ROI-based\|region-of-interest\|emerging\|weight\|contrast" paper/*.txt | cut -c1-1500 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=$(grep -l "^verifications" attempts/*.yaml | tail -3 | head -1); echo $f; python3 - "$f" <<'E'
import sys
s=open(sys.argv[1]).read();i=s.index('\nverifications');print(s[i:i+5000])
E
python3 -c "
import json,glob
for f in glob.glob('schema*/*attempt*')+glob.glob('**/attempt*.schema.json',recursive=True)[:3]:
  print(f); d=json.load(open(f)); print(json.dumps(d['properties'].get('verifications'),indent=1)[:5000])" 2>&1 | head -150; ls
```

```
attempts/zhu-2026-01.yaml

verifications:
- date: '2026-12-26'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier tested the ccg, asymmetry, peak_sd, anova
    and sign_test helpers on synthetic inputs, read the authors' code at the cited commit, and queried the
    Dryad API for version 414567. Its report is transcripts/zhu-2026/verifier-1-report.md.
  results:
  - claim: fig1c-crfs-overlap
    agrees: true
    outcome: blocked
    reason: The archive has no CRF-mapping spikes. The criterion also names no measure of overlap.
    response: The notes now add that the paper gives no measure of the overlap. Outcome unchanged.
  - claim: fig1d-orientation-column
    agrees: true
    outcome: blocked
    reason: The archive has no grating spikes or tuning values.
[... 240 more lines not kept]
```

**Agent**

Now the paper's Methods and Results on the ANOVA, the ROI models, and the ROI-based RSA. These decide the four contested outcomes.

**Agent calls Bash**

```bash
f=paper/10.1016-j.neuroimage.2021.118565.txt; python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
for k in ["Univariate activation analysis","stRSA","tatiotemporal representational"]: print(k,[m.start() for m in re.finditer(k,t)][:20])
i=t.index("Univariate activation analysis"); 
print(t[i:i+14000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.index("Feedback-related corticostriatal activations"); print(t[i:i+14000])
j=t.index("Model-Based Analyses"); print("#####",t[j:j+7000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
for k in ["Fig. 3 ","Fig. 4 ","Figure 3","Figure 4","Fig. 5 "]:
  for m in re.finditer(re.escape(k),t): print(k,m.start(),t[m.start():m.start()+120].replace("\n"," "))
print(t[-9000:])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

Most points are clear now. Before designing the strategy variants and the interaction-weights check, I'm looking at the deposited fit table and the authors' script.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cd entries/feng-2021; cat > $TMPDIR/dev/a.py <<'E'
import sys; sys.path.insert(0,'entries/feng-2021')
sys.dont_write_bytecode=True
import ds003764 as ds, pandas as pd, pickle
s=ds.Snapshot(); print(len(s.large))
pd.set_option("display.width",250,"display.max_columns",60)
f=s.excel("derivatives/bound_modeling/4cat_fitsummary.xlsx"); print(f.head(12).to_string()); print(f.describe().T.to_string()); print(f.columns.tolist())
print(f.groupby(["ModelNum","ModelType"]).size())
print([p for p in list(s.small)+list(s.large) if not p.startswith("sub-")])
for p in s.small:
    if p.endswith('.m'): print("=====",p); print(s.small[p].decode(errors='replace')[:6000])
E
cd - >/dev/null; time executed/feng-2021/.venv/bin/python $TMPDIR/dev/a.py > $TMPDIR/dev/a.txt 2>&1; head -c 28000 $TMPDIR/dev/a.txt
```

```
real	0m2.017s
user	0m0.881s
sys	0m0.069s
463
                  CatStruct  Sub  Block  nTrials                         ModelNum    BIC  nParams  ProportionRA    ModelSubType                ModelType
0   Information Integration    1      1       38                          Optimal  92.49        1          0.53      Optimal II  Information Integration
1   Information Integration    1      2       39  Suboptimal Length-Orientation 1  95.64        3          0.64     Conjunction               Rule Based
2   Information Integration    1      3       34                          Optimal  80.02        1          0.50      Optimal II  Information Integration
3   Information Integration    1      4       35         Three Criteria Length 34  80.71        4          0.43  Unidimensional               Rule Based
4   Information Integration    1      5       37                         Grid/SPC  71.19        5          0.70        Grid/SPC  Information Integration
5   Information Integration    1      6       34         Three Criteria Length 32  79.55        4          0.47  Unidimensional               Rule Based
6   Information Integration    3      1       33                          Optimal  82.85        1          0.48      Optimal II  Information Integration
7   Information Integration    3      2       34         Three Criteria Length 32  69.60        4          0.50  Unidimensional               Rule Based
8   Information Integration    3      3       38         Three Criteria Length 32  97.83        4          0.47  Unidimensional               Rule Based
9   Information Integration    3      4       39                          Optimal  87.89        1          0.54      Optimal II  Information Integration
10  Information Integration    3      5       38         Three Criteria Length 32  94.21        4          0.55  Unidimensional               Rule Based
11  Information Integration    3      6       38                          Optimal  94.61        1          0.53      Op
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/b.py <<'E'
import sys,os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[k]="1"
R='entries/feng-2021'
import shutil
sys.path.insert(0,R)
import ds003764 as ds, behaviour as bh, numpy as np, pandas as pd, itertools, math
s=ds.Snapshot(); tr=ds.events(s); so=ds.sounds(s)
f=s.excel("derivatives/bound_modeling/4cat_fitsummary.xlsx").sort_values(["Sub","Block"]).reset_index(drop=True)
g=tr.groupby("sub").group.first()
def data(i,b):
    e=tr[(tr["sub"]==f"sub-{i:02d}")&(tr.block==b)&(tr.resp>0)]; q=so[g[f"sub-{i:02d}"]]; return q.x[e.item].values,q.y[e.item].values,e.resp.values.astype(np.int64)
out={}
for K,nm in ((1.,"norm"),(bh.STRETCH,"log"),(1/bh.STRETCH,"inv")):
  D=[]
  for _,r in f.iterrows():
    m=r.ModelNum
    x,y,resp=data(r.Sub,r.Block); n=len(resp); assert n==r.nTrials
    if m=="Optimal": o={"LCopt" if r.ModelType[0]=="I" else "CCopt":(5 if r.ModelType[0]=="I" else 2)}; v=bh.best(list(o.values())[0],[[t] for t in bh.SG],x,y*K,resp,K=K)+math.log(n)
    elif m.startswith("Subopt"): v=bh.best(1,[[a,b,t] for a in(.4,.6) for b in(.4,.6) for t in bh.SG],x,y*K,resp,K=K)+3*math.log(n)
    else: continue
    D.append((m+r.ModelType[0],v-r.BIC))
  D=pd.DataFrame(D,columns=["m","d"]); print(nm); print(D.groupby("m").d.describe().round(3).to_string()); print(D.groupby("m").d.apply(lambda v:(abs(v)<.05).mean()).to_dict())
# unidimensional: search all orders on both dimensions
for m in ("Three Criteria Length 32","Three Criteria Length 34"):
  T={}
  for _,r in f[f.ModelNum==m].iterrows():
    x,y,resp=data(r.Sub,r.Block); n=len(resp)
    for dn,v in (("t",x),("s",y)):
      for p in itertools.permutations((1,2,3,4)): T.setdefault((dn,p),[]).append(bh.uc(v,resp,list(p))+4*math.log(n)-r.BIC)
  T={k:np.array(v) for k,v in T.items()}; z=sorted(T,key=lambda k:np.median(abs(T[k])))[:4]; print(m,[(k,np.median(T[k]).round(2),(abs(T[k])<.05).mean().round(2)) for k in z])
E
executed/feng-2021/.venv/bin/python $TMPDIR/dev/b.py; date -u; git status --short | head
```

```
norm
                                  count   mean    std    min    25%    50%    75%    max
m                                                                                       
OptimalI                           59.0  0.157  1.696 -3.488 -0.957  0.091  1.045  4.413
OptimalR                           72.0  0.199  2.352 -5.580 -1.416  0.257  1.839  7.557
Suboptimal Length-Orientation 1R   11.0  0.569  1.734 -1.318 -0.760  0.027  1.634  4.034
{'OptimalI': 0.03389830508474576, 'OptimalR': 0.013888888888888888, 'Suboptimal Length-Orientation 1R': 0.09090909090909091}
log
                                  count   mean    std    min    25%    50%     75%     max
m                                                                                         
OptimalI                           59.0  6.849  4.621 -4.574  3.481  7.208  10.760  16.100
OptimalR                           72.0  2.576  4.423 -7.940 -0.246  2.360   4.812  18.078
Suboptimal Length-Orientation 1R   11.0  4.066  5.337 -5.020  0.055  6.034   8.143  10.475
{'OptimalI': 0.0, 'OptimalR': 0.0, 'Suboptimal Length-Orientation 1R': 0.0}
inv
                                  count   mean    std     min    25%    50%    75%     max
m                                                                                         
OptimalI                           59.0  1.354  5.020  -9.352 -2.132  1.067  5.361  11.957
OptimalR                           72.0 -0.987  3.856 -14.096 -2.906  0.020  1.482   4.864
Suboptimal Length-Orientation 1R   11.0 -0.857  3.995  -8.270 -2.864  0.443  0.687   4.423
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/c.py <<'E'
import sys,os
R='entries/feng-2021'; sys.path.insert(0,R)
import ds003764 as ds, behaviour as bh, numpy as np, math
from scipy.optimize import minimize
from scipy.stats import norm
s=ds.Snapshot(); tr=ds.events(s); so=ds.sounds(s)
f=s.excel("derivatives/bound_modeling/4cat_fitsummary.xlsx").sort_values(["Sub","Block"]).reset_index(drop=True)
g=tr.groupby("sub").group.first(); B={}
for _,r in f.iterrows():
    if r.ModelNum!="Optimal": continue
    k=f"sub-{r.Sub:02d}"; e=tr[(tr["sub"]==k)&(tr.block==r.Block)&(tr.resp>0)]; q=so[g[k]]; B.setdefault(g[k],[]).append((q.x[e.item].values,q.y[e.item].values,e.resp.values,e.category.values,r.BIC,r.ProportionRA))
S=np.exp(np.linspace(math.log(.02),math.log(3),60))
def bics(k,cx,cy,K,eps=0):
    o=[]
    for x,y,r,c,b,pa in B[k]:
        if k==1: a=(x-cx)[:,None]/S; d=(y-cy)[:,None]*K/S; hi=(np.isin(r,(2,4)),np.isin(r,(1,2)))
        else:
            u=((x-cx)*1+(y-cy)*K)/2**.5; v=((x-cx)-(y-cy)*K)/2**.5; a=u[:,None]/S; d=v[:,None]/S; hi=(np.isin(r,(2,4)),np.isin(r,(3,4)))
        p=norm.cdf(np.where(hi[0][:,None],a,-a))*norm.cdf(np.where(hi[1][:,None],d,-d)); p=np.maximum(p,1e-10); o.append((-2*np.log(p).sum(0)).min()+math.log(len(x)))
    return np.array(o)
for k in (0,1):
    b=np.array([t[4] for t in B[k]]); pa=np.array([t[5] for t in B[k]]); acc=np.array([(t[2]==t[3]).mean() for t in B[k]]); print("group",k,"ProportionRA minus accuracy max",abs(pa-acc).max())
    if k==0:  # response map check
        for x,y,r,c,_,_ in B[0][:1]: print({j:(x[c==j].mean().round(2),y[c==j].mean().round(2)) for j in (1,2,3,4)})
    h=lambda p: np.mean((bics(k,*p)-b)**2)
    print(" base",h((.505,.505,1))**.5); m=min((minimize(h,x0,method="Nelder-Mead",options=dict(maxiter=120)) for x0 in ((.505,.505,1),(.5,.5,1.3),(.5,.5,.8))),key=lambda m:m.fun); print(" best centre, stretch",m.x.round(3),"rms",m.fun**.5)
E
(time timeout 170 executed/feng-2021/.venv/bin/python $TMPDIR/dev/c.py) 2>&1
```

**Agent calls Bash**

```bash
executed/feng-2021/.venv/bin/python - <<'E'
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'entries/feng-2021')
import ds003764 as ds
s=ds.Snapshot()
print(s.small.get('derivatives/stRSA_codes/stRSA_sl_LSS_permutation.m',b'').decode(errors='replace')[:5000] or [ (p,v) for p,v in s.large.items() if p.endswith('.m')])
for p in ('codes/stRSA_sl_LSS.m','derivatives/stRSA_codes/stRSA_sl_LSS_permutation.m'):
    print("====",p); print(s.read(p).decode(errors='replace')[:7000])
E
```

```
group 0 ProportionRA minus accuracy max 0.0050000000000000044
{1: (np.float64(0.29), np.float64(0.49)), 2: (np.float64(0.45), np.float64(0.78)), 3: (np.float64(0.51), np.float64(0.26)), 4: (np.float64(0.77), np.float64(0.48))}
 base 1.6917850200755182
 best centre, stretch [0.521 0.481 0.983] rms 1.3264163713872954
group 1 ProportionRA minus accuracy max 0.0050000000000000044
 base 2.341640611714537
 best centre, stretch [0.497 0.444 0.921] rms 0.8695944275818843

real	0m11.488s
user	0m10.535s
sys	0m0.139s
```

```
[('codes/generate_sounds/four_proper_myRipple.m', ('3rfisAijpPRcSgBT6eDNS3B0E6RX0haw', '1b41daa7555d9a8e1845e826cd4f068f', 2084)), ('codes/generate_sounds/multimvripfft.m', ('JrMBxGHvD4OP0YRzmDNyCC_0jG2aIu6F', 'aa420e0932ec08ee33701543eb0f9402', 4564)), ('codes/stRSA_sl_LSS.m', ('5C7x97QGOBLAL4C8lKEEu66Wn2SpYNXI', 'c7df232ad79ad252f789eff0f69efbf7', 3664)), ('codes/stRSA_sl_LSS_permutation.m', ('XvSFUEhnBmKQRP1azqGOuTUm8Pww4oJo', 'b087610be06b7d3db15685f378669c91', 4114)), ('derivatives/stRSA_codes/stRSA_sl_LSS.m', ('HqAaEJIs6EFgJugQj9zqJ4Q4ML2pX1Ha', 'c7df232ad79ad252f789eff0f69efbf7', 3664)), ('derivatives/stRSA_codes/stRSA_sl_LSS_permutation.m', ('vAXjGO2JYrIlWMZ9u.Rb_3_k1qwwRcDl', 'b087610be06b7d3db15685f378669c91', 4114)), ('metadata/stRSA_codes/stRSA_sl_LSS.m', ('hK3nj9T.xN.AuwkuIstddtXwSxbAUe3d', 'c7df232ad79ad252f789eff0f69efbf7', 3664)), ('metadata/stRSA_codes/stRSA_sl_LSS_permutation.m', ('M9VZKpn4GT.7V.0UnLwUfhkwTHYneKZF', 'b087610be06b7d3db15685f378669c91', 4114))]
==== codes/stRSA_sl_LSS.m
%% Searchlight-based spatiotemporal representational similarity analysis (stRSA) 
% Gangyi Feng 2021 Sep.

clear;
% load behavioral data
behav = readtable('Participants_behav.xlsx');

% order as the same order as the subject-level LSS regressors
% subject=1; block=2; stim_onset=8
[fdata, I] = sortrows(behav,[1, 2, 8]);

% Initialize Matlab Parallel Computing Enviornment
poolobj = gcp('nocreate');
CoreNum=28;
if isempty(poolobj)
    parpool('local', CoreNum);
else
    disp('Already initialized');
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch.py <<'E'
R='entries/feng-2021/'
def sub(f,prs):
    s=open(R+f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(R+f,'w').write(s)
sub('imaging.py',[
("  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a).\n","""  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a). Radius 3 is also the radius whose mean count is nearest the
  paper's 90 (O8b), which subject() checks against 8 and 10 as the squared radius. Two readings are returned beside it:
  all 80 trials of a window with the perceptual RDM repeated, same-sound pairs at distance 0 (O7b), and single blocks
  in place of windows (O6d).
"""),
("    return o, mu\n" if False else "o[:, b] = post*np.minimum(P[:, b].sum(0), 1); return o, mu","o[:, b] = post*np.minimum(P[:, b].sum(0), 1); return o, mu, X/B"),
("post,mu=segment(t2,tp[\"P\"])","""post,mu,t2=segment(t2,tp["P"])
    # agreement with the template, from intensity alone (no tissue prior): gray and white matter cut midway between the class means
    b2=tp["P"].sum(0)>.5; cut=(mu[2]+mu[0])/2,(mu[0]+mu[1])/2; dice=lambda a,b: float(2*(a&b).sum()/(a.sum()+b.sum()))
    dg,dw=dice(b2&(t2>cut[0])&(t2<cut[1]),b2&(tp["P"][0]>.5)),dice(b2&(t2>=cut[1]),b2&(tp["P"][1]>.5))"""),
("    sh=gm.shape; fw=6/2.3548","""    # normalized mean EPI, and its own brain mask (intensity) against the template's inside the EPI's field of view
    me=np.mean([r[...,::8].mean(3) for r in runs[:1]],0).astype("f4"); em=ndi.binary_fill_holes(ndi.binary_opening(prep_epi(me)>.3)); view=tri(np.ones(me.shape,"f4"),c3)>.5
    de=dice((tri(em.astype("f4"),c3)>.5)&view,(tp["bm"]>.5)&view); look=[tri(me,c3).reshape(GSH),tri(ndi.gaussian_filter(T,1.),ap(np.linalg.inv(aT)@A,us(GX3))).reshape(GSH)]
    sh=gm.shape; fw=6/2.3548"""),
("""    mm=M.astype("f4")\n""","""    W80=np.stack([np.concatenate([tt[w],tt[w+1]]) for w in range(5)]); M80=np.stack([rdm[k] for k in ("log80","raw80")]).astype("f4"); z80,_=searchlight(np.ascontiguousarray(W80.transpose(2,0,1)).astype(np.float32),idx,ijk,ball(3),M80)
    z6,_=searchlight(np.ascontiguousarray(tt.transpose(2,0,1)).astype(np.float32),idx,ijk,ball(3),Mo); radii={q: float(np.mean(ndi.convolve(M.astype(int),ball_volume(q),mode="constant")[M])) for q in (8,9,10)}
    mm=M.astype("f4")\n"""),
("RS=np.stack([[tomni(v) for v in w] for w in z5])","RS,R80,R6=(np.stack([[tomni(v) for v in w] for w in z]) for z in (z5,z80,z6))"),
("rs=RS[...,tp[\"br\"]],fit=fit","rs=RS[...,tp[\"br\"]],rs80=R80[...,tp[\"br\"]],rs6=R6[...,tp[\"br\"]],look=look,dice=(dg,dw,de),radii=radii,fit=fit"),
("def nconv(v, m, c, thr=.5):","def ball_volume(q): g = np.indices((7, 7, 7))-3; return ((g**2).sum(0) <= q).astype(int)\ndef nconv(v, m, c, thr=.5):"),
("""    The regions of Figures 4B and 4C are the two clusters of the deposited interaction map (dep) and, as a variant,
    9 mm spheres on the paper's peaks (sph).\"""","""    The regions of Figures 4B and 4C are the two clusters of the deposited interaction map (dep) and, as variants,
    9 mm spheres on the paper's peaks (sph) and the whole AAL2 regions (aal), which no result of these data chose.\""""),
("""        tp["regions"]["sph", k] = (((GX3-p)**2).sum(1) <= 81.1).reshape(GSH)
""","""        tp["regions"]["sph", k] = (((GX3-p)**2).sum(1) <= 81.1).reshape(GSH)
        q3 = np.round(ap(np.linalg.inv(tp["laba"]), GX3)).astype(int); ok = ((q3 >= 0) & (q3 < tp["lab"].shape)).all(1); f = np.zeros(len(q3), int); f[ok] = tp["lab"][tuple(q3[ok].T)]
        tp["regions"]["aal", k] = (f == number[{"L.STG": "Temporal_Sup_L", "L.IFGtri": "Frontal_Inf_Tri_L"}[k]]).reshape(GSH)
"""),
("""for n in ("log", "raw")} for g in (0, 1)}
""","""for n in ("log", "raw")} for g in (0, 1)}
    for g in (0, 1):
        for n in ("log", "raw"): two = pd.concat([sounds[g]]*2, ignore_index=True); rdm[g][n+"80"] = ranked(perceptual_rdm(two, n == "log"))
"""),
("import numpy as np\nfrom numba","import numpy as np\nimport pandas as pd\nfrom numba"),
])
sub('groupstats.py',[
("  participants. OneSample with g is the two-sample t-test on participants' means.\n","""  participants. OneSample with g is the two-sample t-test on participants' means.
- permuted: the largest cluster of each effect when group labels are permuted or participants' changes over blocks
  change sign. It gives the extent for cluster FWER 0.05 without the random-field formula, and keeps the variation
  between participants. A check of the correction, not the paper's method.
"""),
("""        o = []
        for n, ks in s.regions(key).items():
            r = np.isin(s.vol, ks)
            if any((c["vox"] & r).any() and (sign is None or sign[c["vox"] & r].mean() > 0) for c in clusters): o.append(n)
        return o""","""        o = {}
        for n, ks in s.regions(key).items():
            r = np.isin(s.vol, ks); k = [int((c["vox"] & r).sum()) for c in clusters if (c["vox"] & r).any() and (sign is None or sign[c["vox"] & r].mean() > 0)]
            if k: o[n] = sum(k)
        return o"""),
('"""Regions with voxels in a surviving cluster. sign:','"""Regions with voxels in a surviving cluster, with their number. sign:'),
("if key else []; t = f\"","if key else {}; t = f\""),
("{' '.join(h)}\" if key","{' '.join(f'{n}({k})' for n, k in h.items())}\" if key"),
("print a row: surviving" if False else "Print a row: surviving clusters, their sizes and the regions of the rule that were found.","Print a row: surviving clusters, their sizes and the regions found, each with its number of overlapping voxels."),
("def volume(v, m):",'''def permuted(Y, g, mask, what, p, seed, n=500, w=None, subject=True):
    """The largest cluster of each of n null datasets. what: "group", "inter" and "slope" permute the group labels,
    "block" and "pattern" (one group, t of weights w) flip the sign of participants' deviations from their own mean."""
    rng = np.random.default_rng(seed); N, K, V = Y.shape; Y = Y.astype(np.float32); m = Y.mean(1); W = Y-m[:, None]; ssw = (W**2).sum((0, 1)); W = W.reshape(N, -1); o = np.zeros(n, int); g = np.asarray(g)
    w = None if w is None else np.asarray(w, float); lo = [slice(a.min(), a.max()+1) for a in np.nonzero(mask)]; box = mask[tuple(lo)]; v = np.zeros(box.shape)
    if what == "slope": C = np.tensordot(Y, w/(w@w), (1, 0)); sc = (C**2).sum(0)
    for i in range(n):
        flip = what in ("block", "pattern"); q = g if flip else rng.permutation(g); s = rng.choice([-1., 1.], N) if flip else np.ones(N)
        if what == "pattern":
            M = (s@W/N).reshape(K, V); df = (N-1)*K; ms = (ssw-N*(M**2).sum(0)+K*((m-m.mean(0))**2).sum(0))/df; st = w@M/np.sqrt(ms*(w@w)/N); u = stats.t.isf(p, df)
        else:
            A = np.stack([(q == a)/np.sum(q == a) for a in (0, 1)]); k = np.bincount(q); r = (1/k).sum()
            if what == "slope":
                c = A@C; st = (c[0]-c[1])/np.sqrt((sc-(k[:, None]*c**2).sum(0))/(N-2)*r); u = stats.t.isf(p, N-2)
            else:
                M = ((A*s)@W).reshape(2, K, V); e = ssw-(k[:, None, None]*M**2).sum((0, 1)); df = (N-2)*(K-1); gm = A@m
                if not subject: e = e+K*((m-gm[q])**2).sum(0); df = (N-2)*K
                ms = e/df; u = stats.f.isf(p, 1, df)
                if what == "group": st = (gm[0]-gm[1])**2/(ms*r/K)
                else: c = np.tensordot(w, M.mean(0) if what == "block" else (M[0]-M[1])/2, 1); st = c*c/(ms*r/4*(w@w))
        v[box] = st; l, z = ndi.label(v > u, G18); o[i] = np.bincount(l.ravel())[1:].max() if z else 0
    return o
def volume(v, m):'''),
])
sub('behaviour.py',[
("  a block slope, per participant.\n","  a block slope, per participant. numeric=True takes the block as the centred number 1 to 6, the Methods' coding, with\n  356 residual degrees of freedom.\n"),
("def lme(Y,g,slope=False,coding=\"sum\"):","def lme(Y,g,slope=False,coding=\"sum\",numeric=False):"),
("    if coding==\"sum\": C=","    if numeric: C=t[:,None]\n    elif coding==\"sum\": C="),
("(\"block\",range(2,k+1)),(\"inter\",range(k+1,2*k))","(\"block\",range(2,2+C.shape[1])),(\"inter\",range(2+C.shape[1],p))"),
("    elif m==8: U=","    elif m==10: U=np.array([[.26,.505],[p[0],p[1]],[p[2],p[3]],[.76,.505]]); s=math.exp(p[4])\n    elif m==11: U=np.array([[.33,.68],[p[0],p[1]],[p[2],p[3]],[.68,.33]]); s=math.exp(p[4])\n    elif m==8: U="),
("def strategy(fit, legend=False):",'''def mdc(x, y, r, unit, stretch=1., five=False):
    """Variants of the minimum distance model, (-2 ln L, parameters, BIC). unit "ii" or "rb": the structure whose category
    means place the fixed unit. five: two units fixed, which leaves five parameters, as many as the deposited fit table
    gives its Grid/SPC model."""
    U = {"ii": np.array([[.26,.505],[.505,.75],[.505,.26],[.76,.505]]), "rb": np.array([[.33,.68],[.68,.68],[.33,.33],[.68,.33]])}[unit]
    cen = np.array([[np.mean(x[r==k]), np.mean(y[r==k])] if (r==k).any() else [.5,.5] for k in (1,2,3,4)]); y = y*stretch
    S = [[*u.ravel()[2:6], *([] if five else [u[3,1]]), s] for u in (U, cen) for s in SG]+[[.6,.6,.6,.4,*([] if five else [.5]),s0],[.4,.6,.4,.4,*([] if five else [.5]),s0]]
    v = best((10 if five else 8)+(unit == "rb"), S, x, y, r, 700, stretch); k = 5 if five else 6; return v, k, v+k*math.log(len(r))
def strategy(fit, legend=False):'''),
])
E
python3 $TMPDIR/dev/patch.py && git diff --stat; grep -n "mu=segment\|return o, mu" entries/feng-2021/imaging.py
```

```
entries/feng-2021/behaviour.py  | 20 ++++++++++++++++----
 entries/feng-2021/groupstats.py | 39 ++++++++++++++++++++++++++++++++-------
 entries/feng-2021/imaging.py    | 31 ++++++++++++++++++++++++-------
 3 files changed, 72 insertions(+), 18 deletions(-)
258:    o = np.zeros_like(P); o[:, b] = post*np.minimum(P[:, b].sum(0), 1); return o, mu, X/B
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/one.py <<'E'
import sys,os,time,pickle
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/feng-2021')
import numpy as np, ds003764 as ds, imaging as im
s=ds.Snapshot(); tr=ds.events(s); so=ds.sounds(s); pr=im.prepare(s,tr,so); tp,rdm,ev=pr
if sys.argv[1]=="one":
    k="sub-21"; g=tr.groupby("sub").group.first()[k]
    im.subject("sub-01",s.links("sub-01"),ev["sub-01"],rdm[0],tp) if 0 else None
    r=im.subject(k,s.links(k),ev[k],rdm[g],tp); print("s",r["seconds"],"GB",r["peak_gb"],"dice GM WM EPI",r["dice"],r["radii"],r["sphere"],r["rs80"].shape,r["rs6"].shape)
    for a in ("rs","rs80","rs6"): print(a,np.nanmean(r[a]),np.isfinite(r[a]).mean())
    a,b=r["rs"][:,0],r["rs80"][:,0]; q=np.isfinite(a)&np.isfinite(b); print("corr 40 vs 80",np.corrcoef(a[q],b[q])[0,1])
else:
    t=time.time(); S,R=im.all_subjects(s,tr,pr,ds.SUBJECTS[::10]); print("all",time.time()-t); pickle.dump((S,R),open(os.environ["TMPDIR"]+"/dev/res.pkl","wb"),4)
E
time executed/feng-2021/.venv/bin/python $TMPDIR/dev/one.py one
```

```
s 32.94364333152771 GB 1.435736 dice GM WM EPI (0.7160459876159893, 0.799910140066559, 0.9443536382475701) {8: 71.03982751102282, 9: 91.7793013227385, 10: 108.15305974126653} 91.7793013227385 (5, 2, 68870) (6, 2, 68870)
rs 0.012877492 0.7593582111224045
rs80 0.0024258578 0.7593582111224045
rs6 0.008814766 0.7593582111224045
corr 40 vs 80 0.9603094594674736

real	0m39.141s
user	0m33.641s
sys	0m1.178s
```

**Agent calls Bash**

```bash
time executed/feng-2021/.venv/bin/python $TMPDIR/dev/one.py all; ls -la $TMPDIR/dev/res.pkl; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/d.py <<'E'
import sys,os,time
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/feng-2021')
import numpy as np, ds003764 as ds, behaviour as bh, math, pandas as pd
from scipy import stats
s=ds.Snapshot(); tr=ds.events(s); so=ds.sounds(s); g=tr.groupby("sub").group.first().values
T=lambda c: tr.groupby(["sub","block"])[c].mean().unstack().values
A=T("acc"); print("numeric",bh.lme(A,g,numeric=True)); print("factor",bh.lme(A,g))
f=s.excel("derivatives/bound_modeling/4cat_fitsummary.xlsx").sort_values(["Sub","Block"]).reset_index(drop=True)
t=time.time(); D=[]
for _,r in f[f.ModelNum=="Grid/SPC"].iterrows():
    k=f"sub-{r.Sub:02d}"; e=tr[(tr["sub"]==k)&(tr.block==r.Block)&(tr.resp>0)]; q=so[g[r.Sub-1]]; x,y,re=q.x[e.item].values,q.y[e.item].values,e.resp.values.astype(np.int64); n=len(re)
    row={}
    for u in ("ii","rb"):
        for five in (False,True): v,p,b=bh.mdc(x,y,re,u,1.,five); row[u,five]=b-r.BIC
        v,p,b=bh.mdc(x,y,re,u,bh.STRETCH); row[u,"log"]=b-r.BIC
    D.append(row)
D=pd.DataFrame(D); print(len(D),time.time()-t); print(D.describe().round(2).to_string())
E
time executed/feng-2021/.venv/bin/python $TMPDIR/dev/d.py
```

```
all 607.9089984893799

real	10m15.787s
user	37m34.211s
sys	1m6.939s
-rw-r--r-- 1 runner runner 1199274132 Dec 31 21:28 /tmp/claude-1001/dev/res.pkl
Thu Dec 31 21:28:26 UTC 2026
```

```
numeric {'group': (np.float64(1.4341772701276794), np.float64(0.2318806739239678)), 'block': (np.float64(99.94336049430642), np.float64(6.656248533348068e-21)), 'inter': (np.float64(1.3588243445070878), np.float64(0.24452173244118983))}
factor {'group': (np.float64(1.434177355554984), np.float64(0.231898962193785)), 'block': (np.float64(26.638784196544), np.float64(8.430830081558107e-23)), 'inter': (np.float64(0.7161852274018179), np.float64(0.6116277535355797))}
39 60.21723771095276
       (ii, False)  (ii, True)  (ii, log)  (rb, False)  (rb, True)  (rb, log)
count        39.00       39.00      39.00        39.00       39.00      39.00
mean          1.91        6.52       2.20         5.28        6.09       9.87
std           6.44        8.13       6.98         5.81        6.20       8.78
min         -15.40      -14.87     -17.24        -7.45       -8.68      -7.64
25%          -0.64        2.95      -0.50         1.20        2.92       3.17
50%           3.04        6.03       3.70         5.42        6.15       8.84
75%           5.88       12.06       7.10         9.45        9.63      14.65
max          14.04       23.51      18.19        18.62       23.42      28.42

real	1m3.824s
user	1m2.083s
sys	0m0.184s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch2.py <<'E'
import json,re
p='entries/feng-2021/groupstats.py'; s=open(p).read()
a='''    def table(s, clusters, n=6):
        for c in clusters[:n]: print(f"      {c['k']:5d} voxels, cluster p {c['p']:.4f}, peak {c['stat']:.2f} at {s.mm(c)} {s.name(c)}")'''
assert a in s
s=s.replace(a,'''    def table(s, clusters, n=6, key=None):
        for c in clusters[:n]: h = s.hits([c], key) if key else {}; print(f"      {c['k']:5d} voxels, cluster p {c['p']:.4f}, peak {c['stat']:.2f} at {s.mm(c)} {s.name(c)}"+("; overlap "+" ".join(f"{a}({b})" for a, b in h.items()) if h else ""))''')
open(p,'w').write(s)
P='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(P)); C=nb['cells']
src=lambda c:"".join(c['source'])
def put(c,t): c['source']=t.splitlines(True)
def rep(i,*prs):
    t=src(C[i])
    for a,b in prs: assert t.count(a)==1,(i,t.count(a),a[:90]); t=t.replace(a,b)
    put(C[i],t)
new=[]
def after(i,text,tags=None,md=False,id=None): new.append((i,text,tags or [],md,id))
rep(1,("import io\n","import io, zlib\n"))
rep(5,('print("  mean over participants of the voxels per sphere: %.1f" % np.mean([r["sphere"] for r in res]))','RS80, RS6 = (np.stack([r.pop(k) for r in res]) for k in ("rs80", "rs6"))\nprint("  mean over participants of the voxels per sphere: %.1f" % np.mean([r["sphere"] for r in res]), "; by squared radius in voxels:", {q: round(float(np.mean([r["radii"][q] for r in res])), 1) for q in (8, 9, 10)})'))
after(5,'''# Registration: overlap with the template, and overlays for six participants
DI = np.array([r["dice"] for r in res])
for j, n in enumerate(("gray matter of the T1, from intensity alone", "white matter of the T1, from intensity alone", "brain mask of the mean EPI, inside its field of view")): print(f"Dice with the template, {n}: mean {DI[:, j].mean():.2f}, range {DI[:, j].min():.2f} (sub-{DI[:, j].argmin()+1:02d}) to {DI[:, j].max():.2f}")
print("Dice by group, gray matter: II %.3f, RB %.3f; EPI: II %.3f, RB %.3f" % tuple(DI[g == k, j].mean() for j in (0, 2) for k in (0, 1)))
gmt = im.tri(tp["P"][0], im.ap(np.linalg.inv(tp["a"]), im.GX3)).reshape(im.GSH); show = [S[i] for i in (int(DI[:, 0].argmin()), int(DI[:, 2].argmin()), 0, 20, 40, 59)]
fig, ax = plt.subplots(4, 6, figsize=(14, 9.5))
for j, s in enumerate(show):
    e, t = res[S.index(s)]["look"]
    for r, (v, cut) in enumerate(((t, np.s_[:, :, 22]), (e, np.s_[:, :, 22]), (t, np.s_[13, :, :]), (e, np.s_[13, :, :]))): ax[r, j].imshow(v[cut].T, origin="lower", cmap="gray", vmin=0, vmax=np.percentile(v[v > 0], 99)); ax[r, j].contour(gmt[cut].T, [.5], colors="#D55E00", linewidths=.6); ax[r, j].set(xticks=[], yticks=[], title=f"{s} {'T1' if r in (0, 2) else 'EPI'}" if r < 2 else "")
fig.tight_layout(); plt.show(); print("rows: T1 and mean EPI, axial at z = 16 mm, then sagittal at x = 39 mm; the line is the template's gray matter at 0.5; the first two columns are the participants with the lowest Dice of gray matter and of EPI")''',['sanity'],id='registration')
rep(22,('''    for sl in (False, True): o = bh.lme(Y, g, sl); print(f"  {name:<34s} {'intercept+slope' if sl else 'intercept':<16s}", "; ".join(f"{k} F({1 if k=='group' else 5},348) = {F:.3f}, p = {p:.3g}" for k, (F, p) in o.items()))''','''    for sl, num in ((False, False), (True, False), (False, True)): o = bh.lme(Y, g, sl, numeric=num); print(f"  {name:<34s} {'numeric block' if num else 'intercept+slope' if sl else 'intercept':<16s}", "; ".join(f"{k} F({1 if k=='group' or num else 5},{356 if num else 348}) = {F:.3f}, p = {p:.3g}" for k, (F, p) in o.items()))'''),
 ('"""The mixed model under both random-effects readings (O2)."""','"""The mixed model under both random-effects readings (O2), and with the block as a centred number (a variant)."""'))
# strategies
after(52,'''# The deposited table gives the BIC of each block's winning model. The same model fitted here, against that BIC
t0 = time.time(); FN, own = F["normalized"], lambda i: "rb" if g[i] else "ii"
def extra(i, e): a = (sounds[g[i]].x[e.item].values, sounds[g[i]].y[e.item].values, e.resp.values.astype(np.int64)); return bh.mdc(*a, "ii" if g[i] else "rb"), bh.mdc(*a, own(i), five=True)
X5 = Parallel(4)(delayed(extra)(i, e) for i, _, e in blocks); n_ = np.array([len(e) for *_, e in blocks]); print("answered trials equal the table's nTrials:", bool((n_ == fit.nTrials.values).all()))
SAME = {"Optimal, II": lambda f: f["LCopt"], "Optimal, RB": lambda f: f["CCopt"], "Suboptimal Length-Orientation 1": lambda f: f["CC"], "Three Criteria Length 32": lambda f: f["UCt1234"], "Three Criteria Length 34": lambda f: f["UCt2134"], "H Length": lambda f: f["CC*t"], "H Orientation": lambda f: f["CC*s"], "GLC": lambda f: f["LC"], "Grid/SPC": lambda f: f["MDC"]}
won = np.array([m if m != "Optimal" else "Optimal, "+("II" if t[0] == "I" else "RB") for m, t in zip(fit.ModelNum, fit.ModelType)]); q3 = lambda d: f"{np.median(d):+6.2f} [{np.quantile(d, .25):+.2f}, {np.quantile(d, .75):+.2f}]"
print("BIC here minus the deposited BIC, median [quartiles], for the model that won in the deposited table")
for m, f in SAME.items(): k = np.flatnonzero(won == m); print(f"  {m:<32s} {len(k):3d} blocks: "+"; ".join(f"{sp} space {q3([f(F[sp][i])[2]-fit.BIC.values[i] for i in k])}" for sp in F))
k = np.flatnonzero(won == "Three Criteria Length 32"); print("  the other order, for Three Criteria Length 32: 2134", q3([FN[i]["UCt2134"][2]-fit.BIC.values[i] for i in k]), "; for Length 34: 1234", q3([FN[i]["UCt1234"][2]-fit.BIC.values[i] for i in np.flatnonzero(won == "Three Criteria Length 34")]))
k = np.flatnonzero(won == "Grid/SPC"); print("  Grid/SPC, variants of the minimum distance model: penalty for five parameters", q3([FN[i]["MDC"][2]-math.log(n_[i])-fit.BIC.values[i] for i in k]), "; unit placed by the other structure", q3([X5[i][0][2]-fit.BIC.values[i] for i in k]), "; five free parameters", q3([X5[i][1][2]-fit.BIC.values[i] for i in k]))
swap = lambda i, m: {**FN[i], "MDC": m}
VARIANTS = {"MDC unit of the II structure, all learners": [swap(i, X5[i][0]) if g[blocks[i][0]] else FN[i] for i in range(360)], "MDC unit of the RB structure, all learners": [FN[i] if g[blocks[i][0]] else swap(i, X5[i][0]) for i in range(360)],
  "MDC with five free parameters": [swap(i, X5[i][1]) for i in range(360)], "models of the deposited table, five-parameter MDC": [{a: b for a, b in swap(i, X5[i][1]).items() if not a.startswith("UCs")} for i in range(360)]}
VS = {n: np.array([bh.strategy(f)[0] for f in v]) for n, v in VARIANTS.items()}; print("agreement of the winning class with the deposited fits:", {n: f"{np.mean(v == dep):.0%}" for n, v in VS.items()})
for k in (0, 1): print(f"{GN[k]} learners, winning model here (columns) against the deposited one (rows), normalized space"); print(pd.crosstab(won[who == k], np.array([bh.strategy(f)[1] for f in FN])[who == k], rownames=[""], colnames=[""]).to_string())
print(f"{(time.time()-t0)/60:.1f} min")''',id='strategy-check')
rep(1,("import os\n","import math, os\n"))
rep(52,('''{**STRAT, "dep": dep}.items():\n        n = count''','''{**STRAT, **VS, "dep": dep}.items():\n        n = count'''),
 ("'the deposited fits (reference)' if key == 'dep' else label(*key):<42s}","'the deposited fits (reference)' if key == 'dep' else key if key in VS else label(*key):<51s}"))
rep(60,('{**STRAT, "dep": dep}','{**STRAT, **VS, "dep": dep}'),("'the deposited fits (reference)' if key == 'dep' else label(*key):<42s}","'the deposited fits (reference)' if key == 'dep' else key if key in VS else label(*key):<51s}"))
# outliers
after(64,'''IZ = np.array([(abs(r["gl"]-r["gl"].mean(1, keepdims=True))/r["gl"].std(1, ddof=1, keepdims=True) > 3) for r in res]); MV = np.array([r["comp"]["scan"] > 1 for r in res]); DG = np.array([np.diff(r["gl"], axis=1, prepend=r["gl"][:, :1]) for r in res]); DZ = abs(DG-DG.mean(2, keepdims=True))/DG.std(2, ddof=1, keepdims=True) > 3
per = lambda a: a.sum((1, 2))
for n, a in (("intensity only", IZ & ~MV), ("movement only", MV & ~IZ), ("both", IZ & MV), ("either", IZ | MV)): c = per(a); print(f"{n}: {c.sum()} of {a.size} scans ({100*a.mean():.2f}%), II {100*a[g==0].mean():.2f}%, RB {100*a[g==1].mean():.2f}%; participants with none {(c == 0).sum()}; per participant, sub-01 to sub-60: {' '.join(map(str, c))}")
print("not a reading of the text, change of intensity from scan to scan above 3 SD, or movement:", ", ".join(f"{n} {100*(DZ | MV)[k].mean():.2f}%" for n, k in (("all", g >= 0), ("II", g == 0), ("RB", g == 1))))
print("movement threshold that would give the paper's 1.75%% overall with intensity within a run: %.2f mm" % min(np.arange(.2, 1.01, .01), key=lambda t: abs(100*np.mean([(IZ[i] | (r["comp"]["scan"] > t)).mean() for i, r in enumerate(res)])-1.75)))''',['claim:outlier-scans'],id='outlier-counts')
# permutation helper
t=src(C[67]); put(C[67],t+'''
def perm(claim, Y, M, what, fit, w=None, subject=True, p=.005, who=g, deposited=None):
    """Cluster extent for FWER 0.05 from 500 null datasets per seed (groupstats.permuted), the claim's seed first."""
    seed = zlib.crc32(f"feng-2021/{claim}".encode()); o = Parallel(4)(delayed(gs.permuted)(Y, who, M, what, p, seed+1000*j, 500, w, subject) for j in range(5)); k = [int(np.sort(a)[475])+1 for a in o]
    r = fit.kcrit("T" if what in ("pattern", "slope") else "F", 1, p); print(f"  permutation: extent for FWER 0.05 {k[0]} voxels (five seeds {min(k)} to {max(k)}), random-field theory {r}; null datasets with a cluster that random-field theory passes {np.mean(o[0] >= r):.1%} (five seeds {min(np.mean(a >= r) for a in o):.1%} to {max(np.mean(a >= r) for a in o):.1%})"+(f"; that reaches the deposited extent of {deposited} voxels {np.mean(o[0] >= deposited):.0%}" if deposited else "")); return k[0], o[0]''')
# fig3b weights
after(81,'''def weights(A, what, W, D, M, key, p=.005):
    """The 1-df contrast under other weights, and the weights whose F follows the deposited map best (a description, not a test)."""
    d = D[M] > 0; dv = D[M][d]; a = A.M.mean(0) if what == "block" else (A.M[0]-A.M[1])/2; con = lambda w: A.line(what, w)[0]; fit_ = lambda w: np.corrcoef(con(w)[d], dv)[0, 1]
    for n, w in W.items(): f = con(w); atlas.line(f"{n} {np.round(np.asarray(w)-np.mean(w), 2)}"[:70], A.clusters(f, "F", 1, p), key); print(f"      mean F inside the deposited clusters {f[d].mean():.2f}, elsewhere {f[~d].mean():.2f}; correlation with the deposited F over its {d.sum()} voxels in the mask {fit_(w):.2f}")
    from scipy.optimize import minimize
    b = min((minimize(lambda w: -fit_(w), w, method="Nelder-Mead", options=dict(maxiter=600)) for w in list(W.values())[:4]), key=lambda r: r.fun); w = b.x-b.x.mean(); w /= np.abs(w).max(); w *= np.sign(w[-1]); l = np.arange(len(w))-(len(w)-1)/2
    print(f"  weights that follow the deposited F best: {w.round(2)}, correlation {-b.fun:.2f}; cosine with a line {w@l/np.sqrt(w@w*(l@l)):.2f}")
X, M = grp.maps(feedback["regressor for no response"]); X = np.where(np.isfinite(X), X, np.nanmean(X, 1, keepdims=True)); A = gs.Factorial(X, g, M); Q = np.linalg.qr(np.vander(lin6, 6, increasing=True))[0]
W6 = {"line": lin6, "learning curve (mean accuracy)": table("acc").mean(0), "blocks 4-6 minus 1-3": np.array([-1, -1, -1, 1, 1, 1.]), "block 6 minus 1": np.array([-1, 0, 0, 0, 0, 1.]), "block 1 against the rest": np.array([-5, 1, 1, 1, 1, 1.]), "quadratic": Q[:, 2], "cubic": Q[:, 3], "quartic": Q[:, 4], "quintic": Q[:, 5]}
weights(A, "inter", W6, D, M, "fig3b"); atlas.table(A.clusters(A.line("inter", lin6)[0], "F", 1, .005), key="fig3b"); k, _ = perm("fig3b-feedback-group-by-block", X, M, "inter", A, lin6, deposited=70); atlas.line(f"linear F(1) at the permutation extent {k}", A.clusters(A.line("inter", lin6)[0], "F", 1, .005, extent=k), "fig3b")''',['claim:fig3b-feedback-group-by-block'],id='fig3b-weights')
# ROI
rep(84,('for model in ("mixed model", "cells only"):','for model in ("mixed model", "cells only", "mixed, numeric block"):'),
 ('A = {k: bh.lme(v, g) if model == "mixed model" else gs.roi_anova(v, g, False) for k, v in V.items()}','A = {k: gs.roi_anova(v, g, False) if model == "cells only" else bh.lme(v, g, numeric="numeric" in model) for k, v in V.items()}'))
t=src(C[84]); put(C[84],t+'''
print("Which model has the paper's 348 residual degrees of freedom? Both, tried on the behaviour, where its F values are printed")
for n, Y in (("accuracy (paper: block 26.64, group 1.43, interaction 0.716)", table("acc")), ("RT with no response as 0 (paper: block 3.41, group 4.58)", table("rt"))):
    for m, o in (("mixed model", bh.lme(Y, g)), ("cells only", gs.roi_anova(Y, g, False))): print(f"  {n}, {m}:", "; ".join(f"{a} F = {o[b][0]:.3f}" for a, b in (("block", "block"), ("group", "group"), ("interaction", "inter"))))''')
rep(95,('ax[0].set_ylabel("feedback, % signal")','ax[0].set_ylabel("feedback estimate (a.u.)")'))
t=src(C[95]); put(C[95],t+'''
pk = im.reg([25.]).max(); print(f"units: a single event's regressor peaks at {pk:.4f}, so an estimate of 1 is a response of {pk:.3f}% of the run's mean signal, and percent signal change is the estimate divided by {1/pk:.0f}")''')
# sound
rep(100,("atlas.table(c, 8)","atlas.table(c, 8, key)"))
t=src(C[108]); put(C[108],t+'''
X, M = grp.maps(sound)
for sf in (True, False):
    A = gs.Factorial(X, g, M, sf); print("group labels permuted,", "subject factor" if sf else "no subject factor"); k, _ = perm("sound-activation-no-group-difference", X, M, "group", A, subject=sf); c = A.clusters(A.group()[0], "F", 1, .005, extent=k); atlas.line(f"group effect at the permutation extent {k}", c)''')
# RSA
rep(111,('''        X, M = grp.maps(RS[:, :, i], m); FA[m, n] = (X, M, {sf: gs.Factorial(X, g, M, sf) for sf in (True, False)})''','''        for Z, tag in ((RS, ""), (RS80, ", 80 trials"), (RS6, ", single blocks")):
            if m == "complete" or not tag: X, M = grp.maps(Z[:, :, i], m); FA[m, n+tag] = (X, M, {sf: gs.Factorial(X, g, M, sf) for sf in (True, False)})
FA = {k: FA[k] for k in sorted(FA, key=lambda k: "," in k[1])}; wk = lambda A: w5 if A.K == 5 else lin6'''),
 ('("F(4)", A.omni(what), 4)','(f"F({A.K-1})", A.omni(what), A.K-1)'),('("linear F(1)", A.line(what, w5)[0], 1)','("linear F(1)", A.line(what, wk(A))[0], 1)'),
 ('else A.line(what, w5)[0]; c =','else A.line(what, wk(A))[0]; c ='),('atlas.table(c)','atlas.table(c, key=key)'))
main='X, M, two = FA["complete", "log"]; A = two[True]; '
t=src(C[113]); put(C[113],t+'\n'+main+'''D = deposited["main_effect_of_block"][0]
weights(A, "block", {"line": w5, "learning curve, II": np.array([-.07, 0, .02, .02, .03]), "learning curve, RB": np.array([-.07, -.02, .01, .03, .05]), "windows 1-2 against 4-5": np.array([-1, -1, 0, 1, 1.]), "last minus first": np.array([-1, 0, 0, 0, 1.]), "first against the rest": np.array([-4, 1, 1, 1, 1.]), "inverted U": np.array([-.8, .2, 1.2, .2, -.8])}, D, M, "block")
k, _ = perm("fig4a-rsa-main-effect-block", X, M, "block", A, w5, deposited=60); atlas.line(f"linear F(1) at the permutation extent {k}", A.clusters(A.line("block", w5)[0], "F", 1, .005, extent=k), "block")''')
rep(116,('''    for p in P2: print(f"variant, two-sample t-test on participants' means, {n} RDM, p {p}: clusters", [(q["k"], round(q["p"], 3), atlas.name(q)) for q in O.clusters(O.stat, "T", 0, p)])''','''    for p in P2: c = O.clusters(O.stat, "T", 0, p); atlas.line(f"variant, two-sample t-test, {n} RDM, p {p}", c, "group"); atlas.table(c)'''))
t=src(C[116]); put(C[116],t+'\n'+main+'''print("group labels permuted, F(1) with a subject factor"); k, o = perm("fig4a-rsa-main-effect-group", X, M, "group", A, deposited=60); c = A.clusters(A.group()[0], "F", 1, .005, extent=k); atlas.line(f"F(1) at the permutation extent {k}", c, "group", gs.volume(A.group()[1], M)); top = A.clusters(A.group()[0], "F", 1, .005, extent=1)[0]["k"]; print(f"  largest cluster {top} voxels: {np.mean(o >= top):.3f} of the null datasets have one as large")''')
t=src(C[119]); put(C[119],t+'''
weights(A, "inter", {"line": w5, "learning curve, II": np.array([-.07, 0, .02, .02, .03]), "learning curve, RB": np.array([-.07, -.02, .01, .03, .05]), "windows 1-2 against 4-5": np.array([-1, -1, 0, 1, 1.]), "last minus first": np.array([-1, 0, 0, 0, 1.]), "first against the rest": np.array([-4, 1, 1, 1, 1.]), "inverted U": np.array([-.8, .2, 1.2, .2, -.8])}, D, M, "inter")
k, _ = perm("fig4a-rsa-interaction", X, M, "inter", A, w5, deposited=80); atlas.line(f"linear F(1) at the permutation extent {k}", A.clusters(L, "F", 1, .005, extent=k), "inter")''')
rep(121,('for src in ("dep", "sph") for n in RDMS]','for src in ("dep", "sph", "aal") for n in RDMS]'),('"sph": "9 mm spheres"}','"sph": "9 mm spheres", "aal": "whole AAL2 regions"}'),
 ('int(np.isfinite(FIT[\'b, one RDM per region\', src, r, \'log\']).all(1).sum())}")','int(np.isfinite(FIT[\'b, one RDM per region\', src, r, \'log\']).all(1).sum())}; share of its voxels in the complete mask {np.mean(FA["complete", "log"][1][m]):.2f}")'))
rep(126,('''for m in MASKS:
    for i, n in enumerate(RDMS):
        X, M = grp.maps(RS[:, :, i], m); O = gs.OneSample(np.tensordot(X, w5/10, (1, 0)), M, g)''','''for (m, n), (X, M, _) in FA.items():
        if X.shape[1] == 6: continue   # the slope is over the block pairs
        O = gs.OneSample(np.tensordot(X, w5/10, (1, 0)), M, g)'''),('if m == "complete": atlas.table(c)','if m == "complete" and "," not in n: atlas.table(c, key="slope")'))
t=src(C[126]); put(C[126],t+'''
X, M, _ = FA["complete", "log"]; O = gs.OneSample(np.tensordot(X, w5/10, (1, 0)), M, g); k, _ = perm("rsa-slope-ii-faster", X, M, "slope", O, w5); atlas.line(f"at the permutation extent {k}", O.clusters(O.stat, "T", 0, .005, extent=k), "slope")''')
rep(128,("dep: deposited clusters, sph: 9 mm spheres.","dep: deposited clusters, sph: 9 mm spheres, aal: whole AAL2 regions."))
rep(139,('for (m, n), (X, M, _) in FA.items() for k in (0, 1) for sf in (False, True)}','for (m, n), (X, M, _) in FA.items() if X.shape[1] == 5 for k in (0, 1) for sf in (False, True)}'),
 ('    for m, n in FA:\n','    for m, n in [q for q in FA if FA[q][0].shape[1] == 5]:\n'),('atlas.table(c)\n','atlas.table(c, key=key)\n'))
t=src(C[139]); put(C[139],t+'''
def pattern_perm(claim, k, w, key, deposited=None):
    X, M, _ = FA["complete", "log"]; A = ONE["complete", "log", k, False]; e, _ = perm(claim, X[g == k], M, "pattern", A, w, who=np.zeros(30, int), deposited=deposited); atlas.line(f"log RDM, complete, one group, permutation extent {e}", A.clusters(A.t(w), "T", 0, .005, extent=e), key)''')
after(139,'''# Do failures come from coverage or from weak effects? Each deposited cluster and each printed peak in this entry's maps
AX = {m: FA[m, "log"][2][True] for m in MASKS}; OX = {(m, k): ONE[m, "log", k, False] for m in MASKS for k in (0, 1)}; MK = {m: FA[m, "log"][1] for m in MASKS}
MAPS = {"Fig. 4A_stRSA_main_effect_of_block": ("F", lambda m: AX[m].line("block", w5)[0]), "Fig. 4A_stRSA_main_effect_of_group": ("F", lambda m: AX[m].group()[0]), "Fig. 4A_stRSA_group_by_block_interaction": ("F", lambda m: AX[m].line("inter", w5)[0]),
  "Fig. 5A_stRSA_II_increasing_effect": ("t", lambda m: OX[m, 0].t(II_UP)), "Fig. 6A_stRSA_RB_decreasing_effect": ("t", lambda m: OX[m, 1].t(-RB_UP)), "Fig. 6B_stRSA_RB_Inverted-U_v1": ("t", lambda m: OX[m, 1].t(HUMP["v1"])), "Fig. 6C_stRSA_RB_increasing_effect": ("t", lambda m: OX[m, 1].t(RB_UP))}
for f, (kind, fn) in MAPS.items():
    D, _, _ = snap.brain_map(f); lab, n = ndi.label(D > 0, gs.G18); V = {m: gs.volume(fn(m), MK[m]) for m in MASKS}; u = stats.f.isf(.005, 1, 232) if kind == "F" else stats.t.isf(.005, 145)
    print(f"{f}: {(D > 0).sum()} voxels, {np.mean(MK['complete'][D > 0]):.0%} in the complete mask, {np.mean(MK['54+'][D > 0]):.0%} in the 54+ mask; here above p 0.005 in {np.mean(V['complete'][(D > 0) & MK['complete']] > u):.0%} of those covered; correlation of the two maps inside it {np.corrcoef(D[(D > 0) & MK['complete']], V['complete'][(D > 0) & MK['complete']])[0, 1]:.2f}")
    for i in np.argsort(-np.bincount(lab.ravel())[1:])[:8]+1:
        r = lab == i; pk = np.unravel_index(np.argmax(np.where(r, D, 0)), D.shape); q = r & MK["complete"]; print(f"    {r.sum():5d} voxels, peak {kind} {D[pk]:.2f} at {xyz[pk].astype(int)} {atlas.names[int(atlas.vol[tuple(atlas.near[(slice(None), *pk)])])]:<20s} covered {q.sum()/r.sum():.0%} (54+ {(r & MK['54+']).sum()/r.sum():.0%}); here mean {kind} {V['complete'][q].mean() if q.any() else np.nan:.2f}, largest {V['complete'][q].max() if q.any() else np.nan:.2f}")
print("printed peaks of Table 1 and of the interaction: statistic here at the peak and the largest within 9 mm")
for key, (kind, fn) in {"fig5a": MAPS["Fig. 5A_stRSA_II_increasing_effect"], "fig6a": MAPS["Fig. 6A_stRSA_RB_decreasing_effect"], "fig6b": MAPS["Fig. 6B_stRSA_RB_Inverted-U_v1"], "fig6c": MAPS["Fig. 6C_stRSA_RB_increasing_effect"], "inter": MAPS["Fig. 4A_stRSA_group_by_block_interaction"]}.items():
    V = {m: gs.volume(np.asarray(fn(m)), MK[m]) for m in MASKS}
    for n, p in (gs.PEAK[key] if key in gs.PEAK else im.PEAKS).items():
        q = tuple(np.round(im.ap(np.linalg.inv(im.GA), np.array([p], float))[0]).astype(int)); near = ((xyz-p)**2).sum(-1) <= 81.1; o = []
        for m in MASKS: o.append(f"{m} mask: {f'{V[m][q]:.2f}' if MK[m][q] else 'outside'}, within 9 mm {V[m][near & MK[m]].max() if (near & MK[m]).any() else np.nan:.2f} ({(near & MK[m]).sum()} of {near.sum()} voxels covered)")
        print(f"  {key} {n:<12s} {kind} "+"; ".join(o))''',['sanity'],id='coverage')
for i,cl,k,w,key,dep in ((141,"fig5a-ii-increasing",0,"II_UP",'"fig5a"',80),(147,"fig6a-rb-decreasing",1,"-RB_UP",'"fig6a"',60),(150,"fig6b-rb-inverted-u",1,'HUMP["v1"]','"fig6b"',60)):
    put(C[i],src(C[i])+f'\npattern_perm("{cl}", {k}, {w}, {key}, {dep})')
put(C[144],src(C[144])+'\nfor nm, w in (("decreasing", -II_UP), ("inverted-U v1", HUMP["v1"])): print(nm); pattern_perm("fig5a-ii-no-other-pattern", 0, w, None)')
rep(153,('pattern(1, RB_UP, "fig6c")\n','pattern(1, RB_UP, "fig6c")\npattern_perm("fig6c-rb-increasing", 1, RB_UP, "fig6c", 60)\n'))
ids=[c.get('id') for c in C]
for i,text,tags,md,id in sorted(new,key=lambda t:-t[0]):
    c=dict(cell_type="markdown" if md else "code",id=id,metadata=dict(tags=tags) if tags else {},source=text.splitlines(True))
    if not md: c.update(execution_count=None,outputs=[])
    C.insert(i+1,c)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
print(len(C), ids[:3])
E
cp entries/feng-2021/reproduce_feng_2021.ipynb $TMPDIR/dev/orig.ipynb; cp entries/feng-2021/groupstats.py $TMPDIR/dev/gs_pre2.py; python3 $TMPDIR/dev/patch2.py
cat > $TMPDIR/dev/run.py <<'E'
# exec notebook code cells with cached imaging; argv: comma list of ids/tags substrings to run besides the setup, or a range
import sys,os,json,pickle,time,io,contextlib
os.environ["MPLBACKEND"]="agg"
sys.path.insert(0,'entries/feng-2021')
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb')); want=sys.argv[1].split(",")
ns={"__name__":"__main__"}
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s="".join(c['source']); key=f"{i} {c.get('id')} {' '.join(c['metadata'].get('tags',[]))}"
    hit=any(w in key for w in want); setup=(not c['metadata'].get('tags') or i==5) and c.get('id') not in ('registration','strategy-check') and "F = {" not in s and "FIT = {}" not in s
    if "FA = {}" in s and "norsa" in want: continue
    if "ONE = {" in s and ("norsa" in want or "nopat" in want): continue
    if "def brsa" in s and not hit: continue
    if not (hit or setup): continue
    t=time.time()
    if i==5:
        import imaging as im; R=pickle.load(open(os.environ["TMPDIR"]+"/dev/res.pkl","rb")); im.all_subjects=lambda *a,**k:R
    if hit or i==1: print(f"#### {key}",flush=True); exec(s,ns); print(f"   ({time.time()-t:.0f} s)",flush=True)
    else:
        with contextlib.redirect_stdout(io.StringIO()): exec(s,ns)
E
PY=executed/feng-2021/.venv/bin/python; time $PY $TMPDIR/dev/run.py norsa,registration,claim:outlier,"claim:fig3c-roi-main","claim:fig3c-dir" 2>&1 | cut -c1-900
```

```
161 ['c000', 'c001', 'c002']
#### 1 c001 
ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 2 s
   (3 s)
#### 6 registration sanity
Dice with the template, gray matter of the T1, from intensity alone: mean 0.72, range 0.68 (sub-55) to 0.76
Dice with the template, white matter of the T1, from intensity alone: mean 0.80, range 0.78 (sub-40) to 0.81
Dice with the template, brain mask of the mean EPI, inside its field of view: mean 0.93, range 0.90 (sub-23) to 0.95
Dice by group, gray matter: II 0.720, RB 0.722; EPI: II 0.937, RB 0.931
rows: T1 and mean EPI, axial at z = 16 mm, then sagittal at x = 39 mm; the line is the template's gray matter at 0.5; the first two columns are the participants with the lowest Dice of gray matter and of EPI
   (0 s)
#### 66 c064 claim:outlier-scans
movement scan to scan, intensity within run: all 0.91 (SD 0.56), II 0.92, RB 0.89 %; t(58) = 0.19, p = 0.85; range 0.00 to 2.76
movement scan to scan, intensity within all runs: all 0.41 (SD 0.48), II 0.36, RB 0.45 %; t(58) = -0.70, p = 0.49; range 0.00 to 2.41
movement from the first scan, intensity within run: all 12.61 (SD 13.77), II 12.19, RB 13.03 %; t(58) = -0.24, p = 0.81; range 0.23 to 49.20
movement from the first scan, intensity within all runs: all 12.16 (SD 13.77), II 11.72, RB 12.61 %; t(58) = -0.25, p = 0.81; range 0.00 to 49.08
   (0 s)
#### 67 outlier-counts claim:outlier-scans
intensity only: 420 of 52200 scans (0.80%), II 0.82%, RB 0.79%; participants with none 1; per participant, sub-01 to sub-60: 12 3 7 4 5 13 7 8 3 3 4 10 7 8 9 7 4 7 1 5 7 3 9 6 4 6 18 13 0 3 7 8 7 7 7 2 13 5 5 3 9 7 7 3 8 15 8 5 18 11 6 6 11 4 12 8 2 7 7 6
movement only: 43 of 52200 scans (0.08%), II 0.08%, RB 0.08%; participants with none 50; per participant, sub-01 to sub-60: 0 17 0 0 0 0 0 0 0 3 0 1 0 6 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3 4 1 0 4 0 0 0 0 3 0 0 0 0 0
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/"F = {" not in s/"fits(1.)" not in s/' $TMPDIR/dev/run.py; PY=executed/feng-2021/.venv/bin/python; time $PY $TMPDIR/dev/run.py norsa,claim:fig3b,claim:fig3c-roi-main,claim:fig3c-roi-no,c081 > $TMPDIR/dev/o1.txt 2>&1; grep -v "no subject\|clusters  0" $TMPDIR/dev/o1.txt | cut -c1-700 | tail -75
```

**Agent calls Bash**

```bash
sed 's/^        import imaging as im; R=.*$/        continue/' $TMPDIR/dev/run.py > $TMPDIR/dev/run2.py; cat > $TMPDIR/dev/s.py <<'E'
import sys,os,json,time
os.environ["MPLBACKEND"]="agg"; sys.path.insert(0,'entries/feng-2021')
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb')); ns={}
for i,c in enumerate(nb['cells']):
    s="".join(c['source']); k=str(c.get('id'))+" ".join(c['metadata'].get('tags',[]))
    if c['cell_type']=='code' and (i==1 or "fits(1.)" in s or "strategy" in k or "strategies" in k): exec(s,ns)
E
time executed/feng-2021/.venv/bin/python $TMPDIR/dev/s.py 2>&1 | cut -c1-400
```

```
real	1m21.210s
user	1m38.808s
sys	0m35.963s
feedback, regressor for no response, 54+ mask
  subject factor, F(5), p 0.005                clusters  5, voxels [301, 244, 169, 87, 83]; 4/9 L.PreCG(207) R.MFG(6) L.IPL(77) occipital(77)
  subject factor, linear F(1), p 0.005         clusters  7, voxels [1329, 806, 247, 238, 198]; 9/9 L.PreCG(353) R.MFG(185) L.IPL(224) R.IPL(13) mSFG/ACC(233) occipital(242) L.putamen(33) R.putamen(24) caudate(81)
  subject factor, F(5), p 0.001                clusters  4, voxels [177, 53, 48, 38]; 3/9 L.PreCG(124) L.IPL(26) occipital(45)
  subject factor, linear F(1), p 0.001         clusters 10, voxels [315, 303, 105, 103, 89]; 7/9 L.PreCG(244) R.MFG(62) L.IPL(87) R.IPL(1) mSFG/ACC(55) occipital(139) L.putamen(2)
  mean linear interaction F inside the deposited clusters 7.66, elsewhere 2.62
feedback, no response unmodelled, complete mask
  subject factor, F(5), p 0.005                clusters  3, voxels [218, 190, 152]; 3/9 L.PreCG(122) R.MFG(25) L.IPL(98)
  subject factor, linear F(1), p 0.005         clusters  6, voxels [1273, 391, 297, 168, 129]; 8/9 L.PreCG(256) R.MFG(112) L.IPL(251) mSFG/ACC(282) occipital(63) L.putamen(18) R.putamen(13) caudate(69)
  subject factor, F(5), p 0.001                clusters  4, voxels [126, 38, 37, 37]; 4/9 L.PreCG(74) R.MFG(4) L.IPL(28) occipital(22)
  subject factor, linear F(1), p 0.001         clusters  8, voxels [357, 218, 140, 135, 126]; 8/9 L.PreCG(176) R.MFG(44) L.IPL(157) mSFG/ACC(132) occipital(42) L.putamen(2) R.putamen(4) caudate(46)
  mean linear interaction F inside the deposited clusters 8.47, elsewhere 2.87
correct-incorrect, regressor for no response, complete mask
  mean linear interaction F inside the deposited clusters 1.15, elsewhere 0.93
correct-incorrect, regressor for no response, 54+ mask
  mean linear interaction F inside the deposited clusters 1.19, elsewhere 0.95
correct-incorrect, no response unmodelled, complete mask
[... 58 more lines not kept]
```

```
ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 2 s
360 learner-by-block fits in each space, 21 to 40 answered trials each; 1.5 min
models and parameter counts in the deposited fit table: {'GLC': 5, 'Grid/SPC': 5, 'H Length': 4, 'H Orientation': 4, 'Optimal': 1, 'Suboptimal Length-Orientation 1': 3, 'Three Criteria Length 32': 4, 'Three Criteria Length 34': 4, 'random respnder': 0, 'random responder biased': 3}
agreement of the winning class with the deposited fits: {'normalized space, all models': '73%', 'normalized space, models of the legend': '72%', 'log space, all models': '69%', 'log space, models of the legend': '70%'}
winning models, normalized space, all models:
col_0  BRF  CC  CC*s  CC*t  CCopt  ERF  LC  LCopt  MDC  UCs34  UCt12  UCt21
row_0                                                                      
II       6   0     3     9      5   30   1     46   39      1     30     10
RB       5   7     0     8     47   39   0     10   42      1     17      4
answered trials equal the table's nTrials: True
BIC here minus the deposited BIC, median [quartiles], for the model that won in the deposited table
  Optimal, II                       59 blocks: normalized space  +0.09 [-0.96, +1.05]; log space  +7.21 [+3.48, +10.76]
  Optimal, RB                       72 blocks: normalized space  +0.26 [-1.42, +1.84]; log space  +2.36 [-0.25, +4.81]
  Suboptimal Length-Orientation 1   11 blocks: normalized space  +0.03 [-0.76, +1.63]; log space  +6.03 [+0.06, +8.14]
  Three Criteria Length 32          37 blocks: normalized space  -1.35 [-4.30, -0.66]; log space  -1.35 [-4.30, -0.66]
  Three Criteria Length 34          22 blocks: normalized space  -0.55 [-1.75, +0.67]; log space  -0.55 [-1.75, +0.67]
  H Length                           7 blocks: normalized space  -1.73 [-2.75, -0.08]; log space  +3.41 [+0.45, +4.72]
  H Orientation                      3 blocks: normalized space  +1.19 [-0.3
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/lc.py <<'E'
import sys,os,itertools,math
sys.path.insert(0,'entries/feng-2021')
import numpy as np, ds003764 as ds, behaviour as bh
s=ds.Snapshot(); tr=ds.events(s); so=ds.sounds(s); g=tr.groupby("sub").group.first().values
f=s.excel("derivatives/bound_modeling/4cat_fitsummary.xlsx").sort_values(["Sub","Block"])
Q=math.pi/4
for _,r in f[f.ModelNum=="GLC"].iterrows():
    k=f"sub-{r.Sub:02d}"; e=tr[(tr["sub"]==k)&(tr.block==r.Block)&(tr.resp>0)]; q=so[g[r.Sub-1]]; x,y,re=q.x[e.item].values,q.y[e.item].values,e.resp.values.astype(np.int64); n=len(re)
    base=bh.fit_block(x,y,re,g[r.Sub-1],1.)["LC"][2]
    S=[[a,b,c,d,t] for a in (.15,.5,Q,1.1,1.45) for b in (.15,.5,Q,1.1,1.45) for c in (-.15,0,.15) for d in (-.15,0,.15) for t in bh.SG]
    more=bh.best(6,S,x,y,re,900)+5*math.log(n)
    # any assignment of responses to the four regions
    perm=min(bh.best(6,[[Q,Q,0,0,t] for t in bh.SG]+[[.3,1.2,0,0,bh.SG[0]],[1.2,.3,0,0,bh.SG[0]]],x,y,np.array([p[v-1] for v in re]),600)+5*math.log(n) for p in itertools.permutations((1,2,3,4)))
    print(r.CatStruct[:4],"deposited",r.BIC,"here %.2f, many starts %.2f, any assignment %.2f, ERF %.2f"%(base,more,perm,2*n*math.log(4)))
E
time executed/feng-2021/.venv/bin/python $TMPDIR/dev/lc.py
```

**Agent calls Bash**

```bash
PY=executed/feng-2021/.venv/bin/python; time $PY $TMPDIR/dev/run.py nopat,claim:fig4a,claim:rsa-slope > $TMPDIR/dev/o2.txt 2>&1; grep -v "no subject\|clusters  0" $TMPDIR/dev/o2.txt | cut -c1-420
```

```
Info deposited 86.03 here 90.16, many starts 90.15, any assignment 85.82, ERF 102.59
Rule deposited 69.24 here 80.54, many starts 79.76, any assignment 80.62, ERF 110.90
Rule deposited 93.91 here 99.67, many starts 99.58, any assignment 99.67, ERF 110.90
Info deposited 104.27 here 104.44, many starts 104.44, any assignment 102.53, ERF 105.36
Info deposited 101.21 here 112.71, many starts 112.14, any assignment 105.91, ERF 108.13
Rule deposited 102.26 here 110.12, many starts 110.12, any assignment 107.41, ERF 110.90
Rule deposited 93.8 here 104.60, many starts 103.11, any assignment 101.01, ERF 108.13
Rule deposited 85.07 here 90.76, many starts 89.80, any assignment 89.95, ERF 110.90

real	1m45.043s
user	1m43.960s
sys	0m0.147s
```

```
real	0m23.013s
user	0m17.086s
sys	0m1.459s
#### 1 c001 
ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 2 s
   (3 s)
#### 117 c113 claim:fig4a-rsa-main-effect-block
  log RDM, complete, subject factor, linear F(1), p 0.005 clusters  1, voxels [543]; 4/9 L.IFG(8) L.MFG(26) L.PreCG(200) L.IPL(69)
    log RDM, complete, F(1) at the deposited extent 60 clusters  2, voxels [543, 63]; 4/9 L.IFG(8) L.MFG(26) L.PreCG(200) L.IPL(69)
        543 voxels, cluster p 0.0007, peak 20.16 at (-42, -1, 55) Precentral_L; overlap L.IFG(8) L.MFG(26) L.PreCG(200) L.IPL(69)
         63 voxels, cluster p 0.7382, peak 16.16 at (-3, 41, 49) Frontal_Sup_Medial_L
  raw RDM, complete, subject factor, F(4), p 0.005 clusters  1, voxels [209]; 3/9 L.IFG(8) L.MFG(44) L.PreCG(149)
  raw RDM, complete, subject factor, linear F(1), p 0.005 clusters  1, voxels [723]; 4/9 L.IFG(35) L.MFG(39) L.PreCG(231) L.IPL(122)
  raw RDM, complete, subject factor, F(4), p 0.001 clusters  1, voxels [107]; 2/9 L.MFG(22) L.PreCG(82)
  raw RDM, complete, subject factor, linear F(1), p 0.001 clusters  2, voxels [211, 178]; 4/9 L.IFG(13) L.MFG(27) L.PreCG(135) L.IPL(80)
    raw RDM, complete, F(1) at the deposited extent 60 clusters  4, voxels [723, 116, 101, 76]; 5/9 L.IFG(111) L.MFG(39) L.PreCG(231) L.IPL(122) SMA(81)
  log RDM, 54+, subject factor, F(4), p 0.005  clusters  1, voxels [185]; 2/9 L.MFG(26) L.PreCG(152)
  log RDM, 54+, subject factor, linear F(1), p 0.005 clusters  1, voxels [838]; 4/9 L.IFG(20) L.MFG(40) L.PreCG(297) L.IPL(95)
  log RDM, 54+, subject factor, F(4), p 0.001  clusters  1, voxels [79]; 2/9 L.MFG(17) L.PreCG(57)
  log RDM, 54+, subject factor, linear F(1), p 0.001 clusters  2, voxels [208, 135]; 3/9 L.MFG(17) L.PreCG(153) L.IPL(47)
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(P)); C=nb['cells']; by={c['id']:c for c in C}
w="".join(by['fig3b-weights']['source']); i=w.index("X, M = grp.maps(feedback"); by['fig3b-weights']['source']=w[i:].splitlines(True)
s=[c for c in C if 'def perm(claim' in "".join(c['source'])][0]; s['source']=("".join(s['source'])+"\n"+w[:i].rstrip()).splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
E
PY=executed/feng-2021/.venv/bin/python
($PY $TMPDIR/dev/run.py nopat,claim:fig4a,claim:rsa-slope,claim:fig4b > $TMPDIR/dev/o2.txt 2>&1); (time $PY $TMPDIR/dev/run.py coverage,claim:fig4a-rsa-interaction,claim:fig5a-ii-inc,claim:fig6 > $TMPDIR/dev/o3.txt 2>&1); python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/o2.txt').read(); i=t.index('weights that')if 'weights that' in t else 0
k=t.index('  line [-2.'); print("\n".join(l[:330] for l in t[k:].splitlines() if 'clusters  0' not in l and 'no subject' not in l))
E
```

**Agent calls Bash**

```bash
date -u; grep -v "clusters  0" $TMPDIR/dev/o3.txt | cut -c1-420 | head -190
```

```
real	1m56.247s
user	3m21.987s
sys	1m7.200s
  line [-2. -1.  0.  1.  2.]                   clusters  1, voxels [543]; 4/9 L.IFG(8) L.MFG(26) L.PreCG(200) L.IPL(69)
      mean F inside the deposited clusters 4.15, elsewhere 1.50; correlation with the deposited F over its 903 voxels in the mask 0.23
  learning curve, II [-0.07  0.    0.02  0.02  0.03] clusters  1, voxels [361]; 3/9 L.IFG(9) L.MFG(42) L.PreCG(226)
      mean F inside the deposited clusters 4.30, elsewhere 1.59; correlation with the deposited F over its 903 voxels in the mask 0.16
  learning curve, RB [-0.07 -0.02  0.01  0.03  0.05] clusters  1, voxels [541]; 4/9 L.IFG(14) L.MFG(34) L.PreCG(230) L.IPL(63)
      mean F inside the deposited clusters 4.48, elsewhere 1.59; correlation with the deposited F over its 903 voxels in the mask 0.21
  windows 1-2 against 4-5 [-1. -1.  0.  1.  1.] clusters  1, voxels [408]; 3/9 L.PreCG(39) L.IPL(69) SMA(21)
      mean F inside the deposited clusters 3.84, elsewhere 1.44; correlation with the deposited F over its 903 voxels in the mask 0.25
      mean F inside the deposited clusters 3.37, elsewhere 1.30; correlation with the deposited F over its 903 voxels in the mask 0.16
  first against the rest [-4.  1.  1.  1.  1.] clusters  1, voxels [268]; 3/9 L.IFG(4) L.MFG(49) L.PreCG(198)
      mean F inside the deposited clusters 3.73, elsewhere 1.47; correlation with the deposited F over its 903 voxels in the mask 0.11
      mean F inside the deposited clusters 1.01, elsewhere 1.04; correlation with the deposited F over its 903 voxels in the mask -0.06
  weights that follow the deposited F best: [ 0.29  0.28  0.19 -1.    0.24], correlation 0.29; cosine with a line -0.39
  permutation: extent for FWER 0.05 662 voxels (five seeds 541 to 799), random-field theory 234; null datasets with a cluster that random-field theory passes 27.4% (five seeds 23.0% to 27.4%); that reaches the deposited extent of 60 voxels 80%
   (32 s)
#### 120 c116 claim:fig4a-rsa-main-effect-group
  log R
[... 76 more lines not kept]
```

```
Thu Dec 31 21:43:29 UTC 2026
#### 1 c001 
ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 2 s
   (3 s)
#### 123 c119 claim:fig4a-rsa-interaction
    log RDM, complete, F(1) at the deposited extent 80 clusters  3, voxels [196, 122, 92]; 1/2 L.STG(88)
        196 voxels, cluster p 0.0907, peak 17.04 at (-39, -40, 61) Postcentral_L
        122 voxels, cluster p 0.3072, peak 13.77 at (-69, -43, 10) Temporal_Mid_L; overlap L.STG(74)
         92 voxels, cluster p 0.4957, peak 13.36 at (-48, -1, 1) Temporal_Sup_L; overlap L.STG(14)
    raw RDM, complete, F(1) at the deposited extent 80 clusters  3, voxels [149, 130, 82]; 1/2 L.STG(31)
  log RDM, 54+, subject factor, linear F(1), p 0.005 clusters  1, voxels [311]; 0/2 
  log RDM, 54+, subject factor, linear F(1), p 0.001 clusters  1, voxels [136]; 0/2 
    log RDM, 54+, F(1) at the deposited extent 80 clusters  4, voxels [311, 156, 103, 89]; 1/2 L.STG(97)
  raw RDM, 54+, subject factor, linear F(1), p 0.005 clusters  1, voxels [223]; 0/2 
  raw RDM, 54+, subject factor, F(4), p 0.001  clusters  1, voxels [79]; 0/2 
    raw RDM, 54+, F(1) at the deposited extent 80 clusters  3, voxels [223, 149, 99]; 1/2 L.STG(34)
  log, 80 trials RDM, complete, subject factor, linear F(1), p 0.001 clusters  1, voxels [99]; 0/2 
    log, 80 trials RDM, complete, F(1) at the deposited extent 80 clusters  3, voxels [193, 130, 107]; 1/2 L.STG(18)
    raw, 80 trials RDM, complete, F(1) at the deposited extent 80 clusters  3, voxels [161, 141, 91]; 0/2 
mean linear interaction F inside the deposited clusters 5.21, elsewhere 1.44
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
c=by['c116']; c['source']=("".join(c['source'])+'''
X, M = grp.maps(RS[:, :, 0].mean(1)); O = gs.OneSample(X, M, g); print("group labels permuted, two-sample t-test"); k, o = perm("fig4a-rsa-main-effect-group", FA["complete", "log"][0], M, "slope", O, np.ones(5)); atlas.line(f"two-sample t-test at the permutation extent {k}", O.clusters(O.stat, "T", 0, .005, extent=k), "group"); top = O.clusters(O.stat, "T", 0, .005, extent=1)[0]["k"]; print(f"  largest cluster {top} voxels: {np.mean(o >= top):.3f} of the null datasets have one as large")''').splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
E
PY=executed/feng-2021/.venv/bin/python; ($PY $TMPDIR/dev/run.py nopat,c121,claim:fig4b,claim:fig4c,claim:rsa-slope,claim:fig4a-rsa-main-effect-group > $TMPDIR/dev/o4.txt 2>&1); python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/dev/o4.txt').read(); i=t.index('group labels permuted, two-sample')
import re
L=t[i:].splitlines()
for l in L:
    if ('clusters  0' in l or 'uncorrected' in l) and 'extent' not in l: continue
    if re.match(r'\((a|b)\) (dep|sph)',l): continue
    print(l[:330])
E
```

**Agent calls Bash**

```bash
PY=executed/feng-2021/.venv/bin/python; time $PY $TMPDIR/dev/run.py norsa,c084,claim:figs5b,claim:figs5cd,claim:sound,claim:fig3c-roi-int,claim:fig3c-dir > $TMPDIR/dev/o5.txt 2>&1; grep -v "clusters  0" $TMPDIR/dev/o5.txt | cut -c1-420
```

```
group labels permuted, two-sample t-test
  permutation: extent for FWER 0.05 223 voxels (five seeds 223 to 311), random-field theory 342; null datasets with a cluster that random-field theory passes 2.6% (five seeds 2.6% to 4.0%)
  two-sample t-test at the permutation extent 223 clusters  1, voxels [424]; 2/2 L.PreCG(76) L.IPL(23)
  largest cluster 424 voxels: 0.020 of the null datasets have one as large
   (34 s)
#### 125 c121 
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run.py", line 18, in <module>
    if hit or i==1: print(f"#### {key}",flush=True); exec(s,ns); print(f"   ({time.time()-t:.0f} s)",flush=True)
                                                     ~~~~^^^^^^
  File "<string>", line 5, in <module>
NameError: name 'xyz' is not defined
```

```
real	1m36.893s
user	2m56.469s
sys	1m18.256s
#### 1 c001 
ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 2 s
   (3 s)
#### 88 c084 
Which model has the paper's 348 residual degrees of freedom? Both, tried on the behaviour, where its F values are printed
  accuracy (paper: block 26.64, group 1.43, interaction 0.716), mixed model: block F = 26.639; group F = 1.434; interaction F = 0.716
  accuracy (paper: block 26.64, group 1.43, interaction 0.716), cells only: block F = 13.475; group F = 4.978; interaction F = 0.362
  RT with no response as 0 (paper: block 3.41, group 4.58), mixed model: block F = 3.406; group F = 4.578; interaction F = 1.148
  RT with no response as 0 (paper: block 3.41, group 4.58), cells only: block F = 1.338; group F = 18.478; interaction F = 0.451
   (2 s)
#### 93 c089 claim:fig3c-roi-interaction
mixed model, regressor for no response, IFG of 3 parts: caudate F 1.94, p 0.087, q 0.157; putamen F 2.28, p 0.046, q 0.092; IFG F 2.38, p 0.039, q 0.091; IPL F 3.53, p 0.004, q 0.018; PreCG F 5.29, p 0.000, q 0.001
cells only, regressor for no response, IFG of 3 parts: caudate F 1.64, p 0.149, q 0.269; putamen F 1.69, p 0.136, q 0.269; IFG F 1.46, p 0.203, q 0.278; IPL F 2.03, p 0.075, q 0.224; PreCG F 3.19, p 0.008, q 0.047
mixed, numeric block, regressor for no response, IFG of 3 parts: caudate F 8.38, p 0.004, q 0.012; putamen F 10.40, p 0.001, q 0.006; IFG F 10.08, p 0.002, q 0.006; IPL F 13.03, p 0.000, q 0.002; PreCG F 19.02, p 0.000, q 0.000
mixed model, regressor for no response, IFG of 2 parts: caudate F 1.94, p 0.087, q 0.157; putamen F 2.28, p 0.046, q 0.092; IFG F 2.42, p 0.036, q 0.091; IPL F 3.53, p 0.004, q 0.018; PreCG F 5.29, p 0.000, q 0.001
cells only, regressor for no response, IFG of 2 parts: caudate F 1.64, p 0.149, q 0.268; putamen F 1.69, p 0.136, q 0.268; IFG F 1.49, p 0.194, q 0.268; IPL F 2.03, p 0.075, q 0.224; PreCG F 3.19, p 0.008, q 0.047
mixed, n
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
c=by['c111']; c['source']=("".join(c['source'])+"\nxyz = im.GX3.reshape(im.GSH+(3,))").splitlines(True)
s="".join(by['c119']['source']); assert s.count("xyz = im.GX3.reshape(im.GSH+(3,)); ")==1; by['c119']['source']=s.replace("xyz = im.GX3.reshape(im.GSH+(3,)); ","").splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
E
PY=executed/feng-2021/.venv/bin/python; time $PY $TMPDIR/dev/run.py nopat,c121,claim:fig4b,claim:fig4c,claim:rsa-slope > $TMPDIR/dev/o4.txt 2>&1; grep -v "^(\(a\|b\)) \(dep\|sph\)" $TMPDIR/dev/o4.txt | grep -v "clusters  0" | cut -c1-330; date -u
```

**Agent calls Bash**

```bash
sed -n 330,480p claims/feng-2021.yaml; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/feng-2021.yaml')); print(yaml.dump(c['checks'])[:3000])
E
sed -n 40,110p attempts/feng-2021-01.yaml | head -5; sed -n 105,142p attempts/feng-2021-01.yaml
```

```
real	0m29.908s
user	0m35.064s
sys	0m2.403s
#### 1 c001 
ds003764 1.0.5: 463 large files matched to an S3 version by MD5 and size, among 1203 versions; 729 small files from the tag; 2 s
   (3 s)
#### 125 c121 
dep L.STG: 260 voxels, centre [-54. -32.  16.]; participants with a fit 60; share of its voxels in the complete mask 0.84
sph L.STG: 123 voxels, centre [-60. -37.  13.]; participants with a fit 60; share of its voxels in the complete mask 0.80
aal L.STG: 665 voxels, centre [-53. -22.   6.]; participants with a fit 60; share of its voxels in the complete mask 0.83
dep L.IFGtri: 88 voxels, centre [-47.  18.   5.]; participants with a fit 60; share of its voxels in the complete mask 0.76
sph L.IFGtri: 123 voxels, centre [-48.  14.   7.]; participants with a fit 60; share of its voxels in the complete mask 0.74
aal L.IFGtri: 755 voxels, centre [-46.  29.  12.]; participants with a fit 60; share of its voxels in the complete mask 0.54
   (0 s)
#### 127 c123 claim:fig4b-rsa-profiles
(b, one RDM per region) deposited clusters, log RDM, L.STG: slope II +0.0033, RB -0.0031 (group difference p = 0.095); II [0.005 0.004 0.009 0.007 0.02 ], RB [ 0.009  0.009  0.011  0.002 -0.003]
(b, one RDM per region) deposited clusters, log RDM, L.IFGtri: slope II +0.0077, RB -0.0023 (group difference p = 0.036); II [-0.008 -0.001  0.005  0.006  0.027], RB [ 0.007  0.     0.007 -0.009  0.   ]
(b, one RDM per region) deposited clusters, raw RDM, L.STG: slope II +0.0011, RB -0.0028 (group difference p = 0.308); II [0.007 0.005 0.004 0.002 0.014], RB [ 0.009  0.008  0.01   0.002 -0.002]
(b, one RDM per region) deposited clusters, raw RDM, L.IFGtri: slope II +0.0074, RB -0.0017 (group difference p = 0.080); II [-0.007  0.001  0.008  0.004  0.028], RB [ 0.006  0.002  0.009 -0.006  0.001]
(b, one RDM per region) 9 mm spheres, log RDM, L.STG: slope II +0.0053, RB -0.0049 (group difference p = 0.034); II [-0.006 -0.005  0.002  0.01   0.013], RB [ 0.009  0.011  0.003 -0.    -0.009]
[... 89 more lines not kept]
```

```
ceiling (r = 0.97).
  source: Methods, Behavioral data modeling, paragraph 2; Figure 2A
  quote: >-
    the correlation between the II and RB RDMs is almost at the ceiling ( r = 0.97, P < 0.001), as
    expected
  statistics:
  - test: correlation of the two RDMs
    statistic: r = 0.97
    p: 0.001
    p_relation: "<"
  expected:
    quantity: correlation of the II and RB perceptual RDMs
    value: 0.97
    tolerance: 0.097
  criterion: >-
    The perceptual RDM of each structure as in the header, correlated over the unique pairs of the 40
    sounds. The II sounds are the RB sounds rotated by 45 degrees, so the sounds must be paired by that
    rotation. The coefficient is not named; the readings are (a) Pearson and (b) Spearman, the one the
    paper uses for every other RDM comparison. Reproduced when one is within tolerance. A tolerance of
    10% is wide for a correlation this near 1, so the value itself is reported.
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'E'
import json
P='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(P)); C=nb['cells']; by={c['id']:c for c in C}
def rep(i,*prs):
    t="".join(by[i]['source'])
    for a,b in prs: assert t.count(a)==1,(i,t.count(a),a[:80]); t=t.replace(a,b)
    by[i]['source']=t.splitlines(True)
def put(i,t):
    assert by[i]['cell_type']=='markdown' and "".join(by[i]['source']).startswith("**Result"),i; by[i]['source']=t.strip().splitlines(True)
rep('c000',("There are no random draws, so no seeds.","The only random draws are the null datasets that check the\ncluster correction, under each claim's seed and four more. They decide no outcome."))
rep('c007',("The complete mask loses much of the pallidum","Registration is even over the groups and participants. The\ngray and white matter of the normalized T1, cut by intensity alone, overlap the template's with a Dice of about 0.72 and 0.80, and\nthe EPI's own brain mask with 0.93. The outlines show no participant with a gross misfit. A radius of 3 voxels gives a mean of 90.6\nvoxels per sphere, the paper's 90, and the next smaller and larger spheres do not, so both readings of the radius (O8) are the same.\nThe complete mask loses much of the pallidum"))
rep('c051',("not available, so their exact form is an assumption.","not available, so their exact form is an assumption. The second cell below checks it against the BICs in the authors' deposited table."))
c=dict(cell_type="markdown",id="strategy-check-text",metadata={},source='''For the winning models with one or three parameters, the BIC here is centred on the deposited BIC on the normalized space (medians
within 0.3) and 2 to 7 above it on the log space, so the authors' fits were most likely made on the normalized space. Their two unidimensional models are the
two temporal orders used here. The values do not agree block by block, so some detail of the fits still differs. The minimum distance
model is the main disagreement: it wins 22 blocks of RB learners that the deposited table gives to the optimal rule-based model. Moving
its fixed unit or taking it down to five parameters does not change that.'''.splitlines(True))
C.insert([x['id'] for x in C].index('strategy-check')+1,c)
put('c055','''**Result: partially reproduced.** On the normalized space II strategies are the most frequent (86 of 180 against 58 RB and 36 random, chi-square 20.9, p = 2.8e-05), but the chi-square is below the tolerance of 23.2 to 28.3; with the legend's models it is 29.1, above it. II stays the most frequent with the fixed unit of the minimum distance model placed the same way for all learners (81 to 86 blocks) and with a five-parameter version of it (76). On log frequencies RB strategies are the most frequent, so the outcome rests on the normalized space, which the deposited BICs support. The deposited fits give the paper's counts exactly.''')
put('c058','''**Result: partially reproduced.** RB strategies are the most frequent under every reading (84 of 180 with all models on the normalized space, p = 0.00057, and about 100 on log frequencies). The chi-square is 11.2 to about 43, below the paper's 70.5. The minimum distance model, an II strategy, wins 42 RB learner blocks here, while the deposited fits have 14 II strategies in all. With its fixed unit placed as for II learners there are 51 II strategies in place of 52, and with five parameters 49, so neither choice explains the gap.''')
put('c061','''**Result: partially reproduced.** II learners use II strategies more, relative to RB (b = 0.873, p = 0.00036) and to random strategies (b = 0.704, p = 0.014), and RB against random does not differ (b = -0.170, p = 0.55). The first two hold at p < 0.05 under every reading and every variant of the minimum distance model, but the coefficients are about a third of the paper's 2.718 and 2.239. From the deposited counts the paper's coefficients follow, with an SE of 0.350 where it prints 0.391.''')
put('c065','''**Result: partially reproduced.** The groups do not differ under any combination (p 0.49 to 0.85). The means do not match: 0.91% (II 0.92, RB 0.89) for scan-to-scan movement and intensity within a run, 0.41% with intensity over all runs, and about 12% for movement from the first scan, against the paper's 1.75%. Intensity makes most of the 0.91%: 0.80% of scans are outliers in intensity only, 0.08% in movement only and 0.02% in both, and 50 of 60 participants have no scan with movement only. Counting changes of intensity from scan to scan gives 0.65%. The paper's value would need a movement threshold of 0.37 mm, so the difference is likely in how movement was measured.''')
put('c082','''**Result: partially reproduced.** The interaction F test with five degrees of freedom, which the criterion names, finds 3 of 9 regions (left PreCG, right MFG, left IPL), and 4 of 9 with the 54+ mask. The deposited map is a contrast with one degree of freedom (its threshold of 8.001 is F(1,290) at p 0.005). A line over the blocks with a subject factor finds all nine, but that choice is this entry's and decides the count: the learning curve as weights also gives nine, late against early blocks five, and block 6 against 1 or block 1 against the rest three. The deposited F values do not identify the weights (the best ones correlate with them at 0.18). The line is also tested against an error pooled over the blocks, which is too small for it: with group labels permuted, 20% of null datasets have a cluster that passes. At the extent the permutations ask for (242 voxels) five of nine regions are left. So the interaction is present in part of the network, and at least half of the regions is as much as the data support. Two regions rest on few voxels (right IPL 12, right putamen 14). Without a subject factor at most 3 of 9 are found, and correct minus incorrect shows no cluster.''')
rep('c083',("The behavioural mixed model is the main reading, as it has the 348 degrees of freedom of the paper's F(5,348) and the\npaper uses it for its other group-by-block analyses. The variant has group and block cells only.","The paper does not name the model of the ROI analysis, and the choice decides three outcomes. A mixed model with an intercept per\nparticipant and an ANOVA with group and block cells only both have the 348 degrees of freedom of the paper's F(5,348). The last lines\nbelow try both on the behaviour, where the paper prints F values with the same degrees of freedom: the mixed model gives them\n(26.639, 1.434 and 0.716 for accuracy) and the cells-only model does not (13.475, 4.978 and 0.362). So the mixed model is\nthe main reading. The variants are the cells-only model and the block as a number, the Methods' coding."))
put('c087','''**Result: partially reproduced.** In the mixed model the block effect survives FDR in the STG (F = 4.31, q = 0.005, falling from -2.26 to -3.49) and not in the IPL (F = 2.60, q = 0.075) or PreCG (F = 2.35, q = 0.091), though all three fall. The choice of model is decisive: with group and block cells only, the STG has q = 0.054 with the regressor for no response, which would be not reproduced. With the block as a number the STG and IPL pass (q = 0.025 and 0.036) and the PreCG does not. The fall in IPL and PreCG is in II learners only; RB learners rise (2.63 to 3.20 and 0.22 to 0.98).''')
put('c090','''**Result: partially reproduced.** In the mixed model three of five regions meet their threshold: IPL (q = 0.018), PreCG (q = 0.001) and the putamen (uncorrected p = 0.046). The IFG (q = 0.091) and caudate (q = 0.157) do not. With no response unmodelled the IFG does too (q = 0.043). The choice of model is decisive: with cells only, one region or none passes, which would be not reproduced, and with the block as a number all five pass (caudate q = 0.012). The paper's F(5,348) has five degrees of freedom, so the block is a factor there.''')
put('c093','''**Result: reproduced.** In the mixed model no region has a group effect (smallest p 0.108, q 0.177), above the paper's bound of 0.1. The choice of model is decisive: with group and block cells only and the regressor for no response, the PreCG has q = 0.047, which would be not reproduced. That model tests the group effect against variation within participants, and it does not give the paper's F values for the behaviour, while the mixed model does.''')
rep('c096',("(p = 0.61 and 0.40).","(p = 0.61 and 0.40). The estimates are in arbitrary units; divided by 34 they are percent signal change, so the largest of these slopes is about 0.013% per block."))
put('c103','''**Result: reproduced.** With a subject factor, clusters with lower activation in block 6 lie in the STG and in SMG/IPL/PreCG at p 0.005 for both the five-degree test and a falling line. The two parts are not equally strong. SMG/IPL/PreCG holds 125 voxels of two clusters with peaks at the dorsal precentral and superior frontal cortex. The STG holds 6 voxels of a cluster whose peak is in the right middle temporal gyrus, so that part counts by the region rule but may be spill-over. Without a subject factor at most one of the two is found. The outcome rests on the subject factor, which the deposited two-group maps have. The largest cluster is in medial frontal cortex, outside the pathway.''')
rep('c106',("The decrease is not restricted to them;","The dorsal medial prefrontal part rests on 8 to 13 voxels. The decrease is not restricted to them;"))
put('c109','''**Result: not reproduced.** The paper's ANOVA finds surviving clusters for the group effect under every reading: nine at p 0.005 with a subject factor (the largest 1863 voxels at the SMA) and three without. No interaction survives. This ANOVA tests the group effect against variation that is not between participants, and it cannot be read as evidence of a group difference: with the group labels permuted, every null dataset has a cluster that passes with a subject factor, and 99.6% have one without. At the extents the permutations ask for (5309 and 1826 voxels) no cluster is left, and the two-sample t-test on participants' means finds none (largest 32 voxels, p = 0.93). So the data do not show a reliable group difference; the outcome is a property of the test the criterion names.''')
rep('c110',("a linear contrast over the five windows is used beside the F test.","a linear contrast over the five windows is used beside the F test, and other weights are shown.\nVariants on the complete mask: all 80 trials of a window, with the perceptual RDM repeated (O7b), and single blocks in place of windows (O6d).\nThe number after each region is its count of overlapping voxels."))
put('c114','''**Result: not reproduced.** On the main reading (log RDM, complete mask) the F test with four degrees of freedom finds none of nine regions and a line over the windows four, the left IFG, MFG, PreCG and IPL, in one cluster of 543 voxels. The left IFG rests on 8 of them. The other weights tried give at most four. One reading of all reaches half: the raw RDM over 80 trials with a line finds five, with the SMA. That contrast is too lenient here: with changes over blocks flipped at random, 27% of null datasets have a cluster that passes, and at the extent the permutations ask for (662 voxels) none of the main reading is left. Single blocks give nothing at cluster FWER 0.05. At the 60-voxel extent of the deposited map the raw RDM gives 5 of 9, but 80% of null datasets have a cluster of that size. No right-hemisphere region or PCC is found.''')
put('c117','''**Result: reproduced.** Clusters with a better fit in II learners lie in the left PreCG and left IPL in nearly every reading (964 voxels at p 0.005 with a subject factor, 124 of them in the left PreCG and 134 in the left IPL); with single blocks and the raw RDM at p 0.001 only the PreCG is found. The ANOVA's error is not one between participants, and with group labels permuted 17% of null datasets have a cluster as large as this one. The two-sample t-test, which has the right error, finds the effect too: one cluster of 424 voxels with its peak in the postcentral gyrus, 76 voxels in the left PreCG and 23 in the left IPL (p = 0.022; 2.0% of null datasets have one as large). So the group difference is there, centred on the left sensorimotor cortex. The mean fit is 0.035 against 0.025 in the left PreCG and 0.034 against 0.023 in the left IPL.''')
put('c120','''**Result: not reproduced.** No surviving cluster lies in the left STG or the left triangular IFG under any reading, with 80 trials, single blocks or other weights included. The largest linear cluster reaching the deposited extent of 80 voxels has a corrected p of 0.09 and its peak is postcentral; two others reach the left STG with 74 and 14 voxels. By permutation the extent needed is 716 voxels, and 67% of null datasets have a cluster of 80. The interaction is stronger inside the deposited clusters than elsewhere (mean F 5.21 against 1.44), so the direction agrees while the corrected test fails. The strongest voxel in the left STG is 40 mm from the paper's peak, in the IFG 10 mm.''')
put('c124','''**Result: partially reproduced.** The signs hold in the left STG under every reading: with the mean over spheres in the deposited clusters the slope is +0.0032 in II and -0.0041 in RB learners. In the left triangular IFG they depend on the reading. With one neural RDM per region, as the Methods describe the ROI-based RSA, the slopes are +0.0077 and -0.0023, but with the mean over spheres the RB slope is slightly positive (+0.0008). The deposited clusters and the spheres on the paper's peaks were chosen for this interaction in the same participants, which favours the claim. The whole AAL2 regions were not: there the left STG still has both signs (+0.0033 and -0.0039 with one RDM), and in the IFG the RB slope is positive (+0.0039, and +0.0030 with the mean over spheres). So the RB decrease holds in one region of two.''')
put('c127','''**Result: not reproduced.** No cluster survives under any reading, with 80 trials included. Clusters of 20 voxels or more touch the left STG/SMG and left IFG on log frequencies (97 and 20 voxels among them, the IFG with a single voxel), far below the 301 voxels needed and the 197 that permutations ask for, and none does with the raw RDM on the same trials.''')
put('c131','''**Result: partially reproduced.** The criterion counts any combination of readings. With the mean over spheres in the deposited clusters (log RDM, same blocks, Pearson) three of the four correlations are positive with p < 0.05, in both regions: STG blocks 5-6 r = 0.473, IFG blocks 3-4 r = 0.377 and blocks 5-6 r = 0.409. The STG value for blocks 3-4 is not significant (0.137), and no reading gives it (0.52 in the paper; at most 0.173 here). The whole AAL2 regions, which were not chosen on these data, give the same three, with one neural RDM per region (0.402, 0.504 and 0.490) and with the mean over spheres. With one RDM from the deposited clusters only the STG at blocks 5-6 is significant (0.371), so the outcome rests on the reading.''')
put('c134','''**Result: partially reproduced.** In the left STG the correlation grows from blocks 1-2 to 5-6 in nearly every reading (0.128 to 0.473 with the mean over spheres in the deposited clusters, 0.170 to 0.371 with one RDM). In the IFG it depends on the reading: with the mean over spheres it grows by Pearson's r (0.304 to 0.409) and not by Spearman's (0.368 to 0.308), and with one RDM from the deposited cluster it does not grow. In the whole AAL2 regions it grows in both under every reading. The paper gives no test of the change and neither does this.''')
put('c137','''**Result: not reproduced.** The claim is judged on the same correlations as in II learners. In the reading that supports the claim about them (mean over spheres in the deposited clusters, log RDM, same blocks, Pearson), RB learners have r = 0.429, p = 0.018 in the IFG at blocks 3-4, larger than the 0.377 of II learners there. The other five are not significant. With one neural RDM per region and the log RDM none of the six is significant (the closest is the IFG at blocks 1-2, r = -0.359, p = 0.051), so the outcome rests on the reading. In the whole AAL2 regions the same correlation is 0.363 (p = 0.048) with the mean over spheres and 0.269 (p = 0.151) with one RDM. No p value is corrected for the six tests, as in the paper.''')
rep('c138',("Their extents of 60 and 80 voxels are shown as a variant.","Their extents of 60 and 80 voxels are shown as a variant.\nThe second cell below asks whether what is missing here is missing for want of coverage or because the effect is weak."))
c=dict(cell_type="markdown",id="coverage-text",metadata={},source='''Coverage does not explain most of the failures. The complete mask holds 56 to 82% of the voxels of each deposited stRSA map and the 54+ mask 75 to 92%,
but inside the covered part the statistics here are low. For Figure 5A 2% of the covered voxels pass p 0.005 and
the two maps do not correlate; for Figures 6A to 6C it is 6 to 12%. The clusters closest to the paper's are the left STG of Figure 6A and of the interaction,
and the right PreCG and ACC of Figure 6B. Coverage is a real limit for a few regions: the right IPL of
Figure 6C (29%), the left middle occipital cortex of Figure 6A (37%), and the right IPL/SPL of Figure 6B (40%).'''.splitlines(True))
C.insert([x['id'] for x in C].index('coverage')+1,c)
put('c142','''**Result: not reproduced.** With the one-group model that the deposited map's degrees of freedom show, no region is found, with the log or the raw RDM or with 80 trials; the largest t is 3.42 against peaks of 3.75 to 5.04 in the paper. The extent the permutations ask for (280 voxels) is below that of random-field theory (341) and changes nothing. With a subject factor three of 24 combinations reach four or five of seven regions, all with the raw RDM (80 trials, or two groups with the 54+ mask). Several of those regions rest on fewer than ten voxels.''')
put('c145','''**Result: reproduced.** No cluster survives for the decreasing or the inverted-U pattern under any reading, nor for the two other inverted-U functions. On the main reading the largest decreasing cluster has 89 voxels (p = 0.69). As the increasing pattern is not found either, the absence says little.''')
put('c148','''**Result: not reproduced.** No cluster survives under any reading. At the deposited extent of 60 voxels one cluster (125 voxels, corrected p = 0.39) reaches the left STG with 10 voxels, and none the left MOG or the right STG. In 39% of null datasets there is a cluster of 60 voxels.''')
put('c151','''**Result: not reproduced.** No cluster survives on the complete mask with the log RDM, nor at the extent the permutations ask for (284 voxels). Other readings find at most the right PreCG, one of five. At the deposited extent of 60 voxels clusters lie at the right PreCG and right ACC, two of five, with corrected p of 0.56 and 0.74.''')
put('c154','''**Result: not reproduced.** No surviving cluster lies in any of the three regions under any reading. At the deposited extent of 60 voxels none is found on the complete mask with the main reading, and two of three on the 54+ mask with the log RDM. The extent the permutations ask for (290 voxels) changes nothing.''')
rep('c155',("Of 39 claims, 21 are reproduced, 8 partially reproduced and 10 not reproduced.","Of 39 claims, 18 are reproduced, 11 partially reproduced and 10 not reproduced."),
 ("| fig3b-feedback-group-by-block | reproduced (assumption) |","| fig3b-feedback-group-by-block | partially reproduced (assumption) |"),
 ("| fig4b-rsa-profiles | reproduced (assumption) |","| fig4b-rsa-profiles | partially reproduced (assumption) |"),
 ("| fig4c-ii-brain-behaviour | not reproduced (assumption) |","| fig4c-ii-brain-behaviour | partially reproduced (assumption) |"),
 ("| fig4c-rb-no-brain-behaviour | reproduced (assumption) |","| fig4c-rb-no-brain-behaviour | not reproduced (assumption) |"),
 ("With those extents more of the named regions appear, but at most half of them on the main reading.","With those extents more of the named regions appear, but at most half of them on the main reading.\n\nThe cluster correction and the error terms. Null datasets made by permutation show two things. The extents of the deposited stRSA maps are reached by\n23 to 80% of null datasets of the 1-df block, interaction and pattern tests, so they do not hold a cluster FWER of 0.05 here. And in the factorial models the pooled error is too small for some\ntests: random-field theory passes a cluster in 20 to 27% of null datasets for a line over the blocks, and in 70 to 100% for the group effect with a subject factor.\nThe ROI and group conclusions rest on tests with an error between participants where the paper's own test allows it."))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
E
python3 $TMPDIR/dev/text.py && sed -i 's/runtime_minutes: 50/runtime_minutes: 25/' entries/feng-2021/entry.yaml && grep -n "—\|rather" entries/feng-2021/*.py entries/feng-2021/*.ipynb | head; git status --short | grep -v '^??'; date -u
```

```
M entries/feng-2021/behaviour.py
 M entries/feng-2021/entry.yaml
 M entries/feng-2021/groupstats.py
 M entries/feng-2021/imaging.py
 M entries/feng-2021/reproduce_feng_2021.ipynb
Thu Dec 31 21:48:29 UTC 2026
```

**Agent**

Updating the README, then the full clean run.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/feng-2021/README.md'; s=open(p).read()
L=s.splitlines()
def flip(start,new):
    k=[i for i,l in enumerate(L) if l.startswith('| '+start)]; assert len(k)==1,(start,k); a=L[k[0]].rsplit('|',2); L[k[0]]=a[0]+'| '+new+' |'
flip('The change of feedback activation over blocks differs between the groups in a corticostriatal','Partially reproduced (assumption)')
flip('In the left STG and left triangular IFG the representation increases','Partially reproduced (assumption)')
flip('In II learners stronger neural','Partially reproduced (assumption)')
flip('In RB learners the neural representations in the left STG','Not reproduced (assumption)')
s="\n".join(L)+"\n"
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("mostly do not survive the cluster correction. The deposited maps use cluster extents far below what that correction asks for here.","mostly do not survive the cluster correction. The deposited maps use cluster extents that 23 to 80% of null datasets reach here.\nCoverage of the group mask explains a few of the missing regions; in most the effect is weak.")
r("the authors' generator, and the images and events share a clock.","the authors' generator, and the images and events share a clock. The normalized images overlap the template evenly over participants and groups.")
r("It takes about 45 minutes on four CPUs","It takes about 20 minutes on four CPUs")
r("`groupstats.py`: factorial models, cluster correction by random-field theory and the region rule.","`groupstats.py`: factorial models, cluster correction by random-field theory, its check by permutation, and the region rule.")
open(p,'w').write(s)
import json
P='entries/feng-2021/reproduce_feng_2021.ipynb'; t=open(P).read(); a=r'\nThe ROI and group conclusions rest on tests with an error between participants where the paper'
nb=json.load(open(P))
for c in nb['cells']:
    if c['id']=='c155':
        x="".join(c['source']); i=x.index("\nThe ROI and group conclusions rest on"); j=x.index("\n",i+1); c['source']=(x[:i]+x[j:]).splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
E
git diff --stat; time python tools/entry.py all entries/feng-2021 2>&1 | tail -20; date -u
```

```
entries/feng-2021/README.md                 |  17 +-
 entries/feng-2021/behaviour.py              |  20 +-
 entries/feng-2021/entry.yaml                |   2 +-
 entries/feng-2021/groupstats.py             |  43 +++-
 entries/feng-2021/imaging.py                |  31 ++-
 entries/feng-2021/reproduce_feng_2021.ipynb | 337 +++++++++++++++++++++-------
 6 files changed, 346 insertions(+), 104 deletions(-)
Installed kernelspec registry-feng-2021 in executed/feng-2021/.venv/share/jupyter/kernels/registry-feng-2021
0 error(s)
pass  reproduce_feng_2021.ipynb  (1067 s)

real	18m8.116s
user	57m55.315s
sys	2m2.334s
Thu Dec 31 22:06:48 UTC 2026
```

**Agent**

The clean run passes in 18 minutes. Now I'll check every number in every conclusion against the outputs printed above it, and look at the registration figure.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/chk.py <<'E'
import json,re,base64,os
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb')); out=""; T=os.environ['TMPDIR']+'/dev/'
allo=[]
for c in nb['cells']:
    if c['cell_type']=='code':
        t=""
        for o in c['outputs']:
            if o['output_type']=='stream': t+="".join(o['text'])
            elif 'image/png' in o.get('data',{}): open(T+c['id']+'.png','wb').write(base64.b64decode(o['data']['image/png']))
            if o['output_type']=='stream' and o['name']=='stderr': print("STDERR",c['id'],"".join(o['text'])[:300])
        out=t if c['id'] not in('fig3b-weights','outlier-counts') else out+t; allo.append((c['id'],t))
    else:
        s="".join(c['source'])
        if s.startswith('**Result') or c['id'].endswith('-text') or c['id'] in('c007','c083'):
            src=out if s.startswith('**Result') else "\n".join(t for _,t in allo)
            nums=[float(x.replace('e-0','e-')) for x in re.findall(r'(?<![\w.])[-+]?\d+\.?\d*(?:e-?\d+)?',src)]
            miss=[]
            for m in re.finditer(r'(?<![\w.-])[-+]?\d+\.?\d*(?:e-\d+)?%?',s):
                x=m.group(); v=float(x.strip('%').replace('+','')); d=len(x.strip('%').split('.')[1].split('e')[0]) if '.' in x else 0
                tol=.5*10**-d*1.02 if 'e' not in x else abs(v)*.05
                if not any(abs(abs(n)-abs(v))<=tol for n in nums): miss.append((x,s[max(0,m.start()-40):m.end()+15].replace("\n"," ")))
            if miss: print("==",c['id']); [print("   ",a) for a in miss]
open(T+'final.txt','w').write("\n".join(f"#### {i}\n{t}" for i,t in allo))
E
python3 $TMPDIR/dev/chk.py; ls $TMPDIR/dev/*.png
```

```
== c025
    ('0.001', 'hout those trials both tests stay below 0.001, but the block')
== c028
    ('0.001', "ong, the paper's value. It is below p = 0.001 under all four")
== c037
    ('1219', "ees (p = 0.008). The paper's own means, 1219 and 1155 ms, i")
    ('1155', "0.008). The paper's own means, 1219 and 1155 ms, include tr")
== c044
    ('0.001', '5,348) = 30.7 (30.2 with Fisher z), p < 0.001. This holds wi')
    ('24.2', 'nses kept (F = 33.1). The paper reports 24.2.')
== c047
    ('0.070', " The group F is larger than the paper's 0.070; the mean corr")
== c055
    ('180', 'strategies are the most frequent (86 of 180 against 58 RB ')
    ('23.2', 'he chi-square is below the tolerance of 23.2 to 28.3; with ')
    ('28.3', 'quare is below the tolerance of 23.2 to 28.3; with the lege')
== c058
    ('180', 'ost frequent under every reading (84 of 180 with all model')
    ('42', 'um distance model, an II strategy, wins 42 RB learner blo')
== c061
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/final.txt').read()
def sec(i): 
    a=t.index('#### '+i+'\n'); b=t.find('\n#### ',a+5); return t[a:b]
print(sec('registration')); print(sec('outlier-counts')[-500:]); print(sec('c005'))
s=sec('c144'); print("\n".join(l for l in s.splitlines() if ('clusters  0' not in l))[:3500])
for i in('c072','c078'): print("\n".join(l for l in sec(i).splitlines() if 'largest cluster' in l or 'active' in l))
for i in ('c113','c141'): 
    print(i, [l[:150] for l in sec(i).splitlines() if re.search(r' [4-9]/[79] ',l)])
s=sec('c119'); print([l[:120] for l in s.splitlines() if 'learning' in l or 'windows' in l or 'last' in l or 'first' in l or '  line' in l or 'inverted' in l])
print(sec('strategy-check')[:2600])
print([l for l in sec('c126').splitlines() if 'permutation' in l], sec('c153')[-900:])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/registration.png"
}
```

```
#### registration
Dice with the template, gray matter of the T1, from intensity alone: mean 0.72, range 0.68 (sub-55) to 0.76
Dice with the template, white matter of the T1, from intensity alone: mean 0.80, range 0.78 (sub-40) to 0.81
Dice with the template, brain mask of the mean EPI, inside its field of view: mean 0.93, range 0.90 (sub-23) to 0.95
Dice by group, gray matter: II 0.720, RB 0.722; EPI: II 0.937, RB 0.931
rows: T1 and mean EPI, axial at z = 16 mm, then sagittal at x = 39 mm; the line is the template's gray matter at 0.5; the first two columns are the participants with the lowest Dice of gray matter and of EPI

 0 0 0 0 0 0 0 0 0 2 0 0 0 0 0
either: 473 of 52200 scans (0.91%), II 0.92%, RB 0.89%; participants with none 1; per participant, sub-01 to sub-60: 13 24 7 4 5 13 7 8 3 6 4 11 7 15 9 7 4 7 1 5 8 3 9 6 4 6 20 13 0 3 7 8 7 7 7 2 13 5 5 3 9 7 7 3 8 18 12 6 18 15 6 6 11 4 17 8 2 7 7 6
not a reading of the text, change of intensity from scan to scan above 3 SD, or movement: all 0.65%, II 0.68%, RB 0.62%
movement threshold that would give the paper's 1.75% overall with intensity within a run: 0.37 mm

#### c005
60 participants in 10.3 min; largest process 1.5 GB
  correlation of the normalized T1 with the template: 0.784 to 0.839
  normalized mutual information of EPI and T1: 1.11 to 1.15
  largest coregistration rotation (degrees): 0.541 to 3.23
  AR(1) coefficient: -0.138 to 0.347
  native gray-matter voxels: 1.68e+04 to 2.44e+04
  mean voxels per sphere (paper 90): 88 to 93.1
[... 94 more lines not kept]
```

Result: no output.

**Agent**

Registration looks sound for the worst participants too. I'll look up the few values that moved, and check the "at most / none / every reading" statements against the complete set of rows.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/final.txt').read()
def sec(i): 
    a=t.index('#### '+i+'\n'); b=t.find('\n#### ',a+5); return t[a:b].splitlines()
print([l for l in sec('c133') if re.match(r'\((a|b)\) dep, log RDM, same',l)])
print([l for l in sec('c136') if re.match(r'\((a|b)\) dep, log RDM, same blocks, Pe',l)]); print([l for l in sec('c130') if re.match(r'\((a|b)\) dep, log RDM, same blocks, Pe',l)])
mx=max(float(re.search(r'L.STG [^,]*, ([-+]\S+)',l).group(1)) for l in sec('c130') if l.startswith('(')); print('max STG 3-4',mx)
def frac(i,skip=()):
    r={}
    for l in sec(i):
        m=re.search(r'; (\d+)/(\d+) ?',l)
        if m and 'clusters' in l and not l.startswith('    ') : r.setdefault(int(m.group(1)),[]).append(l.strip()[:75])
    return r
for i in('c113','c116','c119','c126','c141','c147','c150','c153','c081'):
    r=frac(i); print(i,{k:len(v) for k,v in r.items()}); 
    if i=='c116': print(r.get(0),r.get(1))
print([l for l in sec('c113') if 'single' in l and 'extent' not in l and 'clusters  0' not in l])
print([l for l in sec('c141') if ', one group, p' in l and not '0/7' in l])
print([l[:200] for l in sec('fig3b-weights') if 'clusters' in l or 'perm' in l])
print([l for l in sec('c136')if '(p 0.0' in l and re.search(r'\(p 0\.0[0-4]',l)])
print([l for l in sec('c144') if 'clusters' in l and 'extent' not in l and 'clusters  0' not in l])
E
```

```
['(b) dep, log RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.167 to +0.372, Spearman +0.226 to +0.319; L.IFGtri Pearson +0.073 to +0.086, Spearman +0.087 to -0.011', '(a) dep, log RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.127 to +0.473, Spearman +0.213 to +0.397; L.IFGtri Pearson +0.303 to +0.409, Spearman +0.351 to +0.308']
['(b) dep, log RDM, same blocks, Pearson: L.STG -0.094 (p 0.623), +0.032 (p 0.867), -0.094 (p 0.620); L.IFGtri -0.367 (p 0.046), +0.189 (p 0.318), +0.181 (p 0.339)', '(a) dep, log RDM, same blocks, Pearson: L.STG -0.139 (p 0.465), -0.043 (p 0.822), -0.089 (p 0.639); L.IFGtri -0.136 (p 0.474), +0.427 (p 0.019), +0.135 (p 0.477)']
['(b) dep, log RDM, same blocks, Pearson: L.STG +0.167 (p 0.377), -0.048 (p 0.802), +0.372 (p 0.043); L.IFGtri +0.073 (p 0.700), -0.034 (p 0.858), +0.086 (p 0.653)', '(a) dep, log RDM, same blocks, Pearson: L.STG +0.127 (p 0.504), +0.137 (p 0.471), +0.473 (p 0.008); L.IFGtri +0.303 (p 0.103), +0.377 (p 0.040), +0.409 (p 0.025)']
max STG 3-4 0.173
c113 {0: 46, 4: 11, 3: 10, 2: 4, 5: 1}
c116 {2: 32, 1: 4, 0: 2}
['raw, single blocks RDM, complete, no subject, F(1), p 0.005 clusters  0, vo', 'F(1) at the permutation extent 2847          clusters  0, voxels []; 0/2'] ['raw, single blocks RDM, complete, subject factor, F(1), p 0.001 clusters  1', 'raw, single blocks RDM, complete, no subject, F(1), p 0.001 clusters  1, vo', 'variant, two-sample t-test, log RDM, p 0.001 clusters  1, voxels [200]; 1/2', 'variant, two-sample t-test, raw RDM, p 0.001 clusters  1, voxels [159]; 1/2']
c119 {0: 72}
c126 {0: 13}
c141 {0: 14, 1: 5, 2: 3, 5: 2, 4: 1}
c147 {0: 49}
c150 {0: 84, 1: 13}
c153 {0: 49}
c081 {3: 3, 9: 2, 1: 4, 6: 1, 0: 30, 2: 3, 4: 2, 7: 1, 8: 2}
[]
[]
['  line [-2.5 -1.5 -0.5  0.5  1.5  2.5]         clusters  6, voxels [586, 506, 289, 218, 211]; 9/9 L.PreCG(233) R.MFG(119) L.IPL(154) R.IPL(12) mSFG/ACC(201) occipital(36) L.putamen(29) R.putamen(14) c', '      mean F inside the deposited clusters 7.59, elsew
[... 2 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (a workflow prompt) made me the **author** of reproduction attempt `feng-2021-01` (entry `entries/feng-2021`, record `attempts/feng-2021-01.yaml`), doing the **round-1 revision** ("author-revise-1") after verifier round 1 (`transcripts/feng-2021/verifier-1-report.md`), following `docs/protocol.md` step 6. Requirements:
- For each point in the report: fix it or say why not; add any output it asked for. Where it disagrees with an outcome, change it with reason, or keep it and record the disagreement. (Round 1: outcomes MAY change directly; no `proposed` needed.)
- Re-run with `python tools/entry.py all entries/feng-2021`, make every conclusion match the new numbers.
- Record the round under `verifications` in the attempt record: for each of the 39 claims: `agrees`, the `outcome` the verifier would give, its `reason` in its own words (quote/closely paraphrase, add nothing), and `response` (what I changed). Critical-findings review is only for round 2 (and there are no critical findings).
- Keep findings in their order; add new ones at the end.
- **Do not commit or push.** Do not change a claim's statement, expected values or criterion. Questions for a reader (`questions/feng-2021.yaml`) only where the claims file misreads the paper: the verifier found none that changes an outcome, so no question file is needed (none exists).
- Unreasonable assumption: revise, or block as `methods_underspecified`.
- Write prose plainly: **no em dashes, never the word "rather"**. YAML plain scalars must not contain ": ".
- Final message: short report: what changed in outcomes, what was added or corrected, what I did not do and why.
- Run every command in the foreground. Time: started 20:55 UTC, stopped at 01:55 UTC; at 01:10 UTC stop analysing and finish. (Clock at last check: 22:06:48 UTC, 31 Dec 2026.)

## 2. Key Technical Concepts
Protocol pilot-20; fMRI GLM/searchlight RSA in numba; SPM-like random-field cluster FWER; flexible factorial with/without subject factor; permutation null for clusters (added); decision-bound models with BIC; REML mixed model; AAL2 region rule. Seeds: `zlib.crc32(b"feng-2021/<claim id>")`, plus +1000..+4000.

## 3. Files and Code Sections
All changes are to files of my own entry (I created none outside it, except scratch files in `$TMPDIR/dev`, i.e. `/tmp/claude-1001/dev`):
- `entries/feng-2021/imaging.py`: `segment` returns bias-corrected T1; Dice (GM, WM, EPI brain), `look` volumes, `radii` (squared 8/9/10), `rs80` (O7b, 80 trials) and `rs6` (O6d, single blocks) searchlights, regions `("aal", ...)`, `ball_volume`, pandas import, docstring.
- `entries/feng-2021/groupstats.py`: `Atlas.hits` returns {region: overlapping voxels}; `line` prints counts; `table(..., key)` prints overlaps; new `permuted()`; docstring.
- `entries/feng-2021/behaviour.py`: `lme(..., numeric=True)`; `mdc()` variants (unit "ii"/"rb", five parameters); likelihood models 10, 11.
- `entries/feng-2021/reproduce_feng_2021.ipynb` (now ~163 cells; ids c000.. plus new `registration`, `strategy-check`, `strategy-check-text`, `outlier-counts`, `fig3b-weights`, `coverage`, `coverage-text`; conclusion cell of a claim is the id after its claim cell). All conclusions and the Summary (18/11/10) were rewritten.
- `entries/feng-2021/README.md`: four outcomes flipped, text on permutation/coverage, run time about 20 min, groupstats line. `entry.yaml`: runtime_minutes 25.
- `attempts/feng-2021-01.yaml`: **NOT YET EDITED** (style: yaml dump, width ~105, no comments; `date: 2026-12-31`, version `"1.0.5"` quoted).
- Scratch: `$TMPDIR/dev/chk.py` (checks conclusion numbers against executed output, writes `final.txt`, PNGs), `text.py`, `run.py` (runs notebook cells with cached imaging `res.pkl`, 1.2 GB), `orig.ipynb` (original notebook).
- Git status also shows untracked sandbox placeholders (.bashrc, .mcp.json, .idea, etc.): not mine, leave them alone.

`verifications` format (see attempts/zhu-2026-01.yaml):
```yaml
verifications:
- date: '2026-12-31'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's full text. ... Its report is transcripts/feng-2021/verifier-1-report.md.
  results:
  - claim: ...
    agrees: true/false
    outcome: ...
    reason: ...
    response: ...
```

## 4. Errors and fixes
- Dev harness skipped cells (`"F = {"` matched the ROI cell; `xyz`, `weights` undefined): fixed harness; moved `weights()` into shared setup cell (c067) and `xyz` into c111.
- System reminders asked that slow commands be split/parallelised and kept near a minute where possible, without dropping checks; full runs are the necessary exception.
- Tiny number drift between machines (e.g. group mask complete now **30,110** voxels, was 30,116; group cluster 964 vs 962), so record numbers must be updated.

## 5. Problem Solving / checks run and results
**Runs**: one-participant test 33 s, 1.4 GB (pass). `python tools/entry.py all entries/feng-2021`: "0 error(s)", `pass reproduce_feng_2021.ipynb (1067 s)` (18 min). `chk.py` on it: nearly all flagged items are the paper's own values, bounds, or numbers printed in another cell; **real mismatches** to fix are listed in section 8. No stderr. Registration figure viewed: good alignment for all six participants. grep for em dash / "rather" in entry: none (done before the README edits and later text; re-check at end, with the record).

**Outcome changes (now 18 reproduced, 11 partial, 10 not; identical to the verifier's)**:
- fig3b-feedback-group-by-block: reproduced → partially_reproduced
- fig4b-rsa-profiles: reproduced → partially_reproduced
- fig4c-ii-brain-behaviour: not_reproduced → partially_reproduced (measured now reading (a), deposited clusters, log, same blocks, Pearson: 0.137, 0.473, 0.377, 0.409)
- fig4c-rb-no-brain-behaviour: reproduced → not_reproduced
All stay `assumed: true`. The other 35 agree.

**Key new results (final run)**:
- Mixed model gives the paper's printed F on behaviour exactly (accuracy block 26.639, group 1.434, inter 0.716; RT with 0s 3.406, 4.578); cells-only gives 13.475, 4.978, 0.362 (RT 1.338, 18.478). So the mixed model is the ROI main reading; choice stated as decisive.
- ROI: STG q 0.005, IPL 0.075, PreCG 0.091; cells only STG q 0.054; numeric block STG 0.025, IPL 0.036, PreCG 0.177. Interaction IPL q 0.018, PreCG 0.001, putamen p 0.046, IFG q 0.091, caudate 0.157; numeric block all five pass (caudate 0.012). Group: smallest p 0.108, q 0.177; cells-only PreCG q 0.047.
- fig3b: F(5) 3/9 (4/9 on 54+); line 9/9; learning curve 9/9; late vs early 5/9; 6 minus 1 and 1 vs rest 3/9; best weights correlate 0.18 with the deposited F; permutation extent 242 (seeds 183-296) vs RFT 99, 20% null datasets pass, 5/9 left; R.IPL 12 voxels, R.putamen 14; no subject factor at most 3/9; mean F inside 7.59, elsewhere 2.53.
- Outliers: 0.91% (SD 0.56), II 0.92, RB 0.89, t 0.19, p 0.85; intensity only 0.80%, movement only 0.08%, both 0.02%; 50 of 60 with no movement-only scans; scan-to-scan intensity 0.65%; movement threshold needed 0.37 mm.
- Sound group: 9 clusters (largest 1863), 3 without subject factor (434); permuted labels: 100% and 99.6% false clusters, extents 5309 and 1826, none left; t-test largest 32 voxels p 0.93.
- figs5b: STG only 6 voxels of a right middle temporal cluster; SMG/IPL/PreCG 125. figs5cd: dmPFC 8 to 13 voxels.
- rsa block: F(4) 0/9, line 4/9 in one 543-voxel cluster (L.IFG 8 voxels); raw RDM 80 trials line 5/9; permutation extent 662 (541-799), 27% false clusters; 80% of null datasets reach 60 voxels.
- rsa group: 964 voxels (PreCG 124, IPL 134), 17% of permuted datasets as large; t-test 424 voxels, p 0.022, PreCG 76, IPL 23, permutation 2.0%; false clusters of pooled F 70%.
- interaction: none; permutation extent 716; 67% null datasets reach 80; mean F 5.21 vs 1.44; clusters 196/122/92.
- slope: largest 97 voxels, needs 301 (perm 197).
- fig4b: slopes dep one RDM STG +0.0033/-0.0031, IFG +0.0077/-0.0023; mean over spheres IFG RB +0.0008; whole AAL2 IFG RB +0.0039/+0.0030, STG signs hold.
- fig4c: AAL2 one RDM II: STG 5-6 0.402, IFG 0.504, 0.490; dep one RDM STG 5-6 0.371; grows in both under all AAL2 readings (outcome kept partial, agreed by verifier); RB IFG 3-4 r 0.429 p 0.018, AAL2 0.363 p 0.048 (mean), 0.269 p 0.151 (one RDM).
- Patterns: fig5a largest t 3.42, perm extent 280 vs 341; 3 of 24 combinations reach 4-5 of 7 regions; fig6a 125 voxels p 0.39 (perm 362), fig6b p 0.56, 0.74 (perm 284), fig6c perm 290; 23-80% of null datasets reach deposited extents.
- Coverage: complete mask 56-82%, 54+ 75-92% of deposited stRSA maps; Fig 5A 2% of covered voxels pass p 0.005, corr 0.00; weak effect, not coverage, explains most; low coverage R.IPL (29%), L.MOG (37%), R.IPL/SPL (40%).
- Strategies: BIC medians vs deposited within 0.3 on normalized space, +2 to +7 on log; unidimensional models are my two temporal orders; MDC wins 22 RB blocks the table gives the optimal RB model; II strategies in II learners 76-86 over MDC variants, RB learners 49-52; LC fits about 7 BIC worse than deposited GLC (many starts same, so form differs, not optimizer).
- Registration Dice: GM 0.72 (0.68-0.76), WM 0.80, EPI 0.93; radii mean voxels 70.3/90.6/106.8, so O8a = O8b.
- Units: regressor peak 0.0296, estimates divided by 34 = % signal change; axis label corrected.

## 6. All user messages
1. The task prompt summarised in section 1 (author of `feng-2021-01`, round revision; "Do not commit or push: the workflow commits your changes."; time limits; foreground commands).
2. Everything else was automated system reminders (task tools, keep user updated, slow-command guidance), and this summary request. System-level constraints to keep: work inside the sandbox; do not stage, commit, delete or move sandbox placeholder files; keep user/project details out of outside requests; do not commit or push.

## 7. Pending Tasks
1. Fix the few mismatched numbers in notebook text (section 8), then re-run `python tools/entry.py all entries/feng-2021` (18 min) and re-run `chk.py`.
2. Edit `attempts/feng-2021-01.yaml`:
   - Outcomes: 4 changes, `measured` updates (fig4c-ii; outlier 0.91, 0.92, 0.89), notes rewritten to match the new conclusions with the author questions kept, deviations updated (30,116 → 30,110; fig3b linear-contrast assumption and 5-df result; O10 reading text for fig4b/4c ("mean over spheres ... gives another outcome", now the supporting reading; AAL2 regions shown); mixed-model assumption supported by behaviour F values; normalized space supported by deposited BICs; O7b/O6d shown; permutation check).
   - Findings, order kept: update #8 (extents: permutation shares 23-80%), #9 (group error term: permuted labels 100%/70%), #11 (unidimensional = two temporal orders), ROI-model question, Figure 3B question, Figure 4B/4C question, strategy-space question. Add at the end a new `other`/`about: paper` finding: 1-df contrasts over blocks on the pooled within-participant error pass a false cluster in 20 to 27% of null datasets (output `claim:fig3b-feedback-group-by-block`).
   - Add `verifications` round 1 with all 39 claims, addressing problems 1-12 and section C in the responses.
3. Validate (`python tools/entry.py check entries/feng-2021`, YAML/schema, any attempt-record check or tests in `tools/`), grep for em dashes and "rather", confirm README/Summary/record outcomes agree.
4. Final short report. Things to mention as not done: supplement still unavailable; log RDM kept as main per Methods; main group test kept as the criterion asks; Figure 4 regions could not be chosen independently except the AAL2 variant; no question file since no misreading.

## 8. Current Work
Was checking the final run against the text. Fixes needed in the notebook source:
- c145: "89 voxels (p = 0.69)" → **91 voxels (p = 0.67)**.
- c073: active frontoparietal voxels "1375 against 1062" → **1378 against 1062**.
- c134: reads 0.128 to 0.473, 0.304 to 0.409, 0.170 to 0.371: flagged; look up final values in `$TMPDIR/dev/final.txt` section `#### c133` (lines "(a) dep, log RDM, same blocks" and "(b) dep, log RDM, same blocks").
- c137: "-0.359" flagged and p 0.051; check section `c136` line "(b) dep, log RDM, same blocks, Pearson"; 0.377 is from c130 (fine).
- c117: "17%" is printed as 0.174 (fine). c096 "0.013%" is 0.448/34 (derived; could be printed). Verify c131's 0.473/0.377/0.409/0.371/0.137 and 0.173 maximum in section `c130` (now AAL2 readings also exist), and that c114's "Single blocks give nothing", c120, c148 (39%) and the "at most 3 of 9" in c082 hold.
- c055's 81 to 86 / 76 and c058's figures come from the strategy cells (matched in dev).

## 9. Optional Next Step
Correct those numbers in the notebook, edit the attempt record while re-running `python tools/entry.py all entries/feng-2021`, then validate and report. Directly from the task: "Re-run the entry with `python tools/entry.py all entries/feng-2021` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

I'll pull up the conclusion texts that need the corrections.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json,os
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='markdown' and c['id'] in('c073','c082','c096','c114','c120','c131','c134','c137','c145','c148','c151'):
        print('=====',c['id']);print(''.join(c['source']))
t=open(os.environ['TMPDIR']+'/dev/final.txt').read()
def sec(i):
    a=t.index('#### '+i+'\n'); b=t.find('\n#### ',a+5); return t[a:b]
print('=====c144',sec('c144')[:2500])
print('=====c133',sec('c133')[:3500])
print('=====c150', '\n'.join(l for l in sec('c150').splitlines() if '; 1/' in l))
print('=====c081', '\n'.join(l for l in sec('c081').splitlines() if 'no subject' in l))
E
```

**Agent calls Bash**

```bash
cat attempts/feng-2021-01.yaml
```

**Agent calls Bash**

```bash
cat transcripts/feng-2021/verifier-1-report.md
```

```
Thu Dec 31 22:08:16 UTC 2026
===== c073
**Result: reproduced.** No cluster survives in either direction under any reading; the largest has 39 voxels (p = 0.84). RB learners have the larger extent, as the paper says: 1375 against 1062 active frontoparietal voxels at p < 0.001.
===== c082
**Result: partially reproduced.** The interaction F test with five degrees of freedom, which the criterion names, finds 3 of 9 regions (left PreCG, right MFG, left IPL), and 4 of 9 with the 54+ mask. The deposited map is a contrast with one degree of freedom (its threshold of 8.001 is F(1,290) at p 0.005). A line over the blocks with a subject factor finds all nine, but that choice is this entry's and decides the count: the learning curve as weights also gives nine, late against early blocks five, and block 6 against 1 or block 1 against the rest three. The deposited F values do not identify the weights (the best ones correlate with them at 0.18). The line is also tested against an error pooled over the blocks, which is too small for it: with group labels permuted, 20% of null datasets have a cluster that passes. At the extent the permutations ask for (242 voxels) five of nine regions are left. So the interaction is present in part of the network, and at least half of the regions is as much as the data support. Two regions rest on few voxels (right IPL 12, right putamen 14). Without a subject factor at most 3 of 9 are found, and correct minus incorrect shows no cluster.
===== c096
**Result: reproduced.** In RB learners the change is above zero in all four regions by the slope (caudate 0.204, putamen 0.448, IFG 0.039, IPL 0.091) and by block 6 minus block 1. In II learners no region rises significantly (the putamen slope is 0.122, p = 0.132), and the IFG and IPL fall. Every variant agrees. In RB learners only the striatal slopes differ from zero; those of the IFG and IPL do not (p = 0.61 and 0.40). The estimates are in arbitrary units; divided by 34 they are percent signal change, so 
[... 113 more lines not kept]
```

```
**Round 1 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims, and all 39 have a section in the notebook. My outcomes are 18 reproduced, 11 partially reproduced, 10 not reproduced and 0 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-accuracy-increases | reproduced | With no response counted as wrong, the means are 0.314→0.460 (II) and 0.282→0.450 (RB). t(29) = 5.38 and 6.60, both p < 0.001 (cell 24). |
| accuracy-main-effect-block | reproduced | F(5,348) = 26.64, p = 8e-23. It is significant under every reading of O1 and O2 (cell 26). |
| accuracy-no-group-difference | reproduced | Group F = 1.434, p = 0.232; interaction F = 0.716, p = 0.612. Neither is significant under any reading (cell 28). |
| rt-increases-over-blocks | not_reproduced | RT falls under both O3 readings (1278→1238 and 1267→1214 ms). The paper's 1146→1201 ms appears only when non-responses are averaged in as RT 0, which is not a reading in the claims file (cell 30). |
| rt-rb-slower | reproduced | All answered trials: RB 1293 ms, II 1206 ms, both within tolerance, p = 0.007. Correct trials only also hold (cell 32). |
| rt-no-interaction | reproduced | p = 0.155, 0.42, 0.753 and 0.773, all above 0.1 (cell 34). |
| brsa-increases-over-blocks | reproduced | Block p < 1e-15 under all readings. The means rise in both groups, 0.087→0.249 and 0.067→0.193 (cell 37). |
| brsa-no-group-difference | reproduced | Log RDM: group p ≈ 0.12, interaction p ≥ 0.55. No reading is significant (cell 39). |
| rdm-ii-rb-correlation | reproduced | Log RDM r = 0.9965, within tolerance. The raw-frequency RDM gives 0.965, which matches the printed 0.97 (cell 41). |
| fig3a-ii-learners-use-ii-strategies | partially_reproduced | In normalized space II is most frequent (86 or 93 of 180, p < 0.001), but chi-square is 20.9 or 29.1, outside 25.73 ± 2.57. In log space RB is most frequent (cell 45). |
| fig3a-rb-learners-use-rb-strategies | partially_repr
[... 74 more lines not kept]
```

```
<persisted-output>
Output too large (56.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/b3ykk3226.txt

Preview (first 2KB):
schema_version: 3
id: feng-2021-01
datasets:
- archive: openneuro
  id: ds003764
  version: "1.0.5"
  doi: 10.18112/openneuro.ds003764.v1.0.5
  relation: primary
paper: doi:10.1016/j.neuroimage.2021.118565
date: 2026-12-31
entry: feng-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re,yaml,glob
t=open(os.environ['TMPDIR']+'/dev/final.txt').read()
def sec(i):
    a=t.index('#### '+i+'\n'); b=t.find('\n#### ',a+5); return t[a:b]
print('\n'.join(l for l in sec('c133').splitlines() if l.startswith('(a) aal')))
print('\n'.join(l for l in sec('fig3b-weights').splitlines() if 'no subject' in l))
print([ (m) for m in re.findall(r'\((\w)\) (\w+), (\w+) RDM, (\w+) blocks, (\w+): L.STG .*?L.IFGtri ([-+.\d]+) \(p ([\d.]+)\)',sec('c136')) if m[1]=='dep'])
for f in glob.glob('claims/*feng*')+glob.glob('claims/**/*feng*'):
    d=yaml.safe_load(open(f)); 
    for c in d['claims']:
        if 'fig4c' in c['id']: print(yaml.dump(c,width=150))
    break
E
ls tools tests 2>/dev/null; python tools/entry.py -h | head -40; grep -n "def \|hash" tools/entry.py | head -60
```

```
(a) aal, log RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.081 to +0.452, Spearman +0.133 to +0.384; L.IFGtri Pearson +0.368 to +0.507, Spearman +0.345 to +0.424
(a) aal, log RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.117 to +0.580, Spearman +0.101 to +0.540; L.IFGtri Pearson +0.200 to +0.632, Spearman +0.231 to +0.554
(a) aal, raw RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.192 to +0.419, Spearman +0.238 to +0.376; L.IFGtri Pearson +0.393 to +0.529, Spearman +0.395 to +0.466
(a) aal, raw RDM, all blocks, blocks 1-2 to 5-6: L.STG Pearson +0.200 to +0.549, Spearman +0.198 to +0.467; L.IFGtri Pearson +0.178 to +0.635, Spearman +0.250 to +0.572

[('b', 'dep', 'log', 'same', 'Pearson', '-0.367', '0.046'), ('b', 'dep', 'log', 'same', 'Spearman', '-0.360', '0.051'), ('b', 'dep', 'log', 'all', 'Pearson', '-0.292', '0.117'), ('b', 'dep', 'log', 'all', 'Spearman', '-0.244', '0.193'), ('b', 'dep', 'raw', 'same', 'Pearson', '-0.427', '0.019'), ('b', 'dep', 'raw', 'same', 'Spearman', '-0.368', '0.046'), ('b', 'dep', 'raw', 'all', 'Pearson', '-0.339', '0.067'), ('b', 'dep', 'raw', 'all', 'Spearman', '-0.266', '0.155'), ('a', 'dep', 'log', 'same', 'Pearson', '-0.136', '0.474'), ('a', 'dep', 'log', 'same', 'Spearman', '-0.182', '0.335'), ('a', 'dep', 'log', 'all', 'Pearson', '+0.039', '0.837'), ('a', 'dep', 'log', 'all', 'Spearman', '-0.024', '0.901'), ('a', 'dep', 'raw', 'same', 'Pearson', '-0.144', '0.446'), ('a', 'dep', 'raw', 'same', 'Spearman', '-0.192', '0.309'), ('a', 'dep', 'raw', 'all', 'Pearson', '-0.015', '0.939'), ('a', 'dep', 'raw', 'all', 'Spearman', '-0.085', '0.656')]
criterion: Across the 30 II learners, the model fit in each region (ROI readings of O10) for a block pair against categorization accuracy. The text does
  not say over which blocks the accuracy is taken; the readings are (c) the same two blocks, as the correlations are given per block pair "across training
  blocks", or (d) all six blocks, as it is called "individual learni
[... 268 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/b3ykk3226.txt",
 "offset": 38,
 "limit": 420
}
```

```
38	  measured:
39	  - 0.314
40	  - 0.46
41	  - 0.282
42	  - 0.45
43	  notes: With trials without a response counted as wrong, accuracy rises from 0.314 to 0.460 in II learners
44	    (t(29) = 5.38, p = 8.8e-06) and from 0.282 to 0.450 in RB learners (t(29) = 6.60, p = 3.1e-07). The
45	    four means and both t values are the paper's. Without those trials both tests stay below 0.001, but
46	    the block 1 means are 0.351 and 0.311, out of tolerance.
47	  deviations:
48	  - The paper does not say how trials without a response were scored. Counted as wrong they give its values;
49	    left out, two means are out of tolerance.
50	- claim: accuracy-main-effect-block
51	  outcome: reproduced
52	  notebook: reproduce_feng_2021.ipynb
53	  output: claim:accuracy-main-effect-block
54	  notes: The block effect is F(5,348) = 26.64 with an intercept per participant and trials without a response
55	    as wrong, the paper's value. It is below p = 0.001 under all four readings (F 15.6 to 26.6), and accuracy
56	    is higher in block 6.
57	  deviations:
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a09f3897-9e96-42e1-bbdd-306f986f5fdb/tool-results/b3ykk3226.txt",
 "offset": 458,
 "limit": 700
}
```

```
458	    normalization to the MNI152NLin2009cAsym template in place of SPM's unified segmentation. The other
459	    steps follow the Methods (Univariate activation analysis, paragraphs 1 and 2).
460	  - Group tests use the voxels where all 60 participants have gray-matter data (30,116 of 68,870), which
461	    leaves out much of the pallidum, putamen and superior parietal cortex. A mask of voxels with at least
462	    54 participants is shown as a variant.
463	  - The voxel threshold is p 0.005, which the Figure 5 legend gives and the headers of the deposited maps
464	    show for Figures 3B to 6. p 0.001 is shown.
465	  - The main factorial model has a subject factor, as the degrees of freedom in the headers of the deposited
466	    maps show. The model without one is shown.
467	- claim: fig4a-rsa-main-effect-block
468	  outcome: not_reproduced
469	  notebook: reproduce_feng_2021.ipynb
470	  output: claim:fig4a-rsa-main-effect-block
471	  notes: At cluster FWER 0.05 at most four of nine regions are found (left IFG, MFG, PreCG and IPL, one
472	    cluster of 546 voxels, linear contrast), and none with the four-degree F test on log frequencies and
473	    the complete mask. At the 60-voxel extent of the deposited map the raw RDM gives 5 of 9, but a cluster
474	    near that extent (64 voxels) has a corrected p of 0.73 here. No right-hemisphere region or PCC is
475	    found.
476	  deviations:
477	  - The images were processed with this entry's own code in place of SPM12, with an affine and diffeomorphic
[... 384 more lines not kept]
```

**Agent**

I'll apply the text fixes, wording the threshold value so it holds from run to run, and then print all the conclusions so the record can follow them.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/fix.py <<'E'
import json
p='entries/feng-2021/reproduce_feng_2021.ipynb'
s=open(p).read(); nb=json.loads(s)
R={'c073':[('1375 against 1062','1378 against 1062')],
'c131':[('at blocks 5-6 is significant (0.371)','at blocks 5-6 is significant (0.372)')],
'c134':[('0.128 to 0.473','0.127 to 0.473'),('0.170 to 0.371','0.167 to 0.372'),('(0.304 to 0.409)','(0.303 to 0.409)'),('(0.368 to 0.308)','(0.351 to 0.308)'),
 ('with one RDM from the deposited cluster it does not grow','with one RDM from the deposited cluster it hardly changes (0.073 to 0.086)')],
'c137':[('With one neural RDM per region and the log RDM none of the six is significant (the closest is the IFG at blocks 1-2, r = -0.359, p = 0.051), so the outcome rests on the reading.',
 'With one neural RDM per region and the log RDM no positive correlation is significant; the IFG at blocks 1-2 is negative and at the threshold (r = -0.367, p = 0.046; an earlier run of the same code gave p = 0.051). Without that value this reading would support the claim, so the outcome rests on the reading.')],
'c145':[('89 voxels (p = 0.69)','91 voxels (p = 0.67)')]}
for c in nb['cells']:
    if c['id'] in R:
        t=''.join(c['source'])
        for a,b in R[c['id']]:
            assert t.count(a)==1,(c['id'],a); t=t.replace(a,b)
        c['source']=t.splitlines(True)
o=json.dumps(nb,indent=1,ensure_ascii=False)+'\n'
open(p,'w').write(o)
E
python3 $TMPDIR/dev/fix.py; git diff --stat; grep -n "0\.128\|0\.359\|1375\|89 voxels\|0\.371" entries/feng-2021/README.md entries/feng-2021/*.ipynb
python3 - <<'E'
import json
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
for c in nb['cells']:
    t=''.join(c['source'])
    if c['cell_type']=='markdown' and ('**Result' in t or c['id'] in('strategy-check-text','coverage-text') or 'Summary' in t): print('==',c['id']);print(t)
E
```

```
entries/feng-2021/README.md                 |  17 +-
 entries/feng-2021/behaviour.py              |  20 +-
 entries/feng-2021/entry.yaml                |   2 +-
 entries/feng-2021/groupstats.py             |  43 +++-
 entries/feng-2021/imaging.py                |  31 ++-
 entries/feng-2021/reproduce_feng_2021.ipynb | 341 +++++++++++++++++++++-------
 6 files changed, 348 insertions(+), 106 deletions(-)
== c000
# Reproducing Feng et al. (2021) from OpenNeuro ds003764

Paper. Feng G, Gan Z, Yi HG, Ell SW, Roark CL, Wang S, Wong PCM, Chandrasekaran B (2021). Neural dynamics
underlying the acquisition of distinct auditory category structures. *NeuroImage* 244, 118565.
[doi:10.1016/j.neuroimage.2021.118565](https://doi.org/10.1016/j.neuroimage.2021.118565). The claims were written
from the author manuscript in PubMed Central (PMC8785192); the supplement was not available.

Dataset. [OpenNeuro ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5,
[doi:10.18112/openneuro.ds003764.v1.0.5](https://doi.org/10.18112/openneuro.ds003764.v1.0.5). The paper cites no
version. This is the newest published one, and the first versions lack the events files and the raw behaviour.

Files. The archive's API lists this snapshot wrongly, so the file list comes from the snapshot's git tag, and
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/feng-2021/README.md; git diff HEAD --stat; sed -n '/verifications/,$p' attempts/zhu-2026-01.yaml | head -60; grep -n "verifications" -A60 $(git ls-files | grep -i 'attempt.*schema') | head -110; git ls-files | grep -i question | head
```

```
# Feng et al. (2021) from OpenNeuro ds003764

Tests the findings of [Feng et al. (2021)](https://doi.org/10.1016/j.neuroimage.2021.118565) on
[ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5: fMRI and behaviour of 60 adults who learned
four sound categories in six training blocks, 30 with an information-integration (II) and 30 with a rule-based (RB) structure.

| Claim | Outcome |
|---|---|
| Categorization accuracy rises from the first to the last training block in both groups (II learners 0.31 to 0.46, RB learners 0.28 to 0.45) | Reproduced |
| Accuracy depends on the training block in a linear mixed-effects analysis of both groups | Reproduced |
| Accuracy does not differ between II and RB learners, and the change over blocks does not differ between the groups | Reproduced |
| Response time increases over training blocks in general (1146 ms in block 1, 1200 ms in block 6) | Not reproduced |
| RB learners respond more slowly than II learners (1219 ms against 1155 ms) | Reproduced |
| The change of response time over blocks does not differ between the groups | Reproduced |
| The learners' response confusion patterns become more similar to the perceptual distances between the sounds over training, in both groups | Reproduced |
| The behavioural similarity to the perceptual distances does not differ between the groups, nor does its change over blocks | Reproduced |
| The perceptual dissimilarity matrices of the II and RB structures are correlated almost at the ceiling (r = 0.97) | Reproduced |
| II learners use information-integration strategies more than rule-based or random strategies | Partially reproduced (assumption) |
| RB learners use rule-based strategies more than information-integration or random strategies | Partially reproduced (assumption) |
| The groups differ in the strategies they use. II learners use II strategies, relative to RB and to random strategies, more than RB learners do, while the RB against random ratio doe
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,json,re,os,difflib
p='attempts/feng-2021-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
class D(yaml.SafeDumper): pass
o=yaml.dump(d,Dumper=D,width=105,sort_keys=False,allow_unicode=True)
print('\n'.join(list(difflib.unified_diff(s.splitlines(),o.splitlines(),lineterm='',n=0))[:40]))
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb')); C=nb['cells']; con={}
last=None
for c in C:
    t=''.join(c['source'])
    if c['cell_type']=='code':
        for tg in c.get('metadata',{}).get('tags',[]):
            if tg.startswith('claim:'): last=tg[6:]
    m=re.match(r'\*\*Result: (.*?)\.\*\*\s*(.*)',t,re.S)
    if m: con[last]=(m.group(1),m.group(2).strip())
print(len(con),[o['claim'] for o in d['outcomes'] if o['claim'] not in con])
for o in d['outcomes']:
    n=o.get('notes','').split(' Question for the authors')[0]
    if ' '.join(n.split())!=' '.join(con[o['claim']][1].split()): print('differs',o['claim'],o['outcome'],'->',con[o['claim']][0])
t=open(os.environ['TMPDIR']+'/dev/final.txt').read()
print(set(re.findall(r'extent needed for FWER 0.05: (\d+) voxels',t)))
print(sorted(set(re.findall(r'.*null datasets.*',t))))
print(re.findall(r'.*30,?110.*',t)[:3])
E
```

```
--- 
+++ 
@@ -6 +6 @@
-  version: "1.0.5"
+  version: 1.0.5
@@ -24,2 +24,2 @@
-- what: The AAL2 atlas, the ROI atlas the Methods cite (Rolls et al., 2015), for the region rule and the
-    ROI analysis. MD5 0a913bcc934dfa2d571b3f27e6bbf48d.
+- what: The AAL2 atlas, the ROI atlas the Methods cite (Rolls et al., 2015), for the region rule and the ROI
+    analysis. MD5 0a913bcc934dfa2d571b3f27e6bbf48d.
@@ -27,2 +27,2 @@
-- what: The MNI152NLin2009cAsym template at 2 mm with its tissue priors and brain mask, for normalization
-    and segmentation. The five files are pinned by MD5 in ds003764.py.
+- what: The MNI152NLin2009cAsym template at 2 mm with its tissue priors and brain mask, for normalization and
+    segmentation. The five files are pinned by MD5 in ds003764.py.
@@ -30,2 +30,2 @@
-- what: The git mirror of the snapshot, for its file list, checksums and small text files. The archive's
-    API lists this snapshot wrongly. The images and tables are read from the archive.
+- what: The git mirror of the snapshot, for its file list, checksums and small text files. The archive's API
+    lists this snapshot wrongly. The images and tables are read from the archive.
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/record.py <<'E'
import yaml,json,re
p='attempts/feng-2021-01.yaml'; d=yaml.safe_load(open(p).read())
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb')); con={}; last=None
for c in nb['cells']:
    t=''.join(c['source'])
    if c['cell_type']=='code':
        for tg in c.get('metadata',{}).get('tags',[]):
            if tg.startswith('claim:'): last=tg[6:]
    m=re.match(r'\*\*Result: (.*?)\.\*\*\s*(.*)',t,re.S)
    if m: con[last]=(m.group(1).replace(' ','_'),' '.join(m.group(2).split()))
def one(s): return ' '.join(s.split())
O={o['claim']:o for o in d['outcomes']}
old={k:v['outcome'] for k,v in O.items()}
for k,o in O.items():
    q=re.search(r' (Question for the authors.*)$',one(o.get('notes','')))
    o['notes']=con[k][1]+(' '+q.group(1) if q else ''); o['outcome']=con[k][0]
O['outlier-scans']['measured']=[0.91,0.92,0.89]
O['fig4c-ii-brain-behaviour']['measured']=[0.137,0.473,0.377,0.409]
def dev(ids,start,new,n=None):
    k=0
    for i in ids:
        for j,x in enumerate(O[i]['deviations']):
            if x.startswith(start): O[i]['deviations'][j]=one(new); k+=1
    assert k==len(ids),(start,k)
for o in O.values(): o['deviations']=[x.replace('30,116','30,110') for x in o.get('deviations',[])] or o.get('deviations')
roi=['fig3c-roi-main-effect-block','fig3c-roi-interaction','fig3c-roi-no-group-effect']
dev(roi,'Assumed the mixed model','''Assumed the mixed model with an intercept per participant for the ROI ANOVAs. The paper names it for the
behaviour, where it gives the printed F values exactly, and it has the paper's 348 residual degrees of freedom. An ANOVA
with group and block cells only has the same degrees of freedom and gives another outcome; it is shown, as is a mixed model with the
block as a number.''')
dev(['fig3b-feedback-group-by-block'],'Assumed a linear contrast','''Assumed the weights of the contrast with 1 degree of freedom. The deposited map's threshold is
that of such an F test, but the weights are not given. A line, the learning curve and four other contrasts are shown beside the F test with 5
degrees of freedom, which finds 3 of 9 regions. The outcome is set by that F test and by what is left of the line at the extent the permutations ask for.''')
F4=['fig4a-rsa-main-effect-block','fig4a-rsa-interaction']
dev(F4,'The deposited maps of these effects','''The deposited maps of these effects have 1 degree of freedom, with weights that are not given. A line and other
contrasts over the five windows are shown beside the F test with 4 degrees of freedom.''')
for i in F4+['fig4a-rsa-main-effect-group']:
    O[i]['deviations'].append('An RDM over the 80 trials (O7b) and single blocks (O6d) are shown as variants.')
perm='''Cluster p values are from random-field theory, as in SPM. Null datasets made by permutation are shown beside them and decide no outcome.'''
for i in ['sound-activation-no-group-difference','fig4a-rsa-main-effect-block','fig4a-rsa-main-effect-group','fig4a-rsa-interaction','rsa-slope-ii-faster','fig5a-ii-increasing','fig5a-ii-no-other-pattern','fig6a-rb-decreasing','fig6b-rb-inverted-u','fig6c-rb-increasing']:
    O[i]['deviations'].append(perm)
O['fig3b-feedback-group-by-block']['deviations'].append('''Cluster p values are from random-field theory, as in SPM. Null datasets made by permutation are shown beside them.''')
B4=['fig4b-rsa-profiles','fig4c-ii-brain-behaviour','fig4c-ii-correlation-grows','fig4c-rb-no-brain-behaviour']
dev(['fig4b-rsa-profiles'],'Assumed reading (b) of O10','''Both readings of O10 are shown and differ. One neural RDM from the voxels of the region (b) is how the Methods (stRSA,
paragraph 3) describe the ROI-based RSA, and gives the signs in both regions. The mean over spheres (a) gives them in one. The claim is taken as partial because the
second region rests on the reading.''')
dev(B4[1:],'Assumed reading (b) of O10','''Both readings of O10 are shown and differ. The criterion of the II claim takes any one combination of readings, and
the one that supports it is the mean over spheres (a) with the log RDM, the same blocks and Pearson's r. The RB claim is judged on the same one. One neural RDM per region (b), which the
Methods (stRSA, paragraph 3) describe, is shown.''')
dev(B4,'Assumed as regions','''Assumed as regions the two clusters of the deposited interaction map (derivatives/Brain_maps, Figure 4A), since no cluster survived
here. They were chosen on these participants for this effect, which favours the claims. 9 mm spheres on the paper's peaks, chosen the same way, and the whole AAL2 regions, which were not, are shown.''')
S=['fig3a-ii-learners-use-ii-strategies','fig3a-rb-learners-use-rb-strategies','fig3a-strategy-group-difference']
dev(S,'Assumed the form of the models','''Assumed the form of the models, whose diagrams are in Figure S3 (not supplied). The unidimensional models take the
response orders of the category means, and the minimum distance model fixes three of its eight coordinates so that it has the six parameters of the Methods. Versions with
the unit fixed the same way in both groups and with five parameters, as in the deposited table, are shown and change no outcome.''')
for j,x in enumerate(O[S[0]]['deviations']):
    if x.startswith('Assumed the normalized'): O[S[0]]['deviations'][j]=x+' The BIC values of the deposited fits agree with it and not with the log space.'
# findings
f=d['findings']
def fi(start):
    m=[x for x in f if one(x['statement']).startswith(start)]; assert len(m)==1,start; return m[0]
fi('The deposited stRSA maps are')['statement']=one('''The deposited stRSA maps are thresholded at 60 or 80 voxels at p 0.005 and are described as cluster-level FWER 0.05.
By random-field theory the extents needed are 234 (two groups), 341 (II) and 281 (RB) voxels at the smoothness found here, and 23 to 80% of null datasets made by permutation have a cluster of the
deposited extent in the tests of blocks, interaction and patterns. Smoothness of the authors' own maps could differ, but not all of the deposited clusters reach the extents needed here.
Which correction and which mask gave the extents of 60, 70 and 80 voxels?''')
fi('The flexible factorial and')['statement']=one('''The flexible factorial and the F(1,348) of the behavioural and ROI tests put the group effect of 60 participants on hundreds
of residual degrees of freedom. In the factorial of the images its error is not one between participants. With the group labels permuted, a model with a subject factor passes a false
group cluster in every null dataset for the sound activation and in 70% for the stRSA maps. For the sound activation the data give nine group clusters where a t-test on participants' means finds
none, although the paper reports no group effect there.''')
x=fi('The deposited table of strategy fits'); x['statement']=one(x['statement'])+' By their BIC values the two are the two temporal orders used here.'
fi('Which contrasts are the effects')['statement']=one('''Which contrasts are the effects of block and the interactions of Figures 3B and 4A? The deposited maps have thresholds of
F(1,290) and F(1,232), so 1 degree of freedom, while the text describes ANOVA effects with 5 and 4. For Figure 3B the F test with 5 finds 3 of 9 regions, a line or the learning curve
finds 9, and other contrasts 3 to 5, so the weights decide the count.''')
fi('Which model and error term')['statement']=one('''Which model and error term gave the F(5,348) and F(1,348) of the ROI ANOVAs of Figure 3C? A mixed model with an intercept per
participant is assumed, as it gives the printed F values of the behaviour. A model with group and block cells only has the same degrees of freedom and gives other outcomes for three claims.''')
fi('For Figures 4B and 4C')['statement']=one('''For Figures 4B and 4C, is the model fit of a region one neural RDM from its voxels, as the Methods describe the ROI-based RSA, or the mean of
the searchlight map over it? Which voxels form the regions, over which blocks is accuracy taken, and is r Pearson's or Spearman's? One RDM per region gives the profiles of Figure 4B and little of Figure 4C;
the mean over spheres gives more of Figure 4C in II learners and a correlation in RB learners too.''')
x=fi('In which stimulus space'); assert 'The normalized space is assumed.' in one(x['statement'])
x['statement']=one(x['statement']).replace('The normalized space is assumed.','The normalized space is assumed, and the deposited BIC values agree with it.')
f.append({'kind':'other','about':'paper','statement':one('''The contrasts with 1 degree of freedom over the blocks (Figures 3B and 4A) are tested on an error pooled over blocks and
participants, which is too small for them here. With the group labels permuted, or the changes over blocks flipped at random, random-field theory at cluster FWER 0.05 passes a false cluster
in 20 to 27% of null datasets. A test on one contrast value per participant would not have this problem.'''),'notebook':'reproduce_feng_2021.ipynb','output':'claim:fig3b-feedback-group-by-block'})
# verifications
rep=open('transcripts/feng-2021/verifier-1-report.md').read(); V={}
for m in re.finditer(r'^\| ([\w-]+) \| (\w+) \| (.*?) \|$',rep,re.M):
    if m.group(1) in O: V[m.group(1)]=(m.group(2),re.sub(r'\*\*','',m.group(3)))
assert len(V)==39
for k,v in V.items(): assert v[0]==O[k]['outcome'],k
X={}  # further words of the report
def add(ids,t):
    for i in ids: X[i]=X.get(i,'')+' '+one(t)
add([roi[0]],'(B1) The paper does not name the ROI model. Both were run, so the choice must be stated as decisive. The block effect drops to not reproduced under cells-only with a no-response regressor.')
add([roi[1]],'(B1) The interaction drops from partially to not reproduced under cells-only. (B8) The numeric-block mixed model is also missing.')
add([roi[2]],'(B1) The paper does not name the ROI model. Both were run, so the choice must be stated as decisive.')
add(['fig3b-feedback-group-by-block'],'(B2) The linear weights are the author\'s assumption. The deposited headers support a 1-df test but not these weights. fig3b goes from at most 4/9 to 9/9 on this choice.')
add([F4[0]],'(B2) The linear weights are the author\'s assumption. (B8) O7b (80 × 80 RDM) and O6d (single blocks) were not run, and O8b is not mentioned.')
add(['sound-activation-no-group-difference'],'(B3) It tests a between-participant effect against within-participant error. In a null simulation with a participant effect it gave false clusters in 49 of 53 datasets; the two-sample test gave 0 of 53. The clusters are therefore probably an artefact of the paper\'s model, though the criterion asks for that model.')
add(['fig4a-rsa-main-effect-group'],'(B3) The t-test still finds one left cluster (420 voxels, p = 0.023, peak in PostCG). (C) A region-rule row for the t-test would show whether it reaches L.PreCG and L.IPL.')
add(['fig4b-rsa-profiles'],'(B4) Regions come from the authors\' deposited clusters or from spheres on their peaks. Both were selected for this interaction in the same participants, so the profile signs are biased toward the claim.')
add(B4[1:],'(B4) The regions were selected for this interaction in the same participants.')
add([S[0]],'(B5) The model forms are assumed because Figure S3 was unavailable. Only 69-73% of winning classes agree with the deposited fits. (C) A cross-table of winning models against the deposited ones, and a five-parameter MDC variant, would locate the disagreement.')
add([S[1]],'(B5) The deposited table has no six-parameter MDC; its "Grid/SPC" has five. The notebook\'s MDC wins 42 of 180 RB blocks, where the paper has only 14 II strategies in total. The MDC\'s fixed unit also depends on the learner\'s group.')
add([S[2]],'(B5) The model forms are assumed because Figure S3 was unavailable.')
add(['figs4b-feedback-valence-striatum'],'(B6) The complete mask has the putamen at 0.34-0.39.')
add(['fig4a-rsa-interaction'],'(B7) The cluster formula follows SPM but was conservative in 205 null simulations. The deposited extents of 60 and 80 voxels gave a cluster in 25-46% of null maps, so they are not FWER 0.05 at this smoothness. (B8) O7b and O6d were not run.')
add(['rsa-slope-ii-faster'],'(B7) The empirical 5% extents were about 20-30% smaller than the ones used. No target region would pass with that correction in the main readings.')
add(['rdm-ii-rb-correlation'],'(B9) The authors\' script, the deposited RDMs and r = 0.97 all point to raw frequencies. Both were run.')
add(['fig3c-direction-of-change'],'(B10) The axis label "% signal" is wrong. The unit-event regressor peaks at 0.030, so the betas are about 34 times percent signal change.')
add(['figs4a-feedback-activation'],'(B11) Normalization is a custom registration, not SPM12. It could still contribute to the failed searchlight claims. (C) Overlays or Dice values would have allowed a check of the registration.')
add(['figs5b-sound-activation-decreases-ii'],'(B12) One overlapping voxel counts as found. No listed peak lies in STG or SMG, so the STG hit may be spill-over from middle temporal clusters. (C) The number of overlapping voxels per region would show which hits rest on a few voxels.')
add(['outlier-scans'],'(C) Separate counts for intensity and movement per participant would help.')
add(['fig5a-ii-increasing'],'(B6) The complete mask keeps 30,116 of 68,870 voxels. (C) The share of each deposited cluster inside the complete and 54+ masks, and the statistic at each Table 1 peak, would show whether failures come from coverage or from weak effects.')
add(['fig6a-rb-decreasing','fig6b-rb-inverted-u','fig6c-rb-increasing'],'(C) The share of each deposited cluster inside the masks would show whether failures come from coverage or from weak effects.')
add(['rt-increases-over-blocks'],'(Claims file) Its O3 readings omit the "RT 0 for no response" treatment that yields the paper\'s RT numbers (F = 3.406 and 4.578). No misreading that changes an outcome was found.')
R={k:'No change.' for k in O}
R.update({
'rt-increases-over-blocks':'No change of outcome. The RT 0 variant was already shown and is in the conclusion and in a finding. The claims file does not misread the paper here, so no question was filed.',
'accuracy-main-effect-block':'No change of outcome. The section now also shows that a model with group and block cells only gives F = 13.48 and not the paper\'s 26.64, which supports the mixed model for the ROI analysis too.',
'accuracy-no-group-difference':'No change of outcome. A model with cells only gives F = 4.98 for the group, not the paper\'s 1.434, which supports the mixed model for the ROI analysis too.',
'rdm-ii-rb-correlation':'No change. The log RDM stays the main one because the Methods name it. The raw RDM is shown beside it throughout, and the mismatch is a finding.',
S[0]:'''No change of outcome. Added a cross-table of the winning models, a comparison of BIC with the deposited fits, and variants of the minimum distance model with the unit fixed the same way in both groups and with five
parameters. The deposited BIC values support the normalized space and the two unidimensional models used here. II stays the most frequent under the variants (76 to 86 blocks).''',
S[1]:'''No change of outcome. The cross-table shows that the minimum distance model wins 22 RB learner blocks that the deposited table gives to the optimal rule-based model. The five-parameter version and a unit fixed the same way
in both groups leave 49 and 51 II strategies in place of 52, so neither choice explains the gap. The conclusion says so.''',
S[2]:'No change of outcome. The regression was repeated with the variants of the minimum distance model and the first two coefficients hold in all.',
'outlier-scans':'''No change of outcome. Added separate counts of intensity and movement outliers, per scan and per participant. Intensity makes most of them (0.80% of scans, against 0.08% for movement only). The paper's value would need a movement
threshold of 0.37 mm.''',
'figs4a-feedback-activation':'''No change of outcome. Added overlays of EPI, T1 and template for six participants and Dice values for all. Mean Dice is 0.72 for gray matter, 0.80 for white matter and 0.93 for the EPI brain, and even over groups. The substituted
normalization stays listed as a deviation.''',
'figs4b-feedback-valence-striatum':'No change of outcome. The conclusion already says that about a third of the putamen is inside the complete mask.',
'fig3b-feedback-group-by-block':'''Changed from reproduced to partially_reproduced. The F test with five degrees of freedom now decides together with the check by permutation, not the line alone. Six other contrasts, weights fitted to the deposited F values and null
datasets with permuted group labels were added. The weights cannot be recovered (best correlation 0.18), and 20% of null datasets pass with the line. At the extent the permutations ask for five of nine regions are left. The false
clusters are a new finding.''',
roi[0]:'''No change of outcome. The conclusion now states that the choice of model is decisive and what cells-only gives. The mixed model stays the main one because it gives the paper's F values for the behaviour exactly, which cells-only does not. The model with a numeric
block was added, and there the STG and IPL pass.''',
roi[1]:'''No change of outcome. The conclusion now states that the choice of model is decisive. The model with a numeric block was added, and there all five regions pass, but the paper's five degrees of freedom make the block a factor.''',
roi[2]:'''No change of outcome. The conclusion now states that the choice of model is decisive and why the mixed model is used. It gives the paper's F values for the behaviour, and its group test uses the variation between participants.''',
'fig3c-direction-of-change':'Corrected the axis label to arbitrary units. The peak of the regressor (0.030) is printed, and the conclusion gives the factor of 34 to percent signal change. Outcome unchanged.',
'figs5b-sound-activation-decreases-ii':'''No change of outcome. The number of overlapping voxels is now printed for every region hit. SMG/IPL/PreCG rests on 125 voxels, the STG on 6 of a cluster that peaks in the right middle temporal gyrus. The conclusion says that this part
may be spill-over.''',
'figs5cd-sound-activation-rb':'No change of outcome. With the voxel counts now printed, the conclusion adds that the dorsal medial prefrontal part rests on 8 to 13 voxels.',
'sound-activation-no-group-difference':'''No change of outcome, since the criterion asks for this model. Null datasets with permuted group labels were added and agree with the verifier's simulation. With a subject factor every one has a false cluster, and 99.6% without. No
cluster is left at the permutation extents. The conclusion and the finding now say that the clusters are not evidence of a group difference.''',
F4[0]:'''No change of outcome. Added the RDM over 80 trials, single blocks, other weights and a check by permutation. The raw RDM over 80 trials with a line finds five of nine, the only reading to reach half. Under that contrast 27% of null datasets pass, and at the permutation
extent nothing of the main reading is left, so the claim stays not reproduced. For O8b, the mean sphere of radius 3 has 90.6 voxels, so it is the same reading as O8a, and the notebook now says so.''',
'fig4a-rsa-main-effect-group':'''No change of outcome. The region rule was run on the t-test. Its cluster (424 voxels in the final run) has 76 voxels in the left PreCG and 23 in the left IPL, so it reaches both, and 2.0% of null datasets have one as large. The conclusion now rests on
this test as well, and says that the ANOVA's cluster is not unusual under permuted labels (17%).''',
'fig4a-rsa-interaction':'''No change of outcome. Added the RDM over 80 trials, single blocks, other weights and a check by permutation. None gives a surviving cluster in either region. In the permutations 67% of null datasets have a cluster of 80 voxels, more than in the verifier's
simulation. The finding on the extents now gives these shares.''',
'fig4b-rsa-profiles':'''Changed from reproduced to partially_reproduced, since the second region rests on the reading. The whole AAL2 regions, which were not chosen on these data, were added. The left STG keeps both signs there, and the left IFG has a positive slope in RB learners. The
conclusion says that the other regions favour the claim.''',
'rsa-slope-ii-faster':'No change of outcome. The permutation extent was added (197 voxels, against 301 by random-field theory). The largest cluster has 97 voxels in the final run, so none passes.',
B4[1]:'''Changed from not_reproduced to partially_reproduced. The criterion counts any combination of readings, and the first version judged one neural RDM per region alone. The measured values are now those of the mean over spheres. The whole AAL2 regions were
added and give the same three significant correlations.''',
B4[2]:'''No change of outcome. The conclusion now gives both readings and the whole AAL2 regions, where the correlation grows in both regions under every reading. The outcome stays partial because in the deposited cluster the IFG depends on the reading.''',
B4[3]:'''Changed from reproduced to not_reproduced. The claim is now judged on the reading that supports the claim about II learners. In the final run one correlation of the single-RDM log reading also falls just below 0.05 (IFG, blocks 1-2, r = -0.367, p = 0.046), where the
first run had p = 0.051. The conclusion says that it is at the threshold.''',
'fig5a-ii-increasing':'''No change of outcome. Added a section on coverage, with the share of each deposited cluster inside both masks and the statistic at each peak of Table 1. The complete mask holds 56 to 82% of the voxels of each deposited stRSA map, and inside it only 2% of those of Figure 5A
pass p 0.005, so the effect is weak where it can be tested. With the RDM over 80 trials added, three of 24 combinations reach four or five of seven regions.''',
'fig5a-ii-no-other-pattern':'No change of outcome. The conclusion already says that the absence is weak evidence. A check by permutation was added.',
'fig6a-rb-decreasing':'No change of outcome. The coverage section shows that the left middle occipital cortex is poorly covered (37%) and that the effect is weak elsewhere. By permutation 39% of null datasets have a cluster of 60 voxels.',
'fig6b-rb-inverted-u':'No change of outcome. The coverage section shows that the right IPL/SPL is poorly covered (40%). At the permutation extent (284 voxels) nothing survives on the main reading.',
'fig6c-rb-increasing':'No change of outcome. The coverage section shows that the right IPL is poorly covered (29%). The permutation extent (290 voxels) changes nothing.',
})
res=[]
for k in O:
    res.append({'claim':k,'agrees':old[k]==V[k][0],'outcome':V[k][0],'reason':one(V[k][1]+X.get(k,'')),'response':one(R[k])})
assert [r['claim'] for r in res if not r['agrees']]==['fig3b-feedback-group-by-block','fig4b-rsa-profiles','fig4c-ii-brain-behaviour','fig4c-rb-no-brain-behaviour'],'run once from the original'
d['verifications']=[{'date':'2026-12-31','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':one('''The first executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's full text. The verifier tested rdm_fit, lss, lme and roi_anova on synthetic data,
simulated null datasets for the cluster correction and the group test, compared the snapshot's file list with the git tag, and read the authors' script stRSA_sl_LSS.m. It downloaded no imaging data. Its report is
transcripts/feng-2021/verifier-1-report.md.'''),'results':res}]
o=yaml.safe_dump(d,width=104,sort_keys=False,allow_unicode=True).replace('version: 1.0.5\n','version: "1.0.5"\n')
open(p,'w').write(o)
E
git checkout -q -- attempts/feng-2021-01.yaml 2>/dev/null; python3 $TMPDIR/dev/record.py && git diff --stat && python tools/entry.py check entries/feng-2021; grep -nP '—|\brather\b' -i attempts/feng-2021-01.yaml entries/feng-2021/*.{md,py,yaml,ipynb} | cut -c1-200
python3 - <<'E'
import yaml
from collections import Counter
d=yaml.safe_load(open('attempts/feng-2021-01.yaml')); print(Counter(o['outcome'] for o in d['outcomes']),type(d['datasets'][0]['version']),max(len(o['notes']) for o in d['outcomes']))
E
F=$TMPDIR/dev/final.txt; grep -nE "13\.4|4\.97|34 |0\.0296|90\.6|Dice" $F | head -20; grep -n "O8b\|90\.6" entries/feng-2021/reproduce_feng_2021.ipynb | cut -c1-200
```

```
attempts/feng-2021-01.yaml                  | 1339 ++++++++++++++++++---------
 entries/feng-2021/README.md                 |   17 +-
 entries/feng-2021/behaviour.py              |   20 +-
 entries/feng-2021/entry.yaml                |    2 +-
 entries/feng-2021/groupstats.py             |   43 +-
 entries/feng-2021/imaging.py                |   31 +-
 entries/feng-2021/reproduce_feng_2021.ipynb |  341 +++++--
 7 files changed, 1239 insertions(+), 554 deletions(-)
0 error(s)
Counter({'reproduced': 18, 'partially_reproduced': 11, 'not_reproduced': 10}) <class 'str'> 1254
27:  mean over participants of the voxels per sphere: 90.6 ; by squared radius in voxels: {8: 70.3, 9: 90.6, 10: 106.8}
34:Dice with the template, gray matter of the T1, from intensity alone: mean 0.72, range 0.68 (sub-55) to 0.76
35:Dice with the template, white matter of the T1, from intensity alone: mean 0.80, range 0.78 (sub-40) to 0.81
36:Dice with the template, brain mask of the mean EPI, inside its field of view: mean 0.93, range 0.90 (sub-23) to 0.95
37:Dice by group, gray matter: II 0.720, RB 0.722; EPI: II 0.937, RB 0.931
38:rows: T1 and mean EPI, axial at z = 16 mm, then sagittal at x = 39 mm; the line is the template's gray matter at 0.5; the first two columns are the participants with the lowest Dice of gray matter and of EPI
212:col_0  BRF  CC  CC*s  CC*t  CCopt  ERF  LC  LCopt  MDC  UCs34  UCt12  UCt21
224:  Three Criteria Length 34          22 blocks: normalized space  -0.55 [-1.75, +0.67]; log space  -0.55 [-1.75, +0.67]
229:  the other order, for Three Criteria Length 32: 2134  +6.33 [+2.82, +11.25] ; for Length 34: 1234  +2.44 [-1.15, +4.93]
233:                                 BRF  CC*s  CC*t  CCopt  ERF  LC  LCopt  MDC  UCs3412  UCt1234  UCt2134
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 176,190p entries/feng-2021/reproduce_feng_2021.ipynb
cd $TMPDIR/dev && python3 - <<'E'
s=open('record.py').read()
for a,b in [("The section now also shows that a model with group and block cells only gives F = 13.48","The ROI section now also shows that a model with group and block cells only gives F = 13.48 here"),
("No change of outcome. A model with cells only gives F = 4.98 for the group, not","No change of outcome. The ROI section shows that a model with cells only gives F = 4.98 for the group here, not"),
("A line, the learning curve and four other contrasts are shown","A line, the learning curve and several other contrasts are shown"),
("Six other contrasts, weights fitted","Other contrasts, weights fitted")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open('record.py','w').write(s)
E
cd - >/dev/null; git checkout -q -- attempts/feng-2021-01.yaml && python3 $TMPDIR/dev/record.py && python tools/entry.py check entries/feng-2021; cp -r executed/feng-2021 $TMPDIR/dev/prev_exec; date -u; python tools/entry.py all entries/feng-2021 2>&1 | tail -8; date -u
```

```
"source": [
    "The sounds start in the silent gap after each acquisition, as the paper describes. Shifting the events shows that\n",
    "the images and the events share a clock: auditory cortex follows the sounds and occipital cortex the feedback\n",
    "best at a shift of 0 on average. The deposited behaviour table and the events files agree in full, and no\n",
    "recording is deposited twice. Registration is even over the groups and participants. The\n",
    "gray and white matter of the normalized T1, cut by intensity alone, overlap the template's with a Dice of about 0.72 and 0.80, and\n",
    "the EPI's own brain mask with 0.93. The outlines show no participant with a gross misfit. A radius of 3 voxels gives a mean of 90.6\n",
    "voxels per sphere, the paper's 90, and the next smaller and larger spheres do not, so both readings of the radius (O8) are the same.\n",
    "The complete mask loses much of the pallidum, superior parietal cortex, temporal\n",
    "poles and putamen, which limits what can be found there."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c008",
0 error(s)
Thu Dec 31 22:10:50 UTC 2026
Installed kernelspec registry-feng-2021 in executed/feng-2021/.venv/share/jupyter/kernels/registry-feng-2021
0 error(s)
pass  reproduce_feng_2021.ipynb  (1058 s)
[... 1 more lines not kept]
```

**Agent**

Passed. Next: compare this run's printed numbers with the previous run and re-check the conclusions.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os,re,difflib,glob
def L(p):
    nb=json.load(open(p)); r={}
    for c in nb['cells']:
        if c['cell_type']=='code':
            r[c['id']]=''.join(''.join(o.get('text',''))if 'text' in o else ''.join(o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[])).splitlines()
    return r,[o for c in nb['cells'] for o in c.get('outputs',[]) if o['output_type']=='error' or o.get('name')=='stderr']
n='reproduce_feng_2021.ipynb'
a,_=L(os.environ['TMPDIR']+'/dev/prev_exec/'+n); b,e=L('executed/feng-2021/'+n)
print('errors/stderr',len(e))
k=0
for i in b:
    for l in difflib.unified_diff(a.get(i,[]),b[i],lineterm='',n=0):
        if l[:2] not in('--','++','@@'): k+=1; print(i,l[:210]) if k<70 else None
print(k)
E
sed -n 1,30p $TMPDIR/dev/chk.py; git status --short | grep -v '^??'
```

```
errors/stderr 0
c005 -60 participants in 10.3 min; largest process 1.5 GB
c005 +60 participants in 10.2 min; largest process 1.5 GB
c153 -notebook time 18 min
c153 +notebook time 17 min
4
import json,re,base64,os
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb')); out=""; T=os.environ['TMPDIR']+'/dev/'
allo=[]
for c in nb['cells']:
    if c['cell_type']=='code':
        t=""
        for o in c['outputs']:
            if o['output_type']=='stream': t+="".join(o['text'])
            elif 'image/png' in o.get('data',{}): open(T+c['id']+'.png','wb').write(base64.b64decode(o['data']['image/png']))
            if o['output_type']=='stream' and o['name']=='stderr': print("STDERR",c['id'],"".join(o['text'])[:300])
        out=t if c['id'] not in('fig3b-weights','outlier-counts') else out+t; allo.append((c['id'],t))
    else:
        s="".join(c['source'])
        if s.startswith('**Result') or c['id'].endswith('-text') or c['id'] in('c007','c083'):
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
git diff HEAD -- entries/feng-2021/imaging.py | grep '^[-+]'; (python3 $TMPDIR/dev/chk.py > $TMPDIR/dev/chk.out; grep -cE '^==' $TMPDIR/dev/chk.out; grep -A8 -E '== (c073|c131|c134|c137|c145)$' $TMPDIR/dev/chk.out | cut -c1-140) & (timeout 900 python -m pytest -q tests/test_readme_row.py tests/test_run_entry.py tests/test_protocol_pin.py 2>&1 | tail -4) & wait
python tools/entry.py check entries/feng-2021; python tools/entry.py hash entries/feng-2021; grep -o '"hash": "[^"]*"' executed/feng-2021/.clean-run.json
python3 - <<'E'
import yaml,re,json
d=yaml.safe_load(open('attempts/feng-2021-01.yaml')); r=open('entries/feng-2021/README.md').read()
rows=[l.split('|')[-2].strip() for l in r.splitlines() if l.startswith('| ')][1:]
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb')); s=[''.join(c['source']) for c in nb['cells'] if c['id']=='c155'][0]
for o,x in zip(d['outcomes'],rows):
    w=o['outcome'].replace('_',' ')+(' (assumption)' if o.get('assumed') else '')
    if x.lower()!=w or f"| {o['claim']} | {w} |" not in s: print('MISMATCH',o['claim'],x,w)
print(len(rows),len(d['outcomes']),len(d['verifications'][0]['results']),len(d['findings']))
E
git ls-files -m; git diff HEAD | grep '^+' | grep -niP '—|\brather\b' | head
```

```
--- a/entries/feng-2021/imaging.py
+++ b/entries/feng-2021/imaging.py
-  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a).
+  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a). Radius 3 is also the radius whose mean count is nearest the
+  paper's 90 (O8b), which subject() checks against 8 and 10 as the squared radius. Two readings are returned beside it:
+  all 80 trials of a window with the perceptual RDM repeated, same-sound pairs at distance 0 (O7b), and single blocks
+  in place of windows (O6d).
+import pandas as pd
-    o = np.zeros_like(P); o[:, b] = post*np.minimum(P[:, b].sum(0), 1); return o, mu
+    o = np.zeros_like(P); o[:, b] = post*np.minimum(P[:, b].sum(0), 1); return o, mu, X/B
+def ball_volume(q): g = np.indices((7, 7, 7))-3; return ((g**2).sum(0) <= q).astype(int)
-    g2=grid(tp["sh"],tp["a"]); t2=tri(T,ap(np.linalg.inv(aT)@A,us(g2))).reshape(tp["sh"]); post,mu=segment(t2,tp["P"])
+    g2=grid(tp["sh"],tp["a"]); t2=tri(T,ap(np.linalg.inv(aT)@A,us(g2))).reshape(tp["sh"]); post,mu,t2=segment(t2,tp["P"])
+    # agreement with the template, from intensity alone (no tissue prior): gray and white matter cut midway between the class means
+    b2=tp["P"].sum(0)>.5; cut=(mu[2]+mu[0])/2,(mu[0]+mu[1])/2; dice=lambda a,b: float(2*(a&b).sum()/(a.sum()+b.sum()))
+    dg,dw=dice(b2&(t2>cut[0])&(t2<cut[1]),b2&(tp["P"][0]>.5)),dice(b2&(t2>=cut[1]),b2&(tp["P"][1]>.5))
+    # normalized mean EPI, and its own brain mask (intensity) against the template's inside the EPI's field of view
+    me=np.mean([r[...,::8].mean(3) for r in runs[:1]],0).astype("f4"); em=ndi.binary_fill_holes(ndi.binary_opening(prep_epi(me)>.3)); view=tri(np.ones(me.shape,"f4"),c3)>.5
+    de=dice((tri(em.astype("f4"),c3)>.5)&view,(tp["bm"]>.5)&view); look=[tri(me,c3).reshape(GSH),tri(ndi.gaussian_filter(T,1.),ap(np.linalg.inv(aT)@A,us(GX3))).reshape(GSH)]
+    W80=np.stack([np.concatenate([tt[w],tt[w+1]]) for w in range(5)]); M80=np.stack([rdm[k] for k in ("log80","raw80")]).astype("f4"); z8
[... 38 more lines not kept]
```

**Agent**

The round 1 revision of `feng-2021-01` is finished. All 39 outcomes now match the verifier's: 18 reproduced, 11 partially reproduced and 10 not reproduced. The full run and the entry check both passed with 0 errors. A second full run gave the same numbers apart from timings, and nothing is committed.

**Outcomes changed**

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3b-feedback-group-by-block` | reproduced | partially reproduced | The five-degree F test finds 3 of 9 regions. The straight-line contrast finds all 9, but its weights were my assumption and 20% of null datasets pass it. |
| `fig4b-rsa-profiles` | reproduced | partially reproduced | In the left IFG the result depends on how the region's fit is computed. |
| `fig4c-ii-brain-behaviour` | not reproduced | partially reproduced | The criterion accepts any combination of readings, and one supports three of the four correlations. |
| `fig4c-rb-no-brain-behaviour` | reproduced | not reproduced | Under that same reading, RB learners also show a significant correlation (r = 0.429, p = 0.018). |

**Added**
- **Cluster correction:** null datasets made by permutation. They show that the group clusters for sound activation are not evidence of a group difference.
- **Regions:** voxel counts for every region hit, coverage of the deposited clusters, and whole-atlas regions for Figures 4B and 4C.
- **Readings not run before:** the 80-trial RDM, single blocks, and the ROI model with block as a number.
- **Other checks:** registration overlays and Dice values, separate intensity and movement outlier counts, and a comparison of the strategy models with the deposited fits.
- **New finding:** the paper's one-degree contrasts over blocks give false clusters in 20 to 27% of null datasets.

**Corrected**
- The "% signal" axis label now says arbitrary units.
- The ROI conclusions now say that the choice of model decides the outcome.
- Notes, deviations, findings and the README follow the final numbers.

**Not done, and why**
- **Supplement:** Figures S1 to S6 are still unavailable, so the strategy model forms remain assumed.
- **Main analyses kept:** the log RDM stays because the Methods name it, and the sound-activation group test stays because the criterion asks for it. The alternatives are shown beside them.
- **Normalization:** it is still my substitute for SPM12, listed as a deviation.
- **Question file:** none was written, because the verifier found no misreading that changes an outcome.
- **Repository tests:** I could not run them because `pytest` is not installed here. I changed nothing in `tools/`.

**For round 2:** one RB correlation in the single-RDM reading sits right at the threshold. It was p = 0.051 in the first run and is 0.046 now, and the conclusion says so. The outcome does not depend on it.

## End of run

74 turns, 77 minutes, $6.76 at API prices, result: success.
