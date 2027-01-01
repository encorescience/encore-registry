# oosterwijk-2017 · verifier-2 · run 53099426532

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; cat round-1-report.md; f=$(ls *.yml *.yaml *.json 2>/dev/null); for i in $f README.md; do echo "=== $i"; cat $i; done
```

```
<persisted-output>
Output too large (191.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/1fead8c6-b01e-4e32-9c98-10efcd4bd6ee/tool-results/b8ojz009y.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner   4391 Jan  1 07:27 ./README.md
-rw-r--r-- 1 runner runner 114171 Jan  1 07:27 ./oosterwijk-2017-01.yaml
-rw-r--r-- 1 runner runner  62876 Jan  1 07:27 ./oosterwijk-2017.yaml
-rw-r--r-- 1 runner runner  81043 Jan  1 07:27 ./optimization_set.ipynb
-rw-r--r-- 1 runner runner 589487 Jan  1 07:41 ./paper/10.1093-scan-nsx037.supp-nsx037_supp.docx
-rw-r--r-- 1 runner runner  48993 Jan  1 07:41 ./paper/10.1093-scan-nsx037.txt
-rw-r--r-- 1 runner runner  13481 Jan  1 07:27 ./round-1-report.md
-rw-r--r-- 1 runner runner  48402 Jan  1 07:27 ./sharedstates.py
-rw-r--r-- 1 runner runner 801298 Jan  1 07:27 ./standard_space_maps.ipynb
-rw-r--r-- 1 runner runner 285227 Jan  1 07:27 ./within_subject_decoding.ipynb
**Basis.** I read all three notebooks with their outputs, `sharedstates.py`, the claims file (33 claims), the paper and its supplement. I queried the OpenNeuro API for the file list, README and small metadata files. I also read the authors' linked code and FSL's `smoothest.cc`.

I ran these helper functions on synthetic data, and all behaved as intended:
- `shift_time`, `glm`, `flame1`, `smoothness`/`clusters` and `ovo_weights`.
- `mvpa` on pure noise: recall was about 0.35 (SE 0.01), so there is no sign of leakage.

[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +25 round-1-report.md; cat README.md
```

```
| figs6-cross-scores-two-groups | partially_reproduced | W35: 14–17 subjects are above 0.45, but only 1–2 are at or below 0.333 (at least 3 needed). With motion regressors there are none, which gives not reproduced. |
| tables3-all-subjects-above-chance-self | not_reproduced | W37: sub-08 scores 0.286–0.335 under (a), at or below 1/3 in four of six runs. Without a high-pass filter the lowest score is 0.425, which would reproduce it. |
| tables3-no-session-effect | not_reproduced | W39: difference +0.15 to +0.18, p 0.002–0.007 under (a). It is not significant without a high-pass filter (0.116) or with motion regressors (0.365). |
| tables3-no-optimization-set-effect | not_reproduced, low confidence | W41: p 0.019–0.035 under (a), but on the 12/8 split, which is not the criterion's (B1). The other three readings give p above 0.08. |
| figs7-other-to-self-precision | partially_reproduced | W43: all classes are significant. Situation (0.55–0.58 against 0.49) is always out of tolerance. |
| figs7-other-to-self-recall | partially_reproduced | W45: interoception is significant. Action is below chance (0.28, p = 0.9975), situation is significant when it should not be, and no value is within tolerance. |
| figs8-condition-average-self | reproduced | M34: with 1000 permutations all six scores are below 0.05/3 under both scorings, and 6 of 6 values match. One 160-permutation seed gives p = 0.0187 for action recall. |
| figs8-condition-average-cross | partially_reproduced | M36: action and situation are significant in both metrics. Interoception precision is also significant, and only 1 of 6 values matches. |
| figs3-optimization-self | reproduced | O9: 0.560/0.542/0.656, all p < 0.0001 and within tolerance. Only reading (a) was run (B4). |
| figs3-optimization-cross | partially_reproduced | O11: action and situation are significant and interoception is not. Action (0.505) and interoception (0.444) are outside tolerance. |
| figs2-optimal-parameters | not_reproduced, low confid
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30000 oosterwijk-2017-01.yaml
```

**Agent calls Bash**

```bash
tail -c +30001 oosterwijk-2017-01.yaml | head -c 30000
```

**Agent calls Bash**

```bash
tail -c +60001 oosterwijk-2017-01.yaml | head -c 30000
```

**Agent calls Bash**

```bash
tail -c +90001 oosterwijk-2017-01.yaml
```

```
ith little certainty. The criterion''s own split cannot be formed, and its result depends
    on who the thirteenth subject is: under the claim''s seed p runs from 0.004 to 0.125 over the eight
    candidates and is below 0.05 for six of them (three to six under the other seeds). The outcome is
    taken from 12 against 8, an assumption with two supports: it is the number the dataset''s files give,
    and the split the authors'' notebook used. The 12 subjects in the set score lower than the 8 outside
    it, by 0.138 (95% interval 0.031 to 0.245; t(18) = -2.71, p = 0.014), with the sign of the paper''s
    t (-0.95). All five seeds give p below 0.05 (0.014 to 0.033). It also rests on the assumed design:
    the three other readings give p from 0.068 to 0.135 with this split and would reproduce the absence,
    as would six or seven of the eight candidate splits under each of them. Under the five seeds the difference
    of the 12 against 8 split is -0.138, -0.134, -0.125, -0.138 and -0.125 (p 0.014, 0.020, 0.033, 0.017,
    0.025). Question for the paper''s authors, what high-pass cutoff, confound regressors and derivatives
    did the first-level models have (O1 and O2)?'
  deviations:
  - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
    correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in
    native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
    is done after it, as fMRIPrep was run without. What the distortion correction does to the results
    is not known.
  - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels
    grouped in 30 bins of autocorrelation. FSL was not run.
[... 355 more lines not kept]
```

```
schema_version: 3
id: oosterwijk-2017-01
datasets:
- archive: openneuro
  id: ds002547
  version: 1.1.0
  doi: 10.18112/openneuro.ds002547.v1.1.0
  relation: primary
paper: doi:10.1093/scan/nsx037
date: 2026-12-31
entry: oosterwijk-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 363 more lines not kept]
```

```
ransform from that template to FSL's MNI152 (MNI152NLin6Asym), on the 2 mm grid, where
    the paper names FNIRT. The gray-matter mask and the atlas masks are those of the authors' package,
    in the same FSL space.
  - FLAME1 and the random-field cluster correction are written in Python after FSL's published formulas.
    The smoothness has the correction for degrees of freedom of FSL's smoothest as its code applies it
    (1.031 at 19 df).
  - Assumed, a high-pass filter of 100 s, no confound regressors and no temporal derivatives (O1 and O2,
    reading a). The paper, supplement and code do not give them. 100 s is FEAT's default, and the Methods
    name FEAT and report no change to it; they word the design as one double gamma regressor per trial.
    Without a filter the claim would be not reproduced; the other readings agree with the main one.
  - Assumed, a fixed-effects average over the two SF runs before the group level (O5), standard FSL practice.
    The paper does not say how runs were combined.
  - Readings run, O1 and O2 one change at a time, O4 z = 2.7 and 2.58, O6 nonlinear and linear (the affine
    part of the same transform, at the base design), ten in all.
  assumed: true
- claim: fig5-self-action-vs-situation
  outcome: partially_reproduced
  notebook: standard_space_maps.ipynb
  output: claim:fig5-self-action-vs-situation
  notes: 'Eleven of twelve regions are present. MFG has 10 voxels, below the 20 needed. Of the 40 labels
[... 397 more lines not kept]
```

```
e
  about: paper
  statement: Question for the authors, on the statistics. Over how many tests was the Bonferroni correction
    made (O3)? Both readings give the same outcomes here.
  notebook: within_subject_decoding.ipynb
  output: claim:fig3-self-above-chance
- kind: methods_unavailable
  about: paper
  statement: Question for the authors, on the parameter search of Supplementary Figure 2. How was FIX
    trained, and what values did the number of test trials and the other options have during the first
    step?
  notebook: optimization_set.ipynb
  output: claim:figs2-optimal-parameters
verifications:
- date: '2027-01-01'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebooks of the first version with the conclusion cells and the summary
    removed, sharedstates.py and the claims file, with the paper and its supplement. The verifier also
    read the authors' code and FSL's smoothest.cc, queried the OpenNeuro API for the file list and small
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
src=len(sys.argv)>2
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown': print(f'##[{i}] MD\n{s}\n')
    else:
        print(f'##[{i}] CODE ({len(s)})' + ('\n'+s if src else ''))
        for o in c['outputs']:
            d=o.get('data',{})
            t=''.join(o.get('text',[])) or ''.join(d.get('text/markdown',[]) or d.get('text/plain',[]))
            print('>>',t)
E
for n in within_subject_decoding optimization_set standard_space_maps; do python3 $TMPDIR/d.py $n.ipynb > $TMPDIR/$n.txt; python3 $TMPDIR/d.py $n.ipynb s > $TMPDIR/$n.src; wc -c $TMPDIR/$n.*;done; head -c 29000 $TMPDIR/within_subject_decoding.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/within_subject_decoding.txt | head -c 29900
```

```
144931 /tmp/claude-1001/within_subject_decoding.src
121237 /tmp/claude-1001/within_subject_decoding.txt
266168 total
 69326 /tmp/claude-1001/optimization_set.src
 60509 /tmp/claude-1001/optimization_set.txt
129835 total
217775 /tmp/claude-1001/standard_space_maps.src
193196 /tmp/claude-1001/standard_space_maps.txt
410971 total
##[0] MD
# Shared states (Oosterwijk et al. 2017): decoding within subjects, validation set

This notebook tests the self-analysis, the cross-analysis and the other-to-self analysis (Figure 3, Supplementary Figures 5 to 7, Supplementary Table 3), and holds the checks of the dataset's description.

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

[... 219 more lines not kept]
```

```
rivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-other_desc-confounds_regressors.tsv
MD5E-s477203--fe9c70744c96f4108e9dc18666f64208.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-other_space-T1w_boldref.nii.gz
MD5E-s4118--f94867bd7c3746f6d6f7e4af3b0ad090.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-other_space-T1w_desc-brain_mask.nii.gz
MD5E-s211340342--69b1647a02024d028416b5fa818c5a5c.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-other_space-T1w_desc-preproc_bold.nii.gz
86160a268d2148d6db349d15831ba23b7db76a49 derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-1_desc-confounds_regressors.tsv
MD5E-s475110--0d241318ad67fbd52897d948173288d7.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-1_space-T1w_boldref.nii.gz
MD5E-s4172--2f2ad7d716b7a5aebc2c48baba7d66f8.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-1_space-T1w_desc-brain_mask.nii.gz
MD5E-s121807508--e8a8c27a457478b6bd9729c0dbc194bf.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-1_space-T1w_desc-preproc_bold.nii.gz
f8824492d5c2735c038afb435708058622a73bf9 derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-2_desc-confounds_regressors.tsv
MD5E-s476506--807de6fc6e0a985ee34da421e217a47f.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-2_space-T1w_boldref.nii.gz
MD5E-s4135--53879419d65200fe6e9e6f26e6e31353.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-2_space-T1w_desc-brain_mask.nii.gz
MD5E-s121858418--14eb9d3bf653d672aecbe626c9424ec5.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-self_run-2_space-T1w_desc-preproc_bold.nii.gz
MD5E-s102374852--588ec91e7ca00228a249bf60f15c32fa.h5 derivatives/fmriprep/sub-19/anat/sub-19_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5
3a9f1190342194cf9817ac3660f2b76ae12ef34b derivatives/fmriprep/sub-19/ses-2/func/sub-19_ses-2_task-other_desc-confounds_regr
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58901 $TMPDIR/within_subject_decoding.txt | head -c 29900
```

```
-1/func/sub-24_ses-1_task-other_bold.json
MD5E-s150985234--c56c02f43d4f5d51a07f0b71b8ed8e76.nii.gz sub-24/ses-1/func/sub-24_ses-1_task-other_bold.nii.gz
125d59433f143f07b30857035d66ba1c0fc3d7a8 sub-24/ses-1/func/sub-24_ses-1_task-other_events.tsv
7cf715d587f9642444734b5255fccff5d1b0ab80 sub-24/ses-1/func/sub-24_ses-1_task-self_run-1_bold.json
MD5E-s86997363--6c11bb530deca63af8b98e53badf8c55.nii.gz sub-24/ses-1/func/sub-24_ses-1_task-self_run-1_bold.nii.gz
127edd3bea83264c25bd9d0bff0d3a7d89d3ff04 sub-24/ses-1/func/sub-24_ses-1_task-self_run-1_events.tsv
b105c6b99302660fd51addba9956716a59f743bf sub-24/ses-1/func/sub-24_ses-1_task-self_run-2_bold.json
MD5E-s87362011--3e9eb1a1028e67fd5cb2d0fdea95c015.nii.gz sub-24/ses-1/func/sub-24_ses-1_task-self_run-2_bold.nii.gz
cbaf79fb988c7c725670c1234a9a1b90ab23165e sub-24/ses-1/func/sub-24_ses-1_task-self_run-2_events.tsv
c3941f071c34e9e2090ea79bf149e97c424c4459 sub-26/ses-2/func/sub-26_ses-2_task-other_bold.json
MD5E-s111486933--7eb61fdd692bcd3bb475ba2b6d73b473.nii.gz sub-26/ses-2/func/sub-26_ses-2_task-other_bold.nii.gz
d96367f704cb33cc36c497cc9338de1d5e95e3aa sub-26/ses-2/func/sub-26_ses-2_task-other_events.tsv
81cd691075300376d4e3c4e1db681f14d00ded95 sub-26/ses-2/func/sub-26_ses-2_task-self_run-1_bold.json
MD5E-s65467290--0a811929413bbf6a064d221490598b3d.nii.gz sub-26/ses-2/func/sub-26_ses-2_task-self_run-1_bold.nii.gz
e581652bfd8da620ff8b26d276d2dc6211153a09 sub-26/ses-2/func/sub-26_ses-2_task-self_run-1_events.tsv
9c3ac4cdab47dd36ee7403a053e156a308e1d42f sub-26/ses-2/func/sub-26_ses-2_task-self_run-2_bold.json
MD5E-s63705798--965e7c238981f6b6bf24179b02115fde.nii.gz sub-26/ses-2/func/sub-26_ses-2_task-self_run-2_bold.nii.gz
f1fdd84bc2780be1e7686184e3c2e327d895bd93 sub-26/ses-2/func/sub-26_ses-2_task-self_run-2_events.tsv

##[3] CODE (431)
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29900 $TMPDIR/optimization_set.txt
```

```
##[0] MD
# Shared states (Oosterwijk et al. 2017): the optimization set

This notebook tests the claims on the 13 optimization sessions (Supplementary Figures 2 and 3).

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-self-precision-values` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-precision-values` | tested | `within_subject_decoding.ipynb` |
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29900 $TMPDIR/standard_space_maps.txt
```

```
##[0] MD
# Shared states (Oosterwijk et al. 2017): maps in standard space and decoding between subjects

This notebook tests the univariate contrasts (Figure 5), the classifier weights (Figure 4) and the condition-average decoding (Supplementary Figure 8).

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-self-precision-values` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-precision-values` | tested | `within_subject_decoding.ipynb` |
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29901 $TMPDIR/standard_space_maps.txt | head -c 29900
```

```
9_ses-1_task-other_space-T1w_desc-preproc_bold.nii.gz
87f475bb431ce8b020d8ca8e897cca26a5c7526f derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-1_desc-confounds_regressors.tsv
MD5E-s363650--de38239ec76868552b87158950b19db9.nii.gz derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-1_space-T1w_boldref.nii.gz
MD5E-s3360--bbc9f4ddf15c06fe3a7f8c15c7dd6b41.nii.gz derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-1_space-T1w_desc-brain_mask.nii.gz
MD5E-s95906968--363e2d97a5fb5b3ce08a5bf526371ef0.nii.gz derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-1_space-T1w_desc-preproc_bold.nii.gz
0882ba153db72eede7c1201cd5aa0edb4f55b0be derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-2_desc-confounds_regressors.tsv
MD5E-s363840--3831b13767e8337de3858169afcb51e1.nii.gz derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-2_space-T1w_boldref.nii.gz
MD5E-s3371--fb5754d8d2add5bc551c4ff86bbfd6d1.nii.gz derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-2_space-T1w_desc-brain_mask.nii.gz
MD5E-s96159048--45b994331b689a882576ed3a124a987d.nii.gz derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-self_run-2_space-T1w_desc-preproc_bold.nii.gz
MD5E-s14194772--c762da0988ecdddb887df543440601f3.nii.gz derivatives/fmriprep/sub-10/anat/sub-10_desc-preproc_T1w.nii.gz
MD5E-s102374852--8ec2521f93259824b6f55ca9ff532850.h5 derivatives/fmriprep/sub-10/anat/sub-10_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5
c43cbf45c27b2392eeea139079d2275732b35d94 derivatives/fmriprep/sub-10/ses-1/func/sub-10_ses-1_task-other_desc-confounds_regressors.tsv
MD5E-s439754--e3f3d773c21acd76bf65edc54602470d.nii.gz derivatives/fmriprep/sub-10/ses-1/func/sub-10_ses-1_task-other_space-T1w_boldref.nii.gz
MD5E-s3841--1c7bdad614f949a47a4f10f86404360c.nii.gz derivatives/fmriprep/sub-10/ses-1/func/sub-10_ses-1_task-other_space-T1w_desc-brain_mask.nii.gz
MD5E-s195983315--fcc7ce774c8ee3ec35230e69d803009e.nii.gz deriva
[... 190 more lines not kept]
```

**Agent**

Filter file listings.

**Agent calls Bash**

```bash
cd $TMPDIR; for n in within_subject_decoding optimization_set standard_space_maps; do grep -vE '^(MD5E|[0-9a-f]{40} )' $n.txt > $n.f; wc -c $n.f; done; grep -n '##\[37\]' within_subject_decoding.f; awk '/^##\[37\]/{p=1}p' within_subject_decoding.f | head -c 29900
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/1fead8c6-b01e-4e32-9c98-10efcd4bd6ee/tool-results/b2l8inw6s.txt

Preview (first 2KB):
64342 within_subject_decoding.f
23506 optimization_set.f
82831 standard_space_maps.f
375:##[37] CODE (949)
##[37] CODE (949)
>> main, seed +0, 3000 iterations             recall 0.208 (0.14 +- 0.014)  interoception as situation 0.455 (0.59 +- 0.059)  predicted counts [661 240 899]  -> partially reproduced
main, seed +1000, 600 iterations           recall 0.207 (0.14 +- 0.014)  interoception as situation 0.453 (0.59 +- 0.059)  predicted counts [663 235 902]  -> partially reproduced
main, seed +2000, 600 iterations           recall 0.190 (0.14 +- 0.014)  interoception as situation 0.470 (0.59 +- 0.059)  predicted counts [653 231 916]  -> partially reproduced
main, seed +3000, 600 iterations           recall 0.208 (0.14 +- 0.014)  interoception as situation 0.448 (0.59 +- 0.059)  predicted counts [662 245 893]  -> partially reproduced
main, seed +4000, 600 iterations           recall 0.210 (0.14 +- 0.014)  interoception as situation 0.462 (0.59 +- 0.059)  predicted counts [657 242 901]  -> partially reproduced
main, the five pooled, 5400 iterations     recall 0.207 (0.14 +- 0.014)  interoception as situation 0.460 (0.59 +- 0.059)  predicted counts [653 240 907]  -> partially reproduced
reading O1 b: no high-pass                 recall 0.215 (0.14 +- 0.014)  interoception as situation 0.420 (0.59 +- 0.059)  predicted counts [727 241 832]  -> partially reproduced
reading O2 b: motion                       recall 0.202 (0.14 +- 0.014)  interoception as situation 0.443 (0.59 +- 0.059)  predicted counts [692 253 855]  -> partially reproduced
reading O2 c: derivatives                  recall 0.248 (0.14 +- 0.014)  interoception as situation 0.423 (0.59 +- 0.059)  predicted counts [653 302 845]  -> partially reproduced
V1, order of the code                      recal
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^##\[37\]/{p=1}p' within_subject_decoding.f | tail -c +29901; echo =======OPT; awk '/^##\[3\]/{p=1}p' optimization_set.f
```

```
ion-vs-action` | partially reproduced | yes | no | `standard_space_maps.ipynb` |
| `fig5-self-interoception-vs-situation` | reproduced | yes | no | `standard_space_maps.ipynb` |
| `fig5-self-situation-vs-others` | partially reproduced | yes | no | `standard_space_maps.ipynb` |
| `fig5-other-action-vs-interoception` | reproduced | yes | no | `standard_space_maps.ipynb` |
| `fig5-other-action-vs-situation` | reproduced | yes | no | `standard_space_maps.ipynb` |
| `fig5-other-interoception-vs-action` | reproduced | no | no | `standard_space_maps.ipynb` |
| `fig5-other-interoception-vs-situation` | reproduced | no | no | `standard_space_maps.ipynb` |
| `fig5-other-situation-vs-others` | partially reproduced | no | no | `standard_space_maps.ipynb` |
| `fig5-other-interoception-no-insula` | reproduced | yes | no | `standard_space_maps.ipynb` |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

How the analysis differs from the paper's:

- The images are fMRIPrep's (MCFLIRT motion correction, a distortion correction made without a fieldmap, one resampling to T1w space on the functional grid). The paper used FSL in native space and names no
  distortion correction. What that step does to the results is not known.
- FEAT, FILM, FLAME1 and the cluster correction are written here in Python after FSL's published methods and source. FSL itself was not run.
- Standard space is reached with fMRIPrep's transform to MNI152NLin2009cAsym and then TemplateFlow's transform from that template to FSL's MNI152, in which the masks and the atlas are drawn. The paper used FNIRT.
- Fewer iterations and permutations are run than the paper's 100 000 and 1300. The counts are printed in each notebook.
- The high-pass filter, confounds and derivatives are not given by the paper. FEAT's default filter of 100 s and a design with nothing added are assumed, and every claim is also run under the other readings.
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^##\[3\]/{p=1}p' standard_space_maps.f | head -c 29900
```

```
##[3] CODE (477)
>> 20 subjects, 12.4 min; {'weights': (250, 1000, 4000), 'weights_short': 500}

##[4] MD
## Data check

Each of the dataset's runs is fitted with every session's event file of the same task (a regressor for all trials against null trials and cues). If a run's own file explains it best, images and
events belong together and share a clock.

Standard space. fMRIPrep's transform leads to the template MNI152NLin2009cAsym. The gray-matter mask, the brain and the Harvard-Oxford masks are drawn in the MNI152 space of FSL. Both are called MNI, and the same coordinate can lie some millimetres apart in the two brains. TemplateFlow's
transform between the templates is applied after fMRIPrep's. The check correlates each subject's T1w image with FSL's MNI152 brain, with this step (nonlinear), with the affine part only (linear), and without the step (direct).

##[5] CODE (2215)
>> runs tested: 115  own event file ranks first in: 115
variance explained by the own file over the best other file: smallest ratio 1.68 (sub-09_ses-1_task-self_run-2), median 3.41
subjects in the maps: 20  voxels in the MNI brain: 228453  in the gray-matter mask: 269412
normalization, correlation of each subject's T1w image with FSL's MNI152 brain, over brain voxels:
           sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-12  sub-13  sub-15  sub-16  sub-17  sub-19  sub-20  sub-22  sub-23  sub-24  sub-26
nonlinear   0.776   0.735   0.764   0.783   0.766   0.761   0.766   0.763   0.783   0.754   0.770   0.760   0.773   0.771   0.788   0.772   0.798   0.757   0.785   0.766
linear      0.586   0.552   0.565   0.616   0.563   0.585   0.589   0.597   0.560   0.572   0.573   0.567   0.597   0.567   0.580   0.596   0.616   0.594   0.623   0.569
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^##\[3\]/{p=1}p' standard_space_maps.f | tail -c +29901 | head -c 29900
```

```
reproduced

>> O2 c: derivatives        nonlinear z > 2.7   present 10/10  missing []  other labels present 5/38  voxels [13142]  smallest significant cluster [201]  largest not significant (voxels, p) [(167, 0.106)]  -> reproduced
O2 c: derivatives        nonlinear z > 2.58  present 10/10  missing []  other labels present 5/38  voxels [15792]  smallest significant cluster [243]  largest not significant (voxels, p) [(53, 0.987)]  -> reproduced

>> a: 100 s, no confounds   linear    z > 2.7   present 10/10  missing []  other labels present 4/38  voxels [10786]  smallest significant cluster [215]  largest not significant (voxels, p) [(150, 0.19)]  -> reproduced
a: 100 s, no confounds   linear    z > 2.58  present 10/10  missing []  other labels present 5/38  voxels [12879]  smallest significant cluster [260]  largest not significant (voxels, p) [(186, 0.182)]  -> reproduced
outcomes over the readings: {'reproduced': 9, 'partially reproduced': 1}

>> variant, no step between the templates, z > 2.7: present 10/10  missing []  other labels present 5/38  voxels [12999]  smallest significant cluster [213]  largest not significant (voxels, p) [(172, 0.116)]  -> reproduced
variant, smoothness with no dof correction, z > 2.7: present 10/10  missing []  other labels present 5/38  voxels [12663]  smallest significant cluster [206]  largest not significant (voxels, p)   -> reproduced
variant, smoothness with table value 1.067, z > 2.7: present 10/10  missing []  other labels present 5/38  voxels [12663]  smallest significant cluster [196]  largest not significant (voxels, p)   -> reproduced

>> variant, no step between the templates, z > 2.58: present 10/10  missing []  other labels present 5/38  voxels [15220]  smallest significant cluster [257]  largest not significant (voxels, p) [(253, 0.053)]  -> reproduced
variant, smoothness with no dof correction, z > 2.58: present 10/10  missing []  other labels present 5/38  voxels [14827]  smallest significant cluster [249]  largest n
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^##\[3\]/{p=1}p' standard_space_maps.f | tail -c +59801
```

```
0 0.0020 <0.0020 <0.0020  below 0.05/3 [1 1 1 1 1 1]  -> reproduced
counts, true by predicted: [[25, 14, 1], [8, 29, 3], [5, 4, 31]]

##[46] MD
**Result: reproduced.** All six scores are significant at 0.05/3 with 1000 permutations, for the mean over folds and for summed counts (largest p 0.0010, recall of action). Five of six values are within the printed intervals; recall of interoception is 0.725 where the paper has 0.575. All five seeds and all four readings
agree, so the outcome rests neither on a seed nor on the open details of the design. With the mask cut to the brain the scores are 0.61 to 0.83.

##[47] MD
## figs8-condition-average-cross

> Apart from interoception in the cross-analysis (both precision and recall), all scores were significant (p < 0.001) in a permutation test with 1000 permutations

##[48] CODE (249)
>> order: precision of action, interoception, situation; recall of the same
measured, mean over folds 0.633 0.600 0.549 0.810 0.035 0.915  printed 0.582 0.350 0.422 0.475 0.020 0.895  within tolerance [0 1 0 0 1 1] (3 of 6)
measured, summed counts   0.628 1.000 0.546 0.810 0.035 0.915
mean over folds  seed +0     (1000 permutations) p <0.0010 <0.0010 <0.0010 <0.0010 1.0000 <0.0010  below 0.05/3 [1 1 1 1 0 1]  below 0.05 [1 1 1 1 0 1]  -> partially reproduced
mean over folds  seed +1000  (160 permutations) p <0.0063 <0.0063 <0.0063 <0.0063 1.0000 <0.0063  below 0.05/3 [1 1 1 1 0 1]  below 0.05 [1 1 1 1 0 1]  -> partially reproduced
mean over folds  seed +2000  (160 permutations) p <0.0063 <0.0063 <0.0063 <0.0063 1.0000 <0.0063  below 0.05/3 [1 1 1 1 0 1]  below 0.05 [1 1 1 1 0 1]  -> partially reproduced
mean over folds  seed +3000  (160 permutations) p <0.0063 <0.0063 <0.0063 <0.0063 1.0000 <0.0063  below 0.05/3 [1 1 1 1 0 1]  below 0.05 [1 1 1 1 0 1]  -> partially reproduced
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^##\[37\]/{p=1}p' within_subject_decoding.f | head -c 29900| tail -n +12 | head -c 15000
```

```
permuted recall of interoception: 0.283 to 0.383; share at or below the observed 0.208: 0.0000
interoception trials called situation, by subject: [0.47 0.47 0.53 0.17 0.17 0.87 0.6  0.73 0.2  0.23 0.6  0.03 0.3  0.43
 0.93 0.33 0.6  0.4  0.4  0.63]
subjects in whom interoception is the class predicted least often: 18 of 20; situation most often: 14

##[38] MD
**Result: partially reproduced.** The pattern is the paper's: over all subjects interoception is predicted least often (240 of 1800 trials) and situation most often (899), and the recall of interoception, 0.208, is below 1/3 and below every
permuted value (0.283 to 0.383). It holds in part of the subjects only: interoception is the least predicted class in 18 of 20, situation the most predicted in 14. Both values are outside tolerance: recall is above the printed
0.14, and the share of interoception trials called situation is 0.455 where the paper has 0.59. The readings, seeds and variant all give the same outcome.

##[39] MD
## figs6-self-cross-uncorrelated

> There is no significant correlation between precision-scores on the self-analysis and the corresponding scores on the cross-analysis, r = -0.04, p = .86

##[40] CODE (1264)
>> main, seed +0, 3000 iterations             r = 0.41, 95% interval -0.04 to 0.72, p = 0.071  -> reproduced
main, seed +1000, 600 iterations           r = 0.44, 95% interval -0.00 to 0.74, p = 0.052  -> reproduced
main, seed +2000, 600 iterations           r = 0.56, 95% interval 0.15 to 0.80, p = 0.011  -> not reproduced
main, seed +3000, 600 iterations           r = 0.44, 95% interval -0.01 to 0.74, p = 0.053  -> reproduced
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^##\[37\]/{p=1}p' within_subject_decoding.f | head -c 29900| tail -n +12 | tail -c +15001
```

```
with sub-24: in the set less not in it -0.110, 95% interval -0.228 to +0.008, t(18) = -1.96, p = 0.065  -> reproduced
main, seed +0, 3000 iterations              0.019  0.028  0.125  0.020  0.004  0.029  0.034  0.065  6 of 8
main, seed +1000, 600 iterations            0.054  0.042  0.149  0.027  0.005  0.021  0.043  0.081  5 of 8
main, seed +2000, 600 iterations            0.052  0.051  0.204  0.046  0.013  0.038  0.062  0.113  3 of 8
main, seed +3000, 600 iterations            0.035  0.047  0.117  0.020  0.006  0.024  0.031  0.073  6 of 8
main, seed +4000, 600 iterations            0.031  0.075  0.164  0.040  0.009  0.024  0.042  0.104  5 of 8
main, the five pooled, 5400 iterations      0.029  0.045  0.159  0.029  0.007  0.025  0.047  0.087  6 of 8
reading O1 b: no high-pass                  0.221  0.222  0.380  0.135  0.105  0.033  0.380  0.191  1 of 8
reading O2 b: motion                        0.236  0.200  0.394  0.127  0.019  0.109  0.332  0.270  1 of 8
reading O2 c: derivatives                   0.128  0.061  0.120  0.030  0.012  0.160  0.295  0.300  2 of 8
V1, order of the code                       0.078  0.144  0.207  0.097  0.015  0.113  0.125  0.215  1 of 8

The criterion's variant, the split of the authors' notebook and of the dataset's files:
main, seed +0, 3000 iterations             in the set against not in it, 12 against 8: difference -0.138, 95% interval -0.245 to -0.031, t(18) = -2.71, p = 0.014  -> not reproduced
main, seed +1000, 600 iterations           in the set against not in it, 12 against 8: difference -0.134, 95% interval -0.244 to -0.023, t(18) = -2.55, p = 0.020  -> not reproduced
main, seed +2000, 600 iterations           in the set against not in it, 12 against 8: difference -0.125, 95% interval -0.239 to -0.011, t(18) = -2.30, p = 0.033  -> not reproduced
main, seed +3000, 600 iterations           in the set against not in it, 12 against 8: difference -0.138, 95% interval -0.249 to -0.028, t(18) = -2.63, p = 0.017  -> not reproduced
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29900 oosterwijk-2017.yaml
```

```
# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
# it to tools/claims_check.py as a second text.
#
# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
# README names for the main analyses. SharedStates also holds a draft of the article and an excerpt of its
# Methods (two PDFs); they settle none of the details left open below. It holds no FEAT design file, no
# preprocessing script
# and no code for Supplementary Figure 2 (its notebook says that was an old MATLAB pipeline). The
[... 417 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29901 oosterwijk-2017.yaml | head -c 29900
```

```
the same"). In each iteration the classifier is fitted on the OF trials left after drawing 4 test trials
    per class (78 of 90) and applied to 12 SF trials (other_self_decoding.py). The legend counts 90 training
    trials, the whole OF set, as it counts 120 for the self-to-other classifier, which the Methods train on
    108; fitting on all 90 is a variant. The permutation test has 1000 permutations (legend). Reproduced when
    action and interoception have p below the Bonferroni threshold (O3), situation does not, and all three
    values are within tolerance; partially reproduced when action and interoception are significant and
    another part fails, or when only one of them is significant. Pooling counts over subjects in the
    permutations, as the notebook does, is a variant.
- id: figs8-condition-average-self
  statement: Decoding condition-average patterns across subjects also classifies all three self-focused classes
    above chance, in precision and in recall.
  source: Supplementary Figure 8, left panels and legend (values as printed in statistics_conditionaverage_mvpa.ipynb,
    as the figure shows bars without numbers)
  quote: Apart from interoception in the cross-analysis (both precision and recall), all scores were significant
    (p < 0.001) in a permutation test with 1000 permutations
  expected:
  - quantity: fold-average precision, self-analysis, action
    value: 0.695
    tolerance: 0.131
  - quantity: fold-average precision, self-analysis, interoception
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59801 oosterwijk-2017.yaml; python3 - <<'E'
import yaml,collections
a=yaml.safe_load(open('oosterwijk-2017-01.yaml'));c=yaml.safe_load(open('oosterwijk-2017.yaml'))
print(len(c['claims']),len(a['outcomes']),collections.Counter(o['outcome'] for o in a['outcomes']))
print([(i+1,f.get('severity'),f['kind'],f.get('output')) for i,f in enumerate(a['findings'])])
print([o['claim'] for o in a['outcomes'] if o.get('assumed')],len([o for o in a['outcomes'] if o.get('assumed')]))
import json,re
E
cd $TMPDIR; grep -n "##\[51\]" -A75 standard_space_maps.src; grep -n "perm\|ovo_weights\|weight" ~/work/_temp/work/sharedstates.py | head -60
```

```
r of Supplementary Figure 6 and both t values in the note to Supplementary Table 3 were recomputed
    from that table and agree with the print.
  - fig3-self-precision-values, fig3-cross-precision-values and all fig5 claims but fig5-other-interoception-no-insula,
    the criterion counted a match under any one combination of open method details as reproduced. The protocol
    allows that for two readings of a reported number, not for an open method detail. Removed, and the
    protocol's rule is stated once in the opening comment.
  - figs8-condition-average-self and figs8-condition-average-cross, the criterion said the code does not
    keep a subject's samples in one fold. It does for the observed scores, since the folds are unshuffled
    over files in sorted order. Corrected, with shuffled folds as the variant.
  - figs8-condition-average-self and figs8-condition-average-cross, tolerances were 10% although the figure
    draws 95% intervals. They are now the half-widths of those intervals.
  - figs7-other-to-self-precision and figs7-other-to-self-recall, the legend's count of 90 training trials
    disagrees with the 78 of the Methods and code and was not named. Added, with a variant.
  - fig3-self-precision-values, the statement added that situation is decoded best, which the paper does
    not say. Removed; the criterion still reports it.
  - fig4-weight-regions, the statement opened with a sentence that is not at the source. Removed.
  - figs2-optimal-parameters, the note gives the average over both analyses for the first step only. The
    statement now says so, and the criterion marks its use in later steps as an assumption.
  - fig5-self-action-vs-situation, fig5-self-situation-vs-others and fig5-other-situation-vs-others, the
    statements left out regions the quotes name (anterior cingulate; inferior and superior frontal and frontal
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re
a=yaml.safe_load(open('oosterwijk-2017-01.yaml'))
rd=open('README.md').read(); rep=open('round-1-report.md').read()
name={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced','blocked':'Blocked: data missing'}
import json
tabs=[''.join(json.load(open(n))['cells'][-1]['source']) for n in ('within_subject_decoding.ipynb','optimization_set.ipynb','standard_space_maps.ipynb')]
for o in a['outcomes']:
    row=f"| `{o['claim']}` | {name[o['outcome']]} | {'yes' if o.get('assumed') else ''} | {'yes' if o.get('seed_sensitive') else ''} |"
    if row not in rd: print('README',row)
    for t in tabs:
        m=re.search(r'\| `'+o['claim']+r'` \| (.*?) \| (.*?) \| (.*?) \|',t)
        if (m[1].split(' (')[0].replace(' ','_'),m[2],m[3])!=(o['outcome'],'yes' if o.get('assumed') else 'no','yes' if o.get('seed_sensitive') else 'no'): print('NB',o['claim'],m.groups())
n=lambda s:re.sub(r'\s+',' ',s.replace('**','').replace('   - ',' '))
R=n(rep)
for r in a['verifications'][0]['results']:
    for s in re.split(r'(?<=[.])\s+(?=[A-Z(])',r['reason']):
        s2=re.sub(r'^\(B\d+\) ','',n(s))
        if s2 not in R: print(r['claim'],'|',s2)
E
sed -n 539,545p sharedstates.py; sed -n 578,626p sharedstates.py; grep -n -i "3 mm\|4.21\|3.48" oosterwijk-2017-01.yaml README.md | head; grep -n "1.031\|1.067\|smoothest" sharedstates.py; grep -n -i "confounded\|same seven\|all seven" oosterwijk-2017-01.yaml | head; grep -n "3 mm" $TMPDIR/*.f
curl -sL -m 30 https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc | grep -n -i "interpolate\|pow\|dof" | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 1,24p round-1-report.md; grep -n -i "movement\|3 mm\|excluded" paper/10.1093-scan-nsx037.txt | head; python3 - <<'E'
import numpy as np
from math import sqrt
d="""1 T .522
1 T .651
1 F .588
1 F .621
1 F .785
2 T .373
2 T .553
2 T .293
1 F .592
1 F .477
1 T .652
1 T .613
1 F .625
1 T .437
2 T .513
2 T .551
1 F .640
2 T .425
1 F .707
2 T .315"""
r=[l.split() for l in d.split('\n')]
for s,o in(('1','T'),('1','F'),('2','T'),('2','F')):
    v=[float(x[2]) for x in r if x[0]==s and x[1]==o]; print(s,o,len(v),np.mean(v) if v else None)
E
```

Result: not kept, because it reads the paper's text.

**Agent**

**Basis.** I read the three executed notebooks (code and printed outputs), `sharedstates.py`, the README, the claims file (33 claims) and the attempt record (33 outcomes, 17 findings). I also read my round-1 report, the relevant parts of the paper, and FSL's public `smoothest.cc`. I did not download the data or re-run anything.

Cell prefixes: W = `within_subject_decoding`, O = `optimization_set`, M = `standard_space_maps`. Indices are those of the current notebooks and differ from round 1.

## 1. Outcomes and assumptions

The record has 13 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked. The README table and all three notebook summary tables match it in outcome, assumption flag and seed flag. **I agree with all 33 outcomes, four of them with low confidence.**

| Claim | Outcome | Verdict |
|---|---|---|
| fig3-self-above-chance | reproduced | Agree (W19). |
| fig3-self-precision-values | reproduced | Agree (W22). Rests on the filter; without one it is partial. |
| fig3-cross-above-chance | reproduced | Agree (W25). |
| fig3-cross-precision-values | not reproduced | Agree (W28). Holds in every row. |
| figs5-self-recall | reproduced | Agree (W31). Rests on the filter. |
| figs5-cross-recall-action-situation | partial | Agree (W34). |
| figs5-cross-interoception-rarely-predicted | partial | Agree (W37). |
| figs6-self-cross-uncorrelated | **reproduced (was not reproduced)** | Agree that the criterion is met, **low confidence** (W40). See below. |
| figs6-cross-scores-two-groups | partial | Agree (W43). Without a filter it is reproduced. |
| tables3-all-subjects-above-chance-self | not reproduced | Agree (W46). sub-08 is now below 1/3 under all five seeds. |
| tables3-no-session-effect | not reproduced | Agree under reading (a) (W49). Two other readings reverse it. |
| tables3-no-optimization-set-effect | not reproduced | Agree, **low confidence** (W52). |
| figs7-other-to-self-precision | partial | Agree (W55). With motion parameters it is reproduced. |
| figs7-other-to-self-recall | partial | Agree (W58). |
| figs8-condition-average-self | reproduced | Agree (M45). |
| figs8-condition-average-cross | partial | Agree (M48). |
| figs3-optimization-self | reproduced | Agree (O9). |
| figs3-optimization-cross | partial | Agree (O12). |
| figs2-optimal-parameters | not reproduced | Agree, **low confidence** (O15). |
| figs1, both claims | blocked | Agree (W10). |
| fig4-weight-regions | **not reproduced (was partial)** | Agree, **low confidence** (M51). 4 of 16 regions with equal lengths, where 8 are needed. |
| fig5-self-action-vs-interoception | partial | Agree, 4/6 (M9). |
| fig5-self-action-vs-situation | partial | Agree, 11/12 (M12). |
| fig5-self-interoception-vs-action | partial | Agree, 3/4 (M15). |
| fig5-self-interoception-vs-situation | reproduced | Agree, 12/12 (M18). |
| fig5-self-situation-vs-others | partial | Agree, 12/13 (M21). |
| fig5-other-action-vs-interoception | reproduced | Agree, 10/10 (M24). |
| fig5-other-action-vs-situation | reproduced | Agree, 10/10 (M27). |
| fig5-other-interoception-vs-action | reproduced | Agree (M30). |
| fig5-other-interoception-vs-situation | reproduced | Agree, 7/7 (M33). |
| fig5-other-situation-vs-others | partial | Agree, 10/11 (M36). |
| fig5-other-interoception-no-insula | reproduced | Agree, fragile (M39). |

**On the changed correlation outcome.** The claim's seed gives p = 0.071, and the criterion asks only for p ≥ 0.05. The run with the least Monte Carlo error, the five seeds pooled, gives r = 0.45 and p = 0.049, on the other side. Motion parameters, derivatives and V1 are also below 0.05. This is an undecided result, not evidence of no correlation. The text says nearly this.

**Assumptions.** All 21 outcomes marked `assumed: true` state their assumptions in the deviations, and all are reasonable:
- **Reading (a) of O1 and O2:** FEAT's default filter and the design as the paper words it.
- **O5:** standard FSL practice.
- **sub-21 as the thirteenth optimization session:** the only candidate in the files.
- **12 against 8:** a variant the criterion names.
- **Figure 4, equal run lengths and signed averaging:** follow the legend and the authors' code.

I found no outcome that should be marked as assumed and is not.

**Claims file.** I found no misreading of the paper that changes a criterion. Its inference that both excluded subjects were tested once still conflicts with the archive, where sub-21 has two sessions. Finding 6 reports this.

## 2. Text against the printed outputs

The numbers quoted in the "Result" conclusions match the outputs. These sentences are unsupported or incomplete:

1. **M53 (Summary):** "A null from a longer run than the true one makes regions appear in permuted data."
   - M51 tested this directly. Permuted runs of 250 and 1000 iterations against a null of 4000 give **0 voxels and 0 regions**.
   - The 10 regions appear only when the 4000-iteration null is multiplied by 0.20, an extrapolation to 100 000.
   - Finding 14 repeats the claim: "A null from a longer run than the true one also makes regions appear in permuted data (10 of 16 here)." Both should say "a null scaled down to its expected size at 100 000 iterations".

2. **Finding 14:** "With signed averaging the size of the null falls as iterations are added." M50 and the M51 label "(the size falls with the square root)" say the same.
   - The only sizes printed **rise**: 1.10e-03, 1.35e-03 and 1.57e-03 at 250, 1000 and 4000 iterations (M51).
   - The likely reason is in the code. Averages are taken over the iterations that selected a voxel, so longer runs add rarely selected voxels with large averages.
   - The fall may hold for a single voxel, but no output shows it and the text does not explain the conflict.

3. **README:** "The assumptions are about details of the first-level model that the paper does not give: a high-pass filter at FEAT's default of 100 s, no confound regressors and no temporal derivatives."
   - This is incomplete. Outcomes also rest on sub-21, the 12 against 8 split, O5, and equal lengths and signed averaging in Figure 4.
   - `figs3-optimization-cross`, `fig5-self-interoception-vs-action`, `fig5-self-interoception-vs-situation` and `fig5-self-situation-vs-others` rest only on these other assumptions.

4. **O13 and its note:** "The five seeds and all four readings give this outcome." This is true of the outcome, but it hides a change in the pattern. With motion parameters interoception is significant at 0.05/3 (O12, flags [1 1 1], p printed as 1.7e-02).

5. **W41 and its note** list the readings below 0.05 but omit V1 (p = 0.027, not reproduced, W40). **W53 and its note** omit that V1 gives p = 0.071 on the 12/8 split, which would be reproduced (W52).

6. **M40 and its note** omit that without a filter, at z > 2.58, 167 insula voxels are significant over action (M39).

7. **Results printed but not discussed:**
   - **O5:** two optimization runs of retained subjects exceed 3 mm (sub-06, 3.48 mm; sub-26, 4.21 mm). W4 gives "movement under 3 mm within runs for the subjects kept" as the paper's description.
   - **W5:** the raw matrix is 80 × 80, where the paper says 64 × 64. The paper's own field of view (240 mm) and voxel size (3 mm) imply 80.

8. **README:** "The notebooks show the other readings for every claim", and the same in the summaries. This does not apply to the two blocked claims. Trivial.

**Round-1 reasons in the record.** They are in my own words. The text matches my report apart from trimmed openings, and it correctly keeps my earlier outcomes for the two claims that changed.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, 13 against 7 | Resolved as far as the data allow. All eight splits are run and the dependence is stated. |
| B2, Figure 4 null | Resolved for the outcome. The explanatory text needs correcting (section 2, items 1 and 2). |
| B3, template mismatch | Resolved. The transform is added, improves the match in all 20 subjects (M5), and changes no main outcome. |
| B4, missing readings | Resolved. All are run, and the assumption flags are updated. |
| B5, parameter grid | Resolved as disclosure. Resampling shows the optimum cannot be determined. |
| B6, smoothness correction | Resolved. **The author is right and I was wrong on the factor:** `smoothest.cc` returns the square root of the table value, so 1.031, not 1.067. Neither value changes an outcome. |
| B7, convergence | Resolved for sub-08. Not resolved for the self/cross correlation. |
| B8, p-values printed as 0.0000 | Resolved in the tests. The per-subject p columns in W46 still print 0.000. |
| B9, V1 null | Resolved. |
| B10, mask; B11, folds | Resolved. Both are stated, and a brain-only mask is run. |
| B12, distortion correction | Disclosed. Its effect remains unknown. |
| B13, exclusions | Reported in finding 6. |

**What remains that bears on a conclusion:**
- **`figs6-self-cross-uncorrelated`** is undecided at the 0.05 threshold.
- **`fig4-weight-regions`** is untested at 100 000 iterations. The region count is still rising (1, 1, 4).
- **First-level design.** By my count, 16 outcomes change with the filter, confounds or derivatives, which agrees with finding 13. Only the authors can settle this.
- **`tables3-no-optimization-set-effect`** depends on the unidentified thirteenth subject.
- **The two Table 3 group effects are not independent, and the text does not say so.** From W46, all 7 session-2 subjects are also in the optimization set. Mean cross scores are about 0.43 for them, 0.58 for session-1 subjects in the set, and 0.63 for those outside it. Much of the "set" effect may be the session effect. This changes neither outcome under its criterion, but they should not be read as two separate failures.
- **The high cross-analysis precision** has no established cause.

## 4. Critical findings

No finding is rated `critical`, so there are none to check. Of the 17 findings, one is `major` (1, missing success ratings), four are `minor` (2 to 5), and the twelve about the paper carry no severity.

I would not raise any of them to critical:
- The missing ratings block two claims visibly, so `major` is right (W10).
- Findings 2 to 5 are evident from the files (W8, W9, W11, W13), so `minor` is right.
- The outputs show no sign of misfiled or misaligned data. All 115 runs are best explained by their own event file (M5), and the clock check peaks at zero shift (W5, O5).

## End of run

25 turns, 2 minutes, $2.61 at API prices, result: success.
