# oosterwijk-2017 · author-revise-1 · run 53075780735

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls entries/oosterwijk-2017 paper transcripts/oosterwijk-2017 questions; cat transcripts/oosterwijk-2017/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Fri Jan  1 02:47:56 UTC 2027
bfb6a793 Agent run on oosterwijk-2017: verifier-1 (success)
entries/oosterwijk-2017:
README.md
entry.yaml
optimization_set.ipynb
requirements.in
requirements.lock.txt
sharedstates.py
standard_space_maps.ipynb
within_subject_decoding.ipynb

paper:
10.1093-scan-nsx037.supp-nsx037_supp.docx
10.1093-scan-nsx037.txt

questions:
README.md
adams-2017.yaml
aimon-2019.yaml
[... 520 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/bjw3k10g7.txt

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
sed -n 330,900p docs/protocol.md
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
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/oosterwijk-2017*; cat questions/oosterwijk-2017.yaml; ls attempts* records* 2>/dev/null | grep -i ooster; git grep -l oosterwijk | head -40; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (64.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/bwde4n9cm.txt

Preview (first 2KB):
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
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 28,420p claims/oosterwijk-2017.yaml
```

```
# - SF-task: 60 sentences per run, 20 per class (action, interoception, situation), 6 s each (instruction
#   in the supplement; SelfFocusedTask.sce), 2 s between trials, 12 null trials of 8 s. 120 trials in all.
# - OF-task: 30 images, each shown under three cues, How (action), What (interoception) and Why
#   (situation), 6 s each, 2 s between trials, blocks of six after a cue. 90 trials in all. The cue lasts
#   4 s in OtherFocusedTask.sce. Null trials were inserted at random positions within the blocks. (The
#   translated instruction says five images a block.)
# - After each session subjects rated the percentage of trials they had executed successfully per class.
# Sets. The optimization set is 13 sessions, one from each subject with two. The validation set is 20
# sessions, the other session of those subjects plus the 9 further subjects, less two exclusions (one
# incomplete protocol, one movement over 3 mm within runs). The Methods do not say which subjects were
# excluded, but Supplementary Table 3 lists 13 validation subjects who were in the optimization set and 7
# who were not, so both exclusions are among the nine tested once. Supplementary Table 3 gives each
# validation subject's session and set membership; the table printed in check_session_confound.ipynb gives
# the same rows under the labels sub002 to sub013, sub018, sub020 to sub025 and sub027. All Results are
# from the validation set.
#
# SHARED METHOD (MVPA). Criteria say "the shared method" and name what they add.
# 1. Preprocessing (Methods, Preprocessing and single-trial modeling): FSL 5.0, motion correction
#    (MCFLIRT), slice timing correction, 5 mm isotropic smoothing; no low-pass filter and no ICA denoising
#    (Supplementary Table 2).
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,760p claims/oosterwijk-2017.yaml
```

```
value: 0.41
    tolerance: 0.041
  - quantity: mean recall in the other-to-self analysis, situation
    value: 0.36
    tolerance: 0.036
  statistics:
  - about: recall, action and interoception, each
    test: permutation test, 1000 permutations
    p: 0.001
    p_relation: <
    n: 20 subjects (validation set)
  - about: recall, situation
    test: permutation test, 1000 permutations
    p: 0.062
    n: 20 subjects (validation set)
  depends_on:
  - figs7-other-to-self-precision
  criterion: The shared method with the roles of the tasks exchanged (Supplementary Figure 7 legend, "exactly
    the same"). In each iteration the classifier is fitted on the OF trials left after drawing 4 test trials
    per class (78 of 90) and applied to 12 SF trials (other_self_decoding.py). The legend counts 90 training
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 760,1300p claims/oosterwijk-2017.yaml; cat questions/oosterwijk-2017.yaml; git grep -l oosterwijk | head -40; nproc; free -g; df -h .; ls executed executed/* 2>/dev/null|head -30
```

```
Contrast self-interoception over self-situation. Twelve regions, insula, central operculum, parietal
    operculum, IFG, frontal pole, ACC, SMA, precentral, postcentral, SMG, SPL and putamen (Harvard-Oxford
    subcortical atlas). Reproduced when all are present, partially reproduced when at least half are, not
    reproduced otherwise.
- id: fig5-self-situation-vs-others
  statement: In the self-focused task, imagined situations recruit temporal, inferior and superior frontal,
    frontal pole, medial prefrontal, orbitofrontal, posterior midline, occipital and hippocampal regions more
    than action and more than interoception.
  source: Results, Univariate analyses, paragraph 2; Figure 5; voxel_table_self_contrasts.tsv in the code
    repository
  quote: The situation vs action contrast and the situation vs interoception contrast forwarded clusters in
    similar regions, including the temporal pole, superior/middle temporal gyrus, IFG, SFG, frontal pole,
    medial prefrontal cortex (mPFC), OFC, precuneus, posterior cingulate cortex (PCC), lOC, fusiform gyrus,
    hippocampus and lingual gyrus
  criterion: The shared univariate method and region rule (header), under the readings of O1, O2, O4 and O6.
    Contrasts self-situation over self-action and self-situation over self-interoception. Thirteen regions,
    temporal pole, superior or middle temporal gyrus (counted as one), IFG, SFG, frontal pole, mPFC, OFC,
    precuneus, PCC, lOC, fusiform, hippocampus and lingual gyrus. A region is present here when it is so in
    both contrasts. The overlap of the two maps (Dice) is reported for "similar". Reproduced when all are
    present, partially reproduced when at least half are, not reproduced otherwise.
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
wc entries/oosterwijk-2017/*; cat entries/oosterwijk-2017/README.md entries/oosterwijk-2017/entry.yaml entries/oosterwijk-2017/requirements.in; tail -60 transcripts/oosterwijk-2017/author-report.md
```

**Agent calls Bash**

```bash
sed -n 1,480p entries/oosterwijk-2017/sharedstates.py
```

```
64    564   4122 entries/oosterwijk-2017/README.md
    28    149   1203 entries/oosterwijk-2017/entry.yaml
   401   2791  23241 entries/oosterwijk-2017/optimization_set.ipynb
    10     10     81 entries/oosterwijk-2017/requirements.in
  1023   2068  82585 entries/oosterwijk-2017/requirements.lock.txt
   853   5490  43283 entries/oosterwijk-2017/sharedstates.py
   932   6014  49836 entries/oosterwijk-2017/standard_space_maps.ipynb
  1114   7115  57513 entries/oosterwijk-2017/within_subject_decoding.ipynb
  4425  24201 261864 total
# Oosterwijk et al. (2017) from OpenNeuro ds002547

Tests the findings of [Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017)](https://doi.org/10.1093/scan/nsx037)
on [ds002547](https://openneuro.org/datasets/ds002547/versions/1.1.0), snapshot 1.1.0. Subjects imagined
emotional actions, interoceptive sensations and situations (self-focused task), and judged the same three
aspects in pictures of other people (other-focused task).

12 claims are reproduced, 13 partially reproduced, 6 not reproduced and 2 blocked.

| Claim | Outcome | Rests on an assumption | Seed sensitive |
|---|---|---|---|
[... 151 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
sed -n 480,1200p entries/oosterwijk-2017/sharedstates.py
```

```
def svc(K, y, rs, tol=1e-3):
    """scikit-learn's SVC: linear (kernel given), C = 1, one-vs-one, probability output, otherwise default (Methods)."""
    return SVC(kernel="precomputed", C=1.0, probability=True, tol=tol, random_state=rs).fit(K, y)


def confusion(P, y):
    """Raw confusion matrix (true x predicted) by soft voting. P: trials x 3 summed probabilities. A trial never drawn for
    testing is left out (mvp_results.py, compute_score)."""
    p = np.where(P.sum(-1) > 0, P.argmax(-1), -1)
    return np.array([[np.sum((y == a) & (p == b)) for b in range(3)] for a in range(3)])


def precision(C, undefined=0.):
    """Diagonal precision of raw matrices (... true x predicted); a class never predicted gets `undefined` (Figure 3 legend: 0)."""
    s = C.sum(-2).astype(float)
    d = np.diagonal(C, axis1=-2, axis2=-1)
    return np.where(s > 0, d / np.where(s > 0, s, 1), undefined)


def recall(C):
[... 352 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/oosterwijk-2017/sharedstates.py",
 "limit": 480
}
```

```
1	"""Loading, single-trial and condition GLMs, spatial normalization, MVPA and group statistics for
2	OpenNeuro ds002547 (SharedStates), snapshot 1.1.0, as used by Oosterwijk et al. (2017),
3	doi:10.1093/scan/nsx037.
4	
5	Where the parameters come from. "Header" is the opening comment of claims/oosterwijk-2017.yaml, which cites the
6	paper and its code.
7	
8	- Motion correction: already applied in the deposited fMRIPrep 1.5.8 output (FSL MCFLIRT, the paper's tool),
9	  derivatives/fmriprep, space-T1w, on the functional grid of 3 x 3 x 3.3 mm. The paper used native functional
10	  space. fMRIPrep also applied a fieldmap-less distortion correction, which the paper does not mention.
11	- Slice timing correction: Methods, Preprocessing and single-trial modeling. fMRIPrep was run without it
12	  (code/run_fmriprep.sh, --ignore slicetiming), so it is done here, after motion correction as in FSL, to the middle
13	  of the TR. The slice a voxel was acquired in is found by a rigid registration of the run's
14	  T1w-space reference to the first volume of the raw run, whose sidecar gives SliceTiming.
15	- Smoothing: Gaussian, 5 mm FWHM (Methods), normalized inside the brain mask.
16	- Response: FSL's canonical double gamma (Methods, "double gamma"; lags 6 and 16 s, SDs 2.449 and 4 s, ratio 6).
17	- High-pass filter: FSL's Gaussian-weighted running line, sigma = cutoff / (2 TR). Reading O1 (Header).
18	- Prewhitening: FILM's scheme (Woolrich et al. 2001), a Tukey-tapered autocorrelation of the residuals with
19	  M = sqrt(T). Standard choice for speed: voxels are grouped in 30 bins of lag-1 autocorrelation, and each
20	  bin uses its mean autocorrelation.
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/oosterwijk-2017-01.yaml; cat executed/oosterwijk-2017/result.json
```

```
<persisted-output>
Output too large (78.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/bog7g9wtc.txt

Preview (first 2KB):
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
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- out:',t[:6000])
E
for n in within_subject_decoding standard_space_maps optimization_set; do python3 $TMPDIR/nb.py executed/oosterwijk-2017/$n.ipynb > $TMPDIR/$n.txt; wc $TMPDIR/$n.txt; done; echo $TMPDIR
```

```
1006 11309 85906 /tmp/claude-1001/within_subject_decoding.txt
  931 10434 78497 /tmp/claude-1001/standard_space_maps.txt
  369  3774 32875 /tmp/claude-1001/optimization_set.txt
/tmp/claude-1001
```

**Agent calls Bash**

```bash
sed -n 1,520p /tmp/claude-1001/standard_space_maps.txt
```

```
<persisted-output>
Output too large (41.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/bwtf1e3by.txt

Preview (first 2KB):
=== [0] markdown 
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
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,931p /tmp/claude-1001/standard_space_maps.txt
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/bpem05ueb.txt

Preview (first 2KB):
=== [31] markdown 
**Result: reproduced.** The left frontal pole is present (934 voxels) under all ten readings. The paper's table lists a single cluster; here there are three. The other two are in posterior cingulate and precuneus (1582 voxels) and in the medial frontal
pole of both sides (309 voxels).

=== [32] markdown 
## fig5-other-interoception-vs-situation

> increased involvement of the SMG, SPL, precentral gyrus, postcentral gyrus, PCC, IFG and frontal pole, when compared with situation

=== [33] code ['claim:fig5-other-interoception-vs-situation']
res = test("other", [("interoception", "situation")], ["SMG", "SPL", "precentral", "postcentral", "PCC", "IFG", "frontal pole"])
--- out: a: 100 s, no confounds   nonlinear z > 2.7   present 7/7  missing []  other labels present 10/46  voxels [8280]  smallest cluster [213]  -> reproduced
    voxels by region: {'SMG': 675, 'SPL': 212, 'precentral': 687, 'postcentral': 186, 'PCC': 399, 'IFG': 267, 'frontal pole': 1470}

--- out: a: 100 s, no confounds   nonlinear z > 2.58  present 7/7  missing []  other labels present 12/46  voxels [9812]  smallest cluster [257]  -> reproduced

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat /tmp/claude-1001/optimization_set.txt
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/b2o17lrrs.txt

Preview (first 2KB):
=== [0] markdown 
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,480p /tmp/claude-1001/within_subject_decoding.txt
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/bxj14555m.txt

Preview (first 2KB):
=== [0] markdown 
# Shared states (Oosterwijk et al. 2017): decoding within subjects, validation set

This notebook tests the self-analysis, the cross-analysis and the other-to-self analysis (Figure 3, Supplementary Figures 5 to 7, Supplementary Table 3), and holds the checks of the dataset's description.

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,1006p /tmp/claude-1001/within_subject_decoding.txt
```

```
<persisted-output>
Output too large (45.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/bxg1m3e83.txt

Preview (first 2KB):
=== [26] markdown 
**Result: reproduced.** Precision is 0.559, 0.549 and 0.548. None of 500 permutations reaches these values (largest permuted means 0.400, 0.374, 0.389). All three classes pass both Bonferroni thresholds under every reading, seed and
variant. No subject lacks predictions of a class, so the treatment of an undefined precision (V2) changes nothing here. p < 0.001 cannot be shown by counting 500 permutations.

=== [27] markdown 
## fig3-cross-precision-values

> Confusion matrices for the self- (left diagram) and cross-analysis (right diagram). Values indicate precision-scores ...

Expected 0.45, 0.44 and 0.44, each within 10%.

=== [28] code ['claim:fig3-cross-precision-values']
values(runs("cross", prec), [.45, .44, .44], [.045, .044, .044])
x = prec(main["cross"][0])
print("SE over subjects", fmt(x.std(0, ddof=1) / 20 ** .5), " difference from the printed values", fmt(x.mean(0) - [.45, .44, .44]))
--- out: main, seed +0                    0.559 0.549 0.548  within tolerance: [0 0 0]  -> not reproduced
[... 14 more lines not kept]
```

**Agent**

I've read the protocol, claims, report and helper. Next I'm reading the executed notebooks and the record in full, then I'll plan the re-analyses.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/standard_space_maps.txt",
 "offset": 40,
 "limit": 450
}
```

```
40	| `fig5-self-action-vs-interoception` | tested | this notebook |
41	| `fig5-self-action-vs-situation` | tested | this notebook |
42	| `fig5-self-interoception-vs-action` | tested | this notebook |
43	| `fig5-self-interoception-vs-situation` | tested | this notebook |
44	| `fig5-self-situation-vs-others` | tested | this notebook |
45	| `fig5-other-action-vs-interoception` | tested | this notebook |
46	| `fig5-other-action-vs-situation` | tested | this notebook |
47	| `fig5-other-interoception-vs-action` | tested | this notebook |
48	| `fig5-other-interoception-vs-situation` | tested | this notebook |
49	| `fig5-other-situation-vs-others` | tested | this notebook |
50	| `fig5-other-interoception-no-insula` | tested | this notebook |
51	
52	The two blocked claims need the subjects' ratings of their own success, which are not in the snapshot (`finding-no-ratings` in `within_subject_decoding.ipynb`).
53	
54	=== [1] code 
55	import os
56	os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")       # one thread a process: four processes run at once
57	import re, sys, time
58	import matplotlib.pyplot as plt
59	import numpy as np
[... 430 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/standard_space_maps.txt",
 "offset": 490
}
```

```
490	    pk = np.unravel_index(np.argmax(np.where(lab == i, full_z, -9)), S.MNI_SHAPE)
491	    print(f"cluster of {(lab == i).sum()} voxels, peak z {full_z[pk]:.2f} at MNI {(S.MNI_AFFINE @ [*pk, 1])[:3].astype(int)}; labels with 20 or more voxels:", [l for l in sorted(ATLAS) if ((lab == i) & ATLAS[l]).sum() >= 20])
492	--- out: a: 100 s, no confounds   nonlinear z > 2.7   present 1/1  missing []  other labels present 4/55  voxels [2707]  smallest cluster [223]  -> reproduced
493	    voxels by region: {'frontal pole': 934}
494	
495	--- out: a: 100 s, no confounds   nonlinear z > 2.58  present 1/1  missing []  other labels present 7/55  voxels [3556]  smallest cluster [269]  -> reproduced
496	
497	--- out: O1 b: no high-pass       nonlinear z > 2.7   present 1/1  missing []  other labels present 6/55  voxels [2371]  smallest cluster [212]  -> reproduced
498	
499	--- out: O1 b: no high-pass       nonlinear z > 2.58  present 1/1  missing []  other labels present 10/55  voxels [3239]  smallest cluster [256]  -> reproduced
500	
501	--- out: O2 b: motion             nonlinear z > 2.7   present 1/1  missing []  other labels present 7/55  voxels [3873]  smallest cluster [229]  -> reproduced
502	
503	--- out: O2 b: motion             nonlinear z > 2.58  present 1/1  missing []  other labels present 7/55  voxels [4841]  smallest cluster [277]  -> reproduced
504	
505	--- out: O2 c: derivatives        nonlinear z > 2.7   present 1/1  missing []  other labels present 5/55  voxels [2667]  smallest cluster [222]  -> reproduced
506	
507	--- out: O2 c: derivatives        nonlinear z > 2.58  present 1/1  missing []  other labels present 6/55  voxels [3477]  smallest cluster [269]  -> reproduced
508	
509	--- out: a: 100 s, no confounds   linear    z > 2.7   present 1/1  missing []  other labels present 3/55  voxels [2400]  smallest cluster [238]  -> reproduced
[... 423 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/optimization_set.txt",
 "offset": 50
}
```

```
50	| `fig5-other-interoception-no-insula` | tested | `standard_space_maps.ipynb` |
51	
52	The two blocked claims need the subjects' ratings of their own success, which are not in the snapshot (`finding-no-ratings` in `within_subject_decoding.ipynb`).
53	
54	=== [1] code 
55	import os
56	os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")       # one thread a process: four processes run at once
57	import re, sys, time
58	import matplotlib.pyplot as plt
59	import numpy as np
60	import pandas as pd
61	from joblib import Parallel, delayed
62	from scipy import optimize, stats
63	import sharedstates as S
64	
65	files = S.list_files()                                                 # the pinned snapshot, openneuro:ds002547/1.1.0
66	participants, have, validation, optimization = S.sessions(files)
67	GM = S.nifti(S.get(S.SKBOLD + "GrayMatter.nii.gz"))[0] > 0             # the code's gray-matter mask, values above 0
68	print(S.DATASET, S.TAG, len(files), "files")
69	--- out: ds002547 1.1.0 13343 files
[... 301 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/within_subject_decoding.txt",
 "offset": 50,
 "limit": 420
}
```

```
50	| `fig5-other-interoception-no-insula` | tested | `standard_space_maps.ipynb` |
51	
52	The two blocked claims need the subjects' ratings of their own success, which are not in the snapshot (`finding-no-ratings` in `within_subject_decoding.ipynb`).
53	
54	=== [1] code 
55	import os
56	os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")       # one thread a process: four processes run at once
57	import re, sys, time
58	import matplotlib.pyplot as plt
59	import numpy as np
60	import pandas as pd
61	from joblib import Parallel, delayed
62	from scipy import optimize, stats
63	import sharedstates as S
64	
65	files = S.list_files()                                                 # the pinned snapshot, openneuro:ds002547/1.1.0
66	participants, have, validation, optimization = S.sessions(files)
67	GM = S.nifti(S.get(S.SKBOLD + "GrayMatter.nii.gz"))[0] > 0             # the code's gray-matter mask, values above 0
68	print(S.DATASET, S.TAG, len(files), "files")
69	--- out: ds002547 1.1.0 13343 files
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/within_subject_decoding.txt",
 "offset": 470
}
```

```
470	main, quarter 1 of the permutations                        p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
471	main, quarter 2 of the permutations                        p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
472	main, quarter 3 of the permutations                        p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
473	main, quarter 4 of the permutations                        p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
474	V1, order of the code                                      p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
475	V2, undefined left undefined                               p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
476	V3, labels shuffled once (40 permutations)                 p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
477	observed 0.559 0.549 0.548  largest of the permuted means 0.400 0.374 0.389
478	subjects with no trial predicted as a class (action, interoception, situation): [0 0 0]  over seeds: [[np.int64(0), np.int64(0), np.int64(0)], [np.int64(0), np.int64(0), np.int64(0)], [np.int64(0), np.int64(0), np.int64(0)], [np.int64(0), np.int64(0), np.int64(0)], [np.int64(0), np.int64(0), np.int64(0)]]
479	subjects with precision above 1/3, by class: [20 16 18] of 20
480	
481	
482	=== [26] markdown 
483	**Result: reproduced.** Precision is 0.559, 0.549 and 0.548. None of 500 permutations reaches these values (largest permuted means 0.400, 0.374, 0.389). All three classes pass both Bonferroni thresholds under every reading, seed and
484	variant. No subject lacks predictions of a class, so the treatment of an undefined precision (V2) changes nothing here. p < 0.001 cannot be shown by counting 500 permutations.
485	
486	=== [27] markdown 
487	## fig3-cross-precision-values
488	
489	> Confusion matrices for the self- (left diagram) and cross-analysis (right diagram). Values indicate precision-scores
[... 518 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/oosterwijk-2017-01.yaml",
 "offset": 30,
 "limit": 480
}
```

```
30	outcomes:
31	- claim: fig3-self-above-chance
32	  outcome: reproduced
33	  notebook: within_subject_decoding.ipynb
34	  output: claim:fig3-self-above-chance
35	  notes: Mean precision is 0.576, 0.567 and 0.660 for action, interoception and situation. None of 500
36	    permutations reaches these values; the largest permuted means are 0.387, 0.375 and 0.380, and the
37	    observed ones lie 16 to 23 permuted SDs above the permuted mean. All three classes pass both Bonferroni
38	    thresholds under every reading, seed, quarter of the permutations and variant. With 500 permutations
39	    p < 0.001 cannot be shown by counting; the distance in SDs says how far the scores are from chance.
40	    In each class 19 of 20 subjects have a precision above 1/3. Over the five seeds precision is 0.576
41	    to 0.583, 0.553 to 0.567 and 0.656 to 0.672.
42	  deviations:
43	  - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
44	    correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in
45	    native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
46	    is done after it, as fMRIPrep was run without.
47	  - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels
48	    grouped in 30 bins of autocorrelation. FSL was not run.
49	  - The high-pass filter, confounds and derivatives are not given by the paper (O1 and O2). Four readings
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/oosterwijk-2017-01.yaml",
 "offset": 510
}
```

```
510	  notes: 'Precision is 0.560, 0.542 and 0.656 (paper 0.53, 0.54, 0.61), all within tolerance. The t-tests
511	    against 0.333 give t(12) from 8.92 to 9.70, with p printed as 0.00000, below the paper''s bound of
512	    0.0001. The five seeds and the T1w-space variant agree. It rests on two assumptions: reading (a) of
513	    O1 and O2, and sub-21 as the thirteenth subject. Over the five seeds action is 0.553 to 0.568, interoception
514	    0.528 to 0.554, situation 0.655 to 0.663. Question for the paper''s authors, what high-pass cutoff,
515	    confound regressors and derivatives did the first-level models have (O1 and O2)?'
516	  deviations:
517	  - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
518	    correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in
519	    native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
520	    is done after it, as fMRIPrep was run without.
521	  - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels
522	    grouped in 30 bins of autocorrelation. FSL was not run.
523	  - Standard space is reached with the dataset's own fMRIPrep transform to MNI152NLin2009cAsym, resampled
524	    to the 2 mm MNI152 grid, where the paper names FNIRT. The gray-matter mask and the atlas masks are
525	    those of the authors' package, in FSL's MNI152 space.
526	  - Assumed, a high-pass filter of 100 s, no confound regressors and no temporal derivatives (O1 and O2,
527	    reading a). The paper, supplement and code do not give them. 100 s is FEAT's default, and the Methods
528	    name FEAT and report no change to it; they word the design as one double gamma regressor per trial.
529	    The other readings were not run for this claim, as its criterion does not ask for them.
[... 535 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/ext && cd $TMPDIR/ext
B=https://raw.githubusercontent.com/lukassnoek/SharedStates/8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7
curl -s "https://api.github.com/repos/lukassnoek/SharedStates/git/trees/8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7?recursive=1" | grep '"path"' | head -120
curl -sI https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5
curl -sI https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_from-MNI152NLin2009cAsym_mode-image_xfm.h5
for u in https://raw.githubusercontent.com/mirror-fsl/smoothest/master/smoothest.cc https://raw.githubusercontent.com/fithisux/FSL/master/src/cluster/smoothest.cc https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc; do curl -s -o /dev/null -w "%{http_code} $u\n" $u; done
```

**Agent calls Bash**

```bash
grep -n -i "smoothest\|templateflow\|interpolate" transcripts/oosterwijk-2017/verifier-1.md | cut -c1-400 | head -30; cat tools/entry.py | grep -n "def \|timeout" | head -60; ls docs; cat questions/README.md | head -40; python3 - <<'E'
import json
r=json.load(open('executed/oosterwijk-2017/result.json'));print(str(r)[:1500])
E
```

Result: the fetched text is not kept.

```
556:cd $TMPDIR; for u in https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc https://raw.githubusercontent.com/freesurfer/freesurfer/dev/fsl_rigid_register/x; do curl -s -m 40 -o sm.cc -w "%{http_code} $u\n" $u; done; grep -n -i -E "interpolate|dof|lut\[" sm.cc | head -60
560:200 https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc
568:cd $TMPDIR; head -c 300 sm.cc; curl -sL -m 60 -o sm.cc -w "%{http_code}\n" https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc; grep -c "" sm.cc; 
596:cd $TMPDIR; grep -n -i -E "interpolate|dof|lut\[1[5-9]|lut\[2|dLh" sm.cc | head -40
682:46:class Interpolate {
683:48:  Interpolate() {
688:89:Interpolate interpolate;
699:329:  if(R.tsize() > 1) dLh *= SMOOTHEST::interpolate(v);
743:**Basis.** I read all three notebooks with their outputs, `sharedstates.py`, the claims file (33 claims), the paper and its supplement. I queried the OpenNeuro API for the file list, README and small metadata files. I also read the authors' linked code and FSL's `smoothest.cc`.
828:6. **[affects a conclusion] `smoothness`, used by `clusters`.** The docstring says it follows FSL's `smoothest`, but it omits the degrees-of-freedom correction there, `dLh *= interpolate(dof)`, a factor of 1.067 at 19 df.
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ext; curl -sL https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc -o sm.cc; sed -n 40,345p sm.cc
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/ext; B=https://raw.githubusercontent.com/lukassnoek/SharedStates/8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7/ANALYSES/ORIGINAL_ANALYSES/main
for f in permute_main_analysis.py run_permutation.sh main.py statistics_main_analysis.ipynb analysis_of_spatial_location.ipynb; do curl -s $B/$f -o $f; done
cat permute_main_analysis.py run_permutation.sh; cat main.py
python3 - <<'E'
import json
for f in ['statistics_main_analysis.ipynb','analysis_of_spatial_location.ipynb']:
    n=json.load(open(f))
    for i,c in enumerate(n['cells']):
        s=''.join(c['source'])
        if any(k in s.lower() for k in('weight','perm','voxel','tstat','t-val')):
            print('=====',f,i,c['cell_type']);print(s[:3500])
            for o in c.get('outputs',[]): print('  OUT',''.join(o.get('text',[]))[:1200])
E
```

```
"""
Permutation of main analysis for the SharedStates study.
"""

from __future__ import print_function, division, absolute_import
import glob
import os
import sys
import warnings
import os.path as op
from sklearn.preprocessing import StandardScaler
from sklearn.cross_validation import StratifiedShuffleSplit
from sklearn.svm import SVC
# from sklearn.grid_search import GridSearchCV
from sklearn.pipeline import Pipeline
from scikit_bold.utils.mvp_utils import (MvpResults, DataHandler)
from scikit_bold.transformers.transformers import *

# Turn-off UserWarning to avoid clutter
warnings.filterwarnings('ignore', category=UserWarning)
[... 496 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ext; grep -n -i -A12 "Spatial representation\|feature weights\|permut" paper/10.1093-scan-nsx037.txt | cut -c1-1800 | head -120
curl -s https://raw.githubusercontent.com/lukassnoek/skbold/8f791d725ca0ed4c7519e6480bc5bb98433b2a7c/skbold/postproc/mvp_results.py -o mvp_results.py; grep -n "feat\|mean\|abs\|nan" mvp_results.py | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/ext; date -u; curl -sL https://raw.githubusercontent.com/fithisux/FSL/master/src/cluster/smoothest.cc -o sm5.cc; diff <(tr -d '\r' <sm5.cc) sm.cc | head -40; for p in src/cluster/infer.cc src/fslversion etc/fslversion README README.md; do curl -sL -w "%{http_code} $p\n" -o x_$(basename $p) https://raw.githubusercontent.com/fithisux/FSL/master/$p; done; cat x_infer.cc | sed -n 1,140p | grep -v "^ *//" | head -120
curl -s "https://api.github.com/repos/fithisux/FSL/commits?per_page=3" | grep '"sha"\|"message"\|"date"' | head; curl -s https://api.github.com/repos/fithisux/FSL | grep description
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/ext; (time curl -s -o t.h5 "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5?versionId=12I4TcxX.7j.IpUsizjOlWeIRHGCXKC.") 2>&1; md5sum t.h5; ls -la t.h5
which uv python3.13; cat ../../../$OLDPWD/tools/requirements* 2>/dev/null | head; cd - >/dev/null; sed -n 596,735p tools/entry.py; ls ~/.cache 2>/dev/null; ls -d .venv* /tmp/*venv* 2>/dev/null
```

Result: the fetched text is not kept.

**Agent**

It's 02:50, so there's room. I'll build the locked environment and profile one subject.

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r ~/work/encore-registry/encore-registry/entries/oosterwijk-2017/requirements.lock.txt && echo ok
cat > prof.py <<'E'
import os,sys,time,pickle,cProfile,pstats
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, sharedstates as S
files=S.list_files(); P,have,val,opt=S.sessions(files)
GM=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
sub='sub-08'
t=time.time(); w,gm=S.subject_space(files,sub,val[sub],GM)
o,infos,grid=S.session(files,sub,val[sub],[dict(name=k,kind="trial",**v) for k,v in S.READINGS.items()],gm); print('load',time.time()-t)
D={k:S.merge(v) for k,v in o.items()}
X=D[S.MAIN]; pickle.dump((D,grid,w.__dict__),open('d.pkl','wb')); print(X[0].shape)
t=time.time(); S.mvpa(*X,300,np.random.default_rng(0)); print('ms/iter',(time.time()-t)/300*1e3)
t=time.time(); S.mvpa(*X,20,np.random.default_rng(0),n_perm=50); print('ms/permfit',(time.time()-t)/1000*1e3)
t=time.time(); S.mvpa(*X,200,np.random.default_rng(0),weights=True,perm_weights=1,classify=False); print('ms/weights',(time.time()-t)/200*1e3)
pr=cProfile.Profile();pr.enable();S.mvpa(*X,200,np.random.default_rng(0));pr.disable();pstats.Stats(pr).sort_stats('tottime').print_stats(8)
pts=w(S.mni_points(GM)); M=S.to_mni(X[0],grid['vox'],grid['affine'],pts),S.to_mni(X[2],grid['vox'],grid['affine'],pts)
print('zero cols',(np.abs(M[0]).sum(0)==0).mean(),M[0].shape)
t=time.time(); S.mvpa(M[0],X[1],M[1],X[3],60,np.random.default_rng(0),thresholds=S.THRESHOLDS); print('ms/grid iter',(time.time()-t)/60*1e3)
t=time.time(); S.mvpa(M[0],X[1],M[1],X[3],60,np.random.default_rng(0)); print('ms/mni iter',(time.time()-t)/60*1e3)
E
v/bin/python prof.py
```

```
ok
load 41.590389251708984
(120, 48363)
ms/iter 6.118688583374023
ms/permfit 4.780419588088989
ms/weights 5.891962051391602
         426680 function calls in 1.377 seconds

   Ordered by: internal time
   List reduced from 248 to 8 due to restriction <8>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      200    0.727    0.004    0.728    0.004 /tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/svm/_base.py:312(_dense_fit)
      200    0.153    0.001    0.272    0.001 entries/oosterwijk-2017/sharedstates.py:453(scores)
     5407    0.057    0.000    0.057    0.000 {method 'reduce' of 'numpy.ufunc' objects}
        1    0.041    0.041    1.378    1.378 entries/oosterwijk-2017/sharedstates.py:505(mvpa)
      200    0.021    0.000    0.021    0.000 {built-in method numpy._core._multiarray_umath.c_einsum}
      600    0.017    0.000    0.030    0.000 /tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:142(_var)
      200    0.014    0.000    0.029    0.000 /tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/utils/validation.py:1488(check_random_state)
      201    0.013    0.000    0.014    0.000 /tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_ufunc_config.py:496(inner)
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tf.py <<'E'
import sys,hashlib,io,time
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, h5py, sharedstates as S, nibabel as nib
from joblib import Parallel,delayed
t=time.time()
raw=S.get("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_from-MNI152NLin2009cAsym_mode-image_xfm.h5?versionId=KArAHnLn0MDZebPFoSjiyq_RkbWGKEZI")
print(len(raw),hashlib.md5(raw).hexdigest(),time.time()-t)
f=h5py.File(io.BytesIO(raw))
for k in f['TransformGroup']:
    g=f['TransformGroup'][k]; print(k,g['TransformType'][()],{n:(g[n].shape,g[n].dtype,g[n][:18] if g[n].shape[0]<30 else '') for n in g if n!='TransformType'})
files=S.list_files()
anat=[n for n in files if 'sub-01/' in n and '/anat/' in n and 'fmriprep' in n]; print(*anat,sep='\n')
open('t6.h5','wb').write(raw)
E
v/bin/python tf.py; grep -n -i "harvard\|templateflow\|MNI152NLin6" -r ~/work/encore-registry/encore-registry/entries --include=*.py -l | head
```

```
204735104 b7130989291ddb85642e19940aaec4c1 3.960008144378662
0 [b'CompositeTransform_double_3_3'] {}
1 [b'AffineTransform_double_3_3'] {'TranformFixedParameters': ((3,), dtype('<f8'), array([ 0.06932134, 19.20876694,  2.15001297])), 'TranformParameters': ((12,), dtype('<f8'), array([ 0.98427297,  0.00169264,  0.00292556, -0.00242587,  0.98579251,
        0.00798385, -0.00280946, -0.01336791,  0.96916304, -0.67441879,
        0.07712064,  0.02430494]))}
2 [b'DisplacementFieldTransform_double_3_3'] {'TranformFixedParameters': ((18,), dtype('<f8'), array([193., 229., 193.,  96., 132., -78.,   1.,   1.,   1.,  -1.,   0.,
         0.,   0.,  -1.,   0.,   0.,   0.,   1.])), 'TranformParameters': ((25590063,), dtype('<f8'), '')}
derivatives/fmriprep/sub-01/anat/sub-01_desc-aparcaseg_dseg.nii.gz
derivatives/fmriprep/sub-01/anat/sub-01_desc-aseg_dseg.nii.gz
derivatives/fmriprep/sub-01/anat/sub-01_desc-brain_mask.json
derivatives/fmriprep/sub-01/anat/sub-01_desc-brain_mask.nii.gz
derivatives/fmriprep/sub-01/anat/sub-01_desc-preproc_T1w.json
derivatives/fmriprep/sub-01/anat/sub-01_desc-preproc_T1w.nii.gz
derivatives/fmriprep/sub-01/anat/sub-01_dseg.nii.gz
derivatives/fmriprep/sub-01/anat/sub-01_from-MNI152NLin2009cAsym_to-T1w_mode-image_xfm.h5
derivatives/fmriprep/sub-01/anat/sub-01_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5
derivatives/fmriprep/sub-01/anat/sub-01_from-T1w_to-fsnative_mode-image_xfm.txt
derivatives/fmriprep/sub-01/anat/sub-01_from-fsnative_to-T1w_mode-image_xfm.txt
derivatives/fmriprep/sub-01/anat/sub-01_hemi-L_inflated.surf.gii
derivatives/fmriprep/sub-01/anat/sub-01_hemi-L_midthickness.surf.gii
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/oosterwijk-2017; cat > $TMPDIR/patch1.py <<'E'
p='sharedstates.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R('''  space. fMRIPrep also applied a fieldmap-less distortion correction, which the paper does not mention.
''','''  space. fMRIPrep also applied a fieldmap-less distortion correction, which the paper does not mention and whose effect on
  the results is not known.
''')
R('''- Cluster correction: FSL's Gaussian random field formulas (smoothest, cluster).
''','''- Cluster correction: FSL's Gaussian random field formulas, after smoothest.cc and infer.cc of FSL 5.0.9, with the correction
  of the smoothness for degrees of freedom.
- Standard space: the paper's is MNI152, 2 mm (Methods), the space of FSL and of the Harvard-Oxford, gray-matter and brain masks.
  fMRIPrep normalized to another template, MNI152NLin2009cAsym. A point of MNI152 is therefore taken to MNI152NLin2009cAsym with
  TemplateFlow's transform between the two templates (MNI152NLin6Asym is FSL's MNI152), and from there to the subject.
''')
R('''CLASSES = ["action"''','''# TemplateFlow's transform between the two templates, pinned by the version of the object and its MD5.
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_from-MNI152NLin2009cAsym_mode-image_xfm.h5?versionId=KArAHnLn0MDZebPFoSjiyq_RkbWGKEZI"
TEMPLATE_MD5 = "b7130989291ddb85642e19940aaec4c1"
CLASSES = ["action"''')
R('''import io
import json
''','''import hashlib
import io
import json
''')
# points
R('''def gm_in_t1w(warp, gm_mni, grid):
    """The code's gray-matter mask (values above 0) on the functional grid: the voxels that hold a mask voxel's centre, sampled at
    1 mm so that no functional voxel is skipped."""
    ijk = np.array(np.nonzero(gm_mni)).T
    pts = np.concatenate([nib.affines.apply_affine(MNI_AFFINE, ijk + np.array([a, b, c])) for a in (-.25, .25) for b in (-.25, .25) for c in (-.25, .25)])
    q = np.round(nib.affines.apply_affine(np.linalg.inv(grid["affine"]), warp(pts))).astype(int)
''','''def standard_points(gm, brain=None, template=None):
    """Voxel centres of the masks (FSL's MNI152, 2 mm) as points of MNI152NLin2009cAsym, where fMRIPrep's transforms start.
    gm: gray matter; gm8: the same sampled at 1 mm, for gm_in_t1w; brain: brain mask; brain_linear: with the affine part of the
    template transform alone (reading O6 b); brain_direct: without the template transform, as if the two templates were one."""
    raw = get(TEMPLATE)
    assert hashlib.md5(raw).hexdigest() == TEMPLATE_MD5
    t = Warp(raw)
    ijk = np.array(np.nonzero(gm)).T
    q = np.concatenate([nib.affines.apply_affine(MNI_AFFINE, ijk + np.array([a, b, c])) for a in (-.25, .25) for b in (-.25, .25) for c in (-.25, .25)])
    P = dict(gm=t(mni_points(gm)), gm8=t(q))
    if brain is not None:
        b = mni_points(brain)
        P.update(brain=t(b), brain_linear=t(b, True), brain_direct=b, template=template[brain].astype("f4"))
    return P


def gm_in_t1w(warp, gm8, grid):
    """The code's gray-matter mask (values above 0) on the functional grid: the voxels that hold a mask voxel's centre, sampled at
    1 mm so that no functional voxel is skipped."""
    q = np.round(nib.affines.apply_affine(np.linalg.inv(grid["affine"]), warp(gm8))).astype(int)
''')
# mvpa
R('''         perm_weights=0, classify=True):''','''         perm_weights=0, classify=True, snapshots=()):''')
R('''    full_train: fit on all trials''','''    snapshots: numbers of iterations after which the running averages of the weights are kept too.
    full_train: fit on all trials''')
a=s.index("        for j, th in enumerate(thresholds):\n"); b=s.index("            if classify:\n                m = svc(K")
s=s[:a]+'''        cand = np.nonzero(sc > thresholds[0])[0]
        shell = np.searchsorted(thresholds, sc[cand]) - 1     # the highest threshold each voxel passes (thresholds ascend)
        G, GO = np.zeros((len(ys), len(ys)), "f4"), np.zeros((len(to), len(ys)), "f4")
        for j in range(nt)[::-1]:                           # from the highest threshold down, so that each voxel enters the kernel once
            sel = cand[shell == j]
            nv[:j + 1] += len(sel)
            if len(sel):
                Z = S.scaled(sel)
                G += Z.T @ Z
                GO += ((Vo[np.ix_(sel, to)] - S.mean[sel, None]) / S.sd[sel, None]).T @ Z
            if not (shell >= j).any():                      # no voxel passes: the test trials get no prediction
                continue
            K = G[np.ix_(tr, tr)].astype(float)
            Ks, Ko = G[np.ix_(ts, tr)].astype(float), GO[:, tr].astype(float)
'''+s[b:]
R('''        if halves and it == iterations // 2 - 1:''','''        if it + 1 in snapshots:
            kept[it + 1] = weight_averages(W, Wa, Wn, U)
        if halves and it == iterations // 2 - 1:''')
R('''    half = None
    for it''','''    half, kept = None, {}
    for it''')
R('''        with np.errstate(invalid="ignore", divide="ignore"):
            r["chosen"] = Wn[0] / iterations        # fraction of iterations that selected each voxel
            r["w"] = np.nan_to_num(W / Wn)          # signed mean over the iterations that selected the voxel (mvp_results.py)
            r["wabs"] = np.nan_to_num(Wa / Wn)      # absolute values before averaging over iterations (second reading)
            r["perm_w"] = np.nan_to_num(U / Wn)     # permuted runs x (signed, absolute) x pairs x voxels
    return r
''','''        r["chosen"] = Wn[0] / iterations            # fraction of iterations that selected each voxel
        r["weights"] = {**kept, iterations: weight_averages(W, Wa, Wn, U)}
    return r


def weight_averages(W, Wa, Wn, U):
    """Averages over the iterations that selected a voxel (mvp_results.py): of the signed weights, of their absolute values (second
    reading), and of the same from the permuted runs, each pairs x voxels."""
    with np.errstate(invalid="ignore", divide="ignore"):
        d = dict(signed=W / Wn, absolute=Wa / Wn)
        for p in range(len(U)):
            d[f"perm{p + 1}_signed"], d[f"perm{p + 1}_absolute"] = U[p, 0] / Wn, U[p, 1] / Wn
    return {k: np.nan_to_num(v) for k, v in d.items()}
''')
# smoothness
a=s.index("def smoothness(res, mask):"); b=s.index("# ---------------------------------------------------------------- condition-average decoding (Supp")
s=s[:a]+'''# smoothest.cc's table of the correction for degrees of freedom, from 15 to 20
DOF_TABLE = {15: 1.0913060, 16: 1.0839261, 17: 1.0776276, 18: 1.0721920, 19: 1.0674553, 20: 1.0632924}


def dof_factor(v):
    """The factor smoothest puts on |Lambda|^(1/2): the square root of an interpolation in its table, as its code computes it (at a
    tabulated v that is the table's value plus its last step)."""
    a, b = DOF_TABLE[v - 1], DOF_TABLE[v]
    return ((b - a) + b) ** .5


def smoothness(res, mask):
    """FSL smoothest: |Lambda|^(1/2) (dlh) and FWHM in voxels from the correlation of neighbouring standardized residuals, over the
    voxels whose lower neighbours on all three axes are in the mask, with the correction for n - 1 degrees of freedom."""
    r = res - res.mean(0)
    r = r / r.std(0)
    V = np.zeros((len(r), *mask.shape), "f4")
    V[:, mask] = r
    c = (slice(1, None),) * 3
    near = [tuple(slice(0, -1) if k == ax else slice(1, None) for k in range(3)) for ax in range(3)]
    use = mask[c] & np.all([mask[n] for n in near], 0)
    a = V[(slice(None), *c)][:, use].astype(float)
    s = []
    for n in near:
        b = V[(slice(None), *n)][:, use]
        s.append(np.sqrt(-1 / (4 * np.log((a * b).sum() / (.5 * (a * a + b * b)).sum()))))
    return 8 ** -.5 / np.prod(s) * dof_factor(len(res) - 1), np.array(s) * 2.3548


def cluster_p(V, thr, dlh):
    """FSL's infer.cc: the p of a cluster of k voxels above thr in a search volume of V voxels."""
    Em = V * dlh * (2 * np.pi) ** -2 * (thr ** 2 - 1) * np.exp(-thr ** 2 / 2)
    beta = (special.gamma(2.5) * Em / (V * stats.norm.sf(thr))) ** (2 / 3)
    return lambda k: 1 - np.exp(-Em * np.exp(-beta * k ** (2 / 3)))


def label_clusters(z, mask, thr):
    """26-connected clusters of voxels above thr: the labels and the sizes (label 0 is the background)."""
    Z = np.zeros(mask.shape)
    Z[mask] = z
    lab, n = ndimage.label(Z > thr, np.ones((3, 3, 3)))
    return lab, np.bincount(lab.ravel())


def clusters(z, mask, thr, dlh, alpha=.05):
    """FSL cluster: clusters above thr with a Gaussian random field p below alpha. Returns the map of significant voxels and the
    smallest significant size."""
    p = cluster_p(mask.sum(), thr, dlh)
    lab, size = label_clusters(z, mask, thr)
    ok = p(size) < alpha
    ok[0] = False
    k = np.arange(1, 5000)
    return ok[lab], int(k[p(k) < alpha][0])


'''+s[b:]
# jobs
R('''def subject_space(files, sub, ses, gm_mni):''','''def subject_space(files, sub, ses, pts):''')
R('''gm_in_t1w(w, gm_mni, dict(''','''gm_in_t1w(w, pts["gm8"], dict(''')
R('''def job_validation(files, sub, ses, gm_mni, n):
    """Every within-subject analysis of the validation set for one subject. n: numbers of iterations and permutations."""
    w, gm = subject_space(files, sub, ses, gm_mni)''','''def job_validation(files, sub, ses, pts, n):
    """Every within-subject analysis of the validation set for one subject. pts: standard_points. n: numbers of iterations and permutations."""
    w, gm = subject_space(files, sub, ses, pts)''')
a=s.index('    R["main"] = [mvpa(Xs, ys, Xo, yo, n["main"], rng_for(a, sub, k)) for k in OFFSETS]\n'); b=s.index('    if sub == "sub-02":')
s=s[:a]+'''    R["main"] = [mvpa(Xs, ys, Xo, yo, n["main"] if k == 0 else n["main_seed"], rng_for(a, sub, k)) for k in OFFSETS]
    R["readings"] = {k: R["main"][0] if k == MAIN else mvpa(*D[k], n["reading"], rng_for(a, sub)) for k in D}
    R["V1"] = mvpa(Xs, ys, Xo, yo, n["V1"], rng_for(a, sub), order="code")
    R["perm"] = {k: mvpa(*D[k], n["perm_iter"], rng_for(a, sub, stream=1), n_perm=n["perm"] if k == MAIN else n["perm_reading"]) for k in D}
    R["perm_V1"] = mvpa(Xs, ys, Xo, yo, n["perm_iter"], rng_for(a, sub, stream=1), order="code", n_perm=n["perm_reading"])
    g = rng_for(a, sub, stream=2)
    R["V3"] = [mvpa(Xs, ys, Xo, yo, n["perm_iter"], g, perm_whole=True) for _ in range(n["perm_whole"])]
    R["long"] = mvpa(Xs, ys, Xo, yo, 4 * n["perm_iter"], g, n_perm=60) if int(sub[-2:]) <= 4 else None
    back = lambda d: (d[2], d[3], d[0], d[1])           # the roles of the tasks exchanged
    R["o2s"] = [mvpa(Xo, yo, Xs, ys, n["o2s"], rng_for(b, sub, k)) for k in OFFSETS]
    R["o2s_readings"] = {k: R["o2s"][0] if k == MAIN else mvpa(*back(D[k]), n["o2s"], rng_for(b, sub)) for k in D}
    R["o2s_full"] = mvpa(Xo, yo, Xs, ys, n["o2s"], rng_for(b, sub), full_train=True)
    R["o2s_perm"] = {k: mvpa(*back(D[k]), n["perm_iter"], rng_for(b, sub, stream=1), n_perm=n["o2s_perm"] if k == MAIN else n["perm_reading"]) for k in D}
'''+s[b:]
a=s.index('def job_optimization('); b=s.index('def job_group(')
s=s[:a]+'''def job_optimization(files, sub, ses, pts, n):
    """Every analysis of the optimization set for one subject: patterns in standard space (MNI, 2 mm) and, as a variant, in T1w space.
    The parameter search of Supplementary Table 2 is run under every reading."""
    w, gm = subject_space(files, sub, ses, pts)
    a, b = "figs3-optimization-self", "figs2-optimal-parameters"
    specs = [dict(name=(k, f"{f} mm"), kind="trial", fwhm=f, **v) for k, v in READINGS.items() for f in KERNELS]
    specs += [dict(name=(k, "low-pass"), kind="trial", lp=2, **v) for k, v in READINGS.items()]
    specs = sorted(specs, key=lambda s: s.get("fwhm", 5))           # equal kernels together, so that each smoothing is done once
    o, infos, grid = session(files, sub, ses, specs, gm)
    p = w(pts["gm"])
    R = dict(sub=sub, ses=ses, infos=infos, voxels=int(grid["vox"].sum()), native=mvpa(*merge(o[MAIN, "5 mm"]), n["main_seed"], rng_for(a, sub)), readings={})
    S2 = R["search"] = {(k, j): dict(grid={}, tests={}) for k in READINGS for j in range(5 if k == MAIN else 1)}
    for k, s in list(o):
        Xs, ys, Xo, yo = merge(o.pop((k, s)))
        D = to_mni(Xs, grid["vox"], grid["affine"], p), ys, to_mni(Xo, grid["vox"], grid["affine"], p), yo
        its = [n["grid"]] + [n["grid_seed"]] * 4 if k == MAIN else [n["grid_reading"]]
        if s == "5 mm":
            if k == MAIN:
                R["main"] = [mvpa(*D, n["main"] if j == 0 else n["main_seed"], rng_for(a, sub, j)) for j in OFFSETS]
            R["readings"][k] = R["main"][0] if k == MAIN else mvpa(*D, n["main"], rng_for(a, sub))
        for j, i in enumerate(its):
            g = lambda: rng_for(b, sub, OFFSETS[j])
            if s == "5 mm":
                S2[k, j]["tests"] = {t: mvpa(*D, i, g(), n_test=t) for t in (1, 2, 3, 4, 5)}
            if s == "low-pass":
                S2[k, j]["lowpass"] = mvpa(*D, i, g())
            else:
                S2[k, j]["grid"][s] = mvpa(*D, i, g(), thresholds=THRESHOLDS)
        del D, Xs, Xo
    return R


'''+s[b:]
a=s.index('def job_group('); b=s.index('def job_events(')
s=s[:a]+'''def job_group(files, sub, ses, pts, n):
    """Condition contrasts in standard space under every reading, condition t-values for Supplementary Figure 8, and SVM weights."""
    w, gm = subject_space(files, sub, ses, pts)
    specs = [dict(name=("trial", k), kind="trial", **v) for k, v in READINGS.items()] + [dict(name=k, kind="condition", **v) for k, v in READINGS.items()]
    o, infos, grid = session(files, sub, ses, specs, gm)
    A = grid["affine"]
    P = {"nonlinear": w(pts["brain"]), "linear": w(pts["brain_linear"], True), "direct": w(pts["brain_direct"])}
    R = dict(sub=sub, maps={}, cond={}, registration_r=min(i["registration_r"] for i in infos))
    t1, _, ta = nifti(read_bytes(files, f"derivatives/fmriprep/{sub}/anat/{sub}_desc-preproc_T1w.nii.gz"))
    R["t1_r"] = {k: float(np.corrcoef(sample(t1, ta, p), pts["template"])[0, 1]) for k, p in P.items()}      # the subject's T1w against FSL's MNI152 brain
    del t1
    for k, warp in [(k, "nonlinear") for k in READINGS] + [(MAIN, "linear"), (MAIN, "direct")]:
        for task, runs in (("self", RUNS[:2]), ("other", RUNS[2:])):
            c = [to_mni(o[k][r][0][3:], o[k][r][2], A, P[warp]) for r in runs]
            v = [to_mni(o[k][r][1][3:], o[k][r][2], A, P[warp]) for r in runs]
            m = [to_mni(np.ones((1, o[k][r][2].sum())), o[k][r][2], A, P[warp])[0] > .95 for r in runs]
            # O5: fixed-effects average over the two SF runs
            R["maps"][k, warp, task] = (np.mean(c, 0), np.sum(v, 0) / len(runs) ** 2, np.all(m, 0))
    g = w(pts["gm"])
    for k in READINGS:
        R["cond"][k] = [to_mni(np.nan_to_num(o[k][r][0][:3] / np.sqrt(o[k][r][1][:3])), o[k][r][2], A, g) for r in RUNS]
    R["w"] = {}
    for k in READINGS:
        D = merge(o["trial", k])
        for off in OFFSETS if k == MAIN else OFFSETS[:1]:
            i = n["weights"][-1] if (k, off) == (MAIN, 0) else n["weights_short"]
            r = mvpa(*D, i, rng_for("fig4-weight-regions", sub, off), weights=True, perm_weights=2, classify=False, snapshots=n["weights"])
            R["w"][k, off] = {m: {q: np.abs(to_mni(x, grid["vox"], A, P["nonlinear"])).mean(0) for q, x in W.items()} for m, W in r["weights"].items()}
    return R


'''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/patch1.py && cat > $TMPDIR/t2.py <<'E'
import os,sys,time,pickle
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, sharedstates as S
D,grid,wd=pickle.load(open('d.pkl','rb')); w=S.Warp.__new__(S.Warp); w.__dict__=wd
GM=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
TV=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]; B=TV>0
t=time.time(); P=S.standard_points(GM,B,TV); print('points',time.time()-t,'s; shift of template step, mm: median',np.median(np.linalg.norm(P['brain']-P['brain_direct'],axis=1)),'95%',np.percentile(np.linalg.norm(P['brain']-P['brain_direct'],axis=1),95))
X=D[S.MAIN]
t=time.time(); r=S.mvpa(*X,1000,np.random.default_rng(0)); print('ms/iter',(time.time()-t)); print(S.precision(r['self'][0]))
t=time.time(); r=S.mvpa(*X,400,np.random.default_rng(0),weights=True,perm_weights=2,classify=False,snapshots=(100,400)); print('ms/weights',(time.time()-t)/400*1e3, list(r['weights']))
p=w(P['gm']); M=S.to_mni(X[0],grid['vox'],grid['affine'],p),X[1],S.to_mni(X[2],grid['vox'],grid['affine'],p),X[3]
t=time.time(); a=S.mvpa(*M,80,np.random.default_rng(0),thresholds=S.THRESHOLDS); print('ms/grid iter',(time.time()-t)/80*1e3,a['voxels'])
for th in (1.5,2.5):
    print(th,S.mvpa(*M,80,np.random.default_rng(0),thresholds=(th,))['self'][0].tolist(),a['self'][S.THRESHOLDS.index(th)].tolist())
# synthetic smoothness check
from scipy import ndimage
g=np.random.default_rng(1); m=np.ones((50,50,50),bool)
e=np.array([ndimage.gaussian_filter(g.standard_normal((70,)*3),2)[10:60,10:60,10:60] for _ in range(20)]).reshape(20,-1)
print('FWHM expected',2*2.3548,S.smoothness(e,m),'factor',S.dof_factor(19))
E
cd $TMPDIR && v/bin/python t2.py; date -u
```

```
points 5.137572765350342 s; shift of template step, mm: median 1.5208328248333827 95% 2.8369338993235766
ms/iter 6.008536338806152
[0.35897436 0.30952381 0.23076923]
ms/weights 8.753280639648438 [100, 400]
ms/grid iter 70.56948244571686 [17846.0875  7272.725   2688.3      893.15     280.5625    91.5875
    30.8   ]
1.5 [[13, 10, 17], [13, 12, 15], [16, 9, 15]] [[13, 11, 16], [12, 13, 15], [16, 9, 15]]
2.5 [[14, 15, 11], [11, 17, 12], [15, 14, 11]] [[13, 13, 14], [8, 16, 16], [14, 17, 9]]
FWHM expected 4.7096 (np.float64(0.05040906206281246), array([4.55123311, 4.54907901, 4.5600022 ])) factor 1.0308824375262196
Fri Jan  1 02:53:40 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > t3.py <<'E'
import os,sys,time,pickle,cProfile,pstats
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, sharedstates as S
D,grid,wd=pickle.load(open('d.pkl','rb')); w=S.Warp.__new__(S.Warp); w.__dict__=wd
GM=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
P=S.standard_points(GM); X=D[S.MAIN]; p=w(P['gm'])
M=S.to_mni(X[0],grid['vox'],grid['affine'],p),X[1],S.to_mni(X[2],grid['vox'],grid['affine'],p),X[3]
# one iteration, fixed classifier seed: nested kernels against each threshold alone
o=S.svc; S.svc=lambda K,y,rs,tol=1e-3:o(K,y,0,tol)
a=S.mvpa(*M,1,np.random.default_rng(5),thresholds=S.THRESHOLDS)
for j,t in enumerate(S.THRESHOLDS):
    b=S.mvpa(*M,1,np.random.default_rng(5),thresholds=(t,)); print(t,(a['self'][j]==b['self'][0]).all(),(a['cross'][j]==b['cross'][0]).all(),a['voxels'][j]==b['voxels'][0])
S.svc=o
pr=cProfile.Profile();pr.enable();S.mvpa(*M,60,np.random.default_rng(0),thresholds=S.THRESHOLDS);pr.disable();pstats.Stats(pr).sort_stats('tottime').print_stats(7)
E
v/bin/python t3.py
```

```
1.5 True True True
1.75 True True True
2.0 True True True
2.25 True True True
2.5 True True True
2.75 True True True
3.0 True True True
         807116 function calls in 4.475 seconds

   Ordered by: internal time
   List reduced from 252 to 7 due to restriction <7>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      420    2.664    0.006    2.666    0.006 /tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/svm/_base.py:312(_dense_fit)
        1    0.527    0.527    4.476    4.476 entries/oosterwijk-2017/sharedstates.py:528(mvpa)
       60    0.236    0.004    0.397    0.007 entries/oosterwijk-2017/sharedstates.py:476(scores)
      420    0.194    0.000    0.194    0.000 entries/oosterwijk-2017/sharedstates.py:500(scaled)
     2779    0.100    0.000    0.100    0.000 {method 'reduce' of 'numpy.ufunc' objects}
        3    0.036    0.012    0.036    0.012 {built-in method numpy.ascontiguousarray}
      420    0.029    0.000    0.062    0.000 /tmp/claude-1001/v/lib/python3.13/site-packages/sklearn/utils/validation.py:1488(check_random_state)
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/oosterwijk-2017; cat > $TMPDIR/patch2.py <<'E'
import json
p='sharedstates.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R('''cross=np.stack([confusion(P, yo) for P in Po]), voxels=nv / iterations)''','''cross=np.stack([confusion(P, yo) for P in Po]), voxels=nv / iterations,
             votes=(Ps[0], Po[0]), labels=(ys, yo))          # votes: class probabilities summed over iterations, first threshold''')
R('def job_optimization(files, sub, ses, pts, n):','def job_optimization(files, sub, ses, pts, n, keys):')
R('''    The parameter search of Supplementary Table 2 is run under every reading."""''','''    The parameter search of Supplementary Table 2 is run under every reading. keys: the readings this job does."""''')
R('for k, v in READINGS.items() for f in KERNELS]','for k, v in READINGS.items() if k in keys for f in KERNELS]')
R('kind="trial", lp=2, **v) for k, v in READINGS.items()]','kind="trial", lp=2, **v) for k, v in READINGS.items() if k in keys]')
R('''voxels=int(grid["vox"].sum()), native=mvpa(*merge(o[MAIN, "5 mm"]), n["main_seed"], rng_for(a, sub)), readings={})''','''voxels=int(grid["vox"].sum()), readings={})
    if MAIN in keys:
        R["native"] = mvpa(*merge(o[MAIN, "5 mm"]), n["main_seed"], rng_for(a, sub))''')
R('for k in READINGS for j in range(5 if k == MAIN else 1)}','for k in keys for j in range(5 if k == MAIN else 1)}')
open(p,'w').write(s)

def nbk(name,f):
    nb=json.load(open(name)); C=nb['cells']
    src=lambda i:''.join(C[i]['source'])
    def put(i,t): C[i]['source']=t.splitlines(True)
    def sub(i,a,b,n=1):
        t=src(i); assert t.count(a)==n,(name,i,t.count(a),a[:70]); put(i,t.replace(a,b))
    f(C,src,put,sub); json.dump(nb,open(name,'w'),indent=1,ensure_ascii=False); open(name,'a').write('\n')

FP='''def fmtp(p, n):
    """p-values counted over n permutations; none above the observed value is printed as below 1/n."""
    return " ".join(f"<{1 / n:.4f}" if v == 0 else f"{v:.4f}" for v in np.atleast_1d(p))
'''
def W(C,src,put,sub):
    sub(1,'print(S.DATASET','PTS = S.standard_points(GM)                                             # the mask in the template fMRIPrep normalized to\nprint(S.DATASET')
    put(3,'''# Every analysis of this notebook, one subject a job. Settings: iterations and permutations.
N = dict(main=3000, main_seed=600, reading=1500, V1=600, perm_iter=20, perm=400, perm_reading=80, perm_whole=40, o2s=300, o2s_perm=300)
start = time.time()
R = Parallel(4)(delayed(S.job_validation)(files, s, ses, PTS, N) for s, ses in sorted(validation.items()))
print(len(R), "subjects,", round((time.time() - start) / 60, 1), "min;", N)''')
    sub(5,'print(f"largest translation','print("  lowest of each subject\'s three runs:", {k: round(v, 3) for k, v in I.groupby("sub").registration_r.min().items()})\nprint(f"largest translation')
    a=src(15); i=a.index('main = {w:'); j=a.index('def p_value')
    a=a[:i]+'''main = {w: [get(lambda r: r["main"][k], w) for k in range(5)] for w in ("self", "cross")}
def pooled_votes(r, w):
    """All iterations of the five seeds voting together."""
    i = ("self", "cross").index(w)
    return S.confusion(sum(m["votes"][i] for m in r["main"]), r["main"][0]["labels"][i])
pool = {w: np.array([pooled_votes(r, w) for r in R]) for w in main}
read = {k: {w: get(lambda r: r["readings"][k], w) for w in main} for k in S.READINGS if k != S.MAIN}
v1 = {w: get(lambda r: r["V1"], w) for w in main}
null = {k: {w: np.array([r["perm"][k]["perm_" + w] for r in R]) for w in main} for k in S.READINGS}      # subjects x permutations x 3 x 3
null_v1 = {w: np.array([r["perm_V1"]["perm_" + w] for r in R]) for w in main}
v3 = {w: np.array([[q[w][0] for q in r["V3"]] for r in R]) for w in main}
# every run of the self-to-other analysis: the claim's seed first, which decides the outcomes
ROWS = [(f"main, seed +{o}, {N['main'] if i == 0 else N['main_seed']} iterations", {w: main[w][i] for w in main}) for i, o in enumerate(S.OFFSETS)]
ROWS += [(f"main, the five pooled, {N['main'] + 4 * N['main_seed']} iterations", pool)] + [(f"reading {k}", v) for k, v in read.items()] + [("V1, order of the code", v1)]

'''+a[j:]
    i=a.index('rows = [(f"main, seed'); j=a.index('for name, v in rows:')
    a=a[:i]+a[j:].replace('for name, v in rows:','for name, v in ROWS:').replace('{name:32s}','{name:42s}')
    a=a.replace('def outcome(all_hold',FP+'def outcome(all_hold',1)
    put(15,a)
    sub(19,'''    rows = {f"reading {k} ({null[k][w].shape[1]} permutations)": p_value(read[k][w], null[k][w], f) for k in S.READINGS}
    rows.update({f"main, seed +{o} ({null[S.MAIN][w].shape[1]} permutations)": p_value(main[w][i], null[S.MAIN][w], f) for i, o in enumerate(S.OFFSETS)})
''','''    size = lambda q: q.shape[1]
    rows = {f"main, seed +{o}": (p_value(main[w][i], null[S.MAIN][w], f), size(null[S.MAIN][w])) for i, o in enumerate(S.OFFSETS)}
    rows.update({f"reading {k}": (p_value(read[k][w], null[k][w], f), size(null[k][w])) for k in read})
''')
    sub(19,'] = p_value(main[w][0], q, f)','] = p_value(main[w][0], q, f), size(q)')
    sub(19,'''rows["V1, order of the code"] = p_value(v1[w], null[S.MAIN][w], f)''','''rows["V1, order of the code, with its own null"] = p_value(v1[w], null_v1[w], f), size(null_v1[w])''')
    sub(19,'p_value(main[w][0], null[S.MAIN][w], f, np.nan)','p_value(main[w][0], null[S.MAIN][w], f, np.nan), size(null[S.MAIN][w])')
    sub(19,'''rows[f"V3, labels shuffled once ({v3[w].shape[1]} permutations)"] = p_value(main[w][0], v3[w], f)''','''rows["V3, labels shuffled once"] = p_value(main[w][0], v3[w], f), size(v3[w])''')
    sub(19,'for k, p in rows.items():','for k, (p, n) in rows.items():')
    sub(19,'print(f"{k:58s} p {fmt(p, 4)} ','print(f"{k:42s} {n:4d} permutations  p {fmtp(p, n)} ')
    a=src(22); i=a.index('runs = lambda'); j=a.index('values(runs("self"')
    a=a[:i]+'runs = lambda w, f: [(k, f(v[w]).mean(0)) for k, v in ROWS]\n'+a[j:]; put(22,a.replace('{name:32s}','{name:42s}'))
    for c in (37,40,43,46,49): pass
    a=src(37); i=a.index('for name, C in ['); j=a.index(':\n',i); put(37,(a[:i]+'for name, C in [(k, v["cross"]) for k, v in ROWS]'+a[j:]).replace('{name:32s}','{name:42s}'))
    for c,new in ((40,'for name, a, b in [(k, v["self"], v["cross"]) for k, v in ROWS]'),(43,'for name, a, b in [(k, v["self"], v["cross"]) for k, v in ROWS]'),(46,'for name, C in [(k, v["self"]) for k, v in ROWS]'),(49,'for name, C in [(k, v["cross"]) for k, v in ROWS]')):
        a=src(c); i=a.index('for name, '); j=a.index(':\n',i); put(c,(a[:i]+new+a[j:]).replace('{name:32s}','{name:42s}'))
    sub(40,'print("Spearman, main:"','''lo = [min(s) for s in zip(*[(score(v["self"]).min(), score(v["cross"]).min()) for _, v in ROWS])]
print("Spearman, main:"''')
    sub(40,'''lo = [min(s) for s in zip(*[(score(v["self"]).min(), score(v["cross"]).min()) for _, v in ROWS])]
''','')
    sub(40,'print("Spearman, main:", stats.spearmanr(score(main["self"][0]), score(main["cross"][0])))','''for name, v in (ROWS[0], ROWS[5]):
    a, b = score(v["self"]), score(v["cross"])
    keep = np.array([r["sub"] != "sub-08" for r in R])
    s, d = stats.spearmanr(a, b), stats.pearsonr(a[keep], b[keep])
    print(f"{name}: Spearman rho {s.statistic:.2f}, p = {s.pvalue:.3f}; Pearson without sub-08, the lowest on both, r = {d.statistic:.2f}, p = {d.pvalue:.3f}")''')
    put(52,'''print("The criterion's split, 13 against 7. Only 12 validation subjects have a second session in the dataset, so each of the other eight is taken as the thirteenth in turn. p of each split:")
rest = T.subject[~T.optimization].tolist()
print(" " * 42, " ".join(rest), " below 0.05")
for name, v in ROWS:
    x, p = score(v["cross"]), []
    for s in rest:
        g = (T.optimization | (T.subject == s)).values
        t = stats.ttest_ind(x[g], x[~g])
        p.append(t.pvalue)
        if name == ROWS[0][0]:
            ci = t.confidence_interval()
            print(f"   with {s}: in the set less not in it {x[g].mean() - x[~g].mean():+.3f}, 95% interval {ci.low:+.3f} to {ci.high:+.3f}, t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.3f}  -> {outcome(t.pvalue >= .05, False)}")
    print(f"{name:42s} {' '.join(f'{q:6.3f}' for q in p)}  {sum(q < .05 for q in p)} of 8")
print("\\nThe criterion's variant, the split of the authors' notebook and of the dataset's files:")
two_groups(T.optimization.values, "in the set against not in it,")''')
    a=src(55)
    a=a.replace('''o2n = np.array([r["o2s_perm"]["perm_cross"] for r in R])''','''o2n = np.array([r["o2s_perm"][S.MAIN]["perm_cross"] for r in R])''')
    a=a.replace('p_value(o2s[0], q, f))','p_value(o2s[0], q, f), q.shape[1])').replace('(C, p_value(C, o2n, f))','(C, p_value(C, o2n, f), o2n.shape[1])').replace('(full, p_value(full, o2n, f))','(full, p_value(full, o2n, f), o2n.shape[1])').replace('pooled(o2s[0], o2n, f))','pooled(o2s[0], o2n, f), o2n.shape[1])')
    a=a.replace('''    for i, q in enumerate(np.array_split(o2n''','''    for k in read:
        C, q = get(lambda r: r["o2s_readings"][k], "cross"), np.array([r["o2s_perm"][k]["perm_cross"] for r in R])
        rows[f"reading {k}"] = (C, p_value(C, q, f), q.shape[1])
    for i, q in enumerate(np.array_split(o2n''')
    a=a.replace('for k, (C, p) in direction','for k, (C, p, n) in direction').replace('p {fmt(p, 4)}  below','p {fmtp(p, n)}  below')
    put(55,a)
def O(C,src,put,sub):
    sub(1,'print(S.DATASET','PTS = S.standard_points(GM)                                             # the mask in the template fMRIPrep normalized to\nprint(S.DATASET')
    put(3,'''# Every analysis of this notebook, two jobs a subject: the main reading, and the three others. Settings: iterations.
N = dict(main=500, main_seed=200, grid=500, grid_seed=50, grid_reading=50)
start = time.time()
KEYS = [(S.MAIN,), tuple(k for k in S.READINGS if k != S.MAIN)]
J = Parallel(4)(delayed(S.job_optimization)(files, s, ses, PTS, N, keys) for keys in KEYS for s, ses in sorted(optimization.items()))
R = [dict(a, readings={**a["readings"], **b["readings"]}, search={**a["search"], **b["search"]}) for a, b in zip(J[:len(optimization)], J[len(optimization):])]
print(len(R), "subjects,", round((time.time() - start) / 60, 1), "min;", N)''')
    a=src(7); i=a.index('rows = ['); j=a.index('def table')
    put(7,a[:i]+'''both = ("self", "cross")
rows = [(f"MNI, seed +{o}", {w: get(lambda r: r["main"][k], w) for w in both}) for k, o in enumerate(S.OFFSETS)]
rows += [(f"reading {k}", {w: get(lambda r: r["readings"][k], w) for w in both}) for k in S.READINGS if k != S.MAIN]
rows += [("variant, T1w space", {w: get(lambda r: r["native"], w) for w in both})]
'''+a[j:].replace('{name:20s}','{name:32s}').replace('{fmt(t.pvalue, 5)}','{" ".join(f"{p:.1e}" for p in t.pvalue)}'))
    a=src(15); i=a.index('perf = lambda')
    put(15,'''def each(f):
    """Performance of each subject (precision averaged over classes): self, cross and their average."""
    a, b = (prec(np.array([f(r)[w] for r in R])).mean(-1) for w in ("self", "cross"))
    return np.array([a, b, (a + b) / 2])                             # 3 x subjects (x thresholds)
def steps(key):
    """Each step's options, with the performance of every subject: 3 (self, cross, average) x subjects."""
    G = {f: each(lambda r: dict(self=r["search"][key]["grid"][f"{f} mm"]["self"], cross=r["search"][key]["grid"][f"{f} mm"]["cross"])) for f in S.KERNELS}
    grid = {(f, th): G[f][..., j] for f in S.KERNELS for j, th in enumerate(S.THRESHOLDS)}
    one = lambda g: each(lambda r: {w: g(r["search"][key])[w][0] for w in ("self", "cross")})
    tests = {t: one(lambda s: s["tests"][t]) for t in range(1, 6)}
    return grid, {"none": tests[4], "2 s": one(lambda s: s["lowpass"])}, tests
def best(d):
    o = sorted(d, key=lambda k: -d[k])
    return o[0], d[o[0]] - d[o[1]], o[1]
PAPER = [(5, 2.25), "none", 4]
def judge(ch):
    """The outcome from the options chosen in the three steps run. The fourth, not run, could add one match."""
    hit = sum(a == b for a, b in zip(ch, PAPER))
    return hit, outcome(False, hit >= 2 or ch[0][0] == 5)
RUNS_ = [((S.MAIN, j), f"seed +{o}", N["grid"] if j == 0 else N["grid_seed"]) for j, o in enumerate(S.OFFSETS)] + [((k, 0), f"reading {k}", N["grid_reading"]) for k in S.READINGS if k != S.MAIN]
T = {key: steps(key) for key, *_ in RUNS_}
grid, low, tests = T[S.MAIN, 0]
for i, w in enumerate(("self", "cross", "average")):
    print(f"step 1, {w}: kernel (rows, mm) by threshold")
    print(pd.DataFrame([[grid[f, th][i].mean() for th in S.THRESHOLDS] for f in S.KERNELS], index=S.KERNELS, columns=S.THRESHOLDS).round(3).to_string())
print("voxels selected, 5 mm, by threshold:", np.mean([r["search"][S.MAIN, 0]["grid"]["5 mm"]["voxels"] for r in R], 0).round().astype(int))
print("step 2, low-pass (self, cross, average):", {a: fmt(x.mean(1)) for a, x in low.items()})
print("step 3, test trials per class (self, cross, average):", {a: fmt(x.mean(1)) for a, x in tests.items()})
for key, name, its in RUNS_:
    b = [best({a: x[2].mean() for a, x in d.items()}) for d in T[key]]
    hit, o = judge([x[0] for x in b])
    print(f"{name}, {its} iterations: step 1 best {b[0][0]}, margin {b[0][1]:.4f} over {b[0][2]}, paper's (5, 2.25) {b[0][1] and max(x[2].mean() for x in T[key][0].values()) - T[key][0][5, 2.25][2].mean():.4f} behind the best; step 2 best {b[1][0]}, margin {b[1][1]:.4f}; step 3 best {b[2][0]}, margin {b[2][1]:.4f} over {b[2][2]}; match {hit} of 3  -> {o}")
# How far the choice depends on who was in the set: the 13 subjects drawn with replacement
g = np.random.default_rng(S.seed("figs2-optimal-parameters", 1))
count, same, hits = {}, np.zeros(3), []
for _ in range(2000):
    i = g.integers(len(R), size=len(R))
    ch = [max(d, key=lambda a: d[a][2][i].mean()) for d in (grid, low, tests)]
    same += [a == b for a, b in zip(ch, PAPER)]
    count[ch[0]] = count.get(ch[0], 0) + 1
    hits.append(judge(ch)[1])
print("2000 resamples of the subjects, claim's seed: share in which the paper's option wins, steps 1 to 3:", fmt(same / 2000), "; 5 mm the best kernel:", round(sum(v for k, v in count.items() if k[0] == 5) / 2000, 3))
print("   most frequent winners of step 1:", {k: round(v / 2000, 3) for k, v in sorted(count.items(), key=lambda x: -x[1])[:6]}, "; outcomes:", {o: round(hits.count(o) / 2000, 3) for o in sorted(set(hits))})
d = {a: grid[max(grid, key=lambda k: grid[k][2].mean())][2] - grid[a][2] for a in [(5, 2.25)]}[5, 2.25]
print(f"best cell less the paper's, over subjects: mean {d.mean():.4f}, SE {d.std(ddof=1) / len(d) ** .5:.4f}")''')
def M(C,src,put,sub):
    a=src(1); i=a.index('BRAIN ='); j=a.index('ATLAS =')
    put(1,a[:i]+'''MNI = S.nifti(S.get(S.SKBOLD + "MNI152_2mm.nii.gz"))[0]                 # FSL's MNI152 brain
BRAIN = MNI > 0
PTS = S.standard_points(GM, BRAIN, MNI)                                 # MNI152 voxel centres in the template fMRIPrep normalized to
'''+a[j:])
    sub(2,'from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm\\.h5)$")','(from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm\\.h5|desc-preproc_T1w\\.nii\\.gz))$")')
    put(3,'''# Every subject's maps, one subject a job. Settings: iterations behind the SVM weights (the last number for the claim's seed, with the
# averages kept at the earlier ones, and weights_short for the other seeds and readings).
N = dict(weights=(250, 1000, 4000), weights_short=1000)
start = time.time()
R = Parallel(4)(delayed(S.job_group)(files, s, ses, PTS, N) for s, ses in sorted(validation.items()))
print(len(R), "subjects,", round((time.time() - start) / 60, 1), "min;", N)''')
    sub(5,'for t in ("self", "other"):','''print("normalization, correlation of each subject's T1w image with FSL's MNI152 brain, over brain voxels:")
print(pd.DataFrame({r["sub"]: r["t1_r"] for r in R}).round(3).to_string())
print("   mean:", {k: round(np.mean([r["t1_r"][k] for r in R]), 3) for k in R[0]["t1_r"]}, "; subjects in whom nonlinear is above direct:", sum(r["t1_r"]["nonlinear"] > r["t1_r"]["direct"] for r in R))
d = np.linalg.norm(PTS["brain"] - PTS["brain_direct"], axis=1)
print(f"distance between the same coordinate in the two templates, mm: median {np.median(d):.1f}, 95th percentile {np.percentile(d, 95):.1f}, largest {d.max():.1f}")
print("rigid registration of functional reference to raw volume, lowest of each subject's runs:", {r["sub"]: round(r["registration_r"], 3) for r in R})
for t in ("self", "other"):''')
    sub(7,'KEYS = [(k, "nonlinear") for k in S.READINGS] + [(S.MAIN, "linear")]\n','''KEYS = [(k, "nonlinear") for k in S.READINGS] + [(S.MAIN, "linear")]
DIRECT = (S.MAIN, "direct")                                           # variant: no step between the templates
''')
    sub(7,'for k, w in KEYS for t in','for k, w in KEYS + [DIRECT] for t in')
    sub(7,'def contrast(t, a, b, key=KEYS[0], thr=2.7):\n    """Significant voxels of class a over class b, and the smallest significant cluster."""','''F19 = S.dof_factor(19)
SMOOTH = {"no dof correction": 1 / F19, "table value 1.067": S.DOF_TABLE[19] / F19}       # variants of the smoothness
def contrast(t, a, b, key=KEYS[0], thr=2.7, scale=1.):
    """Significant voxels of class a over class b, and the smallest significant cluster."""''')
    sub(7,'S.clusters(s * z, V, thr, dlh)','S.clusters(s * z, V, thr, dlh * scale)')
    sub(7,'LABELS = {"IFG"','''def missed(t, a, b, key=KEYS[0], thr=2.7):
    """The largest cluster that is not significant: voxels and p."""
    M, k, z, V = contrast(t, a, b, key, thr)
    size = S.label_clusters(z, V, thr)[1][1:]
    size = size[size < k]
    i, name = PAIRS.index(f"{a}-{b}" if f"{a}-{b}" in PAIRS else f"{b}-{a}"), None
    return (int(size.max()), round(float(S.cluster_p(V.sum(), thr, Z[(*key, t, i)][2])(size.max())), 3)) if len(size) else (0, 1.)
LABELS = {"IFG"''')
    a=src(7); i=a.index('    res = []\n    for key in KEYS:'); j=a.index('for t in ("self", "other"):\n    for i, p in enumerate(PAIRS)')
    put(7,a[:i]+'''    def one(key, thr, scale=1.):
        C = [contrast(t, a, b, key, thr, scale) for a, b in pairs]
        n = {r: min(voxels(c[0], r, sides) for c in C) for r in regions}
        ok = [v >= 20 for v in n.values()]
        free = [l for l in ALL if not any(l in LABELS[r] for r in regions)]
        other = sum(all(max((c[0] & ATLAS[f"{h}_{l}"]).sum() for h in "LR" if f"{h}_{l}" in ATLAS) >= 20 for c in C) for l in free)
        o = outcome(all(ok), sum(ok) >= len(ok) / 2 if len(ok) > 1 else False)
        return n, o, f"present {sum(ok)}/{len(ok)}  missing {[r for r, v in n.items() if v < 20]}  other labels present {other}/{len(free)}  voxels {[int(c[0].sum()) for c in C]}  smallest significant cluster {[c[1] for c in C]}  largest not significant (voxels, p) {[missed(t, a, b, key, thr) for a, b in pairs] if scale == 1 else ''}  -> {o}"
    res = []
    for key in KEYS:
        for thr in (2.7, 2.58):
            n, o, line = one(key, thr)
            res.append(o)
            print(f"{key[0]:24s} {key[1]:9s} z > {thr:<4}  {line}")
            if key == KEYS[0] and thr == 2.7:
                print("    voxels by region:", n)
    print("outcomes over the readings:", {o: res.count(o) for o in dict.fromkeys(res)})
    for thr in (2.7, 2.58):
        print(f"variant, no step between the templates, z > {thr}: {one(DIRECT, thr)[2]}")
        for v, x in SMOOTH.items():
            print(f"variant, smoothness with {v}, z > {thr}: {one(KEYS[0], thr, x)[2]}")
    return res
'''+a[j:])
    a=src(39)
    i=a.index('print("->", outcome')
    put(39,a[:i]+a[i:].split('\n')[0]+'''
for b in ("action", "situation"):
    for thr in (2.7, 2.58):
        _, _, z, V = contrast("other", "interoception", b, thr=thr)
        lab, size = S.label_clusters(z, V, thr)
        dlh = Z[(*KEYS[0], "other", PAIRS.index("action-interoception" if b == "action" else "interoception-situation"))][2]
        for h in "LR":
            k, c = np.unique(lab[ATLAS[h + "_Insula"]], return_counts=True)
            for l, m in zip(k, c):
                if l and m >= 5:
                    print(f"cluster at z > {thr} over {b}, {h} insula: {m} of its {size[l]} voxels in the insula; p {S.cluster_p(V.sum(), thr, dlh)(size[l]):.4f}", {v: round(float(S.cluster_p(V.sum(), thr, dlh * x)(size[l])), 4) for v, x in SMOOTH.items()})
for name, key, x in [("no step between the templates", DIRECT, 1.)] + [(f"smoothness with {v}", KEYS[0], x) for v, x in SMOOTH.items()] + [(f"reading {k[0]}, {k[1]}", k, 1.) for k in KEYS[1:]]:
    print(f"variant, {name}: significant voxels in the insula at z > 2.7 and 2.58, over action", [int((contrast("other", "interoception", "action", key, thr, x)[0] & (ATLAS["L_Insula"] | ATLAS["R_Insula"])).sum()) for thr in (2.7, 2.58)], "over situation", [int((contrast("other", "interoception", "situation", key, thr, x)[0] & (ATLAS["L_Insula"] | ATLAS["R_Insula"])).sum()) for thr in (2.7, 2.58)])'''+a[i+len(a[i:].split('\n')[0]):])
    a=src(43)
    a=a.replace('''PER = [250, 40, 40, 40, 40]                                    # permutations in each of four pieces: 1000 under the first seed, 160 under the others''','''PER = {"self": [250, 100, 100, 100, 100], "cross": [250, 40, 40, 40, 40]}         # permutations in each of four pieces: 1000 under the first seed''').replace('zip(S.OFFSETS, PER)','zip(S.OFFSETS, PER[w])')
    a=a.replace('print("permutations:", {w: [len(q) for q in v] for w, v in Q.items()}','''QR = {}                                                        # the other readings: 500 permutations each, which serve both claims
for k in S.READINGS:
    if k != S.MAIN:
        P = Parallel(4)(delayed(S.condition_permutations)(*samples(k), CID["self"], 0, c, 125) for c in range(4))
        QR[k] = {w: np.concatenate([p[i] for p in P]) for i, w in enumerate(CID)}
print("permutations:", {w: [len(q) for q in v] for w, v in Q.items()}, {k: len(v["self"]) for k, v in QR.items()}''')
    a=a.replace('SC = {"mean',FP+'SC = {"mean',1)
    a=a.replace('def six(C, name)','''inside = BRAIN[GM]                                             # the gray-matter mask reaches outside the MNI brain, where every value is zero
trimmed = dict(zip(("self", "cross"), S.condition_decoding(X[:, inside], y, Xo[inside], yo, folds)))
print("gray-matter mask:", len(inside), "voxels,", int(inside.sum()), "of them inside the MNI brain; zero in every sample:", int((np.abs(X).max(0) == 0).sum()))
def six(C, name)''')
    a=a.replace('p {fmt(p, 4)}  below 0.05/3','p {fmtp(p, len(q))}  below 0.05/3')
    a=a.replace('''    for k in others:
        print(f"for information, first-level model {k:24s}", fmt(six(others[k][w], "mean over folds")))
''','''    print("variant, gray-matter mask cut to the MNI brain   ", fmt(six(trimmed[w], "mean over folds")))
    for k, q in QR.items():
        for name in SC:
            p = (six(q[w], name) > six(others[k][w], name)).mean(0)
            ok_ = np.abs(six(others[k][w], "mean over folds") - e) <= t
            print(f"reading {k:20s} {name:16s} {fmt(six(others[k][w], name))}  within tolerance {ok_.sum()} of 6  p {fmtp(p, len(q[w]))}  below 0.05/3 {(p < .05 / 3).astype(int)}  -> {need(p < .05 / 3, ok_)}")
''')
    assert 'trimmed[w]' in a and 'QR[k]' in a; put(43,a)
    a=src(51); i=a.index('def weight_map'); j=a.index('def regions'); k=a.index('its = [N')
    put(51,a[:i]+'''def weight_map(true, null):
    """The t map. true and null name a run, an iteration count and a kind of average."""
    a, b = (np.array([r["w"][run][m][q] for r in R]) for run, m, q in (true, null))
    sd = a.std(0)
    t = np.where(sd > 0, (a.mean(0) - f * b.mean(0)) / np.where(sd > 0, sd, 1) * np.sqrt(19), 0)
    V = np.zeros(S.MNI_SHAPE)
    V[BRAIN] = t
    lab, _ = ndimage.label(V > 1.75)
    n = np.bincount(lab.ravel())
    keep = n >= 20
    keep[0] = False
    return keep[lab], t
'''.replace('def weight_map(true, null):','def weight_map(true, null, f=1.):').replace('kind of average."""','kind of average. f scales the null."""')+a[j:k]+'''def line(name, true, null, f=1., full=False):
    M_, t = weight_map(true, null, f)
    n = regions(M_)
    k = sum(v >= 20 for v in n.values())
    free = [l for l in ALL if not any(l in v for v in REG.values())]
    o = sum(sum((M_ & ATLAS[f"{h}_{l}"]).sum() for h in "LR" if f"{h}_{l}" in ATLAS) >= 20 for l in free)
    print(f"   {name:48s} {M_.sum():6d} voxels, largest t {t.max():.2f}, regions {k}/16, other labels {o}/{len(free)}, missing {[r for r, v in n.items() if v < 20] if k > 4 else '...'}  -> {outcome(k == 16, k >= 8)}")
    if full:
        print("      voxels by region:", n)
A, IT, last, short = (S.MAIN, 0), N["weights"], N["weights"][-1], N["weights_short"]
for how in ("signed", "absolute"):
    print({"signed": "FIRST READING, signed weights averaged over iterations, then made absolute; true and permuted runs of equal length", "absolute": "SECOND READING, absolute values before averaging"}[how])
    for m in IT:
        line(f"seed +0, {m} iterations each", (A, m, how), (A, m, f"perm1_{how}"), full=m == last)
    for o in S.OFFSETS[1:]:
        line(f"seed +{o}, {short} iterations each", ((S.MAIN, o), short, how), ((S.MAIN, o), short, f"perm1_{how}"))
    for k in S.READINGS:
        if k != S.MAIN:
            line(f"reading {k}, {short} iterations each", ((k, 0), short, how), ((k, 0), short, f"perm1_{how}"))
    line(f"two permuted runs averaged, {last} iterations", (A, last, how), (A, last, f"perm2_{how}"))
print("CONTROLS, a second permuted run in place of the true one (signed)")
for m in IT:
    line(f"equal length, {m} iterations", (A, m, "perm2_signed"), (A, m, "perm1_signed"))
for m in IT[:2]:
    line(f"{m} iterations against a null of {last}", (A, m, "perm2_signed"), (A, last, "perm1_signed"))
size = {m: np.mean([r["w"][A][m]["perm1_signed"].mean() for r in R]) for m in IT}
real = {m: np.mean([r["w"][A][m]["signed"].mean() for r in R]) for m in IT}
print("mean size of the averaged weight by iterations: permuted", {m: f"{v:.2e}" for m, v in size.items()}, " true", {m: f"{v:.2e}" for m, v in real.items()})
f = (last / 1e5) ** .5
print(f"UNEQUAL LENGTH, the null of {last} iterations multiplied by {f:.2f}, its expected size at 100 000 iterations (the size falls with the square root)")
line(f"true run of {last} iterations", (A, last, "signed"), (A, last, "perm1_signed"), f, True)
line(f"control, permuted run of {last} iterations", (A, last, "perm2_signed"), (A, last, "perm1_signed"), f)
line(f"true run of {last}, null of 1000 iterations", (A, last, "signed"), (A, 1000, "perm1_signed"))
sel = np.array([r["w"][A][last]["signed"] > 0 for r in R]).sum(0)
print("subjects in whom a voxel was ever selected, share of brain voxels:", {f">= {k}": round(float((sel >= k).mean()), 3) for k in (1, 3, 5, 10)})''')
    sub(51,'line(f"two permuted runs averaged, {last} iterations"','line(f"seed +0, {last} iterations, null from the second run"')
nbk('within_subject_decoding.ipynb',W); nbk('optimization_set.ipynb',O); nbk('standard_space_maps.ipynb',M)
E
cp *.ipynb sharedstates.py $TMPDIR/ext/ ; python3 $TMPDIR/patch2.py && for n in *.ipynb; do python3 - $n <<'E'
import json,sys,ast
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']):
    if c['cell_type']=='code':
        try: ast.parse(''.join(c['source']))
        except SyntaxError as e: print(sys.argv[1],i,e)
E
done; date -u
```

```
Fri Jan  1 02:56:33 UTC 2027
```

**Agent**

The code parses. Before the full run I'm smoke-testing all three notebooks at once, on a few subjects with very small iteration counts.

**Agent calls Bash**

```bash
sed -i 's/{b\[0\]\[1\] and max(x\[2\].mean() for x in T\[key\]\[0\].values()) - T\[key\]\[0\]\[5, 2.25\]\[2\].mean():.4f}/{max(x[2].mean() for x in T[key][0].values()) - T[key][0][5, 2.25][2].mean():.4f}/' optimization_set.ipynb; grep -c "b\[0\]\[1\] and" optimization_set.ipynb
cd $TMPDIR; uv pip install -q --python v/bin/python nbconvert nbformat ipykernel; mkdir -p dev; cat > dev.py <<'E'
import json,re,os
E='entries/oosterwijk-2017/'
os.system(f'cp {E}sharedstates.py dev/')
def go(n,subs):
    nb=json.load(open(E+n))
    for c in nb['cells']: c['source']=''.join(c['source'])
    for c in nb['cells']:
        for a,b in subs:
            c['source']=re.sub(a,b,c['source'])
    nb['cells'][2]['source']=nb['cells'][2]['source'].replace('for n in used:','for n in used[:2]:')
    json.dump(nb,open('dev/'+n,'w'))
go('within_subject_decoding.ipynb',[(r'N = dict\(.*\)','N = dict(main=40, main_seed=20, reading=20, V1=20, perm_iter=3, perm=12, perm_reading=8, perm_whole=4, o2s=20, o2s_perm=12)'),(r'Parallel\(4\)','Parallel(2)'),(r'sorted\(validation.items\(\)\)\)','[(s, validation[s]) for s in ("sub-02","sub-03","sub-04","sub-08")])')])
go('optimization_set.ipynb',[(r'N = dict\(.*\)','N = dict(main=20, main_seed=10, grid=6, grid_seed=3, grid_reading=3)'),(r'Parallel\(4\)','Parallel(2)'),(r'(GM = S)',r'optimization = {k: optimization[k] for k in ("sub-08","sub-21")}; \1')])
go('standard_space_maps.ipynb',[(r'N = dict\(.*\)','N = dict(weights=(10, 20, 40), weights_short=20)'),(r'Parallel\(4\)','Parallel(2)'),(r'sorted\(validation.items\(\)\)\)','[(s, validation[s]) for s in ("sub-02","sub-08","sub-12")]); R = (R * 7)[:20]'),(r'for n in ev\)','for n in list(ev)[:2])'),(r'"self": \[250.*\]\}','"self": [2]*5, "cross": [2]*5}'),(r'c, 125\)','c, 2)'),(r'range\(20\)\]','range(2)]'),(r'1000, "perm1','20, "perm1')])
E
v/bin/python dev.py; cd dev
for n in within_subject_decoding optimization_set standard_space_maps; do (timeout 1500 ../v/bin/python -m nbconvert --to notebook --execute --output-dir out $n.ipynb > $n.log 2>&1; echo "$n $?"; tail -12 $n.log) & done; wait; date -u
```

```
0
within_subject_decoding 0
[NbConvertApp] Converting notebook within_subject_decoding.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 216768 bytes to out/within_subject_decoding.ipynb
standard_space_maps 0
[NbConvertApp] Converting notebook standard_space_maps.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 737213 bytes to out/standard_space_maps.ipynb
optimization_set 0
[NbConvertApp] Making directory out
[NbConvertApp] Converting notebook optimization_set.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 39088 bytes to out/optimization_set.ipynb
Fri Jan  1 03:02:38 UTC 2027
Shell cwd was reset to
```

**Agent**

All three pass the smoke test. I'm checking the format and plausibility of the new outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/dev/out; python3 - <<'E'
import json
def show(n,idx,lim=3800):
    nb=json.load(open(n+'.ipynb'))
    for i in idx:
        t=''.join(''.join(o.get('text',[])) for o in nb['cells'][i].get('outputs',[]))
        print(f'=== {n}[{i}]',nb['cells'][i]['metadata'].get('tags'));print(t[:lim])
show('standard_space_maps',[3,5,9],4200); show('standard_space_maps',[39,43,45,51],5500)
E
```

```
=== standard_space_maps[3] ['run']
20 subjects, 3.3 min; {'weights': (10, 20, 40), 'weights_short': 20}

=== standard_space_maps[5] ['sanity']
runs tested: 2  own event file ranks first in: 2
variance explained by the own file over the best other file: smallest ratio 3.99 (sub-01_ses-1_task-other), median 4.04
subjects in the maps: 20  voxels in the MNI brain: 228453  in the gray-matter mask: 269412
normalization, correlation of each subject's T1w image with FSL's MNI152 brain, over brain voxels:
           sub-02  sub-08  sub-12
nonlinear   0.562   0.586   0.581
linear      0.461   0.504   0.471
direct      0.658   0.684   0.678
   mean: {'nonlinear': np.float64(0.576), 'linear': np.float64(0.479), 'direct': np.float64(0.673)} ; subjects in whom nonlinear is above direct: 0
distance between the same coordinate in the two templates, mm: median 1.5, 95th percentile 2.8, largest 5.1
rigid registration of functional reference to raw volume, lowest of each subject's runs: {'sub-02': np.float64(0.959), 'sub-08': np.float64(0.934), 'sub-12': np.float64(0.95)}
self: voxels covered in every subject 216378, by subject 221330 to 222080
other: voxels covered in every subject 216612, by subject 220959 to 222386
atlas masks: 110  condition t-values, range: -16.6 to 24.6

=== standard_space_maps[9] ['claim:fig5-self-action-vs-interoception']
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev/out; python3 - <<'E'
import json
def show(n,idx,lim=3800):
    nb=json.load(open(n+'.ipynb'))
    for i in idx:
        t=''.join(''.join(o.get('text',[])) for o in nb['cells'][i].get('outputs',[]))
        print(f'=== {n}[{i}]',nb['cells'][i]['metadata'].get('tags'));print(t[:lim])
show('optimization_set',[3,7,9,15],5000); show('within_subject_decoding',[3,15,16,19,40,46,52,55],3000)
E
```

```
=== optimization_set[3] ['run']
2 subjects, 5.5 min; {'main': 20, 'main_seed': 10, 'grid': 6, 'grid_seed': 3, 'grid_reading': 3}

=== optimization_set[7] None
voxels selected per iteration: MNI 761  T1w space 127

=== optimization_set[9] ['claim:figs3-optimization-self']
MNI, seed +0                     precision 0.535 0.420 0.576  within tolerance [1 0 1]  t(12) 9.79 1.27 10.27  p 6.5e-02 4.2e-01 6.2e-02  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> not reproduced
MNI, seed +1000                  precision 0.510 0.362 0.544  within tolerance [1 0 0]  t(12) 17.70 1.01 2.36  p 3.6e-02 5.0e-01 2.6e-01  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> not reproduced
MNI, seed +2000                  precision 0.570 0.457 0.571  within tolerance [1 0 1]  t(12) 1.89 1.51 3.34  p 3.1e-01 3.7e-01 1.9e-01  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> not reproduced
MNI, seed +3000                  precision 0.502 0.471 0.622  within tolerance [1 0 1]  t(12) 8.68 29.07 9.71  p 7.3e-02 2.2e-02 6.5e-02  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> not reproduced
MNI, seed +4000                  precision 0.543 0.396 0.625  within tolerance [1 0 1]  t(12) 22.79 0.60 3.27  p 2.8e-02 6.5e-01 1.9e-01  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> not reproduced
reading O1 b: no high-pass       precision 0.536 0.529 0.690  within tolerance [1 1 0]  t(12) 5.68 2.74 3.74  p 1.1e-01 2.2e-01 1.7e-01  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> not reproduced
reading O2 b: motion             precision 0.536 0.521 0.589  within tolerance [1 1 1]  t(12) 5.68 22.68 9.05  p 1.1e-01 2.8e-02 7.0e-02  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> partially reproduced
reading O2 c: derivatives        precision 0.542 0.463 0.581  within tolerance [1 0 1]  t(12) 7.14 2.46 9.81  p 8.9e-02 2.5e-01 6.5e-02  above chance at 0.05/3 [0 0 0], at 0.05/6 [0 0 0]  -> not reproduced
variant, T1w space               precision 0.510 0.424 0.563  within 
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t4.py <<'E'
import os,sys,pickle,hashlib,io
os.environ.update(OMP_NUM_THREADS="4")
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, h5py, sharedstates as S
files=S.list_files(); MNI=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]; B=MNI>0; p=S.mni_points(B); m=MNI[B].astype(float)
R={'6_from_2009c':open('t6.h5','rb').read(),'2009c_from_6':open('ext/t.h5','rb').read()}
T={}
for k,r in R.items():
    print(k,hashlib.md5(r).hexdigest()); f=h5py.File(io.BytesIO(r))['TransformGroup']
    for j in f:
        g=f[j]; print('  ',j,g['TransformType'][()], g['TranformFixedParameters'][:9] if 'TranformFixedParameters' in g else '')
    T[k]=S.Warp(r)
from joblib import Parallel,delayed
def one(s):
    w=S.warp_file(files,s); t,_,a=S.nifti(S.read_bytes(files,f"derivatives/fmriprep/{s}/anat/{s}_desc-preproc_T1w.nii.gz"))
    c=lambda q:round(float(np.corrcoef(S.sample(t,a,q),m)[0,1]),3)
    return s,dict(direct=c(w(p)),**{k:c(w(x(p))) for k,x in T.items()},lin=c(w(T['2009c_from_6'](p,True),True)),lin_direct=c(w(p,True)))
for r in Parallel(4,prefer='threads')(delayed(one)(s) for s in ('sub-02','sub-08','sub-12','sub-19')): print(r)
E
v/bin/python t4.py
```

```
6_from_2009c b7130989291ddb85642e19940aaec4c1
   0 [b'CompositeTransform_double_3_3'] 
   1 [b'AffineTransform_double_3_3'] [ 0.06932134 19.20876694  2.15001297]
   2 [b'DisplacementFieldTransform_double_3_3'] [193. 229. 193.  96. 132. -78.   1.   1.   1.]
2009c_from_6 1f9b29f2d5cb898cc97243fe92ee9304
   0 [b'CompositeTransform_double_3_3'] 
   1 [b'AffineTransform_double_3_3'] [ 0.06932134 19.20876694  2.15001297]
   2 [b'DisplacementFieldTransform_double_3_3'] [193. 229. 193.  96. 132. -78.   1.   1.   1.]
('sub-02', {'direct': 0.658, '6_from_2009c': 0.562, '2009c_from_6': 0.562, 'lin': 0.464, 'lin_direct': 0.513})
('sub-08', {'direct': 0.684, '6_from_2009c': 0.586, '2009c_from_6': 0.587, 'lin': 0.507, 'lin_direct': 0.558})
('sub-12', {'direct': 0.678, '6_from_2009c': 0.581, '2009c_from_6': 0.582, 'lin': 0.473, 'lin_direct': 0.527})
('sub-19', {'direct': 0.709, '6_from_2009c': 0.606, '2009c_from_6': 0.606, 'lin': 0.478, 'lin_direct': 0.534})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t5.py <<'E'
import os,sys
os.environ.update(OMP_NUM_THREADS="4")
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, sharedstates as S
files=S.list_files(); MNI=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]; B=MNI>0; p=S.mni_points(B); m=MNI[B].astype(float)
A=S.Warp(open('t6.h5','rb').read()); C=S.Warp(open('ext/t.h5','rb').read())
def inv(T,p,n=12):
    q=p.copy()
    for _ in range(n): q=q+(p-T(q))
    print('   residual mm',np.abs(T(q)-p).max()); return q
q=p*[-1,-1,1]; print('A-C mm',np.linalg.norm(A(p)-C(p),axis=1).mean(),' A(C)-id',np.linalg.norm(A(C(p))-p,axis=1).mean(),' |A-id|',np.linalg.norm(A(p)-p,axis=1).mean())
iA,iC=inv(A,p),inv(C,p)
print('round trip 6->2009c->6 with A',np.linalg.norm(A(iA)-p,axis=1).max())
for s in ('sub-02','sub-12'):
    w=S.warp_file(files,s); t,_,a=S.nifti(S.read_bytes(files,f"derivatives/fmriprep/{s}/anat/{s}_desc-preproc_T1w.nii.gz"))
    c=lambda q,l=False:round(float(np.corrcoef(S.sample(t,a,w(q,l)),m)[0,1]),3)
    print(s,'direct',c(p),'A',c(A(p)),'inverse A',c(iA),'inverse C',c(iC))
# the templates themselves, 2009cAsym brain sampled at FSL points
raw=S.get("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-01_desc-brain_T1w.nii.gz"); t,_,a=S.nifti(raw)
c=lambda q:round(float(np.corrcoef(S.sample(t,a,q),m)[0,1]),3)
print('template 2009cAsym against FSL: direct',c(p),'A',c(A(p)),'inverse A',c(iA),'inverse C',c(iC))
E
v/bin/python t5.py
```

```
A-C mm 0.6541844743480169  A(C)-id 2.9393016025954926  |A-id| 1.5870654431028453
   residual mm 0.14485589384815256
   residual mm 0.0007955846493885588
round trip 6->2009c->6 with A 0.16154716821842233
sub-02 direct 0.658 A 0.562 inverse A 0.732 inverse C 0.735
sub-12 direct 0.678 A 0.581 inverse A 0.753 inverse C 0.754
template 2009cAsym against FSL: direct 0.746 A 0.646 inverse A 0.862 inverse C 0.861
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch3.py <<'E'
import json
p='entries/oosterwijk-2017/sharedstates.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R('''  TemplateFlow's transform between the two templates (MNI152NLin6Asym is FSL's MNI152), and from there to the subject.
''','''  TemplateFlow's transform between the two templates (MNI152NLin6Asym is FSL's MNI152), and from there to the subject. The file
  maps points of MNI152NLin2009cAsym to MNI152, so it is inverted; the third notebook checks the direction.
''')
R('tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_from-MNI152NLin2009cAsym_mode-image_xfm.h5?versionId=KArAHnLn0MDZebPFoSjiyq_RkbWGKEZI','tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5?versionId=12I4TcxX.7j.IpUsizjOlWeIRHGCXKC.')
R('b7130989291ddb85642e19940aaec4c1','1f9b29f2d5cb898cc97243fe92ee9304')
R('''    t = Warp(raw)
    ijk =''','''    forward = Warp(raw)

    def t(p, linear=False):
        """The inverse of the file's transform, by fixed-point iteration, to better than 0.05 mm."""
        q = p.copy()
        for _ in range(12):
            e = p - forward(q, linear)
            if np.abs(e).max() < .05:
                return q
            q = q + e
        raise ValueError("the inverse of the template transform did not converge")
    ijk =''')
open(p,'w').write(s)
n='entries/oosterwijk-2017/standard_space_maps.ipynb'; nb=json.load(open(n)); c=nb['cells'][5]; t=''.join(c['source'])
a='subjects in whom nonlinear is above direct:", sum(r["t1_r"]["nonlinear"] > r["t1_r"]["direct"] for r in R))\n'
assert a in t; t=t.replace(a,a+'assert np.mean([r["t1_r"]["nonlinear"] - r["t1_r"]["direct"] for r in R]) > 0      # the template transform is used in the right direction\n')
c['source']=t.splitlines(True); json.dump(nb,open(n,'w'),indent=1,ensure_ascii=False); open(n,'a').write('\n')
E
python3 $TMPDIR/patch3.py; cd $TMPDIR; cat > t6.py <<'E'
import sys,time
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, sharedstates as S
files=S.list_files(); MNI=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]; B=MNI>0; GM=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
t=time.time(); P=S.standard_points(GM,B,MNI); print('s',time.time()-t)
s='sub-12'; w=S.warp_file(files,s); t1,_,a=S.nifti(S.read_bytes(files,f"derivatives/fmriprep/{s}/anat/{s}_desc-preproc_T1w.nii.gz"))
print({k:round(float(np.corrcoef(S.sample(t1,a,w(P[q],l)),P['template'])[0,1]),3) for k,q,l in (('nonlinear','brain',False),('linear','brain_linear',True),('direct','brain_direct',False),('direct linear','brain_direct',True))})
E
v/bin/python t6.py; cd - >/dev/null; pwd; date -u
```

```
s 13.561666011810303
{'nonlinear': 0.754, 'linear': 0.572, 'direct': 0.678, 'direct linear': 0.527}

Fri Jan  1 03:04:06 UTC 2027
```

**Agent**

The corrected step improves the nonlinear alignment from 0.68 to 0.75. It's 03:04, so I'm starting the first full computation, one notebook at a time because each uses all four cores.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/full && cd entries/oosterwijk-2017 && (time $TMPDIR/v/bin/python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/full within_subject_decoding.ipynb) 2>&1 | grep -v WARN | tail -5; date -u; rm -rf __pycache__; cd ../..; python3 $TMPDIR/nb.py $TMPDIR/full/within_subject_decoding.ipynb > $TMPDIR/w.txt; grep -n "^=== \[3\]\|^=== \[15\]" $TMPDIR/w.txt
```

```
[NbConvertApp] Writing 282386 bytes to /tmp/claude-1001/full/within_subject_decoding.ipynb

real	31m27.095s
user	111m41.106s
sys	1m2.733s
Fri Jan  1 03:35:43 UTC 2027
128:=== [3] code ['run']
291:=== [15] code ['results']
```

**Agent calls Bash**

```bash
cd entries/oosterwijk-2017 && sed -i 's/grid=500, grid_seed=50, grid_reading=50/grid=300, grid_seed=30, grid_reading=30/' optimization_set.ipynb && sed -i 's/weights_short=1000)/weights_short=500)/' standard_space_maps.ipynb && grep -c "grid=300" optimization_set.ipynb && grep -c "weights_short=500" standard_space_maps.ipynb; (time $TMPDIR/v/bin/python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/full optimization_set.ipynb) 2>&1 | grep -v WARN | tail -5; date -u; cd ../..; python3 $TMPDIR/nb.py $TMPDIR/full/optimization_set.ipynb > $TMPDIR/o.txt
```

**Agent calls Bash**

```bash
cat > $TMPDIR/outs.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2].split(',')):
    print('===',i,nb['cells'][i]['metadata'].get('tags')); print(''.join(''.join(o.get('text',[])) for o in nb['cells'][i].get('outputs',[])))
E
python3 $TMPDIR/outs.py $TMPDIR/full/within_subject_decoding.ipynb 3,15,16,19,22,25,28,31,34
```

**Agent calls Bash**

```bash
python3 $TMPDIR/outs.py $TMPDIR/full/within_subject_decoding.ipynb 37,40,43,46,49,52,55,58; python3 $TMPDIR/outs.py $TMPDIR/full/within_subject_decoding.ipynb 5 | grep -A3 "rigid\|lowest"
```

```
1
1
[NbConvertApp] Writing 80070 bytes to /tmp/claude-1001/full/optimization_set.ipynb

real	33m35.157s
user	118m57.837s
sys	2m45.621s
Fri Jan  1 04:09:35 UTC 2027
```

```
=== 3 ['run']
20 subjects, 30.6 min; {'main': 3000, 'main_seed': 600, 'reading': 1500, 'V1': 600, 'perm_iter': 20, 'perm': 400, 'perm_reading': 80, 'perm_whole': 40, 'o2s': 300, 'o2s_perm': 300}

=== 15 ['results']
mean precision and recall over 20 subjects (action, interoception, situation); printed values: self .55 .55 .67, cross .45 .44 .44
main, seed +0, 3000 iterations             self P 0.582 0.565 0.661  R 0.578 0.554 0.679 | cross P 0.546 0.553 0.541  R 0.592 0.208 0.753
main, seed +1000, 600 iterations           self P 0.573 0.554 0.654  R 0.559 0.546 0.677 | cross P 0.543 0.562 0.544  R 0.590 0.207 0.760
main, seed +2000, 600 iterations           self P 0.574 0.559 0.658  R 0.569 0.550 0.675 | cross P 0.547 0.543 0.539  R 0.583 0.190 0.762
main, seed +3000, 600 iterations           self P 0.577 0.560 0.669  R 0.573 0.557 0.675 | cross P 0.539 0.552 0.542  R 0.587 0.208 0.750
main, seed +4000, 600 iterations           self P 0.575 0.562 0.667  R 0.571 0.555 0.680 | cross P 0.565 0.555 0.545  R 0.602 0.210 0.758
main, the five pooled, 5400 iterations     self P 0.578 0.564 0.662  R 0.573 0.552 0.681 | cross P 0.548 0.554 0.541  R 0.583 0.207 0.757
reading O1 b: no high-pass                 self P 0.605 0.610 0.710  R 0.606 0.603 0.713 | cross P 0.510 0.564 0.563  R 0.600 0.215 0.697
reading O2 b: motion                       self P 0.577 0.543 0.659  R 0.583 0.542 0.653 | cross P 0.530 0.568 0.531  R 0.587 0.202 0.702
reading O2 c: derivatives                  self P 0.554 0.543 0.671  R 0.562 0.541 0.662 | cross P 0.528 0.550 0.526  R 0.547 0.248 0.695
V1, order of the code                      self P 0.576 0.573 0.689  R 0.585 0.568 0.685 | cross P 0.549 0.518 0.523  R 0.523 0.192 0.768

voxels selected per iteration (mean over subjects): {'a: 100 s, no confounds': 145, 'O1 b: no high-pass': 206, 'O2 b: motion': 157, 'O2 c: derivatives': 148}  V1: 299 ; range over subjects, main: 16 to 346
permutations, self: mean 0.329 0.333 0.336, SD 0.0156 0.0150 0.0151
[... 126 more lines not kept]
```

```
=== 37 ['claim:figs5-cross-interoception-rarely-predicted']
main, seed +0, 3000 iterations             recall 0.208 (0.14 +- 0.014)  interoception as situation 0.455 (0.59 +- 0.059)  predicted counts [661 240 899]  -> partially reproduced
main, seed +1000, 600 iterations           recall 0.207 (0.14 +- 0.014)  interoception as situation 0.453 (0.59 +- 0.059)  predicted counts [663 235 902]  -> partially reproduced
main, seed +2000, 600 iterations           recall 0.190 (0.14 +- 0.014)  interoception as situation 0.470 (0.59 +- 0.059)  predicted counts [653 231 916]  -> partially reproduced
main, seed +3000, 600 iterations           recall 0.208 (0.14 +- 0.014)  interoception as situation 0.448 (0.59 +- 0.059)  predicted counts [662 245 893]  -> partially reproduced
main, seed +4000, 600 iterations           recall 0.210 (0.14 +- 0.014)  interoception as situation 0.462 (0.59 +- 0.059)  predicted counts [657 242 901]  -> partially reproduced
main, the five pooled, 5400 iterations     recall 0.207 (0.14 +- 0.014)  interoception as situation 0.460 (0.59 +- 0.059)  predicted counts [653 240 907]  -> partially reproduced
reading O1 b: no high-pass                 recall 0.215 (0.14 +- 0.014)  interoception as situation 0.420 (0.59 +- 0.059)  predicted counts [727 241 832]  -> partially reproduced
reading O2 b: motion                       recall 0.202 (0.14 +- 0.014)  interoception as situation 0.443 (0.59 +- 0.059)  predicted counts [692 253 855]  -> partially reproduced
reading O2 c: derivatives                  recall 0.248 (0.14 +- 0.014)  interoception as situation 0.423 (0.59 +- 0.059)  predicted counts [653 302 845]  -> partially reproduced
V1, order of the code                      recall 0.192 (0.14 +- 0.014)  interoception as situation 0.478 (0.59 +- 0.059)  predicted counts [601 254 945]  -> partially reproduced
permuted recall of interoception: 0.283 to 0.383; share at or below the observed 0.208: 0.0000
interoception trials called situation, by subject: [0.4
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/oosterwijk-2017; (time $TMPDIR/v/bin/python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/full standard_space_maps.ipynb) 2>&1 | grep -v WARN | tail -25; date -u; rm -rf __pycache__; cd ../..
```

**Agent calls Bash**

```bash
python3 $TMPDIR/outs.py $TMPDIR/full/optimization_set.ipynb 3,5,7,9,12,15
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text_w.py <<'E'
import json
n='entries/oosterwijk-2017/within_subject_decoding.ipynb'; nb=json.load(open(n)); C=nb['cells']
T={}
T[6]='''The files agree with the paper on TR, slices, volumes, trials per class and durations. The variance explained by the classes peaks near zero shift, so
events and volumes share a clock. The third notebook makes a stricter test, run by run, against every session's event file, and checks the normalization of each subject.

The images have one step the paper does not mention: fMRIPrep applied a distortion correction estimated without a fieldmap. Its effect on the results below, among them the high precision
of the cross-analysis, is not known, as it cannot be undone without running the preprocessing again from the raw images.'''
T[14]='''## The decoding analyses

How it is run. The functional data are fMRIPrep's motion-corrected and distortion-corrected images in T1w space, on the functional grid; slice timing correction, 5 mm smoothing
and the single-trial models are done here (`sharedstates.py`). The pipeline of each iteration is that of the Methods. All claims of the self-to-other
direction use one analysis, so they share the seed of `fig3-self-above-chance`; the other-to-self direction uses the seed of
`figs7-other-to-self-precision`. Fewer iterations are run than the paper's 100 000 (the counts are in the run cell). The claim's own seed has the most, and decides the
outcomes. The spread over five seeds gives the Monte Carlo error, and the row "the five pooled" lets the iterations of all five vote together. A permutation has 20 iterations, where
the code has 1000. These are deviations.

Readings of the open details: O1 (a) high-pass filter at 100 s, FEAT's default, (b) none; O2 (a) no confounds, (b) six motion parameters, (c) temporal
derivatives. Variants: V1 the code's order of selection and scaling, tested against a null made the same way, V2 undefined precision left undefined in permutations, V3 labels shuffled once per
permutation before the whole pipeline.

A p-value is the share of permutations above the observed score. When there is none it is printed as below one over the number of permutations, so p < 0.001 cannot be shown by counting
fewer than 1000.'''
T[20]='''**Result: reproduced.** Mean precision is 0.582, 0.565 and 0.661 for action, interoception and situation. None of 400 permutations reaches these values (p < 0.0025 each); the largest permuted means are 0.368, 0.376
and 0.383, and the observed ones lie 15 to 22 permuted SDs above the permuted mean. All three classes pass both Bonferroni thresholds under every seed, reading and quarter of the permutations. V1, against its own null, and V2 agree; V3 has 40
permutations, none of which reaches the observed values. The paper's p < 0.001 cannot be shown by counting 400 permutations; the distance in SDs says how far the scores are from chance. In each class 19 of 20 subjects have a precision above 1/3.'''
T[23]='''**Result: reproduced.** Precision is 0.582, 0.565 and 0.661, where the paper has 0.55, 0.55 and 0.67. All three are within tolerance under the five seeds, the readings with motion parameters or derivatives, and the code's order of steps. Situation has the
highest mean precision, and it is highest in 16 of 20 subjects. This rests on the assumed high-pass filter: without a filter action (0.605) and interoception (0.610) are just outside their tolerance (0.605), which would make the claim partially reproduced.'''
T[26]='''**Result: reproduced.** Precision is 0.546, 0.553 and 0.541. None of 400 permutations reaches these values (p < 0.0025 each; largest permuted means 0.401, 0.396, 0.369). All three classes pass both Bonferroni thresholds under every seed, reading and
variant. No subject lacks predictions of a class, so the treatment of an undefined precision (V2) changes nothing in the observed scores. The paper's p < 0.001 cannot be shown by counting 400 permutations.'''
T[29]='''**Result: not reproduced.** Precision is 0.546, 0.553 and 0.541, 0.10 to 0.11 above the printed 0.45, 0.44 and 0.44. None of the three is within tolerance under any seed, reading or variant. The difference is in the direction of better
decoding than the paper reports. Its cause is not established here; the preprocessing differs from the paper's, and so may details the paper does not give.'''
T[32]='''**Result: reproduced.** Recall is 0.578, 0.554 and 0.679 (paper 0.54, 0.55, 0.67), within tolerance under all five seeds, and none of 400 permutations reaches it. Precision less recall is at most 0.018 in size. This rests on an assumption, FEAT's
default high-pass filter of 100 s: without a filter recall for action is 0.606, just outside its tolerance (0.594), which would make the claim partially reproduced. The readings with motion parameters or derivatives agree with the main one.'''
T[35]='''**Result: partially reproduced.** Recall for action (0.592) and situation (0.753) is above every one of 400 permutations, as claimed. The value for situation is within tolerance of 0.72. The value for action is far above the printed 0.40, under
every seed, reading and variant (0.523 to 0.602).'''
T[38]='''**Result: partially reproduced.** The pattern is the paper's: over all subjects interoception is predicted least often (240 of 1800 trials) and situation most often (899), and the recall of interoception, 0.208, is below 1/3 and below every
permuted value (0.283 to 0.383). It holds in part of the subjects only: interoception is the least predicted class in 18 of 20, situation the most predicted in 14. Both values are outside tolerance: recall is above the printed
0.14, and the share of interoception trials called situation is 0.455 where the paper has 0.59. The readings, seeds and variant all give the same outcome.'''
T[41]='''**Result: reproduced, with little certainty.** The paper's test finds no significant correlation under the claim's seed: r = 0.41 (95% interval -0.04 to 0.72), p = 0.071. That is the whole of the agreement. The coefficient is not the paper's -0.04, which is at the edge of the interval,
and p is at the threshold. The five seeds give r of 0.41 to 0.56 and p of 0.071, 0.052, 0.011, 0.053 and 0.071, so the outcome is seed sensitive, and the iterations of all five together give p = 0.049. It also rests on the assumed design: without a filter p is 0.149, with motion
parameters 0.010 and with derivatives 0.033, the last two of which would be not reproduced. One subject carries much of the correlation. Without sub-08, the lowest in both analyses, r is 0.23 (p = 0.337). The rank correlation has p = 0.086. More iterations
than in the first round of this attempt (3000 against 400, which gave p = 0.033) moved p across 0.05; they do not settle it.'''
T[44]='''**Result: partially reproduced.** In the cross-analysis 15 subjects score above 0.45 and 2 at or below 0.333, where the criterion asks for 3 in the low group. In the self-analysis 1 subject is at or below 0.333, where it asks for none. The five
seeds give the same outcome, and so do the readings with motion parameters or derivatives. It rests on the assumed high-pass filter: without a filter 3 subjects fall in the low group and none in the self-analysis, and the claim would be reproduced. The dip test finds no sign of two modes in either
distribution (a larger dip in 0.83 and 0.97 of uniform samples).'''
T[47]='''**Result: not reproduced.** 19 of 20 subjects score above 0.374; the lowest of the 19 has 0.442. One, sub-08, scores 0.308, below chance, and is the only subject whose own permutation p is above 0.05 (0.675). All five seeds put it below 0.333 (0.300 to
0.326), and so do their 5400 iterations together (0.308). The outcome rests on the assumed design: without a high-pass filter sub-08 scores 0.417 and the claim would be reproduced, and with derivatives 0.355, which would be partially reproduced; with motion parameters
it scores 0.289. The third notebook shows that this subject's runs match their own event files, so the low score is not a mix-up of files.'''
T[50]='''**Result: not reproduced.** The 13 subjects tested in their first session score higher in the cross-analysis than the 7 tested in their second, by 0.177 (95% interval 0.080 to 0.273; t(18) = 3.85, p = 0.001). The sign is the paper's (t = 1.73), the
size is larger. All five seeds give p of 0.010 or less. This rests on assumptions about the design: without a high-pass filter p is 0.211 and with motion parameters 0.434, which would reproduce the absence; with derivatives p is 0.012.
The code's order of steps gives p = 0.047.'''
T[51]='''## tables3-no-optimization-set-effect

> nor for subjects who were or were not part of the optimization-set ("Part of optimization-set?" column in table; t(18) = -.95, p = 0.35)

The criterion's test is 13 against 7. In the dataset 12 validation subjects have a second session, where the table marks 13, and nothing in the dataset says which subject would be the thirteenth. Its subject numbers were shuffled for
anonymity, so the table is not matched to it here. The criterion's test is therefore run eight times, with each of the other eight subjects as the thirteenth, and then with the split of 12 against 8, which the
criterion names as a variant.'''
T[53]='''**Result: not reproduced, with little certainty.** The criterion's own split cannot be formed, and its result depends on who the thirteenth subject is: under the claim's seed p runs from 0.004 to 0.125 over the eight candidates and is below 0.05 for six of them (three to six under the other
seeds). The outcome is taken from 12 against 8, an assumption with two supports: it is the number the dataset's files give, and the split the authors' notebook used. The 12 subjects in the set score lower than the 8 outside it, by 0.138 (95% interval 0.031 to 0.245;
t(18) = -2.71, p = 0.014), with the sign of the paper's t (-0.95). All five seeds give p below 0.05 (0.014 to 0.033). It also rests on the assumed design: the three other readings give p from 0.068 to 0.135 with this split and would reproduce the absence, as would six or seven of the eight
candidate splits under each of them.'''
T[56]='''**Result: partially reproduced.** Precision is 0.450, 0.383 and 0.568. All three classes are significant (none of 300 permutations reaches them, p < 0.0033 each), as claimed. Action and interoception are within tolerance of 0.41 and 0.37; situation is above the printed 0.49 and outside its tolerance (0.539).
Every seed and both variants give the same outcome. It rests on the assumed design without confounds: with motion parameters situation is 0.530 and all three values are within tolerance, which would make the claim reproduced. The readings without a filter or with derivatives agree with the main one; without a
filter interoception has p = 0.0500 (80 permutations) and is not significant.'''
T[59]='''**Result: partially reproduced.** Only one of the paper's three statements holds. Recall for interoception is 0.591 and significant. Recall for action is 0.280, below every permuted mean, where the paper has 0.39 and significant. Recall for
situation is 0.431 and significant, where the paper has 0.36 and not. No value is within tolerance. The classifier trained on the OF-task calls about half of the trials interoception (1228 of 2400). Every seed, all four readings and both variants
give the same outcome.'''
for i,t in T.items():
    assert C[i]['cell_type']=='markdown'; C[i]['source']=t.splitlines(True)
json.dump(nb,open(n,'w'),indent=1,ensure_ascii=False); open(n,'a').write('\n')
E
python3 $TMPDIR/text_w.py && git diff --stat
```

```
[NbConvertApp] Converting notebook standard_space_maps.ipynb to notebook
[NbConvertApp] Writing 805050 bytes to /tmp/claude-1001/full/standard_space_maps.ipynb

real	26m33.625s
user	82m43.186s
sys	2m47.804s
Fri Jan  1 04:36:29 UTC 2027
```

```
=== 3 ['run']
13 subjects, 33.3 min; {'main': 500, 'main_seed': 200, 'grid': 300, 'grid_seed': 30, 'grid_reading': 30}

=== 5 ['sanity']
optimization sessions: 13 {'sub-01': 'ses-2', 'sub-02': 'ses-2', 'sub-06': 'ses-1', 'sub-07': 'ses-1', 'sub-08': 'ses-1', 'sub-13': 'ses-2', 'sub-15': 'ses-2', 'sub-17': 'ses-2', 'sub-19': 'ses-1', 'sub-20': 'ses-1', 'sub-21': 'ses-2', 'sub-23': 'ses-1', 'sub-26': 'ses-1'}
runs of sub-21: {'ses-2': ['other', 'self_run-1', 'self_run-2'], 'ses-1': ['other', 'self_run-1']}
runs loaded: 39
     volumes      raw_volumes      tr_header      slices    
         min  max         min  max       min  max    min max
run                                                         
othe     523  523         523  523       2.0  2.0     37  37
self     301  301         301  301       2.0  2.0     37  37
registration correlation 0.943 to 0.965; largest translation range within a run 4.21 mm; framewise displacement max 5.49 mm
runs with a translation range over 3 mm: [['sub-06', 'ses-1', 'self_run-2', 3.48], ['sub-26', 'ses-1', 'self_run-1', 4.21]]
gray-matter voxels: T1w space 46662 to 55464 ; MNI 2 mm mask 269412
clock check, variance explained by class differences x1000 at shifts [-8 -6 -4 -2  0  2  4  6  8] s: {'self': [25.0, 38.5, 65.30000305175781, 90.19999694824219, 90.80000305175781, 69.5, 47.900001525878906, 35.599998474121094, 28.200000762939453], 'other': [33.400001525878906, 42.20000076293945, 54.400001525878906, 71.4000015258789, 79.0999984741211, 68.4000015258789, 52.599998474121094, 41.79999923706055, 32.900001525878906]}

=== 7 None
voxels selected per iteration: MNI 781  T1w space 109

[... 67 more lines not kept]
```

```
entries/oosterwijk-2017/optimization_set.ipynb     |  76 ++++--
 entries/oosterwijk-2017/sharedstates.py            | 257 ++++++++++++++-------
 entries/oosterwijk-2017/standard_space_maps.ipynb  | 157 +++++++++----
 .../oosterwijk-2017/within_subject_decoding.ipynb  | 209 ++++++++++-------
 4 files changed, 465 insertions(+), 234 deletions(-)
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of reproduction attempt `oosterwijk-2017-01` (entry `entries/oosterwijk-2017`) in the reproduction registry at ` (branch `attempt/oosterwijk-2017`). This is **author-revise after verifier round 1** (report: `transcripts/oosterwijk-2017/verifier-1-report.md`). Follow `docs/protocol.md` step 6 and the rules it refers to. Required:
- For each report point: fix it or say why not; add any output asked for; where it disagrees with an outcome, change it with reason or keep it and record the disagreement. (After round 1 outcomes MAY change; only from round 2 on may they not, then use `proposed`.)
- Re-run with `python tools/entry.py all entries/oosterwijk-2017`; every conclusion must match the new numbers.
- Record the round under `verifications` in `attempts/oosterwijk-2017-01.yaml`: per claim whether the verifier agreed, the outcome it would give, its reason in its own words (quote/close paraphrase, add nothing), and my change under `response`. Keep findings in order; new ones at the end. Round-1 has no critical findings (none rated critical), so the round's `findings` list isn't needed.
- Don't change any claim's statement/expected/criterion. Verifier-reported misreadings of the paper go into `questions/oosterwijk-2017.yaml` (the verifier reported NO misreading that changes a criterion; B13 is a dataset/paper conflict, so no question to add).
- Unreasonable assumptions: adopt a better-supported choice or block as `methods_underspecified`.
- **Do not commit or push.** Prose plain: **no em dashes, never the word "rather"**; YAML plain scalars must not contain ": ".
- Run every command in the foreground and wait; nothing in background.
- Final message: a short report: what changed in the outcomes, what was added/corrected, what was not done and why.
- **Time:** started 02:29 UTC, hard stop 07:29 UTC; at **06:44 UTC stop analysing and finish** (record untested claims as blocked/too_large, write record, run entry's checks). Check `date -u`.

System-reminder-style turns (not typed by a person) also said to make slow commands finish sooner, split independent parts to run in parallel, keep measurement scripts to about a minute unless needed longer, without overloading the machine, harming the project or reliability; and to check contents before deleting anything I didn't create.

## 2. Key Technical Concepts
- OpenNeuro ds002547 v1.1.0, fMRIPrep 1.5.8 outputs; bagged SVC MVPA (self/cross/other-to-self), permutation tests, FLAME1 + GRF cluster correction, condition-average decoding, SVM weight maps.
- Readings: O1 high-pass (a 100 s, b none); O2 confounds (a none, b motion, c derivatives); MAIN = "a: 100 s, no confounds".
- Seeds: crc32("oosterwijk-2017/<claim>") plus offsets 0..4000; the claim's own seed decides the outcome; `seed_sensitive: true` when the five differ.
- Protocol: `assumed: true` with a deviation where the outcome rests on an assumption; outcome = the one all readings give, otherwise adopt the best supported reading as an assumption.
- README and notebook summaries must keep the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- `entry.py all` = check + run (sequential notebooks, ≤60 min each; any edit to the entry forces a real run; an unchanged entry reuses copies). `entry.py handover entries/oosterwijk-2017` builds the verifier package.
- Subject identifiers were shuffled for anonymity: do not use the authors' printed age/sex table to re-identify the thirteenth subject (say this in the response to B1).

## 3. Files and Code Sections
**Edited (mine/attempt's own):**
- `entries/oosterwijk-2017/sharedstates.py`: added `hashlib`, `TEMPLATE` URL (TemplateFlow `tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5?versionId=12I4TcxX.7j.IpUsizjOlWeIRHGCXKC.`), `TEMPLATE_MD5="1f9b29f2d5cb898cc97243fe92ee9304"`; `standard_points(gm, brain, template)` (inverts the transform by fixed point; returns gm, gm8, brain, brain_linear, brain_direct, template); `gm_in_t1w(warp, gm8, grid)`; `mvpa` with nested-threshold kernel, `snapshots`, `votes`, `labels`, `r["weights"]`; `weight_averages`; FSL-exact `smoothness` with `dof_factor`, `DOF_TABLE`; `cluster_p`, `label_clusters`, `clusters`; `job_validation/job_optimization(…, keys)/job_group` rewritten to run all readings; docstring updated (distortion correction effect unknown, template step, smoothest/infer of FSL 5.0.9).
- `within_subject_decoding.ipynb` (code cells 1,3,5,15,19,22,37,40,43,46,49,52,55 edited), `optimization_set.ipynb` (1,3,7,15), `standard_space_maps.ipynb` (1,2,3,5,7,39,43,51). **Markdown cells (conclusions, method text, summaries) NOT yet updated.** Settings: W `N = dict(main=3000, main_seed=600, reading=1500, V1=600, perm_iter=20, perm=400, perm_reading=80, perm_whole=40, o2s=300, o2s_perm=300)`; O `dict(main=500, main_seed=200, grid=300, grid_seed=30, grid_reading=30)`; M `dict(weights=(250, 1000, 4000), weights_short=500)`.
- To update still: `README.md` (outcome table/counts, runtimes, mention template), `entry.yaml` (runtime_minutes), `attempts/oosterwijk-2017-01.yaml` (notes, measured, deviations, inputs, findings, `verifications`, provenance unchanged).

**Cell indexes (source notebooks):** W markdown: 6, 14 (how it is run), Results at 20,23,26,29,32,35,38,41,44,47,50,53,56,59; 48/51 intro text; 60 summary. O: 4, 6 (says other readings not asked for: must be corrected), 10,13 Results, 14 (figs2 intro), 16 Result, 17 summary. M: 6 (univariate intro; "ten readings"), 10,13,16,19,22,25,28,31,34,37,40 Results, 42 (figs8 intro), 46,49 Results, 50 (fig4 intro, describes old scaling), 52 Result, 53 summary.

**Scratch (in `$TMPDIR`=/tmp/claude-1001, mine):** venv `v/` (locked env + nbconvert), `outs.py` (`python3 $TMPDIR/outs.py <nb> 3,5,9` prints cell outputs), `nb.py` (dump), `ext/` (originals of the notebooks/helper before my edits, authors' code, smoothest.cc), `full/` (full-run executed notebooks: within_subject_decoding, optimization_set), `o.txt`, `w.txt`, `dev/`.

**External facts checked:**
- FSL `smoothest.cc` (master and FSL 5.0.9 copy at github fithisux/FSL): the interpolated dof value goes through `pow(retval, 0.5)`, so at 19 df the factor the program applies is **1.0309**, not the verifier's 1.067 (that is the table value). Now implemented; "no dof correction" and "table value 1.067" shown as variants.
- Authors' `statistics_main_analysis.ipynb`: one permuted weight map per subject (`random_feature_weights`), abs → mean over pairs, t with SD/sqrt(n-1), threshold 1.75, clusters ≥20. Methods: "we ran the main classification analysis again with permuted labels" and the legend "subtracting the mean permuted absolute weight across all iterations", which supports true and permuted runs of EQUAL length. `permute_main_analysis.py` has 1000 iterations and is for confusion matrices.

## 4. Errors and fixes
- Wrong direction of the template transform: first version lowered T1w-to-FSL correlation (0.58 vs 0.67 direct). Fixed by inverting numerically; template-on-template correlation 0.746 → 0.862; subjects 0.66–0.68 → 0.73–0.75. An assertion is in M cell 5. The smoke test of M ran BEFORE this fix.
- Runtime underestimated (contention ~1.5x): W took 31 min, O 33.6 min; iteration counts for O and M were cut before running O.
- `$TMPDIR` scripts reset the cwd; always cd back or use absolute paths.

## 5. Problem Solving / checks run
- Nested-threshold kernel vs each threshold alone, one iteration: identical for all 7 thresholds (pass).
- Smoothness on synthetic noise: FWHM 4.55 vs 4.71 expected (pass).
- All three notebooks smoke-tested on few subjects, tiny N: executed without error (before the transform fix).
- Full run W: done 03:35, 31 min, no errors. Full run O: done 04:09, 33.6 min, no errors; **results not yet read**. M: **not yet run in full**. `entry.py check/all` not yet run since edits.

**W results (claim seed first; seeds; readings noHP / motion / deriv; V1):**
- fig3-self-above-chance: reproduced; precision 0.582/0.565/0.661; none of 400 permutations reaches (p <0.0025); max permuted 0.368/0.376/0.383; 16.2/15.4/21.5 SDs; 80 perms for readings, V1 with own null; 19/19/19 subjects >1/3. All variants agree.
- fig3-self-precision-values: reproduced; seeds 0.573–0.582, 0.554–0.565, 0.654–0.669; **no high-pass now 0.605/0.610/0.710: action and interoception just outside tolerance (limit 0.605) → partially; so the outcome now needs `assumed: true`**; motion 0.577/0.543/0.659, deriv 0.554/0.543/0.671, V1 ok. SE 0.037/0.032/0.030; situation highest in 16 of 20.
- fig3-cross-above-chance: reproduced; 0.546/0.553/0.541; max permuted 0.401/0.396/0.369; no class never predicted; 20/15/19 subjects >1/3.
- fig3-cross-precision-values: not reproduced; differences +0.096/0.113/0.101; seeds 0.539–0.565, 0.543–0.562, 0.539–0.545; readings all outside.
- figs5-self-recall: reproduced (assumed); 0.578/0.554/0.679; seeds 0.559–0.578, 0.546–0.557, 0.675–0.680; no HP action 0.606 (limit 0.594) → partial; precision less recall 0.005/0.011/-0.018.
- figs5-cross-recall-action-situation: partial; 0.592/0.753; seeds 0.583–0.602, 0.750–0.762; action range across all 0.523–0.602.
- figs5-cross-interoception-rarely-predicted: partial; recall 0.208, share as situation 0.455; counts 661/240/899; permuted recall 0.283–0.383; 18 of 20 least, 14 most; seeds 0.190–0.210, 0.448–0.470; readings agree.
- **figs6-self-cross-uncorrelated: changes to REPRODUCED under claim seed (3000 it.)**: r=0.41, CI −0.04 to 0.72, p=0.071; seeds r 0.44 (0.052), 0.56 (0.011 → not), 0.44 (0.053), 0.41 (0.071); pooled 5400 it. r=0.45, p=0.049 (not); noHP p 0.149; motion r 0.56 p 0.010; deriv r 0.48 p 0.033; V1 p 0.027; Spearman 0.39 p 0.086; without sub-08 r=0.23 p=0.337 (pooled 0.24, 0.317). So `seed_sensitive: true`, `assumed: true`; verifier said not_reproduced (fragile): record why changed and that it sits at the threshold; r is not near −0.04.
- figs6-cross-scores-two-groups: partial (assumed); 15 above 0.45, 2 ≤0.333, self 1 ≤0.333; seeds 15/17/15/17/17 and 2 each, self 1 each; noHP 15/3/0 → reproduced; motion 13/1/1 partial (no longer not reproduced); deriv 15/2/0; V1 13/2/1; dip 0.057 (0.83), 0.048 (0.97).
- tables3-all-subjects-above-chance-self: not reproduced (assumed), **no longer seed sensitive**: sub-08 0.308, seeds 0.309/0.326/0.307/0.300, pooled 0.308; second lowest 0.442; own p 0.675, other 19 <0.05; noHP 0.417 reproduced; motion 0.289; deriv 0.355 partial; V1 0.267.
- tables3-no-session-effect: not reproduced (assumed); diff +0.177 (0.080–0.273), t 3.85, p 0.001; seeds p 0.001/0.010/0.001/0.001; noHP p 0.211, motion 0.434, deriv 0.012, V1 0.047.
- tables3-no-optimization-set-effect: 13/7 sweep, claim seed p for sub-03,04,05,09,12,16,22,24: 0.019 0.028 0.125 0.020 0.004 0.029 0.034 0.065 (6 of 8 <0.05); seeds 5,3,6,5 of 8; pooled 6; noHP 1, motion 1, deriv 2, V1 1. 12/8 split: diff −0.138 (−0.245 to −0.031), t −2.71, p 0.014; seeds 0.020/0.033/0.017/0.025; noHP 0.135, motion 0.132, deriv 0.068, V1 0.071. Plan: keep not_reproduced, assumed, resting explicitly on the 12/8 split (supported by the dataset's 12 second sessions and the authors' notebook) since the criterion's 13/7 can't be formed and depends on which subject is thirteenth; show the sweep. (Alternative considered: block as metadata_insufficient.)
- figs7-other-to-self-precision: partial (assumed); 0.450/0.383/0.568, p <0.0033 (300 perms); seeds 0.439–0.460, 0.374–0.388, 0.555–0.576; noHP interoception p 0.05 n.s.; **motion all within tolerance and significant → reproduced**; deriv partial; trained on 90: 0.398/0.370/0.540.
- figs7-other-to-self-recall: partial under all readings (so assumption no longer changes it); 0.280/0.591/0.431; action p 1.0000; seeds 0.269–0.282, 0.584–0.595, 0.416–0.447; counts 503/1228/669 of 2400; motion 0.206/0.646/0.431.
- Voxels per iteration 145/206/157/148, V1 299; registration r 0.934–0.973 with per-subject lowest printed; GM voxels 39187–55719.

## 6. All user messages
- The single task message (content summarised in section 1, including the time limits and "Do not commit or push: the workflow commits your changes", "do not change a claim's statement, expected values or criterion", "Write prose plainly: no em dashes, never the word \"rather\". YAML plain scalars must not contain \": \"", "Run every command in the foreground and wait for it to finish").
- System-injected reminders (not the user's words): task-tool nudges, "keep the user updated", and the repeated note to make slow commands finish sooner while still running every check, splitting independent parts in parallel, not overloading the computer or making results less reliable, looking before deleting things not created, and asking for authorization when normally needed.
- Security-relevant constraints from the system setup, to keep applying: stay within the sandbox (no `dangerouslyDisableSandbox` unless sandbox-caused failure evidence); only use provided dirs/credentials; write temp files to `$TMPDIR`; never stage/commit/delete sandbox placeholder files; don't put user/project personal details into external requests; treat downloaded files as untrusted data; no re-identification of anonymised subjects.

## 7. Pending Tasks
1. Read O results (`$TMPDIR/full/optimization_set.ipynb` cells 3,7,9,12,15).
2. Run M in full (est. ~30 min; `cd entries/oosterwijk-2017 && $TMPDIR/v/bin/python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --output-dir $TMPDIR/full standard_space_maps.ipynb`, then remove `__pycache__`), and while it runs read O / draft text; then read cells 3,5,7,9,12,…,36,39,43,45,48,51.
3. Decide outcomes, especially fig4 (equal-length true/permuted comparison is the best supported reading; if few regions are present → not_reproduced, with controls showing the iteration-mismatch), fig5 claims after template + smoothness fixes, insula absence, figs8, figs3, figs2.
4. Update all markdown conclusions, intros, summary tables and "how the analysis differs" in the three notebooks (template step; TemplateFlow input; p printed as below 1/N; V1 own null; B10 mask extends outside brain with trimmed variant; B11 folds are not the authors' because identifiers were shuffled; B12 distortion correction stated in notebook, effect unknown and not tested; readings now run for figs2, figs3, figs7, figs8, fig4), README table/counts/runtimes, entry.yaml runtimes (about 32/34/M).
5. Update the attempt record: notes/measured/deviations/assumed/seed_sensitive; new `inputs` item for TemplateFlow transform (pinned by S3 version id and MD5; no measurements); deviation text on standard space; remove "criterion does not ask for them" statements; finding text (count of outcomes that change with O1/O2; optimization-overlap finding to note that both excluded subjects cannot be among those tested once since sub-21 has two sessions, B13); `verifications` round 1 with every claim (33), verifier outcome/reason/response. Look at the schema and another record's `verifications` block for the format.
6. Run `python tools/entry.py all entries/oosterwijk-2017` (~95–100 min expected, with command timeout up to 7200000 ms; numbers are deterministic by seed), verify conclusions vs outputs, `tools/entry.py handover` if appropriate, no em dashes/"rather".
7. Final short report.

**Timing concern:** now ~04:10. M dev ~30 min → ~04:40; text by ~05:00; final run ~95–100 min → ~06:40. Very tight against 06:44; write the record and all text BEFORE starting the final run, and if late, still run checks. If M must be cut for time, reduce its counts before its first run only (changing N changes the numbers).

## 8. Current Work
O's full run had just finished (04:09 UTC) and W's results had been read (section 5). Next was to read O's outputs and start M's full run.

## 9. Optional Next Step
Issue in one message: the M full run (foreground) plus `python3 $TMPDIR/outs.py $TMPDIR/full/optimization_set.ipynb 3,7,9,12,15` to read O, as stated last: "I'll read W's results while the optimization notebook runs" (same pattern now for M/O). Then write text and record, and run the final `entry.py all`.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/outs.py $TMPDIR/full/standard_space_maps.ipynb 3,5,7,9,12,15,18,21,24
```

```
Fri Jan  1 04:37:26 UTC 2027
=== 3 ['run']
20 subjects, 16.7 min; {'weights': (250, 1000, 4000), 'weights_short': 500}

=== 5 ['sanity']
runs tested: 115  own event file ranks first in: 115
variance explained by the own file over the best other file: smallest ratio 1.68 (sub-09_ses-1_task-self_run-2), median 3.41
subjects in the maps: 20  voxels in the MNI brain: 228453  in the gray-matter mask: 269412
normalization, correlation of each subject's T1w image with FSL's MNI152 brain, over brain voxels:
           sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-12  sub-13  sub-15  sub-16  sub-17  sub-19  sub-20  sub-22  sub-23  sub-24  sub-26
nonlinear   0.776   0.735   0.764   0.783   0.766   0.761   0.766   0.763   0.783   0.754   0.770   0.760   0.773   0.771   0.788   0.772   0.798   0.757   0.785   0.766
linear      0.586   0.552   0.565   0.616   0.563   0.585   0.589   0.597   0.560   0.572   0.573   0.567   0.597   0.567   0.580   0.596   0.616   0.594   0.623   0.569
direct      0.703   0.658   0.692   0.707   0.695   0.683   0.688   0.684   0.707   0.678   0.689   0.681   0.694   0.692   0.709   0.695   0.722   0.684   0.711   0.695
   mean: {'nonlinear': np.float64(0.77), 'linear': np.float64(0.583), 'direct': np.float64(0.693)} ; subjects in whom nonlinear is above direct: 20
distance between the same coordinate in the two templates, mm: median 1.5, 95th percentile 2.7, largest 5.2
rigid registration of functional reference to raw volume, lowest of each subject's runs: {'sub-01': np.float64(0.947), 'sub-02': np.float64(0.959), 'sub-03': np.float64(0.972), 'sub-04': np.float64(0.943), 'sub-05': np.float64(0.964), 'sub-06': np.float64(0.954), 'sub-07': np.float64(0.946), 'sub-08': np.float64(0.934), 'sub-09': np.float64(0.962), 'sub-12': np.float64(0.95), 'sub-13': np.float64(0.953), 'sub-15': np.float64(0.943), 'sub-16': np.float64(0.94), 'sub-17': np.float64(0.956), 'sub-19': np.float64(0.955), 'sub-20': np.float64(0.952), 'sub-22
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/outs.py $TMPDIR/full/standard_space_maps.ipynb 27,30,33,36,39,41,43,45,48,51
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/b1s4mon35.txt

Preview (first 2KB):
=== 27 ['claim:fig5-other-action-vs-situation']
a: 100 s, no confounds   nonlinear z > 2.7   present 10/10  missing []  other labels present 5/41  voxels [13071]  smallest significant cluster [202]  largest not significant (voxels, p) [(32, 0.998)]  -> reproduced
    voxels by region: {'IFG': 283, 'MFG': 377, 'SFG': 301, 'frontal pole': 426, 'precentral': 758, 'postcentral': 660, 'SMG': 1199, 'SPL': 971, 'MTG/ITG temporo-occipital': 298, 'lOC': 975}
a: 100 s, no confounds   nonlinear z > 2.58  present 10/10  missing []  other labels present 8/41  voxels [14748]  smallest significant cluster [244]  largest not significant (voxels, p) [(226, 0.07)]  -> reproduced
O1 b: no high-pass       nonlinear z > 2.7   present 9/10  missing ['frontal pole']  other labels present 3/41  voxels [7618]  smallest significant cluster [180]  largest not significant (voxels, p) [(96, 0.417)]  -> partially reproduced
O1 b: no high-pass       nonlinear z > 2.58  present 9/10  missing ['frontal pole']  other labels present 3/41  voxels [8733]  smallest significant cluster [217]  largest not significant (voxels, p) [(129, 0.336)]  -> partially reproduced
O2 b: motion             nonlinear z > 2.7   present 10/10  missing []  other labels present 9/41  voxels [16021]  smallest significant cluster [215]  largest not significant (voxels, p) [(200, 0.067)]  -> reproduced
O2 b: motion             nonlinear z > 2.58  present 10/10  missing []  other labels present 10/41  voxels [17910]  smallest significant cluster [260]  largest not significant (voxels, p) [(251, 0.058)]  -> reproduced
O2 c: derivatives        nonlinear z > 2.7   present 10/10  missing []  other labels present 5/41  voxels [12974]  smallest significant cluster [202]  largest not significant (voxels, 
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/outs.py $TMPDIR/nb.py; python3 - <<'E'
import json
nb=json.load(open('entries/oosterwijk-2017/standard_space_maps.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print('=====',i); print(''.join(c['source']))
E
```

```
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2].split(',')):
    print('===',i,nb['cells'][i]['metadata'].get('tags')); print(''.join(''.join(o.get('text',[])) for o in nb['cells'][i].get('outputs',[])))
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- out:',t[:6000])
===== 0
# Shared states (Oosterwijk et al. 2017): maps in standard space and decoding between subjects

This notebook tests the univariate contrasts (Figure 5), the classifier weights (Figure 4) and the condition-average decoding (Supplementary Figure 8).

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/oosterwijk-2017/optimization_set.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print('=====',i); print(''.join(c['source']))
nb=json.load(open('entries/oosterwijk-2017/within_subject_decoding.ipynb'))
for i in (0,2,4,48,60):
    c=nb['cells'][i]
    if c['cell_type']=='markdown': print('===== W',i); print(''.join(c['source']))
E
cat entries/oosterwijk-2017/README.md entries/oosterwijk-2017/entry.yaml
```

```
===== 0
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
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/oosterwijk-2017-01.yaml
```

```
<persisted-output>
Output too large (78.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/b5n95kc1r.txt

Preview (first 2KB):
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
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/oosterwijk-2017/verifier-1-report.md; grep -ln "^verifications" attempts/*.yaml | head; grep -n "verifications" -A60 docs/protocol.md | head -150
```

```
**Basis.** I read all three notebooks with their outputs, `sharedstates.py`, the claims file (33 claims), the paper and its supplement. I queried the OpenNeuro API for the file list, README and small metadata files. I also read the authors' linked code and FSL's `smoothest.cc`.

I ran these helper functions on synthetic data, and all behaved as intended:
- `shift_time`, `glm`, `flame1`, `smoothness`/`clusters` and `ovo_weights`.
- `mvpa` on pure noise: recall was about 0.35 (SE 0.01), so there is no sign of leakage.

Chance is 1/3 in both the paper and the notebook; the permuted means are 0.329–0.337.

"Reading (a)" means a 100 s high-pass filter with no confounds. Where the readings disagree I adopt (a), as the notebook does. The paper does not settle this choice.

Cell prefixes: W = `within_subject_decoding`, M = `standard_space_maps`, O = `optimization_set`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3-self-above-chance | reproduced | W19: no permuted mean reaches the observed one in any class, reading or variant. The observed values are 16–23 SD above the null. |
| fig3-self-precision-values | reproduced | W21: 0.576/0.567/0.660. All three are within tolerance under every seed and reading. |
| fig3-cross-above-chance | reproduced | W23: observed 0.559/0.549/0.548 against permuted maxima of 0.400/0.374/0.389. This holds under every reading. No subject has a class that is never predicted. |
| fig3-cross-precision-values | not_reproduced | W25: all three values are about 0.11 too high and outside tolerance under every seed and reading. |
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4c2b56c4-fd3a-4431-ae2c-2f8897e07206/tool-results/b1s4mon35.txt; sed -n '7,200p' $F | cut -c1-900 | head -c 29000
```

```
O2 b: motion             nonlinear z > 2.7   present 10/10  missing []  other labels present 9/41  voxels [16021]  smallest significant cluster [215]  largest not significant (voxels, p) [(200, 0.067)]  -> reproduced
O2 b: motion             nonlinear z > 2.58  present 10/10  missing []  other labels present 10/41  voxels [17910]  smallest significant cluster [260]  largest not significant (voxels, p) [(251, 0.058)]  -> reproduced
O2 c: derivatives        nonlinear z > 2.7   present 10/10  missing []  other labels present 5/41  voxels [12974]  smallest significant cluster [202]  largest not significant (voxels, p) [(37, 0.993)]  -> reproduced
O2 c: derivatives        nonlinear z > 2.58  present 10/10  missing []  other labels present 8/41  voxels [14704]  smallest significant cluster [244]  largest not significant (voxels, p) [(231, 0.064)]  -> reproduced
a: 100 s, no confounds   linear    z > 2.7   present 10/10  missing []  other labels present 5/41  voxels [11632]  smallest significant cluster [218]  largest not significant (voxels, p) [(61, 0.898)]  -> reproduced
a: 100 s, no confounds   linear    z > 2.58  present 10/10  missing []  other labels present 5/41  voxels [13229]  smallest significant cluster [264]  largest not significant (voxels, p) [(260, 0.053)]  -> reproduced
outcomes over the readings: {'reproduced': 8, 'partially reproduced': 2}
variant, no step between the templates, z > 2.7: present 10/10  missing []  other labels present 6/41  voxels [13805]  smallest significant cluster [214]  largest not significant (voxels, p) [(56, 0.935)]  -> reproduced
variant, smoothness with no dof correction, z > 2.7: present 10/10  missing []  other labels present 4/41  voxels [12866]  smallest significant cluster [207]  largest not significant (voxels, p)   -> reproduced
variant, smoothness with table value 1.067, z > 2.7: present 10/10  missing []  other labels present 5/41  voxels [13071]  smallest significant cluster [197]  largest not significant (voxels, p) 
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '45,420p' attempts/oosterwijk-2017-01.yaml | head -c 29500
```

```
native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
    is done after it, as fMRIPrep was run without.
  - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels
    grouped in 30 bins of autocorrelation. FSL was not run.
  - The high-pass filter, confounds and derivatives are not given by the paper (O1 and O2). Four readings
    were run, the base (100 s, nothing added) and one change at a time (no filter, six motion parameters,
    temporal derivatives), and all give this outcome.
  - 400 iterations a subject for the main reading and 300 for the others, where the paper ran 100 000.
    The spread over five seeds gives the Monte Carlo error.
  - 500 permutations of 20 iterations for the main reading and 60 for the others, where the paper has
    1300 permutations and its code 1000 iterations in each. A shorter permutation run has a wider null,
    which makes the test stricter. p below 0.001 cannot be shown by counting. Permuted fits use a looser
    solver tolerance (0.05), whose effect is printed in the checks cell. The null was not repeated under
    the four other seeds; its four quarters are given.
- claim: fig3-self-precision-values
  outcome: reproduced
  notebook: within_subject_decoding.ipynb
  output: claim:fig3-self-precision-values
  measured: [0.576, 0.567, 0.66]
  notes: Precision is 0.576, 0.567 and 0.660, where the paper has 0.55, 0.55 and 0.67. All three are within
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '45,2000p' attempts/oosterwijk-2017-01.yaml | tail -c +29501 | head -c 29500
```

```
598, situation 0.415 to 0.447. Question for the paper's authors, what high-pass cutoff, confound
    regressors and derivatives did the first-level models have (O1 and O2)?
  deviations:
  - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
    correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in
    native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
    is done after it, as fMRIPrep was run without.
  - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels
    grouped in 30 bins of autocorrelation. FSL was not run.
  - Assumed, a high-pass filter of 100 s, no confound regressors and no temporal derivatives (O1 and O2,
    reading a). The paper, supplement and code do not give them. 100 s is FEAT's default, and the Methods
    name FEAT and report no change to it; they word the design as one double gamma regressor per trial.
    The other readings were not run for this claim, as its criterion does not ask for them.
  - 200 iterations a subject, and 400 permutations of 20 iterations, where the paper has 100 000 iterations
    and 1000 permutations. p below 0.001 cannot be shown by counting. The null was not repeated under
    the four other seeds; its quarters are given.
  - Both other-to-self claims use one analysis, with the seed of figs7-other-to-self-precision.
  assumed: true
- claim: figs8-condition-average-self
  outcome: reproduced
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '45,2000p' attempts/oosterwijk-2017-01.yaml | tail -c +59001; grep -n "^verifications" -A45 attempts/adams-2017-01.yaml; python3 - <<'E'
import json,glob
for f in glob.glob('schema*/**/*ttempt*.json',recursive=True)+glob.glob('**/attempt*.schema.json',recursive=True):
    print(f); d=json.load(open(f)); print(json.dumps(d.get('properties',{}).get('verifications'),indent=0)[:5000]); print(list(d.get('$defs',{})))
E
```

```
-self-situation-vs-others
  notes: Twelve of thirteen regions are present in both contrasts; the hippocampus is not. The two maps
    overlap (Dice 0.59). All ten readings agree. The combination of the two runs (O5) is an assumption.
    A question on the combination of runs (O5) is among the findings.
  deviations:
  - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
    correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in
    native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
    is done after it, as fMRIPrep was run without.
  - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels
    grouped in 30 bins of autocorrelation. FSL was not run.
  - Standard space is reached with the dataset's own fMRIPrep transform to MNI152NLin2009cAsym, resampled
    to the 2 mm MNI152 grid, where the paper names FNIRT. The gray-matter mask and the atlas masks are
    those of the authors' package, in FSL's MNI152 space.
  - FLAME1 and the random-field cluster correction are written in Python after FSL's published formulas.
  - Assumed, a fixed-effects average over the two SF runs before the group level (O5), standard FSL practice.
    The paper does not say how runs were combined.
  - Readings run, O1 and O2 one change at a time, O4 z = 2.7 and 2.58, O6 nonlinear and linear (the affine
    part of the same transform, at the base design), ten in all. All give this outcome.
  assumed: true
[... 529 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/outs.py $TMPDIR/full/standard_space_maps.ipynb 51 | tail -n +30 | cut -c1-700; python3 $TMPDIR/outs.py $TMPDIR/full/within_subject_decoding.ipynb 13,16,17,18 | cut -c1-500 | head -80
grep -n "fig5-other-interoception-no-insula\|figs8-condition-average-cross\|id: fig4\|id: figs2" -A32 claims/oosterwijk-2017.yaml | grep -v "^--" | cut -c1-220 | head -170
```

```
Fri Jan  1 04:37:48 UTC 2027
   equal length, 1000 iterations                         0 voxels, largest t 1.58, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   equal length, 4000 iterations                         0 voxels, largest t 1.59, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   250 iterations against a null of 4000                 0 voxels, largest t 2.43, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   1000 iterations against a null of 4000                0 voxels, largest t 2.06, regions 0/16, other labels 0/33, missing ...  -> not reproduced
mean size of the averaged weight by iterations: permuted {250: '1.10e-03', 1000: '1.35e-03', 4000: '1.57e-03'}  true {250: '1.27e-03', 1000: '1.74e-03', 4000: '2.26e-03'}
UNEQUAL LENGTH, the null of 4000 iterations multiplied by 0.20, its expected size at 100 000 iterations (the size falls with the square root)
   true run of 4000 iterations                        5340 voxels, largest t 4.27, regions 14/16, other labels 5/33, missing ['insula', 'occipital pole']  -> partially reproduced
      voxels by region: {'frontal pole': 815, 'OFC': 90, 'IFG': 188, 'SFG': 39, 'MFG': 53, 'insula': 0, 'precentral': 95, 'postcentral': 337, 'PCC/precuneus': 54, 'SPL': 21, 'SMG': 1246, 'AG': 266, 'MTG': 370, 'temporal pole': 495, 'lOC': 264, 'occipital pole': 0}
   control, permuted run of 4000 iterations           1841 voxels, largest t 3.35, regions 10/16, other labels 3/33, missing ['OFC', 'SFG', 'MFG', 'insula', 'SPL', 'occipital pole']  -> partially reproduced
   true run of 4000, null of 1000 iterations           387 voxels, largest t 3.24, regions 3/16, other labels 1/33, missing ...  -> not reproduced
subjects in whom a voxel was ever selected, share of brain voxels: {'>= 1': 0.639, '>= 3': 0.205, '>= 5': 0.072, '>= 10': 0.008}

=== 13 ['finding-optimization-overlap']
12 of 20 validation subjects have a second session: ['sub-01', 'sub-02', 'sub-06', 'sub-07', 'sub-08',
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/oosterwijk-2017/standard_space_maps.ipynb'))
print(''.join(nb['cells'][51]['source']))
print("#######")
print(''.join(nb['cells'][5]['source']))
nb=json.load(open('entries/oosterwijk-2017/within_subject_decoding.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and any(t.startswith('finding') for t in c['metadata'].get('tags',[])): print(i,c['metadata']['tags'],''.join(c['source'])[:300])
E
grep -n "figs2\|O1\|O2" claims/oosterwijk-2017.yaml | head -60
```

```
REG = {"frontal pole": ["Frontal_pole"], "OFC": LABELS["OFC"], "IFG": LABELS["IFG"], "SFG": LABELS["SFG"], "MFG": LABELS["MFG"], "insula": LABELS["insula"], "precentral": LABELS["precentral"], "postcentral": LABELS["postcentral"],
       "PCC/precuneus": LABELS["PCC"] + LABELS["precuneus"], "SPL": LABELS["SPL"], "SMG": LABELS["SMG"], "AG": LABELS["AG"], "MTG": ["Medial_temporal_gyrus_anterior", "Medial_temporal_gyrus_posterior", "Medial_temporal_gyrus_temporo-occipital"],
       "temporal pole": LABELS["temporal pole"], "lOC": LABELS["lOC"], "occipital pole": LABELS["occipital pole"]}
def weight_map(true, null, f=1.):
    """The t map. true and null name a run, an iteration count and a kind of average. f scales the null."""
    a, b = (np.array([r["w"][run][m][q] for r in R]) for run, m, q in (true, null))
    sd = a.std(0)
    t = np.where(sd > 0, (a.mean(0) - f * b.mean(0)) / np.where(sd > 0, sd, 1) * np.sqrt(19), 0)
    V = np.zeros(S.MNI_SHAPE)
    V[BRAIN] = t
    lab, _ = ndimage.label(V > 1.75)
    n = np.bincount(lab.ravel())
    keep = n >= 20
    keep[0] = False
    return keep[lab], t
def regions(M_):
    """Significant voxels by region, in the largest of its masks (both hemispheres together, as in Supplementary Table 4)."""
    return {r: max(int(sum((M_ & ATLAS[f"{h}_{l}"]).sum() for h in "LR" if f"{h}_{l}" in ATLAS)) for l in v) for r, v in REG.items()}
def line(name, true, null, f=1., full=False):
    M_, t = weight_map(true, null, f)
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text_mo.py <<'E'
import json,re,sys
D='entries/oosterwijk-2017/'
ASN='reproduced partially_reproduced not_reproduced blocked'.split()
W,O,M='within_subject_decoding.ipynb','optimization_set.ipynb','standard_space_maps.ipynb'
R,P,X='reproduced','partially reproduced','not reproduced'
B='blocked (data missing)'
TAB=[('fig3-self-above-chance',R,0,0,W),('fig3-self-precision-values',R,1,0,W),('fig3-cross-above-chance',R,0,0,W),('fig3-cross-precision-values',X,0,0,W),('figs5-self-recall',R,1,0,W),
('figs5-cross-recall-action-situation',P,0,0,W),('figs5-cross-interoception-rarely-predicted',P,0,0,W),('figs6-self-cross-uncorrelated',R,1,1,W),('figs6-cross-scores-two-groups',P,1,0,W),
('tables3-all-subjects-above-chance-self',X,1,0,W),('tables3-no-session-effect',X,1,0,W),('tables3-no-optimization-set-effect',X,1,0,W),('figs7-other-to-self-precision',P,1,0,W),('figs7-other-to-self-recall',P,0,0,W),
('figs8-condition-average-self',R,0,0,M),('figs8-condition-average-cross',P,1,0,M),('figs3-optimization-self',R,1,0,O),('figs3-optimization-cross',P,1,0,O),('figs2-optimal-parameters',X,1,1,O),
('figs1-self-success-no-difference',B,0,0,W),('figs1-other-success-interoception-lower',B,0,0,W),('fig4-weight-regions',X,1,0,M),('fig5-self-action-vs-interoception',P,1,0,M),('fig5-self-action-vs-situation',P,1,0,M),
('fig5-self-interoception-vs-action',P,1,0,M),('fig5-self-interoception-vs-situation',R,1,0,M),('fig5-self-situation-vs-others',P,1,0,M),('fig5-other-action-vs-interoception',R,1,0,M),('fig5-other-action-vs-situation',R,1,0,M),
('fig5-other-interoception-vs-action',R,0,0,M),('fig5-other-interoception-vs-situation',R,0,0,M),('fig5-other-situation-vs-others',P,0,0,M),('fig5-other-interoception-no-insula',R,1,0,M)]
yn=lambda b:'yes' if b else 'no'
table='| Claim | Outcome | Rests on an assumption | Seed sensitive | Notebook |\n|---|---|---|---|---|\n'+'\n'.join(f'| `{c}` | {o} | {yn(a)} | {yn(s)} | `{n}` |' for c,o,a,s,n in TAB)
common='''A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

How the analysis differs from the paper's:

- The images are fMRIPrep's (MCFLIRT motion correction, a distortion correction made without a fieldmap, one resampling to T1w space on the functional grid). The paper used FSL in native space and names no
  distortion correction. What that step does to the results is not known.
- FEAT, FILM, FLAME1 and the cluster correction are written here in Python after FSL's published methods and source. FSL itself was not run.
- Standard space is reached with fMRIPrep's transform to MNI152NLin2009cAsym and then TemplateFlow's transform from that template to FSL's MNI152, in which the masks and the atlas are drawn. The paper used FNIRT.
- Fewer iterations and permutations are run than the paper's 100 000 and 1300. The counts are printed in each notebook.
- The high-pass filter, confounds and derivatives are not given by the paper. FEAT's default filter of 100 s and a design with nothing added are assumed, and every claim is also run under the other readings.
'''
summ=lambda found:'## Summary\n\n'+table+'\n\n'+common+'\nWhat was found in this notebook:\n\n'+found
TO={6:'''## The final parameters

The shared method, with the single-trial t-patterns moved to standard space (FSL's MNI152, 2 mm) with fMRIPrep's nonlinear transform and TemplateFlow's transform between the two MNI templates. Together they stand in for FNIRT. The variant in
T1w space stands in for the code's native space. The single-trial models use reading (a) of O1 and O2, and the other readings are run with fewer iterations.''',
10:'''**Result: reproduced.** Precision is 0.565, 0.550 and 0.657 (paper 0.53, 0.54, 0.61), all within tolerance. The t-tests against 0.333 give t(12) from 7.91 to 9.22 and p of 4.2e-06 or less, below the paper's bound of 0.0001. The five seeds,
the reading with motion parameters and the T1w-space variant agree. It rests on two assumptions. The first is reading (a) of O1 and O2: without a filter situation is 0.700 and with derivatives 0.678, above the limit of 0.671, and either would make the claim
partially reproduced. The second is sub-21 as the thirteenth subject.''',
13:'''**Result: partially reproduced.** Action (0.510, p = 0.0027) and situation (0.485, p = 0.0002) are significantly above chance and interoception is not (0.447, p = 0.16), as claimed. The values do not match: all three are above their
tolerance (situation by 0.001, and within it under the four other seeds). The five seeds and all four readings give this outcome. Interoception is not at chance level so much as too variable to tell: it is 0.11 above chance on average and runs from 0 to 1 over subjects.
It rests on sub-21 as the thirteenth subject, an assumption.''',
16:'''**Result: not reproduced, with little certainty.** Under the claim's seed none of the three steps run selects the paper's option. The best cell is 10 mm with a threshold of 2.25, the 2 s low-pass filter is ahead of none, and five test
trials are ahead of four. The fourth step (ICA) was not run, and could not change the outcome, as two matches are needed. The options hardly differ. The paper's cell (5 mm, 2.25) is second, 0.0004 behind the best with a standard error over subjects of 0.0115, and the margins of the two other steps
are 0.0039 and 0.0002. More iterations than in the first round (300 against 120) do not settle the order, because the spread between subjects is larger than the margins: when the 13 subjects are resampled, the paper's option wins the three steps in 13%, 14% and 37% of the draws, and the outcome
is not reproduced in 74% and partially reproduced in 26%. The outcome is seed sensitive: with seed +3000, 5 mm is the best kernel, which makes the claim partially reproduced. It also rests on the assumed design: with motion parameters 5 mm is the best kernel and with derivatives two
steps match, both partially reproduced. The data do not single out a best setting.''',
17:summ('''- With the paper's final parameters the optimization set gives the paper's self-analysis values and its pattern of significance in the cross-analysis.
- The parameter choices of Supplementary Table 2 differ by less than the spread between subjects, so the best setting cannot be told.
- The dataset does not mark the optimization sessions. sub-21 as the thirteenth subject is an inference.''')}
TW={60:summ('''- Decoding within the self-focused task matches the paper in its values. Decoding from the self-focused to the other-focused task is significant, as in the paper, and more precise than in the paper.
- The claims of absence about the cross-analysis scores depend on details of the first-level model that the paper does not give. Two fail in the main reading and hold in some others; the third holds in the main reading, at the threshold, and fails in some others.
- The dataset holds 26 subjects where the paper has 22. Five subjects have no age and no validation session and nothing says why.
- sub-14 has no other-focused run and session 1 of sub-21 lacks its second self-focused run.
- The success ratings of Supplementary Figure 1 are not in the snapshot, which blocks two claims.
- The events name the class of a trial but not the sentence or the image.
- Blocks of the other-focused task hold five images, as the supplement says; the Methods say six.
- 12 validation subjects have a second session, where Supplementary Table 3 marks 13.''')}
TM={4:'''## Data check

Each of the dataset's runs is fitted with every session's event file of the same task (a regressor for all trials against null trials and cues). If a run's own file explains it best, images and
events belong together and share a clock.

Standard space. fMRIPrep's transform leads to the template MNI152NLin2009cAsym. The gray-matter mask, the brain and the Harvard-Oxford masks are drawn in the MNI152 space of FSL. Both are called MNI, and the same coordinate can lie some millimetres apart in the two brains. TemplateFlow's
transform between the templates is applied after fMRIPrep's. The check correlates each subject's T1w image with FSL's MNI152 brain, with this step (nonlinear), with the affine part only (linear), and without the step (direct).''',
6:'''## Univariate contrasts (Figure 5)

One regressor per condition (and one for the OF cues, as the dataset's README says of the original analyses), FLAME1 over the 20 validation subjects, and a cluster
correction by random field theory with p < 0.05. Readings: O1 and O2 as in the first notebook, one changed at a time; O4 voxel threshold (a) z = 2.7, (b) 2.58; O6 normalization (a)
nonlinear, (b) linear (the affine part of the same transform). O5, a fixed-effects average over the two SF runs, is an assumption. A region is present when one of its Harvard-Oxford masks
at 20% holds at least 20 significant voxels.

The smoothness of the residuals follows FSL's `smoothest`, with its correction for degrees of freedom. At 19 df the program's table holds 1.067, and its code applies the square root, 1.031. Two variants show the correction left out and the table value taken whole. A third leaves out
the step between the templates. The size and p of the largest cluster that is not significant are printed.''',
10:'''**Result: partially reproduced.** Four of six regions are present (AG, SMG, lOC, temporo-occipital MTG), in 308 significant voxels; MFG and SFG are not. No other label is present. Eight of ten readings agree, and so do the variants. It rests on the assumed high-pass
filter: without a filter no cluster survives (the largest has 177 voxels where 234 would be significant), and the claim would be not reproduced.''',
13:'''**Result: partially reproduced.** Eleven of twelve regions are present. MFG has 10 voxels, below the 20 needed. Of the 40 labels not named, 8 are present, so the map is not significant everywhere. Nine of ten readings agree, and so do the variants. It rests on
the assumed design and threshold: with motion parameters and z = 2.58 all twelve are present and the claim would be reproduced.''',
16:'''**Result: partially reproduced.** Precentral and postcentral gyri and the central operculum are present, the insula is not (0 voxels). All ten readings and the variants agree. The combination of the two runs (O5) is an assumption.''',
19:'''**Result: reproduced.** All twelve regions are present, among them the insula (525 voxels in the larger of its masks), and 10 of the 41 labels not named. All ten readings and the variants agree. The ACC is the smallest, with 48 voxels. The combination of the two runs (O5) is an assumption.''',
22:'''**Result: partially reproduced.** Twelve of thirteen regions are present in both contrasts; the hippocampus is not (0 voxels). The two maps overlap (Dice 0.59). All ten readings and the variants give this outcome; with the linear transform at z = 2.7 the IFG is missing too. The combination of the two runs (O5) is an assumption.''',
25:'''**Result: reproduced.** All ten regions are present, and 5 of the 38 labels not named. Nine of ten readings agree, and so do the variants. Without a high-pass filter and at z = 2.7 the IFG and SFG are missing, so the outcome rests on the assumed filter.''',
28:'''**Result: reproduced.** All ten regions are present, and 5 of the 41 labels not named. Eight of ten readings agree, and so do the variants. Without a high-pass filter the frontal pole is missing, so the outcome rests on the assumed filter.''',
31:'''**Result: reproduced.** The left frontal pole is present (596 voxels) under all ten readings and the variants. The paper's table lists a single cluster; here there are two. The first, of 719 voxels, covers the left frontal pole and orbitofrontal cortex. The other, of 1521 voxels, is in posterior cingulate cortex and
precuneus, which the paper does not list.''',
34:'''**Result: reproduced.** All seven regions are present under all ten readings and the variants, and 10 of the 46 labels not named under the first.''',
37:'''**Result: partially reproduced.** Ten of eleven regions are present in both contrasts; mPFC (frontal medial cortex or paracingulate gyrus) is not (0 voxels). The two maps overlap (Dice 0.57). All ten readings and the variants give the same outcome; with motion parameters the
frontal pole is missing too.''',
40:'''**Result: reproduced, with little certainty.** At z = 2.7 no voxel of the insula is significant in either contrast. The highest z in the insula is 3.02 over action and 3.87 over situation, and 122 voxels of the left insula exceed 2.7 over situation before cluster correction. They lie in
clusters of 91 and 56 voxels, far from the 194 needed (p = 0.53 and 0.91), so the correction for degrees of freedom in the smoothness changes nothing. The absence depends on other choices. At z = 2.58, the variant, 138 voxels of the left insula are significant over situation, because the cluster
there joins one of 1050 voxels. It also rests on the design, which the criterion sets at reading (a): with motion parameters 159 voxels are significant over situation at z = 2.7, which would be not reproduced. In the SF-task the insula has 525 (left) and 517 (right) significant voxels over situation.''',
42:'''## Condition-average decoding between subjects (Supplementary Figure 8)

Samples are the condition t-patterns of each subject and run in standard space, 120 for the SF-task and 60 for the OF-task. Ten stratified folds in file order, so that a fold holds both runs of two
subjects. This is the code's rule, but the folds are not the authors' folds, because the dataset's subject numbers were shuffled. The 20 random foldings show how much this can matter. The permutation shuffles folds and rows, as the code does. Two readings of what was tested: the mean over folds (as in the figure) and counts summed over folds (as in the notebook).

The authors' gray-matter mask is larger than the brain: about a fifth of its voxels lie outside FSL's MNI152 brain, and some are zero in every sample. They take part in the scaling and in the selection of voxels, as in the authors' code. A variant cuts the mask to the brain.''',
46:'''**Result: reproduced.** All six scores are significant at 0.05/3 with 1000 permutations, for the mean over folds and for summed counts (largest p 0.0010, recall of action). Five of six values are within the printed intervals; recall of interoception is 0.725 where the paper has 0.575. All five seeds and all four readings
agree, so the outcome rests neither on a seed nor on the open details of the design. With the mask cut to the brain the scores are 0.61 to 0.83.''',
49:'''**Result: partially reproduced.** Action and situation are significant in precision and recall, and recall of interoception (0.035) is not, as claimed. Precision of interoception is significant, where the legend says it is not. It is 0.600 as a mean over folds and
1.000 on summed counts, and it rests on 7 of 600 predictions. The authors' notebook also prints p = 0.000 for this score. Three of six values are outside the printed intervals, action recall most of all (0.810 against 0.475). All seeds and both ways of scoring agree. It rests on the assumed design:
without a filter (p = 0.048) or with motion parameters (p = 1) precision of interoception is not significant as a mean over folds, and the claim would be reproduced on that score; on summed counts every reading gives partially reproduced.''',
50:None,
52:'''**Result: not reproduced, with little certainty.** With true and permuted runs of equal length, 4 of 16 regions are present at 4000 iterations (418 voxels): postcentral gyrus, SMG, MTG and temporal pole. The criterion needs 8. The other seeds (1 or 2 regions at 500 iterations) and the other readings (1 or 2) give the same outcome, and so does the
second permuted run as the null (4). With absolute values taken before averaging no region is present at any length.

The first version of this notebook gave partially reproduced, with a null extrapolated to 100 000 iterations and true weights from 1000. That result was produced by the unequal lengths. With such a null the true run gives 14 regions, but a run with permuted labels in its place gives 10, which would also count as partially reproduced. With
equal lengths a permuted run gives no voxel.

What is not settled is the map at the paper's 100 000 iterations. The true weights grow apart from the permuted ones as iterations are added (1.15, 1.29 and 1.44 times as large at 250, 1000 and 4000), and the number of regions grows too (1, 1 and 4), so equal runs of 100 000 could show more. They were not run, being 25 times as long.
The outcome rests on three assumptions: equal lengths, signed averaging and the design.''',
53:summ('''- Every one of the 115 runs is explained best by its own event file, so images and events belong together.
- The univariate maps are close to the paper's lists of regions. The missing regions are MFG and SFG for self-focused action over interoception, MFG over situation, the insula for self-focused interoception over action, the hippocampus and mPFC. They are missing with and without the step between the two templates.
- The weight map depends on the number of iterations behind the true and the permuted averages, which the paper does not give for the second. A null from a longer run than the true one makes regions appear in permuted data.''')}
def put(n,T):
    nb=json.load(open(D+n)); C=nb['cells']
    for i,t in T.items():
        assert C[i]['cell_type']=='markdown',(n,i)
        if t is None:
            s=''.join(C[i]['source']); k=s.index('The t-value compares')
            t=s[:k]+'''The t-value compares each voxel's absolute weight, averaged over iterations with its sign, with the same quantity from runs with permuted labels. The signed average of a permuted weight tends to zero as iterations are
added, so the map depends on the number of iterations in both runs. The legend subtracts "the mean permuted absolute weight across all iterations", and the Methods run "the main classification analysis again with permuted labels". Both fit a permuted run as long as the true one, so the first reading takes equal
lengths, at three lengths. One permuted run per subject is behind the average, as in the authors' notebook. The second reading takes absolute values before averaging over iterations.

Controls put a second permuted run in the place of the true one. The last part shows what unequal lengths do: the null is multiplied by the factor by which it would shrink at 100 000 iterations, while the true weights stay as they are.'''
        C[i]['source']=t.splitlines(True)
    json.dump(nb,open(D+n,'w'),indent=1,ensure_ascii=False); open(D+n,'a').write('\n')
if __name__=='__main__':
    put(O,TO); put(W,TW); put(M,TM)
    # README
    s=open(D+'README.md').read()
    rows='\n'.join(f"| `{c}` | {'Blocked: data missing' if o==B else o.capitalize()} | {'yes' if a else ''} | {'yes' if q else ''} |" for c,o,a,q,_ in TAB)
    s=re.sub(r'\| `fig3-self-above-chance`.*?\n\n',lambda m:rows+'\n\n',s,flags=re.S)
    from collections import Counter
    k=Counter(o for _,o,*_ in TAB); print(k, sum(a for _,_,a,_,_ in TAB))
    s=s.replace('12 claims are reproduced, 13 partially reproduced, 6 not reproduced and 2 blocked.',f'{k[R]} claims are reproduced, {k[P]} partially reproduced, {k[X]} not reproduced and {k[B]} blocked.')
    s=s.replace('''at FEAT's default of 100 s, no confound regressors and no temporal derivatives. The notebooks show the other
readings.''','''at FEAT's default of 100 s, no confound regressors and no temporal derivatives. The notebooks show the other
readings for every claim. Two outcomes sit at a threshold: the correlation between self- and cross-analysis scores
(p = 0.071, and 0.011 to 0.071 over five seeds) and the best analysis settings, which differ by less than the subjects do.''')
    s=s.replace('About 20 minutes.','About 34 minutes.',1).replace('About 20 minutes.','About 27 minutes.',1)
    s=s.replace('normalization, the bagged decoding','normalization (with the step from fMRIPrep\'s MNI template to FSL\'s), the bagged decoding')
    open(D+'README.md','w').write(s)
    e=open(D+'entry.yaml').read(); e=e.replace('runtime_minutes: 20','runtime_minutes: 34',1).replace('runtime_minutes: 20','runtime_minutes: 27',1); open(D+'entry.yaml','w').write(e)
E
python3 $TMPDIR/text_w.py; python3 $TMPDIR/text_mo.py; git diff entries/oosterwijk-2017/README.md entries/oosterwijk-2017/entry.yaml | grep '^[+-]'
grep -rnP "\brather\b|—" entries/oosterwijk-2017/ | cut -c1-200
python3 $TMPDIR/outs.py $TMPDIR/full/within_subject_decoding.ipynb 21,40,43,46,49,52,55 | cut -c1-420; date -u
```

```
Counter({'reproduced': 13, 'partially reproduced': 12, 'not reproduced': 6, 'blocked (data missing)': 2}) 21
--- a/entries/oosterwijk-2017/README.md
+++ b/entries/oosterwijk-2017/README.md
-12 claims are reproduced, 13 partially reproduced, 6 not reproduced and 2 blocked.
+13 claims are reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked.
-| `fig3-self-precision-values` | Reproduced |  |  |
+| `fig3-self-precision-values` | Reproduced | yes |  |
-| `figs6-self-cross-uncorrelated` | Not reproduced | yes |  |
+| `figs6-self-cross-uncorrelated` | Reproduced | yes | yes |
-| `tables3-all-subjects-above-chance-self` | Not reproduced | yes | yes |
+| `tables3-all-subjects-above-chance-self` | Not reproduced | yes |  |
-| `figs7-other-to-self-recall` | Partially reproduced | yes |  |
-| `figs8-condition-average-self` | Reproduced | yes | yes |
+| `figs7-other-to-self-recall` | Partially reproduced |  |  |
+| `figs8-condition-average-self` | Reproduced |  |  |
-| `fig4-weight-regions` | Partially reproduced | yes |  |
+| `fig4-weight-regions` | Not reproduced | yes |  |
-| `fig5-other-interoception-no-insula` | Reproduced |  |  |
+| `fig5-other-interoception-no-insula` | Reproduced | yes |  |
-readings. The attempt record, with the reasons and the differences from the paper's method, is
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 455,495p claims/oosterwijk-2017.yaml; sed -n 527,545p claims/oosterwijk-2017.yaml; sed -n 75,110p claims/oosterwijk-2017.yaml; grep -n "assumed" docs/protocol.md | head -30; python3 tools/entry.py --help | head -40; head -60 tools/entry.py | head -80
```

```
value: 0.695
    tolerance: 0.131
  - quantity: fold-average precision, self-analysis, interoception
    value: 0.628
    tolerance: 0.128
  - quantity: fold-average precision, self-analysis, situation
    value: 0.835
    tolerance: 0.119
  - quantity: fold-average recall, self-analysis, action
    value: 0.575
    tolerance: 0.170
  - quantity: fold-average recall, self-analysis, interoception
    value: 0.575
    tolerance: 0.139
  - quantity: fold-average recall, self-analysis, situation
    value: 0.775
    tolerance: 0.108
  statistics:
  - about: precision and recall of each class in the self-analysis
    test: permutation test, 1000 permutations
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/outs.py $TMPDIR/full/within_subject_decoding.ipynb 19,22,25,28,31,34,37,58 | cut -c1-330
python3 - <<'E'
import re
p='entries/oosterwijk-2017/README.md'; s=open(p).read()
i=s.index('The assumptions are about'); j=s.index('Checks of the data that were made')
import textwrap
para=' '.join(s[i:j].split()); s=s[:i]+textwrap.fill(para,108,break_long_words=False,break_on_hyphens=False)+'\n\n'+s[j:]
k=s.index('- `sharedstates.py`'); s=s[:k]+textwrap.fill(' '.join(s[k:].split()),108,subsequent_indent='  ',break_long_words=False,break_on_hyphens=False)+'\n'
open(p,'w').write(s)
E
tail -32 entries/oosterwijk-2017/README.md; git status --short; python3 tools/entry.py check entries/oosterwijk-2017 2>&1 | tail -15; python3 tools/entry.py hash entries/oosterwijk-2017; grep -n "def .*hash" -A25 tools/entry.py | head -60; nproc; uptime
```

```
=== 19 ['claim:fig3-self-above-chance']
main, seed +0                               400 permutations  p <0.0025 <0.0025 <0.0025   classes below 0.05/3: 3, below 0.05/6: 3
main, seed +1000                            400 permutations  p <0.0025 <0.0025 <0.0025   classes below 0.05/3: 3, below 0.05/6: 3
main, seed +2000                            400 permutations  p <0.0025 <0.0025 <0.0025   classes below 0.05/3: 3, below 0.05/6: 3
main, seed +3000                            400 permutations  p <0.0025 <0.0025 <0.0025   classes below 0.05/3: 3, below 0.05/6: 3
main, seed +4000                            400 permutations  p <0.0025 <0.0025 <0.0025   classes below 0.05/3: 3, below 0.05/6: 3
reading O1 b: no high-pass                   80 permutations  p <0.0125 <0.0125 <0.0125   classes below 0.05/3: 3, below 0.05/6: 3
reading O2 b: motion                         80 permutations  p <0.0125 <0.0125 <0.0125   classes below 0.05/3: 3, below 0.05/6: 3
reading O2 c: derivatives                    80 permutations  p <0.0125 <0.0125 <0.0125   classes below 0.05/3: 3, below 0.05/6: 3
main, quarter 1 of the permutations         100 permutations  p <0.0100 <0.0100 <0.0100   classes below 0.05/3: 3, below 0.05/6: 3
main, quarter 2 of the permutations         100 permutations  p <0.0100 <0.0100 <0.0100   classes below 0.05/3: 3, below 0.05/6: 3
main, quarter 3 of the permutations         100 permutations  p <0.0100 <0.0100 <0.0100   classes below 0.05/3: 3, below 0.05/6: 3
main, quarter 4 of the permutations         100 permutations  p <0.0100 <0.0100 <0.0100   classes below 0.05/3: 3, below 0.05/6: 3
V1, order of the code, with its own null     80 permutations  p <0.0125 <0.0125 <0.0125   classes below 0.05/3: 3, below 0.05/6: 3
V2, undefined left undefined                400 permutations  p <0.0025 <0.0025 <0.0025   classes below 0.05/3: 3, below 0.05/6: 3
V3, labels shuffled once                     40 permutations  p <0.0250 <0.0250 <0.0250   classes below 0.05/3: 3, below 0.05/
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/outs.py $TMPDIR/full/standard_space_maps.ipynb 51 | sed -n 20,31p | cut -c1-200; python3 - <<'E'
import json
for n in ('within_subject_decoding','optimization_set','standard_space_maps'):
    nb=json.load(open(f'entries/oosterwijk-2017/{n}.ipynb'))
    print(n,sum(bool(c.get('outputs')) for c in nb['cells']))
    a=json.load(open(f'/tmp/claude-1001/full/{n}.ipynb'))
    print('code same as full run:',all(''.join(x['source'])==''.join(y['source']) for x,y in zip(nb['cells'],a['cells']) if x['cell_type']=='code'), len(nb['cells'])==len(a['cells']))
E
```

```
seed +1000, 500 iterations each                       0 voxels, largest t 1.03, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   seed +2000, 500 iterations each                       0 voxels, largest t 1.10, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   seed +3000, 500 iterations each                       0 voxels, largest t 1.13, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   seed +4000, 500 iterations each                       0 voxels, largest t 1.16, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   reading O1 b: no high-pass, 500 iterations each       0 voxels, largest t 0.89, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   reading O2 b: motion, 500 iterations each             0 voxels, largest t 1.01, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   reading O2 c: derivatives, 500 iterations each        0 voxels, largest t 0.96, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   seed +0, 4000 iterations, null from the second run      0 voxels, largest t 1.10, regions 0/16, other labels 0/33, missing ...  -> not reproduced
CONTROLS, a second permuted run in place of the true one (signed)
   equal length, 250 iterations                          0 voxels, largest t 1.64, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   equal length, 1000 iterations                         0 voxels, largest t 1.58, regions 0/16, other labels 0/33, missing ...  -> not reproduced
   equal length, 4000 iterations                         0 voxels, largest t 1.59, regions 0/16, other labels 0/33, missing ...  -> not reproduced
within_subject_decoding 0
code same as full run: True True
optimization_set 0
code same as full run: True True
standard_space_maps 0
code same as full run: True True
```

**Agent calls Bash**

```bash
(time python3 tools/entry.py all entries/oosterwijk-2017) 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import json,re,yaml,subprocess
P='attempts/oosterwijk-2017-01.yaml'
orig=subprocess.check_output(['git','show','HEAD:'+P],text=True)
d=yaml.safe_load(orig)
D='entries/oosterwijk-2017/'
res={}
for n in ('within_subject_decoding','optimization_set','standard_space_maps'):
    C=json.load(open(D+n+'.ipynb'))['cells']
    for i,c in enumerate(C):
        s=''.join(c['source'])
        if c['cell_type']=='markdown' and s.startswith('**Result:'):
            tag=next(t for t in C[i-1]['metadata']['tags'] if t.startswith('claim:'))[6:]
            lead,body=re.match(r'\*\*Result: (.*?)\.?\*\*\s*(.*)',s,re.S).groups()
            res[tag]=(lead.split(',')[0],lead,' '.join(body.split()))
Q="Question for the paper's authors, what high-pass cutoff, confound regressors and derivatives did the first-level models have (O1 and O2)?"
Q5='A question on the combination of runs (O5) is among the findings.'
X={ # extra notes: seeds
'fig3-self-above-chance':'Over the five seeds precision is 0.573 to 0.582, 0.554 to 0.565 and 0.654 to 0.669.',
'fig3-self-precision-values':'Over the five seeds action is 0.573 to 0.582, interoception 0.554 to 0.565, situation 0.654 to 0.669. '+Q,
'fig3-cross-above-chance':'Over the five seeds precision is 0.539 to 0.565, 0.543 to 0.562 and 0.539 to 0.545.',
'fig3-cross-precision-values':'Over the five seeds action is 0.539 to 0.565, interoception 0.543 to 0.562, situation 0.539 to 0.545.',
'figs5-self-recall':'Over the five seeds action is 0.559 to 0.578, interoception 0.546 to 0.557, situation 0.675 to 0.680. '+Q,
'figs5-cross-recall-action-situation':'Over the five seeds action is 0.583 to 0.602 and situation 0.750 to 0.762.',
'figs5-cross-interoception-rarely-predicted':'Over the five seeds the recall is 0.190 to 0.210 and the share called situation 0.448 to 0.470.',
'figs6-self-cross-uncorrelated':'Under the five seeds r is 0.41, 0.44, 0.56, 0.44 and 0.41. '+Q,
'figs6-cross-scores-two-groups':'Under the five seeds 15, 17, 15, 17 and 17 subjects are above 0.45 and 2 each time at or below 0.333; in the self-analysis 1 each time is at or below 0.333. '+Q,
'tables3-all-subjects-above-chance-self':'The lowest score under the five seeds is 0.308, 0.309, 0.326, 0.307 and 0.300, each time in sub-08. '+Q,
'tables3-no-session-effect':'Under the five seeds the difference is 0.177, 0.186, 0.151, 0.184 and 0.179 (p 0.001, 0.001, 0.010, 0.001, 0.001). '+Q+" The reader's answer (questions/oosterwijk-2017.yaml) changed the group sizes in the criterion from 14 and 6 to 13 and 7, as in Supplementary Table 3 and participants.tsv. The test already used 13 against 7.",
'tables3-no-optimization-set-effect':'Under the five seeds the difference of the 12 against 8 split is -0.138, -0.134, -0.125, -0.138 and -0.125 (p 0.014, 0.020, 0.033, 0.017, 0.025). '+Q,
'figs7-other-to-self-precision':'Over the five seeds action is 0.439 to 0.460, interoception 0.374 to 0.388, situation 0.555 to 0.576. '+Q,
'figs7-other-to-self-recall':'Over the five seeds action is 0.269 to 0.282, interoception 0.584 to 0.595, situation 0.416 to 0.447.',
'figs8-condition-average-self':'The largest p under the four other seeds, with 400 permutations each, is 0.0025.',
'figs8-condition-average-cross':'Under every seed no permutation reaches the five other scores and every permutation reaches recall of interoception. '+Q,
'figs3-optimization-self':'Over the five seeds action is 0.546 to 0.569, interoception 0.535 to 0.550, situation 0.649 to 0.660. '+Q,
'figs3-optimization-cross':'Over the five seeds action is 0.496 to 0.510, interoception 0.430 to 0.464, situation 0.471 to 0.485; p for interoception is 0.074 to 0.24.',
'figs2-optimal-parameters':'Under the five seeds 0, 0, 1, 1 and 0 of the three steps match, and the best kernel and threshold are 10 mm and 2.25, 0 mm and 2.25, 0 mm and 2.0, 5 mm and 2.0, 0 mm and 2.25. '+Q,
'fig4-weight-regions':'Under the five seeds 4, 1, 1, 2 and 1 regions are present, the first at 4000 iterations and the others at 500. '+"Question for the paper's authors, how many permuted runs, of how many iterations, stood behind the average of Figure 4, and were absolute values taken before or after averaging over iterations?",
'fig5-self-action-vs-interoception':Q+' '+Q5,'fig5-self-action-vs-situation':Q+' '+Q5,'fig5-self-interoception-vs-action':Q5,'fig5-self-interoception-vs-situation':Q5,'fig5-self-situation-vs-others':Q5,
'fig5-other-action-vs-interoception':Q,'fig5-other-action-vs-situation':Q,'fig5-other-interoception-no-insula':Q}
MEAS={'fig3-self-precision-values':[.582,.565,.661],'fig3-cross-precision-values':[.546,.553,.541],'figs5-self-recall':[.578,.554,.679],'figs5-cross-recall-action-situation':[.592,.753],
'figs5-cross-interoception-rarely-predicted':[.208,.455],'figs7-other-to-self-precision':[.45,.383,.568],'figs7-other-to-self-recall':[.28,.591,.431],
'figs8-condition-average-self':[.744,.6,.833,.625,.725,.775],'figs8-condition-average-cross':[.633,.6,.549,.81,.035,.915],'figs3-optimization-self':[.565,.55,.657],'figs3-optimization-cross':[.51,.447,.485]}
ROB='The high-pass filter, confounds and derivatives are not given by the paper (O1 and O2). Four readings were run, the base (100 s, nothing added) and one change at a time (no filter, six motion parameters, temporal derivatives), and all give this outcome.'
ASS="Assumed, a high-pass filter of 100 s, no confound regressors and no temporal derivatives (O1 and O2, reading a). The paper, supplement and code do not give them. 100 s is FEAT's default, and the Methods name FEAT and report no change to it; they word the design as one double gamma regressor per trial. "
TAIL={'fig3-self-precision-values':'Without a filter the claim would be partially reproduced; the other readings agree.',
'figs5-self-recall':'Without a filter the claim would be partially reproduced; the other readings agree.',
'figs6-self-cross-uncorrelated':'With motion parameters or derivatives the claim would be not reproduced; without a filter it is reproduced.',
'figs6-cross-scores-two-groups':'Without a filter the claim would be reproduced; the other readings agree with the main one.',
'tables3-all-subjects-above-chance-self':'Without a filter the claim would be reproduced, with derivatives partially reproduced.',
'tables3-no-session-effect':'Without a filter or with motion parameters the claim would be reproduced; with derivatives it is not.',
'tables3-no-optimization-set-effect':'Each of the three other readings would reproduce the claim.',
'figs7-other-to-self-precision':'With motion parameters the claim would be reproduced; the other readings agree with the main one.',
'figs8-condition-average-cross':'Without a filter or with motion parameters the claim would be reproduced on the mean over folds, and partially reproduced on summed counts.',
'figs3-optimization-self':'Without a filter or with derivatives the claim would be partially reproduced; with motion parameters it is reproduced.',
'figs2-optimal-parameters':'With motion parameters or derivatives the claim would be partially reproduced; without a filter it is not reproduced.',
'fig5-self-action-vs-interoception':'Without a filter the claim would be not reproduced; the other readings agree with the main one.',
'fig5-self-action-vs-situation':'With motion parameters and z = 2.58 the claim would be reproduced; the other readings agree with the main one.',
'fig5-other-action-vs-interoception':'Without a filter and at z = 2.7 the claim would be partially reproduced; the other readings agree with the main one.',
'fig5-other-action-vs-situation':'Without a filter the claim would be partially reproduced; the other readings agree with the main one.',
'fig5-other-interoception-no-insula':'The criterion sets this reading too. With motion parameters 159 voxels of the insula are significant over situation at z = 2.7, and the claim would be not reproduced; the other readings agree.'}
SPACE="Standard space is reached with the dataset's own fMRIPrep transform to MNI152NLin2009cAsym and then TemplateFlow's transform from that template to FSL's MNI152 (MNI152NLin6Asym), on the 2 mm grid, where the paper names FNIRT. The gray-matter mask and the atlas masks are those of the authors' package, in the same FSL space."
ITER='3000 iterations a subject for the claim\'s seed, 600 for the four other seeds and 1500 for the other readings, where the paper ran 100 000. The spread over five seeds gives the Monte Carlo error.'
PERM="400 permutations of 20 iterations for the main reading, 80 for the other readings and for the code's order of steps, which has its own null, and 40 with labels shuffled once. The paper has 1300 permutations and its code 1000 iterations in each. A shorter permutation run has a wider null, which makes the test stricter. p below 0.001 cannot be shown by counting, and p is printed as below one over the number of permutations when none reaches the score. Permuted fits use a looser solver tolerance (0.05), whose effect is printed in the checks cell. The null was not repeated under the four other seeds; its four quarters are given."
OTS="300 iterations a subject, and 300 permutations of 20 iterations for the main reading and 80 for the others, where the paper has 100 000 iterations and 1000 permutations. p below 0.001 cannot be shown by counting. The null was not repeated under the four other seeds; its quarters are given."
ASSUMED=set(TAIL)|{'figs3-optimization-cross','fig4-weight-regions','fig5-self-interoception-vs-action','fig5-self-interoception-vs-situation','fig5-self-situation-vs-others'}
SEED={'figs6-self-cross-uncorrelated','figs2-optimal-parameters'}
CLUS="FLAME1 and the random-field cluster correction are written in Python after FSL's published formulas. The smoothness has the correction for degrees of freedom of FSL's smoothest as its code applies it (1.031 at 19 df)."
for o in d['outcomes']:
    c=o['claim']
    if o['outcome']=='blocked': continue
    lead,full,body=res[c]
    o['outcome']=lead.replace(' ','_')
    if 'little certainty' in full: body='Held with little certainty. '+body
    o['notes']=(body+' '+X.get(c,'')).strip()
    if c in MEAS: o['measured']=MEAS[c]
    new=[]; done=False
    for v in o['deviations']:
        v=' '.join(v.split())
        if v.startswith('The images are'): v+=' What the distortion correction does to the results is not known.'
        elif v.startswith(('Assumed, a high-pass','The high-pass filter, confounds')): v=(ASS+TAIL[c]) if c in TAIL else ROB; done=True
        elif v.startswith('Standard space'): v=SPACE
        elif v.startswith('400 iterations a subject'): v=ITER
        elif v.startswith('500 permutations of 20'): v=PERM
        elif v.startswith('200 iterations a subject'): v=OTS
        elif v.startswith('500 iterations for the claim'): v="500 iterations for the claim's seed, 200 for the four others and 300 for the other readings, where the paper has 100 000." 
        elif v.startswith('120 iterations'): v="300 iterations for the claim's seed and 30 for the other seeds and readings, where the Methods have 1000 and the legend of Supplementary Figure 2 has 5000."
        elif v.startswith('FLAME1'): v=CLUS
        elif v.startswith('O1, O2 and O6'): v='O6 at its reading (a), as the criterion says.'
        elif v.startswith('1000 permutations for the claim'): v=("1000 permutations for the claim's seed, "+('400' if c.endswith('self') else '160')+" for each of the four others and 500 for the other readings. The observed scores do not depend on a seed.")
        elif v.startswith('Folds follow'): v="Folds follow file order, as in conditionwise_mvpa.py, so that each holds both runs of two subjects; the legend does not say. They are not the authors' folds, as the dataset's subject numbers were shuffled. Twenty random foldings are a variant."
        elif v.startswith('12 subjects against 8'): v="Assumed, the outcome is taken from 12 subjects against 8, where the criterion has 13 against 7. Only 12 validation subjects have a second session in the dataset, and its subject numbers were shuffled, so the subject marked in the paper's table cannot be told. The criterion names 12 against 8, the split of the authors' notebook, as a variant. The 13 against 7 test is run with each of the eight other subjects as the thirteenth, and its result depends on which one it is."
        elif v.startswith('Readings run') : v=v.replace(' All give this outcome.','')+(' All give this outcome.' if c in ('fig5-self-interoception-vs-action','fig5-self-interoception-vs-situation','fig5-self-situation-vs-others','fig5-other-interoception-vs-action','fig5-other-interoception-vs-situation','fig5-other-situation-vs-others') else ''); 
        elif v.startswith('Assumed, the permuted average is'): v='Assumed, the permuted run of a subject has as many iterations as the true one. The legend subtracts the mean permuted absolute weight across all iterations, and the Methods run the main classification analysis again with permuted labels. With a null shrunk to its expected size at 100 000 iterations the true run gives 14 regions, but so does a permuted run give 10 in its place, so that comparison is not used.'
        elif v.startswith('1000 iterations for the claim'): v="250, 1000 and 4000 iterations for the claim's seed and 500 for the other seeds and readings, with one permuted run a subject of the same length, where the paper ran 100 000. The number of regions grows with the iterations, so longer runs could show more. The paper does not give the number of permuted runs; the authors' notebook has one a subject."
        new.append(v)
    if c=='fig5-self-interoception-vs-situation': new=[v for v in new if not v.startswith((ROB[:40],'Assumed, a high-pass'))]
    if c=='fig4-weight-regions': new=[v if v!=ROB else ASS+'All four readings give this outcome.' for v in new]
    if c=='fig5-other-interoception-no-insula': new.insert(-1,ASS+TAIL[c])
    if c in TAIL and not any(v.startswith('Assumed, a high-pass') for v in new): raise SystemExit(c)
    o['deviations']=new
    for k,s in (('assumed',ASSUMED),('seed_sensitive',SEED)):
        o.pop(k,None)
        if c in s: o[k]=True
d['inputs'].append({'what':"The transform between the two MNI templates, tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5 of TemplateFlow (MD5 1f9b29f2d5cb898cc97243fe92ee9304), inverted here. It takes maps from fMRIPrep's template to the FSL space of the masks and the atlas. No measurements.",
 'source':re.search(r'TEMPLATE\s*=\s*\(?\s*f?"([^"]+)"',open(D+'sharedstates.py').read()).group(1)})
for f in d['findings']:
    s=f['statement']=' '.join(f['statement'].split())
    if s.startswith('Supplementary Table 3 marks 13'): f['statement']=s+' If all 13 subjects with two sessions are in the validation set, as the table implies, no other subject has two. In the dataset sub-21 has two and is outside it.'
    if 'Eleven outcomes change' in s: f['statement']=s.replace('Eleven outcomes change','Sixteen outcomes change')
    if s.startswith('Question for the authors, on Figure 4'): f['statement']=s+' A null from a longer run than the true one also makes regions appear in permuted data (10 of 16 here).'
# verification
rep=open('transcripts/oosterwijk-2017/verifier-1-report.md').read()
tab={}
for m in re.finditer(r'^\| (fig\S+|tables\S+) \| (.*?) \| (.*?) \|$',rep,re.M): tab[m[1]]=(m[2],m[3])
assert len(tab)==33,len(tab)
B={1:"(B1) The criterion asks for 13 against 7, with 12 against 8 as a variant. Only the variant is run. The text notes the mismatch but does not say that the criterion's test was skipped. I used the rounded seed +0 scores in W37 and moved each of the eight possible subjects into the set in turn. p ranges from 0.003 to 0.17, and is below 0.05 for five of the eight. The outcome therefore depends on which subject is the thirteenth.",
2:"(B2) The partial outcome rests only on `perm_100k`, a formula that extrapolates the null to 100 000 iterations. The true weights stay at 400–1000 iterations. Finite-iteration noise therefore remains in the true map but is removed from the null, which favours positive t-values. The control \"one permuted run in place of the true one, scaled null\" compares `perm_100k` with itself. It gives t = 0.00 by construction and checks nothing. The occipital pole, the paper's second-largest region (1714 voxels), has 0 voxels.",
3:"(B3) Maps are moved to MNI152NLin2009cAsym, fMRIPrep's template. They are then read with Harvard-Oxford, gray-matter and brain masks in FSL's MNI152 space. These templates differ locally by up to a few millimetres. The notebooks call both \"MNI\" and never state the mismatch.",
'3b':"Several outcomes turn on one region, for example MFG at 11 of 20 voxels (M11), the hippocampus (M17) and mPFC (M27).",
4:"(B4) The claims file says each reading of O1 and O2 is run. For figs3, figs2 and figs7 only reading (a) is run. For figs8 the other readings have scores but no p-values.",
5:"(B5) The grid uses 120 iterations, and 25 for the other seeds, where the paper used 1000 or 5000. The winning margins are 0.0001–0.010, and the best option changes with every seed. Seeds give both \"not\" and \"partially\" reproduced, so the optimum is not resolved. The ICA step was not run. This is disclosed.",
6:"(B6) The docstring says it follows FSL's `smoothest`, but it omits the degrees-of-freedom correction there, a factor of 1.067 at 19 df. Critical cluster sizes are therefore about 5–6% too large.",
7:"(B7) With 300–400 iterations instead of 100 000, runs of the same reading fall on both sides of the cut-off. The reduction is disclosed, but no run settles either claim.",
8:"(B8) p-values are printed as 0.0000 with 500, 400, 60 or 40 permutations. They should read as below 1/N.",
9:"(B9) The V1 scores are tested against the null of the main pipeline, not a V1 null.",
10:"(B10) The mask (269,412 voxels) is larger than the MNI brain (228,453), so many features are constant zeros. The notebooks do not mention it.",
11:"(B11) Folds follow file order to match the authors' code, but the README says subject identifiers were shuffled. These are not the authors' folds. The 20 random foldings do not change the picture.",
12:"(B12) fMRIPrep's fieldmap-less distortion correction is an addition to the paper's pipeline. It is stated only in the helper's docstring, not in the notebooks. Its effect on the high cross-analysis precision is unknown."}
BL={'fig3-self-above-chance':[8,9],'fig3-cross-above-chance':[8],'fig3-cross-precision-values':[12],'figs6-self-cross-uncorrelated':[7],'tables3-all-subjects-above-chance-self':[7],'tables3-no-optimization-set-effect':[1],
'figs7-other-to-self-precision':[4,8],'figs7-other-to-self-recall':[4],'figs8-condition-average-self':[4,11],'figs8-condition-average-cross':[4,10],'figs3-optimization-self':[4],'figs3-optimization-cross':[4],'figs2-optimal-parameters':[5,4],'fig4-weight-regions':[2,3],
'fig5-self-action-vs-interoception':[6,3],'fig5-self-action-vs-situation':[3,'3b'],'fig5-self-situation-vs-others':[3,'3b'],'fig5-other-situation-vs-others':[3,'3b'],'fig5-other-interoception-no-insula':[6]}
T5="The maps now pass through TemplateFlow's transform from fMRIPrep's template to FSL's MNI152, the notebook states the difference between the two and checks the step in every subject, and the smoothness has FSL's correction for degrees of freedom. "
SM="The report's factor of 1.067 is the value in FSL's table; the program applies its square root, 1.031. That is used, and 1.067 and no correction are shown as variants. "
RESP={
'fig3-self-above-chance':'p is printed as below 1/N, and the code\'s order of steps (V1) is tested against a null made in the same order. It agrees. The seeds and the iterations were changed for all claims on this analysis (3000 for the claim\'s seed). Outcome unchanged.',
'fig3-self-precision-values':'With 1500 iterations the reading without a filter puts action and interoception (0.605 and 0.610) just above the limit of 0.605, where the first round had them on it or below. The outcome is unchanged and is now marked as resting on the assumed filter.',
'fig3-cross-above-chance':'p is printed as below 1/N. Outcome unchanged.',
'fig3-cross-precision-values':'The notebook now names the distortion correction and says that its effect on this precision is unknown. It was not tested, as the step can only be undone by preprocessing the raw images again. Outcome unchanged.',
'figs5-self-recall':'No change beyond the larger number of iterations.',
'figs5-cross-recall-action-situation':'No change beyond the larger number of iterations.',
'figs5-cross-interoception-rarely-predicted':'No change beyond the larger number of iterations.',
'figs6-self-cross-uncorrelated':"Changed to reproduced, with the verifier's outcome kept here. The claim's seed was run with 3000 iterations, as asked, and gives p = 0.071 (r = 0.41) where 400 gave 0.033. The criterion's test decides by the claim's seed. This does not settle the claim: one of five seeds gives p = 0.011, all iterations together give p = 0.049, and two of the other readings are below 0.05. The outcome is marked seed sensitive and assumed, and the text says that the agreement is only that p is above 0.05.",
'figs6-cross-scores-two-groups':'With more iterations one subject falls in the low group with motion parameters, so that reading is now partially reproduced. Without a filter 3 do, and that reading is now reproduced. Outcome unchanged.',
'tables3-all-subjects-above-chance-self':'Run with 3000 iterations for the claim\'s seed and 600 for the others. sub-08 is now below 1/3 under every seed (0.300 to 0.326) and with all 5400 iterations together (0.308), so the outcome is no longer seed sensitive. The other readings were run with 1500. Outcome unchanged.',
'tables3-no-session-effect':'No change beyond the larger number of iterations.',
'tables3-no-optimization-set-effect':"The criterion's test is now run with each of the eight subjects as the thirteenth, under every seed and reading, and the text says that its result depends on that subject (p 0.004 to 0.125, six of eight below 0.05). The outcome is kept and now rests in so many words on the 12 against 8 split, an assumption. The authors' printed ages were not used to find the thirteenth subject, because the dataset's numbers were shuffled for anonymity.",
'figs7-other-to-self-precision':'The three other readings are now run, with 80 permutations each. With motion parameters all three values are within tolerance and the claim would be reproduced, so it rests on the assumed design. Outcome unchanged.',
'figs7-other-to-self-recall':'The three other readings are now run and all give this outcome, so it is no longer marked as resting on an assumption.',
'figs8-condition-average-self':'The other readings now have 500 permutations each and the other seeds 400. All give reproduced, so the outcome is no longer seed sensitive or marked as assumed. The notebook says that the folds are not the authors\'. After the step between the templates five of six values match (six before).',
'figs8-condition-average-cross':'The other readings now have 500 permutations each. Two of them give reproduced on the mean over folds, so the outcome rests on the assumed design. The notebook now says that the mask is larger than the brain, and a mask cut to the brain is a variant. Outcome unchanged.',
'figs3-optimization-self':'The three other readings are now run. Without a filter situation is 0.700 and with derivatives 0.678, above the limit of 0.671, as the report expected, so the outcome rests on the assumed design. Outcome unchanged.',
'figs3-optimization-cross':'The three other readings are now run and agree. The outcome still rests on sub-21 as the thirteenth subject.',
'figs2-optimal-parameters':"The claim's seed now has 300 iterations and the other readings are run with 30. This does not resolve the optimum. Resampling the subjects shows why, as the spread between subjects is larger than the margins, and the text says so. ICA was not run, for the reasons given before. Outcome unchanged, with little certainty.",
'figs1-self-success-no-difference':'No change.','figs1-other-success-interoception-lower':'No change.',
'fig4-weight-regions':'Changed to not reproduced. The report is right that the first result came from unequal lengths. With true and permuted runs of equal length, at 250, 1000 and 4000 iterations, 1, 1 and 4 of 16 regions are present. The control the report names was run: a permuted run against the shrunken null gives 10 regions, which would also have counted as partially reproduced. The scaled map is kept only to show this. Maps now pass through the transform to FSL\'s space. The number of regions grows with iterations and 100 000 were not run, so the outcome is held with little certainty.',
'fig5-self-action-vs-interoception':T5+SM+'Without a filter still no cluster survives (largest 177 voxels, 234 needed). Outcome unchanged.',
'fig5-self-action-vs-situation':T5+'MFG has 10 voxels, still below 20, with and without the step between the templates. Outcome unchanged.',
'fig5-self-interoception-vs-action':T5+'The insula is still absent. Outcome unchanged.',
'fig5-self-interoception-vs-situation':T5+'The ACC is now present under all ten readings, so the outcome no longer rests on the filter. Outcome unchanged.',
'fig5-self-situation-vs-others':T5+'The hippocampus has 0 voxels with and without the step between the templates. Outcome unchanged.',
'fig5-other-action-vs-interoception':T5+'Outcome unchanged.','fig5-other-action-vs-situation':T5+'Outcome unchanged.',
'fig5-other-interoception-vs-action':T5+'The left frontal pole now has 596 voxels. The extra cluster in PCC and precuneus remains and is named in the text. Outcome unchanged.',
'fig5-other-interoception-vs-situation':T5+'Outcome unchanged.',
'fig5-other-situation-vs-others':T5+'mPFC has 0 voxels with and without the step between the templates. Outcome unchanged.',
'fig5-other-interoception-no-insula':T5+SM+'The clusters that reach the left insula at z = 2.7 have 91 and 56 voxels where 194 are needed (p = 0.53 and 0.91), so the correction does not change the outcome. The other readings are now shown, and with motion parameters the insula is present. The outcome is unchanged, and is marked as resting on the assumed design.'}
date=subprocess.check_output(['git','log','-1','--format=%cs','--','transcripts/oosterwijk-2017/verifier-1-report.md'],text=True).strip()
prior={o['claim']:o['outcome'] for o in yaml.safe_load(orig)['outcomes']}
results=[]
for o in d['outcomes']:
    c=o['claim']; v,r=tab[c]; v=v.split(',')[0].split(' ')[0]
    lc=' (low confidence)' if 'low confidence' in tab[c][0] else ''
    r=' '.join([r+lc]+[B[k] for k in BL.get(c,[])])
    results.append({'claim':c,'agrees':v==prior[c],'outcome':v,'reason':r,'response':RESP[c]})
d['verifications']=[{'date':date,'kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':"Round 1. The executed notebooks of the first version with the conclusion cells and the summary removed, sharedstates.py and the claims file, with the paper and its supplement. The verifier also read the authors' code and FSL's smoothest.cc, queried the OpenNeuro API for the file list and small metadata files, and ran helper functions on synthetic data. It did not download the images or re-run the notebooks. Its report is transcripts/oosterwijk-2017/verifier-1-report.md. It named no misreading of the paper that changes a criterion.",'results':results}]
class F(list): pass
yaml.SafeDumper.add_representer(F,lambda D,x:D.represent_sequence('tag:yaml.org,2002:seq',x,flow_style=True))
for o in d['outcomes']:
    if 'measured' in o: o['measured']=F(o['measured'])
ks=['claim','outcome','blocked_by','notebook','output','measured','notes','deviations','assumed','seed_sensitive']
d['outcomes']=[{**{k:o[k] for k in ks if k in o},**{k:v for k,v in o.items() if k not in ks}} for o in d['outcomes']]
s=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=105,default_flow_style=False)
open(P,'w').write(s)
print(len(d['outcomes']),{k:sum(o['outcome']==k for o in d['outcomes']) for k in ('reproduced','partially_reproduced','not_reproduced','blocked')},'assumed',sum(o.get('assumed',False) for o in d['outcomes']),'agrees',sum(r['agrees'] for r in results),date)
E
python3 $TMPDIR/rec.py && git diff --stat attempts && grep -nP "\brather\b|—" attempts/oosterwijk-2017-01.yaml; grep -n "TEMPLATE" entries/oosterwijk-2017/sharedstates.py | head; git diff attempts | grep '^[-+]' | head -60
```

```
Installed kernelspec registry-oosterwijk-2017 in executed/oosterwijk-2017/.venv/share/jupyter/kernels/registry-oosterwijk-2017
0 error(s)
pass  within_subject_decoding.ipynb  (1901 s)
pass  optimization_set.ipynb  (2008 s)
pass  standard_space_maps.ipynb  (1543 s)

real	91m10.852s
user	311m4.933s
sys	6m29.410s
Fri Jan  1 06:11:13 UTC 2027
```

```
33 {'reproduced': 13, 'partially_reproduced': 12, 'not_reproduced': 6, 'blocked': 2} assumed 21 agrees 33 2027-01-01
 attempts/oosterwijk-2017-01.yaml | 1772 +++++++++++++++++++++++---------------
 1 file changed, 1072 insertions(+), 700 deletions(-)
54:TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5?versionId=12I4TcxX.7j.IpUsizjOlWeIRHGCXKC."
55:TEMPLATE_MD5 = "1f9b29f2d5cb898cc97243fe92ee9304"
433:    raw = get(TEMPLATE)
434:    assert hashlib.md5(raw).hexdigest() == TEMPLATE_MD5
--- a/attempts/oosterwijk-2017-01.yaml
+++ b/attempts/oosterwijk-2017-01.yaml
-- what: The paper's analysis code, read for details of the method that the claims file cites. No values
-    of it are used in the notebooks beyond the expected values of the claims file.
+- what: The paper's analysis code, read for details of the method that the claims file cites. No values of
+    it are used in the notebooks beyond the expected values of the claims file.
+- what: The transform between the two MNI templates, tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5
+    of TemplateFlow (MD5 1f9b29f2d5cb898cc97243fe92ee9304), inverted here. It takes maps from fMRIPrep's template
+    to the FSL space of the masks and the atlas. No measurements.
+  source: https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_from-MNI152NLin6Asym_mode-image_xfm.h5?versionId=12I4TcxX.7j.IpUsizjOlWeIRHGCXKC.
-  notes: Mean precision is 0.576, 0.567 and 0.660 for action, interoception and situation. None of 500
-    permutations reaches these values; the largest permuted means are 0.387, 0.375 and 0.380, and the
-    observed ones lie 16 to 23 permuted SDs above the permuted mean. All three classes pass both Bonferroni
[... 47 more lines not kept]
```

**Agent**

The final run passed all three notebooks. Next I check that its numbers match the ones the conclusions were written from, then tidy and validate the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,difflib
for n in ('within_subject_decoding','optimization_set','standard_space_maps'):
    o=lambda p:[''.join(''.join(x.get('text',[])) for x in c.get('outputs',[])) for c in json.load(open(p))['cells']]
    a=o(f'/tmp/claude-1001/full/{n}.ipynb'); b=o(f'executed/oosterwijk-2017/{n}.ipynb')
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y:
            dd=[l for l in difflib.unified_diff(x.splitlines(),y.splitlines(),lineterm='',n=0) if l[:2] not in('--','++','@@')]
            print(n,i,len(dd)); print('\n'.join(l[:220] for l in dd[:8]))
E
sed -i "s/the true run gives 14 regions, but so does a permuted run give 10 in its place, so that comparison is not used/the true run gives 14 regions, and a permuted run in its place gives 10, so that comparison is not used/; s/width=105/width=100/" $TMPDIR/rec.py
python3 $TMPDIR/rec.py; git diff --stat attempts; (time python3 tools/entry.py all entries/oosterwijk-2017) 2>&1 | tail; ls tools; git status --short | grep -v '^??'; grep -nP "\brather\b|—" attempts/oosterwijk-2017-01.yaml entries/oosterwijk-2017/*; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/oosterwijk-2017-01.yaml'))
for o in d['outcomes']:
    if o['claim'] in('tables3-no-optimization-set-effect','fig4-weight-regions','fig5-other-interoception-no-insula','fig5-self-interoception-vs-situation','figs8-condition-average-cross','figs3-optimization-cross'):
        print('##',o['claim'],o['outcome'],o.get('assumed')); print(o['notes']); [print(' -',v) for v in o['deviations']]
for r in d['verifications'][0]['results'][:12]: print(r)
E
grep -n "handover\|author-revise" docs/protocol.md docs/agents/*.md | head -20; ls docs/agents; ls questions/ | grep ooster
```

```
within_subject_decoding 3 2
-20 subjects, 30.6 min; {'main': 3000, 'main_seed': 600, 'reading': 1500, 'V1': 600, 'perm_iter': 20, 'perm': 400, 'perm_reading': 80, 'perm_whole': 40, 'o2s': 300, 'o2s_perm': 300}
+20 subjects, 30.9 min; {'main': 3000, 'main_seed': 600, 'reading': 1500, 'V1': 600, 'perm_iter': 20, 'perm': 400, 'perm_reading': 80, 'perm_whole': 40, 'o2s': 300, 'o2s_perm': 300}
optimization_set 3 2
-13 subjects, 33.3 min; {'main': 500, 'main_seed': 200, 'grid': 300, 'grid_seed': 30, 'grid_reading': 30}
+13 subjects, 33.1 min; {'main': 500, 'main_seed': 200, 'grid': 300, 'grid_seed': 30, 'grid_reading': 30}
standard_space_maps 3 2
-20 subjects, 16.7 min; {'weights': (250, 1000, 4000), 'weights_short': 500}
+20 subjects, 16.4 min; {'weights': (250, 1000, 4000), 'weights_short': 500}
standard_space_maps 43 2
-permutations: {'self': [1000, 400, 400, 400, 400], 'cross': [1000, 160, 160, 160, 160]} {'O1 b: no high-pass': 500, 'O2 b: motion': 500, 'O2 c: derivatives': 500} 5.8 min
+permutations: {'self': [1000, 400, 400, 400, 400], 'cross': [1000, 160, 160, 160, 160]} {'O1 b: no high-pass': 500, 'O2 b: motion': 500, 'O2 c: derivatives': 500} 5.6 min
33 {'reproduced': 13, 'partially_reproduced': 12, 'not_reproduced': 6, 'blocked': 2} assumed 21 agrees 33 2027-01-01
 attempts/oosterwijk-2017-01.yaml | 1258 ++++++++++++++++++++++++++------------
 1 file changed, 853 insertions(+), 405 deletions(-)
0 error(s)
pass  within_subject_decoding.ipynb  (1901 s, reused)
pass  optimization_set.ipynb  (2008 s, reused)
pass  standard_space_maps.ipynb  (1543 s, reused)
reused the executed copies of 2027-01-01 06:11 UTC: nothing the run reads has changed since (hash b0bd24f2a9d2). Nothing was executed and no environment was built; --fresh runs it again.
[... 69 more lines not kept]
```

```
## tables3-no-optimization-set-effect not_reproduced True
Held with little certainty. The criterion's own split cannot be formed, and its result depends on who the thirteenth subject is: under the claim's seed p runs from 0.004 to 0.125 over the eight candidates and is below 0.05 for six of them (three to six under the other seeds). The outcome is taken from 12 against 8, an assumption with two supports: it is the number the dataset's files give, and the split the authors' notebook used. The 12 subjects in the set score lower than the 8 outside it, by 0.138 (95% interval 0.031 to 0.245; t(18) = -2.71, p = 0.014), with the sign of the paper's t (-0.95). All five seeds give p below 0.05 (0.014 to 0.033). It also rests on the assumed design: the three other readings give p from 0.068 to 0.135 with this split and would reproduce the absence, as would six or seven of the eight candidate splits under each of them. Under the five seeds the difference of the 12 against 8 split is -0.138, -0.134, -0.125, -0.138 and -0.125 (p 0.014, 0.020, 0.033, 0.017, 0.025). Question for the paper's authors, what high-pass cutoff, confound regressors and derivatives did the first-level models have (O1 and O2)?
 - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction is done after it, as fMRIPrep was run without. What the distortion correction does to the results is not known.
 - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels grouped in 30 bins of autocorrelation. FSL was not run.
 - Assumed, a high-pass filter of 100 s, no confound regressors and no temporal derivatives (O1 and O2, reading a). The paper, supplement and code do not give them. 100 s is FEAT's default, and the Methods name FEAT a
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/author-revise.md | head -40
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py'; s=open(p).read()
s=s.replace("The criterion's test decides by the claim's seed. This","The claim's own seed decides, as set before the run. This")
s=s.replace("    if c in MEAS:","    o['notes']=o['notes'].replace('(p = 0.048)','(p = 0.048, above 0.05/3)')\n    if c in MEAS:",1)
open(p,'w').write(s)
E
python3 $TMPDIR/rec.py; rm -rf entries/oosterwijk-2017/__pycache__
python3 tools/entry.py check entries/oosterwijk-2017 | tail -3
grep -c "above 0.05/3" attempts/oosterwijk-2017-01.yaml; git diff --stat; git status --short claims questions; git log --oneline -1; date -u
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`. In round 2 the verifier also reviews each finding rated `critical`: record what it said under the round's `findings` (the finding's number in the record's `findings`, from 1, whether it agreed, the severity it would give where it differs, and its reason in its own words). Where it did not agree, change the finding's `severity` to the verifier's, or keep it and record why under `response`. Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings. Do not commit or push: the workflow commits your changes.

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not 
[... 17 more lines not kept]
```

**Agent**

The round 1 revision is finished. Two outcomes changed, and every point in the report was either fixed or answered. `tools/entry.py all` passed in 91 minutes with no errors, and the conclusions match the numbers from that run. Nothing was committed or pushed.

The totals are now 13 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked.

## Outcomes that changed
- **`fig4-weight-regions`, partially reproduced to not reproduced.** The verifier was right that the first result came from comparing runs of unequal length. With equal lengths, 4 of 16 regions are present, and 8 are needed. In the old comparison, a run with permuted labels alone gives 10 regions. More regions appear as iterations are added, so this is held with little certainty.
- **`figs6-self-cross-uncorrelated`, not reproduced to reproduced.** With 3000 iterations p is 0.071, where 400 gave 0.033. This sits at the threshold: one of the five seeds gives p = 0.011, and all seeds pooled give 0.049. The record marks it as seed sensitive and keeps the verifier's different outcome.

## Added or corrected
- **Standard space:** maps now go through the transform from fMRIPrep's template to the FSL space of the masks. No Figure 5 outcome changed.
- **Cluster correction:** it now includes FSL's correction for degrees of freedom. FSL's code applies 1.031, not the 1.067 in the report; both are shown, and no outcome depends on it.
- **Other design readings:** these are now run for Figure 4 and Supplementary Figures 2, 3 and 7, and have p-values for Supplementary Figure 8. Across all claims, 16 outcomes depend on this choice.
- **`tables3-no-optimization-set-effect`:** the 13 against 7 test is run with each of the eight possible thirteenth subjects, and the result depends on which one it is. The outcome stays not reproduced, resting on the 12 against 8 split as a stated assumption.
- **`tables3-all-subjects-above-chance-self`:** no longer seed sensitive, because sub-08 is below chance under every seed.
- **Smaller points:** p-values print as below 1/N, and the variant with the code's order of steps has its own null. The notebooks now describe the mask, the folds and the distortion correction.

## Not done
- **100 000 iterations:** too long to run. This matters most for Figure 4.
- **Best settings in Supplementary Figure 2:** still unresolved, because subjects differ by more than the settings do. The ICA step was not run, since the paper does not say how FIX was trained.
- **Effect of the distortion correction:** not tested, as it would need the raw images preprocessed again.
- **Identity of the thirteenth subject:** I did not use the authors' printed ages and sexes, because the dataset's identifiers were shuffled for anonymity.
- **Questions file:** nothing added, as the verifier found no misreading that changes a criterion.

## End of run

74 turns, 204 minutes, $9.00 at API prices, result: success.
